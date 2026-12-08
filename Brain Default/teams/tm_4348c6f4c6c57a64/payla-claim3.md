# PayLa Claim 3 audit

**Number verdict: correct for the full supplied extract, usable with conditions.** The claim gives no source figure or baseline. Against November, the UTC+8 ledger gives **3,816 vs 2,684 loans** (+42.2%), **2,920 vs 2,200 unique borrowers**, and **PHP 12.20m vs PHP 8.47m**. Loans per calendar day rose **37.6%, from 89.47 to 123.10**. Using 30 days in both months still gives 120.73 vs 89.47. These are extract-relative counts. The extract includes records after the audit date of December 8, 2026, so a completed December cannot be reported as actual. Through December 7, the first seven days of December have 646 loans vs 710 in the first seven days of November.

**Recommendation verdict: not proven. Stop the recommendation to scale next year.** The log identifies only `promo_q4`. It was already running on September 1. A plausible holiday burst on December 26–28 had 7,627 attempts, but no separate holiday campaign or random holdout is identified. The burst coincided with a further jump in borrowing, and users without a logged delivery during the burst also borrowed more. Confirm the holiday roster and date watermark, then use a randomized user-level promo holdout among eligible customers with the same other campaign policy. Use ledger loans per assigned user, incremental contribution and credit outcomes over a fixed follow-up to decide scale.

## Timing, mix and approval growth

- At the first logged `promo_q4` send, **September 1 at 09:00 PH**, the ledger has only 23 loans from that morning before send time and 20 on January 1. There is no usable pre-launch trend. The December proxy begins **December 1 at 00:00 PH**. The previous seven-day rate fell from 90.14 to 80.29 before rising to 92.29 in the first December week. A single launch effect cannot be recovered from that proxy.
- The higher trend began before the December 26 burst. Weekly rates went from **80.43** on December 7–13 to **113.57** on December 14–20. December 19–25 averaged **111.43/day**, rising to **225.33/day** on December 26–31. Attempts peaked at 3,682 on December 27. There are 694 loans on December 29–31 with zero logged real-channel attempts on those dates. Lagged response and a send coverage gap are both possible. November payday and 13th-month pay timing are hypotheses only. The November 24–30 week averaged 80.29 against 90.14 the week before, and neither payroll dates nor another December of coverage are available to test seasonality.
- The ledger assigns November → December loans as **578 → 654 organic, 419 → 645 promo-attributed, and 1,687 → 2,517 other campaigns**. Of 1,132 extra loans, 226 (20.0%) carry the promo tag and 830 (73.3%) other campaign tags. A delivered promo within 168 hours corroborates 641 of the 645 December promo-tagged loans. It also precedes 79 December loans tagged organic. Timing and ledger tags describe association. The increase was concentrated in **repeat loans (1,162 → 2,181)**, with **first-observed loans 1,522 → 1,635**. Missing historical coverage limits the first-observed label.
- Month-end approved base rose from **9,153 to 10,292**. All-ledger intensity rose from **10.64 to 12.43 loans per 1,000 approved user-days**, while strictly excluding loans by users still unapproved on the loan day gives **8.49 to 11.83**. Both measures rise after accounting for base growth. The all-ledger numerator includes 542 November and 184 December loans for users with a missing or later approval day. Confirm approval-history semantics before interpreting this as borrowing among approved users. The candidate near-duplicates affect September and October only.

## Cohort interpretation

For the December proxy, the rate went from **10.30 to 17.77 loans per 1,000 user-days** for reached users and **7.62 to 7.91** for matched comparators. The two pre-windows show a similar change in the gap, **+0.10** (95% CI −2.46 to +2.66), with a pre-existing level difference. The post-minus-pre gap change was **+7.18** (95% CI +4.21 to +10.14). This check excludes later sends and has only two pre periods. Prior promo reach was highly imbalanced, 1,282/2,926 vs 2,890/2,926, and exposure to other campaigns differed.

For the December 26–28 burst, the rate went from **12.01 to 30.66** for reached users and **10.94 to 21.98** for matched comparators. The gap had already moved **−3.22** (95% CI −7.44 to +1.01) between pre-windows. That is weak support for parallel trends and allows a material imbalance. The post-minus-pre change of **+7.61** (95% CI +1.99 to +13.23) is descriptive. This short comparison uses outcomes through December 31, including the send-log gap. In both comparisons, the intervals quantify sampling variation and leave targeting, overlapping campaigns, calendar shocks and coverage unresolved. The only labeled no-send group is for `winback_nov`.

## Measurement and reproduction

