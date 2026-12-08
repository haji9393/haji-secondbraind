"""PayLa claim 1 v1.0. Run with python3 payla-claim1.py <source_dir>."""
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path
import runpy
import sys


def fraction(k, n):
    return f"{k:,}/{n:,} ({k/n:.2%})" if n else "n/a (0 eligible)"


def reconcile(audit):
    cohorts = audit["cohorts"]
    primary = audit["primary"]
    comms = audit["comms"]
    send_by_client = {
        row["client_id"]: row for row in comms
        if row["campaign_id"] == "winback_nov" and row["client_id"] in audit["people"]
    }
    assert len(send_by_client) == sum(map(len, cohorts.values())) + sum(audit["outside"].values())
    print("\n## Reported-rate reconciliation")
    print("Arm | Denominator | Frontend positives/users | Ledger borrowers/users")
    print("--- | --- | ---: | ---:")
    contingency = {}
    for arm in audit["ARMS"]:
        cohort = cohorts[arm]
        outcomes = []
        for (client, stamp, delivered), loan_count in zip(cohort, primary[arm], strict=True):
            send = send_by_client[client]
            assert send["variant"] == arm and datetime.fromisoformat(send["send_ts"]) == stamp
            assert send["converted_7d"] in {"0", "1"}
            outcomes.append((send["converted_7d"] == "1", loan_count > 0, delivered, send["opened"]))
        for label, subset in (
            ("Assigned", outcomes),
            ("Delivered", [row for row in outcomes if row[2]]),
            ("Recorded opened", [row for row in outcomes if row[3] == "1"]),
        ):
            print(f"| {arm} | {label} | {fraction(sum(r[0] for r in subset), len(subset))} | "
                  f"{fraction(sum(r[1] for r in subset), len(subset))} |")
        contingency[arm] = Counter((flag, loan) for flag, loan, _, _ in outcomes)
        contingency[arm]["open_missing"] = sum(opened == "" for _, _, _, opened in outcomes)

    print("\nArm | Both positive | Flag only | Ledger only | Both negative | Disagree | Open missing")
    print("--- | ---: | ---: | ---: | ---: | ---: | ---:")
    for arm, cells in contingency.items():
        disagree = cells[True, False] + cells[False, True]
        print(f"| {arm} | {cells[True, True]} | {cells[True, False]} | {cells[False, True]} | "
              f"{cells[False, False]} | {fraction(disagree, len(cohorts[arm]))} | {cells['open_missing']} |")

    print("\nFrontend dashboard-like alternatives by arm (A, B, control)")
    raw_comms, columns = audit["loaded"]["comms_log"][1:]
    campaign_column = columns.index("campaign_id")
    raw_campaign = [dict(zip(columns, row)) for row in raw_comms
                    if row[campaign_column] == "winback_nov"]
    for label, rows in (
        ("Raw November rows", [r for r in raw_campaign if r["send_ts"].startswith("2026-11-")]),
        ("Raw all campaign rows", raw_campaign),
        ("Distinct profile-linked campaign rows, all months", list(send_by_client.values())),
    ):
        figures = []
        for arm in audit["ARMS"]:
            flags = [r["converted_7d"] for r in rows if r["variant"] == arm]
            figures.append(fraction(flags.count("1"), len(flags)))
        print(f"- {label}: {', '.join(figures)}")

    campaign = [row for row in comms if row["campaign_id"] == "winback_nov"]
    in_november = [
        {row["send_id"] for row in campaign
         if row["client_id"] in audit["people"]
         and (datetime.fromisoformat(row["send_ts"]) + timedelta(hours=offset)).strftime("%Y-%m") == "2026-11"}
        for offset in (0, 8)
    ]
    print(f"\nNovember memberships changed by UTC+8 cutoff: {len(in_november[0] ^ in_november[1])}.")
    principals = Counter(loan[2].compare(0) for loans in audit["loans_by_client"].values() for loan in loans)
    print(f"Ledger principal counts: {principals[1]:,} positive, {principals[0]:,} zero, {principals[-1]:,} negative.")

    n_a, k_a, l_a = audit["summarize"](primary["A"])
    n_b, k_b, l_b = audit["summarize"](primary["B"])
    k_a_rate, k_b_rate = l_a / k_a, l_b / k_b
    break_even_rate = 350 * k_b_rate * (k_b / n_b) / (350 * k_a_rate - 300)
    control_anchors = Counter(row["send_ts"] for row in send_by_client.values()
                             if row["variant"] == "control" and row["send_ts"].startswith("2026-11-"))
    print(f"November control anchors (UTC): {dict(control_anchors)}")
    print(f"Break-even A conversion at observed loans/borrower and fixed B rate: {break_even_rate:.2%}.")
    print(f"Break-even A loans at fixed A borrower count: {n_a * l_b / n_b + 300 * k_a / 350:.2f}.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 payla-claim1.py <source_dir>")
    reconcile(runpy.run_path(str(Path(__file__).with_name("payla-primary-audit.py"))))
