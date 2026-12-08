# PayLa campaign brief: first loan for approved customers

Final v3, 8 December 2026. Advisory only, nothing has been sent.

**Recommendation:** test a first-loan message with no incentive, but only if the test can fill within 4 months. First loan has the biggest audience today: 2,064 customers, against 648 recent repeat borrowers.

**Objective and success metric**
- Get more eligible approved customers to take a first loan. The one metric is the 30-day first-loan rate, message group minus holdout, counting everyone assigned.

**Audience**
- 2,064 customers are approved, have no loan on record, aren't flagged delinquent or opted out, and had a message delivered in the last 60 days.
- Baseline: 10.87% of similar customers borrowed within 30 days (196 of 1,803), and 15.32% of new approvals (455 of 2,970). Other campaigns were running, so neither is a no-message rate.

**Message**
- "You're approved. See the total cost and every due date before you decide." This angle is untested.
- No cashback. PHP 300 paid on loans within 7 days needs about a 19-point lift to break even, assuming all the extra loans come in those 7 days.

**Channels and timing**
- Send on day 0, then day 10 if they haven't borrowed. Use push or in-app first, then email. Viber or SMS is only for the 96 customers with no cheaper channel on record.
- Start mid-January 2027 at the earliest, before any activation SMS test on the same customers.

**Holdout and how to read it**
- Randomize 50/50, balanced by existing or new approval and by recent activity. The holdout gets neither message. Pause other promotions for both groups for 30 days. The winback test had uneven activity and controls who got other campaigns.
- A 3-point lift needs 2,440 per group (80% power, 5% two-sided, 15.32% baseline). Today's 1,032 per group could only reliably detect 4 to 5 points.
- Stop at any time if a credit, complaint or opt-out limit is breached. Otherwise read once, 30 days after the last customer joins:
  1. **Scale** if the whole 95% interval is above break-even and first repayments pass Risk's check. Sends alone need 0.02 points; Finance adds other costs before launch. Most first due dates (173 of 196) fell at or after the 30-day read, so scaling waits for them.
  2. **Drop** if the interval doesn't clear break-even and its upper end is below 3 points.
  3. **Inconclusive** otherwise, or if the test doesn't fill or the holdout is contaminated. Don't scale.

**Is it worth the time?**

| New customers reachable each month | Time to result | Yearly value at +3 points |
|---|---|---|
| 711 (projected) | 5 months | about PHP 89,000 |
| 300 (November, message delivered by day 7) | over 10 months | about PHP 38,000 |

- Start only if eligible customers at launch plus 4 months of new ones reach 4,880. At 711 a month that passes by just 28. At 300 it fails, and recent repeat is worth more (about PHP 45,000 a year), if those customers have paid off their loans.

**Guardrails**
- **Lending:** recheck eligibility before each send. Exclude delinquent, hardship, fraud, blocked and open-complaint cases, and anyone failing Risk's affordability check. Show total cost, due dates and late charges before acceptance. No false urgency or guaranteed approval.
- **Contact and data:** consented channels only, 2 messages at most, ending on a loan, opt-out or hardship signal. No credit details in previews. Loans dated after 8 December (Manila time) are left out until Data explains them.

**Sign-offs before launch:** Data (monthly reach, later-dated loans), Risk (eligibility, credit limits, repayment window), Finance (break-even), CRM Ops (consent, complaint and opt-out limits, pause), Legal (Philippine lending, consumer and privacy rules, in writing), Haji (4-month limit, scale rule, go or no-go).

**What was checked:** customer counts, baselines and send costs match in Python and [SQLite](payla-brief-check.sql). The Auditor ran both; no second person has checked them. Still assumptions: the 3-point lift, 711 a month, and one extra loan per extra borrower. The PHP 350 margin per loan is given. [Full check](payla-brief-check.md)
