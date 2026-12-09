---
type: working-note
status: draft
created: 2026-12-09
version: v1
owner: Chuyên gia chiến lược Lifecycle
source: projects/home-credit-test/00-requirements.md, projects/home-credit-test/01-strategy.md, projects/home-credit-test/02a-task4-impl.md, projects/home-credit-test/02b-task5-kpi.md
---

# Home Credit test: slide draft v1 (English, 15 slides)

Notes for the reviewer (not part of the deck):
- Scope: consumer lending only (POS instalment loan, cash loan, credit card). No insurance, no BNPL. Internal governance and workflow content removed on purpose.
- The case gives no data. Every number marked *(IA)* is an illustrative assumption, explained once on slide 1 and listed in the appendix (slide 15).
- Zalo, SMS, push and POS agents are not in the test's channel list. They are labelled as added for the Vietnamese context.
- Legal points are listed "to verify against the original text". No article numbers are cited.
- Numbers checked for consistency across slides: 1 marketing call per month for tiers A and B, 0 for C and D; 30-day no re-offer after a decline; 24-hour drop-off trigger; 5% company-wide holdout; 2-week stop rule. Auditor review of numbers and labels still pending.

---

## Slide 1. Title

**Title:** Home Credit Vietnam: One Customer, One Offer, One Conversation
**Subtitle:** A customer value strategy for engagement, channel integration and lifetime profitability in consumer lending

- Prepared for: Customer Activation Strategy Manager assessment
- Scope: POS instalment loans, cash loans and credit cards
- Channels: app, social media, email, branch and call centre (from the brief), plus Zalo OA, SMS, push and POS agents (added for Vietnam)
- The case includes no data. Numbers marked *(IA)* are illustrative assumptions to be calibrated, not results.

**Speaker note:** I kept the scope to Home Credit's core lending products so that every segment, offer and KPI ties back to loans and cards that drive lifetime profit. Any number in this deck marked IA is a starting assumption for a test, and the appendix lists all of them in one place.

---

## Slide 2. Executive summary

**Title:** Allocate contact by customer value, not by channel or campaign

- **The problem:** high-value customers are leaving while receiving too many, inconsistent messages. Too many messages is a frequency problem; conflicting messages are a content and offer problem. They need different fixes.
- **The answer, in three rules:** (1) each customer has a contact budget set by predicted CLV, counted across all channels; (2) each customer has one active offer, which every channel reads and quotes; (3) each channel has one job, and hands the customer to the next channel without losing the offer.
- **Online and offline balance:** digital is the low-cost base for every tier; people (branch, call centre, POS agents) are used for big decisions and for tiers A and B, where a human conversation changes the outcome.
- **Proof before scale:** a 12-month plan that starts with a diagnosis, pilots in branch clusters against control, and scales only if incremental lifetime profit is positive and opt-outs, complaints and early delinquency stay within limits.

**Speaker note:** The single idea of the deck is that the customer, not the campaign, owns the contact decision. Everything that follows applies that idea: segments tell us the value, the two strategies stop overload and conflict, the product and channel matrix tells us what to offer and where, and the KPIs tell us whether it pays.

---

## Slide 3. Problem diagnosis

**Title:** Why are high-value customers leaving? Two hypotheses, one quick check

- **What the case tells us:** retention of high-value customers is falling; competition from digital lenders and banks is strong; customers feel overwhelmed and receive conflicting messages and offers across channels.
- **Main hypothesis (operations):** every channel and product team contacts customers to hit its own targets. The best customers get contacted most, because everyone wants to sell to them, and they receive different offers from different channels.
- **Competing hypothesis (product):** customers leave mainly because digital lenders are cheaper or faster to disburse. If this is true, cutting contacts saves cost but does not fix retention; the fix is risk-based pricing and pre-approved limits.
- **Smallest check (4 to 6 weeks):** compare the last 3 months of contacts for churned vs retained tier A customers, and run a short exit survey. If churned customers received clearly more, or conflicting, contacts and cite "too many calls" or "confusing offers", lead with operations. If they cite price, limit or speed, lead with product.

**Speaker note:** The brief does not prove the cause, so I do not assume it. The strategy in this deck addresses the operations hypothesis, but slide 8 includes the product levers (pre-approved limits, tier pricing) that answer the competing one. The check is cheap and runs in Phase 0 of the plan, before any large build.

---

## Slide 4. Task 1: Customer segments

