# PayLa seven-day campaign comparison

**Audit status is Pass with caveats.** Both runs reproduced the observed conversion of 14.03% for A and 9.97% for B, a difference of +4.06 percentage points (95% CI +1.59 to +6.55). At the pooled engagement mix the gap falls to +0.89 points (95% CI −2.15 to +3.92), and the recent segment favors B on observed conversion. There is no reliable conversion winner under v1.1. Under the given margin and modeled cashback, A trails B by PHP 33,067.36 on A's 1,290 users (95% CI PHP 24,465.12 to 41,586.86 behind), or PHP 25.63 per assigned A user. The evidence supports an observed comparison of the two packages and a conditional economic ranking. It is insufficient to justify scaling cashback. [Fixed measurement rules v1.1](payla-measurement-rules.md) · [Reconciliation](#reconciliation-of-parts-c-and-d)

The comparison is between a cashback message and a limit-increase message. Assignment method and the engagement snapshot date remain unverified. Recent engagement could reflect starting differences or campaign response. A's conversion is higher among recorded lapsed users and lower among recent users, and B leads on November 5. These subgroup results are descriptive. Other delivered campaigns reached 556 of 882 controls, and their time anchors differ from A and B. The control comparisons therefore provide context only. These data support a modeled economic comparison of the two observed cohorts. Isolating the cashback effect or estimating incremental impact against no campaign would require a suitable assignment record and comparator.

## Definitions and run

- Source folder `/Users/haji/Downloads/Payla`. Files were opened read-only. `comms_log.csv.gz` was outside the calculation because the rules use the uncompressed log. The campaign labels come from that log, and the message terms and PHP 350 margin come from Haji's brief. Actual cashback eligibility and disbursement would need campaign terms and a payout ledger.
- Unit is one profile-linked client labeled in `winback_nov` with a November timestamp, including failed deliveries. Loan event is a positive-principal distinct `loan_id` of any product at or after the client send and strictly before 168 hours. Numerators are clients with at least one eligible loan and total eligible loans. The existing-customer check drops missing approval dates and requires both signup and approval before send. The primary estimate retains loans before recorded signup per v1.1.
- Conversion intervals use Wilson per arm and Newcombe for the difference. The pooled two-proportion z-test is two-sided. Loan-rate and contribution intervals use 10,000 client bootstrap resamples with seed 20261208. The A borrower and loan outcomes are resampled together. Intervals reflect sampling variation conditional on the data and assumptions. They exclude uncertainty about assignment, data coverage, actual payouts and margin. The intended arm ratio and minimum detectable effect were unavailable, so the observed arm counts and intervals do not constitute a sample-ratio or power validation.
- Extracts contain dates beyond the stated analysis date, including transactions into January 2027. November windows are elapsed and inside the timestamp span of the loan file. The timestamp span alone cannot establish complete ingestion. Confirm timezone, export cutoff and whether dates are shifted or synthetic before using the findings for a live decision. The earlier audit also found disagreement between profile first-availment and transaction history. This calculation uses transaction events. [Initial data check](payla-data-check.md)
- Reproduce with `python3 payla-primary-audit.py /Users/haji/Downloads/Payla`. The script prints aggregate run evidence and contains the separate SQLite calculation. [Audit script v1.0](payla-primary-audit.py)

## Source and join checks

- `users.csv`: 12,000 raw rows, 12,000 distinct rows. Checked-field blanks {'client_id': 0, 'signup_date': 0, 'approved_date': 1708, 'engaged_recency': 0}. SHA-256 `5b59a2a58e29e2394b31def8ba6431c8304bdc6379584058eca1dd1568143cc7`.
- `transactions.csv`: 9,998 raw rows, 9,998 distinct rows. Checked-field blanks {'client_id': 0, 'loan_id': 0, 'product': 0, 'principal': 0, 'availed_ts': 0}. SHA-256 `f7f4bc6b4f5bbe6c88a90fba5df385f913755d0892b27806f31051c822332d0e`.
- `comms_log.csv`: 123,954 raw rows, 123,456 distinct rows. Checked-field blanks {'send_id': 0, 'client_id': 0, 'campaign_id': 0, 'send_ts': 0, 'delivered': 0}. SHA-256 `fb571560d13a05d7d3b3cbc3f1c4fab6ecaef029dc6b11adc83109e51d66fcaa`.
- `campaign_costs.csv`: 5 raw rows, 5 distinct rows. Checked-field blanks {'channel': 0, 'cost_per_send_php': 0}. SHA-256 `aac264848ecd6a45252facb2c7f6ca3e2ae82956cf83a0ad710299d031ba247b`.
- 12,000 unique profiles and 9,998 unique loan IDs. Loan-to-profile join kept 9,998 rows with zero orphans.
- Campaign rows by arm before profile join {'A': 1292, 'control': 884, 'B': 1356}, after profile join {'A': 1291, 'control': 883, 'B': 1355}. 3 send IDs had competing client IDs, each with one profile match. No repeat clients or cross-arm labels among matched campaign rows. One non-November send per arm.
- Transaction timestamps run from 2026-01-01 00:00:00 to 2027-01-03 00:00:00. The last included observation window ends 2026-11-12 23:00:00. Included cutoffs precede the last recorded loan. Extract completeness and timezone are unverified.
- Transaction count at midnight 2,883.
- A has 1,275 delivered, 439 prior borrowers, 290 signups after send, 561 exposed to another delivered campaign in-window, and 43 qualifying loans before recorded signup. Exactly at start/end there were 14/0 positive loans.
- B has 1,333 delivered, 457 prior borrowers, 314 signups after send, 615 exposed to another delivered campaign in-window, and 25 qualifying loans before recorded signup. Exactly at start/end there were 16/0 positive loans.
- control has 871 delivered, 270 prior borrowers, 210 signups after send, 556 exposed to another delivered campaign in-window, and 32 qualifying loans before recorded signup. Exactly at start/end there were 6/0 positive loans.

