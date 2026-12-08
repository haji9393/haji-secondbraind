"""Recalculate Claim 3 using PayLa shared cleaning v1.0. Print Markdown."""
import argparse
import hashlib
import math
import random
import statistics
import sys
from bisect import bisect_left
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path
from runpy import run_path

SHARED = run_path(str(Path(__file__).with_name("payla-claims-data-check.py")))
clean, read = SHARED["clean"], SHARED["read"]
timestamp, principal, table = SHARED["timestamp"], SHARED["principal"], SHARED["table"]
PH, display = SHARED["PH"], SHARED["display"]
DAY = timedelta(days=1)
WEEK = 7 * DAY
DEC = date(2026, 12, 1)
JAN = date(2027, 1, 1)
SEP = date(2026, 9, 1)


def days(first, end):
    return (first + n * DAY for n in range((end - first).days))


def ph_day(ts):
    return ts.astimezone(PH).date()


def load(root):
    comms = root / "comms_log.csv"
    if not comms.exists():
        comms = root / "comms_log.csv.gz"
    paths = [root / "users.csv", root / "transactions.csv", comms]
    raw_users, raw_loans, raw_sends = map(read, paths)
    _, users, user_stats = clean(raw_users, "client_id")
    profiles = {row["client_id"]: row for row in users}
    _, loan_rows, loan_stats = clean(raw_loans, "loan_id")
    _, send_rows, send_stats = clean(raw_sends, "send_id", profiles)
    loans = []
    for row in loan_rows:
        ts = timestamp(row["availed_ts"])
        php, issue = principal(row["principal"])
        if issue:
            loan_stats[issue] += 1
        if ts and not issue and row["client_id"].strip():
            loans.append((ts, row, php))
    loans.sort(key=lambda item: (item[0], item[1]["loan_id"]))
    comms_rows = []
    for row in send_rows:
        ts = timestamp(row["send_ts"])
        if row["client_id"] in profiles and ts:
            comms_rows.append((ts, row))
    comms_rows.sort(key=lambda item: item[0])
    print("## Run evidence")
    print(f"\nClaim 3 script v1.0, Python {sys.version.split()[0]}, input directory `{root}`.")
    table(["File", "Raw rows", "Retained rows", "SHA-256"], (
        (path.name, len(raw), n, hashlib.sha256(path.read_bytes()).hexdigest())
        for path, raw, n in zip(paths, (raw_users, raw_loans, raw_sends),
                                (len(users), len(loans), len(comms_rows)))
    ))
    table(["Check", "Profiles", "Loans", "Comms"], (
        (name, user_stats[name], loan_stats[name], send_stats[name])
        for name in sorted(user_stats.keys() | loan_stats.keys() | send_stats.keys())
    ))
    print(f"Unmatched ledger rows retained: {sum(r['client_id'] not in profiles for _, r, _ in loans)}. "
          f"Unmatched or invalid-time comms after key cleaning: {len(send_rows) - len(comms_rows)}. "
          f"Comms labeled no-send: {sum(r['channel'] == 'none' for _, r in comms_rows)}.")
    print(f"Qualifying ledger bounds in PH time: {display(loans[0][0])} to {display(loans[-1][0])}.")
    return profiles, loans, comms_rows


