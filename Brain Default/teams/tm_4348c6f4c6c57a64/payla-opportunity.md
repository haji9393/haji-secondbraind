# PayLa lifecycle opportunity sizing

**Usable with conditions** for descriptive sizing and experiment planning. Live eligibility, organic conversion and causal lift remain unverified. All counts use distinct customers within a cohort. Cohorts can overlap across entry stages. Snapshot stages are mutually exclusive. [Calculation](payla-opportunity.py)

The main read is through **2026-12-08 PH**, using a half-open cutoff at midnight 2026-12-09 PH. Naive source times are treated as UTC per the prior audit. Entry cohorts start 2026-09-01 PH, the start of sustained ledger coverage. Earlier loan rows are retained for history. Extract completeness, timezone and the date watermark require Data confirmation. [Prior date audit](payla-claim3.md)

## Cohort rules

- **First loan.** Entry at the later of signup and approval, with no earlier positive ledger or profile loan. Snapshot stock has approval and zero post-approval ledger loans, then screens out any earlier loan evidence.
- **Second loan.** Entry at the first post-approval loan, with no earlier positive ledger or profile loan marker. Snapshot stock has exactly one post-approval loan less than 60 days ago, then screens out evidence of earlier borrowing.
- **Lapsed borrowers.** Entry at the first observed crossing of 60 days after a post-approval loan without a newer loan or newer profile first-availment marker before that crossing. Snapshot stock last borrowed at least that long ago, with a veto for a more recent profile marker. Prior disbursement recency defines lapse here.
- **Recent repeat borrowers.** Entry at the second post-approval loan. Snapshot stock has two or more post-approval loans and last borrowed less than 60 days ago. Outcome is another loan. These customers may still have an open balance.

Every outcome is a distinct positive-principal ledger loan, any product, at or after anchor and strictly before window end. Loan-event anchors for second and recent repeat require a uniquely timed anchor and a strictly later outcome. Profile first-availment is used only as a history warning. Older profile-only borrowers with no post-approval ledger row are screened out of activation and have insufficient dated ledger history for repeat or winback. A post-approval ledger sequence still depends on historical coverage. [Calculation](payla-opportunity.py)

## Current audience and reachable proxy

| Stage | Total approved stage candidates | After history screen | After delinquency exclusion | After opt-out exclusion | After usable-channel proxy | Removed by no channel proxy |
| --- | --- | --- | --- | --- | --- | --- |
| First loan | 6440 | 3007 | 2639 | 2506 | 2064 | 442 |
| Second loan | 1777 | 506 | 444 | 387 | 369 | 18 |
| Lapsed borrowers | 404 | 396 | 352 | 331 | 324 | 7 |
| Recent repeat borrowers | 961 | 961 | 844 | 652 | 648 | 4 |

Stage totals cover 9,582 profiles with signup and approval before cutoff out of 12,000 profiles. Delinquency and opt-out use the supplied undated flags and retain explicit False only. Reach requires at least one historical delivery on a tariff-listed channel in the preceding 60 days at or after signup and approval, with push/in-app disabled for anyone whose uninstall flag is True or unknown. Customers without a logged delivery could still be contactable. Historical delivery alone cannot verify live contact details, tokens, in-app activity, channel-specific consent or active suppression. [Calculation](payla-opportunity.py)

Risk still needs a dated status and an eligibility rule covering open loans, repayment/settlement, affordability, available limit, returns or reversals, fraud, blocked accounts and any cooling-off rule. The static profile credit limit, loan due date and repaid-on-time field do not establish those facts. CRM needs current opt-out and consent by channel, global frequency caps, and an overlap/suppression policy that preserves required servicing communications. Risk, Finance and Philippine Legal/Compliance sign-off are pending. [Project brief](../../projects/lifecycle-bnpl-ph/README.md)

## Recent entry flow

| PH month | First loan | Second loan | Lapsed borrowers | Recent repeat borrowers |
| --- | --- | --- | --- | --- |
| 2026-09 | 1400 | 82 | 0 | 47 |
| 2026-10 | 1282 | 239 | 9 | 244 |
| 2026-11 | 1036 | 332 | 304 | 537 |
| 2026-12 through cutoff | 243 | 103 | 125 | 163 |

Counts are stage entrants under the event rules before undated snapshot flags. A customer contributes once per stage. Lapsed inflow has a warm-up because recent historical loans begin in September. A recently approved entrant may have no prior delivery even with a valid channel. [Calculation](payla-opportunity.py)

