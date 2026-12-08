"""PayLa claim 2 v1.0. Emit the audited counts and tables as Markdown."""
import argparse
from bisect import bisect_left
from collections import defaultdict
from decimal import Decimal
from itertools import combinations
import hashlib
import importlib.util
from pathlib import Path
import sqlite3
import sys

import numpy as np
import pandas as pd


SHARED = Path(__file__).with_name("payla-claims-data-check.py")
spec = importlib.util.spec_from_file_location("payla_shared", SHARED)
shared = importlib.util.module_from_spec(spec)
spec.loader.exec_module(shared)
OS = ["iOS", "Android"]
FIELDS = ["channel", "program", "product_first", "engaged_recency",
          "segment_current", "credit_band"]
FIELDS_PROFILE = ["device_os", "product_first", "engaged_recency", "segment_current",
                  "credit_limit", "region", "acquisition_channel", "opted_out",
                  "uninstalled", "is_delinquent"]


def load(root):
    paths = [root / name for name in ("users.csv", "comms_log.csv", "transactions.csv",
                                      "campaign_costs.csv")]
    if not paths[1].exists():
        paths[1] = paths[1].with_suffix(".csv.gz")
    raw_users, raw_sends, raw_loans, raw_costs = map(shared.read, paths)
    _, users, _ = shared.clean(raw_users, "client_id")
    profiles = {r["client_id"]: r for r in users}
    _, sends, _ = shared.clean(raw_sends, "send_id", profiles)
    _, candidates, _ = shared.clean(raw_loans, "loan_id")
    loans = []
    for row in candidates:
        ts = shared.timestamp(row["availed_ts"])
        value, reason = shared.principal(row["principal"])
        if row["client_id"].strip() and ts is not None and reason is None:
            loans.append((row["client_id"], ts, row["product"], value, row["loan_id"]))
    near_groups = defaultdict(list)
    for client, ts, product, value, loan_id in loans:
        near_groups[client, product, value].append((ts, loan_id))
    dropped = set()
    for entries in near_groups.values():
        entries.sort()
        for previous, current in zip(entries, entries[1:]):
            if current[0] - previous[0] <= shared.NEAR:
                dropped.add(current[1])

    def attach(rows):
        result = []
        for row in rows:
            ts = shared.timestamp(row["send_ts"])
            profile = profiles.get(row["client_id"])
            if ts is not None and profile is not None:
                result.append({**row, **{f: profile[f] for f in FIELDS_PROFILE}, "ts": ts,
                               "month": ts.astimezone(shared.PH).strftime("%Y-%m")})
        return pd.DataFrame(result)

    attempts = attach(sends)
    raw_matched = attach(raw_sends)
    start = min(loan[1] for loan in loans)
    end = max(loan[1] for loan in loans)
    costs = {row["channel"]: Decimal(row["cost_per_send_php"]) for row in raw_costs}
    assert len(costs) == len(raw_costs)
    print("## Inputs and counts")
    print(f"Python {sys.version.split()[0]}, pandas {pd.__version__}, NumPy {np.__version__}.")
    shared.table(["CSV input", "Raw rows", "SHA-256"], (
        (path.name, len(rows), hashlib.sha256(path.read_bytes()).hexdigest())
        for path, rows in zip(paths, [raw_users, raw_sends, raw_loans, raw_costs])
    ))
    print(f"Retained {len(profiles):,} profiles, {len(loans):,} qualifying loans "
          f"and {len(attempts):,} matched comms rows. {len(raw_sends) - len(raw_matched):,} "
          "raw comms rows lack a matched profile or valid timestamp. "
          f"Qualifying ledger bounds in PH time are {shared.display(start)} to {shared.display(end)}. "
          f"The near-duplicate sensitivity drops {len(dropped)} loans.")
    return attempts, raw_matched, loans, dropped, costs, start, end


def loan_flags(frame, loans):
    by_client = defaultdict(list)
    for client, ts, *_ in loans:
        by_client[client].append(ts)
    for values in by_client.values():
        values.sort()

    def has_loan(client, start):
        times = by_client.get(client, ())
        index = bisect_left(times, start)
        return index < len(times) and times[index] < start + shared.WINDOW

    return np.fromiter((has_loan(client, ts) for client, ts in
                        frame[["client_id", "ts"]].itertuples(index=False, name=None)),
                       dtype=bool, count=len(frame))