def periods(loans, by_day, approved):
    def metrics(start, end):
        dates = list(days(start, end))
        rows = [item for day in dates for item in by_day[day]]
        denominator = sum(bisect_left(approved, day + DAY) for day in dates)
        return (len(dates), len(rows), len({r["client_id"] for _, r, _ in rows}),
                f"{sum(php for _, _, php in rows):,.2f}", f"{len(rows)/len(dates):.2f}",
                bisect_left(approved, end), denominator,
                f"{1000*len(rows)/denominator:.2f}" if denominator else "n/a")

    first = ph_day(loans[0][0])
    end = ph_day(loans[-1][0]) + DAY
    headers = ["PH period", "Days", "Loans", "Borrowers", "Principal PHP", "Loans/day",
               "Approved at period end", "Approved user-days", "Loans/1,000 approved user-days"]
    print("## Loan ledger by month and Monday-start week")
    month_starts = [date(2026, 9, 1), date(2026, 10, 1), date(2026, 11, 1), DEC, JAN, end]
    table(headers, [(f"{first:%Y-%m} (edge)", *metrics(first, first + DAY))] + [
        (f"{start:%Y-%m}" + (" (edge)" if start == JAN else ""), *metrics(start, stop))
        for start, stop in zip(month_starts, month_starts[1:])
    ])
    print("Matched calendar spans and an as-of-date check")
    table(headers, ((f"{a} to {b-DAY}", *metrics(a, b)) for a, b in (
        (DEC - 30 * DAY, DEC), (DEC, DEC + 30 * DAY),
        (DEC - 14 * DAY, DEC - WEEK), (DEC - WEEK, DEC), (DEC, DEC + WEEK),
        (date(2026, 11, 1), date(2026, 11, 8)),
        (DEC, DEC + 28 * DAY), (DEC + 28 * DAY, JAN),
        (DEC + 18 * DAY, DEC + 25 * DAY), (DEC + 25 * DAY, JAN)
    )))
    first_monday = SEP - SEP.weekday() * DAY
    weeks = (first_monday + n * WEEK for n in range(((end - first_monday).days + 6) // 7))
    table(headers[:1] + ["PH observed span"] + headers[1:],
          [(first - first.weekday() * DAY, str(first), *metrics(first, first + DAY))] + [
        (week, f"{max(week, SEP)} to {min(week + WEEK, end)-DAY}",
         *metrics(max(week, SEP), min(week + WEEK, end))) for week in weeks
    ])


def interval(values):
    mean = statistics.mean(values)
    radius = 1.96 * statistics.stdev(values) / math.sqrt(len(values))
    return f"{mean:.2f} [{mean-radius:.2f}, {mean+radius:.2f}]"


def cohort(loans, promo, attempts, promo_ids, approvals, start, stop, horizon, last_post):
    span = horizon * DAY
    first_delivery = {}
    prior = set()
    for ts, row in promo:
        if row["delivered"] != "1":
            continue
        day, user = ph_day(ts), row["client_id"]
        if day < start:
            prior.add(user)
        if start <= day < stop:
            first_delivery.setdefault(user, day)
    reached = sorted(first_delivery.items())
    eligible = [(user, d) for user, d in reached
                if d + span <= last_post and approvals.get(user, date.max) < d - 2 * span]
    available = sorted(set(approvals) - first_delivery.keys())
    rng = random.Random(3103)
    rng.shuffle(eligible)
    rng.shuffle(available)
    pairs = []
    for user, day in eligible:
        for i, control in enumerate(available):
            if approvals[control] < day - 2 * span:
                pairs.append((user, control, day))
                available.pop(i)
                break
    print(f"## Delivery cohort for {start} to {stop-DAY}, {horizon}-day windows")
    print(f"\nReached users: {len(reached):,}. Eligible reached users: {len(eligible):,}. "
          f"Unique matched pairs: {len(pairs):,}. Anchors: {min(d for _, _, d in pairs)} "
          f"through {max(d for _, _, d in pairs)}. "
          f"Prior promo delivery among matched recipients: {sum(a in prior for a, _, _ in pairs):,}. "
          f"Among comparators: {sum(b in prior for _, b, _ in pairs):,}.")
    events = defaultdict(Counter)
    for ts, row, _ in loans:
        events[row["client_id"]][ph_day(ts)] += 1

    other_campaigns = defaultdict(set)
    for ts, row in attempts:
        if row["delivered"] == "1" and row["campaign_id"] not in promo_ids:
            other_campaigns[row["client_id"]].add(ph_day(ts))
    def other_reach(user, anchor):
        return any(day in other_campaigns[user] for day in days(anchor + DAY, anchor + span + DAY))

    print(f"Delivered a non-promo campaign in the post window: "
          f"{sum(other_reach(a, d) for a, _, d in pairs):,} recipients and "
          f"{sum(other_reach(b, d) for _, b, d in pairs):,} comparators.")

    changes = []
    rows = []
    for label, lower, upper in (("Earlier pre", -2*horizon, -horizon),
                                ("Immediate pre", -horizon, 0), ("Post", 1, horizon+1)):
        rec = [sum(events[a][day] for day in days(d + lower*DAY, d + upper*DAY)) for a, _, d in pairs]
        con = [sum(events[b][day] for day in days(d + lower*DAY, d + upper*DAY)) for _, b, d in pairs]
        scale = 1000 / (upper - lower)
        gap = [(a-b)*scale for a, b in zip(rec, con)]
        changes.append(gap)
        rows.append((label, len(pairs)*(upper-lower), sum(rec), interval([n*scale for n in rec]),
                     sum(con), interval([n*scale for n in con]), interval(gap)))
    table(["Window", "User-days per group", "Recipient loans", "Recipient rate [95% CI]",
           "Comparator loans", "Comparator rate [95% CI]", "Paired gap [95% CI]"], rows)
    print(f"\nPre-period change in gap per 1,000 user-days (immediate pre less earlier pre): "
          f"{interval([b-a for a, b in zip(changes[0], changes[1])])}. "
          f"Descriptive change in gap (post less immediate pre): "
          f"{interval([b-a for a, b in zip(changes[1], changes[2])])}.")


def splits(loans, promo, approvals):
    reached_times = defaultdict(list)
    for ts, row in promo:
        if row["delivered"] == "1":
            reached_times[row["client_id"]].append(ts)
    seen = set()
    monthly = defaultdict(list)
    preapproval = Counter()
    for ts, row, php in loans:
        user = row["client_id"]
        tag = row["channel_attributed"]
        history = "repeat" if user in seen else "first observed"
        seen.add(user)
        day = ph_day(ts)
        month = str(day)[:7]
        approval = approvals.get(user)
        if approval is None or approval > day:
            preapproval[month] += 1
        times = reached_times[user]
        # Match any earlier delivery in (loan - 168h, loan], including same timestamp.
        pos = bisect_left(times, ts)
        paired = (pos < len(times) and times[pos] == ts) or (pos > 0 and ts - times[pos-1] < WEEK)
        attribution = {"organic": "organic", "promo_q4": "promo-attributed", "": "unknown"}.get(tag, "other campaign")
        monthly[month].append((user, attribution, history, paired, php))
    print("## Ledger attribution and borrower history")
    rows = []
    for month, items in sorted(monthly.items()):
        cuts = [(a, h) for a in ("organic", "promo-attributed", "other campaign", "unknown")
                for h in ("first observed", "repeat")]
        for attribution, history in cuts:
            subset = [(u, paired, php) for u, a, h, paired, php in items if (a, h) == (attribution, history)]
            if subset:
                rows.append((month, attribution, history, len(subset), len({u for u, _, _ in subset}),
                             f"{sum(php for _, _, php in subset):,.2f}", sum(p for _, p, _ in subset)))
    table(["PH month", "Ledger tag", "Borrower history", "Loans", "Borrowers", "Principal PHP",
           "Loan after delivered promo within 168h"], rows)
    table(["PH month", "Loans before approval day or with no approval date"], sorted(preapproval.items()))


def sensitivity(loans, approvals):
    prev = {}
    near = Counter()
    near_php = Counter()
    kept = Counter()
    for ts, row, php in loans:
        key = (row["client_id"], row["product"], php)
        month = str(ph_day(ts))[:7]
        if key in prev and ts - prev[key] <= timedelta(minutes=60):
            near[month] += 1
            near_php[month] += php
        else:
            kept[month] += 1
        prev[key] = ts
    print("## Sensitivity checks")
    table(["PH month", "Rows dropped in proximity sensitivity", "Principal PHP dropped", "Loans retained"],
          ((month, near[month], near_php[month], n) for month, n in sorted(kept.items())))
    for start, end in ((DEC - 30*DAY, DEC), (DEC, JAN)):
        exposure = sum(sum(a <= day for a in approvals.values()) for day in days(start, end))
        kept_n = sum(start <= ph_day(ts) < end and approvals.get(r["client_id"], date.max) <= ph_day(ts)
                     for ts, r, _ in loans)
        print(f"\nApproved-only numerator {start} to {end-DAY}: {kept_n} loans / {exposure} "
              f"approved user-days = {1000*kept_n/exposure:.2f} per 1,000.")


def main(root):
    profiles, loans, comms = load(root)
    approvals = {u: ph_day(ts) for u, row in profiles.items() if (ts := timestamp(row["approved_date"]))}
    by_day = defaultdict(list)
    for item in loans:
        by_day[ph_day(item[0])].append(item)
    periods(loans, by_day, sorted(approvals.values()))
    attempts = [(t, r) for t, r in comms if r["channel"] != "none"]
    promo_ids = {r["campaign_id"] for _, r in comms if r["program"] == "promo"}
    promo = [(t, r) for t, r in attempts if r["campaign_id"] in promo_ids]
    print("## Promo campaign timing")
    lines = []
    for campaign in sorted(promo_ids):
        rows = [(t, r) for t, r in promo if r["campaign_id"] == campaign]
        delivered = [(t, r) for t, r in rows if r["delivered"] == "1"]
        for scope, start, end in (("Full extract", date.min, date.max), ("December proxy", DEC, JAN),
                                  ("Late send burst", date(2026, 12, 26), JAN)):
            items = [(t, r) for t, r in rows if start <= ph_day(t) < end]
            success = [(t, r) for t, r in items if r["delivered"] == "1"]
            lines.append((campaign, scope, display(items[0][0]), display(items[-1][0]),
                          display(success[0][0]), display(success[-1][0]), len(items), len(success),
                          len({r["client_id"] for _, r in success})))
        first = rows[0][0]
        print(f"\n{campaign} has {sum(t < first and ph_day(t) >= SEP for t, _, _ in loans)} "
              f"ledger loans on or after September 1 before its first send, and {len(delivered)} delivered sends overall.")
    table(["Campaign", "Scope", "First attempt PH", "Last attempt PH", "First delivered PH",
           "Last delivered PH", "Attempts", "Delivered", "Reached users"], lines)
    table(["Campaign", "Variant", "No-send records"], (
        (*key, n) for key, n in Counter((r["campaign_id"], r["variant"])
                                       for _, r in comms if r["channel"] == "none").items()
    ))
    cohort(loans, promo, attempts, promo_ids, approvals, DEC, JAN, 7, date(2026, 12, 28))
    cohort(loans, promo, attempts, promo_ids, approvals, date(2026, 12, 26), JAN, 3, date(2026, 12, 31))
    splits(loans, promo, approvals)
    sensitivity(loans, approvals)
    print("## Daily ledger and promo sends")
    promo_day = defaultdict(list)
    for ts, row in promo:
        promo_day[ph_day(ts)].append((ts, row))
    detailed_dates = sorted(set(by_day) | promo_day.keys() | set(days(SEP, JAN + 3*DAY)))
    table(["PH date", "Loans/day", "Borrowers", "Principal PHP", "Promo attempts",
           "Delivered", "First attempt PH", "Last attempt PH"], (
        (day, len(by_day[day]) if day in by_day else "unobserved",
         len({r["client_id"] for _, r, _ in by_day[day]}) if day in by_day else "",
         f"{sum(p for _, _, p in by_day[day]):,.2f}" if day in by_day else "", len(promo_day[day]),
         sum(r["delivered"] == "1" for _, r in promo_day[day]),
         promo_day[day][0][0].astimezone(PH).strftime("%H:%M:%S") if promo_day[day] else "",
         promo_day[day][-1][0].astimezone(PH).strftime("%H:%M:%S") if promo_day[day] else "")
        for day in detailed_dates
    ))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    main(parser.parse_args().directory)
