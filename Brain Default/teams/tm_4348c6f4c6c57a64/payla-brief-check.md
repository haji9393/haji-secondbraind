# PayLa first-loan campaign brief audit

**Final v2 is usable with conditions for interview planning.** The raw-file counts and modeled values reproduce. The four-month enrollment gate, operating economics and credit clearance depend on live evidence. This is a separate SQLite method by the same auditor who sized the opportunities. A second person has yet to review the calculations. [Final v2](payla-campaign-brief.md) · [Standalone query](payla-brief-check.sql)

## Final v2 numbers and settings

| Brief figure or setting | Status | Independent result and interpretation |
| --- | --- | --- |
| Final v2 dated Dec 8, 2026, and loans after Dec 8 omitted | Matched for this run | Assumed UTC export timestamps. The exclusive cutoff is Dec 9 00:00 Manila (Dec 8 16:00 UTC). It excludes 3,505 later ledger rows, including 3,496 positive-principal loans and 3 positive loans exactly on the boundary. Explicitly label the end-of-day cutoff and obtain Data's source completeness watermark. At the previous end of day, the first-loan proxy is 2,045. |
| 2,064 first-loan customers, largest current pool, versus 648 recent repeat | Matched for the extract | The counts for the other two stages are 369 second-loan and 324 lapsed. The first-loan funnel starts with 6,440 approved profiles with no valid pre-cutoff post-approval loan. Earlier positive ledger events or an earlier profile marker veto 3,433. Of 3,007 remaining, 368 fail the delinquency screen, another 133 fail the opt-out screen, and 442 lack an eligible observed channel, leaving 2,064. Drop app channels for uninstalled users. The 648 repeat borrowers' payoff and open-balance status is not checkable. |
| 60-day delivery requirement | Matched as a proxy | Require a verified real-channel delivery at or after the later of customer readiness or cutoff minus 60 days, strictly before cutoff. Readiness is the later of signup and approval. Delivery history does not verify permission, live contactability, eligibility, hardship, fraud, blocked or open-complaint status. |
| 30-day first-loan rate and baselines 196/1,803 = 10.87%, 455/2,970 = 15.32% | Matched for historical cohorts | Count customers whose first positive ledger loan falls in the half-open 30-day window. Stock is anchored Nov 1 Manila with prior delivery and the history screen. Historical flag timing is unavailable. New-entry baseline uses mature, history-screened readiness from Sep 1 to the Dec cutoff. The 30-day windows for 1,438 of 1,803 stock customers contain a real-channel delivery. These baselines describe borrowing with background marketing. |
| 1,258 with prior activation_q4 | Matched with scope | 1,258 current reachable first-loan customers had a qualifying delivered activation_q4 message within the same historical reach window. The file has no evidence about why customers have yet to borrow or how they would respond to the new message. |
| PHP 300 and roughly 19 points at 7-day cashback | Matched conditionally | PHP 300 is a hypothetical payout. The stock seven-day baseline is 57/1,803. At two modeled sends the break-even is 19.12 points **if incremental lift by day 7 equals incremental lift by day 30**. With zero seven-day lift and positive 30-day lift it is 2.73 points. The proposed campaign has zero cashback. |
| Day 0 and day 10, followed by an activation SMS test | Not checkable as an improvement | These are design choices. Delivery history supports channel availability proxies. It cannot identify optimal timing or prove SMS-test overlap without the future eligibility roster. CRM Ops should reserve audiences and check overlap before scheduling. |
| 96 only with Viber/SMS | Matched with scope | Of 2,064, the cheapest observed channel is push/in-app for 1,574, email for 394, Viber for 73 and SMS for 23. The 96 figure refers to qualifying recent delivery and historical tariffs. |
| Mid-January 2027 earliest, with sign-offs | Not checkable | This is a proposed launch window. The files cannot verify approval dates or the surviving January audience. |
| 50/50, 2,440 per group, 80% power, 5% two-sided, +3 points | Matched as a planning case | Equal-arm normal approximation gives 2,440 per arm at the 15.32% new-entry baseline and 1,890 at the 10.87% stock baseline. Recompute using screened entry strata, expected mix and the background policy. The 3 points are an assumed effect. Power for a zero-effect test is distinct from the chance of meeting a scale criterion. |
| 1,032 per group today detects 4 to 5 points | Matched at the same alpha and power | 2,064 / 2 = 1,032. The minimum detectable lift is about 4.14 points at the stock baseline and 4.70 points at the new-entry baseline. |
| 30 days after last assignment for the one conversion read | Matched as a design window | Each participant needs 30 fully observed days and a complete ledger. The stop rule needs ongoing operational monitoring. Repayment clearance can take longer. |
| 95% interval and 0.02-point break-even | Matched after rounding | PHP 157.50 / (2,064 × PHP 350) × 100 = 0.021802 points. Use the full-precision value for this scenario or recalculate the scale threshold from all approved incremental costs at the target rollout volume. The 95% interval is a design choice consistent with two-sided 5% alpha. |
| 711 reachable new customers/month and 4 months to fill, 5 months to result | Matched as projections | 1,036 screened November entrants × 2,064/3,007 = 711.11 per month. With all 2,064 stock customers, enrollment takes 3.96 months plus 30 days to the conversion read. At that flow the four-month gate requires at least 2,036 eligible stock customers at launch. With the full stock, it requires at least 704 enrollable new customers per month. With new approvals alone, it takes 6.86 months plus follow-up. |
| 300 in November, observed by day 7, and over 10 months to result | Matched with scope | 300 of 858 flag-passing entrants had observed delivery by day 7, and 289 had delivery strictly before a first loan. At 300/month with the full stock, 9.39 months to fill plus 30 days is about 10.4 months to read. Without stock, fill alone is 16.27 months. Prior delivery reflects what campaigns did and cannot establish true enrollment capacity. |
| About PHP 89,000 or PHP 38,000 yearly at +3 points | Matched as scenarios | Annualized at 711.11/month and 300/month, two modeled sends per entrant and PHP 350 per incremental loan, the values are PHP 88,948.54 and PHP 37,525.29 before setup. The 300 scenario gives PHP 37,800 before sends. PHP 350 is the given margin net of expected credit loss, with one incremental loan per incremental first-time borrower assumed. Neither case measures impact or verifies affordability of setup. |
| About PHP 21,500 once across today's audience | Matched as a full-rollout scenario | At +3 points, PHP 21,672 gross less PHP 157.50 for two modeled sends is PHP 21,514.50 before setup. One percentage point is PHP 7,224 gross or PHP 7,066.50 net of both sends across the full audience. One modeled attempt costs PHP 78.75. |
| 4,880 customers and about PHP 17,000 per point lost to a promo pause | Matched as sensitivity | 2 × 2,440 = 4,880. A one-point loss implies 48.8 fewer borrowers × PHP 350 = PHP 17,080, assuming one loan each. The files cannot estimate whether the proposed pause causes a loss or its size. |
| One-page format | Not checkable from the Markdown alone | Final v2 has 646 words. Printed layout depends on page size, margins and renderer. |