## Observed conversion under existing communications
Each cell is borrowers / mature customers. Each horizon uses only complete windows. Stock starts at 2026-11-01 PH and uses the same history screen as the current audience. The historical delivery slice uses only pre-anchor deliveries, without undated flags. This is business-as-usual borrowing with overlapping communications. The prior winback control received other campaigns, and these rates establish neither organic conversion nor incrementality. [Calculation](payla-opportunity.py) · [Winback audit](payla-primary-audit.md)

| Stage | Cohort | 7d | 14d | 30d |
| --- | --- | --- | --- | --- |
| First loan | Entry | 130/3,747 (3.47%) | 268/3,519 (7.62%) | 455/2,970 (15.32%) |
| First loan | Stock | 74/2,800 (2.64%) | 137/2,800 (4.89%) | 294/2,800 (10.50%) |
| First loan | Stock with prior delivery | 57/1,803 (3.16%) | 96/1,803 (5.32%) | 196/1,803 (10.87%) |
| Second loan | Entry | 39/672 (5.80%) | 60/583 (10.29%) | 92/408 (22.55%) |
| Second loan | Stock | 18/268 (6.72%) | 28/268 (10.45%) | 47/268 (17.54%) |
| Second loan | Stock with prior delivery | 16/251 (6.37%) | 25/251 (9.96%) | 43/251 (17.13%) |
| Lapsed borrowers | Entry | 20/328 (6.10%) | 32/229 (13.97%) | 18/70 (25.71%) |
| Lapsed borrowers | Stock | 0/9 (0.00%) | 1/9 (11.11%) | 4/9 (44.44%) |
| Lapsed borrowers | Stock with prior delivery | 0/7 (0.00%) | 1/7 (14.29%) | 3/7 (42.86%) |
| Recent repeat borrowers | Entry | 90/849 (10.60%) | 142/716 (19.83%) | 166/437 (37.99%) |
| Recent repeat borrowers | Stock | 47/293 (16.04%) | 64/293 (21.84%) | 111/293 (37.88%) |
| Recent repeat borrowers | Stock with prior delivery | 47/284 (16.55%) | 64/284 (22.54%) | 110/284 (38.73%) |

Extending the loan watermark to the last full PH date before the final recorded event (2027-01-02) adds 3,454 positive loan events. These dates are unverified. Already-mature main windows are unchanged by construction. Below, the middle line allows more of the original entrants to mature. The final line also adds later entrants. [Calculation](payla-opportunity.py)

| Stage | Entry sensitivity | 7d | 14d | 30d |
| --- | --- | --- | --- | --- |
| First loan | Main cutoff | 130/3,747 (3.47%) | 268/3,519 (7.62%) | 455/2,970 (15.32%) |
| First loan | Original entrants, extended outcomes | 139/3,961 (3.51%) | 305/3,961 (7.70%) | 613/3,816 (16.06%) |
| First loan | Extended entrants and outcomes | 161/4,361 (3.69%) | 344/4,278 (8.04%) | 613/3,816 (16.06%) |
| Second loan | Main cutoff | 39/672 (5.80%) | 60/583 (10.29%) | 92/408 (22.55%) |
| Second loan | Original entrants, extended outcomes | 41/756 (5.42%) | 69/756 (9.13%) | 145/700 (20.71%) |
| Second loan | Extended entrants and outcomes | 57/993 (5.74%) | 85/883 (9.63%) | 145/700 (20.71%) |
| Lapsed borrowers | Main cutoff | 20/328 (6.10%) | 32/229 (13.97%) | 18/70 (25.71%) |
| Lapsed borrowers | Original entrants, extended outcomes | 24/438 (5.48%) | 49/438 (11.19%) | 93/362 (25.69%) |
| Lapsed borrowers | Extended entrants and outcomes | 55/841 (6.54%) | 79/669 (11.81%) | 93/362 (25.69%) |
| Recent repeat borrowers | Main cutoff | 90/849 (10.60%) | 142/716 (19.83%) | 166/437 (37.99%) |
| Recent repeat borrowers | Original entrants, extended outcomes | 103/991 (10.39%) | 202/991 (20.38%) | 337/891 (37.82%) |
| Recent repeat borrowers | Extended entrants and outcomes | 187/1,468 (12.74%) | 272/1,268 (21.45%) | 337/891 (37.82%) |


