"""PayLa shared data check v1.0. Emit aggregate Markdown and read inputs only."""
import argparse
import csv
import gzip
import hashlib
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation

from pathlib import Path


PH = timezone(timedelta(hours=8))
WINDOW = timedelta(hours=168)
NEAR = timedelta(minutes=60)


def timestamp(value):
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return None
    return parsed.replace(tzinfo=parsed.tzinfo or timezone.utc).astimezone(timezone.utc)


def principal(value):
    if not value.strip():
        return None, "blank principal"
    try:
        parsed = Decimal(value)
    except InvalidOperation:
        return None, "invalid principal"
    if not parsed.is_finite():
        return None, "invalid principal"
    if parsed <= 0:
        return parsed, "zero principal" if parsed == 0 else "negative principal"
    return parsed, None


def display(value):
    return value.astimezone(PH).isoformat(sep=" ", timespec="seconds")


def table(headers, records):
    def print_row(row):
        print("| " + " | ".join(str(item).replace("|", r"\|") for item in row) + " |")
    print()
    print_row(headers)
    print_row(["---"] * len(headers))
    for row in records:
        print_row(row)
    print()


def rate(n, d):
    return f"{n:,}/{d:,} ({n/d:.2%})" if d else "n/a"


def read(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="", encoding="utf-8-sig") as source:
        return list(csv.DictReader(source))


def keyed(rows, key):
    distinct = list({tuple(r.items()): r for r in rows}.values())
    groups = defaultdict(list)
    for row in distinct:
        groups[row[key]].append(row)
    repeats = Counter(row[key] for row in rows)
    return distinct, groups, sum(n > 1 for n in repeats.values())


def clean(rows, key, profiles=None):
    distinct, groups, repeated_keys = keyed(rows, key)
    stats = Counter()
    stats["exact duplicate rows removed"] = len(rows) - len(distinct)
    stats["repeated IDs in raw rows"] = repeated_keys
    stats["distinct IDs with conflicts"] = sum(len(group) > 1 for group in groups.values())
    kept = []
    for identity, group in groups.items():
        if not identity.strip():
            stats["blank key rows removed"] += len(group)
            continue
        if len(group) == 1:
            kept.extend(group)
            continue
        if profiles is not None:
            matched = [r for r in group if r["client_id"] in profiles]
            payloads = {tuple((k, v) for k, v in r.items() if k != "client_id") for r in group}
            if len(matched) == 1 and len(payloads) == 1:
                kept.extend(matched)
                stats["conflicting recipient rows removed after profile match"] += len(group) - 1
                continue
        stats["unresolved key conflict rows removed"] += len(group)
    assert len({r[key] for r in kept}) == len(kept)
    return distinct, kept, stats


def tracking(rows):
    delivered = [r for r in rows if r["delivered"] == "1"]
    return (
        len(rows),
        rate(len(delivered), len(rows)),
        rate(sum(not r["opened"].strip() for r in rows), len(rows)),
        rate(sum(not r["clicked"].strip() for r in rows), len(rows)),
        rate(sum(not r["opened"].strip() for r in delivered), len(delivered)),
        rate(sum(not r["clicked"].strip() for r in delivered), len(delivered)),
    )


def coverage(name, rows):
    by_month = defaultdict(Counter)
    first, last = min(ts for _, ts in rows), max(ts for _, ts in rows)
    for _, ts in rows:
        d = ts.astimezone(PH).date()
        by_month[d.strftime("%Y-%m")][d.day] += 1
    print(f"### {name}")
    table(["PH month", "Rows", "Distinct PH dates", "First to last date observed", "Range position"], (
        (month, sum(days.values()), len(days), f"{min(days)} to {max(days)}",
         "partial edge" if month in {display(first)[:7], display(last)[:7]} else "interior")
        for month, days in sorted(by_month.items())
    ))


