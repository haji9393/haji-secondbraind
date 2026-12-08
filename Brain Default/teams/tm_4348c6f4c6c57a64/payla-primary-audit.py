"""PayLa primary audit v1.0, measurement rules v1.1. Emits aggregates only."""
import csv
import hashlib
import math
import sqlite3
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

import numpy as np

ROOT = Path(sys.argv[1]).expanduser()
WEEK = timedelta(days=7)
Z = 1.959963984540054
ARMS = ("A", "B", "control")
RNG = np.random.default_rng(20261208)


def read(name, required):
    path = ROOT / f"{name}.csv"
    with path.open(newline="") as stream:
        reader = csv.DictReader(stream)
        rows = [tuple(row.values()) for row in reader]
        columns = reader.fieldnames
    unique = [dict(zip(columns, values)) for values in dict.fromkeys(rows)]
    nulls = {key: sum(not row[key].strip() for row in unique) for key in required}
    print(f"- `{name}.csv`: {len(rows):,} raw rows, {len(unique):,} distinct rows. "
          f"Checked-field blanks {nulls}. SHA-256 `{hashlib.sha256(path.read_bytes()).hexdigest()}`.")
    assert not any(count for key, count in nulls.items() if key != "approved_date")
    return unique, rows, columns


def wilson(k, n):
    p = k / n
    denominator = 1 + Z**2 / n
    center = p + Z**2 / (2*n)
    half = Z * math.sqrt(p*(1-p)/n + Z**2/(4*n*n))
    return (center-half)/denominator, (center+half)/denominator


def summarize(counts):
    return len(counts), int(np.count_nonzero(counts)), int(sum(counts))


def bootstrap(counts):
    # Multinomial frequencies are equivalent to sampling clients with replacement.
    values, frequencies = np.unique(counts, return_counts=True)
    draws = RNG.multinomial(len(counts), frequencies/len(counts), size=10_000)
    return draws @ (values != 0) / len(counts), draws @ values / len(counts)


def interval(samples, multiplier=1, digits=2):
    return " to ".join(f"{value*multiplier:,.{digits}f}" for value in np.quantile(samples, [.025, .975]))


def diff_conversion(a, b):
    n, k, _ = summarize(a)
    m, j, _ = summarize(b)
    p, q = k/n, j/m
    al, ah = wilson(k, n)
    bl, bh = wilson(j, m)
    lower = p-q-math.hypot(p-al, bh-q)
    upper = p-q+math.hypot(ah-p, q-bl)
    pooled = (k+j)/(n+m)
    se = math.sqrt(pooled*(1-pooled)*(1/n+1/m))
    p_value = math.erfc(abs(p-q)/se/math.sqrt(2)) if se else 1
    return p-q, lower, upper, p_value


def compare(label, a, b, offer=300):
    n, k, loans = summarize(a)
    m, j, other_loans = summarize(b)
    borrowers_a, loans_a = bootstrap(a)
    _, loans_b = bootstrap(b)
    diff, lower, upper, p_value = diff_conversion(a, b)
    loan_delta = loans/n-other_loans/m
    per_user = 350*loan_delta-offer*k/n
    boot_loan = loans_a-loans_b
    boot_value = 350*boot_loan-offer*borrowers_a
    print(f"| {label} | {n:,} / {k:,} / {loans:,} | {m:,} / {j:,} / {other_loans:,} | "
          f"{diff*100:+.2f} [{lower*100:+.2f}, {upper*100:+.2f}] | "
          f"{loan_delta:+.4f} [{interval(boot_loan, digits=4)}] | "
          f"{per_user:+,.2f} [{interval(boot_value)}] | "
          f"{per_user*n:+,.2f} [{interval(boot_value, n)}] |")
    return p_value