def verify_sqlite(frame, loans):
    with sqlite3.connect(":memory:") as db:
        db.executescript("""
            CREATE TABLE loans (client TEXT, ts INTEGER);
            CREATE INDEX loans_client_time ON loans (client, ts);
            CREATE TABLE sends (id TEXT PRIMARY KEY, client TEXT, ts INTEGER);
        """)
        # POSIX microseconds preserve the half-open boundary even with fractional times.
        def micros(ts):
            return round(ts.timestamp() * 1_000_000)
        db.executemany("INSERT INTO loans VALUES (?, ?)",
                       ((client, micros(ts)) for client, ts, *_ in loans))
        db.executemany("INSERT INTO sends VALUES (?, ?, ?)", (
            (sid, client, micros(ts)) for sid, client, ts in
            frame[["send_id", "client_id", "ts"]].itertuples(index=False, name=None)
        ))
        result = dict(db.execute("""
            SELECT s.id, EXISTS (
                SELECT 1 FROM loans l WHERE l.client = s.client
                AND l.ts >= s.ts AND l.ts < s.ts + 604800000000
            )
            FROM sends s
        """))
    assert len(result) == len(frame)
    assert result == dict(zip(frame["send_id"], frame["ledger"]))
    print(f"Independent SQLite time-window matching agreed for all {len(result):,} send IDs.")


def paired(group, outcome, unit):
    if unit == "user":
        group = group.groupby(["device_os", "client_id"], as_index=False)[outcome].max()
    totals = group.groupby("device_os")[outcome].agg(["sum", "size"]).reindex(OS)
    return [(int(n), int(d)) if pd.notna(d) else (0, 0)
            for n, d in totals.itertuples(index=False, name=None)]


def attribution_search(populations):
    print("## Reconstruction of the reported rates")
    print("Search fixed to iOS and Android, with both percentages required to round to the "
          "reported one decimal place in the same cohort and denominator. All-attempt and delivered-only "
          "variants are tested. Distinct users qualify if any included row has the flag or outcome.")
    totals, matches, nearest = [], [], []
    matched_filters = set()
    for name, full in populations.items():
        outcomes = ["flag", "ledger"] if name == "mature clean" else ["flag"]
        for delivered_only, subset in (("attempts", full), ("delivered", full[full.delivered == "1"])):
            dimensions = ["channel", "program", "campaign_id", "month", "variant",
                          "opened", "clicked", "product_first", "segment_current",
                          "engaged_recency", "region", "acquisition_channel",
                          "opted_out", "uninstalled", "is_delinquent"]
            cuts = [(), *((field,) for field in dimensions), *combinations(dimensions, 2),
                    ("month", "campaign_id", "channel"),
                    ("campaign_id", "variant", "channel")]
            subset = subset.assign(all_rows="All")
            tried = 0
            for keys in cuts:
                columns = [*(keys or ("all_rows",)), "device_os"]
                for unit in ["send", "user"]:
                    selected = subset
                    if unit == "user":
                        selected = subset.groupby(columns + ["client_id"], as_index=False)[outcomes].max()
                    stats = selected.groupby(columns)[outcomes].agg(["sum", "size"]).unstack(fill_value=0)
                    for key, counts in zip(stats.index, stats.to_dict("records")):
                        if not isinstance(key, tuple):
                            key = (key,)
                        scope = ", ".join(f"{k}={v or '(blank)'}" for k, v in zip(keys, key)) or "All"
                        for outcome in outcomes:
                            a, b = (int(counts.get((outcome, "sum", os), 0)) for os in OS)
                            na, nb = (int(counts.get((outcome, "size", os), 0)) for os in OS)
                            if not na or not nb:
                                continue
                            tried += 1
                            i, android = 100 * a / na, 100 * b / nb
                            record = (name, delivered_only, scope, outcome, unit,
                                      f"{a:,}/{na:,} ({i:.3f}%)", f"{b:,}/{nb:,} ({android:.3f}%)")
                            if f"{i:.1f}" == "10.8" and f"{android:.1f}" == "6.0":
                                matches.append(record)
                                matched_filters.add((delivered_only, tuple(zip(keys, key))))
                            nearest.append((abs(i - 10.8) + abs(android - 6), record))
            totals.append((name, delivered_only, tried))
    shared.table(["Population", "Delivery filter", "Paired comparisons tested"], totals)
    headers = ["Population", "Delivery filter", "Scope", "Outcome", "Unit", "iOS", "Android"]
    print(f"Exact rounded pairs found: {len(matches)}.")
    shared.table(headers, matches or [r for _, r in sorted(nearest)[:8]])
    if matches:
        print("### Matched scopes recalculated on mature clean attempts")
        print("Each distinct filter that reproduced the rounding is reapplied to the mature clean "
              "population. Counts here use identical attempts for both outcomes.")
        rows = []
        for delivery, filters in sorted(matched_filters):
            scope = populations["mature clean"]
            if delivery == "delivered":
                scope = scope[scope.delivered == "1"]
            for field, value in filters:
                scope = scope[scope[field].eq(value)]
            label = ", ".join(f"{k}={v or '(blank)'}" for k, v in filters) or "All"
            for os, group in scope.groupby("device_os"):
                flag, ledger = group.flag, group.ledger
                both, flag_only, ledger_only, neither = (
                    int(mask.sum()) for mask in (flag & ledger, flag & ~ledger, ~flag & ledger, ~flag & ~ledger))
                rows.append((delivery, label, os, len(group), both, flag_only, ledger_only, neither,
                             shared.rate(both + flag_only, len(group)), shared.rate(both + ledger_only, len(group)),
                             shared.rate(ledger_only, both + ledger_only)))
        shared.table(["Delivery filter", "Scope", "OS", "Attempts", "Both", "Flag only", "Ledger only",
                      "Neither", "Flag rate", "Ledger rate", "Flag miss share"], rows)


