# PayLa campaign brief: first loan for approved customers

Draft v1, 8 December 2026. Advisory only, nothing has been sent.

I recommend testing a first-loan message with no incentive. Each 1-point lift is worth about PHP 7,200 in this audience, against PHP 2,300 for the runner-up, recent repeat borrowers, who may also still have an open balance.

**Objective and success metric**
- Get more eligible approved customers to take a first loan. The one metric is the 30-day first-loan rate, message group minus holdout, from the loan ledger and counting everyone assigned.

**Audience and baseline**
- About 2,064 customers are approved, have no earlier loan on record, aren't flagged delinquent or opted out, and had a message delivered in the last 60 days.
- The baseline is 10.87% (196 of 1,803 similar customers from 1 November). They were getting other campaigns, so it isn't a no-message rate.

**Message and offer**
- "You're approved. See the total cost and every due date before you decide." Leading with cost is a hypothesis: the data doesn't say why people haven't borrowed, and `activation_q4` already reached 1,258 of them.
- No cashback or limit increase. A PHP 300 cashback needs a 65-point lift to break even.

**Channels and timing**
- Send on day 0, then on day 10 if they haven't borrowed (past borrowers took a median of 14 to 15 days). Use one consented channel each: in-app or push, then email, Viber, SMS.
- Start mid-January 2027 at the earliest, after all sign-offs.

**Holdout and decision rule**
- Randomize 50/50 within engagement level and time since approval, using a dated snapshot. Pause other promotions for both groups for each customer's 30 days.
- Plan for 2,440 per group to detect a 3-point lift (80% power, 5% two-sided). Today's audience gives 1,032 per group, so add new approvals for about 4 months (assumes 711 reachable a month, scaled from November).
- Read once, 30 days after the last customer joins. Scale if the 95% interval is entirely above 0 and the credit and opt-out limits hold. Stop if its upper end is below +3 points or a limit is breached. Otherwise don't scale; redesign the message.
- The 3 points is a planning assumption, not a forecast. Across 2,064 customers it is worth about PHP 21,500 at an assumed PHP 350 margin per loan, before setup costs.

**Responsible lending**
- Recheck eligibility before each send. Exclude delinquent, hardship, fraud, blocked and open-complaint cases, and anyone failing Risk's affordability check.
- Show total cost, fees, due dates and late charges before acceptance. No countdowns, "last chance" or guaranteed-approval wording.
- Cap at 2 test messages in 30 days. Stop on a loan, opt-out or hardship signal. Before scaling, check first repayments against Risk's limit.

**Data**
- Use only consented channels and the fields the test needs, with no credit details in message previews. Loans dated after 8 December are left out until Data explains them.

**Confirmations before go-live**

| Owner | Must confirm |
|---|---|
| Data | Later-dated loans, time zone, loan history, dated engagement field |
| Risk | Eligibility, affordability, late-payment limit |
| Finance | Margin per first loan, whether 3 points is worth it |
| CRM Ops | Live consent, opt-out limit, promotion pause, holdout suppression |
| Legal/Compliance | Written approval under Philippine lending, consumer and privacy law (including RA 3765, RA 11765, RA 10173) and company policy |
| Haji | Final go or no-go |

Source: `payla-opportunity.md` and `payla-opportunity.py`. SQLite matched the audience and baseline counts on the same cleaned data. The Auditor's recheck of this brief is pending.