- Apply [shared cleaning v1.0](payla-claims-data-check.md) to source files identified below. Count distinct valid positive-principal ledger loan IDs by Philippine day from UTC timestamps. Count unique clients once per period and sum PHP principal. Relative changes divide by the earlier measure and subtract one. Loans per day divide by the calendar days inside the documented reporting span. Weeks start Monday. Isolated January 2026 and the January 2027 edge are shown over their recorded days, with January 3, 2027 truncated at 08:00 PH. February–August 2026 have no qualifying records and are excluded from rate denominators. A missing date in the daily detail indicates unobserved ledger coverage. A zero in attempted sends means no recorded send. Daily detail lists every observed promo date and first and last attempted times.
- Approved user-days sum the number of profiles with approval date on or before each PH day across the period. Divide loans by user-days and multiply by 1,000. The sensitivity additionally limits the numerator to users approved by their loan day. Approval records have no revocation history.
- Ledger `channel_attributed` supplies the attribution buckets. For a corroborating delivery, require the same client and a logged delivered promo timestamp in `(loan_ts − 168 h, loan_ts]`, equivalent to a half-open outcome window beginning at send. Each loan contributes once. Classify the first valid loan per client as first observed, sorting ties by loan ID. Category borrower counts can overlap.
- For each comparison, anchor recipients at their first logged delivered promo date in the respective period. For the early comparison, use seven complete PH dates in each of two pre-windows and seven after, skipping the anchor date and requiring post outcomes by December 28. For the burst, use two three-day pre-windows and three subsequent days, requiring post outcomes by December 31. Randomly order reached users and candidate comparators with a fixed seed. Match each reached user to one distinct user with no logged promo delivery in that comparison period, using the recipient's exact PH calendar date as the comparator's index date. Require approval strictly before the first pre-window for both. Earlier deliveries, failed attempts and other campaigns can occur among comparators. Cohort assignment therefore reflects logged delivery and observed campaign coverage.
- Divide each group's loans by matched users × days per window. Report per 1,000 user-days. Approximate 95% intervals use mean ± 1.96 × the standard error of per-user rates, or per-pair rate differences for gaps. For changes in gaps, subtract each pair's earlier gap from its later gap before estimating the standard error. Each user appears once per comparison, with repeated loans included in their count. The intervals condition on the matched sample and omit shared day shocks and identification uncertainty.
- Run `python3 -B payla-claim3.py /Users/haji/Downloads/Payla` from this folder. [Claim 3 script](payla-claim3.py) loads the shared [cleaning script](payla-claims-data-check.py) beside it and prints the tables below. A separate in-memory SQLite calculation matched all monthly loan counts, unique borrowers and principal, monthly promo attempt and delivery counts and first/last send times, November and December ledger attribution counts, and approved user-day denominators. Difference was zero on those measures. The matched cohort arithmetic comes from this script and the separate member's run has yet to be reconciled here.

## Run evidence

Claim 3 script v1.0, Python 3.13.18, input directory `/Users/haji/Downloads/Payla`.

| File | Raw rows | Retained rows | SHA-256 |
| --- | --- | --- | --- |
| users.csv | 12000 | 12000 | 5b59a2a58e29e2394b31def8ba6431c8304bdc6379584058eca1dd1568143cc7 |
| transactions.csv | 9998 | 9968 | f7f4bc6b4f5bbe6c88a90fba5df385f913755d0892b27806f31051c822332d0e |
| comms_log.csv | 123954 | 123392 | fb571560d13a05d7d3b3cbc3f1c4fab6ecaef029dc6b11adc83109e51d66fcaa |


| Check | Profiles | Loans | Comms |
| --- | --- | --- | --- |
| conflicting recipient rows removed after profile match | 0 | 0 | 60 |
| distinct IDs with conflicts | 0 | 0 | 62 |
| exact duplicate rows removed | 0 | 0 | 498 |
| negative principal | 0 | 30 | 0 |
| repeated IDs in raw rows | 0 | 0 | 559 |
| unresolved key conflict rows removed | 0 | 0 | 4 |

Unmatched ledger rows retained: 0. Unmatched or invalid-time comms after key cleaning: 0. Comms labeled no-send: 883.
Qualifying ledger bounds in PH time: 2026-01-01 08:00:00+08:00 to 2027-01-03 08:00:00+08:00.
## Loan ledger by month and Monday-start week

| PH period | Days | Loans | Borrowers | Principal PHP | Loans/day | Approved at period end | Approved user-days | Loans/1,000 approved user-days |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-01 (edge) | 1 | 20 | 20 | 57,050.00 | 20.00 | 0 | 0 | n/a |
| 2026-09 | 30 | 1039 | 942 | 3,329,900.00 | 34.63 | 6113 | 162273 | 6.40 |
| 2026-10 | 31 | 2003 | 1699 | 6,345,950.00 | 64.61 | 7617 | 213157 | 9.40 |
| 2026-11 | 30 | 2684 | 2200 | 8,472,350.00 | 89.47 | 9153 | 252292 | 10.64 |
| 2026-12 | 31 | 3816 | 2920 | 12,202,400.00 | 123.10 | 10292 | 307118 | 12.43 |
| 2027-01 (edge) | 3 | 406 | 388 | 1,357,050.00 | 135.33 | 10292 | 30876 | 13.15 |