def independent_sql(loaded, expected):
    db = sqlite3.connect(":memory:")
    for table, (_, rows, columns) in loaded.items():
        db.execute(f"CREATE TABLE {table} ({', '.join(c + ' TEXT' for c in columns)})")
        db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' for _ in columns)})", rows)
    result = db.execute("""
        WITH c AS (
          SELECT DISTINCT s.variant, s.client_id, s.send_ts
          FROM comms_log s
          JOIN (SELECT DISTINCT client_id FROM users) u USING (client_id)
          WHERE s.campaign_id = 'winback_nov'
            AND date(s.send_ts) >= '2026-11-01' AND date(s.send_ts) < '2026-12-01'
        ), per_client AS (
          SELECT c.variant, c.client_id, COUNT(DISTINCT t.loan_id) AS loans
          FROM c LEFT JOIN transactions t
            ON t.client_id = c.client_id AND CAST(t.principal AS REAL) > 0
            AND datetime(t.availed_ts) >= datetime(c.send_ts)
            AND datetime(t.availed_ts) < datetime(c.send_ts, '+7 days')
          GROUP BY c.variant, c.client_id
        )
        SELECT variant, COUNT(*), SUM(loans > 0), SUM(loans)
        FROM per_client GROUP BY variant ORDER BY variant
    """).fetchall()
    assert result == [(arm, *expected[arm]) for arm in ARMS], result
    n, _, _ = expected["A"]
    sql_value = db.execute("""
        SELECT 350.0 * (? - ? * 1.0 / ? * ?) - 300.0 * ?
    """, (result[0][3], result[1][3], result[1][1], n, result[0][2])).fetchone()[0]
    value = (350 * (expected["A"][2]/n - expected["B"][2]/expected["B"][0])
             - 300 * expected["A"][1]/n) * n
    assert math.isclose(value, sql_value, abs_tol=1e-8)
    print(f"SQLite from independently loaded raw rows reproduced (arm, assigned, borrowers, loans) "
          f"`{result}` and modeled contribution PHP {sql_value:,.2f}. "
          "Count discrepancies were zero and the contribution discrepancy was zero to cent precision.")


print("## Source and join checks\n")
loaded = {
    "users": read("users", ("client_id", "signup_date", "approved_date", "engaged_recency")),
    "transactions": read("transactions", ("client_id", "loan_id", "product", "principal", "availed_ts")),
    "comms_log": read("comms_log", ("send_id", "client_id", "campaign_id", "send_ts", "delivered")),
}
read("campaign_costs", ("channel", "cost_per_send_php"))
people = {row["client_id"]: row for row in loaded["users"][0]}
transactions = loaded["transactions"][0]
assert len(people) == len(loaded["users"][0])
assert len({row["loan_id"] for row in transactions}) == len(transactions)
assert all(row["client_id"] in people for row in transactions)
loans_by_client = defaultdict(list)
for loan in transactions:
    stamp = datetime.fromisoformat(loan["availed_ts"])
    assert stamp.tzinfo is None and not stamp.microsecond
    loans_by_client[loan["client_id"]].append((stamp, loan["product"], Decimal(loan["principal"])))

comms = loaded["comms_log"][0]
campaign = [row for row in comms if row["campaign_id"] == "winback_nov"]
send_keys = Counter(row["send_id"] for row in campaign)
assert set(row["variant"] for row in campaign) == set(ARMS)
assert all(sum(row["client_id"] in people for row in campaign if row["send_id"] == key) == 1
           for key, count in send_keys.items() if count > 1)
linked = [row for row in campaign if row["client_id"] in people]
assert len({row["client_id"] for row in linked}) == len(linked)
outside = Counter()
cohorts = defaultdict(list)
for row in linked:
    stamp = datetime.fromisoformat(row["send_ts"])
    assert stamp.tzinfo is None and not stamp.microsecond
    if (stamp.year, stamp.month) == (2026, 11):
        cohorts[row["variant"]].append((row["client_id"], stamp, row["delivered"] == "1"))
    else:
        outside[row["variant"]] += 1
assert [len(cohorts[arm]) for arm in ARMS] == [1290, 1354, 882]
assert outside == {arm: 1 for arm in ARMS}
earliest_loan = min(stamp for records in loans_by_client.values() for stamp, _, _ in records)
latest_loan = max(stamp for records in loans_by_client.values() for stamp, _, _ in records)
print(f"- {len(people):,} unique profiles and {len(transactions):,} unique loan IDs. "
      f"Loan-to-profile join kept {len(transactions):,} rows with zero orphans.")
print(f"- Campaign rows by arm before profile join {dict(Counter(r['variant'] for r in campaign))}, "
      f"after profile join {dict(Counter(r['variant'] for r in linked))}. "
      f"{sum(n>1 for n in send_keys.values())} send IDs had competing client IDs, each with one profile match. "
      "No repeat clients or cross-arm labels among matched campaign rows. One non-November send per arm.")
print(f"- Transaction timestamps run from {earliest_loan} to {latest_loan}. "
      f"The last included observation window ends {max(s for rows in cohorts.values() for _, s, _ in rows)+WEEK}. "
      "Included cutoffs precede the last recorded loan. Extract completeness and timezone are unverified.")
print(f"- Transaction count at midnight {sum(not (s.hour or s.minute or s.second) for rows in loans_by_client.values() for s, _, _ in rows):,}.")
other = defaultdict(list)
for row in comms:
    if row["campaign_id"] != "winback_nov" and row["delivered"] == "1" and row["channel"] != "none":
        other[row["client_id"]].append(datetime.fromisoformat(row["send_ts"]))


