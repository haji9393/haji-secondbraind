# PayLa channel and spend audit

**Usable with conditions for attribution and spend. Channel incrementality is unverified.** Keep existing push delivery funded and hold the current email allocation. Put the first experiment into discretionary SMS on top of push, test in-app as a separate placement, and cut discretionary Viber promo expansion. The synthetic extract supports an experiment priority and a spend review. Budget expansion requires measured lift.

## Attributed results

At seven days, 109,119 mature attempts cost **PHP 16,448.95**, out of 122,509 resolved real-channel attempts costing **PHP 18,510.05**. The 13,390 excluded attempts account for PHP 2,061.10. Spend charges all attempts, including failed delivery, at the assignment rate. No invoice, fixed platform cost, SMS segment surcharge, or billable delivery rule was supplied. The rates are PHP 0.00 for push and in-app, PHP 0.10 for email, PHP 0.35 for Viber and PHP 0.60 for SMS.

| Channel | Program | Sends | Delivery | PHP send cost | Flags 7d | Window loans | Last-touch loans | PHP/last-touch loan | PHP after send cost at last-touch volume* |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| email | All | 29307 | 98.53% | 2930.70 | 1363 | 1684 | 1316 | 2.23 | 457669.30 |
| inapp | All | 15311 | 98.34% | 0.00 | 1166 | 1098 | 942 | 0.00 | 329700.00 |
| push | All | 36241 | 98.36% | 0.00 | 2955 | 2798 | 2478 | 0.00 | 867300.00 |
| sms | All | 14509 | 98.47% | 8705.40 | 1718 | 1536 | 1437 | 6.06 | 494244.60 |
| viber | All | 13751 | 98.56% | 4812.85 | 1066 | 1001 | 858 | 5.61 | 295487.15 |
| email | activation | 7851 | 98.40% | 785.10 | 355 | 435 | 329 | 2.39 | 114364.90 |
| email | first_avail_nudge | 2355 | 98.09% | 235.50 | 104 | 105 | 103 | 2.29 | 35814.50 |
| email | promo | 10793 | 98.67% | 1079.30 | 453 | 561 | 426 | 2.53 | 148020.70 |
| email | repayment_reminder | 3712 | 98.38% | 371.20 | 230 | 310 | 259 | 1.43 | 90278.80 |
| email | upsell_limit | 4079 | 98.75% | 407.90 | 174 | 237 | 165 | 2.47 | 57342.10 |
| email | winback | 517 | 98.84% | 51.70 | 47 | 36 | 34 | 1.52 | 11848.30 |
| inapp | activation | 5286 | 98.41% | 0.00 | 444 | 402 | 349 | 0.00 | 122150.00 |
| inapp | first_avail_nudge | 2514 | 98.29% | 0.00 | 244 | 186 | 202 | 0.00 | 70700.00 |
| inapp | promo | 4749 | 98.13% | 0.00 | 301 | 306 | 259 | 0.00 | 90650.00 |
| inapp | upsell_limit | 2762 | 98.62% | 0.00 | 177 | 204 | 132 | 0.00 | 46200.00 |
| push | activation | 10777 | 98.38% | 0.00 | 792 | 765 | 643 | 0.00 | 225050.00 |
| push | first_avail_nudge | 3568 | 98.35% | 0.00 | 366 | 283 | 319 | 0.00 | 111650.00 |
| push | promo | 9382 | 98.35% | 0.00 | 558 | 558 | 446 | 0.00 | 156100.00 |
| push | repayment_reminder | 7493 | 98.47% | 0.00 | 901 | 840 | 792 | 0.00 | 277200.00 |
| push | upsell_limit | 4079 | 98.19% | 0.00 | 255 | 277 | 212 | 0.00 | 74200.00 |
| push | winback | 942 | 98.20% | 0.00 | 83 | 75 | 66 | 0.00 | 23100.00 |
| sms | activation | 2555 | 98.32% | 1533.00 | 79 | 122 | 77 | 19.91 | 25417.00 |
| sms | repayment_reminder | 11592 | 98.48% | 6955.20 | 1604 | 1380 | 1337 | 5.20 | 460994.80 |
| sms | winback | 362 | 99.17% | 217.20 | 35 | 34 | 23 | 9.44 | 7832.80 |
| viber | first_avail_nudge | 1399 | 98.50% | 489.65 | 113 | 85 | 91 | 5.38 | 31360.35 |
| viber | promo | 6264 | 98.48% | 2192.40 | 438 | 397 | 332 | 6.60 | 114007.60 |
| viber | repayment_reminder | 2564 | 98.75% | 897.40 | 287 | 279 | 258 | 3.48 | 89402.60 |
| viber | upsell_limit | 2701 | 98.52% | 945.35 | 148 | 169 | 115 | 8.22 | 39304.65 |
| viber | winback | 823 | 98.78% | 288.05 | 80 | 71 | 62 | 4.65 | 21411.95 |