Matched calendar spans and an as-of-date check

| PH period | Days | Loans | Borrowers | Principal PHP | Loans/day | Approved at period end | Approved user-days | Loans/1,000 approved user-days |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-11-01 to 2026-11-30 | 30 | 2684 | 2200 | 8,472,350.00 | 89.47 | 9153 | 252292 | 10.64 |
| 2026-12-01 to 2026-12-30 | 30 | 3622 | 2800 | 11,621,050.00 | 120.73 | 10292 | 296826 | 12.20 |
| 2026-11-17 to 2026-11-23 | 7 | 631 | 601 | 1,996,700.00 | 90.14 | 8792 | 60496 | 10.43 |
| 2026-11-24 to 2026-11-30 | 7 | 562 | 531 | 1,778,250.00 | 80.29 | 9153 | 63012 | 8.92 |
| 2026-12-01 to 2026-12-07 | 7 | 646 | 615 | 2,120,200.00 | 92.29 | 9522 | 65586 | 9.85 |
| 2026-11-01 to 2026-11-07 | 7 | 710 | 670 | 2,228,100.00 | 101.43 | 7975 | 54708 | 12.98 |
| 2026-12-01 to 2026-12-28 | 28 | 3122 | 2496 | 9,992,800.00 | 111.50 | 10292 | 276242 | 11.30 |
| 2026-12-29 to 2026-12-31 | 3 | 694 | 637 | 2,209,600.00 | 231.33 | 10292 | 30876 | 22.48 |
| 2026-12-19 to 2026-12-25 | 7 | 780 | 729 | 2,442,950.00 | 111.43 | 10292 | 71700 | 10.88 |
| 2026-12-26 to 2026-12-31 | 6 | 1352 | 1186 | 4,279,400.00 | 225.33 | 10292 | 61752 | 21.89 |


| PH period | PH observed span | Days | Loans | Borrowers | Principal PHP | Loans/day | Approved at period end | Approved user-days | Loans/1,000 approved user-days |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2025-12-29 | 2026-01-01 | 1 | 20 | 20 | 57,050.00 | 20.00 | 0 | 0 | n/a |
| 2026-08-31 | 2026-09-01 to 2026-09-06 | 6 | 157 | 154 | 503,350.00 | 26.17 | 4921 | 28866 | 5.44 |
| 2026-09-07 | 2026-09-07 to 2026-09-13 | 7 | 198 | 195 | 658,550.00 | 28.29 | 5293 | 35908 | 5.51 |
| 2026-09-14 | 2026-09-14 to 2026-09-20 | 7 | 262 | 254 | 816,850.00 | 37.43 | 5648 | 38518 | 6.80 |
| 2026-09-21 | 2026-09-21 to 2026-09-27 | 7 | 300 | 291 | 937,300.00 | 42.86 | 5965 | 40785 | 7.36 |
| 2026-09-28 | 2026-09-28 to 2026-10-04 | 7 | 352 | 338 | 1,100,000.00 | 50.29 | 6311 | 43124 | 8.16 |
| 2026-10-05 | 2026-10-05 to 2026-10-11 | 7 | 382 | 370 | 1,272,200.00 | 54.57 | 6634 | 45458 | 8.40 |
| 2026-10-12 | 2026-10-12 to 2026-10-18 | 7 | 455 | 434 | 1,426,700.00 | 65.00 | 6962 | 47764 | 9.53 |
| 2026-10-19 | 2026-10-19 to 2026-10-25 | 7 | 472 | 448 | 1,513,350.00 | 67.43 | 7305 | 50082 | 9.42 |
| 2026-10-26 | 2026-10-26 to 2026-11-01 | 7 | 543 | 522 | 1,686,450.00 | 77.57 | 7661 | 52586 | 10.33 |
| 2026-11-02 | 2026-11-02 to 2026-11-08 | 7 | 731 | 693 | 2,289,650.00 | 104.43 | 8017 | 55064 | 13.28 |
| 2026-11-09 | 2026-11-09 to 2026-11-15 | 7 | 606 | 578 | 1,917,700.00 | 86.57 | 8394 | 57617 | 10.52 |
| 2026-11-16 | 2026-11-16 to 2026-11-22 | 7 | 613 | 584 | 1,934,600.00 | 87.57 | 8744 | 60146 | 10.19 |
| 2026-11-23 | 2026-11-23 to 2026-11-29 | 7 | 570 | 548 | 1,849,150.00 | 81.43 | 9111 | 62651 | 9.10 |
| 2026-11-30 | 2026-11-30 to 2026-12-06 | 7 | 642 | 608 | 2,073,600.00 | 91.71 | 9476 | 65217 | 9.84 |
| 2026-12-07 | 2026-12-07 to 2026-12-13 | 7 | 563 | 533 | 1,804,850.00 | 80.43 | 9826 | 67714 | 8.31 |
| 2026-12-14 | 2026-12-14 to 2026-12-20 | 7 | 795 | 741 | 2,585,000.00 | 113.57 | 10185 | 70210 | 11.32 |
| 2026-12-21 | 2026-12-21 to 2026-12-27 | 7 | 963 | 887 | 3,003,800.00 | 137.57 | 10292 | 71962 | 13.38 |
| 2026-12-28 | 2026-12-28 to 2027-01-03 | 7 | 1344 | 1165 | 4,334,550.00 | 192.00 | 10292 | 72044 | 18.66 |