def tracking(frame):
    print("## Telemetry coverage on the comparison attempts")
    rows = []
    for label, subset in [("All", frame), *frame.groupby("channel")]:
        for os, group in subset.groupby("device_os"):
            delivered = group[group.delivered == "1"]
            rows.append((label, os, len(group),
                         shared.rate(len(delivered), len(group)),
                         sum(~group.delivered.isin(["0", "1"])),
                         *[shared.rate(sum(part[field].eq("")), len(part))
                           for part in [group, delivered] for field in ["opened", "clicked"]]))
    shared.table(["Channel", "OS", "Attempts", "Delivered", "Delivery blank/invalid",
                  "Open blank", "Click blank", "Delivered open blank", "Delivered click blank"], rows)


def disagreement(frame):
    print("## Attribution flag versus the ledger")
    print("Each row below partitions the same attempts. Flag miss share is ledger-only divided "
          "by both plus ledger-only. PH month uses send time.")
    scope_groups = [("All", frame)]
    for field in ["month", "channel", "program", "campaign_id"]:
        scope_groups.extend((f"{field}={label}", group) for label, group in frame.groupby(field))
    rows = []
    for label, group in scope_groups:
        for os, sub in group.groupby("device_os"):
            flag, ledger = sub.flag, sub.ledger
            both, flag_only, ledger_only, neither = (
                int(x.sum()) for x in [flag & ledger, flag & ~ledger, ~flag & ledger, ~flag & ~ledger])
            assert both + flag_only + ledger_only + neither == len(sub)
            rows.append((label, os, len(sub), both, flag_only, ledger_only, neither,
                         shared.rate(both + flag_only, len(sub)), shared.rate(both + ledger_only, len(sub)),
                         shared.rate(ledger_only, both + ledger_only)))
    shared.table(["Scope", "OS", "Attempts", "Both", "Flag only", "Ledger only", "Neither",
                  "Flag rate", "Ledger rate", "Flag miss share"], rows)


def estimate(group, unit, outcome="ledger"):
    clusters = group.groupby("client_id")[outcome].agg(["sum", "size", "max"])
    if unit == "user":
        clusters = clusters.assign(sum=clusters["max"], size=1)
    n, d = int(clusters["sum"].sum()), int(clusters["size"].sum())
    p = n / d
    g = len(clusters)
    residual = clusters["sum"] - p * clusters["size"]
    variance = (g / (g - 1)) * float((residual ** 2).sum()) / d ** 2
    return n, d, g, p, variance


def rates(frame):
    print("## Ledger conversion and modeled channel costs")
    rows, diffs = [], []
    scopes = [("All", frame), ("Push", frame[frame.channel == "push"]),
              ("All delivered", frame[frame.delivered == "1"]),
              ("Push delivered", frame[(frame.channel == "push") & (frame.delivered == "1")])]
    for label, sub in scopes:
        for unit in ["send", "user"]:
            estimates = []
            for os in OS:
                group = sub[sub.device_os == os]
                n, d, g, p, var = estimate(group, unit)
                estimates.append((p, var))
                width = 1.96 * np.sqrt(var)
                rows.append((label, unit, os, n, d, g, f"{p:.2%}",
                             f"{max(0, p-width):.2%} to {min(1, p+width):.2%}"))
            (a, av), (b, bv) = estimates
            delta, width = a - b, 1.96 * np.sqrt(av + bv)
            diffs.append((label, unit, f"{100*delta:+.2f}",
                          f"{100*(delta-width):+.2f} to {100*(delta+width):+.2f}"))
    shared.table(["Scope", "Unit", "OS", "Converted", "Denominator", "Client clusters",
                  "Rate", "Clustered 95% CI"], rows)
    shared.table(["Scope", "Unit", "iOS minus Android (pp)", "Clustered 95% CI (pp)"], diffs)