def main(root):
    comms_path = root / "comms_log.csv"
    gz_path = root / "comms_log.csv.gz"
    if not comms_path.exists():
        comms_path = gz_path
    inputs = {
        "Profiles": (root / "users.csv", "client_id", ("signup_date", "approved_date", "first_availment_date")),
        "Ledger": (root / "transactions.csv", "loan_id", ("availed_ts", "due_date")),
        "Comms": (comms_path, "send_id", ("send_ts",)),
        "Costs": (root / "campaign_costs.csv", None, ()),
    }
    raw = {name: read(path) for name, (path, _, _) in inputs.items()}
    profiles_raw, profile_rows, profile_stats = clean(raw["Profiles"], "client_id")
    profiles = {r["client_id"]: r for r in profile_rows}
    loans_raw, loan_rows, loan_stats = clean(raw["Ledger"], "loan_id")
    comms_raw, send_rows, send_stats = clean(raw["Comms"], "send_id", profiles)

    print("## Run evidence")
    print()
    print(f"Python {sys.version.split()[0]}, shared check v1.0. Read-only input directory `{root}`.")
    table(["Input file", "Rows", "SHA-256"], (
        (path.name, len(raw[name]), hashlib.sha256(path.read_bytes()).hexdigest())
        for name, (path, _, _) in inputs.items()
    ))
    if gz_path.exists() and comms_path != gz_path:
        with gzip.open(gz_path, "rb") as file:
            expanded = file.read()
        print(f"The gzip SHA-256 is `{hashlib.sha256(gz_path.read_bytes()).hexdigest()}`. "
              f"Its decompressed bytes {'match' if expanded == comms_path.read_bytes() else 'differ from'} the CSV.")
        print()
    print("### Raw timestamp ranges")
    table(["Source field", "Earliest PH time", "Latest PH time", "Blank", "Invalid nonblank"], (
        (f"{name}.{field}", display(min(valid)) if valid else "n/a",
         display(max(valid)) if valid else "n/a", sum(not r[field].strip() for r in raw[name]),
         len(raw[name]) - len(valid) - sum(not r[field].strip() for r in raw[name]))
        for name, (_, _, fields) in inputs.items() for field in fields
        for valid in [list(filter(None, (timestamp(r[field]) for r in raw[name])))]
    ))
    print("The cost schedule has no timestamp field.")
    print()
    print("### Key and profile join checks")
    table(["Source", "Raw rows", "Exact duplicate excess", "Repeated IDs in raw rows",
           "Conflicting IDs after exact deduplication", "Unmatched rows after exact deduplication",
           "Distinct unmatched client IDs"], (
        (name, len(raw[name]), stats["exact duplicate rows removed"], stats["repeated IDs in raw rows"],
         stats["distinct IDs with conflicts"],
         sum(r["client_id"] not in profiles for r in unique) if name != "Profiles" else "n/a",
         len({r["client_id"] for r in unique} - profiles.keys()) if name != "Profiles" else "n/a")
        for name, stats, unique in [("Profiles", profile_stats, profiles_raw), ("Ledger", loan_stats, loans_raw),
                                   ("Comms", send_stats, comms_raw)]
    ))
    raw_principal = Counter(principal(r["principal"])[1] for r in raw["Ledger"])
    table(["Raw ledger principal check", "Rows"],
          ((label, raw_principal[label]) for label in ("blank principal", "invalid principal", "zero principal", "negative principal")))
    loans = []
    for row in loan_rows:
        ts = timestamp(row["availed_ts"])
        value, reason = principal(row["principal"])
        if not row["client_id"].strip():
            loan_stats["blank client ID rows removed"] += 1
        elif ts is None:
            loan_stats["invalid or missing loan timestamp rows removed"] += 1
        elif reason:
            loan_stats[f"{reason} rows removed"] += 1
        else:
            loans.append((row, ts, value))

    comms = []
    for row in send_rows:
        ts = timestamp(row["send_ts"])
        if row["client_id"] not in profiles:
            send_stats["remaining unmatched comms rows removed"] += 1
        elif ts is None:
            send_stats["invalid or missing send timestamp rows removed"] += 1
        else:
            comms.append((row, ts))
    print("### Sequential cleaning counts")
    stages = (
        "exact duplicate rows removed", "blank key rows removed", "conflicting recipient rows removed after profile match",
        "unresolved key conflict rows removed", "blank client ID rows removed", "remaining unmatched comms rows removed",
        "invalid or missing loan timestamp rows removed", "blank principal rows removed", "invalid principal rows removed",
        "zero principal rows removed", "negative principal rows removed", "invalid or missing send timestamp rows removed",
    )
    datasets = [("Profiles", profile_stats, len(profiles)), ("Ledger", loan_stats, len(loans)), ("Comms", send_stats, len(comms))]
    for name, stats, kept in datasets:
        assert sum(stats[stage] for stage in stages) + kept == len(raw[name])
    table(["Stage", "Profiles", "Ledger", "Comms"],
          [(stage.capitalize(), *(stats[stage] for _, stats, _ in datasets)) for stage in stages]
          + [("Retained", *(kept for _, _, kept in datasets))])
    print(f"The retained ledger has {sum(r['client_id'] not in profiles for r, _, _ in loans):,} rows with unknown profiles.")
    print()

    print("### Near-duplicate loans")
    same_key = defaultdict(list)
    for row, ts, value in loans:
        same_key[row["client_id"], row["product"], value].append((ts, row["loan_id"]))
    pairs, flagged, excess = 0, set(), 0
    for entries in same_key.values():
        entries.sort()
        for i, (ts, loan_id) in enumerate(entries):
            if i and ts - entries[i - 1][0] <= NEAR:
                excess += 1
            for earlier, other_id in reversed(entries[:i]):
                if ts - earlier > NEAR:
                    break
                pairs += 1
                flagged.update((loan_id, other_id))
    print(f"Same client, product and principal within 60 minutes yields {pairs:,} pairs, "
          f"{len(flagged):,} distinct flagged loans and {excess:,} rows removed in the cluster sensitivity. "
          "The primary cleaning removes zero rows for proximity alone.")
    print()

    print("## Campaign and tracking map")
    print()
    print("The raw map reconciles source records, including duplicates and unmatched rows. "
          "The clean map uses retained rows. Dates are Philippine calendar dates. Delivery is delivered real-channel rows "
          "divided by retained real-channel attempts in each group. Holdout records are included in row counts.")
    campaigns = defaultdict(list)
    raw_campaigns = Counter(tuple(r[k] for k in ("program", "channel", "campaign_id", "variant")) for r in raw["Comms"])
    for r, ts in comms:
        campaigns[tuple(r[k] for k in ("program", "channel", "campaign_id", "variant"))].append((r, ts))
    low, high = min(ts for _, ts, _ in loans), max(ts for _, ts, _ in loans)
    print()
    table(["Program", "Channel", "Campaign", "Variant", "Raw records", "Clean records", "Unique clients",
           "First PH date", "Last PH date", "Delivered", "7d past ledger end"], (
        (program, channel, campaign, variant or "(blank)", raw_campaigns[key], len(rows),
         len({r["client_id"] for r, _ in rows}), min(dates, default="n/a"), max(dates, default="n/a"),
         rate(sum(r["delivered"] == "1" for r, _ in rows), len(rows) if channel != "none" else 0),
         sum(ts + WINDOW > high for _, ts in rows))
        for key in sorted(raw_campaigns) for program, channel, campaign, variant in [key]
        for rows in [campaigns[key]] for dates in [[display(ts)[:10] for _, ts in rows]]
    ))
    by_tracking = defaultdict(list)
    for row, _ in comms:
        if row["channel"] != "none":
            os = profiles[row["client_id"]]["device_os"].strip() or "(unknown)"
            by_tracking[row["channel"], os].append(row)
    table(["Channel", "Profile device OS", "Attempts", "Delivered", "Open blank", "Click blank",
           "Open blank among delivered", "Click blank among delivered"], (
        (*key, *tracking(rows)) for key, rows in sorted(by_tracking.items())
    ))

    print("## Window maturity and calendar coverage")
    print()
    print(f"The qualifying ledger ranges from {display(low)} to {display(high)} PH time. "
          "A row is past the observed end when its send timestamp plus 168 hours exceeds the last loan timestamp. "
          "Holdout anchors are shown separately. The raw row count includes duplicate records.")
    raw_timed_comms = [(r, ts) for r in raw["Comms"] if (ts := timestamp(r["send_ts"]))]
    table(["Input", "Row type", "Rows with parsed timestamp", "Before ledger starts", "7d past ledger end"], (
        (label, origin, len(rows), sum(ts < low for _, ts in rows), sum(ts + WINDOW > high for _, ts in rows))
        for label, records in [("Raw", raw_timed_comms), ("Clean", comms)]
        for origin, is_holdout in [("Actual-channel attempts", False), ("Holdout anchors", True)]
        for rows in [[(r, ts) for r, ts in records if (r["channel"] == "none") == is_holdout]]
    ))
    coverage("Clean positive ledger", [(r, ts) for r, ts, _ in loans])
    coverage("Clean actual-channel sends", [(r, ts) for r, ts in comms if r["channel"] != "none"])
    signups = [(r, ts) for r in profile_rows if (ts := timestamp(r["signup_date"]))]
    coverage("Clean profile signups", signups)
    print("Interior months sit between the observed edge months. Missing dates can reflect either zero events or "
          "incomplete extraction. Timestamp bounds alone cannot distinguish these cases.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    main(parser.parse_args().root.expanduser())