## Promo campaign timing

promo_q4 has 23 ledger loans on or after September 1 before its first send, and 34427 delivered sends overall.

| Campaign | Scope | First attempt PH | Last attempt PH | First delivered PH | Last delivered PH | Attempts | Delivered | Reached users |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| promo_q4 | Full extract | 2026-09-01 09:00:00+08:00 | 2027-02-01 08:00:00+08:00 | 2026-09-01 09:00:00+08:00 | 2027-02-01 08:00:00+08:00 | 34963 | 34427 | 11945 |
| promo_q4 | December proxy | 2026-12-01 00:00:00+08:00 | 2026-12-28 08:00:00+08:00 | 2026-12-01 00:00:00+08:00 | 2026-12-28 08:00:00+08:00 | 15238 | 15035 | 6397 |
| promo_q4 | Late send burst | 2026-12-26 00:00:00+08:00 | 2026-12-28 08:00:00+08:00 | 2026-12-26 00:00:00+08:00 | 2026-12-28 08:00:00+08:00 | 7627 | 7513 | 3665 |


| Campaign | Variant | No-send records |
| --- | --- | --- |
| winback_nov | control | 883 |

## Delivery cohort for 2026-12-01 to 2026-12-31, 7-day windows

Reached users: 6,397. Eligible reached users: 2,926. Unique matched pairs: 2,926. Anchors: 2026-12-01 through 2026-12-21. Prior promo delivery among matched recipients: 1,282. Among comparators: 2,890.
Delivered a non-promo campaign in the post window: 1,148 recipients and 1,004 comparators.

| Window | User-days per group | Recipient loans | Recipient rate [95% CI] | Comparator loans | Comparator rate [95% CI] | Paired gap [95% CI] |
| --- | --- | --- | --- | --- | --- | --- |
| Earlier pre | 20482 | 200 | 9.76 [8.39, 11.14] | 147 | 7.18 [6.01, 8.34] | 2.59 [0.77, 4.40] |
| Immediate pre | 20482 | 211 | 10.30 [8.87, 11.73] | 156 | 7.62 [6.40, 8.83] | 2.69 [0.80, 4.58] |
| Post | 20482 | 364 | 17.77 [15.88, 19.66] | 162 | 7.91 [6.63, 9.19] | 9.86 [7.57, 12.16] |


Pre-period change in gap per 1,000 user-days (immediate pre less earlier pre): 0.10 [-2.46, 2.66]. Descriptive change in gap (post less immediate pre): 7.18 [4.21, 10.14].
## Delivery cohort for 2026-12-26 to 2026-12-31, 3-day windows

Reached users: 3,665. Eligible reached users: 3,109. Unique matched pairs: 3,109. Anchors: 2026-12-26 through 2026-12-28. Prior promo delivery among matched recipients: 1,627. Among comparators: 3,089.
Delivered a non-promo campaign in the post window: 1,131 recipients and 1,079 comparators.

| Window | User-days per group | Recipient loans | Recipient rate [95% CI] | Comparator loans | Comparator rate [95% CI] | Paired gap [95% CI] |
| --- | --- | --- | --- | --- | --- | --- |
| Earlier pre | 9327 | 127 | 13.62 [11.15, 16.08] | 87 | 9.33 [7.33, 11.33] | 4.29 [1.12, 7.46] |
| Immediate pre | 9327 | 112 | 12.01 [9.80, 14.21] | 102 | 10.94 [8.83, 13.04] | 1.07 [-1.93, 4.07] |
| Post | 9327 | 286 | 30.66 [26.98, 34.35] | 205 | 21.98 [18.91, 25.05] | 8.68 [3.81, 13.55] |


Pre-period change in gap per 1,000 user-days (immediate pre less earlier pre): -3.22 [-7.44, 1.01]. Descriptive change in gap (post less immediate pre): 7.61 [1.99, 13.23].
## Ledger attribution and borrower history