Each column has its own unit. Flags count sends and stay on the fixed seven-day frontend definition. Window loans count unique positive-principal loan IDs credited to their latest eligible delivered send across all channels. Last-touch loans start with the ledger's campaign ID and use the latest eligible delivered send for the same customer and recorded campaign. Both loan rules use the half-open UTC interval `send_ts <= availed_ts < send_ts + W days` and choose the greatest `send_id` on exact send-time ties. A loan can occur in both columns and can belong to different channels under the two rules. Credit follows the chosen send's program.

PHP per last-touch loan is modeled send spend divided by reconstructed last-touch loans. The final column shows `(last-touch loan count × PHP 350) − spend`, an attribution illustration before offer payouts and overhead. Actual net value uses incremental loans multiplied by PHP 350, less incremental send and offer costs. For example, SMS repayment's PHP 460,994.80 illustration says nothing about whether SMS added loans or improved repayment.

## Incremental results and funding

The only no-send records are 883 `winback_nov` control markers, of which 882 have a mature seven-day window. A and B each used email, push, SMS and Viber. There is no verified allocation to an individual channel versus its own holdout, and 556 of the 882 mature winback controls received another campaign during follow-up. In-app has no labeled holdout. **No channel has proven incremental value.**

| Channel | Incremental loans and net value | Send-only break-even at PHP 350, incremental loans per 1,000 attempts |
| --- | --- | ---: |
| Push | Unmeasured | 0.000 |
| In-app | Unmeasured | 0.000 |
| Email | Unmeasured | 0.286 |
| SMS | Unmeasured | 1.714 |
| Viber | Unmeasured | 1.000 |

The threshold is `1,000 × send cost / contribution margin`. It applies to each observed program within the channel because the assignment gives one price per channel. Zero means any positive loan lift covers the listed per-send fee. It does not cover fixed operating cost, customer fatigue, or an offer payout. Keep the repayment decision on repayment and customer outcomes.

- **Push · Fund existing delivery · Unproven.** It logged 98.36% delivery on 36,241 mature attempts, has zero listed send cost, and is the largest measurable baseline. Keep current service and eligible nurture coverage. Fund neither broad expansion nor an iOS shift on this readout.
- **Email · Hold · Unproven.** The lowest paid send rate comes with PHP 2.23 per reconstructed last-touch loan. Hold spend and retain email as an eligible fallback. Opens and clicks are populated, and the send-level frontend flag misses 3,385 same-window ledger outcomes.
- **In-app · Test · Underrated by click reporting.** Its 93.85% blank clicks make a click-based ranking unreliable. It moves from 0.66 points behind push overall to 0.60 points ahead on the jointly weighted comparison. Test incremental in-app placement among eligible customers with the same app entry trigger.
- **SMS · Test discretionary sends · Overrated by raw loan conversion.** It accounts for 52.9% of mature send cost. Preserve required service reminders. Test whether one additional activation SMS over the same push journey buys enough incremental loans to cover PHP 0.60.
- **Viber · Cut discretionary promo expansion · Unproven.** Promo used PHP 2,192.40 on mature attempts, its largest program spend. Keep approved existing service coverage and decline more promo spend until the channel clears 1 incremental loan per 1,000 sends at the quoted price.

