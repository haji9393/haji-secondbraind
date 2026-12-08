# PayLa final check

**Usable with conditions for the interview, 8 December 2026.** Stop all three CEO claims as written. Scale neither winback offer. Keep current push and email funding, test discretionary SMS and in-app, and stop expanding Viber promos. Test the first-loan message only if the live roster clears the four-month enrollment gate. The email passes as an interview draft. It needs Product, Risk, Privacy, Legal and Operations checks before sending.

The Lifecycle Data Auditor ran both methods. SQLite rebuilt the joins, windows and outcomes from the raw files without importing code from the Python calculator. The same member ran both and verified the final files. Allocation and measurement assumptions still need review outside this arithmetic check.

## File results

| File | Verdict | Basis and remaining conditions |
|---|---|---|
| [payla-claims-winback.md](payla-claims-winback.md) | **PASS with conditions** | Winback counts, intervals, device and December results reproduce. Added the direct loan-count economics and made the borrower-proxy break-even conditional. All three stop decisions stand. The report query for the original device denominator and a verified assignment manifest are unavailable. |
| [payla-channels.md](payla-channels.md) | **PASS with conditions** | All 29 cost and attribution rows, five tracking rows and four mix rows matched the independent SQLite results at both seven and 14 days. Spend is based on attempts and the supplied tariff. Channel-level incrementality is unmeasured. |
| [payla-campaign-brief.md](payla-campaign-brief.md) | **PASS with conditions** | Audience, baseline, modeled value and sample target reproduce. Historical reach still needs replacement by live, deduplicated enrollment. The 300-delivery scenario is broader than pre-borrow enrollment. Pagination could not be verified. |
| [payla-run-plan.md](payla-run-plan.md) | **PASS with conditions after corrections** | All seven listed what-if commands ran and matched the independent borrower-proxy calculations. The main winback answer now uses margin on ledger loans. A full spoken rehearsal and the actual screen share remain untested. |
| [payla-agent-setup.md](payla-agent-setup.md) | **PASS with conditions** | The approved Javis team lookup confirmed the three roles and the assigned GPT-6.2 Sol and Opus models. The stated PHP 300 margin, PHP 100 cashback and 14-day rerun completed. Browser pagination could not be verified. |
| [payla-winback-email.html](payla-winback-email.html) and [sign-off](payla-email-signoff.md) | **PASS for draft content. FAIL for send readiness.** | Static HTML parsing found a subject, a preheader, one primary CTA and 15 approved-value placeholders, all mapped to owners. No numeric loan amount, price, due date, deadline or guaranteed approval is asserted. Eligibility, app disclosures, link and consent need verification. The five Philippine legal points are explicitly open. Browser and mail-client rendering and live links were unverified. |
| [payla-live.py](payla-live.py) | **PASS with conditions** | Clean terminal runs and independent SQLite agreed at defaults and changed inputs. The script prints borrower-proxy net and the underlying loan counts. Use the direct formula below for the assignment's per-loan margin. |

## Decisions and evidence

### Winback and Claim 1

| Logged arm | Mature customers | Borrowers | Seven-day borrower rate | Positive ledger loans | PHP attempted sends | Other campaign delivered |
|---|---:|---:|---:|---:|---:|---:|
| Cashback A | 1,290 | 181 | 14.03% | 195 | 269.75 | 561 |
| Limit B | 1,354 | 135 | 9.97% | 141 | 287.20 | 615 |
| Holdout | 882 | 126 | 14.29% | 139 | 0.00 | 556 |

| Comparison | Borrower lift pp [95% CI] | Borrower-proxy PHP / 1,000 [95% CI] | All-loan PHP / 1,000 [95% CI] |
|---|---:|---:|---:|
| A vs holdout | −0.25 [−3.30, +2.69] | −43,194 [−51,336, −35,051] | −44,554 [−54,348, −34,760] |
| B vs holdout | −4.32 [−7.19, −1.56] | −15,316 [−25,145, −5,486] | −18,923 [−30,032, −7,815] |
| A vs B | +4.06 [+1.59, +6.55] | −27,878 [−33,545, −22,211] | −25,631 [−32,232, −19,029] |

