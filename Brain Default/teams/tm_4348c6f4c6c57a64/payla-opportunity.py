"""PayLa opportunity sizing. Emit Markdown using the versioned shared CSV cleaning rules."""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from datetime import datetime, timedelta
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
from math import ceil, sqrt
from pathlib import Path
import sqlite3
from statistics import NormalDist, median
import sys

SPEC = spec_from_file_location("cleaning", Path(__file__).with_name("payla-claims-data-check.py"))
cleaning = module_from_spec(SPEC)
SPEC.loader.exec_module(cleaning)
PH = cleaning.PH
DAY = timedelta(days=1)
START = datetime(2026, 9, 1, tzinfo=PH)
CUTOFF = datetime(2026, 12, 9, tzinfo=PH)
LANDMARK = datetime(2026, 11, 1, tzinfo=PH)
AGE = 60 * DAY
HORIZONS = (7, 14, 30)
STAGES = ("First loan", "Second loan", "Lapsed borrowers", "Recent repeat borrowers")
MARGIN = 350
CASHBACK = 300
ALPHA = 0.05
POWER = 0.80
table = cleaning.table
rate = cleaning.rate
ts = cleaning.timestamp


def report(root):
    users_path, loans_path, sends_path, costs_path = (
        root / name for name in ("users.csv", "transactions.csv", "comms_log.csv", "campaign_costs.csv")
    )
    raw_users, raw_loans, raw_sends, raw_costs = (
        cleaning.read(path) for path in (users_path, loans_path, sends_path, costs_path)
    )
    _, user_rows, user_checks = cleaning.clean(raw_users, "client_id")
    users = {r["client_id"]: r for r in user_rows}
    _, loan_rows, loan_checks = cleaning.clean(raw_loans, "loan_id")
    _, send_rows, send_checks = cleaning.clean(raw_sends, "send_id", users)
    costs = {r["channel"]: float(r["cost_per_send_php"]) for r in raw_costs}
    approved = {u: ts(r["approved_date"]) for u, r in users.items()}
    signup = {u: ts(r["signup_date"]) for u, r in users.items()}
    profile_first = {u: ts(r["first_availment_date"]) for u, r in users.items()}
    all_history, valid_history, comms = defaultdict(list), defaultdict(list), defaultdict(list)
    loan_events, send_events = [], []
    loan_drops, send_drops = Counter(), Counter()
    for row in loan_rows:
        u, at = row["client_id"], ts(row["availed_ts"])
        _, problem = cleaning.principal(row["principal"])
        if problem or not at or u not in users:
            loan_drops[problem or ("invalid timestamp" if not at else "unmatched profile")] += 1
            continue
        all_history[u].append(at)
        if not approved[u] or at < max(approved[u], signup[u]):
            loan_drops["before approval/signup or missing approval"] += 1
            continue
        valid_history[u].append(at)
        loan_events.append((u, at))
    for row in send_rows:
        u, at, channel = row["client_id"], ts(row["send_ts"]), row["channel"]
        if not at or u not in users or channel not in costs:
            send_drops["invalid timestamp" if not at else "unmatched profile" if u not in users else "non-send label"] += 1
            continue
        delivered = row["delivered"] == "1"
        comms[u].append((at, channel, delivered, row["campaign_id"]))
        send_events.append((u, at, channel, delivered))
    for histories in (all_history, valid_history, comms):
        for events in histories.values():
            events.sort()

    def clear_history(u, before, prior):
        return (
            bisect_left(all_history[u], before) == len(prior)
            and (not profile_first[u] or profile_first[u] >= before or
                 bool(prior and profile_first[u] >= prior[0]))
        )

    def select_stock(at):
        cohorts = {stage: [] for stage in STAGES}
        for u in users:
            if not approved[u] or not signup[u] or max(approved[u], signup[u]) >= at:
                continue
            loans = valid_history[u][:bisect_left(valid_history[u], at)]
            profile_date = profile_first[u]
            known = [d for d in [loans[-1] if loans else None, profile_date] if d and d < at]
            if not loans:
                stage = STAGES[0]
                screen = clear_history(u, at, loans)
            elif at - loans[-1] >= AGE:
                stage = STAGES[2]
                screen = at - max(known) >= AGE
            elif len(loans) == 1:
                stage = STAGES[1]
                screen = clear_history(u, at, loans)
            else:
                stage = STAGES[3]
                screen = True
            cohorts[stage].append((u, at, screen))
        return cohorts

    def entry_cohorts(stop):
        cohorts = {stage: [] for stage in STAGES}
        for u in users:
            if not approved[u] or not signup[u]:
                continue
            anchor = max(approved[u], signup[u])
            loans = valid_history[u][:bisect_left(valid_history[u], stop)]
            if START <= anchor < stop and clear_history(u, anchor, []):
                cohorts[STAGES[0]].append((u, anchor))
            if loans and START <= loans[0] < stop and loans.count(loans[0]) == 1 and clear_history(u, loans[0], []):
                cohorts[STAGES[1]].append((u, loans[0]))
            if len(loans) >= 2 and START <= loans[1] < stop and loans.count(loans[1]) == 1:
                cohorts[STAGES[3]].append((u, loans[1]))
            for i, loan in enumerate(loans):
                at = loan + AGE
                if not START <= at < stop or (i + 1 < len(loans) and loans[i + 1] < at):
                    continue
                if profile_first[u] and loan < profile_first[u] < at:
                    continue
                cohorts[STAGES[2]].append((u, at))
                break
        return cohorts

    def allowed_channels(u, at, snapshot_flags=True):
        return {
            channel for when, channel, delivered, _ in comms[u]
            if max(at - AGE, approved[u], signup[u]) <= when < at and delivered
            and (not snapshot_flags or channel not in {"push", "inapp"} or users[u]["uninstalled"] == "False")
        }

    def funnel(rows):
        screened = [(u, at) for u, at, good in rows if good]
        risk = [(u, at) for u, at in screened if users[u]["is_delinquent"] == "False"]
        permission = [(u, at) for u, at in risk if users[u]["opted_out"] == "False"]
        reachable = [(u, at) for u, at in permission if allowed_channels(u, at)]
        return len(rows), len(screened), len(risk), len(permission), reachable

    def time_to_loan(u, at, stop, strictly_after=False):
        history = valid_history[u]
        ix = (bisect_right if strictly_after else bisect_left)(history, at)
        return (history[ix] - at) / DAY if ix < len(history) and history[ix] < stop else None

    def stats(cohort, days, stop, strict=False):
        mature = [(u, at) for u, at in cohort if at + days * DAY <= stop]
        gaps = [time_to_loan(u, at, at + days * DAY, strict) for u, at in mature]
        events = [gap for gap in gaps if gap is not None]
        return len(events), len(mature), events

    def stock_rows(snapshot):
        return {
            stage: [(u, at) for u, at, good in rows if good] for stage, rows in snapshot.items()
        }

    def samples(p0, delta):
        p1 = p0 + delta
        mid = (p0 + p1) / 2
        normal = NormalDist()
        z_alpha, z_power = normal.inv_cdf(1 - ALPHA / 2), normal.inv_cdf(POWER)
        return ceil((z_alpha * sqrt(2 * mid * (1 - mid)) +
                     z_power * sqrt(p0 * (1 - p0) + p1 * (1 - p1))) ** 2 / delta ** 2)

    def strict_entry(stage):
        return stage in (STAGES[1], STAGES[3])

    now = select_stock(CUTOFF)
    landmark = select_stock(LANDMARK)
    current = entry_cohorts(CUTOFF)
    stock_baseline = stock_rows(landmark)
    reachable_baseline = {
        stage: [(u, at) for u, at in rows if allowed_channels(u, at, snapshot_flags=False)]
        for stage, rows in stock_baseline.items()
    }
    last_loan = max(at for dates in all_history.values() for at in dates)
    later_cutoff = datetime.combine(last_loan.astimezone(PH).date(), datetime.min.time(), PH)
    extended = entry_cohorts(later_cutoff)

    # Cross-check all mature numerator/denominator pairs with a SQL range join.
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE loans (client TEXT, t INTEGER);
        CREATE INDEX loan_client_time ON loans (client, t);
        CREATE TABLE anchors (client TEXT, t INTEGER);
    """)
    db.executemany("INSERT INTO loans VALUES (?, ?)", ((u, int(at.timestamp())) for u, at in loan_events))

    def sql_stats(rows, days, stop, strict):
        db.execute("DELETE FROM anchors")
        db.executemany("INSERT INTO anchors VALUES (?, ?)", ((u, int(at.timestamp())) for u, at in rows))
        comparison = ">" if strict else ">="
        return db.execute(f"""
            SELECT SUM(EXISTS(SELECT 1 FROM loans l WHERE l.client = a.client
                       AND l.t {comparison} a.t AND l.t < a.t + :span)),
                   COUNT(*)
            FROM anchors a WHERE a.t + :span <= :stop
        """, {"span": days * 86400, "stop": int(stop.timestamp())}).fetchone()

    checks = 0
    for cohorts, stop, is_entry in (
        (current, CUTOFF, True), (extended, later_cutoff, True),
        (stock_baseline, CUTOFF, False), (reachable_baseline, CUTOFF, False),
        (stock_rows(now), later_cutoff, False),
    ):
        for stage, rows in cohorts.items():
            strict = is_entry and strict_entry(stage)
            for days in HORIZONS:
                expected = stats(rows, days, stop, strict)[:2]
                got_n, got_d = sql_stats(rows, days, stop, strict)
                assert (got_n or 0, got_d) == expected, (stage, days, stop, expected, got_n, got_d)
                checks += 1

    # SQL independently derives current stage and screening from event counts and bounds.
    db.executescript("""
        CREATE TABLE profiles (client TEXT PRIMARY KEY, ready INTEGER, first_marker INTEGER,
                               delinquent TEXT, opt_out TEXT, uninstalled TEXT);
        CREATE TABLE history (client TEXT, t INTEGER);
        CREATE TABLE sends (client TEXT, t INTEGER, channel TEXT, delivered INTEGER);
        CREATE INDEX send_client_time ON sends (client, t);
    """)
    def epoch(at):
        return int(at.timestamp()) if at else None

    db.executemany("INSERT INTO profiles VALUES (?, ?, ?, ?, ?, ?)", (
        (u, epoch(max(approved[u], signup[u])) if approved[u] and signup[u] else None,
         epoch(profile_first[u]), users[u]["is_delinquent"], users[u]["opted_out"], users[u]["uninstalled"])
        for u in users
    ))
    db.executemany("INSERT INTO history VALUES (?, ?)", ((u, epoch(at)) for u, dates in all_history.items() for at in dates))
    db.executemany("INSERT INTO sends VALUES (?, ?, ?, ?)", ((u, epoch(at), c, d) for u, at, c, d in send_events))
    sql_stock = db.execute("""
        WITH ledger AS (
          SELECT client, COUNT(*) n, MIN(t) first, MAX(t) last FROM loans
          WHERE t < :end GROUP BY client
        ), all_ledger AS (
          SELECT client, COUNT(*) n FROM history WHERE t < :end GROUP BY client
        ), stage_rows AS (
          SELECT p.*, CASE WHEN l.n IS NULL THEN 0 WHEN l.last <= :old THEN 2
                           WHEN l.n = 1 THEN 1 ELSE 3 END stage,
            CASE WHEN l.n IS NULL OR (l.n = 1 AND l.last > :old) THEN
                COALESCE(h.n,0) = COALESCE(l.n,0)
                AND (p.first_marker IS NULL OR p.first_marker >= :end OR p.first_marker >= l.first)
              WHEN l.last <= :old THEN
                p.first_marker IS NULL OR p.first_marker >= :end OR p.first_marker <= :old
              ELSE 1 END screened
          FROM profiles p LEFT JOIN ledger l USING(client) LEFT JOIN all_ledger h USING(client)
          WHERE p.ready < :end
        ), flags AS (
          SELECT *, COALESCE(screened,0) AND delinquent = 'False' risk,
             COALESCE(screened,0) AND delinquent = 'False' AND opt_out = 'False' permitted
          FROM stage_rows
        )
        SELECT stage, COUNT(*), SUM(COALESCE(screened,0)), SUM(risk), SUM(permitted),
               SUM(permitted AND EXISTS(
                   SELECT 1 FROM sends s WHERE s.client = flags.client AND s.delivered = 1
                   AND s.t >= MAX(:old, flags.ready) AND s.t < :end
                   AND (s.channel NOT IN ('push','inapp') OR flags.uninstalled = 'False')
               ))
        FROM flags GROUP BY stage ORDER BY stage
    """, {"end": epoch(CUTOFF), "old": epoch(CUTOFF - AGE)}).fetchall()
    for index, *values in sql_stock:
        counts = funnel(now[STAGES[index]])
        assert tuple(values) == (*counts[:4], len(counts[4])), (index, values, counts[:4])
    checks += len(sql_stock)

    print("# PayLa lifecycle opportunity sizing\n")
    print("**Usable with conditions** for descriptive sizing and experiment planning. "
          "Live eligibility, organic conversion and causal lift remain unverified. "
          "All counts use distinct customers within a cohort. Cohorts can overlap across entry stages. "
          "Snapshot stages are mutually exclusive. [Calculation](payla-opportunity.py)\n")
    print(f"The main read is through **{(CUTOFF - DAY).date()} PH**, using a half-open cutoff at midnight "
          f"{CUTOFF.date()} PH. Naive source times are treated as UTC per the prior audit. "
          f"Entry cohorts start {START.date()} PH, the start of sustained ledger coverage. "
          "Earlier loan rows are retained for history. Extract completeness, timezone and the date watermark require Data confirmation. "
          "[Prior date audit](payla-claim3.md)\n")
    print("## Cohort rules\n")
    print(f"- **{STAGES[0]}.** Entry at the later of signup and approval, with no earlier positive ledger or profile loan. "
          "Snapshot stock has approval and zero post-approval ledger loans, then screens out any earlier loan evidence.")
    print(f"- **{STAGES[1]}.** Entry at the first post-approval loan, with no earlier positive ledger or profile loan marker. "
          f"Snapshot stock has exactly one post-approval loan less than {AGE.days} days ago, then screens out evidence of earlier borrowing.")
    print(f"- **{STAGES[2]}.** Entry at the first observed crossing of {AGE.days} days after a post-approval loan without a newer "
          "loan or newer profile first-availment marker before that crossing. Snapshot stock last borrowed at least that long ago, "
          "with a veto for a more recent profile marker. Prior disbursement recency defines lapse here.")
    print(f"- **{STAGES[3]}.** Entry at the second post-approval loan. Snapshot stock has two or more post-approval loans "
          f"and last borrowed less than {AGE.days} days ago. Outcome is another loan. These customers may still have an open balance.")
    print("\nEvery outcome is a distinct positive-principal ledger loan, any product, at or after anchor and strictly before window end. "
          "Loan-event anchors for second and recent repeat require a uniquely timed anchor and a strictly later outcome. "
          "Profile first-availment is used only as a history warning. Older profile-only borrowers with no post-approval ledger row "
          "are screened out of activation and have insufficient dated ledger history for repeat or winback. "
          "A post-approval ledger sequence still depends on historical coverage. [Calculation](payla-opportunity.py)")
    print("\n## Current audience and reachable proxy")
    funnels = {stage: funnel(rows) for stage, rows in now.items()}
    table(["Stage", "Total approved stage candidates", "After history screen", "After delinquency exclusion",
           "After opt-out exclusion", "After usable-channel proxy", "Removed by no channel proxy"], (
        (stage, *counts[:4], len(counts[4]), counts[3] - len(counts[4]))
        for stage, counts in funnels.items()
    ))
    print(f"Stage totals cover {sum(len(rows) for rows in now.values()):,} profiles with signup and approval before cutoff "
          f"out of {len(users):,} profiles. Delinquency and opt-out use the supplied undated flags and retain explicit False only. "
          f"Reach requires at least one historical delivery on a tariff-listed channel in the preceding {AGE.days} days "
          "at or after signup and approval, with push/in-app disabled for anyone whose uninstall flag is True or unknown. "
          "Customers without a logged delivery could still be contactable. Historical delivery alone cannot verify live contact details, "
          "tokens, in-app activity, channel-specific consent or active suppression. [Calculation](payla-opportunity.py)\n")
    print("Risk still needs a dated status and an eligibility rule covering open loans, repayment/settlement, affordability, "
          "available limit, returns or reversals, fraud, blocked accounts and any cooling-off rule. The static profile credit limit, "
          "loan due date and repaid-on-time field do not establish those facts. CRM needs current opt-out and consent by channel, "
          "global frequency caps, and an overlap/suppression policy that preserves required servicing communications. "
          "Risk, Finance and Philippine Legal/Compliance sign-off are pending. [Project brief](../../projects/lifecycle-bnpl-ph/README.md)")
    print("\n## Recent entry flow")
    table(["PH month", *STAGES], (
        (month + (" through cutoff" if month == (CUTOFF-DAY).strftime("%Y-%m") else ""),
         *(sum(at.astimezone(PH).strftime("%Y-%m") == month for _, at in current[s]) for s in STAGES))
        for month in sorted({at.astimezone(PH).strftime("%Y-%m") for rows in current.values() for _, at in rows})
    ))
    print("Counts are stage entrants under the event rules before undated snapshot flags. A customer contributes once per stage. "
          "Lapsed inflow has a warm-up because recent historical loans begin in September. "
          "A recently approved entrant may have no prior delivery even with a valid channel. [Calculation](payla-opportunity.py)")
    print("\n## Observed conversion under existing communications")
    print(f"Each cell is borrowers / mature customers. Each horizon uses only complete windows. "
          f"Stock starts at {LANDMARK.date()} PH and uses the same history screen as the current audience. "
          "The historical delivery slice uses only pre-anchor deliveries, without undated flags. "
          "This is business-as-usual borrowing with overlapping communications. The prior winback control received other campaigns, "
          "and these rates establish neither organic conversion nor incrementality. "
          "[Calculation](payla-opportunity.py) · [Winback audit](payla-primary-audit.md)")
    table(["Stage", "Cohort", *[f"{d}d" for d in HORIZONS]], (
        (stage, label, *(rate(*stats(rows[stage], d, CUTOFF, strict_entry(stage) and label == "Entry")[:2])
                         for d in HORIZONS))
        for stage in STAGES
        for label, rows in (("Entry", current), ("Stock", stock_baseline), ("Stock with prior delivery", reachable_baseline))
    ))
    print(f"Extending the loan watermark to the last full PH date before the final recorded event "
          f"({(later_cutoff-DAY).date()}) adds {sum(CUTOFF <= t < later_cutoff for v in all_history.values() for t in v):,} "
          "positive loan events. These dates are unverified. Already-mature main windows are unchanged by construction. "
          "Below, the middle line allows more of the original entrants to mature. The final line also adds later entrants. "
          "[Calculation](payla-opportunity.py)")
    table(["Stage", "Entry sensitivity", *[f"{d}d" for d in HORIZONS]], (
        (stage, label, *(rate(*stats(rows[stage], d, stop, strict_entry(stage))[:2]) for d in HORIZONS))
        for stage in STAGES
        for label, rows, stop in (
            ("Main cutoff", current, CUTOFF),
            ("Original entrants, extended outcomes", current, later_cutoff),
            ("Extended entrants and outcomes", extended, later_cutoff),
        )
    ))
    table(["Stage", "Dec 8 screened stock, sensitivity only"], (
        (stage, "; ".join(f"{d}d {rate(*stats(rows, d, later_cutoff)[:2])}" for d in HORIZONS))
        for stage, rows in stock_rows(now).items()
    ))
    print("\n## Timing and channels")
    print("Timing is conditional on borrowing within the longest mature window. Delivery figures cover current reachable proxy "
          f"customers over the prior {AGE.days} days, after approval/signup, excluding push and in-app for uninstalled profiles. "
          "Delivery rates are per attempt. Unique recipients can appear in several channels. [Calculation](payla-opportunity.py)")
    table(["Stage", "Median days to loan, entry converters", "Median days to loan, stock converters"], (
        (stage, *(f"{median(gaps):.1f} (n={len(gaps)})" if gaps else "n/a"
                  for gaps in (stats(current[stage], max(HORIZONS), CUTOFF, strict_entry(stage))[2],
                               stats(stock_baseline[stage], max(HORIZONS), CUTOFF)[2])))
        for stage in STAGES
    ))
    channels, campaigns = [], []
    for stage, counts in funnels.items():
        attempts, delivered = Counter(), Counter()
        recipients, campaign_users = defaultdict(set), defaultdict(set)
        for u, at in counts[4]:
            for when, channel, success, campaign in comms[u]:
                if when < max(at - AGE, approved[u], signup[u]) or when >= at:
                    continue
                if channel in {"push", "inapp"} and users[u]["uninstalled"] != "False":
                    continue
                attempts[channel] += 1
                delivered[channel] += success
                if success:
                    recipients[channel].add(u)
                    campaign_users[campaign].add(u)
        channels.extend((stage, channel, rate(delivered[channel], attempts[channel]), len(recipients[channel]), costs[channel])
                        for channel in sorted(costs))
        campaigns.extend((stage, name, len(clients)) for name, clients in
                         sorted(campaign_users.items(), key=lambda pair: (-len(pair[1]), pair[0])))
    table(["Stage", "Channel", "Delivered / attempts", "Unique delivered", "Tariff PHP"], channels)
    table(["Stage", "Prior delivered campaign", "Unique recipients"], campaigns)
    print("Campaign history below counts any real-channel delivery during the mature historical entry window, "
          "regardless of the current flags. It describes campaign overlap for the baseline population. "
          "[Calculation](payla-opportunity.py)")
    exposure = []
    for stage, rows in current.items():
        mature = [(u, at) for u, at in rows if at + max(HORIZONS)*DAY <= CUTOFF]
        touched = Counter()
        for u, at in mature:
            touched.update({campaign for when, _, delivered, campaign in comms[u]
                            if at <= when < at + max(HORIZONS)*DAY and delivered})
        exposure.extend((stage, name, rate(count, len(mature))) for name, count in touched.most_common())
    table(["Stage", "Delivered during mature entry window", "Unique recipients / entrants"], exposure)

    print("## Contribution and experiment sizing\n")
    print(f"PHP {MARGIN} per additional loan is Haji's historical modeling assumption for the winback audit, "
          "with expected credit loss already embedded under those rules. The current CSVs contain principal and send tariffs, "
          "with no verified margin by lifecycle stage. Stage-specific defaults, collection and funding costs are unknown. "
          "Use these economics as a sensitivity and reprice with Finance/Risk. "
          "[Prior measurement rules](payla-measurement-rules.md) · [Calculation](payla-opportunity.py)\n")
    print(f"Assume one incremental loan per incremental borrower and one message attempt per treated customer. "
          "For the message-only scenario the customer is assigned the lowest-tariff historically delivered channel "
          "(ties ordered by channel name), and the offer cost is zero. Cost covers every modeled send. "
          "This scales the full reachable proxy stock as treated. In an equal-split pilot, only treatment incurs these costs. "
          f"At lift L in decimal form, modeled contribution is N × {MARGIN} × L − total tariff − offer payout. "
          "Message-only break-even is total tariff / (N × margin). Platform, creative and operational costs are unpriced.")
    money = []
    for stage, counts in funnels.items():
        reachable = counts[4]
        n = len(reachable)
        tariffs = sum(min(costs[ch] for ch in allowed_channels(u, at)) for u, at in reachable)
        base_n, base_d, _ = stats(reachable_baseline[stage], max(HORIZONS), CUTOFF)
        p0 = base_n / base_d
        gross = n * MARGIN * .01
        cash_net = n * (MARGIN * .01 - CASHBACK * (p0 + .01)) - tariffs
        cash_break = (tariffs / n + CASHBACK * p0) / (MARGIN - CASHBACK)
        money.append((stage, n, f"{gross:,.2f}", f"{tariffs:,.2f}", f"{gross-tariffs:,.2f}",
                      f"{tariffs / (n*MARGIN):.3%}", f"{cash_net:,.2f}",
                      "unattainable" if cash_break > 1-p0 else f"{cash_break:.2%}"))
    print(f"Cashback sensitivity pays PHP {CASHBACK} to every treated borrower, including those who would have borrowed anyway. "
          "Its payout is N × cashback × (historical stock proxy baseline + L). "
          "Break-even is (tariff per customer + cashback × baseline) / (margin − cashback), "
          "subject to the remaining conversion headroom. All break-even values are absolute lift.")
    table(["Stage", "Treated proxy N", "Gross PHP per point", "Total send PHP", "Net PHP at +1pp, no offer",
           "Break-even, no offer", "Net PHP at +1pp, cashback", "Break-even, cashback"], money)
    print(f"Power uses the {max(HORIZONS)}-day stock baseline with prior delivery, a two-arm equal-allocation normal "
          f"approximation for proportions, {POWER:.0%} power and {ALPHA:.0%} two-sided alpha. "
          "This plans a conversion outcome. A contribution-powered test needs per-customer profit variance. "
          "Point lifts are planning scenarios. No historical gap is used as lift. [Calculation](payla-opportunity.py)")
    power_rows = []
    for stage in STAGES:
        n, d, _ = stats(reachable_baseline[stage], max(HORIZONS), CUTOFF)
        per_arm = [samples(n/d, delta) for delta in (.02, .03)]
        stock_n = len(funnels[stage][4])
        power_rows.append((stage, rate(n, d), *per_arm, stock_n//2,
                           *(f"{max(0, 2*size-stock_n):,}" for size in per_arm)))
    table(["Stage", "Stock proxy p0", "Per arm +2pp", "Per arm +3pp", "Current proxy per arm",
           "Extra total users +2pp", "Extra total users +3pp"], power_rows)
    print("The historical lapsed stock is sparse and precedes most of the observed inflow. Use its economics and power "
          "as sensitivity only. For a triggered test, the event-entry alternative below uses its own mature baseline. "
          "An audience re-screen and an updated baseline are required before locking enrollment. [Calculation](payla-opportunity.py)")
    table(["Stage", "Entry p0", "Per arm +2pp", "Per arm +3pp"], (
        (stage, rate(n, d), samples(n/d, .02), samples(n/d, .03))
        for stage in STAGES
        for n, d, _ in [stats(current[stage], max(HORIZONS), CUTOFF, strict_entry(stage))]
    ))
    print("Randomize eligible clients and read by original assignment once the last client's full window matures. "
          "Suppress the test message and competing discretionary campaigns consistently by arm, verify delivery leakage, "
          "keep necessary servicing traffic equivalent, and check allocation balance and credit outcomes. "
          "A decision needs a confidence interval on incremental contribution and Risk-approved guardrails.")
    print("\n## Reproduction and reconciliation\n")
    print(f"Run `python3 -B payla-opportunity.py \"{root}\" > payla-opportunity.md` "
          f"with [shared cleaning](payla-claims-data-check.py) next to it. "
          f"Python {sys.version.split()[0]} and SQLite {sqlite3.sqlite_version}. "
          f"SQLite matched {checks} aggregate checks across current funnel counts and the mature-window numerators/denominators. "
          "SQL consumes the same cleaned events and independently derives the current funnel and the window counts from the supplied cohort anchors. "
          "It does not independently validate the input extracts or the event-based entrant anchors.")
    table(["Input", "Raw rows", "After key cleaning", "SHA-256"], (
        (path.name, len(raw), len(clean), hashlib.sha256(path.read_bytes()).hexdigest())
        for path, raw, clean in ((users_path,raw_users,user_rows), (loans_path,raw_loans,loan_rows),
                                 (sends_path,raw_sends,send_rows), (costs_path,raw_costs,costs))
    ))
    print(f"Key-cleaning counts (nonzero) are profiles {dict(+user_checks)}, loans {dict(+loan_checks)}, "
          f"and sends {dict(+send_checks)}. After chronological and profile joins, "
          f"{len(loan_events):,} loan rows and {len(send_events):,} real-channel send rows feed the analysis. "
          f"Excluded loan rows {dict(loan_drops)} and send rows {dict(send_drops)}. "
          f"Loan events after cutoff before validation against approval/signup total "
          f"{sum(t >= CUTOFF for dates in all_history.values() for t in dates):,}. "
          "Send IDs with unresolved conflicts are excluded under the shared cleaning rules. "
          "Holdout pseudo-sends are excluded from delivery and tariff counts. "
          "The gzip copy and channel summary are outside the calculation. The ledger uses distinct loan IDs as supplied.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Directory containing the PayLa CSV exports")
    report(parser.parse_args().root)