## Measurement and decision fixes

- **Before launch, Data and CRM Ops should verify the four-month gate on an enrollment roster.** Count still-eligible customers with a consented channel at launch and distinct unborrowed, eligible, consented new entrants at assignment. Remove duplicate entry across stock and new approvals. Use the gate `eligible launch stock + 4 × sustainable monthly enrollment ≥ 4,880` for the current sample target and rerun it at the final mix-specific target. Target engagement bands using a dated pre-assignment value. Live approvals, frequency caps, channel fallback, and the cost of suppressing other promotions all need sign-off. The historical winback recency imbalance, other campaign deliveries to controls, and future-dated events show why these verification steps matter. [Winback audit](payla-primary-audit.md) · [December audit](payla-claim3.md)
- **Before assignment, Data and CRM Ops should lock the treatment and audit the holdout.** Randomize once per eligible client with a durable assignment timestamp and equal allocation within the prespecified strata. Suppress promotional contacts symmetrically in both arms, suppress both test touches for holdout, and apply servicing identically. Keep everyone in the assigned denominator, including failed sends, opt-outs and subsequent ineligibility. Count a first positive-principal distinct ledger loan in `[assignment, assignment + 30 days)`. Report the stratified absolute difference and prespecified 95% interval, check sample ratios within strata, trace cross-arm and competing delivery, and wait for the Data watermark. This identifies the message policy's effect with both arms under the pause. A rollout with other promos running would change the comparison.
- **Before enrollment, Haji and Finance should choose one scale threshold.** The current ordered rule covers all clean, mature intervals. A lower bound exactly equal to break-even falls through and an upper bound exactly +3 points is inconclusive. An interval such as +0.1 to +2.9 points triggers scale under v2, so confirm whether +3 points is only the planning effect or a required business floor. If it is required, use the larger of the business floor and fully costed break-even for scale. Apply `lower > threshold` to scale, `upper < threshold` to drop, and otherwise record inconclusive. If +3 points serves only as the planning effect, state that smaller profitable effects can qualify and confirm that the separate +3-point drop rule expresses Haji's decision. Use a fully costed threshold, including approved setup and incremental commercial costs, before applying the rule to a live rollout.
- **Before launch, Risk, CRM Ops and Data should specify the pending and invalid paths.** Set numerical guardrails, measurement windows and owners, and stop if a limit is breached. When a conversion result qualifies but repayment or other guardrails are immature, hold the scale decision pending their scheduled read. In the stock baseline 173 of 196 first-loan due dates were at or after that cohort's 30-day conversion end. Risk should define a due-date and delinquency observation window. If enrollment expires short of the approved sample or assignment, coverage or contamination checks fail, withhold scale and record inconclusive or invalid with a reason. Legal should clear the Philippine lending, consumer and privacy requirements in writing before go-live. Eligibility checks, live guardrails and the forecast were reviewed on paper only.