Count one borrower per assigned customer with at least one positive loan in `[anchor, anchor + 7d)`. Include failed sends. Count every eligible loan ID for margin and pay A once per qualifying customer. For A vs holdout, the direct calculation is `1,000 × [350 × (195/1,290 − 139/882) − (300 × 181 + 269.75)/1,290]`. B uses 141 loans, 1,354 assigned and PHP 287.20 send cost, with zero payout. Replace loan count with the borrower indicator for the calculator proxy. Borrower lifts use Newcombe differences of Wilson bounds. Value intervals use the sum of arm sample variances divided by arm sizes, with the customer value defined as margin on outcome minus payout and attempt cost. These are sampling intervals for the logged groups.

A needs 100.42% borrower conversion in the one-loan-per-borrower proxy. Under the per-loan calculation, holding A's observed 195/181 loans per borrower fixed, the break-even is 71.84% against holdout and 47.29% against B. Break-even is possible in that sensitivity and still far above A's observed 14.03%. For B, the direct break-even is 0.606 extra loan per 1,000 above holdout, to cover PHP 0.2121 per assigned customer. Neither offer clears break-even on the observed data.

There were 3,529 distinct assigned clients and three February anchors with immature follow-up. Control anchors all use November 3 at 09:00 UTC, while treatment anchors span November 3–5. The mature control's 556/882 other campaign exposures and the 69.6%, 22.2% and 46.5% recent shares prevent a causal reading. The A–B gap falls to +0.89 points [−2.07, +3.86] at the pooled A/B recency mix. The B–control gap is −1.90 [−4.72, +0.91] at the pooled B/control mix. Both use observed snapshot recency. Without the intended split, allocation record and dated profiles, a sample ratio or adjusted causal effect cannot be certified.

### Claims 2 and 3

- **Keep push allocation.** The rounded iOS/Android headline is compatible with multiple frontend filters. BNPL-first deliveries give 1,854/17,095 vs 2,288/38,050. November attempts among profiles with `opted_out=False` give 938/8,673 vs 1,124/18,715, with ledger results of 1,201 vs 2,440 qualifying attempts in those same denominators. The earlier sweep also reran and returned 35 matches across 24,244 comparisons. Mature push shows 2,073/11,043 iOS vs 4,469/25,198 Android, a +1.04-point gap [−0.31, +2.38] after clustering the interval by client. The common-mix gap is +1.00 point. Flag-only counts are 473 vs 6. This describes attempts and can credit the same loan multiple times. A verified OS-level holdout is required to infer lift.
- **Withhold a repeat decision on the holiday promo.** Positive Manila ledger loans were 1,039 in September, 2,003 in October, 2,684 in November and 3,816 in synthetic December (+42.2% month over month). The first seven completed Manila days were 710 in November and 646 in December. The promo ID first appears September 1 at 09:00 Manila. December 7–13 and 14–20 had 563 and 795 loans on 2,177 and 2,176 promo attempts. December 26–28 attempts were 2,480, 3,682 and 1,465. December 29–31 had 694 loans and zero logged promo attempts. Among customers approved before December 20, the 3,097 with logged burst delivery went from 235 to 537 loans, or 12.65 to 28.90 per 1,000 user-days. The other 7,040 went from 416 to 761, or 9.85 to 18.02. The increases were 128.5% and 82.9%. The post period includes send days, and exposure was observed after cohort entry. A promo holdout is required for an incremental read. [Claims definitions and source links](payla-claims-winback.md)

### Channels and first loan

