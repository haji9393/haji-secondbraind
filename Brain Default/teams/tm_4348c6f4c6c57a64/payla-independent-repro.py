"""Independent reproduction of the PayLa winback_nov A/B totals (part d).

Written from payla-measurement-rules.md v1.1 only. Shares no code with part c.
Source CSVs are opened read-only. The only file written is OUT_JSON.

Run: python3 -I payla-independent-repro.py <source_dir> <out_json>
"""
import csv
import hashlib
import json
import math
import random
import sys
import tempfile
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

MARGIN, CASHBACK = 350, 300
SEED, RESAMPLES = 20261208, 10_000
EXPECTED = {"A": 1290, "B": 1354, "control": 882}
Z95 = 1.959963984540054


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def ts(value):
    return datetime.fromisoformat(value.strip()) if value.strip() else None


def load(src):
    users = {r["client_id"]: r for r in read(src / "users.csv")}
    loans = defaultdict(dict)  # client -> loan_id -> (time, product)
    for r in read(src / "transactions.csv"):
        if float(r["principal"]) > 0:
            loans[r["client_id"]][r["loan_id"]] = (ts(r["availed_ts"]), r["product"])

    people, seen_rows, clients, send_ids = [], set(), set(), set()
    for r in read(src / "comms_log.csv"):
        key = tuple(r.values())
        if r["campaign_id"] != "winback_nov" or key in seen_rows:
            continue
        seen_rows.add(key)
        if r["client_id"] not in users:
            continue
        if r["client_id"] in clients or r["send_id"] in send_ids:
            raise SystemExit("Stop: repeated client or send ID after cleaning")
        clients.add(r["client_id"])
        send_ids.add(r["send_id"])
        u = users[r["client_id"]]
        people.append({
            "arm": r["variant"], "send": ts(r["send_ts"]),
            "delivered": float(r["delivered"] or 0) == 1,
            "engaged": u["engaged_recency"],
            "signup": ts(u["signup_date"]), "approved": ts(u["approved_date"]),
            "loans": list(loans[r["client_id"]].values()),
        })
    november = [p for p in people if (p["send"].year, p["send"].month) == (2026, 11)]
    return november, Counter(p["arm"] for p in people if p not in november)


def count_168h(p, products=None):
    end = p["send"] + timedelta(hours=168)
    return sum(p["send"] <= t < end and (products is None or prod in products)
               for t, prod in p["loans"])


def count_calendar(p):
    day = p["send"].date()
    return sum(day <= t.date() <= day + timedelta(days=7) for t, _ in p["loans"])


def arm_stats(counts):
    n, borrowers, loans = len(counts), sum(c > 0 for c in counts), sum(counts)
    p, z2 = borrowers / n, Z95 ** 2
    mid = (p + z2 / (2 * n)) / (1 + z2 / n)
    half = Z95 * math.sqrt(p * (1 - p) / n + z2 / (4 * n * n)) / (1 + z2 / n)
    return {"assigned": n, "borrowers": borrowers, "loans": loans, "conversion": p,
            "wilson95": [mid - half, mid + half], "loans_per_user": loans / n,
            "loans_per_borrower": loans / borrowers if borrowers else None}


def net(loans_x, borrowers_x, n_x, loans_y, n_y, cashback):
    return MARGIN * (loans_x / n_x - loans_y / n_y) * n_x - cashback * borrowers_x


def percentile95(values):
    values = sorted(values)
    return [values[int(0.025 * len(values))], values[int(0.975 * len(values)) - 1]]


def compare(xs, ys, cashback=CASHBACK):
    """X minus Y. Cashback is charged to X borrowers only."""
    if not xs or not ys:
        return None
    x, y = arm_stats(xs), arm_stats(ys)
    n, m, px, py = x["assigned"], y["assigned"], x["conversion"], y["conversion"]
    (lx, ux), (ly, uy) = x["wilson95"], y["wilson95"]
    d = px - py
    pooled = (x["borrowers"] + y["borrowers"]) / (n + m)
    se = math.sqrt(pooled * (1 - pooled) * (1 / n + 1 / m))
    rng, d_loans, d_net = random.Random(SEED), [], []
    for _ in range(RESAMPLES):
        rx, ry = rng.choices(xs, k=n), rng.choices(ys, k=m)
        sx, sy = sum(rx), sum(ry)
        d_loans.append(sx / n - sy / m)
        d_net.append(net(sx, n - rx.count(0), n, sy, m, cashback))
    return {
        "x": x, "y": y, "conversion_diff": d,
        "newcombe95": [d - math.hypot(px - lx, uy - py), d + math.hypot(ux - px, py - ly)],
        "p_value": math.erfc(abs(d / se) / math.sqrt(2)) if se else None,
        "loans_per_user_diff": x["loans_per_user"] - y["loans_per_user"],
        "loans_per_user_diff_boot95": percentile95(d_loans),
        "incremental_loans": (x["loans_per_user"] - y["loans_per_user"]) * n,
        "modeled_cashback_php": cashback * x["borrowers"],
        "contribution_php": net(x["loans"], x["borrowers"], n, y["loans"], m, cashback),
        "contribution_boot95": percentile95(d_net),
    }