| Stage | Dec 8 screened stock, sensitivity only |
| --- | --- |
| First loan | 7d 68/3,007 (2.26%); 14d 171/3,007 (5.69%); 30d n/a |
| Second loan | 7d 15/506 (2.96%); 14d 42/506 (8.30%); 30d n/a |
| Lapsed borrowers | 7d 25/396 (6.31%); 14d 61/396 (15.40%); 30d n/a |
| Recent repeat borrowers | 7d 100/961 (10.41%); 14d 210/961 (21.85%); 30d n/a |


## Timing and channels
Timing is conditional on borrowing within the longest mature window. Delivery figures cover current reachable proxy customers over the prior 60 days, after approval/signup, excluding push and in-app for uninstalled profiles. Delivery rates are per attempt. Unique recipients can appear in several channels. [Calculation](payla-opportunity.py)

| Stage | Median days to loan, entry converters | Median days to loan, stock converters |
| --- | --- | --- |
| First loan | 14.4 (n=455) | 15.3 (n=294) |
| Second loan | 15.1 (n=92) | 10.0 (n=47) |
| Lapsed borrowers | 12.6 (n=18) | 21.3 (n=4) |
| Recent repeat borrowers | 12.6 (n=166) | 10.3 (n=111) |


| Stage | Channel | Delivered / attempts | Unique delivered | Tariff PHP |
| --- | --- | --- | --- | --- |
| First loan | email | 1,841/1,862 (98.87%) | 1230 | 0.1 |
| First loan | inapp | 1,078/1,088 (99.08%) | 856 | 0.0 |
| First loan | push | 1,948/1,984 (98.19%) | 1263 | 0.0 |
| First loan | sms | 219/221 (99.10%) | 204 | 0.6 |
| First loan | viber | 687/696 (98.71%) | 584 | 0.35 |
| Second loan | email | 438/447 (97.99%) | 243 | 0.1 |
| Second loan | inapp | 243/247 (98.38%) | 173 | 0.0 |
| Second loan | push | 447/455 (98.24%) | 245 | 0.0 |
| Second loan | sms | 90/90 (100.00%) | 69 | 0.6 |
| Second loan | viber | 187/191 (97.91%) | 124 | 0.35 |
| Lapsed borrowers | email | 380/383 (99.22%) | 219 | 0.1 |
| Lapsed borrowers | inapp | 148/151 (98.01%) | 112 | 0.0 |
| Lapsed borrowers | push | 454/468 (97.01%) | 235 | 0.0 |
| Lapsed borrowers | sms | 262/270 (97.04%) | 160 | 0.6 |
| Lapsed borrowers | viber | 222/225 (98.67%) | 150 | 0.35 |
| Recent repeat borrowers | email | 1,515/1,536 (98.63%) | 511 | 0.1 |
| Recent repeat borrowers | inapp | 426/436 (97.71%) | 244 | 0.0 |
| Recent repeat borrowers | push | 1,186/1,209 (98.10%) | 455 | 0.0 |
| Recent repeat borrowers | sms | 990/1,008 (98.21%) | 463 | 0.6 |
| Recent repeat borrowers | viber | 734/743 (98.79%) | 381 | 0.35 |


| Stage | Prior delivered campaign | Unique recipients |
| --- | --- | --- |
| First loan | activation_q4 | 1258 |
| First loan | promo_q4 | 1248 |
| First loan | first_avail_nudge_q4 | 1233 |
| First loan | repayment_reminder_q4 | 27 |
| First loan | upsell_limit_q4 | 19 |
| First loan | winback_nov | 2 |
| First loan | repay_alwayson | 1 |
| Second loan | activation_q4 | 249 |
| Second loan | promo_q4 | 244 |
| Second loan | first_avail_nudge_q4 | 231 |
| Second loan | repayment_reminder_q4 | 35 |
| Second loan | upsell_limit_q4 | 18 |
| Second loan | winback_nov | 17 |
| Second loan | repay_alwayson | 1 |
| Lapsed borrowers | activation_q4 | 213 |
| Lapsed borrowers | promo_q4 | 205 |
| Lapsed borrowers | repayment_reminder_q4 | 182 |
| Lapsed borrowers | upsell_limit_q4 | 152 |
| Lapsed borrowers | winback_nov | 104 |
| Lapsed borrowers | first_avail_nudge_q4 | 31 |
| Lapsed borrowers | repay_alwayson | 13 |
| Recent repeat borrowers | repayment_reminder_q4 | 507 |
| Recent repeat borrowers | activation_q4 | 442 |
| Recent repeat borrowers | promo_q4 | 437 |
| Recent repeat borrowers | upsell_limit_q4 | 356 |
| Recent repeat borrowers | winback_nov | 226 |
| Recent repeat borrowers | first_avail_nudge_q4 | 50 |
| Recent repeat borrowers | repay_alwayson | 37 |