- **Channels.** Seven-day mature attempts total 109,119 and cost PHP 16,448.95. Across all resolved attempts, 122,509 cost PHP 18,510.05. Of 22,301 eligible delivered send–loan pairs, there are 8,117 globally deduplicated window loan IDs. The campaign-matched last-touch rule credits 7,031 loans, including 1,437 to SMS. In 2,290 of the 7,031, multiple channels could match the recorded campaign. The frontend disagrees on 13,850/109,119 mature attempts (12.69%), including 1,393 flag-only and 12,457 ledger-only. The broader 13.8% data-quality figure has a different denominator and includes immature records. SMS is +4.76 points versus push raw and −0.60 after program weighting on shared cells. The PHP 0.60 SMS tariff requires 1.714 incremental loans per 1,000 attempts. At 781/6,143 baseline, the worked 5,350-per-arm estimate is consistent with a fixed planning null variance at the 0.171-point floor and alternative variance at +2 points (rounding 5,333 up). Recalculate for the actual loan-count variance and prespecified interval method. [Channel definitions and attribution query](payla-channels.md)
- **First loan.** At the end-of-day December 8 Manila cutoff, stock is 2,064 first-loan prospects and 648 recent repeats. The historical first-loan baselines are 196/1,803 = 10.87% and 455/2,970 = 15.32%, with background messages. A +3-point lift on 2,064 at PHP 350 per extra loan and PHP 157.50 for two modeled attempts yields PHP 21,514.50. The same tariff mix puts 96 in Viber/SMS as their cheapest historically delivered channel. Send-only break-even is 0.0218 points. The 19.12-point cashback illustration uses 57/1,803 as the day-seven baseline and assumes the full incremental lift occurs by day seven. The approved offer design has no cashback. The 50/50 requirement is 2,440 per arm at 80% power and 5% two-sided alpha, with a 15.32% baseline and three-point planning lift. Risk's repayment read remains separate. In the historical stock, 173/196 first due dates fell at or after the 30-day read. [Brief figures and SQL](payla-brief-check.md)
- **Enrollment gate.** The projection is `1,036 × 2,064/3,007 = 711.11` new customers/month. It reaches 4,908 projected assignments with the full stock in four months, only 28 above 4,880. November has 300 with an observed day-seven delivery, of whom 289 were reached before their first loan. Neither count measures consented enrollment at the trigger. The gate fails under either November count. At the full stock it needs at least 704 confirmed new enrollments/month. Annualized first-loan values at 711 and 300 are about PHP 88,949 and PHP 37,525 before setup. Recent repeat's comparable PHP 45,319 projection still depends on payoff eligibility. Rebuild the live roster before launch and confirm that it excludes already-borrowed users and overlapping stock/new entries. [Audience and power query](payla-brief-check.sql)

## Reproduction and run evidence

Raw files are the assignment users, transactions, canonical comms gzip and tariffs from `/Users/haji/Downloads/Payla`. SHA-256 hashes match the [source manifest](payla-data-check.md). The gzip and raw comms CSV decompress to identical bytes. The original email also matched the assignment file byte for byte. Keys and joins preserve 12,000 users and 9,998 ledger loans. Positive principal retains 9,968 loans. Raw comms 123,954 → 123,456 distinct rows → 123,396 with valid client IDs → 123,392 after removing both rows for each of two conflicting send IDs. Remove 883 holdout markers for channel totals. The latest positive ledger event is January 3, 2027 at 00:00 UTC and serves as a maturity proxy. Loan matches use elapsed UTC. Calendar cuts add eight hours for Manila.

SQLite 3.54.1 rebuilt the winback, OS and channel views, correlated loans by client/time, and used `ROW_NUMBER` per loan to reassign sends. SQLite 3.51.0 reran [payla-brief-check.sql](payla-brief-check.sql) against the byte-identical comms CSV. The Python calculator run used 3.13.18 in a clean shell with isolated imports. Its SHA-256 was `8c03dbbca78c669131d88a40ccda03a23005789c49b0466f7a517dffb9f1d888`. The brief SQL SHA-256 was `fbae6a08271b999bbdc8164ff3a1a0a2769f201e9df5e03ce217c7e0b82e9e54`.

```sh
PYLA_PYTHON="$(command -v python3)"
env -i PATH=/usr/bin:/bin LC_ALL=C /bin/zsh -f -c '"$1" -I payla-live.py' payla "$PYLA_PYTHON"
env -i PATH=/usr/bin:/bin LC_ALL=C /bin/zsh -f -c '"$1" -I payla-live.py --margin 300' payla "$PYLA_PYTHON"
sqlite3 -batch :memory: < payla-brief-check.sql
```

| Run | A vs holdout, proxy PHP/1,000 | B vs holdout, proxy PHP/1,000 |
|---|---:|---:|
| Default | −43,194 | −15,316 |
| Margin 300 only | −43,066 | −13,158 |
| Margin 500 only | −43,576 | −21,788 |
| Cashback 100 only | −15,132 | −15,316 |
| Cashback 0 only | −1,101 | −15,316 |
| Outcome 14d, payout 7d | −47,699 | −20,808 |
| Outcome and payout 14d | −65,606 | −20,808 |
| Margin 300, cashback 100, outcome 14d, payout 7d | −18,866 | −17,866 |
| Margin 300, cashback 100, outcome and payout 14d | −24,835 | −17,866 |