## Run evidence

Run `sqlite3 :memory: < payla-brief-check.sql` from the team folder. SQLite 3.51.0 read the original CSV files in place and reproduced the previous raw counts. Query SHA-256 `fbae6a08271b999bbdc8164ff3a1a0a2769f201e9df5e03ce217c7e0b82e9e54`. Final brief SHA-256 `26ba4af60d4eb73a9a9e60013b40e5b3c6bf6d3cf7856a77cc26910c1e216d9e`. The source hashes below match the rerun.

The profile join retained all 9,998 loans. Of 9,968 positive-principal loans, 8,000 were on or after readiness. Earlier or unready loan history only vetoed eligibility. The send join retained 123,894 of 123,954 raw rows, then 123,396 distinct rows among 123,394 matched send IDs. Two remaining ambiguous keys were dropped. Filtering to tariff channels left 122,509 verified send rows before eligibility, delivery and dates. No missing checked profile IDs, signup dates, flags, loan IDs, loan timestamps, principals, send IDs, send timestamps or delivery flags. There were 1,708 profiles with missing approval. The source timezone and actual ingestion cutoff are still unverified.

## Draft v1 audit retained for comparison

**Usable with conditions for interview planning.** First-loan activation is the first test I would run on the existing audience. It has 2,064 provisionally reachable customers versus 648 for recent repeat, the next-largest pool. At the same 3-point lift, modeled net contribution is PHP 21,514.50 versus PHP 6,758.50. First loan also leads the annual projection under the brief's reach assumption. Recent repeat leads if enrollment is constrained to the delivery observed near entry, so live reach at approval is the condition that determines the longer-term priority. The extract supports audience sizing and planning scenarios. Incremental lift, live consent and live eligibility are unverified. [Draft under review](payla-campaign-brief.md) · [Source inventory](payla-data-check.md)

## Figure-by-figure check

| Figure in the brief | Status | Independent result and implication |
| --- | --- | --- |
| 2,064 reachable first-loan customers | Correct as a snapshot proxy | At the end of Dec 8 Manila time, 6,440 approved profiles had no valid post-approval loan. Screening against all earlier positive ledger loans and the profile first-availment marker leaves 3,007. Delinquency and opt-out filters reduce that to 2,639 and then 2,506. A usable delivered channel in the prior 60 days leaves **2,064**. Through Dec 7, the equivalent count is **2,045**. |
| 10.87% 30-day baseline | Correct for the existing audience | **196 / 1,803 = 10.87%**. Use the Nov 1 Manila landmark and follow distinct customers for 30 elapsed days. Qualifying history and prior delivery are observed, and undated consent and risk flags are omitted when rebuilding historical cohorts. **1,438 / 1,803 (79.76%)** saw a real-channel delivery during follow-up. The separate mature new-approval baseline is **455 / 2,970 = 15.32%**. |
| 711 reachable approvals per month | Correct arithmetic, conditional planning input | November has **1,536 raw approvals** and **1,036 history-screened approval entrants**. The proxy is **1,036 × (2,064 / 3,007) = 711.1 per month**. This transfers a stock reach rate to newly approved customers. November actually has 858 entrants passing the supplied flags, 300 with observed delivery by day 7, and 636 using the longer window up to day 30, capped at the Dec 8 cutoff. |
| 2,440 per group at +3 points, 80% power | Correct for new approvals, corrected if using the 10.87% baseline | At 50/50 and 5% two-sided alpha, **1,890 per arm** at 10.87% and **2,440 per arm** at 15.32%. Use the latter as the planning case if the test will recruit new approvals, and stratify by entry type if pooling. |
| About four months to fill | Correct under the mixed enrollment scenario | **(4,880 − 2,064) / 711.1 = 3.96 months**, with all current proxy customers still eligible at launch. Allow 30 more days for final outcomes. New approvals only would take **6.86 months** to fill at the same flow. Verify how many of the existing 2,064 will still be eligible at the proposed January start. |
| About PHP 7,200 per +1 point | Correct as gross, corrected for two sends | **PHP 7,224 gross** and **PHP 7,066.50** after two modeled attempts across the entire audience. With one attempt, net is **PHP 7,145.25**. Recent repeat is **PHP 2,268 gross** and **PHP 2,222.50** net of two attempts. |
| About PHP 21,500 per +3 points after about PHP 158 in sends | Correct as a modeled full rollout | **PHP 21,672 gross − PHP 157.50 = PHP 21,514.50**. One attempt costs PHP 78.75 across 2,064 customers. Each customer uses the lowest-tariff historically delivered channel, so two attempts are modeled at the same tariff. The planned day-10 exit can cut attempts. A fallback to paid channels can raise costs. Setup costs are unpriced. |
| PHP 350 margin | Correct figure, corrected wording | **PHP 350 per incremental loan, net of expected credit loss, is an assignment given.** Model one extra first loan per incremental first-time borrower. Use the same convention for the opportunity comparison. |
| Additional checks | Correct with scope | **1,258** current first-loan proxy customers previously received `activation_q4`. Among mature historical 30-day converters, median time to loan was **14.41 days** from approval and **15.29 days** from the Nov 1 stock landmark. Those medians do not identify an optimal second-send day. |
| About 65 points to break even on PHP 300 cashback | Correct only in a 30-day payout sensitivity | With the 10.87% baseline and modeled two-send costs, **(PHP 157.50 / 2,064 + PHP 300 × 196/1,803) / (PHP 350 − PHP 300) = 65.38 points** if all 30-day borrowers are paid. The assignment's winback payout ends at day 7. Even on the first-loan stock baseline, the comparable seven-day calculation would be **19.12 points** using **57 / 1,803** and measuring all incremental loans by day 7. A day-7 payout with a day-30 outcome needs separate lift assumptions for the two windows. The proposed message campaign pays no incentive. |

