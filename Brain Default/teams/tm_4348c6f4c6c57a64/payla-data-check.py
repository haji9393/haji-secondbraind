"""PayLa source audit v1. Prints aggregate diagnostics only."""
import csv
import hashlib
import sqlite3
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

root = Path(sys.argv[1]).expanduser()
day7 = timedelta(days=7)

def load(name, key):
    path = root / (name + ".csv")
    with path.open(newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        columns = reader.fieldnames
    unique = list({tuple(r.values()): r for r in rows}.values())
    keys = Counter(r[key] for r in unique)
    print(name, len(rows), len(unique), len(keys), "conflicting keys",
          sum(n > 1 for n in keys.values()), hashlib.sha256(path.read_bytes()).hexdigest())
    print("columns", columns, "blanks", {c: sum(not r[c].strip() for r in rows) for c in columns})
    for c in set(columns) & {"signup_date", "approved_date", "first_availment_date",
                             "availed_ts", "due_date", "send_ts"}:
        values = [datetime.fromisoformat(r[c]) for r in rows if r[c]]
        print(c, min(values), max(values), "unoffset", sum(v.tzinfo is None for v in values),
              "midnight", sum(not (v.hour or v.minute or v.second) for v in values),
              "top timestamp frequencies", Counter(values).most_common(4))
    return unique

users = load("users", "client_id")
loans = load("transactions", "loan_id")
people = {r["client_id"]: r for r in users}
by_client = defaultdict(list)
for row in loans:
    by_client[row["client_id"]].append(datetime.fromisoformat(row["availed_ts"]))
print("loan orphans", sum(r["client_id"] not in people for r in loans),
      "orphan clients", len(by_client.keys() - people.keys()), "users without loans",
      len(people.keys() - by_client.keys()), "loan distinct clients", len(by_client))
print("loans joined inner and left", sum(len(by_client[k]) for k in by_client.keys() & people.keys()),
      sum(max(1, len(by_client.get(k, []))) for k in people))
print("loan products", Counter(r["product"] for r in loans),
      "nonpositive principal", sum(float(r["principal"]) <= 0 for r in loans),
      "duplicate client/time/product excess", len(loans) - len({
          (r["client_id"], r["availed_ts"], r["product"]) for r in loans}),
      "due before avail", sum(r["due_date"] < r["availed_ts"] for r in loans),
      "loans before signup", sum(r["client_id"] in people and r["availed_ts"] < people[r["client_id"]]["signup_date"] for r in loans))
comms = load("comms_log", "send_id")
test = [r for r in comms if r["campaign_id"] == "winback_nov"]
all_arms = defaultdict(set)
delivered_arms = defaultdict(set)
other = defaultdict(list)
for r in comms:
    if r["campaign_id"] == "winback_nov":
        all_arms[r["client_id"]].add(r["variant"])
        if r["delivered"] == "1" and r["channel"] != "none":
            delivered_arms[r["client_id"]].add(r["variant"])
    elif r["channel"] != "none" and r["delivered"] == "1":
        other[r["client_id"]].append((datetime.fromisoformat(r["send_ts"]), r["campaign_id"]))
print("comms orphan clients/rows", len({r["client_id"] for r in comms} - people.keys()),
      sum(r["client_id"] not in people for r in comms))
print("test arm overlap", Counter(tuple(sorted(a)) for a in all_arms.values()),
      "delivered A+B", sum({"A","B"} <= a for a in delivered_arms.values()))
send_counts = Counter(r["send_id"] for r in comms)
test_send_rows = defaultdict(list)
for r in test:
    test_send_rows[r["send_id"]].append(r)
conflicts = [rows for rows in test_send_rows.values() if len(rows) > 1]
print("conflicting send IDs in campaign", len(conflicts),
      "test rows with globally conflicting send IDs", sum(send_counts[r["send_id"]] > 1 for r in test),
      "changed fields", Counter(tuple(k for k in rows[0] if len({r[k] for r in rows}) > 1) for rows in conflicts),
      "profile links per conflicting key", Counter(sum(r["client_id"] in people for r in rows) for rows in conflicts))
cutoffs = [max(v for values in by_client.values() for v in values), datetime(2026, 12, 8)]
for arm in ("A", "B", "control"):
    rows = [r for r in test if r["variant"] == arm]
    anchors = {}
    for r in rows:
        key = r["client_id"]
        stamp = datetime.fromisoformat(r["send_ts"])
        anchors[key] = min(stamp, anchors.get(key, stamp))
    print(arm, "rows/clients", len(rows), len(anchors), "earliest/latest anchors",
          min(anchors.values()), max(anchors.values()), "repeat clients", sum(n>1 for n in Counter(r["client_id"] for r in rows).values()),
          "orphan rows/clients", sum(r["client_id"] not in people for r in rows), len(anchors.keys()-people.keys()),
          "channel/delivery", Counter((r["channel"], r["delivered"]) for r in rows),
          "cutoff eligible counts", [sum(v+day7 <= c for v in anchors.values()) for c in cutoffs],
          "future anchors", sum(v >= datetime(2026,12,9) for v in anchors.values()),
          "midnight anchors", sum(not (v.hour or v.minute or v.second) for v in anchors.values()))
    present = {k:v for k,v in anchors.items() if k in people}
    pre_groups = Counter()
    for k, ts in present.items():
        u = people[k]
        for field in ("signup_date", "approved_date", "first_availment_date"):
            pre_groups[field] += bool(u[field] and datetime.fromisoformat(u[field]) < ts)
        pre_groups["transaction prior"] += any(v < ts for v in by_client.get(k, []))
        pre_groups["prior signal disagreement"] += (
            bool(u["first_availment_date"] and datetime.fromisoformat(u["first_availment_date"]) < ts)
            != any(v < ts for v in by_client.get(k, [])))
    print("baseline matched", len(present), pre_groups)
    nov = [v for v in present.values() if (v.year, v.month) == (2026, 11)]
    print("November profile-linked anchors", len(nov), min(nov), max(nov))
    for field in ("acquisition_channel", "device_os", "region", "product_first",
                  "segment_current", "engaged_recency", "is_delinquent", "opted_out", "uninstalled"):
        print(field, Counter(people[k][field] for k in present))
    for k in ("credit_limit",):
        print(k, sum(float(people[i][k]) for i in present)/len(present))
    print("other delivered campaign overlap any time", sum(bool(other.get(k)) for k in anchors))
    in_window = {k:{campaign for v,campaign in other.get(k, []) if ts <= v < ts+day7}
                 for k,ts in anchors.items()}
    print("other delivered campaign overlap 7d", sum(bool(v) for v in in_window.values()),
          Counter(c for campaigns in in_window.values() for c in campaigns))

with (root / "campaign_costs.csv").open(newline="") as file:
    costs = csv.DictReader(file)
    print("cost schedule", costs.fieldnames, sum(1 for _ in costs))

db = sqlite3.connect(":memory:")
for table, cols, rows in [
    ("u", "client TEXT", [(r["client_id"],) for r in users]),
    ("t", "client TEXT, loan TEXT", [(r["client_id"],r["loan_id"]) for r in loans]),
    ("c", "client TEXT, arm TEXT", [(r["client_id"],r["variant"]) for r in test]),
]:
    db.execute(f"CREATE TABLE {table} ({cols})")
    placeholders = ",".join("?" for _ in rows[0])
    db.executemany(f"INSERT INTO {table} VALUES ({placeholders})", rows)
for query in (
    "SELECT count(*),count(DISTINCT u.client),count(t.loan) FROM u LEFT JOIN t USING (client)",
    "SELECT count(*) FROM t LEFT JOIN u USING (client) WHERE u.client IS NULL",
    "SELECT arm,count(*),count(DISTINCT client) FROM c GROUP BY arm",
    "SELECT count(*) FROM (SELECT client FROM c WHERE arm IN ('A','B') GROUP BY client HAVING count(DISTINCT arm)=2)",
):
    print("independent SQL", query, db.execute(query).fetchall())