Campaign history below counts any real-channel delivery during the mature historical entry window, regardless of the current flags. It describes campaign overlap for the baseline population. [Calculation](payla-opportunity.py)

| Stage | Delivered during mature entry window | Unique recipients / entrants |
| --- | --- | --- |
| First loan | activation_q4 | 959/2,970 (32.29%) |
| First loan | promo_q4 | 917/2,970 (30.88%) |
| First loan | repayment_reminder_q4 | 650/2,970 (21.89%) |
| First loan | upsell_limit_q4 | 445/2,970 (14.98%) |
| First loan | first_avail_nudge_q4 | 390/2,970 (13.13%) |
| First loan | winback_nov | 277/2,970 (9.33%) |
| First loan | repay_alwayson | 34/2,970 (1.14%) |
| Second loan | promo_q4 | 206/408 (50.49%) |
| Second loan | activation_q4 | 182/408 (44.61%) |
| Second loan | first_avail_nudge_q4 | 151/408 (37.01%) |
| Second loan | repayment_reminder_q4 | 60/408 (14.71%) |
| Second loan | upsell_limit_q4 | 33/408 (8.09%) |
| Second loan | winback_nov | 20/408 (4.90%) |
| Second loan | repay_alwayson | 3/408 (0.74%) |
| Lapsed borrowers | activation_q4 | 36/70 (51.43%) |
| Lapsed borrowers | repayment_reminder_q4 | 33/70 (47.14%) |
| Lapsed borrowers | promo_q4 | 27/70 (38.57%) |
| Lapsed borrowers | upsell_limit_q4 | 21/70 (30.00%) |
| Lapsed borrowers | winback_nov | 11/70 (15.71%) |
| Lapsed borrowers | first_avail_nudge_q4 | 2/70 (2.86%) |
| Lapsed borrowers | repay_alwayson | 2/70 (2.86%) |
| Recent repeat borrowers | repayment_reminder_q4 | 250/437 (57.21%) |
| Recent repeat borrowers | promo_q4 | 238/437 (54.46%) |
| Recent repeat borrowers | activation_q4 | 215/437 (49.20%) |
| Recent repeat borrowers | upsell_limit_q4 | 148/437 (33.87%) |
| Recent repeat borrowers | winback_nov | 101/437 (23.11%) |
| Recent repeat borrowers | first_avail_nudge_q4 | 37/437 (8.47%) |
| Recent repeat borrowers | repay_alwayson | 19/437 (4.35%) |

## Contribution and experiment sizing

PHP 350 per additional loan is Haji's historical modeling assumption for the winback audit, with expected credit loss already embedded under those rules. The current CSVs contain principal and send tariffs, with no verified margin by lifecycle stage. Stage-specific defaults, collection and funding costs are unknown. Use these economics as a sensitivity and reprice with Finance/Risk. [Prior measurement rules](payla-measurement-rules.md) · [Calculation](payla-opportunity.py)

Assume one incremental loan per incremental borrower and one message attempt per treated customer. For the message-only scenario the customer is assigned the lowest-tariff historically delivered channel (ties ordered by channel name), and the offer cost is zero. Cost covers every modeled send. This scales the full reachable proxy stock as treated. In an equal-split pilot, only treatment incurs these costs. At lift L in decimal form, modeled contribution is N × 350 × L − total tariff − offer payout. Message-only break-even is total tariff / (N × margin). Platform, creative and operational costs are unpriced.
Cashback sensitivity pays PHP 300 to every treated borrower, including those who would have borrowed anyway. Its payout is N × cashback × (historical stock proxy baseline + L). Break-even is (tariff per customer + cashback × baseline) / (margin − cashback), subject to the remaining conversion headroom. All break-even values are absolute lift.

| Stage | Treated proxy N | Gross PHP per point | Total send PHP | Net PHP at +1pp, no offer | Break-even, no offer | Net PHP at +1pp, cashback | Break-even, cashback |
| --- | --- | --- | --- | --- | --- | --- | --- |
| First loan | 2064 | 7,224.00 | 78.75 | 7,145.25 | 0.011% | -66,358.56 | 65.30% |
| Second loan | 369 | 1,291.50 | 12.20 | 1,279.30 | 0.009% | -18,792.24 | unattainable |
| Lapsed borrowers | 324 | 1,134.00 | 15.05 | 1,118.95 | 0.013% | -41,510.19 | unattainable |
| Recent repeat borrowers | 648 | 2,268.00 | 22.75 | 2,245.25 | 0.010% | -74,994.52 | unattainable |