The current funnel uses records through the end of Dec 8 Philippine time (exclusive cutoff **Dec 9 00:00 Manila = Dec 8 16:00 UTC**). If the live session needs an earlier as-of time, use the Dec 7 full-day sensitivity or rerun to the exact session cutoff. Neither date establishes the export's completeness watermark. [Source and calendar checks](payla-data-check.md)

## Minimum detectable lift and enrollment

Power is for the difference in the 30-day borrower proportions, on original assignment, with 80% power and 5% two-sided alpha. The 90/10 allocation puts 90% in treatment. Fill estimates use 711.1 eligible new customers per month, an even arrival rate, and the stated stock availability. Add **30 days** to each fill estimate for the final outcome read.

| Planning baseline | Mix | Current treatment / control | Minimum detectable lift today | Treatment / control for +3 points | Additional customers with stock | Months to fill with stock | Months to fill from approvals only |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Existing audience, 10.87% | 50/50 | 1,032 / 1,032 | **4.14 points** | 1,890 / 1,890 | 1,716 | 2.41 | 5.32 |
| Existing audience, 10.87% | 90/10 | 1,858 / 206 | **7.45 points** | 9,747 / 1,083 | 8,766 | 12.33 | 15.23 |
| Newly approved baseline, 15.32% | 50/50 | 1,032 / 1,032 | **4.70 points** | 2,440 / 2,440 | 2,816 | 3.96 | 6.86 |
| Newly approved baseline, 15.32% | 90/10 | 1,858 / 206 | **8.31 points** | 12,456 / 1,384 | 11,776 | 16.56 | 19.46 |

The 10.87% timing is a sensitivity that assumes the recruited customers behave like stock. The 15.32% rows use the new-approval baseline for planning, including the illustration of how 2,064 assignments perform at that rate. A mixed-population estimate should account for expected strata sizes and rates before launch. Stock-only power for a 3-point lift is **54.4% at 50/50** and **20.2% at 90/10**. At the observed seven-day delivery proxy of 300 new approvals a month, the +3-point enrollment at the 15.32% baseline would take **9.39 months at 50/50** or **39.25 at 90/10** if all 2,064 stock customers are available.

Use 50/50 for the initial read. Randomize by customer and stratify by entry type and a dated engagement or approval-age band. Check the assigned split and promotional leakage, apply equivalent servicing rules, and count all assigned customers in their original arm after their full windows mature. A positive interval entirely below +3 points would fulfill both the brief's scale and stop criteria. Agree how to handle a positive effect below the business threshold before enrollment.

## Opportunity comparison and yearly value

All four stages are mutually exclusive in the Dec 8 snapshot. New entrant cohorts can overlap across stages as customers progress. For comparability, every row uses the same hypothetical lift, one incremental loan per incremental borrower, PHP 350 per loan, no incentive, and two attempts at the lowest observed tariff mix for that stage. The yearly stock-ratio projection repeats November 12 times and applies each stage's own snapshot reach ratio. It covers new entries only and excludes the existing pool. Figures are scenarios rather than forecasts, and stages should not be added together.

