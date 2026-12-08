# PayLa claim 1 audit

The reported 10.5% versus 7.3% did not reproduce under the tested definitions. The ledger shows 14.03% for cashback A and 9.97% for limit-increase B. The raw gap favors A, but the engagement-weighted estimate is inconclusive. The recommendation to scale A is unproven. Under the agreed cost and margin assumptions, A trails B by PHP 33,067 on an equal cohort size. Keep A off the scale list pending a controlled retest and verification of actual payouts and margins. The results are usable with conditions for descriptive comparison and modeled economics. [Measurement rules v1.1](payla-measurement-rules.md) · [Calculation](payla-claim1.py)

## Reconciliation of the reported rates

The frontend numerator counts clients whose campaign row has `converted_7d = 1`. The ledger numerator counts clients with at least one qualifying loan. The same denominator applies to both sources on each row. Assigned means all eligible campaign clients, including failed deliveries. Delivered means `delivered = 1`. Opened means a recorded `opened = 1`. A blank value means untracked. [Calculation](payla-claim1.py)

| Arm | Population | Frontend positives / clients | Ledger borrowers / clients |
|---|---|---:|---:|
| A | Assigned | 133 / 1,290 (10.31%) | 181 / 1,290 (14.03%) |
| B | Assigned | 112 / 1,354 (8.27%) | 135 / 1,354 (9.97%) |
| A | Delivered | 132 / 1,275 (10.35%) | 180 / 1,275 (14.12%) |
| B | Delivered | 110 / 1,333 (8.25%) | 132 / 1,333 (9.90%) |
| A | Recorded opened | 0 eligible | 0 eligible |
| B | Recorded opened | 0 eligible | 0 eligible |

Raw November send rows yield frontend rates of 133/1,296 (10.26%) and 112/1,357 (8.25%). Using raw rows for all campaign dates gives 133/1,297 (10.25%) and 112/1,358 (8.25%). Using distinct, profile-linked clients for all dates gives 133/1,291 (10.30%) and 112/1,355 (8.27%). The reported pair remains unreconciled. The original dashboard query and filters would be needed to establish its origin. [Calculation](payla-claim1.py)

| Arm | Both positive | Frontend positive only | Ledger positive only | Both negative | Disagreement | Missing opens |
|---|---:|---:|---:|---:|---:|---:|
| A | 107 | 26 | 74 | 1,083 | 100 / 1,290 (7.75%) | 642 |
| B | 85 | 27 | 50 | 1,192 | 77 / 1,354 (5.69%) | 662 |
| Control | 46 | 11 | 80 | 745 | 91 / 882 (10.32%) | 882 |

The disagreement is the sum of the two one-sided positive cells. Every campaign client has a binary frontend flag. Control flags are shown for reconciliation of holdout records. [Calculation](payla-claim1.py)

## Ledger outcomes

For each profile-linked `winback_nov` client with a November 2026 anchor, count distinct `loan_id` with PHP principal greater than zero from the anchor timestamp inclusive to 168 hours later exclusive. Include all three products and retain pre-signup loans in the primary calculation per v1.1. Conversion is borrowers divided by assigned clients. Loan rate is qualifying loans divided by assigned clients. UTC+8 month cutoffs change zero cohort memberships and have no effect on elapsed hours. [Measurement rules v1.1](payla-measurement-rules.md) · [Calculation](payla-claim1.py)

| Arm | Assigned | Borrowers | Loans | Conversion (95% CI) | Loans/user (95% CI) |
|---|---:|---:|---:|---:|---:|
| A | 1,290 | 181 | 195 | 14.03% [12.24%, 16.03%] | 0.1512 [0.1302, 0.1729] |
| B | 1,354 | 135 | 141 | 9.97% [8.49%, 11.68%] | 0.1041 [0.0871, 0.1211] |
| Control | 882 | 126 | 139 | 14.29% [12.13%, 16.75%] | 0.1576 [0.1315, 0.1848] |

| Comparison | Conversion difference in pp (95% CI) | Difference in loans/user (95% CI) |
|---|---:|---:|
| A minus B | +4.06 [+1.59, +6.55] | +0.0470 [+0.0198, +0.0748] |
| A minus control | −0.25 [−3.30, +2.69] | −0.0064 [−0.0410, +0.0278] |
| B minus control | −4.32 [−7.19, −1.56] | −0.0535 [−0.0852, −0.0222] |

Conversion uses Wilson arm intervals and Newcombe difference intervals. The primary two-sided pooled proportion test gives p = 0.00129. Loan-rate and contribution intervals use 10,000 client bootstrap resamples with seed 20261208. The A loan and borrower outcomes stay paired during resampling. Assignment and its intended ratio are unconfirmed, so the intervals describe sampling variation conditional on the observed cohorts. The comparisons rank observed packages and cannot isolate the cashback effect. [Prior audit and sensitivities](payla-primary-audit.md)

