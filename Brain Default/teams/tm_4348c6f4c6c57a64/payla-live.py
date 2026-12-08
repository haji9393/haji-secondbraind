"""BillEase synthetic assignment. Run: python3 payla-live.py (standard library only)."""
import argparse
from bisect import bisect_left
from collections import Counter, defaultdict
import csv
from datetime import date, datetime, timedelta
import gzip
from math import sqrt
from pathlib import Path
from statistics import mean, variance

DATA_FOLDER = Path("/Users/haji/Downloads/Payla")
MARGIN = 350.0
CASHBACK = 300.0
WINDOW_DAYS = 7
CASHBACK_DAYS = 7  # Change only if the offer terms change.
SEND_COSTS = {}  # Optional overrides, e.g. {"sms": 0.70}. Defaults to campaign_costs.csv.
ARMS = ("A", "B", "control")
DEVICES = ("iOS", "Android")
MANILA = timedelta(hours=8)  # Modern Philippine dates in this extract.
Z = 1.959964


def read_rows(folder, name):
    path = folder / name
    reader = gzip.open if path.suffix == ".gz" else open
    with reader(path, "rt", newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def load(folder):
    profiles = read_rows(folder, "users.csv")
    users = {r["client_id"]: r for r in profiles}
    loans = read_rows(folder, "transactions.csv")
    if len(users) != len(profiles) or len({r["loan_id"] for r in loans}) != len(loans):
        raise ValueError("Duplicate user or loan key")
    if any(r["client_id"] not in users for r in loans):
        raise ValueError("Unmatched ledger client")
    raw = read_rows(folder, "comms_log.csv.gz")
    unique = [dict(fields) for fields in dict.fromkeys(tuple(r.items()) for r in raw)]
    matched = [r for r in unique if r["client_id"] in users]
    by_id = Counter(r["send_id"] for r in matched)
    sends = [r for r in matched if by_id[r["send_id"]] == 1]
    for row in sends:
        row["anchor"] = datetime.fromisoformat(row["send_ts"])
    positive = [r for r in loans if float(r["principal"]) > 0]
    ledger = defaultdict(list)
    for row in positive:
        row["event"] = datetime.fromisoformat(row["availed_ts"])
        ledger[row["client_id"]].append(row["event"])
    for stamps in ledger.values():
        stamps.sort()
    costs = {r["channel"]: float(r["cost_per_send_php"])
             for r in read_rows(folder, "campaign_costs.csv")}
    costs.update(SEND_COSTS)
    costs["none"] = 0
    print(f"Source counts | users {len(users)} | comms {len(raw)} > {len(unique)} > "
          f"{len(matched)} > {len(sends)} | ledger {len(loans)} > {len(positive)} positive")
    print(f"PHP per attempt | {costs}")
    return users, sends, positive, ledger, costs


def count_window(index, row, days):
    stamps = index.get(row["client_id"], [])
    start = row["anchor"]
    return bisect_left(stamps, start + timedelta(days=days)) - bisect_left(stamps, start)


def share(rows, field):
    return mean(r[field] for r in rows)


def wilson(p, n):
    denominator = 1 + Z**2 / n
    center = (p + Z**2 / (2*n)) / denominator
    radius = Z * sqrt(p*(1-p)/n + Z**2/(4*n*n)) / denominator
    return center-radius, center+radius


def difference(left, right):
    p, q = share(left, "borrow"), share(right, "borrow")
    low_p, high_p = wilson(p, len(left))
    low_q, high_q = wilson(q, len(right))
    gap = p-q
    low = gap - sqrt((p-low_p)**2 + (high_q-q)**2)
    high = gap + sqrt((high_p-p)**2 + (q-low_q)**2)
    return gap, low, high


def fmt_pp(result):
    gap, low, high = result
    return f"{100*gap:+.2f} [{100*low:+.2f}, {100*high:+.2f}]"


def winback(args, users, sends, loans, ledger, costs):
    end = max(r["event"] for r in loans)
    campaign = [r for r in sends if r["campaign_id"] == "winback_nov"]
    if len({r["client_id"] for r in campaign}) != len(campaign):
        raise ValueError("Winback assignment is not one row per client")
    overlap = defaultdict(list)
    for row in sends:
        if row["campaign_id"] != "winback_nov" and row["channel"] != "none" and row["delivered"] == "1":
            overlap[row["client_id"]].append(row["anchor"])
    for stamps in overlap.values():
        stamps.sort()
    groups = {arm: [] for arm in ARMS}
    for row in campaign:
        if row["anchor"] + timedelta(days=max(args.window, args.cashback_days)) > end:
            continue
        client, arm = row["client_id"], row["variant"]
        profile = users[client]
        count = count_window(ledger, row, args.window)
        payout = arm == "A" and count_window(ledger, row, args.cashback_days) > 0
        groups[arm].append({
            "borrow": int(count > 0), "loans": count, "payout": int(payout),
            "flag": int(row["converted_7d"]), "cost": costs[row["channel"]],
            "other": int(count_window(overlap, row, args.window) > 0),
            "delivered": int(row["delivered"]), "recency": profile["engaged_recency"],
            "ios": int(profile["device_os"] == "iOS"),
            "risk": int(profile["is_delinquent"] == "True"),
            "limit": float(profile["credit_limit"]),
            "score": args.margin * (count > 0) - args.cashback * payout - costs[row["channel"]],
        })
    print(f"\nCLAIM 1 / WINBACK | log-assigned users, including failed delivery | "
          f"{len(campaign)-sum(map(len, groups.values()))} incomplete windows excluded")
    print("Arm | N | Borrowers | Rate | Loans | Frontend 7d | Paid | PHP/send | Other delivery")
    for arm, rows in groups.items():
        print(f"{arm} | {len(rows)} | {sum(r['borrow'] for r in rows)} | {share(rows, 'borrow'):.2%} | "
              f"{sum(r['loans'] for r in rows)} | {share(rows, 'flag'):.2%} | "
              f"{sum(r['payout'] for r in rows)} | {share(rows, 'cost'):.4f} | "
              f"{sum(r['other'] for r in rows)}/{len(rows)}")
    for arm in ("A", "B"):
        delivered = [r for r in groups[arm] if r["delivered"]]
        print(f"{arm} delivered-only frontend 7d | {sum(r['flag'] for r in delivered)}/{len(delivered)} "
              f"({share(delivered, 'flag'):.2%})")
    print("Snapshot balance | Recent | iOS | Delinquent | Mean credit limit")
    for arm, rows in groups.items():
        print(f"{arm} | {mean(r['recency'] == 'recent' for r in rows):.1%} | {share(rows, 'ios'):.1%} | "
              f"{share(rows, 'risk'):.1%} | {share(rows, 'limit'):.0f}")
    comparisons = (("A", "control"), ("B", "control"), ("A", "B"))
    print("Comparison | Lift pp [95% CI] | Net PHP/1k [95% CI] | Net at lift CI ends*")
    for a, b in comparisons:
        left, right = groups[a], groups[b]
        lift, low, high = difference(left, right)
        net = 1000 * (share(left, "score") - share(right, "score"))
        radius = 1000 * Z * sqrt(sum(variance(r["score"] for r in rows)/len(rows)
                                     for rows in (left, right)))
        # Hold comparator rate and costs fixed. Payout follows A conversion only for the same window.
        slope = args.margin - (args.cashback if a == "A" and args.window == args.cashback_days else 0)
        print(f"{a}-{b} | {fmt_pp((lift, low, high))} | {net:+,.0f} "
              f"[{net-radius:+,.0f}, {net+radius:+,.0f}] | "
              f"{net+1000*slope*(low-lift):+,.0f} to {net+1000*slope*(high-lift):+,.0f}")
    print("* At lower/upper lift ends, fixed comparator and costs. Payout rate fixed if windows differ.")
    a = groups["A"]
    for comparator in ("control", "B"):
        b = groups[comparator]
        same_window = args.window == args.cashback_days
        slope = args.margin - args.cashback if same_window else args.margin
        cost_gap = share(a, "cost") - share(b, "cost")
        numerator = args.margin * share(b, "borrow") + cost_gap
        if not same_window:
            numerator += args.cashback * share(a, "payout")
        threshold = numerator / slope if slope > 0 else None
        result = f"{threshold:.2%}" if threshold is not None else "no increasing-rate threshold"
        if threshold is not None and threshold > 1:
            result += " (infeasible)"
        print(f"A break-even vs {comparator} | {result}"
              f"{'' if same_window else ' at observed payout rate'}")
    print("Recency | A borrowers/N | B borrowers/N | Control borrowers/N | A-B pp [95% CI] | "
          "A-control pp [95% CI] | B-control pp [95% CI]")
    adjusted = 0
    adjusted_variance = 0
    for recency in sorted({r["recency"] for rows in groups.values() for r in rows}):
        strata = {arm: [r for r in rows if r["recency"] == recency] for arm, rows in groups.items()}
        counts = [f"{sum(r['borrow'] for r in s)}/{len(s)} ({share(s, 'borrow'):.2%})" if s else "n/a"
                  for s in strata.values()]
        gaps = [fmt_pp(difference(strata[x], strata[y])) if strata[x] and strata[y] else "n/a"
                for x, y in (("A", "B"), ("A", "control"), ("B", "control"))]
        print(" | ".join([recency, *counts, *gaps]))
        left, right = strata["A"], strata["B"]
        if left and right:
            weight = (len(left)+len(right))/(len(groups["A"])+len(groups["B"]))
            adjusted += weight * (share(left, "borrow") - share(right, "borrow"))
            adjusted_variance += weight**2 * sum(share(s, "borrow")*(1-share(s, "borrow"))/len(s)
                                                for s in (left, right))
    radius = Z * sqrt(adjusted_variance)
    print(f"A-B at pooled A/B recency mix (pp) | {fmt_pp((adjusted, adjusted-radius, adjusted+radius))}")
    print("Decision | Snapshot recency imbalance and other sends make a raw causal ranking unsafe.")


def devices(args, users, sends, loans, ledger):
    end = max(r["event"] for r in loans)
    attempts = [r for r in sends if r["channel"] != "none"]
    candidates = {
        "BNPL-first delivered, all dates": [r for r in attempts if r["delivered"] == "1"
                                           and users[r["client_id"]]["product_first"] == "bnpl_merchant"],
        "November attempts, snapshot opted_out=False": [
            r for r in attempts if (r["anchor"] + MANILA).strftime("%Y-%m") == "2026-11"
            and users[r["client_id"]]["opted_out"] == "False"],
    }
    print("\nCLAIM 2 / DEVICE | Different filters reproduce the rounded frontend headline")
    for label, rows in candidates.items():
        figures = []
        for os in DEVICES:
            subset = [r for r in rows if users[r["client_id"]]["device_os"] == os]
            hits = sum(r["converted_7d"] == "1" for r in subset)
            figures.append(f"{os} {hits}/{len(subset)} ({hits/len(subset):.3%})")
        print(f"{label} | {' | '.join(figures)}")
    print(f"Comparable attempts | Ledger uses {args.window}d. Disagreement always uses 7d.")
    print("Scope | OS | Attempts | Flag 7d | Ledger | Flag-only 7d | Ledger-only 7d | "
          "Delivery | Opens blank | Clicks blank | Recent | Active | BNPL-first")
    for scope in ("all", "push"):
        cells = defaultdict(Counter)
        for os in DEVICES:
            rows = [r for r in attempts if users[r["client_id"]]["device_os"] == os
                    and r["anchor"] + timedelta(days=max(args.window, 7)) <= end
                    and (scope == "all" or r["channel"] == scope)]
            n = len(rows)
            stats = Counter()
            for r in rows:
                u = users[r["client_id"]]
                flag = r["converted_7d"] == "1"
                match = count_window(ledger, r, 7) > 0
                outcome = match if args.window == 7 else count_window(ledger, r, args.window) > 0
                stats.update({"flag": flag, "outcome": outcome, "flag-only": flag and not match,
                              "ledger-only": match and not flag, "delivered": r["delivered"] == "1",
                              "opens blank": r["opened"] == "", "clicks blank": r["clicked"] == "",
                              "recent": u["engaged_recency"] == "recent",
                              "active": u["segment_current"] == "Active",
                              "BNPL": u["product_first"] == "bnpl_merchant"})
                cell = (r["channel"], r["program"], u["product_first"], u["engaged_recency"],
                        u["segment_current"], min(int(float(u["credit_limit"]) // 5000), 2))
                cells[cell][(os, "n")] += 1
                cells[cell][(os, "k")] += outcome
            print(f"{scope} | {os} | {n} | {stats['flag']/n:.2%} | {stats['outcome']/n:.2%} | "
                  f"{stats['flag-only']} | {stats['ledger-only']} | " +
                  " | ".join(f"{stats[key]/n:.2%}" for key in
                             ("delivered", "opens blank", "clicks blank", "recent", "active", "BNPL")))
        common = [c for c in cells.values() if all(c[os, "n"] for os in DEVICES)]
        total = sum(sum(c[os, "n"] for os in DEVICES) for c in common)
        gap = sum(sum(c[os, "n"] for os in DEVICES) *
                  (c["iOS", "k"]/c["iOS", "n"] - c["Android", "k"]/c["Android", "n"])
                  for c in common) / total
        print(f"{scope} | Common-mix iOS minus Android {100*gap:+.2f} pp ({total:,} attempts)")
    print("Decision | No verified push-vs-no-push holdout by OS. This does not identify incremental lift.")


def december(users, sends, loans):
    print("\nCLAIM 3 / DECEMBER | Synthetic extract, Manila dates | Positive ledger loans")
    loan_days = Counter((r["event"] + MANILA).date() for r in loans)
    promo = [r for r in sends if r["campaign_id"] == "promo_q4" and r["channel"] != "none"]
    promo_days = Counter((r["anchor"] + MANILA).date() for r in promo)
    months = sorted({d.strftime("%Y-%m") for d in loan_days | promo_days})
    print("Month | Loans | Promo attempts")
    for month in months:
        print(f"{month} | {sum(n for d,n in loan_days.items() if d.strftime('%Y-%m') == month)} | "
              f"{sum(n for d,n in promo_days.items() if d.strftime('%Y-%m') == month)}")
    print(f"First logged promo attempt (PH) | {min(r['anchor'] for r in promo)+MANILA}")
    dec1 = date(2026, 12, 1)
    dates = [dec1 + timedelta(days=i) for i in range(31)]
    weeks = defaultdict(list)
    for day in dates:
        weeks[day - timedelta(days=day.weekday())].append(day)
    print("December days in Monday-start week | Loans | Loans/day | Promo attempts")
    for days in weeks.values():
        total = sum(loan_days[d] for d in days)
        print(f"{days[0]} to {days[-1]} | {total} | {total/len(days):.2f} | {sum(promo_days[d] for d in days)}")
    print("December day | Loans | Promo attempts  (two dates per row)")
    daily = [f"{d.day:02d} | {loan_days[d]:3d} | {promo_days[d]:4d}" for d in dates]
    for i in range(0, 16):
        print(daily[i] + (f"     {daily[i+16]}" if i+16 < len(daily) else ""))
    burst_start, burst_end = date(2026, 12, 26), date(2026, 12, 28)
    reached = {r["client_id"] for r in promo if r["delivered"] == "1"
               and burst_start <= (r["anchor"] + MANILA).date() <= burst_end}
    before = burst_start - timedelta(days=6)
    after = burst_start + timedelta(days=6)
    eligible = {client for client, u in users.items() if u["approved_date"]
                and (datetime.fromisoformat(u["approved_date"]) + MANILA).date() < before}
    books = defaultdict(Counter)
    for row in loans:
        day = (row["event"] + MANILA).date()
        books[row["client_id"]][day] += 1
    print("Approved before Dec 20 | N | Loans Dec 20-25 / 26-31 | Loans per 1k user-days pre / post")
    for label, group in (("Burst delivery", eligible & reached), ("No burst delivery", eligible - reached)):
        pre, post = [sum(books[c][start+timedelta(days=i)] for c in group for i in range(6))
                     for start in (before, burst_start)]
        print(f"{label} | {len(group)} | {pre} / {post} | "
              f"{1000*pre/(6*len(group)):.2f} / {1000*post/(6*len(group)):.2f}")
    first_week = [sum(loan_days[date(2026, month, day)] for day in range(1, 8)) for month in (11, 12)]
    markers = Counter(r["campaign_id"] for r in sends if r["channel"] == "none")
    print(f"As-of check, first seven days | Nov {first_week[0]} | Dec {first_week[1]}")
    print(f"No-send markers | {dict(markers)}")
    print("Decision | Growth began before the late-December burst. Promo impact remains unverified.")


def channel_mix(mix):
    print("\nCHANNEL MIX | Gap vs push in same-window loan incidence per attempt (pp)")
    print("Channel | Raw, all | Raw, shared cells | Program weighted | Program + month + profile weighted | Shared attempts")
    for channel in sorted(mix.keys() - {"push"}):
        left, right = mix[channel], mix["push"]
        common = left.keys() & right.keys()

        def rate(cells):
            return sum(k for n, k in cells) / sum(n for n, k in cells)

        raw = rate(left.values()) - rate(right.values())
        if not common:
            print(f"{channel} | {100*raw:+.2f} | n/a | n/a | n/a | 0")
            continue
        overlap = rate([left[c] for c in common]) - rate([right[c] for c in common])
        by_program = defaultdict(lambda: [0, 0, 0, 0])
        weighted = 0
        total = 0
        for cell in sorted(common):
            n, k = left[cell]
            m, j = right[cell]
            weighted += (n + m) * (k/n - j/m)
            total += n + m
            program = by_program[cell[0]]
            program[0] += n
            program[1] += k
            program[2] += m
            program[3] += j
        program_gap = sum((n+m)*(k/n-j/m) for n, k, m, j in by_program.values()) / total
        print(f"{channel} | {100*raw:+.2f} | {100*overlap:+.2f} | {100*program_gap:+.2f} | "
              f"{100*weighted/total:+.2f} | {total}")


def channels(args, users, sends, loans, ledger, costs):
    end = max(r["event"] for r in loans)
    window = timedelta(days=args.window)
    maturity = timedelta(days=max(args.window, 7))
    attempts = [r for r in sends if r["channel"] != "none"]
    all_attempts = Counter(r["channel"] for r in attempts)
    mature = [r for r in attempts if r["anchor"] + maturity <= end]
    books = defaultdict(list)
    for loan in sorted(loans, key=lambda r: (r["event"], r["loan_id"])):
        books[loan["client_id"]].append(loan)

    totals = defaultdict(Counter)
    mix = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    latest, last_touch, latest_flag = {}, {}, {}
    touch_channels = defaultdict(set)
    for row in sorted(mature, key=lambda r: (r["anchor"], r["send_id"])):
        client, channel, program = row["client_id"], row["channel"], row["program"]
        stamps = ledger.get(client, [])
        start = bisect_left(stamps, row["anchor"])
        stop = bisect_left(stamps, row["anchor"] + window)
        stop7 = bisect_left(stamps, row["anchor"] + timedelta(days=7))
        delivered = row["delivered"] == "1"
        flag = row["converted_7d"] == "1"
        # The flag has no loan ID. Use the earliest seven-day match to quantify repeat credit.
        if flag and start < stop7:
            latest_flag[books[client][start]["loan_id"]] = (channel, program)
        counts = {
            "attempts": 1, "delivered": delivered, "flag": flag, "flag_failed": flag and not delivered,
            "flag_only": flag and start == stop7, "ledger_only": not flag and start < stop7,
            "open_blank": row["opened"] == "", "click_blank": row["clicked"] == "",
            "delivered_pairs": (stop-start) if delivered else 0,
        }
        for key in ((channel, ""), (channel, program)):
            totals[key].update(counts)
        u = users[client]
        cell = (program, (row["anchor"] + MANILA).strftime("%Y-%m"), u["engaged_recency"],
                u["segment_current"], u["product_first"], u["device_os"])
        mix[channel][cell][0] += 1
        mix[channel][cell][1] += start < stop
        if delivered:
            for loan in books[client][start:stop]:
                loan_id = loan["loan_id"]
                latest[loan_id] = (channel, program)
                if row["campaign_id"] == loan["channel_attributed"] and row["campaign_id"] not in ("", "organic"):
                    last_touch[loan_id] = (channel, program)
                    touch_channels[loan_id].add(channel)

    for name, credits in (("ledger", latest), ("touch", last_touch), ("flag_unique", latest_flag)):
        for channel, program in credits.values():
            totals[channel, ""][name] += 1
            totals[channel, program][name] += 1

    print(f"\nTASK 3 / CHANNELS | {args.window}d ledger window, 7d frontend flag | "
          f"{len(mature)} / {len(attempts)} attempts with both windows ending by {end} UTC")
    print("ATTRIBUTED | Unique loans per attribution rule; the two loan columns overlap")
    print("Channel | Program | Sends | Delivery | PHP send cost | Flags 7d | Window loans | "
          "Last-touch loans | PHP/last-touch loan | PHP after send cost at last-touch volume*")
    for (channel, program), row in sorted(totals.items(), key=lambda item: (bool(item[0][1]), item[0])):
        n = row["attempts"]
        spend = costs[channel] * n
        touch = row["touch"]
        cost_per_loan = f"{spend/touch:.2f}" if touch else "n/a"
        print(f"{channel} | {program or 'All'} | {n} | {row['delivered']/n:.2%} | {spend:.2f} | "
              f"{row['flag']} | {row['ledger']} | {touch} | {cost_per_loan} | "
              f"{args.margin*touch-spend:.2f}")
    print("* Attribution-only illustration, before offer payouts or overhead. The PHP margin applies to incremental loans.")

    print("\nINCREMENTAL | Channel-specific randomization and holdout are unverified for every channel")
    print("Channel | Program | Incremental loans / net PHP | Break-even incremental loans/1k sends (send cost only)")
    for channel, program in sorted(totals, key=lambda key: (bool(key[1]), key)):
        threshold = f"{1000*costs[channel]/args.margin:.3f}" if args.margin else "n/a"
        print(f"{channel} | {program or 'All'} | Unmeasured | {threshold}")
    print("Control markers are for winback only. A and B each span multiple channels.")
    print("No channel has proven incremental value.")

    print("\nTRACKING | Same 7d reconciliation on attempts regardless of delivery")
    print("Channel | All sends | PHP all sends | Opens blank | Clicks blank | Flag only | Ledger only | "
          "Flag on failed send | Flag matches after global dedup")
    for channel in sorted(all_attempts):
        row = totals[channel, ""]
        n = row["attempts"]
        opens = f"{row['open_blank']/n:.2%}" if n else "n/a"
        clicks = f"{row['click_blank']/n:.2%}" if n else "n/a"
        print(f"{channel} | {all_attempts[channel]} | {all_attempts[channel]*costs[channel]:.2f} | "
              f"{opens} | {clicks} | {row['flag_only']} | {row['ledger_only']} | {row['flag_failed']} | "
              f"{row['flag_unique']}")
    overall = sum((row for (_, program), row in totals.items() if not program), Counter())
    confirmed_flags = overall["flag"] - overall["flag_only"]
    campaign_labeled = sum(r["channel_attributed"] not in ("organic", "") for r in loans)
    print(f"Flags {overall['flag']} = {overall['flag_only']} without a 7d loan + "
          f"{confirmed_flags-len(latest_flag)} repeats under earliest-loan mapping + "
          f"{len(latest_flag)} distinct mapped loans.")
    print(f"Delivered send-loan pairs {overall['delivered_pairs']} > {len(latest)} unique window loans. "
          f"Campaign-labeled loans {campaign_labeled} > {len(last_touch)} reconstructable; "
          f"{sum(len(c) > 1 for c in touch_channels.values())} reconstructable loans have multiple candidate channels.")
    channel_mix(mix)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-folder", type=Path, default=DATA_FOLDER)
    parser.add_argument("--margin", type=float, default=MARGIN)
    parser.add_argument("--cashback", type=float, default=CASHBACK)
    parser.add_argument("--window", type=int, default=WINDOW_DAYS, help="ledger outcome days")
    parser.add_argument("--cashback-days", type=int, default=CASHBACK_DAYS, help="offer eligibility days")
    args = parser.parse_args()
    if min(args.window, args.cashback_days) < 1 or min(args.margin, args.cashback) < 0:
        parser.error("Windows must be positive, and money inputs nonnegative")
    print(f"PayLa live v1.1 | PHP {args.margin:g} margin | PHP {args.cashback:g} cashback | "
          f"{args.window}d outcome | {args.cashback_days}d payout")
    users, sends, loans, ledger, costs = load(args.data_folder)
    winback(args, users, sends, loans, ledger, costs)
    devices(args, users, sends, loans, ledger)
    december(users, sends, loans)
    channels(args, users, sends, loans, ledger, costs)


if __name__ == "__main__":
    main()