| Stage | Reachable / screened stock | Stock net at +1 / +3 points | November screened entrants | Projected reachable per month / year | Yearly net on new entrants at +1 / +3 points |
| --- | ---: | ---: | ---: | ---: | ---: |
| First loan | 2,064 / 3,007 | PHP 7,066.50 / 21,514.50 | 1,036 | 711 / 8,533 | **PHP 29,215 / 88,949** |
| Second loan | 369 / 506 | PHP 1,267.10 / 3,850.10 | 332 | 242 / 2,905 | PHP 9,977 / 30,314 |
| Lapsed | 324 / 396 | PHP 1,103.90 / 3,371.90 | 304 | 249 / 2,985 | PHP 10,169 / 31,062 |
| Recent repeat | 648 / 961 | PHP 2,222.50 / 6,758.50 | 537 | 362 / 4,345 | PHP 14,903 / 45,319 |

The new-approval projection is about **PHP 29,867 gross per point per year**, or **PHP 89,600 gross at +3 points**, before modeled sends. It assumes about 85 or 256 incremental loans respectively, with each enrolled approval getting a full window. Recent repeat would need about **1.96×** first loan's lift to match annual gross value under those projected volumes, or **3.19×** for the existing pool. Current baselines differ by stage, and historical rates supply no estimate of lift.

A like-for-like November check uses delivery already observed in the 60 days before entry (after approval/signup) or through day 7 after entry, plus the supplied risk, opt-out and app-channel flags. All November entrants have a complete seven-day observation window. This is a reach sensitivity using past delivery, which depends on prior campaign choices and can include a delivery after the customer already borrowed.

| Stage | November flags pass | With observed delivery by day 7 | Annualized gross at +3 points at that volume |
| --- | ---: | ---: | ---: |
| First loan | 858 | 300 | PHP 37,800 |
| Second loan | 246 | 226 | PHP 28,476 |
| Lapsed | 250 | 242 | PHP 30,492 |
| Recent repeat | 363 | 356 | **PHP 44,856** |

First loan remains the stronger **existing-stock** test. For an ongoing journey, use approval-time channel and consent records to establish whether first loan can enroll above recent repeat's reachable volume at comparable lift. A seven-day historical delivery proxy puts recent repeat ahead by 56 customers per month, but those customers may have open balances. The ledger has no reliable paid-off or live availability state. Lapsed is further limited by sparse early history (only 7 prior-delivery customers at the Nov 1 landmark), and the existing winback results do not establish a viable uplift. At a similar lift and margin, second loan has both a smaller existing audience and lower November inflow. [Winback audit](payla-claims-winback.md) · [Existing opportunity sizing](payla-opportunity.md)

## Reproduction and reconciliation

- Ran Python 3.13.18 from the raw gzip, users, ledger and tariffs, and independently ran SQLite 3.51.0 from the raw CSV copy. Both produced the same snapshot reach, November stock and entry conversion counts, reach sensitivities, November flows and send costs reported above. The raw files were read from `/Users/haji/Downloads/Payla`. The profile join kept all 9,998 loan rows before principal/date filters. The 123,954 raw comms rows joined to 123,894 matched profile rows before resolving send keys. Exact duplicate and conflicting rows were processed by keeping only unique profile-matched rows per send ID. There were 122,509 verified real-channel rows after removing holdout markers. The 9,968 positive ledger rows include 1,968 that lacked approval/signup or preceded it. Those 1,968 cannot contribute outcomes and remain available as a prior-history veto. No profile or loan key was blank or duplicated. [Source inventory and key checks](payla-data-check.md)
- Count one client at each anchor, with positive-principal loans from any product and elapsed UTC windows `[anchor, anchor + 30 days)`. A loan that defines entry to second or recent repeat must have a unique timestamp for that client, and outcomes must occur strictly later. For stock, first means no credible earlier borrowing, second means exactly one recent valid loan with consistent history, lapsed means the last valid loan was at least 60 days earlier with no more recent conflicting first-loan marker, and repeat means at least two valid loans and a last loan less than 60 days earlier. Entry is approval/signup readiness, first loan, first verified 60-day lapse, or second loan respectively. Use PH months for inflow. Undated flags and sparse pre-September coverage limit historical comparisons.
- Tariff reconciliation for first loan, one attempt. **1,574 × PHP 0 + 394 × PHP 0.10 + 73 × PHP 0.35 + 23 × PHP 0.60 = PHP 78.75**. Net value is `customers × absolute lift × PHP 350 − sends`. Yearly new-entry value uses the same formula with `12 × November screened entrants × stage reach ratio` and a two-attempt cost per entrant at the observed stock mix.
- For power, let `p1 = p0 + lift`, `q = (nT × p1 + nC × p0) / (nT+nC)`, `s0 = sqrt(q × (1−q) × (1/nT + 1/nC))`, and `s1 = sqrt(p1 × (1−p1)/nT + p0 × (1−p0)/nC)`. Solve `Phi((lift − 1.959964 × s0)/s1) + Phi((−lift − 1.959964 × s0)/s1) ≥ 0.80` by scanning integer group sizes in the assigned ratio or bisecting on lift for fixed group sizes. A seeded simulation of 100,000 pairs of independent binomial samples for each target size and MDE gave **80.06% to 80.48%** rejection rates for the pooled two-sided z test. These are planning approximations. The baseline itself can move under the proposed suppression rules.
- Audit inputs (SHA-256). `users.csv` `5b59a2a58e29e2394b31def8ba6431c8304bdc6379584058eca1dd1568143cc7`, `transactions.csv` `f7f4bc6b4f5bbe6c88a90fba5df385f913755d0892b27806f31051c822332d0e`, `comms_log.csv.gz` `ba5360c5ce883a3a8ab403f13437a8203a2368084653ff9cd7415d506717b6db`, its CSV copy `fb571560d13a05d7d3b3cbc3f1c4fab6ecaef029dc6b11adc83109e51d66fcaa`, `campaign_costs.csv` `aac264848ecd6a45252facb2c7f6ca3e2ae82956cf83a0ad710299d031ba247b`. The audited brief SHA-256 is `c8700e5a1cdcab094437fea1306b20fa22403357ab50f25cc033c362eb566cba`.

