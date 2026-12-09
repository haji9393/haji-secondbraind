# Home Credit | Task 5. KPIs and measurement

## Slide 1 | Scale what increases lifetime profit per customer

- Use incremental lifetime profit per eligible customer as the north star.
- Track repeat borrowing and ongoing card use, especially in the highest CLV tier.
- Measure first use of a new lending product across POS instalment, cash loans and credit cards.
- Use meaningful engagement to identify which journeys are worth testing further.

### Speaker note

**Incremental lifetime profit per customer (primary decision metric).** Subtract the control group's mean discounted lifetime profit from the treatment group's mean. Each mean divides total customer profit by all eligible customers assigned to that arm, including customers who receive no contact or open no new product. Customer profit includes interest and fee income less funding costs, credit losses, and servicing, contact and incentive costs. Use realized profit through a common observation cutoff and add a discounted, modelled remainder for future activity. Apply realized losses to the observed period and expected losses to future cash flows without double counting. Show observed profit and the modelled remainder separately, with sensitivity to credit loss and repeat borrowing. Sources are the assignment roster, lending and card ledgers, finance cost data, and credit-loss and CLV models.

**Retention (supporting decision metric).** In a pre-defined retention cohort entering at loan payoff or a card review point, divide unique customers who take another POS instalment or cash loan, or keep a card open and make a qualifying purchase, by all assigned customers in that cohort with full follow-up. Set the same follow-up window for both arms. Sources are the cohort roster, loan closure and disbursement records, and card status and transaction data.

**Cross-sell rate (supporting decision metric).** For each destination product, divide unique eligible existing customers who first use that product in the window by all assigned customers eligible for that product at entry and with no prior use of it. First use means disbursement for a loan and first settled purchase for a card. Count a customer once in the overall cross-sell rate, using those eligible for any new product as the denominator. Sources are entry eligibility and product history, the loan ledger and card transactions.

**Meaningful engagement rate (supporting decision metric).** Divide unique assigned customers with a qualifying product action during the window, such as starting an application or completing a requested consultation, by all assigned eligible customers with full follow-up. Sources are app events, application records and branch, POS and call-centre interaction records.

**Reporting cuts for all KPIs.** Report overall and by channel × product × entry CLV tier. Freeze CLV tier, preferred or planned channel and entry product relationship before assignment for experimental comparisons. Use destination product eligibility at entry for product-level cross-sell. Where actual touchpoint channel or associated product is available, show those cuts as descriptive views and keep unidentified observations visible. For profit by product, use product-level ledger contributions and a consistent allocation for shared costs. A channel-level effect requires a randomized channel comparison. Customers can appear in multiple descriptive cuts, so use deduplicated totals.

## Slide 2 | Protect customer experience and credit quality

- Track contacts per customer, opt-outs and complaints, including offline requests to stop marketing calls.
- Check whether different channels present incompatible terms for the same offer or competing primary offers.
- Compare touchpoint NPS and CSAT across digital, POS, branch and call-centre interactions.
- Monitor first-payment default and 30+ days past due on cross-sold lending.

### Speaker note

**Contacts per customer (guardrail).** Divide deduplicated customer-visible marketing contacts by eligible customers in a fixed reporting period, including customers with zero contacts. Count each delivered message, served personalized impression or completed offline marketing interaction once per contact event. Show the upper tail alongside the mean and show service and collections contact volume separately to assess total burden. Sources are delivery and impression events and call, POS and branch interaction records.

**Opt-out rate and complaint rate (guardrails).** For each rate, divide unique contacted customers with the relevant event by unique marketing-contacted customers in the same channel and product cohort. Use a common follow-up window after first contact in the reporting period. Count explicit offline requests to stop marketing calls or contact as opt-outs. Track an offer decline separately. Count communication-related complaints via the complaints register, including those filed through a different channel. Sources are consent and suppression records, customer-facing interaction records and complaints data. Also compare opt-outs and complaints per assigned eligible customer across randomized arms so that zero-contact customers and differences in reach are represented.

**Conflicting-offer rate (guardrail).** Divide unique customers shown incompatible terms or overlapping primary offers by unique customers with comparable offer exposures across multiple channels. Compare offer ID, version, terms and effective dates at exposure time. Use offer history and digital and offline offer-presentation records. Report the share of cross-channel offer recipients with comparable records alongside the rate. Tag each conflict to its involved channels and products and count the customer once in the overall rate.

**Touchpoint NPS and CSAT (guardrails).** NPS equals the percentage of promoters minus the percentage of detractors among valid responses. CSAT equals satisfied responses divided by valid responses, using a consistent satisfaction threshold. Compare the same touchpoint types and survey timing, and show response counts and response rates. Sources are post-interaction surveys linked to the originating touchpoint and product. Use the reporting cuts on Slide 1 for each metric, including the customer’s CLV tier at entry.

**First-payment default and 30+ DPD (credit guardrails).** For first-payment default, divide cross-sold accounts with the first contractual payment still unpaid at the defined delinquency cutoff by cross-sold accounts whose first payment has matured to that cutoff. For 30+ DPD, divide cross-sold accounts that ever reach 30 days past due within a fixed account-age window by cross-sold accounts with full follow-up for that window. Count each account once per metric and use the first statement minimum due for cards. Sources are origination, repayment schedules, card statements and servicing data. Report by destination product, origination channel and entry CLV tier. Show delinquent cross-sold accounts per assigned eligible customer by arm as well, since the share of borrowers and their risk mix can change under treatment.

## Slide 3 | Scale only when both the economics and the guardrails support it

- Randomize a company-wide customer holdout to measure the incremental value of marketing across all channels.
- Randomize comparable branch clusters to measure the effect of the integrated online and offline experience versus current practice.
- Use historical data to estimate the smallest detectable profit lift and the earliest date the sample and outcomes could be ready.
- Expand when the profit lift is commercially meaningful, uncertainty supports expansion and guardrails are within agreed limits.

### Speaker note

Randomly assign eligible customers to a persistent holdout with zero Home Credit marketing contacts across digital, POS, branch and outbound calls, including personalized offers shown in person. Required notices, ordinary servicing, collections and customer-initiated access to lending remain available. Compare marketing-enabled customers with the holdout by original assignment. For the branch pilot, match or stratify clusters on pre-pilot volume, CLV and product mix. Assign linked digital journeys using each customer's pre-pilot home cluster and compare integrated journeys against current practice among customers assigned to be marketing-enabled. Keep company-wide holdout customers suppressed in both pilot arms. Use cluster-aware inference and check allocation, baseline balance, marketing leakage and cross-cluster visits. Keep affected customers in their original arms.

The smallest feasibility check is to pull historical customer profit variance, eligible inflow, branch sizes and within-branch correlation, along with the timing of disbursement, repayments and delinquency. Define the smallest commercially worthwhile lift from unit economics. Use the planned allocation, confidence level and power to estimate the minimum detectable effect (MDE) at feasible enrollment and the required sample to detect that lift. Account for unequal branch sizes and limited cluster counts when sizing the pilot. Time to decision is the time to reach the required sample at observed eligible inflow plus the time for the last cohort's outcome and risk windows to mature, including reporting lag. Check separately whether enough accounts will mature to assess credit guardrails with useful precision.

Report the profit difference per assigned customer with a confidence interval and show guardrail differences against agreed margins. If the pilot cannot resolve the minimum worthwhile lift, use it to assess whether the channels work together and defer the expansion decision. The case supplies no underlying data, so minimum detectable effect, sample size and timing are pending historical inputs.