## Primary metrics

| Arm | Assigned | Borrowers | Loans | Conversion % (95% CI) | Loans/user (95% CI) | Loans/borrower |
|---|---:|---:|---:|---:|---:|---:|
| A | 1,290 | 181 | 195 | 14.03 [12.24, 16.03] | 0.1512 [0.1302 to 0.1729] | 1.077 |
| B | 1,354 | 135 | 141 | 9.97 [8.49, 11.68] | 0.1041 [0.0871 to 0.1211] | 1.044 |
| control | 882 | 126 | 139 | 14.29 [12.13, 16.75] | 0.1576 [0.1315 to 0.1848] | 1.103 |

## Comparisons and sensitivities

Each cell with counts gives assigned / borrowers / loans. Contribution totals scale to the first arm's scenario denominator. The product restriction also restricts modeled cashback eligibility. February scenarios assume the same new outcome in each arm.

| Scenario | First arm | Second arm | Conversion difference, pp (95% CI) | Loans/user difference (95% CI) | PHP/user (95% CI) | PHP total (95% CI) |
|---|---:|---:|---:|---:|---:|---:|
| Primary A vs B | 1,290 / 181 / 195 | 1,354 / 135 / 141 | +4.06 [+1.59, +6.55] | +0.0470 [0.0198 to 0.0748] | -25.63 [-32.24 to -18.97] | -33,067.36 [-41,586.86 to -24,465.12] |
| Existing customers | 992 / 133 / 145 | 1,034 / 107 / 113 | +3.06 [+0.24, +5.90] | +0.0369 [0.0048 to 0.0701] | -27.31 [-35.27 to -19.27] | -27,093.52 [-34,987.62 to -19,113.64] |
| Calendar dates 0 to 7 inclusive | 1,290 / 190 / 205 | 1,354 / 141 / 148 | +4.32 [+1.79, +6.86] | +0.0496 [0.0221 to 0.0779] | -26.82 [-33.61 to -20.28] | -34,601.55 [-43,354.87 to -26,166.99] |
| Exclude loans before recorded signup | 1,290 / 140 / 152 | 1,354 / 110 / 116 | +2.73 [+0.49, +4.98] | +0.0322 [0.0079 to 0.0577] | -21.30 [-27.40 to -15.32] | -27,480.95 [-35,350.83 to -19,760.34] |
| Cash and wallet loans only | 1,290 / 97 / 102 | 1,354 / 63 / 66 | +2.87 [+1.05, +4.73] | +0.0303 [0.0110 to 0.0497] | -11.94 [-16.51 to -7.64] | -15,408.12 [-21,293.80 to -9,855.14] |
| Delivered only | 1,275 / 180 / 194 | 1,333 / 132 / 138 | +4.22 [+1.72, +6.72] | +0.0486 [0.0214 to 0.0765] | -25.33 [-32.03 to -18.66] | -32,298.42 [-40,835.54 to -23,794.37] |
| No other delivered campaign | 729 / 88 / 88 | 739 / 61 / 63 | +3.82 [+0.72, +6.94] | +0.0355 [0.0041 to 0.0669] | -23.80 [-31.39 to -16.57] | -17,351.62 [-22,880.70 to -12,081.90] |
| February users each have zero loans | 1,291 / 181 / 195 | 1,355 / 135 / 141 | +4.06 [+1.58, +6.55] | +0.0470 [0.0201 to 0.0742] | -25.62 [-32.00 to -19.07] | -33,069.08 [-41,307.01 to -24,616.24] |
| February users each have one loan | 1,291 / 182 / 196 | 1,355 / 136 / 142 | +4.06 [+1.58, +6.56] | +0.0470 [0.0189 to 0.0752] | -25.83 [-32.68 to -19.30] | -33,352.55 [-42,189.27 to -24,917.44] |
| A vs control, context only | 1,290 / 181 / 195 | 882 / 126 / 139 | -0.25 [-3.30, +2.69] | -0.0064 [-0.0410 to 0.0278] | -44.34 [-54.46 to -34.85] | -57,204.76 [-70,252.38 to -44,954.46] |
| B vs control, context only | 1,354 / 135 / 141 | 882 / 126 / 139 | -4.32 [-7.19, -1.56] | -0.0535 [-0.0852 to -0.0222] | -18.71 [-29.80 to -7.76] | -25,334.92 [-40,355.14 to -10,502.38] |