Every control record is anchored November 3 at 09:00 UTC, while A and B run November 3–5. Another delivered campaign reached 556/882 controls (63.0%), 561/1,290 A clients (43.5%) and 615/1,354 B clients (45.4%) within their respective windows. The control contrasts are descriptive because exposure and timing differ. [Prior audit](payla-primary-audit.md) · [Calculation](payla-claim1.py)

## Engagement check

The weight for each stratum is its assigned client count in pooled A+B divided by 2,644. Multiply each arm's stratum rates by the same weights and sum. Intervals resample clients within arm and stratum with fixed weights. [Prior audit](payla-primary-audit.md)

| Engagement | Pooled weight | A clients / borrowers / loans | B clients / borrowers / loans | A conversion | B conversion | A loans/user | B loans/user |
|---|---:|---:|---:|---:|---:|---:|---:|
| Recent | 1,199/2,644 (45.35%) | 898 / 135 / 143 | 301 / 54 / 57 | 15.03% | 17.94% | 0.1592 | 0.1894 |
| Lapsed | 1,445/2,644 (54.65%) | 392 / 46 / 52 | 1,053 / 81 / 84 | 11.73% | 7.69% | 0.1327 | 0.0798 |
| Weighted | 100% | | | 13.23% | 12.34% | 0.1447 | 0.1295 |

A remains ahead in the weighted point estimate, by +0.89 pp (95% CI −2.15 to +3.92) and +0.0152 loans/user (95% CI −0.0193 to +0.0503). The ranking reverses within the recent stratum. The recorded recent share is 69.6% in A and 22.2% in B. The engagement snapshot may capture pre-send differences, post-send response, or both. The raw lead is therefore insufficient to call a reliable conversion winner. [Measurement rules v1.1](payla-measurement-rules.md) · [Prior audit](payla-primary-audit.md)

## Modeled contribution and break-even

Assume PHP 350 margin per loan after expected credit losses in both arms and one PHP 300 cashback payment for each A borrower. The payout ledger and arm-specific margins are unavailable. Message costs are outside the model. [Measurement rules v1.1](payla-measurement-rules.md)

`A minus B = 350 × (195/1,290 − 141/1,354) × 1,290 − 300 × 181`

The model credits A with 60.66 more loans at B's rate scaled to 1,290 clients, worth PHP 21,232.64, and charges PHP 54,300 cashback. The balance is PHP −33,067.36 (95% CI −41,586.86 to −24,465.12), or PHP −25.63 per assigned A client. Engagement weighting gives PHP −44,321.98 at the same cohort size (95% CI −56,317.75 to −32,572.13). B leads on modeled contribution across the v1.1 sensitivities. [Prior audit and sensitivity table](payla-primary-audit.md)

Let `a` and `b` denote borrower conversion and `kA` and `kB` loans per borrower. A breaks even when `a = 350 × kB × b / (350 × kA − 300)`. With one loan per borrower in both arms, A needs 7× B's rate. At the observed 1.077 and 1.044 loans per borrower and B's 9.97% conversion, A would need 47.29% conversion. Holding A's observed borrower count fixed instead, the threshold is 289.48 loans, so at least 290 whole loans versus 195 observed. The maximum cashback supported by the observed loan gap at PHP 350 margin is PHP 117.31 per A borrower. [Calculation](payla-claim1.py) · [Prior audit](payla-primary-audit.md)

## Run evidence

Run `python3 payla-claim1.py /Users/haji/Downloads/Payla` with NumPy installed and `payla-primary-audit.py` alongside it. The run used Python 3.13.18, NumPy 2.5.5 and SQLite 3.54.1. The script reuses the locked v1.1 audit implementation and prints aggregate diagnostics, input hashes and the SQLite cross-check. SQLite returned the same assigned, borrower and loan totals for all arms and the same contribution to the cent. A separate member's headline calculation is tracked in the group audit. [Calculation](payla-claim1.py) · [Prior audit and source fingerprints](payla-primary-audit.md)

The 123,954 raw comms rows reduce to 123,456 exact-distinct rows. Three winback send IDs each have a second client ID that fails the profile join. In A/B/control order, 1,292/1,356/884 distinct campaign rows become 1,291/1,355/883 after the profile join and 1,290/1,354/882 after excluding one February row per arm. No November client appears twice or crosses winback arms. The 9,998 unique loan IDs all join to profiles, with 9,968 positive, zero zero-principal and 30 negative-principal rows in the source. The November windows finish by November 12 at 23:00 UTC. Ledger dates run through January 3, 2027, so the windows fit within observed timestamps, although extract completeness and the meaning of future-dated records remain unconfirmed. [Calculation](payla-claim1.py) · [Prior audit](payla-primary-audit.md)