**Title:** Task 1: Segment by value first, then by life stage and channel behaviour

- **Axis 1, CLV tier (sets the contact budget and service level):** A high value, top 10% of predicted CLV, low risk (~10% of customers); B high potential, e.g. good first-loan payers (~25%); C stable (~40%); D low margin, CLV near or below zero (~20%); R risk watch, overdue or flagged, no marketing (~5%). *(IA: cut-offs and shares)*
- **Axis 2, lifecycle stage (sets what to offer next):** newly disbursed (0 to 60 days), repaying well, near payoff (1 to 2 instalments left), just paid off (0 to 90 days, the key retention window), dormant (over 90 days since payoff), overdue.
- **Axis 3, channel behaviour (sets how to reach them):** digital (weekly app users), hybrid (occasional app use, want a person for big decisions), offline-first (cash-oriented, trust POS and branch staff, use Zalo).
- **Descriptive personas for Vietnam:** urban professionals with a credit bureau (CIC) history (mostly A, B; app, email, scheduled calls); small business owners with seasonal cash flow (B, C; Zalo, calls, branch); lower-income and rural thin-file borrowers starting at POS (C, D, moving to B after good repayment; POS agents, SMS, Zalo); young digital borrowers (B, C; app, social).

**Speaker note:** The brief's examples, urban professionals, small business owners and lower-income households, describe who the customer is. They are useful for message and channel choices but do not tell us how much to invest. So the budget comes from CLV, and the personas sit on top. One Vietnam-specific point: for thin-file customers, a first POS loan creates their first credit history. A rural customer who repays well is a future high-value customer, so CLV must include potential, not only current profit.

---

## Slide 5. Task 1: Data sources and analytics

**Title:** Task 1: Data and methods to read needs, channel preference and CLV potential

- **Data sources:** loan and card ledgers (balances, interest, fees, repayment, delinquency, payoff); digital activity (app logins, loan simulations, abandoned applications, message opens and clicks); offline interactions (branch and POS visits, inbound and outbound calls and outcomes); contact history (every message and call, sender, content, offer); surveys and voice of customer (NPS, complaints, opt-out reasons, exit survey); CIC data with customer consent.
- **CLV model (profit, not revenue):** discounted interest and fee income, minus funding cost, minus expected credit loss (PD x LGD x exposure), minus servicing and contact cost, over a 24-month horizon *(IA)*. Two predictive parts: probability of borrowing again in 12 months, and expected margin of the next loan.
- **RFM and clustering:** RFM on repayment and product use for quick tiering; k-means or similar clustering on channel and transaction features to find the three channel-behaviour groups.
- **Churn and channel propensity models:** churn risk around payoff, when customers are most likely to leave; channel propensity (which channel a customer actually answers), inferred from behaviour, not only declared preference.
- **Uplift modelling and text analytics:** contact only customers whose behaviour a contact changes; mine complaints and survey text for "too many calls" and "conflicting offer" signals.

**Speaker note:** I favour models that can be explained, because credit-related decisions must be explainable to Risk and to the regulator. Uplift modelling matters most for cost: a customer who would borrow again anyway does not need a call, and that call is better spent on a customer at risk of leaving.

---

## Slide 6. Task 2, Strategy 1: Unified profile and CLV-based contact cap

**Title:** Task 2, Strategy 1: One profile, one contact counter, one priority order

- **Unified customer profile** shared by app, branch, call centre, POS and collections: CLV tier, lifecycle stage, consent, delinquency status, open complaints, contacts already made this month, and the active offer.
- **Contact cap per customer, not per team or channel:** marketing contacts per month by tier: A 4 (max 1 call), B 4 (max 1 call), C 3 (no outbound calls), D 1 to 2 (low-cost channels only), R 0. Minimum 72 hours between marketing contacts. *(IA)* Mandatory notices and collections run on a separate track but are counted to measure total load.
- **Priority when requests compete:** mandatory and legal notices first, then collections and risk, then service (complaints, pending applications), then marketing. Among marketing requests, the highest expected value wins, not the first one sent.
- **Hard stops:** open complaint or overdue status stops all marketing; an offer declined in any channel is not repeated by any channel for 30 days *(IA)*.
- **How it prevents overload:** total contact has a ceiling per customer, and every channel sees the same counter, so no channel can add a message the customer has no room for.