Power uses the 30-day stock baseline with prior delivery, a two-arm equal-allocation normal approximation for proportions, 80% power and 5% two-sided alpha. This plans a conversion outcome. A contribution-powered test needs per-customer profit variance. Point lifts are planning scenarios. No historical gap is used as lift. [Calculation](payla-opportunity.py)

| Stage | Stock proxy p0 | Per arm +2pp | Per arm +3pp | Current proxy per arm | Extra total users +2pp | Extra total users +3pp |
| --- | --- | --- | --- | --- | --- | --- |
| First loan | 196/1,803 (10.87%) | 4105 | 1890 | 1032 | 6,146 | 1,716 |
| Second loan | 43/251 (17.13%) | 5825 | 2644 | 184 | 11,281 | 4,919 |
| Lapsed borrowers | 3/7 (42.86%) | 9662 | 4304 | 162 | 19,000 | 8,284 |
| Recent repeat borrowers | 110/284 (38.73%) | 9397 | 4193 | 324 | 18,146 | 7,738 |

The historical lapsed stock is sparse and precedes most of the observed inflow. Use its economics and power as sensitivity only. For a triggered test, the event-entry alternative below uses its own mature baseline. An audience re-screen and an updated baseline are required before locking enrollment. [Calculation](payla-opportunity.py)

| Stage | Entry p0 | Per arm +2pp | Per arm +3pp |
| --- | --- | --- | --- |
| First loan | 455/2,970 (15.32%) | 5359 | 2440 |
| Second loan | 92/408 (22.55%) | 7065 | 3185 |
| Lapsed borrowers | 18/70 (25.71%) | 7682 | 3454 |
| Recent repeat borrowers | 166/437 (37.99%) | 9334 | 4167 |

Randomize eligible clients and read by original assignment once the last client's full window matures. Suppress the test message and competing discretionary campaigns consistently by arm, verify delivery leakage, keep necessary servicing traffic equivalent, and check allocation balance and credit outcomes. A decision needs a confidence interval on incremental contribution and Risk-approved guardrails.

## Reproduction and reconciliation

Run `python3 -B payla-opportunity.py "/Users/haji/Downloads/Payla" > payla-opportunity.md` with [shared cleaning](payla-claims-data-check.py) next to it. Python 3.13.18 and SQLite 3.54.1. SQLite matched 64 aggregate checks across current funnel counts and the mature-window numerators/denominators. SQL consumes the same cleaned events and independently derives the current funnel and the window counts from the supplied cohort anchors. It does not independently validate the input extracts or the event-based entrant anchors.

| Input | Raw rows | After key cleaning | SHA-256 |
| --- | --- | --- | --- |
| users.csv | 12000 | 12000 | 5b59a2a58e29e2394b31def8ba6431c8304bdc6379584058eca1dd1568143cc7 |
| transactions.csv | 9998 | 9998 | f7f4bc6b4f5bbe6c88a90fba5df385f913755d0892b27806f31051c822332d0e |
| comms_log.csv | 123954 | 123392 | fb571560d13a05d7d3b3cbc3f1c4fab6ecaef029dc6b11adc83109e51d66fcaa |
| campaign_costs.csv | 5 | 5 | aac264848ecd6a45252facb2c7f6ca3e2ae82956cf83a0ad710299d031ba247b |

Key-cleaning counts (nonzero) are profiles {}, loans {}, and sends {'exact duplicate rows removed': 498, 'repeated IDs in raw rows': 559, 'distinct IDs with conflicts': 62, 'conflicting recipient rows removed after profile match': 60, 'unresolved key conflict rows removed': 4}. After chronological and profile joins, 8,000 loan rows and 122,509 real-channel send rows feed the analysis. Excluded loan rows {'before approval/signup or missing approval': 1968, 'negative principal': 30} and send rows {'non-send label': 883}. Loan events after cutoff before validation against approval/signup total 3,496. Send IDs with unresolved conflicts are excluded under the shared cleaning rules. Holdout pseudo-sends are excluded from delivery and tariff counts. The gzip copy and channel summary are outside the calculation. The ledger uses distinct loan IDs as supplied.