def weighted(people):
    """Both arms weighted to the pooled A+B engagement mix, normal 95% intervals."""
    cells = defaultdict(list)
    for p in people:
        if p["arm"] in "AB":
            cells[p["engaged"], p["arm"]].append(count_168h(p))
    levels = sorted({e for e, _ in cells})
    total = sum(map(len, cells.values()))
    n_a = sum(len(cells[e, "A"]) for e in levels)
    if any(len(cells[e, a]) < 2 for e in levels for a in "AB"):
        return None
    values = {
        "conversion": lambda c, a: float(c > 0),
        "loans_per_user": lambda c, a: c,
        "contribution_php": lambda c, a: n_a * (MARGIN * c - (CASHBACK if a == "A" and c else 0)),
    }
    out = {}
    for name, f in values.items():
        mean, var = {"A": 0.0, "B": 0.0}, 0.0
        for e in levels:
            w = sum(len(cells[e, a]) for a in "AB") / total
            for a in "AB":
                v = [f(c, a) for c in cells[e, a]]
                mu = sum(v) / len(v)
                mean[a] += w * mu
                var += w * w * sum((i - mu) ** 2 for i in v) / (len(v) - 1) / len(v)
        d, half = mean["A"] - mean["B"], Z95 * math.sqrt(var)
        out[name] = {"A": mean["A"], "B": mean["B"], "diff": d, "normal95": [d - half, d + half]}
    return out


def analyse(src, expected):
    people, dropped = load(src)
    sizes = Counter(p["arm"] for p in people)
    if dict(sizes) != expected:
        raise SystemExit(f"Stop: cohort {dict(sizes)} does not match rules {expected}")

    def arm(name, keep=lambda p: True, count=count_168h):
        return [count(p) for p in people if p["arm"] == name and keep(p)]

    def ab(**kw):
        return compare(arm("A", **kw), arm("B", **kw))

    a, b, c = arm("A"), arm("B"), arm("control")
    return {
        "non_november_clients_dropped": dict(dropped),
        "primary_A_vs_B": compare(a, b),
        "engagement_strata": {e: ab(keep=lambda p, e=e: p["engaged"] == e)
                              for e in sorted({p["engaged"] for p in people})},
        "engagement_weighted": weighted(people),
        "existing_customers": ab(keep=lambda p: bool(
            p["signup"] and p["approved"] and max(p["signup"], p["approved"]) < p["send"])),
        "calendar_window": ab(count=count_calendar),
        "cash_and_wallet_only": ab(count=lambda p: count_168h(p, {"cash_loan", "wallet_loan"})),
        "delivered_only": ab(keep=lambda p: p["delivered"]),
        "february_as_non_borrowers": compare(a + [0], b + [0]),
        "february_as_one_loan_borrowers": compare(a + [1], b + [1]),
        "context_A_vs_control": compare(a, c),
        "context_B_vs_control": compare(b, c, cashback=0),
    }


def self_test():
    """Tiny made-up dataset with hand-worked answers, run before real data."""
    users = "client_id,signup_date,approved_date,engaged_recency\n" + "".join(
        f"{i},2026-06-01 00:00,2026-06-01 00:00,x\n" for i in ("a1", "a2", "b1", "b2", "c1"))
    loans = ("loan_id,client_id,product,principal,availed_ts\n"
             "1,a1,cash_loan,10,2026-11-03 09:00\n"      # at send: counts
             "2,a1,bnpl_merchant,10,2026-11-10 08:59\n"  # last minute: counts
             "3,a2,cash_loan,10,2026-11-10 09:00\n"      # exactly 168h: out, calendar in
             "4,a2,cash_loan,0,2026-11-04 09:00\n"       # zero principal: out
             "5,b1,wallet_loan,10,2026-11-05 00:00\n"    # counts
             "6,b2,cash_loan,10,2026-11-03 00:00\n")     # before send: out, calendar in
    row = "{0},{1},winback_nov,{2},2026-11-03 09:00,1\n"
    comms = "send_id,client_id,campaign_id,variant,send_ts,delivered\n" + "".join(
        row.format(*r) for r in (("s1", "a1", "A"), ("s1", "a1", "A"), ("s1", "orphan", "A"),
                                 ("s2", "a2", "A"), ("s3", "b1", "B"), ("s4", "b2", "B"),
                                 ("s5", "c1", "control")))
    with tempfile.TemporaryDirectory() as d:
        for name, text in (("users", users), ("transactions", loans), ("comms_log", comms)):
            Path(d, name + ".csv").write_text(text, encoding="utf-8")
        r = analyse(Path(d), {"A": 2, "B": 2, "control": 1})
    p = r["primary_A_vs_B"]
    got = [p["x"]["borrowers"], p["x"]["loans"], p["y"]["borrowers"], p["y"]["loans"],
           p["contribution_php"], r["calendar_window"]["x"]["loans"],
           r["calendar_window"]["y"]["loans"], r["cash_and_wallet_only"]["x"]["loans"]]
    want = [1, 2, 1, 1, 50, 3, 2, 1]  # 350 x (2/2 - 1/2) x 2 - 300 x 1 = 50
    if got != want:
        raise SystemExit(f"Stop: self-test got {got}, expected {want}")


def main():
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    if src.resolve() in out.resolve().parents:
        raise SystemExit("Stop: output must be outside the source folder")
    self_test()
    result = {"rules": "v1.1", "self_test": "passed", "sha256": {
        n: hashlib.sha256((src / n).read_bytes()).hexdigest()
        for n in ("users.csv", "transactions.csv", "comms_log.csv")}}
    result.update(analyse(src, EXPECTED))
    text = json.dumps(result, indent=2)
    out.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