**Speaker note:** High-value customers do not get more messages; they get better-timed messages and more human ones. A simpler alternative is a fixed quota per team, for example product 2, branch 1, call centre 1 per customer per month, with weekly calendars. It is faster to set up but cannot pick the most valuable contact and does not stop conflicting content. I would start with the quota if the build cost is high, and move to value-based priority once the pilot shows it adds profit.

---

## Slide 7. Task 2, Strategy 2: One offer catalogue and channel roles

**Title:** Task 2, Strategy 2: One active offer per customer, one job per channel

- **Single offer catalogue:** all POS, cash loan and card offers come from one catalogue with one offer ID, amount, rate and expiry. Each customer has one active offer at a time, chosen as the eligible product with the highest (acceptance probability x incremental profit) minus contact cost.
- **Every channel quotes the same offer:** app, call centre, branch and POS screens show the active offer; staff cannot quote a different branch or campaign promotion for the same customer.
- **Channel role framework:** each channel has one job (detailed in Task 4). Push and Zalo announce; the app shows full terms; people advise on big decisions; social media builds trust and never carries personal offers.
- **Approved message library:** one set of approved wording per offer, so an agent and an app banner describe the same terms in the same words. Collections messages never include a sales offer, and overdue customers never receive "you are pre-approved".
- **How it prevents conflicting messages:** there is only one offer to talk about, and a channel without a role in the moment stays silent.

**Speaker note:** Strategy 1 controls how often we speak; Strategy 2 controls what we say. Most confusion in the brief comes from two channels pushing two different products or rates at once. Putting the offer in the customer record, not in a channel's campaign, removes the source of that conflict.

---

## Slide 8. Task 3: Product x channel x CLV matrix

**Title:** Task 3: High-touch for high value, scaled and relevant for the rest

| CLV tier | POS instalment | Cash loan | Credit card | Online experience | Offline service |
|---|---|---|---|---|---|
| A High value | Pre-approved limit for the next purchase, no new application | Pre-approved top-up before payoff, tier pricing | Card upgrade, higher limit | Exclusive app area: available limit, fast disbursement, tier-only offers | Named advisor, priority branch queue, calls only at times the customer chooses |
| B High potential | Repeat POS limit after good repayment | Second loan after 6 on-time instalments *(IA)* | First card for good POS payers | Automated journeys triggered by behaviour (payoff, loan simulation) | Advisory call on a clear intent signal; POS agent offers when the customer returns to buy |
| C Stable | Same-product re-offer at payoff | Re-offer at payoff only if eligible | Not pushed | Self-service, stage-based journeys | Served when the customer comes in |
| D Low margin | Served on request | No proactive credit offer | Not offered | Financial education, on-time payment reminders | On request only |
| R Risk watch | No marketing | No marketing | No marketing | Mandatory notices only | Collections track; restructuring if eligible |

**Speaker note:** This answers the brief's direct ask: high-CLV customers get personal, high-touch offline service and exclusive digital experiences, while lower-CLV customers get relevant, scaled interactions. The difference from campaign thinking is that tiers use predicted CLV, so a rural first-time POS borrower who repays well can enter tier B and receive an early card or second-loan offer before a digital lender wins them. The pre-approved limits and tier pricing for A and B also answer the competing hypothesis on slide 3 about price and speed.

---

## Slide 9. Task 4: Channels that complement each other

**Title:** Task 4: Online and offline work as one channel, not five

- **One customer view at every touchpoint:** app, Zalo OA, email, branch, call centre and POS agents see the same tier, stage, loan status, consent, last 3 contacts and outcomes, and the active offer.
- **One offer, accepted anywhere:** e.g. a pre-approved cash loan of up to VND 30m at a tier rate with a set expiry *(IA)*, shown with the same amount, rate and expiry in the app, on the agent screen and at the POS terminal.
- **Each channel has one job:** app for full terms and self-service completion; push and Zalo to notify and link into the app; branch and call centre for big decisions, complex cases and tier A; POS agents for returning customers with a pre-approved limit; SMS for mandatory notices and OTP; email for statements and long documents; social media for trust and education.
- **Support channels prioritized by preference and profitability:** tier A gets a priority queue, a named advisor and the channel they choose; tiers B and C are app-first with a same-day callback when stuck; tier D is self-service first.

**Speaker note:** The brief asks for consistent messaging, synchronized offers and prioritized support. All three come from one design choice made in Task 2: the offer lives in the customer record. Task 4 is about moving the customer between channels without losing that offer. Zalo, SMS, push and POS agents are added for Vietnam; the brief lists only app, social, email, branch and call centre. If data shows few tier A and B customers use the app monthly, the alternative is to make POS and branch staff the main channel and the app the support tool until usage grows.