def like_for_like(frame):
    print("## Like-for-like ledger comparisons")
    print("Rates in each row are per attempt. Differences are iOS minus Android in percentage points.")
    rows = []
    for label, scope, fields in [("All", frame, FIELDS),
                                 ("Push", frame[frame.channel == "push"], FIELDS[1:])]:
        for field in fields:
            for level, group in scope.groupby(field, observed=True):
                (a, na), (b, nb) = paired(group, "ledger", "send")
                diff = f"{100 * (a/na - b/nb):+.2f}" if na and nb else "n/a"
                rows.append((label, field, level, shared.rate(a, na), shared.rate(b, nb), diff))
    shared.table(["Scope", "Field", "Level", "iOS", "Android", "Gap (pp)"], rows)

    print("Joint standardization uses pooled send counts as fixed weights within common-support "
          "cells. Two sensitivity thresholds are shown for the minimum sends per OS in a cell. "
          "These point estimates are descriptive.")
    rows = []
    for label, scope in [("All", frame), ("Push", frame[frame.channel == "push"])]:
        group = scope.groupby(FIELDS + ["device_os"], observed=True).ledger.agg(["sum", "size"])
        counts = group["size"].unstack(fill_value=0).reindex(columns=OS, fill_value=0)
        converted = group["sum"].unstack(fill_value=0).reindex(columns=OS, fill_value=0)
        for threshold in [1, 20]:
            keep = (counts >= threshold).all(axis=1)
            selected = counts.loc[keep]
            weights = selected.sum(axis=1)
            standardized = (converted.loc[keep].div(selected) * weights.to_numpy()[:, None]).sum() / weights.sum()
            rows.append((label, threshold, int(keep.sum()),
                         *[shared.rate(int(selected[os].sum()), int(counts[os].sum())) for os in OS],
                         f"{standardized['iOS']:.2%}", f"{standardized['Android']:.2%}",
                         f"{100 * (standardized['iOS'] - standardized['Android']):+.2f}"))
    shared.table(["Scope", "Min per OS", "Cells", "iOS coverage", "Android coverage",
                  "Std iOS", "Std Android", "Std gap (pp)"], rows)


def main(root):
    attempts, raw, loans, dropped, costs, start, end = load(root)
    holdouts = attempts[attempts.channel == "none"]
    attempts = attempts[attempts.channel != "none"]
    mature = attempts[(attempts.ts >= start) & (attempts.ts + shared.WINDOW <= end)].copy()
    mature["ledger"] = loan_flags(mature, loans)
    sensitive = loan_flags(mature, [loan for loan in loans if loan[-1] not in dropped])
    print(f"{len(attempts):,} real-channel attempts and {len(holdouts):,} holdout anchors. "
          f"Excluded {len(attempts) - len(mature):,} attempts outside the observed ledger bounds. "
          f"Near-duplicate removal changes {int((mature.ledger != sensitive).sum())} mature send outcomes.")
    verify_sqlite(mature, loans)
    shared.table(["Holdout program", "Campaign", "Variant", "Rows", "Unique clients"],
                 ((program, campaign, variant, len(group), group.client_id.nunique())
                  for (program, campaign, variant), group in holdouts.groupby(["program", "campaign_id", "variant"])))
    shared.table(["OS", "Clean attempts", "Mature attempts"],
                 ((os or "(blank)", count, int(mature.device_os.eq(os).sum()))
                  for os, count in attempts.device_os.value_counts().items()))

    populations = {}
    for name, subset in [("mature clean", mature), ("full clean", attempts),
                         ("raw matched", raw[raw.channel != "none"])]:
        subset = subset[subset.device_os.isin(OS)].copy()
        print(f"{name.capitalize()} has {int((~subset.converted_7d.isin(['0', '1'])).sum())} "
              "blank or invalid attribution flags among the two OS groups.")
        subset["flag"] = subset.converted_7d == "1"
        populations[name] = subset
    frame = populations["mature clean"]
    limit = pd.to_numeric(frame.credit_limit, errors="coerce")
    frame["credit_band"] = pd.cut(limit, [-np.inf, 0, 5000, 10000, np.inf], right=False,
                                  labels=["Negative", "PHP 0–4,999", "PHP 5,000–9,999",
                                          "PHP 10,000+"]).astype("string").fillna("Unknown")
    for field in FIELDS:
        frame[field] = frame[field].replace("", "Unknown")
    attribution_search(populations)
    disagreement(frame)
    tracking(frame)
    rates(frame)
    shared.table(["Channel", "OS", "Attempts", "PHP per send", "Modeled PHP"],
                 ((channel, os, len(group), costs[channel], f"{costs[channel] * len(group):,.2f}")
                  for (channel, os), group in frame.groupby(["channel", "device_os"])))
    shared.table(["OS", "All-channel modeled PHP"],
                 ((os, f"{sum(costs[channel] * len(part) for channel, part in group.groupby('channel')):,.2f}")
                  for os, group in frame.groupby("device_os")))
    like_for_like(frame)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path, nargs="?", default=Path.home() / "Downloads/Payla")
    main(parser.parse_args().input_dir)