def existing(client, stamp):
    return all(people[client][field] and datetime.fromisoformat(people[client][field]) < stamp
               for field in ("signup_date", "approved_date"))


def eligible(arm, *, calendar=False, products=None, select=None, closed=False, after_signup=False):
    counts = []
    for client, stamp, delivered in cohorts[arm]:
        if select and not select(client, stamp, delivered):
            continue
        count = 0
        for loan_stamp, product, principal in loans_by_client[client]:
            if principal <= 0 or (products and product not in products):
                continue
            if after_signup and loan_stamp < datetime.fromisoformat(people[client]["signup_date"]):
                continue
            if calendar:
                within = stamp.date() <= loan_stamp.date() <= (stamp+WEEK).date()
            else:
                within = stamp <= loan_stamp < stamp+WEEK or (closed and loan_stamp == stamp+WEEK)
            count += within
        counts.append(count)
    return np.array(counts, dtype=int)


primary = {arm: eligible(arm) for arm in ARMS}
for arm in ARMS:
    rows = cohorts[arm]
    prior = sum(any(t < stamp for t, _, _ in loans_by_client[client]) for client, stamp, _ in rows)
    exposures = sum(any(stamp <= t < stamp+WEEK for t in other[client]) for client, stamp, _ in rows)
    start = sum(t == stamp and p > 0 for client, stamp, _ in rows for t, _, p in loans_by_client[client])
    end = sum(t == stamp+WEEK and p > 0 for client, stamp, _ in rows for t, _, p in loans_by_client[client])
    pre_signup = sum(stamp <= t < stamp+WEEK and p > 0 and t < datetime.fromisoformat(people[client]["signup_date"])
                     for client, stamp, _ in rows for t, _, p in loans_by_client[client])
    print(f"- {arm} has {sum(d for _, _, d in rows):,} delivered, {prior:,} prior borrowers, "
          f"{sum(datetime.fromisoformat(people[c]['signup_date']) > s for c, s, _ in rows):,} signups after send, "
          f"{exposures:,} exposed to another delivered campaign in-window, and {pre_signup:,} qualifying loans before recorded signup. "
          f"Exactly at start/end there were {start}/{end} positive loans.")

print("\n## Primary metrics\n")
print("| Arm | Assigned | Borrowers | Loans | Conversion % (95% CI) | Loans/user (95% CI) | Loans/borrower |")
print("|---|---:|---:|---:|---:|---:|---:|")
for arm in ARMS:
    counts = primary[arm]
    n, k, loans = summarize(counts)
    lower, upper = wilson(k, n)
    _, loan_samples = bootstrap(counts)
    print(f"| {arm} | {n:,} | {k:,} | {loans:,} | {100*k/n:.2f} [{100*lower:.2f}, {100*upper:.2f}] | "
          f"{loans/n:.4f} [{interval(loan_samples, digits=4)}] | {loans/k:.3f} |")

print("\n## Comparisons and sensitivities\n")
print("Each cell with counts gives assigned / borrowers / loans. Contribution totals scale to the first arm's scenario denominator. "
      "The product restriction also restricts modeled cashback eligibility. February scenarios assume the same new outcome in each arm.\n")
print("| Scenario | First arm | Second arm | Conversion difference, pp (95% CI) | Loans/user difference (95% CI) | PHP/user (95% CI) | PHP total (95% CI) |")
print("|---|---:|---:|---:|---:|---:|---:|")
p_value = compare("Primary A vs B", primary["A"], primary["B"])
variants = [
    ("Existing customers", {"select": lambda c, s, d: existing(c, s)}),
    ("Calendar dates 0 to 7 inclusive", {"calendar": True}),
    ("Exclude loans before recorded signup", {"after_signup": True}),
    ("Cash and wallet loans only", {"products": {"cash_loan", "wallet_loan"}}),
    ("Delivered only", {"select": lambda c, s, d: d}),
    ("No other delivered campaign", {"select": lambda c, s, d: not any(s <= t < s+WEEK for t in other[c])}),
]
for label, kwargs in variants:
    compare(label, eligible("A", **kwargs), eligible("B", **kwargs))
assert all(np.array_equal(primary[arm], eligible(arm, closed=True)) for arm in ARMS)
for label, k in (("February users each have zero loans", 0), ("February users each have one loan", 1)):
    compare(label, np.append(primary["A"], k), np.append(primary["B"], k))
compare("A vs control, context only", primary["A"], primary["control"])
compare("B vs control, context only", primary["B"], primary["control"], offer=0)