---

## Slide 10. Task 4: Handoff journeys

**Title:** Task 4: The customer moves between channels, and the offer moves with them

- **App to branch:** a tier B customer views a pre-approved cash loan in the app, then visits a branch 3 days later. The branch screen opens on the same offer; the advisor completes it; the app then shows the loan as disbursed. No new application, no branch promotion instead.
- **App drop-off to one call:** a tier A or B customer stops at document upload and does not return within 24 hours *(IA)*. The call centre makes one call and sees the exact step and the active offer. "Not now" marks the offer declined, and no channel repeats it for 30 days *(IA)*.
- **POS repeat purchase:** a customer who repaid a first POS loan well returns to a partner store. The POS agent sees the pre-approved limit and closes the sale on the existing profile; a card is mentioned only if the card is the active offer.
- **Pass test before scale-up:** the same offer ID must appear in the app log and on the branch screen, and the loan contract must match its terms. Failure cases checked: status turns overdue just before contact, offer expires mid-visit, Zalo link opens the wrong screen, consent withdrawn after viewing.

**Speaker note:** A handoff works only if the next channel picks up where the customer stopped, with the same offer. The test needs evidence from both ends, tied together by one offer ID. If the IDs differ, the integration failed, whatever the agent says. Running these cases in the pilot region turns "seamless experience" into something we can check.

---

## Slide 11. Task 5: KPIs

**Title:** Task 5: Scale what grows lifetime profit; protect experience and credit quality

- **North star, customer lifetime profit:** incremental lifetime profit per eligible customer vs a randomized holdout, after funding cost, credit losses, servicing, contact and incentive costs. Observed profit and modelled future profit shown separately.
- **Retention rate:** share of customers who take another POS or cash loan, or keep a card active with a qualifying purchase, within a fixed window after payoff or card review. Reported separately for tier A.
- **Cross-sell ratio:** share of eligible customers who first use a new lending product (first disbursement or first card purchase), by destination product.
- **Guardrails:** communication opt-out rate (including offline "stop calling me" requests), complaint rate, contacts per customer (mean and upper tail), conflicting-offer rate, touchpoint NPS and CSAT, first-payment default and 30+ DPD on cross-sold loans.
- **Every KPI is cut by channel x product type x entry CLV tier**, with deduplicated totals.

**Speaker note:** The five KPIs the brief names are all here: lifetime profit, retention, cross-sell, opt-out and NPS. I split them into decision metrics and guardrails, because growth that raises opt-outs or early delinquency is not a win. NPS is asked right after each touchpoint so that it can be split by channel. Baselines and targets are not set because the case has no data; they come from Phase 0.

---

## Slide 12. Task 5: How we measure

**Title:** Task 5: Scale only when the economics and the guardrails both support it

- **Company-wide holdout:** a random 5% of customers *(IA)* receive no marketing in any channel, while mandatory notices, servicing, collections and customer-initiated lending remain available. This measures the incremental value of all marketing.
- **Branch-cluster pilot:** comparable branch clusters or provinces are randomized to the integrated online and offline model vs current practice, because offline staff cannot be randomized customer by customer.
- **Sizing before launch:** historical profit variance, eligible inflow and branch sizes give the smallest detectable profit lift and the earliest decision date. If the pilot cannot detect the smallest lift worth having, it tests operations only and the expansion decision waits.
- **Decision rule:** expand when incremental profit per customer is positive with agreed confidence, and opt-out, complaints and early delinquency are no worse than control beyond agreed margins.

**Speaker note:** The channel-level effect needs a randomized channel comparison; channel cuts from everyday reporting are descriptive only. The case gives no historical data, so the minimum detectable effect, sample size and timing are pending inputs, and I would not promise a lift figure before Phase 0.

---

## Slide 13. Implementation challenges in Vietnam

**Title:** What can break this in Vietnam, and how we respond