Changed margin alone preserves counts and borrower intervals. At PHP 300, direct loan-count value is −PHP 44,232 for A and −PHP 16,250 for B per 1,000. In the combined 14-day outcome example with 7-day payout, A trails B by PHP 1,000 in the proxy and leads by PHP 183 counting all loans. Both still trail the logged holdout. In an isolated copy, overriding SMS to PHP 0.70 raised mature SMS spend to PHP 10,156.30 and break-even to 2.000 loans per 1,000. The 14-day maturity cut reduced channel attempts to 89,753 and last-touch loan IDs to 5,932.

After the approval, a fresh clean-shell default and margin-only run matched the saved proxy values. Executing the SQL below with both margins also reproduced the three ledger arm counts and the direct loan-count results. A fresh brief SQL run returned 2,064 first-loan prospects, 196/1,803 historical converters, and 2,440 required per arm.

To verify the main winback SQL with the tables loaded by the brief SQL imports, use the following query. To compute intervals, join the grouped arms on each comparison and apply the Wilson/Newcombe and value variance formulas above. Use `7` for both day parameters at default and set margin/cashback to `350`/`300`.

```sql
CREATE INDEX IF NOT EXISTS final_check_loans_client_time ON loans(client_id,availed_ts);
WITH distinct_sends AS (
  SELECT DISTINCT c.* FROM comms c JOIN users u USING(client_id)
), resolved AS (
  SELECT *, COUNT(*) OVER (PARTITION BY send_id) AS rows_for_key FROM distinct_sends
), positive AS NOT MATERIALIZED (
  SELECT * FROM loans WHERE CAST(principal AS REAL) > 0
), assigned AS (
  SELECT r.*, COALESCE(CAST(cost_per_send_php AS REAL),0) AS price
  FROM resolved r LEFT JOIN costs USING(channel)
  WHERE r.rows_for_key=1 AND r.campaign_id='winback_nov'
    AND datetime(r.send_ts,'+'||max(:days,:pay_days)||' days') <= (SELECT max(availed_ts) FROM positive)
), outcomes AS (
  SELECT a.*,
    (SELECT count(*) FROM positive p WHERE p.client_id=a.client_id AND p.availed_ts>=a.send_ts
     AND p.availed_ts<datetime(a.send_ts,'+'||:days||' days')) AS loan_n,
    (variant='A' AND EXISTS (
     SELECT 1 FROM positive p WHERE p.client_id=a.client_id AND p.availed_ts>=a.send_ts
     AND p.availed_ts<datetime(a.send_ts,'+'||:pay_days||' days'))) AS paid
  FROM assigned a
), scored AS (
  SELECT *, :margin*(loan_n>0)-:cashback*paid-price AS borrower_value,
    :margin*loan_n-:cashback*paid-price AS loan_value
  FROM outcomes
)
SELECT variant, count(*) AS n, sum(loan_n>0) AS borrowers, sum(loan_n) AS loans,
  sum(paid) AS payouts, sum(price) AS spend,
  avg(borrower_value) AS mean_b, avg(borrower_value*borrower_value) AS mean_b_sq,
  avg(loan_value) AS mean_l, avg(loan_value*loan_value) AS mean_l_sq
FROM scored GROUP BY variant;
```

## Corrections made

- **Claim and winback audit.** Named the calculator's borrower proxy and added the direct per-loan losses and 71.84% conditional break-even. This corrects the scope of the 100.42% infeasibility statement.
- **Run plan.** Used direct loan-based values for the lead answer, labelled calculator and sensitivity values using the borrower proxy, and showed how to rerun the per-loan arithmetic. In both 14-day rows, B's default-margin loss changed from PHP 20,809 to PHP 20,808 per 1,000. Task 4 sample illustrations now show 5,359 and 919 per arm for two- and five-point lifts. The lapsed sensitivity uses about PHP 28,400 loss and PHP 57.70 as the payout cap. December's zero/nonpositive row count is 22 for November and December combined and 30 in the full file. Rehearsal break-even now uses exact counts and costs. Removed stale markers saying the what-if scenarios still required audit.
- **Campaign brief.** Changed the first due-date wording to “at or after” to match the SQL boundary used for 173 of 196.
- **Verification limits.** Local headless Chrome exited before producing a PDF in the follow-up. The two Markdown pages have no verified page count and the email has static checks only. The approved team lookup completed and confirmed the setup description.