<details>
<summary>Executed SQLite query, version 1</summary>

Run with `sqlite3 :memory: < check.sql` after saving this block as `check.sql`. SHA-256 `96f16454d7eeccd7e689080169a0ddc875024b447a11767f2d52fe02d295efc3`.

```sql
.bail on
.mode csv
.import /Users/haji/Downloads/Payla/users.csv users
.import /Users/haji/Downloads/Payla/transactions.csv loans
.import /Users/haji/Downloads/Payla/comms_log.csv comms
.import /Users/haji/Downloads/Payla/campaign_costs.csv costs
.mode list
CREATE UNIQUE INDEX users_key ON users(client_id);
CREATE UNIQUE INDEX loans_key ON loans(loan_id);
CREATE UNIQUE INDEX costs_key ON costs(channel);
CREATE TEMP VIEW profiles AS
 SELECT *,MAX(signup_date,approved_date) AS ready,NULLIF(first_availment_date,'') AS marker
 FROM users WHERE approved_date<>'' AND signup_date<>'';
CREATE TEMP TABLE history AS SELECT l.client_id, l.loan_id, l.availed_ts AS t, p.ready
 FROM loans l LEFT JOIN profiles p USING(client_id) WHERE CAST(l.principal AS REAL)>0;
CREATE INDEX history_client_t ON history(client_id,t);
CREATE TEMP TABLE candidate_sends AS SELECT DISTINCT c.* FROM comms c JOIN users u USING(client_id);
CREATE TEMP TABLE verified AS
 SELECT client_id, channel, send_ts AS t, delivered, campaign_id
 FROM (SELECT *,COUNT(*) OVER(PARTITION BY send_id) AS copies FROM candidate_sends)
 JOIN costs USING(channel) WHERE copies=1;
CREATE INDEX verified_client_t ON verified(client_id,t);
SELECT 'sources', (SELECT COUNT(*) FROM users),(SELECT COUNT(*) FROM loans),(SELECT COUNT(*) FROM comms),(SELECT COUNT(*) FROM costs);
SELECT 'history and accepted sends',count(*),sum(ready IS NOT NULL AND t>=ready),(SELECT count(*) FROM verified)
 FROM history;
SELECT 'loan join', count(*),count(u.client_id),sum(l.client_id=''),COUNT(DISTINCT l.loan_id) FROM loans l LEFT JOIN users u USING(client_id);
SELECT 'send join',count(*),count(u.client_id),COUNT(DISTINCT send_id) FROM comms LEFT JOIN users u USING(client_id);
CREATE TEMP TABLE landmarks(label TEXT, at TEXT);
INSERT INTO landmarks VALUES ('Dec8','2026-12-08 16:00:00'),('Dec7','2026-12-07 16:00:00'),('Nov1','2026-10-31 16:00:00');
CREATE TEMP TABLE stage_stock AS
 WITH seq AS (
 SELECT s.label,s.at,p.*,count(h.loan_id) AS any_n,sum(h.t>=p.ready) AS valid_n,
 min(CASE WHEN h.t>=p.ready THEN h.t END) AS first_t,max(CASE WHEN h.t>=p.ready THEN h.t END) AS last_t
 FROM landmarks s JOIN profiles p ON p.ready<s.at
 LEFT JOIN history h ON h.client_id=p.client_id AND h.t<s.at GROUP BY s.label,p.client_id
 ), stage AS (
 SELECT *, CASE WHEN first_t IS NULL THEN 'first'
  WHEN last_t<=datetime(at,'-60 days') THEN 'lapsed'
  WHEN valid_n=1 THEN 'second' ELSE 'repeat' END AS stage
 FROM seq
 )
 SELECT *,CASE stage
  WHEN 'first' THEN any_n=0 AND (marker IS NULL OR marker>=at)
  WHEN 'lapsed' THEN marker IS NULL OR marker>=at OR marker<=datetime(at,'-60 days')
  WHEN 'second' THEN any_n=valid_n AND (marker IS NULL OR marker>=at OR marker>=first_t)
  ELSE 1 END AS screened
 FROM stage;
CREATE TEMP VIEW reach_stock AS
 SELECT *, (SELECT MIN(CAST(c.cost_per_send_php AS REAL))
     FROM verified v JOIN costs c USING(channel)
     WHERE v.client_id=s.client_id AND v.delivered='1' AND v.t>=max(ready,datetime(at,'-60 days')) AND v.t<at
     AND (v.channel NOT IN ('push','inapp') OR uninstalled='False')) AS tariff,
 EXISTS(SELECT 1 FROM verified v WHERE v.client_id=s.client_id AND v.delivered='1'
     AND v.t>=max(ready,datetime(at,'-60 days')) AND v.t<at) AS prior_delivery,
 (SELECT MIN(h.t) FROM history h WHERE h.client_id=s.client_id AND h.t>=max(s.at,h.ready) AND h.t<datetime(s.at,'+30 days')) AS outcome
 FROM stage_stock s;
SELECT 'stock',label,stage,count(*),sum(screened),sum(screened AND is_delinquent='False'),
 sum(screened AND is_delinquent='False' AND opted_out='False'),
 sum(screened AND is_delinquent='False' AND opted_out='False' AND tariff IS NOT NULL),
 round(sum(CASE WHEN screened AND is_delinquent='False' AND opted_out='False' THEN tariff END),2)
 FROM reach_stock GROUP BY label,stage ORDER BY label,stage;
SELECT 'Nov baseline',stage,sum(screened),sum(screened AND outcome IS NOT NULL),
 sum(screened AND prior_delivery),sum(screened AND prior_delivery AND outcome IS NOT NULL),
 sum(screened AND prior_delivery AND EXISTS(SELECT 1 FROM verified v WHERE v.client_id=s.client_id AND v.delivered='1'
 AND v.t>=s.at AND v.t<datetime(s.at,'+30 days'))) AS during
 FROM reach_stock s WHERE label='Nov1' GROUP BY stage;
SELECT 'activation exposure',COUNT(*) FROM reach_stock s WHERE label='Dec8' AND stage='first' AND screened
 AND is_delinquent='False' AND opted_out='False' AND tariff IS NOT NULL
 AND EXISTS(SELECT 1 FROM verified v WHERE v.client_id=s.client_id AND v.delivered='1'
 AND v.campaign_id='activation_q4' AND v.t>=max(ready,datetime(at,'-60 days')) AND v.t<at
 AND (v.channel NOT IN ('push','inapp') OR uninstalled='False'));
CREATE TEMP TABLE dated_loans AS
 SELECT h.*, row_number() OVER(PARTITION BY client_id ORDER BY t,loan_id) AS seq,
 lead(t) OVER(PARTITION BY client_id ORDER BY t,loan_id) AS next_t,
 count(*) OVER(PARTITION BY client_id,t) AS ties
 FROM history h WHERE t>=ready AND t<'2026-12-08 16:00:00';
CREATE TEMP TABLE entrants AS
 WITH eligible_first AS (
 SELECT p.client_id,p.ready AS anchor FROM profiles p WHERE p.ready>='2026-08-31 16:00:00' AND p.ready<'2026-12-08 16:00:00'
 AND (p.marker IS NULL OR p.marker>=p.ready)
 AND NOT EXISTS(SELECT 1 FROM history h WHERE h.client_id=p.client_id AND h.t<p.ready)
 ), lapse AS (
 SELECT d.client_id, MIN(datetime(d.t,'+60 days')) AS anchor
 FROM dated_loans d JOIN profiles p USING(client_id)
 WHERE datetime(d.t,'+60 days')>='2026-08-31 16:00:00' AND datetime(d.t,'+60 days')<'2026-12-08 16:00:00'
 AND (next_t IS NULL OR next_t>=datetime(d.t,'+60 days'))
 AND (marker IS NULL OR marker<=d.t OR marker>=datetime(d.t,'+60 days'))
 GROUP BY d.client_id
 )
 SELECT 'first' AS stage,* FROM eligible_first
 UNION ALL SELECT 'second',d.client_id,d.t FROM dated_loans d JOIN profiles p USING(client_id)
 WHERE seq=1 AND ties=1 AND d.t>='2026-08-31 16:00:00' AND (marker IS NULL OR marker>=d.t)
 AND NOT EXISTS(SELECT 1 FROM history h WHERE h.client_id=d.client_id AND h.t<d.t)
 UNION ALL SELECT 'repeat',client_id,t FROM dated_loans WHERE seq=2 AND ties=1 AND t>='2026-08-31 16:00:00'
 UNION ALL SELECT 'lapsed',* FROM lapse;
CREATE TEMP VIEW entry_checks AS
 SELECT e.*,p.is_delinquent='False' AND p.opted_out='False' AS flags,
 EXISTS(SELECT 1 FROM verified v WHERE v.client_id=e.client_id AND v.delivered='1' AND v.t>=max(p.ready,datetime(e.anchor,'-60 days'))
 AND v.t<min('2026-12-08 16:00:00',datetime(e.anchor,'+30 days'))
 AND (v.channel NOT IN ('push','inapp') OR p.uninstalled='False')) AS lookahead_delivery,
 EXISTS(SELECT 1 FROM verified v WHERE v.client_id=e.client_id AND v.delivered='1' AND v.t>=max(p.ready,datetime(e.anchor,'-60 days'))
 AND v.t<e.anchor AND (v.channel NOT IN ('push','inapp') OR p.uninstalled='False')) AS prior_only,
 (SELECT MIN(h.t) FROM history h WHERE h.client_id=e.client_id AND h.t>=h.ready
 AND CASE WHEN e.stage IN ('second','repeat') THEN h.t>e.anchor ELSE h.t>=e.anchor END
 AND h.t<datetime(e.anchor,'+30 days')) AS outcome
 FROM entrants e JOIN profiles p USING(client_id);
SELECT 'flow',substr(datetime(anchor,'+8 hours'),1,7),stage,count(*),sum(flags),sum(flags AND lookahead_delivery),sum(flags AND prior_only),
 sum(flags AND lookahead_delivery AND datetime(anchor,'+30 days')<='2026-12-08 16:00:00'),
 sum(datetime(anchor,'+30 days')<='2026-12-08 16:00:00'),
 sum(datetime(anchor,'+30 days')<='2026-12-08 16:00:00' AND outcome IS NOT NULL)
 FROM entry_checks GROUP BY 2,3 ORDER BY 2,3;
SELECT 'early Nov first',count(*),sum(flags),sum(flags AND lookahead_delivery)
 FROM entry_checks WHERE stage='first' AND anchor>='2026-10-31 16:00:00' AND anchor<'2026-11-08 16:00:00';
WITH gaps AS (
 SELECT 'stock' AS cohort, (unixepoch(outcome)-unixepoch(at))/86400.0 AS d
 FROM reach_stock WHERE stage='first' AND label='Nov1' AND screened AND outcome IS NOT NULL
 UNION ALL
 SELECT 'entry',(unixepoch(outcome)-unixepoch(anchor))/86400.0 FROM entry_checks 
 WHERE stage='first' AND outcome IS NOT NULL AND datetime(anchor,'+30 days')<='2026-12-08 16:00:00'
 ), sorted AS (SELECT *,row_number() OVER(PARTITION BY cohort ORDER BY d) AS r,count(*) OVER(PARTITION BY cohort) AS n FROM gaps)
 SELECT 'median',cohort,count(*),round(avg(d),2) FROM sorted WHERE r IN ((n+1)/2,(n+2)/2) GROUP BY cohort;
SELECT 'November fixed 7d',stage,count(*) AS n,sum(flags),sum(flags AND EXISTS(
 SELECT 1 FROM verified v JOIN profiles p ON p.client_id=v.client_id 
 WHERE v.client_id=e.client_id AND v.delivered='1' AND v.t>=max(p.ready,datetime(e.anchor,'-60 days'))
 AND v.t<datetime(e.anchor,'+7 days')
 AND (v.channel NOT IN ('push','inapp') OR p.uninstalled='False'))) AS observed
 FROM entry_checks e WHERE anchor>='2026-10-31 16:00:00' AND anchor<'2026-11-30 16:00:00'
 GROUP BY stage;
SELECT 'Nov gross approvals',count(*) FROM profiles WHERE ready>='2026-10-31 16:00:00' AND ready<'2026-11-30 16:00:00';
SELECT 'stock cheapest channel costs',tariff,count(*) FROM reach_stock WHERE label='Dec8' AND stage='first'
 AND screened AND is_delinquent='False' AND opted_out='False' AND tariff IS NOT NULL GROUP BY tariff;
SELECT 'Nov first stock day7',sum(screened AND prior_delivery),
 sum(screened AND prior_delivery AND outcome<datetime(at,'+7 days'))
 FROM reach_stock WHERE label='Nov1' AND stage='first';
```

</details>