## What tracking to trust

| Channel | All sends | PHP all sends | Opens blank | Clicks blank | Flag only | Ledger only | Flag on failed send | Flag matches after global dedup |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| email | 32890 | 3289.00 | 0.00% | 0.00% | 231 | 3385 | 22 | 1058 |
| inapp | 17164 | 0.00 | 100.00% | 93.85% | 190 | 1687 | 21 | 913 |
| push | 40667 | 0.00 | 100.00% | 94.18% | 479 | 4066 | 46 | 2305 |
| sms | 16381 | 9828.60 | 100.00% | 100.00% | 288 | 1880 | 25 | 1315 |
| viber | 15407 | 5392.45 | 0.00% | 0.00% | 205 | 1439 | 15 | 812 |

The delivery field describes logged delivery. It does not establish attention or consent. Blank opens and clicks are missing values. The percentages and flag diagnostics use the 109,119 mature attempts. All-send count and spend include the incomplete-window cohort.

- **Frontend mismatch.** The seven-day flag disagrees with a same-customer ledger loan check on 13,850 attempts (12.69%), including 1,393 flags with no qualifying loan and 12,457 qualifying attempts with no flag. There were 129 positive flags on failed attempts.
- **Flag inflation.** The flag carries no loan ID. Map each of the 6,875 ledger-corroborated flags to its earliest qualifying loan, breaking loan-time ties by ascending loan ID. Then credit each loan to its latest mapped flagged send, with the same send ID tie-break. This gives 6,403 distinct mapped loans and 472 repeated flags, a 7.37% excess over mapped loans among corroborated flags. Including the 1,393 unmatched flags, the raw 8,268 flags are 29.13% above the mapped count. The exact production mapping is unknown.
- **Overlapping deliveries.** Joining every preceding delivered send to every eligible loan yields 22,301 pairs for 8,117 distinct loans, so summing those pairs inflates loan volume 2.75 times.
- **Campaign credit.** Of 7,463 positive loans with a campaign label, 7,031 have a resolvable same-campaign delivered send in the eligible window. The remaining 432 have no such match. Among the 7,031 reconstructed loans, 2,290 (32.6%) have eligible sends on multiple channels for that same campaign. The stored field identifies a campaign, so channel credit is inferred by the stated timestamp rule.

## Does the mix explain channel differences?

| Channel | Raw, all | Raw, shared cells | Program weighted | Program + month + profile weighted | Shared attempts |
| --- | --- | --- | --- | --- | --- |
| email | -2.64 | -2.64 | -2.15 | -2.21 | 65531 |
| inapp | -0.66 | +0.67 | +0.58 | +0.60 | 43105 |
| sms | +4.76 | +3.11 | -0.60 | -0.56 | 33617 |
| viber | -1.33 | -1.57 | -0.71 | -0.72 | 39189 |

The outcome is a same-customer loan within the configured window per attempt, including failed sends. These attempts can share a loan and are used only to compare mix. Shared cells contain both the channel and push in the same program, Manila send month, snapshot recency, lifecycle segment, first product and OS. For each pair, the second column of gaps uses only that overlap. The last two gaps weight within-program or within-cell rates by the combined channel and push attempt volume in that same overlap. The snapshots may reflect later behavior and targeting decisions remain unobserved.

SMS reached 3,310/14,509 attempts with a loan in-window (22.81%) versus push at 6,542/36,241 (18.05%). SMS was 79.9% repayment reminders versus 20.7% for push. Within activation, SMS was 14.0% versus push at 17.5%. Within repayment it was 25.0% versus 23.8%. Shared-program weighting reverses the raw SMS lead, and adding the available customer and time mix barely moves it. In-app changes sign mainly when limiting to shared cells. Email keeps a negative gap after adjustment, so the measured mix alone does not explain the difference. These descriptive comparisons supply no channel effect or independent-send significance test.

## Smallest experiment for the spend decision