- **Cash habits, trust in people, thin credit files:** many first-time borrowers start at a POS counter and trust staff more than an app. *Response:* staff stay the main channel for them; the POS agent helps install the app at the first loan; we track the shift to digital without forcing it.
- **Zalo as the everyday channel:** many customers read Zalo before SMS or email, especially outside big cities. *Response:* the official Zalo OA sends reminders and offer notices that link into the app with the same offer ID. Zalo template and consent rules to check with the platform.
- **Call fatigue and scam fear:** fake lender calls make customers wary of any finance call. *Response:* max 1 marketing call per month for tiers A and B, none for C and D *(IA)*; calls only from registered numbers, announced first in the app or Zalo; collections on separate numbers with no sales offer.
- **Rural vs urban:** urban customers compare banks and digital lenders; rural customers rely on POS, branch and Zalo, with seasonal income. *Response:* regional channel mix and timing (harvest, Tet); the same offer rules everywhere.
- **Regulation (to verify against the original texts before submission):** Decree 13/2023/ND-CP and the Personal Data Protection Law if in force (consent per purpose: profiling, CIC data, marketing; withdrawal); Decree 91/2020/ND-CP on spam messages and calls (call hours, frequency, opt-out, do-not-call list); SBV rules on consumer lending by finance companies and on debt collection, and the Law on Credit Institutions 2024 (offer disclosure, limits on collection contact).

**Speaker note:** The design depends on trust and on lawful contact, so these are not side issues. I have not cited article numbers because the original texts still need checking. The practical effect is the same either way: consent, contact frequency and the separation of collections from sales are built into the customer profile from day one.

---

## Slide 14. Executive implementation plan

**Title:** From diagnosis to national rollout in 12 months *(IA: all timings)*

| Phase | Months | Key items | Milestone | Gate to next phase |
|---|---|---|---|---|
| 0. Diagnose | 0 to 2 | Contact audit by channel and product; first CLV model and tiers; exit survey of churned tier A | Baseline for contact load, opt-out, retention, NPS | Know whether overload or price and speed drive churn; baseline for every Task 5 KPI |
| 1. Foundation | 2 to 5 | Single customer ID (merge duplicate phones and accounts); unified profile; offer catalogue and message library for POS, cash, card; agent screens; tier contact caps | Every pilot-region channel reads the same profile and active offer | All test cases on slide 10 pass; offer mismatch below 1% of sampled contacts *(IA)* |
| 2. Pilot | 5 to 9 | Three handoff journeys in pilot clusters vs control; 5% holdout *(IA)*; CLV-based cap vs simple equal cap | 4-month read *(IA)* of incremental profit after early credit losses; 6-month confirmation before rural rollout in Phase 3 | Profit lift positive; guardrails no worse than control |
| 3. Scale | 9 to 12, then ongoing | Region-by-region rollout, urban first, then rural POS-led regions; uplift and next-best-offer models replace fixed rules; quarterly retuning of tiers and caps | All regions on the unified profile and one-offer rule | Tier A retention and cross-sell above baseline by an agreed margin |

- **Stop rule in every phase:** if opt-out or complaints break the agreed threshold for 2 weeks in a row *(IA)*, or early delinquency on new loans rises, pause that region and fix before going further.

**Speaker note:** The plan earns the right to scale in stages. Phase 0 answers the question the case does not give data for. Phase 1 is mostly data and screens, where most of the effort goes. Phase 2 proves value against a control before national spend. If the pilot clusters are too few to read results with confidence, we extend the pilot rather than claim impact.

---

## Slide 15. Appendix: Illustrative assumptions

**Title:** Appendix: Assumptions to calibrate with Home Credit data

- **Segments:** CLV tier cut-offs and shares (A ~10%, B ~25%, C ~40%, D ~20%, R ~5%); CLV horizon 24 months; lifecycle windows (0 to 60 days new, 0 to 90 days post-payoff, over 90 days dormant); second loan after 6 on-time instalments.
- **Contact rules:** monthly marketing caps A 4, B 4, C 3, D 1 to 2, R 0; max 1 call per month for A and B, none for C and D; 72 hours between marketing contacts; 30-day no re-offer after a decline; 24-hour app drop-off trigger.
- **Offer example:** pre-approved cash loan up to VND 30m at a tier rate, 14-day validity, used only to illustrate the handoff test.
- **Measurement and plan:** 5% company-wide holdout; offer mismatch below 1% of sampled contacts; 2-week stop rule; 12-month, 4-phase timeline; 4-month pilot read with 6-month confirmation.
- **Not assumed:** baselines, targets and expected lift. These come from Phase 0 data and pilot sizing, not from this deck.

**Speaker note:** Each of these is a starting point for a test, chosen to be reasonable and easy to change. None is a result or a Home Credit figure. The first job in Phase 0 is to replace them with measured values.
