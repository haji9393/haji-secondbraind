#!/usr/bin/env python3
"""Independent recalculation of the three PayLa claims. Standard library only.

Usage: python3 -I payla-claims-recalc.py /Users/haji/Downloads/Payla
Reads the CSVs, prints tables, writes nothing.
Rules: payla-measurement-rules.md v1.1 (claim 1), payla-claims-data-check.md v1.0 (claims 2, 3).
"""
import bisect
import collections
import csv
import math
import pathlib
import random
import sys
from datetime import date, datetime, timedelta

SRC = pathlib.Path(sys.argv[1])
H168 = timedelta(hours=168)
PH = timedelta(hours=8)
Z = 1.959963984540054
Counter, defaultdict = collections.Counter, collections.defaultdict


def rows(name):
    with open(SRC / name, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def ts(s):
    return datetime.fromisoformat(s)


def title(s):
    print("\n## " + s)


def pct(n, d):
    return f"{n:,}/{d:,} = {100 * n / d:.2f}%" if d else "n/a"


# ---------- load and clean ----------
users = {u["client_id"]: u for u in rows("users.csv")}

loans = []
for t in rows("transactions.csv"):
    t["p"] = float(t["principal"])
    if t["p"] > 0:
        t["t"] = ts(t["availed_ts"])
        loans.append(t)
assert len({t["loan_id"] for t in loans}) == len(loans)
loans.sort(key=lambda t: (t["t"], t["loan_id"]))
LAST = loans[-1]["t"]
by_client = defaultdict(list)
for t in loans:
    by_client[t["client_id"]].append(t)
times = {c: [t["t"] for t in v] for c, v in by_client.items()}

raw = rows("comms_log.csv")
uniq = list({tuple(r.values()): r for r in raw}.values())
known = [r for r in uniq if r["client_id"] in users]
ids = Counter(r["send_id"] for r in known)
sends = [r for r in known if ids[r["send_id"]] == 1]
for r in sends:
    r["t"] = ts(r["send_ts"])
    r["u"] = users[r["client_id"]]
    r["flag"] = int(float(r["converted_7d"] or 0))


def in_window(c, start, end):
    v = times.get(c, [])
    return by_client[c][bisect.bisect_left(v, start):bisect.bisect_left(v, end)] if v else []


for r in sends:
    r["n"] = len(in_window(r["client_id"], r["t"], r["t"] + H168))
    r["led"] = int(r["n"] > 0)
real = [r for r in sends if r["channel"] != "none"]
mature = [r for r in real if r["t"] + H168 <= LAST]

title("Cleaning")
print(f"users {len(users)}; loans>0 {len(loans)}; comms raw {len(raw)}, exact-dedup {len(uniq)}, "
      f"clean {len(sends)}, real {len(real)}, mature {len(mature)}; last loan {LAST} UTC")


# ---------- statistics ----------
def wilson(x, n):
    p = x / n
    d = 1 + Z * Z / n
    m = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return m - h, m + h


def newcombe(x1, n1, x2, n2):
    p1, p2 = x1 / n1, x2 / n2
    (l1, u1), (l2, u2) = wilson(x1, n1), wilson(x2, n2)
    d = p1 - p2
    return d, d - math.hypot(p1 - l1, u2 - p2), d + math.hypot(u1 - p1, p2 - l2)


def show_diff(label, t):
    print(f"{label}: {100 * t[0]:+.2f} pp (95% CI {100 * t[1]:+.2f} to {100 * t[2]:+.2f})")


def weighted_diff(rs, side, hi, lo, strata, hit):
    """hi minus lo rate, both weighted to the pooled mix of strata present on both sides."""
    cell = defaultdict(lambda: {hi: [0, 0], lo: [0, 0]})
    for r in rs:
        s = side(r)
        if s in (hi, lo):
            c = cell[strata(r)][s]
            c[0] += hit(r)
            c[1] += 1
    ok = [c for c in cell.values() if c[hi][1] and c[lo][1]]
    tot = sum(c[hi][1] + c[lo][1] for c in ok)
    out, var = [], 0.0
    for s in (hi, lo):
        e = 0.0
        for c in ok:
            w = (c[hi][1] + c[lo][1]) / tot
            x, n = c[s]
            e += w * x / n
            var += w * w * (x / n) * (1 - x / n) / n
        out.append(e)
    d = out[0] - out[1]
    return out[0], out[1], (d, d - Z * math.sqrt(var), d + Z * math.sqrt(var))


# ---------- claim 1 ----------
title("Claim 1: winback_nov, ledger, 168 hours from send")
wb = [r for r in sends if r["campaign_id"] == "winback_nov" and (r["t"].year, r["t"].month) == (2026, 11)]
arm = {v: [r for r in wb if r["variant"] == v] for v in ("A", "B", "control")}
assert [len(arm[v]) for v in ("A", "B", "control")] == [1290, 1354, 882], {k: len(v) for k, v in arm.items()}
assert len({r["client_id"] for r in wb}) == len(wb)
print("arm, engagement: users | borrowers | loans | flag rate")
for v, rs in arm.items():
    for e in ("all", "recent", "lapsed"):
        s = [r for r in rs if e in ("all", r["u"]["engaged_recency"])]
        b = sum(r["led"] for r in s)
        lo, hi = wilson(b, len(s))
        print(f"{v}, {e}: {len(s)} | {pct(b, len(s))} (CI {100*lo:.2f} to {100*hi:.2f}) | "
              f"{sum(r['n'] for r in s)} | {pct(sum(r['flag'] for r in s), len(s))}")
B = {v: sum(r["led"] for r in rs) for v, rs in arm.items()}
L = {v: sum(r["n"] for r in rs) for v, rs in arm.items()}
N = {v: len(rs) for v, rs in arm.items()}
for a, b in (("A", "B"), ("A", "control"), ("B", "control")):
    show_diff(f"{a} minus {b}, raw ledger", newcombe(B[a], N[a], B[b], N[b]))
for e in ("recent", "lapsed"):
    sa, sb = ([r for r in arm[v] if r["u"]["engaged_recency"] == e] for v in "AB")
    show_diff(f"A minus B, {e}", newcombe(sum(r["led"] for r in sa), len(sa), sum(r["led"] for r in sb), len(sb)))
ab = arm["A"] + arm["B"]
wa, wbr, d = weighted_diff(ab, lambda r: r["variant"], "A", "B", lambda r: r["u"]["engaged_recency"], lambda r: r["led"])
print(f"engagement-weighted ledger A {100*wa:.2f}%, B {100*wbr:.2f}%")
show_diff("A minus B, weighted ledger", d)
wa, wbr, d = weighted_diff(ab, lambda r: r["variant"], "A", "B", lambda r: r["u"]["engaged_recency"], lambda r: r["flag"])
print(f"engagement-weighted flag A {100*wa:.2f}%, B {100*wbr:.2f}%")
show_diff("A minus B, weighted flag", d)
for v in arm:
    c = Counter((r["flag"], r["led"]) for r in arm[v])
    print(f"{v} flag/ledger: both {c[1,1]}, flag only {c[1,0]}, ledger only {c[0,1]}, neither {c[0,0]}")


def money(la, ba, lb):
    return 350 * (la / N["A"] - lb / N["B"]) * N["A"] - 300 * ba


rng = random.Random(20261208)
pa, pb = [r["n"] for r in arm["A"]], [r["n"] for r in arm["B"]]
sims = []
for _ in range(10000):
    s = rng.choices(pa, k=len(pa))
    sims.append(money(sum(s), len(s) - s.count(0), sum(rng.choices(pb, k=len(pb)))))
sims.sort()
print(f"net money A minus B: PHP {money(L['A'], B['A'], L['B']):,.0f} "
      f"(bootstrap 95% CI {sims[249]:,.0f} to {sims[9749]:,.0f}); per A user {money(L['A'], B['A'], L['B'])/N['A']:.2f}")

# ---------- claim 2 ----------
title("Claim 2: by device_os, per send")
OSES = sorted({u["device_os"] for u in users.values()})
osf = lambda r: r["u"]["device_os"]


def os_table(label, rs):
    print(label)
    for o in OSES:
        s = [r for r in rs if osf(r) == o]
        if s:
            print(f"  {o or '(blank)'}: flag {pct(sum(r['flag'] for r in s), len(s))} | "
                  f"ledger {pct(sum(r['led'] for r in s), len(s))} | clients {len({r['client_id'] for r in s})}")


def os_compare(label, rs):
    os_table(label, rs)
    for h in ("flag", "led"):
        i, a = ([r[h] for r in rs if osf(r) == o] for o in ("iOS", "Android"))
        if i and a:
            show_diff(f"  iOS minus Android {h}, sends treated as independent", newcombe(sum(i), len(i), sum(a), len(a)))


push = [r for r in mature if r["channel"] == "push"]
os_compare("push, mature windows", push)
os_compare("all real sends, mature windows", mature)
os_table("push, all clean sends", [r for r in real if r["channel"] == "push"])
os_table("all real, all clean sends", real)
for ch in sorted({r["channel"] for r in mature}):
    os_table(f"channel {ch}, mature", [r for r in mature if r["channel"] == ch])
for pr in sorted({r["program"] for r in mature}):
    os_table(f"program {pr}, mature", [r for r in mature if r["program"] == pr])
for v in ("A", "B", "control"):
    os_table(f"winback {v}", arm[v])
os_table("winback A+B", ab)
for e in ("recent", "lapsed"):
    os_table(f"winback A+B {e}", [r for r in ab if r["u"]["engaged_recency"] == e])
    os_table(f"push {e}, mature", [r for r in push if r["u"]["engaged_recency"] == e])

print("like for like, push, ledger and flag: iOS and Android weighted to the same mix")
MIX = {
    "program": lambda r: r["program"],
    "engagement": lambda r: r["u"]["engaged_recency"],
    "segment": lambda r: r["u"]["segment_current"],
    "product": lambda r: r["u"]["product_first"],
    "program+engagement+segment+product": lambda r: (r["program"], r["u"]["engaged_recency"], r["u"]["segment_current"], r["u"]["product_first"]),
}
for k, f in MIX.items():
    for h in ("led", "flag"):
        i, a, d = weighted_diff(push, osf, "iOS", "Android", f, lambda r: r[h])
        show_diff(f"  {k}, {h}: iOS {100*i:.2f}%, Android {100*a:.2f}%", d)

print("client-clustered interval, push, iOS minus Android (1,000 client resamples)")
for h in ("led", "flag"):
    per = {}
    for o in ("iOS", "Android"):
        c = defaultdict(lambda: [0, 0])
        for r in push:
            if osf(r) == o:
                c[r["client_id"]][0] += r[h]
                c[r["client_id"]][1] += 1
        per[o] = list(c.values())
    est = []
    for _ in range(1000):
        q = {}
        for o, v in per.items():
            s = rng.choices(v, k=len(v))
            q[o] = sum(x[0] for x in s) / sum(x[1] for x in s)
        est.append(q["iOS"] - q["Android"])
    est.sort()
    print(f"  {h}: {100*est[24]:+.2f} to {100*est[974]:+.2f} pp")

print("user level, whole base")
for o in OSES:
    us = [c for c, u in users.items() if u["device_os"] == o]
    print(f"  {o or '(blank)'}: clients with any loan {pct(sum(c in by_client for c in us), len(us))}; "
          f"recent {pct(sum(users[c]['engaged_recency'] == 'recent' for c in us), len(us))}; "
          f"uninstalled {pct(sum(users[c]['uninstalled'] == 'True' for c in us), len(us))}; "
          f"opted out {pct(sum(users[c]['opted_out'] == 'True' for c in us), len(us))}")
print("flag vs ledger agreement, push, mature")
for o in OSES:
    c = Counter((r["flag"], r["led"]) for r in push if osf(r) == o)
    print(f"  {o or '(blank)'}: both {c[1,1]}, flag only {c[1,0]}, ledger only {c[0,1]}; "
          f"ledger conversions the flag caught {pct(c[1,1], c[1,1] + c[0,1])}")
print("push delivery, click fields and sends to uninstalled or opted-out profiles, all clean sends")
for o in OSES:
    s = [r for r in real if r["channel"] == "push" and osf(r) == o]
    print(f"  {o or '(blank)'}: delivered {pct(sum(float(r['delivered']) == 1 for r in s), len(s))}; "
          f"open captured {pct(sum(r['opened'] != '' for r in s), len(s))}; "
          f"click captured {pct(sum(r['clicked'] != '' for r in s), len(s))}; "
          f"clicked=1 {sum(r['clicked'] not in ('', '0', '0.0') for r in s)}; "
          f"uninstalled {pct(sum(r['u']['uninstalled'] == 'True' for r in s), len(s))}; "
          f"opted out {pct(sum(r['u']['opted_out'] == 'True' for r in s), len(s))}")

print("search: cuts whose iOS/Android rates round to 10.8/6.0")
pops = {"raw-clean all rows": sends, "real": real, "mature": mature, "winback": wb, "winback A+B": ab}
dims = ["channel", "program", "variant", "delivered", "opened", "clicked"]
udims = ["engaged_recency", "segment_current", "product_first", "region", "acquisition_channel", "opted_out", "uninstalled", "is_delinquent"]
hits = 0
tested = 0
for pn, rs in pops.items():
    keyf = [(x, (lambda r, x=x: r[x])) for x in dims] + [(x, (lambda r, x=x: r["u"][x])) for x in udims]
    keyf.append(("PH month", lambda r: (r["t"] + PH).strftime("%Y-%m")))
    combos = [("all", lambda r: "")] + keyf + [
        (f"{a[0]}*{b[0]}", (lambda r, a=a, b=b: (a[1](r), b[1](r)))) for i, a in enumerate(keyf) for b in keyf[i + 1:]]
    for cn, f in combos:
        g = defaultdict(lambda: [0, 0, 0])
        for r in rs:
            c = g[(f(r), osf(r))]
            c[0] += 1
            c[1] += r["flag"]
            c[2] += r["led"]
        for k in {x[0] for x in g}:
            i, a = g.get((k, "iOS")), g.get((k, "Android"))
            if i and a:
                for j, m in ((1, "flag"), (2, "ledger")):
                    tested += 1
                    if round(100 * i[j] / i[0], 1) == 10.8 and round(100 * a[j] / a[0], 1) == 6.0:
                        hits += 1
                        print(f"  {pn} / {cn}={k} / {m}: iOS {i[j]}/{i[0]}, Android {a[j]}/{a[0]}")
print(f"  {hits} matches in {tested} cuts")

# ---------- claim 3 ----------
title("Claim 3: ledger in UTC+8")
phd = lambda t: (t + PH).date()
for t in loans:
    t["d"] = phd(t["t"])
seen = set()
for t in loans:
    t["first"] = t["client_id"] not in seen
    seen.add(t["client_id"])
print("month: loans | borrowers | principal | per day observed | organic | promo_q4 attributed | first-observed borrower loans | stamped 00:00 UTC")
m = defaultdict(list)
for t in loans:
    m[t["d"].strftime("%Y-%m")].append(t)
for k, v in sorted(m.items()):
    print(f"{k}: {len(v)} | {len({t['client_id'] for t in v})} | {sum(t['p'] for t in v):,.0f} | "
          f"{len(v)/len({t['d'] for t in v}):.1f} | {sum(t['channel_attributed']=='organic' for t in v)} | "
          f"{sum(t['channel_attributed']=='promo_q4' for t in v)} | {sum(t['first'] for t in v)} | "
          f"{sum(t['t'].hour == t['t'].minute == 0 for t in v)}")
promo = [r for r in real if r["program"] == "promo"]
first = min(r["t"] for r in promo)
last = max(r["t"] for r in promo)
print(f"promo: {len(promo)} sends to {len({r['client_id'] for r in promo})} clients, first {first+PH}, last {last+PH} (PH)")
pday = Counter(phd(r["t"]) for r in promo)
aday = Counter(phd(r["t"]) for r in real)
signups = sorted(phd(ts(u["signup_date"])) for u in users.values())
dd = defaultdict(list)
for t in loans:
    dd[t["d"]].append(t)
print("day: loans | borrowers | principal | organic | 00:00 UTC loans | promo sends | all sends | users signed up to date | loans per 1,000 users")
day = date(2026, 11, 1)
while day <= loans[-1]["d"]:
    v = dd[day]
    base = bisect.bisect_right(signups, day)
    print(f"{day}: {len(v)} | {len({t['client_id'] for t in v})} | {sum(t['p'] for t in v):,.0f} | "
          f"{sum(t['channel_attributed']=='organic' for t in v)} | {sum(t['t'].hour == t['t'].minute == 0 for t in v)} | "
          f"{pday[day]} | {aday[day]} | {base} | {1000*len(v)/base:.2f}")
    day += timedelta(days=1)
before = [t for t in loans if t["t"] < first]
after = [t for t in loans if t["t"] >= first]
span = (loans[-1]["d"] - phd(first)).days + 1
print(f"before first promo send: {len(before)} loans on {len({t['d'] for t in before})} date(s) "
      f"({sorted({str(t['d']) for t in before})[:5]}); after: {len(after)} loans / {span} days = {len(after)/span:.1f} per day")
got = {r["client_id"] for r in promo}
for lab, g in (("ever promo recipient", got), ("never", set(users) - got)):
    b4 = sum(t["client_id"] in g for t in before)
    af = sum(t["client_id"] in g for t in after)
    print(f"  {lab}: {len(g)} clients; before {b4} loans ({b4/len(g):.4f}/client); after {af} ({af/len(g):.4f}/client)")