Start with two groups in one discretionary activation flow. Randomize eligible, consented, reachable customers once at the activation trigger. Run identical push, offer and timing in both groups. Add one SMS to the treatment group, with no cashback. Keep mandatory service contacts identical and log suppressions, failures and any other discretionary sends. Measure intention-to-treat positive-principal ledger loans per assigned customer in seven elapsed days, once per loan ID. Read lift and its 95% interval, and multiply by PHP 350 less actual incremental SMS cost per assigned customer. Expand only when the lower bound on net value clears zero and Risk and consent guardrails pass. Check allocation, actual delivery, contamination, opt-outs, complaints and early delinquency before reading a mature cohort.

For planning, 781 of 6,143 customers (12.71%) borrowed within seven days of their first mature logged activation push. Assuming one added SMS attempt per treatment customer, a 2 percentage point true borrower-rate lift, and a binary approximation to loans per person, around 5,350 customers per arm gives 80% power for the lower two-sided 95% bound to clear the economic threshold of 0.171 points. This is a worked planning assumption. Size the live test from eligible dual-channel volume, loan-count variance and the actual send policy. The supplied extract has no verified eligible audience at trigger time.

## Reproduction and checks

Run `python3 payla-live.py` or `python3 payla-live.py --margin 300 --cashback 100 --window 14`. Edit `SEND_COSTS` to override the cost schedule. Each channel section uses the same ledger window and margin as the winback and device calculations. Cashback applies to Task 2 offer economics. The Task 3 threshold and spend illustration are for send costs. The changed-window run keeps frontend reconciliation at seven days and moves the common maturity cut to the longer window.

The input versions are the assignment gzip, users, transactions and cost CSVs in `/Users/haji/Downloads/Payla`. The [data audit](payla-data-check.md) records their SHA-256 hashes and key checks. The reporting view deducts 498 exact duplicates, then 60 rows without a user match and four rows tied to two unresolved send IDs. It excludes 883 holdout markers from channel attempts and 30 nonpositive loans from ledger outcomes. The latest positive loan event, 2027-01-03 00:00 UTC, is a proxy for extract coverage. This is the full synthetic extract, including records dated after December 8. Campaign Ops and Data would verify the production watermark and logged send records before a live budget decision.

Python 3.13.18 `payla-live.py` v1.1 uses sorted timestamps and binary search. An independent SQLite 3.54.1 rerun rebuilt the source joins from raw CSV, applied the time predicates directly and ranked send matches with window functions. It matched all 29 channel/program attribution rows, five channel tracking rows and four standardized gap rows at each of seven and 14 days. The 14-day scenario had 89,753 mature attempts, 5,932 reconstructed last-touch loans and an SMS threshold of 2.000 per 1,000 at PHP 300. At the default seven-day window and PHP 350 margin, a PHP 0.70 SMS override produces PHP 10,156.30 in mature SMS spend and a threshold of 2.000 per 1,000. The SQLite query below reproduces both attribution counts.

```sql
WITH pairs AS (
  SELECT s.send_id, s.channel, s.program, s.send_ts, s.campaign_id,
         l.loan_id, l.channel_attributed
  FROM mature_attempts AS s
  JOIN positive_loans AS l ON l.client_id = s.client_id
  WHERE s.delivered = '1'
    AND l.availed_ts >= s.send_ts
    AND l.availed_ts < datetime(s.send_ts, '+' || :days || ' days')
), ranked AS (
  SELECT 'window' AS basis, loan_id, channel, program,
         row_number() OVER (PARTITION BY loan_id ORDER BY send_ts DESC, send_id DESC) AS rn
  FROM pairs
  UNION ALL
  SELECT 'last_touch', loan_id, channel, program,
         row_number() OVER (PARTITION BY loan_id ORDER BY send_ts DESC, send_id DESC)
  FROM pairs
  WHERE campaign_id = channel_attributed AND campaign_id NOT IN ('', 'organic')
)
SELECT basis, channel, program, count(*) AS loans
FROM ranked WHERE rn = 1 GROUP BY basis, channel, program
```