print(f"\nPrimary conversion test two-sided p = {p_value:.6g}. "
      "Including the exact 168-hour end produced identical per-client results in all three arms.")
print("\nAll observed send dates are shown below. Timing varies within each date.\n")
days = sorted({stamp.date() for arm in ("A", "B") for _, stamp, _ in cohorts[arm]})
print("| Send date | A assigned / borrowers / loans | B assigned / borrowers / loans |")
print("|---|---:|---:|")
for day in days:
    counts = [summarize(eligible(arm, select=lambda c, s, d: s.date() == day)) for arm in ("A", "B")]
    print(f"| {day} | {' / '.join(map(str, counts[0]))} | {' / '.join(map(str, counts[1]))} |")

print("\n### Recorded engagement\n")
segments = sorted({people[client]["engaged_recency"] for arm in ("A", "B") for client, _, _ in cohorts[arm]})
print("| Engagement | A assigned / borrowers / loans | B assigned / borrowers / loans | A conversion | B conversion | A loans/user | B loans/user | Pooled weight |")
print("|---|---:|---:|---:|---:|---:|---:|---:|")
n_a = len(primary["A"])
pool = n_a + len(primary["B"])
weighted = {arm: np.zeros(2) for arm in ("A", "B")}
weighted_boot = {arm: np.zeros((2, 10000)) for arm in weighted}
for segment in segments:
    groups = {arm: eligible(arm, select=lambda c, s, d: people[c]["engaged_recency"] == segment)
              for arm in weighted}
    weight = sum(map(len, groups.values())) / pool
    figures = {arm: summarize(values) for arm, values in groups.items()}
    conversion = {arm: k/n for arm, (n, k, loans) in figures.items()}
    loan_rates = {arm: loans/n for arm, (n, k, loans) in figures.items()}
    for arm in weighted:
        weighted[arm] += weight*np.array([conversion[arm], loan_rates[arm]])
        weighted_boot[arm] += weight*np.array(bootstrap(groups[arm]))
    a, b = ("/".join(map(str, figures[arm])) for arm in weighted)
    print(f"| {segment} | {a} | {b} | {conversion['A']:.2%} | {conversion['B']:.2%} | "
          f"{loan_rates['A']:.4f} | {loan_rates['B']:.4f} | {weight:.2%} |")
delta = weighted["A"]-weighted["B"]
weighted_draws = weighted_boot["A"]-weighted_boot["B"]
weighted_value = 350*delta[1]-300*weighted["A"][0]
weighted_boot_value = 350*weighted_draws[1]-300*weighted_boot["A"][0]
print(f"\nAt the fixed pooled mix, A and B conversion are {weighted['A'][0]:.2%} and {weighted['B'][0]:.2%}. "
      f"Loans per user are {weighted['A'][1]:.4f} and {weighted['B'][1]:.4f}. "
      f"A minus B is {100*delta[0]:+.2f} pp (95% CI {interval(weighted_draws[0], 100)}) "
      f"and {delta[1]:+.4f} loans/user (95% CI {interval(weighted_draws[1], digits=4)}). "
      f"Modeled contribution is PHP {weighted_value:+,.2f}/user (95% CI {interval(weighted_boot_value)}), "
      f"or PHP {weighted_value*n_a:+,.2f} on A's cohort size (95% CI {interval(weighted_boot_value, n_a)}). "
      "These intervals resample clients within arm and stratum with fixed weights.")

print("\n## Contribution bridge and independent reproduction\n")
_, k_a, l_a = summarize(primary["A"])
n_b, _, l_b = summarize(primary["B"])
additional_loans = l_a-n_a*l_b/n_b
print(f"A had {l_a:,} loans versus {n_a*l_b/n_b:,.2f} at B's observed rate scaled to A's cohort, "
      f"a difference of {additional_loans:+,.2f}. At PHP 350/loan this gives PHP {350*additional_loans:+,.2f} "
      f"before modeled cashback of PHP {300*k_a:,.2f} ({k_a:,} borrowers × PHP 300). "
      "Actual payouts are unverified. The cost file contains sending tariffs, which are excluded under v1.1.\n")
print(f"The observed loan difference covers PHP {350*additional_loans/k_a:,.2f} per A borrower "
      f"at break-even, or requires PHP {300*k_a/additional_loans:,.2f} margin per differential loan "
      "at PHP 300 cashback, holding observed borrowing fixed.\n")
independent_sql(loaded, {arm: summarize(counts) for arm, counts in primary.items()})
print(f"\nPython {sys.version.split()[0]}, NumPy {np.__version__}, SQLite {sqlite3.sqlite_version}.")