Primary conversion test two-sided p = 0.00129426. Including the exact 168-hour end produced identical per-client results in all three arms.

All observed send dates are shown below. Timing varies within each date.

| Send date | A assigned / borrowers / loans | B assigned / borrowers / loans |
|---|---:|---:|
| 2026-11-03 | 447 / 73 / 80 | 420 / 43 / 44 |
| 2026-11-04 | 439 / 60 / 65 | 459 / 31 / 32 |
| 2026-11-05 | 404 / 48 / 50 | 475 / 61 / 65 |

### Recorded engagement

| Engagement | A assigned / borrowers / loans | B assigned / borrowers / loans | A conversion | B conversion | A loans/user | B loans/user | Pooled weight |
|---|---:|---:|---:|---:|---:|---:|---:|
| lapsed | 392/46/52 | 1053/81/84 | 11.73% | 7.69% | 0.1327 | 0.0798 | 54.65% |
| recent | 898/135/143 | 301/54/57 | 15.03% | 17.94% | 0.1592 | 0.1894 | 45.35% |

At the fixed pooled mix, A and B conversion are 13.23% and 12.34%. Loans per user are 0.1447 and 0.1295. A minus B is +0.89 pp (95% CI -2.15 to 3.92) and +0.0152 loans/user (95% CI -0.0193 to 0.0503). Modeled contribution is PHP -34.36/user (95% CI -43.66 to -25.25), or PHP -44,321.98 on A's cohort size (95% CI -56,317.75 to -32,572.13). These intervals resample clients within arm and stratum with fixed weights.

## Contribution bridge and independent reproduction

A had 195 loans versus 134.34 at B's observed rate scaled to A's cohort, a difference of +60.66. At PHP 350/loan this gives PHP +21,232.64 before modeled cashback of PHP 54,300.00 (181 borrowers × PHP 300). Actual payouts are unverified. The cost file contains sending tariffs, which are excluded under v1.1.

The observed loan difference covers PHP 117.31 per A borrower at break-even, or requires PHP 895.08 margin per differential loan at PHP 300 cashback, holding observed borrowing fixed.

SQLite from independently loaded raw rows reproduced (arm, assigned, borrowers, loans) `[('A', 1290, 181, 195), ('B', 1354, 135, 141), ('control', 882, 126, 139)]` and modeled contribution PHP -33,067.36. Count discrepancies were zero and the contribution discrepancy was zero to cent precision.

Python 3.13.18, NumPy 2.5.5, SQLite 3.54.1.

## Reconciliation of parts c and d

Re-executed both scripts read-only on 2026-12-08. The three shared input SHA-256 hashes matched the original runs. Part c reproduced the report and its separate SQLite check. Part d passed its hand-worked synthetic fixture and reproduced the saved JSON to floating-point precision. A byte comparison flagged seven last-bit differences in Newcombe or normal-interval endpoints, with a maximum absolute difference below PHP 0.000000001 on currency fields and below 0.000000000001 on rates. [Part c Python and SQLite](payla-primary-audit.py) · [Part d Python](payla-independent-repro.py) · [Saved part d output](payla-independent-repro.json)

Compared the ordered per-client loan-count vectors for all shared cohort filters. They matched element by element. The checks also matched every shared assigned count, borrower count, loan count, conversion rate, Wilson and Newcombe interval, conversion p-value, loan-rate difference and contribution point estimate at reporting precision. Each cell below is assigned / borrowers / loans. Per-arm loans/user and loans/borrower follow from these same counts. Contribution scales to the first arm's cohort size in each row.