| PH month | Ledger tag | Borrower history | Loans | Borrowers | Principal PHP | Loan after delivered promo within 168h |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-01 | organic | first observed | 7 | 7 | 20,850.00 | 0 |
| 2026-01 | promo-attributed | first observed | 3 | 3 | 5,600.00 | 0 |
| 2026-01 | other campaign | first observed | 10 | 10 | 30,600.00 | 0 |
| 2026-09 | organic | first observed | 604 | 604 | 1,960,550.00 | 12 |
| 2026-09 | organic | repeat | 46 | 43 | 162,750.00 | 1 |
| 2026-09 | promo-attributed | first observed | 79 | 79 | 234,550.00 | 78 |
| 2026-09 | promo-attributed | repeat | 10 | 10 | 29,350.00 | 10 |
| 2026-09 | other campaign | first observed | 255 | 255 | 795,200.00 | 20 |
| 2026-09 | other campaign | repeat | 45 | 40 | 147,500.00 | 7 |
| 2026-10 | organic | first observed | 453 | 453 | 1,407,550.00 | 43 |
| 2026-10 | organic | repeat | 163 | 151 | 533,350.00 | 12 |
| 2026-10 | promo-attributed | first observed | 234 | 234 | 735,550.00 | 230 |
| 2026-10 | promo-attributed | repeat | 80 | 75 | 278,500.00 | 80 |
| 2026-10 | other campaign | first observed | 767 | 767 | 2,445,500.00 | 99 |
| 2026-10 | other campaign | repeat | 306 | 254 | 945,500.00 | 85 |
| 2026-11 | organic | first observed | 316 | 316 | 998,700.00 | 43 |
| 2026-11 | organic | repeat | 262 | 248 | 823,950.00 | 44 |
| 2026-11 | promo-attributed | first observed | 260 | 260 | 801,000.00 | 258 |
| 2026-11 | promo-attributed | repeat | 159 | 152 | 544,000.00 | 159 |
| 2026-11 | other campaign | first observed | 946 | 946 | 2,877,650.00 | 155 |
| 2026-11 | other campaign | repeat | 741 | 598 | 2,427,050.00 | 221 |
| 2026-12 | organic | first observed | 252 | 252 | 839,150.00 | 27 |
| 2026-12 | organic | repeat | 402 | 379 | 1,361,550.00 | 52 |
| 2026-12 | promo-attributed | first observed | 331 | 331 | 1,087,750.00 | 328 |
| 2026-12 | promo-attributed | repeat | 314 | 282 | 994,350.00 | 313 |
| 2026-12 | other campaign | first observed | 1052 | 1052 | 3,216,500.00 | 242 |
| 2026-12 | other campaign | repeat | 1465 | 1100 | 4,703,100.00 | 437 |
| 2027-01 | promo-attributed | first observed | 33 | 33 | 102,150.00 | 33 |
| 2027-01 | promo-attributed | repeat | 34 | 32 | 110,500.00 | 34 |
| 2027-01 | other campaign | first observed | 131 | 131 | 449,500.00 | 41 |
| 2027-01 | other campaign | repeat | 208 | 197 | 694,900.00 | 70 |


| PH month | Loans before approval day or with no approval date |
| --- | --- |
| 2026-01 | 20 |
| 2026-09 | 471 |
| 2026-10 | 721 |
| 2026-11 | 542 |
| 2026-12 | 184 |
| 2027-01 | 10 |

## Sensitivity checks

| PH month | Rows dropped in proximity sensitivity | Principal PHP dropped | Loans retained |
| --- | --- | --- | --- |
| 2026-01 | 0 | 0 | 20 |
| 2026-09 | 1 | 5300 | 1038 |
| 2026-10 | 1 | 2100 | 2002 |
| 2026-11 | 0 | 0 | 2684 |
| 2026-12 | 0 | 0 | 3816 |
| 2027-01 | 0 | 0 | 406 |


Approved-only numerator 2026-11-01 to 2026-11-30: 2142 loans / 252292 approved user-days = 8.49 per 1,000.

Approved-only numerator 2026-12-01 to 2026-12-31: 3632 loans / 307118 approved user-days = 11.83 per 1,000.
## Daily ledger and promo sends

