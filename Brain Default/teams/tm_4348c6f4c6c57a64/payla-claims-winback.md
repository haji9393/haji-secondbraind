# BillEase PayLa | CEO claims and winback decision

Stop all three claims as written. Scale neither winback variant at the stated economics, keep the current push allocation, and withhold a decision on repeating the holiday promo until its incremental value can be measured. The synthetic extract is **usable with conditions** for descriptive counts and modeled economics. Causal impact is **unverified**. [Assignment #1278 and data checks](payla-data-check.md) · [Live calculator](payla-live.py)

## 1. Cashback beat the limit increase

**Stop.** The 10.5% and 7.3% pair did not reproduce in the raw or cleaned November cuts tested. For logged assignments, the frontend gives 133/1,290 (10.31%) for A and 112/1,354 (8.27%) for B. Among delivered rows it gives 132/1,275 (10.35%) and 110/1,333 (8.25%). The ledger gives 181/1,290 (14.03%) and 135/1,354 (9.97%), against 126/882 (14.29%) for control. One customer counts once and failed deliveries stay in the assigned denominator. The three February labels have incomplete follow-up and are excluded. [Live calculator](payla-live.py) · [Earlier Claim 1 reconciliation](payla-claim1.md)

The recorded recency mix is 69.6% recent for A, 22.2% for B, and 46.5% for control. The iOS shares are 32.9%, 30.2%, and 27.9%. Current delinquency is 10.7%, 12.2%, and 11.2%. The observed A–B borrower gap narrows from +4.06 points to +0.89 points (approximate 95% CI −2.07 to +3.86) at the same pooled A+B recency mix. Control anchors all occur on November 3 at 09:00 UTC and A/B anchors span November 3–5. Other logged campaign deliveries within seven days reach 556/882 of control, 561/1,290 of A, and 615/1,354 of B. No client crosses labels. Data and Campaign Ops need the allocation manifest, intended split, assignment times, and pre-assignment profile values before reading these as randomized effects. The raw ranking is unsafe as a causal claim. [Live calculator](payla-live.py) · [Prior assignment audit](payla-claim1.md)

| Snapshot recency | A borrowers / assigned | B borrowers / assigned | Control borrowers / assigned |
| --- | ---: | ---: | ---: |
| Recent | 135/898 (15.03%) | 54/301 (17.94%) | 80/410 (19.51%) |
| Lapsed | 46/392 (11.73%) | 81/1,053 (7.69%) | 46/472 (9.75%) |

> CEO wording. “Seven-day ledger conversion was 14.03% for cashback, 9.97% for the limit increase and 14.29% for the logged holdout. The groups differ in engagement and other campaign exposure. Both offers trail the holdout on modeled net value, so I recommend scaling neither.” [Live calculator](payla-live.py)

## 2. iOS converts almost twice as well as Android

**Stop.** At least two exact filters yield the reported rounded pair. The original report query is missing, so the source denominator is unresolved. The first row below uses delivered real-channel sends across all campaigns and all dates, including some with incomplete ledger follow-up. The second counts all real-channel November attempts in Manila time for customers whose current snapshot says `opted_out=False`. Both divide frontend-positive sends by all sends per OS in that cut. Neither identifies a push effect. [Live calculator](payla-live.py) · [Earlier search across 24,244 comparisons](payla-claim2.md)

| Filter and measure | iOS | Android |
| --- | ---: | ---: |
| BNPL-first, delivered across channels, frontend | 1,854/17,095 (10.845%) | 2,288/38,050 (6.013%) |
| November, snapshot opted_out=False, attempts across channels, frontend | 938/8,673 (10.815%) | 1,124/18,715 (6.006%) |
| Same November slice, ledger | 1,201/8,673 (13.85%) | 2,440/18,715 (13.04%) |
| All mature attempts, frontend / ledger | 11.15% / 18.14% | 6.01% / 17.53% |
| Mature push attempts, frontend / ledger | 11.79% / 18.77% | 6.56% / 17.74% |
| Push, flag only / ledger only | 473 / 1,244 of 11,043 | 6 / 2,822 of 25,198 |
| Push delivery / opens blank / clicks blank | 98.35% / 100% / 94.53% | 98.36% / 100% / 94.02% |

Ledger rates count attempts with at least one same-client loan in the next 168 hours. A loan can fall in multiple windows. iOS push attempts skew somewhat more recent (46.62% vs 43.89%) and the all-channel gap drops from +0.61 to +0.47 points at a common mix of channel, program, first product, recency, segment, and credit-limit band. The push gap is +1.04 points raw and +1.00 point at the common mix. Its raw 95% CI is −0.31 to +2.38 points with client-clustered errors in the prior audit. The profile OS can differ from the receiving device. The cost schedule charges PHP 0 per push attempt on both OSs. To decide whether to shift capacity, randomize push versus no push by customer within each OS and compare ledger uplift with the other communications held to the same policy. [Live calculator](payla-live.py) · [Prior OS audit and interval method](payla-claim2.md)

> CEO wording. “Among comparable push attempts, seven-day ledger conversion was 18.77% on iOS and 17.74% on Android. We have no verified push holdout by operating system, so I would keep the current allocation.” [Live calculator](payla-live.py)

## 3. The December holiday promo worked

**Stop.** The full fictional month has 3,816 loans versus 2,684 in November, an increase of 42.2%. September and October have 1,039 and 2,003 loans. The extract extends beyond the December 8 session date. Through the first seven completed Manila days, there are 646 December loans against 710 in November. The full-month figure describes the extract and needs that qualifier. [Live calculator](payla-live.py) · [Source date checks](payla-data-check.md)

The only promo ID is `promo_q4`, first observed September 1 at 09:00 Manila time, when regular ledger coverage also begins. There is no usable pre-launch trend for September. The possible holiday burst is December 26–28, with 2,480, 3,682, and 1,465 attempts, respectively. The loan rate was already up before the burst, from 80.43/day on December 7–13 to 113.57/day on December 14–20 despite nearly identical weekly promo attempt counts (2,177 and 2,176). December 29–31 has 694 loans and zero logged promo attempts. Prior deliveries and incomplete send coverage are possible explanations. Full daily and weekly counts are in the calculator. [Live calculator](payla-live.py) · [Prior December audit](payla-claim3.md)

| Approved before Dec 20 (Manila) | Users | Dec 20–25 loans | Dec 26–31 loans | Pre / post loans per 1,000 user-days |
| --- | ---: | ---: | ---: | ---: |
| Logged promo delivery Dec 26–28 | 3,097 | 235 | 537 | 12.65 / 28.90 |
| No logged promo delivery Dec 26–28 | 7,040 | 416 | 761 | 9.85 / 18.02 |

Both groups rose and recipients started higher. The post period includes the burst days. A person classified as reached can have borrowed before their first burst delivery. Non-recipients could have earlier promo exposure, failed attempts, or other campaign exposure. Treat these rates as a calendar comparison. The only explicit holdout markers in the extract belong to winback. Before deciding to repeat the promo, confirm holiday scope and dates, then randomize eligible customers to promo versus holdout under the same other-send policy and read ledger loans per assigned user and net value. [Live calculator](payla-live.py) · [Prior December audit](payla-claim3.md)

> CEO wording. “The full synthetic December extract shows 42% more loans than November. Borrowing was climbing before the late-December send burst and rose among customers without a logged burst delivery. We need a promo holdout before deciding whether to scale next year.” [Live calculator](payla-live.py)

## Winback economics and decision

A cashback costs PHP 300 for **every** eligible seven-day A borrower, including customers who would borrow anyway. Charge per attempted send using the schedule. Mean distribution cost is PHP 0.2091 for A and PHP 0.2121 for B, or PHP 269.75 and PHP 287.20 across their respective assigned arms. Control has no winback send. PHP 350 contribution per incremental loan after expected credit loss is a given. The live calculator's net-value table uses one incremental loan per incremental borrower as a proxy. [Campaign costs and provenance](payla-data-check.md) · [Live calculator](payla-live.py)

`Net PHP/1,000 = 1,000 × [350 × (variant borrower rate − comparator borrower rate) − 300 × A payout rate − difference in send cost per assigned customer]`

| Seven-day comparison | Borrower lift pp [95% CI] | Net PHP/1,000 [95% CI] | Net at lower / upper lift endpoints |
| --- | ---: | ---: | ---: |
| A vs control | −0.25 [−3.30, +2.69] | −43,194 [−51,336, −35,051] | −44,716 / −41,723 |
| B vs control | −4.32 [−7.19, −1.56] | −15,316 [−25,145, −5,486] | −25,385 / −5,686 |
| A vs B | +4.06 [+1.59, +6.55] | −27,878 [−33,545, −22,211] | −29,116 / −26,632 |

Borrower lift intervals use Newcombe differences of Wilson score bounds. Modeled net intervals use the standard error of the difference in customer-level contribution scores, preserving the relationship between borrowing and A payout. The endpoint column changes the lift while fixing comparator conversion and mean costs. When payout and outcome windows coincide, A payout moves with A conversion. With different windows, the endpoint calculation fixes the observed payout rate. All intervals describe sampling variation in the logged cohorts and leave allocation, overlapping exposure, and timing uncertainty unresolved. [Live calculator](payla-live.py)

Under the one-loan-per-borrower proxy, A would need **100.42% conversion against control**, which is infeasible, or **69.79% against B**. The numerator for A break-even against control is `350 × control rate + A send cost`, divided by `350 − 300`. Counting every positive ledger loan gives **−PHP 44,554 per 1,000 assigned for A** and **−PHP 18,923 for B** versus control. Under that loan-count model, if A keeps its observed 195 loans per 181 borrowers, A needs **71.84% borrower conversion against control**. Both models support scaling neither offer. B is cheaper than A and is the better candidate for a fresh test if Risk approves the limit treatment. Test it against a verified, same-time user-level holdout with identical other-send rules, an assignment manifest, mature ledger outcomes, and credit and repayment guardrails. [Live calculator](payla-live.py) · [Project brief](../../projects/lifecycle-bnpl-ph/README.md)

### Reconciliation with #1263

The 7-day rerun matches the prior counts and the +4.06-point A–B raw lift. The earlier audit credits **every** qualifying loan and omits message costs. On A's 1,290-customer base, `350 × (195/1290 − 141/1354) × 1290 − 300 × 181` yields **PHP −33,067.36**. The requested borrower-based formula with send costs yields **PHP −35,962.74** on that same base (about PHP −27,878 per 1,000). The earlier 47.29% A break-even versus B uses observed loans per borrower and excludes send costs. The conversion point estimate is unchanged and the recency interval differs slightly because this calculator uses a fixed-weight normal approximation and the earlier audit used within-stratum bootstrap. The decision holds under both economic methods. [Prior Claim 1 audit](payla-claim1.md) · [Live calculator](payla-live.py)

## Live rerun

From the team directory, run the calculator with Python 3. No third-party packages are required. Edit the inputs at the top, or use the command-line switches below. `SEND_COSTS` overrides individual channel prices from the assignment CSV. Use `--data-folder` if the source folder moves. [Live calculator](payla-live.py)

```sh
python3 payla-live.py
python3 payla-live.py --margin 300 --cashback 100 --window 14
python3 payla-live.py --margin 300 --cashback 100 --window 14 --cashback-days 14
```

At 14 days, the ledger has **258/1,290 A (20.00%)**, **212/1,354 B (15.66%)**, and **190/882 control (21.54%)**. A–control lift is −1.54 pp [−5.06, +1.90], B–control is −5.88 pp [−9.26, −2.59], and A–B is +4.34 pp [+1.43, +7.26]. At PHP 300 margin and PHP 100 cashback, both arms still trail control. Extending measurement alone leaves the 7-day offer payout at 181 customers. Changing the offer terms to 14 days raises it to 258, costing PHP 7,700 more at the changed cashback amount. The frontend flag always represents seven days. [Live calculator](payla-live.py)

| Scenario | Paid A customers | A vs control PHP/1,000 | B vs control PHP/1,000 | A vs B PHP/1,000 | A break-even vs control |
| --- | ---: | ---: | ---: | ---: | ---: |
| 14-day outcome, 7-day payout | 181 | −18,866 | −17,866 | −1,000 | 26.29%, at observed payout rate |
| 14-day outcome, hypothetical 14-day payout | 258 | −24,835 | −17,866 | −6,969 | 32.42% |

## Source and verification

Version 1.0 ran against the read-only synthetic assignment files in `/Users/haji/Downloads/Payla`. Source hashes are in the data check. The canonical gzip has 123,954 rows. Removing 498 exact duplicates, 60 rows with unmatched recipients and 4 rows across two unresolved send IDs leaves 123,392 rows. There are 12,000 unique profiles and 9,998 unique loan IDs, all profile-linked. The primary ledger keeps 9,968 positive-principal loans. Time matching uses a same-client UTC interval `[send_ts, send_ts + days)`. The observed last ledger event provides a provisional coverage bound. Calendar groupings use Manila time. [Source hashes, join audit and timestamp checks](payla-data-check.md) · [Live calculator](payla-live.py)

The script ran at default and both changed-input settings on Python 3.13.18. A separate in-memory SQLite calculation loaded the raw sources, rebuilt the send-key checks, and used correlated timestamp joins to check winback counts and net values, the two device headline filters, push flag disagreements, monthly Manila totals, and both December burst cohorts. The earlier Claim 1 script reproduced the historical all-loan calculation. No raw files were edited. [Prior independent Claim 1 computation](payla-primary-audit.md)