| Shared comparison | First arm in both runs | Second arm in both runs | Contribution, both runs (PHP) |
|---|---:|---:|---:|
| Primary A vs B | 1,290 / 181 / 195 | 1,354 / 135 / 141 | −33,067.36 |
| Lapsed | 392 / 46 / 52 | 1,053 / 81 / 84 | −6,544.73 |
| Recent | 898 / 135 / 143 | 301 / 54 / 57 | −49,968.60 |
| Existing customers | 992 / 133 / 145 | 1,034 / 107 / 113 | −27,093.52 |
| Calendar dates 0 to 7 | 1,290 / 190 / 205 | 1,354 / 141 / 148 | −34,601.55 |
| Cash and wallet only | 1,290 / 97 / 102 | 1,354 / 63 / 66 | −15,408.12 |
| Delivered only | 1,275 / 180 / 194 | 1,333 / 132 / 138 | −32,298.42 |
| February adds zero loans per arm | 1,291 / 181 / 195 | 1,355 / 135 / 141 | −33,069.08 |
| February adds one loan per arm | 1,291 / 182 / 196 | 1,355 / 136 / 142 | −33,352.55 |
| A vs control | 1,290 / 181 / 195 | 882 / 126 / 139 | −57,204.76 |
| B vs control | 1,354 / 135 / 141 | 882 / 126 / 139 | −25,334.92 |

### Differences and reporting decision

1. **Unweighted bootstrap endpoints.** Part c uses NumPy multinomial draws over the loan-count frequencies, with one RNG seeded for the whole run and linearly interpolated percentiles. Part d uses Python's `random.choices` on individual clients, resets its seed for each comparison and uses order-statistic endpoints. The multinomial draw is equivalent to sampling the clients with replacement because both outcomes are functions of each client's loan count. The common seed does not generate common draws across these algorithms. On part c's 10,000 primary draws, recomputing with part d's contribution formula agreed draw by draw within PHP 0.00000001. On those same draws, part d's percentile rule gave [−41,586.85, −24,465.14], versus [−41,586.86, −24,465.12] under part c's interpolation. Part d's own draws gave [−41,419.20, −24,581.68]. The draw sequence explains practically all the headline difference. The same implementation differences account for the loan-rate and contribution bootstrap endpoint differences across shared unweighted rows. Use part c's intervals throughout this audit.
2. **Engagement-weighted intervals.** Both runs use the same fixed pooled A+B engagement weights (1,445/2,644 lapsed, 1,199/2,644 recent). They agree on +0.8911 pp conversion, +0.015239 loans/user and PHP −44,321.98 contribution for A minus B. Part c resamples clients within each arm and engagement cell and uses percentile intervals. Part d uses a normal approximation with the sum of squared cell weights times each cell's estimated mean variance. For conversion, loans/user and contribution, respectively, part d gives [−2.08, +3.86] pp, [−0.0189, +0.0494] and PHP [−56,066.32, −32,577.65]. Part c gives [−2.15, +3.92] pp, [−0.0193, +0.0503] and PHP [−56,317.75, −32,572.13]. The audit uses part c's within-cell bootstrap to follow the resampling convention of v1.1.
3. **Coverage and denominators.** Part d also reports standalone engagement-cell contrasts, while part c additionally shows send-day splits, removes pre-signup loans and checks clients with no other delivered campaign. Those additional rows have no shared counterpart in the original reports. The overlap figures in v1.1 used all distinct labeled rows before profile and November filters. For the analyzed November cohort use 561/1,290 A (43.5%), 615/1,354 B (45.4%) and 556/882 controls (63.0%). These correct the denominators without changing the overlap counts. The control flag `delivered` does not show a winback send because the channel is `none`. [Data check](payla-data-check.md)

### Remaining caveats for the decision

The log shows no cross-variant exposure within this campaign. It does not verify random assignment, pre-send eligibility, intended arm ratios, message creative or the timing of the engagement snapshot. A's recorded recent share was 69.6% versus 22.2% for B. The last November window ends November 12 at 23:00, within the transaction span, but the extract watermark and timestamp provenance are unverified. The control's different anchors and substantial other-campaign exposure limit it to descriptive context. Both packages differ in message and offer, so this comparison cannot isolate cashback's causal effect or measure lift over no communication.

The PHP 54,300 cashback charge assumes one PHP 300 payment per qualifying A borrower. The PHP 350 margin is a common assumption across arms. Actual eligibility and payouts, B-specific credit costs and sending costs are outside the verified estimate. Campaign Ops should reconcile recipient conflicts and provide the assignment manifest and terms. Data should confirm coverage, timestamp and snapshot provenance. Finance and Risk should verify payouts and arm-specific economics before a scale decision. [Measurement rules](payla-measurement-rules.md)