| PH date | Loans/day | Borrowers | Principal PHP | Promo attempts | Delivered | First attempt PH | Last attempt PH |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-01-01 | 20 | 20 | 57,050.00 | 0 | 0 |  |  |
| 2026-09-01 | 23 | 23 | 88,100.00 | 2 | 2 | 09:00:00 | 23:00:00 |
| 2026-09-02 | 27 | 27 | 89,450.00 | 12 | 12 | 00:00:00 | 23:00:00 |
| 2026-09-03 | 32 | 32 | 106,950.00 | 15 | 15 | 04:00:00 | 22:00:00 |
| 2026-09-04 | 19 | 19 | 58,150.00 | 15 | 15 | 06:00:00 | 23:00:00 |
| 2026-09-05 | 27 | 27 | 79,000.00 | 22 | 22 | 00:00:00 | 22:00:00 |
| 2026-09-06 | 29 | 29 | 81,700.00 | 31 | 30 | 00:00:00 | 23:00:00 |
| 2026-09-07 | 27 | 27 | 78,050.00 | 34 | 33 | 00:00:00 | 23:00:00 |
| 2026-09-08 | 29 | 29 | 116,150.00 | 39 | 37 | 00:00:00 | 23:00:00 |
| 2026-09-09 | 26 | 26 | 79,700.00 | 48 | 46 | 01:00:00 | 23:00:00 |
| 2026-09-10 | 25 | 25 | 91,150.00 | 41 | 41 | 01:00:00 | 23:00:00 |
| 2026-09-11 | 29 | 29 | 89,500.00 | 58 | 55 | 00:00:00 | 23:00:00 |
| 2026-09-12 | 40 | 40 | 136,450.00 | 63 | 63 | 00:00:00 | 23:00:00 |
| 2026-09-13 | 22 | 22 | 67,550.00 | 65 | 65 | 00:00:00 | 23:00:00 |
| 2026-09-14 | 40 | 40 | 105,750.00 | 62 | 60 | 00:00:00 | 23:00:00 |
| 2026-09-15 | 32 | 32 | 87,550.00 | 78 | 76 | 00:00:00 | 23:00:00 |
| 2026-09-16 | 36 | 36 | 122,200.00 | 94 | 93 | 00:00:00 | 23:00:00 |
| 2026-09-17 | 38 | 37 | 109,650.00 | 84 | 81 | 00:00:00 | 23:00:00 |
| 2026-09-18 | 36 | 36 | 105,300.00 | 97 | 95 | 00:00:00 | 23:00:00 |
| 2026-09-19 | 42 | 42 | 148,700.00 | 102 | 102 | 00:00:00 | 23:00:00 |
| 2026-09-20 | 38 | 38 | 137,700.00 | 110 | 108 | 00:00:00 | 23:00:00 |
| 2026-09-21 | 42 | 42 | 148,450.00 | 102 | 102 | 00:00:00 | 23:00:00 |
| 2026-09-22 | 27 | 27 | 76,150.00 | 108 | 108 | 00:00:00 | 23:00:00 |
| 2026-09-23 | 36 | 36 | 115,850.00 | 125 | 123 | 00:00:00 | 23:00:00 |
| 2026-09-24 | 50 | 50 | 156,000.00 | 116 | 112 | 00:00:00 | 23:00:00 |
| 2026-09-25 | 36 | 35 | 128,100.00 | 140 | 139 | 00:00:00 | 23:00:00 |
| 2026-09-26 | 52 | 52 | 160,000.00 | 137 | 136 | 00:00:00 | 23:00:00 |
| 2026-09-27 | 57 | 57 | 152,750.00 | 129 | 124 | 00:00:00 | 23:00:00 |
| 2026-09-28 | 31 | 31 | 97,600.00 | 163 | 161 | 00:00:00 | 23:00:00 |
| 2026-09-29 | 41 | 41 | 119,300.00 | 152 | 149 | 00:00:00 | 23:00:00 |
| 2026-09-30 | 50 | 50 | 196,950.00 | 141 | 136 | 00:00:00 | 23:00:00 |
| 2026-10-01 | 56 | 56 | 179,300.00 | 158 | 156 | 00:00:00 | 23:00:00 |
| 2026-10-02 | 54 | 53 | 148,750.00 | 173 | 170 | 00:00:00 | 23:00:00 |
| 2026-10-03 | 50 | 50 | 145,150.00 | 178 | 176 | 00:00:00 | 23:00:00 |
| 2026-10-04 | 70 | 70 | 212,950.00 | 179 | 177 | 00:00:00 | 23:00:00 |
| 2026-10-05 | 61 | 61 | 218,800.00 | 168 | 164 | 00:00:00 | 23:00:00 |
| 2026-10-06 | 52 | 51 | 177,450.00 | 210 | 208 | 00:00:00 | 23:00:00 |
| 2026-10-07 | 51 | 50 | 146,100.00 | 214 | 211 | 00:00:00 | 23:00:00 |
| 2026-10-08 | 54 | 54 | 168,250.00 | 224 | 222 | 00:00:00 | 23:00:00 |
| 2026-10-09 | 48 | 48 | 162,650.00 | 213 | 207 | 00:00:00 | 23:00:00 |
| 2026-10-10 | 61 | 60 | 206,150.00 | 202 | 199 | 00:00:00 | 23:00:00 |
| 2026-10-11 | 55 | 55 | 192,800.00 | 215 | 212 | 00:00:00 | 23:00:00 |
| 2026-10-12 | 48 | 48 | 150,150.00 | 232 | 226 | 00:00:00 | 23:00:00 |
| 2026-10-13 | 60 | 60 | 176,550.00 | 227 | 223 | 00:00:00 | 23:00:00 |
| 2026-10-14 | 74 | 73 | 256,500.00 | 232 | 227 | 00:00:00 | 23:00:00 |
| 2026-10-15 | 64 | 63 | 179,250.00 | 272 | 268 | 00:00:00 | 23:00:00 |
| 2026-10-16 | 58 | 58 | 179,800.00 | 260 | 253 | 00:00:00 | 23:00:00 |
| 2026-10-17 | 73 | 73 | 227,700.00 | 272 | 265 | 00:00:00 | 23:00:00 |
| 2026-10-18 | 78 | 78 | 256,750.00 | 251 | 244 | 00:00:00 | 23:00:00 |
| 2026-10-19 | 78 | 77 | 250,700.00 | 273 | 267 | 00:00:00 | 23:00:00 |
| 2026-10-20 | 60 | 60 | 196,800.00 | 262 | 256 | 00:00:00 | 23:00:00 |
| 2026-10-21 | 71 | 70 | 228,700.00 | 248 | 246 | 00:00:00 | 23:00:00 |
| 2026-10-22 | 63 | 63 | 190,850.00 | 289 | 284 | 00:00:00 | 23:00:00 |
| 2026-10-23 | 64 | 64 | 224,550.00 | 274 | 267 | 00:00:00 | 23:00:00 |
| 2026-10-24 | 56 | 56 | 173,950.00 | 279 | 275 | 00:00:00 | 23:00:00 |
| 2026-10-25 | 80 | 79 | 247,800.00 | 293 | 287 | 00:00:00 | 23:00:00 |
| 2026-10-26 | 62 | 62 | 192,950.00 | 312 | 307 | 00:00:00 | 23:00:00 |
| 2026-10-27 | 82 | 82 | 268,750.00 | 325 | 320 | 00:00:00 | 23:00:00 |
| 2026-10-28 | 75 | 75 | 242,050.00 | 319 | 315 | 00:00:00 | 23:00:00 |
| 2026-10-29 | 80 | 80 | 246,750.00 | 307 | 303 | 00:00:00 | 23:00:00 |
| 2026-10-30 | 85 | 83 | 241,950.00 | 317 | 312 | 00:00:00 | 23:00:00 |
| 2026-10-31 | 80 | 79 | 255,100.00 | 338 | 336 | 00:00:00 | 23:00:00 |
| 2026-11-01 | 79 | 79 | 238,900.00 | 329 | 325 | 00:00:00 | 23:00:00 |
| 2026-11-02 | 85 | 85 | 287,950.00 | 336 | 333 | 00:00:00 | 23:00:00 |
| 2026-11-03 | 93 | 93 | 322,200.00 | 346 | 342 | 00:00:00 | 23:00:00 |
| 2026-11-04 | 115 | 114 | 364,050.00 | 335 | 329 | 00:00:00 | 23:00:00 |
| 2026-11-05 | 112 | 112 | 350,100.00 | 339 | 334 | 00:00:00 | 23:00:00 |
| 2026-11-06 | 112 | 112 | 345,350.00 | 282 | 277 | 00:00:00 | 23:00:00 |
| 2026-11-07 | 114 | 113 | 319,550.00 | 337 | 333 | 00:00:00 | 23:00:00 |
| 2026-11-08 | 100 | 100 | 300,450.00 | 348 | 344 | 00:00:00 | 23:00:00 |
| 2026-11-09 | 116 | 113 | 365,150.00 | 297 | 289 | 00:00:00 | 23:00:00 |
| 2026-11-10 | 77 | 76 | 265,000.00 | 307 | 301 | 00:00:00 | 23:00:00 |
| 2026-11-11 | 92 | 92 | 297,800.00 | 322 | 316 | 00:00:00 | 23:00:00 |
| 2026-11-12 | 76 | 75 | 221,000.00 | 345 | 339 | 00:00:00 | 23:00:00 |
| 2026-11-13 | 85 | 84 | 266,250.00 | 334 | 327 | 00:00:00 | 23:00:00 |
| 2026-11-14 | 83 | 83 | 256,250.00 | 320 | 315 | 00:00:00 | 23:00:00 |
| 2026-11-15 | 77 | 77 | 246,250.00 | 305 | 302 | 00:00:00 | 23:00:00 |
| 2026-11-16 | 75 | 75 | 251,150.00 | 342 | 333 | 00:00:00 | 23:00:00 |
| 2026-11-17 | 107 | 106 | 334,650.00 | 305 | 300 | 00:00:00 | 23:00:00 |
| 2026-11-18 | 109 | 107 | 335,950.00 | 332 | 324 | 00:00:00 | 23:00:00 |
| 2026-11-19 | 77 | 77 | 223,700.00 | 326 | 323 | 00:00:00 | 23:00:00 |
| 2026-11-20 | 95 | 93 | 276,950.00 | 328 | 325 | 00:00:00 | 23:00:00 |
| 2026-11-21 | 76 | 75 | 254,100.00 | 321 | 315 | 00:00:00 | 23:00:00 |
| 2026-11-22 | 74 | 73 | 258,100.00 | 305 | 299 | 00:00:00 | 23:00:00 |
| 2026-11-23 | 93 | 93 | 313,250.00 | 305 | 302 | 00:00:00 | 23:00:00 |
| 2026-11-24 | 72 | 72 | 235,600.00 | 305 | 301 | 00:00:00 | 23:00:00 |
| 2026-11-25 | 81 | 81 | 248,250.00 | 331 | 328 | 00:00:00 | 23:00:00 |
| 2026-11-26 | 80 | 80 | 257,600.00 | 324 | 319 | 00:00:00 | 23:00:00 |
| 2026-11-27 | 89 | 86 | 305,750.00 | 284 | 277 | 00:00:00 | 23:00:00 |
| 2026-11-28 | 73 | 72 | 224,300.00 | 294 | 283 | 00:00:00 | 23:00:00 |
| 2026-11-29 | 82 | 81 | 264,400.00 | 323 | 320 | 00:00:00 | 23:00:00 |
| 2026-11-30 | 85 | 85 | 242,350.00 | 282 | 278 | 00:00:00 | 23:00:00 |
| 2026-12-01 | 95 | 93 | 304,550.00 | 336 | 334 | 00:00:00 | 23:00:00 |
| 2026-12-02 | 89 | 87 | 297,650.00 | 291 | 290 | 00:00:00 | 23:00:00 |
| 2026-12-03 | 105 | 105 | 332,900.00 | 305 | 304 | 00:00:00 | 23:00:00 |
| 2026-12-04 | 83 | 82 | 316,800.00 | 277 | 273 | 00:00:00 | 23:00:00 |
| 2026-12-05 | 91 | 90 | 290,300.00 | 314 | 310 | 00:00:00 | 23:00:00 |
| 2026-12-06 | 94 | 94 | 289,050.00 | 294 | 289 | 00:00:00 | 23:00:00 |
| 2026-12-07 | 89 | 87 | 288,950.00 | 294 | 290 | 00:00:00 | 23:00:00 |
| 2026-12-08 | 80 | 79 | 259,950.00 | 336 | 333 | 00:00:00 | 23:00:00 |
| 2026-12-09 | 90 | 90 | 293,550.00 | 311 | 309 | 00:00:00 | 23:00:00 |
| 2026-12-10 | 76 | 76 | 241,750.00 | 298 | 291 | 00:00:00 | 23:00:00 |
| 2026-12-11 | 67 | 67 | 224,450.00 | 318 | 313 | 00:00:00 | 23:00:00 |
| 2026-12-12 | 81 | 80 | 231,400.00 | 321 | 317 | 00:00:00 | 23:00:00 |
| 2026-12-13 | 80 | 79 | 264,800.00 | 299 | 294 | 00:00:00 | 23:00:00 |
| 2026-12-14 | 95 | 95 | 299,700.00 | 304 | 298 | 00:00:00 | 23:00:00 |
| 2026-12-15 | 112 | 112 | 398,000.00 | 331 | 327 | 00:00:00 | 23:00:00 |
| 2026-12-16 | 128 | 127 | 425,750.00 | 309 | 303 | 00:00:00 | 23:00:00 |
| 2026-12-17 | 112 | 109 | 351,900.00 | 308 | 305 | 00:00:00 | 23:00:00 |
| 2026-12-18 | 117 | 117 | 368,600.00 | 294 | 291 | 00:00:00 | 23:00:00 |
| 2026-12-19 | 110 | 110 | 320,900.00 | 319 | 316 | 00:00:00 | 23:00:00 |
| 2026-12-20 | 121 | 119 | 420,150.00 | 311 | 308 | 00:00:00 | 23:00:00 |
| 2026-12-21 | 117 | 114 | 363,900.00 | 301 | 298 | 00:00:00 | 23:00:00 |
| 2026-12-22 | 125 | 125 | 362,250.00 | 302 | 299 | 00:00:00 | 23:00:00 |
| 2026-12-23 | 103 | 103 | 344,550.00 | 288 | 286 | 00:00:00 | 23:00:00 |
| 2026-12-24 | 108 | 108 | 333,900.00 | 258 | 255 | 00:00:00 | 23:00:00 |
| 2026-12-25 | 96 | 95 | 297,300.00 | 292 | 289 | 00:00:00 | 23:00:00 |
| 2026-12-26 | 155 | 153 | 518,950.00 | 2480 | 2432 | 00:00:00 | 23:00:00 |
| 2026-12-27 | 259 | 256 | 782,950.00 | 3682 | 3634 | 00:00:00 | 23:00:00 |
| 2026-12-28 | 244 | 237 | 767,900.00 | 1465 | 1447 | 00:00:00 | 08:00:00 |
| 2026-12-29 | 267 | 262 | 829,500.00 | 0 | 0 |  |  |
| 2026-12-30 | 233 | 228 | 798,750.00 | 0 | 0 |  |  |
| 2026-12-31 | 194 | 189 | 581,350.00 | 0 | 0 |  |  |
| 2027-01-01 | 214 | 212 | 692,950.00 | 0 | 0 |  |  |
| 2027-01-02 | 150 | 146 | 521,700.00 | 0 | 0 |  |  |
| 2027-01-03 | 42 | 42 | 142,400.00 | 0 | 0 |  |  |
| 2027-02-01 | unobserved |  |  | 35 | 35 | 08:00:00 | 08:00:00 |

