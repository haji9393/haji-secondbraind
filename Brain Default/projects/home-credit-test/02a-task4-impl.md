---
type: working-note
status: draft
created: 2026-12-09
version: v1
owner: Phụ trách triển khai CRM Lifecycle
source: projects/home-credit-test/01-strategy.md, projects/home-credit-test/00-requirements.md, Home Credit test PDF
---

# Home Credit test: slide content for Task 4 and the implementation plan (draft v1)

Scope: consumer lending only (POS instalment loans, cash loans, credit cards). No insurance, no BNPL. Internal governance and process items are left out on purpose. Every number is an illustrative assumption until real data replaces it. Legal points are flagged "to verify against original text" and are not stated as fact.

Notes for the person assembling the deck:
- Zalo, SMS, push and POS agents are not in the test's channel list (it names app, social media, email, branch, call centre). Each slide says they were added for the Vietnamese context.
- Slides 1 and 2 cover Task 4 (4a: a plan for channels that complement each other; 4b: consistent messaging, synchronized offers, prioritized support channels). Slide 3 covers the Deliverable item on implementation challenges. Slide 4 covers the executive plan (items and timelines).
- Slide 1 builds on the two Task 2 strategies (shared customer profile, one active offer). Task 2 explains how this stops contact. Task 4 explains how it connects the channels, so the deck should not repeat the Task 2 wording.

---

## Slide 1. One customer, one view, one active offer across every channel

**Title:** Task 4: Online and offline work as one channel, not five

- **One customer view, read by every touchpoint.** The app, Zalo OA, email, branch staff, call centre agents and POS agents at partner stores all see the same record: CLV tier, lifecycle stage, active loan and repayment status, contact preferences and consent, the last 3 contacts and their outcome, and the active offer.
- **One active offer per customer.** Each customer has one live lending offer at a time (for example, a pre-approved cash loan of up to VND 30m at a tier rate, valid until a set date; *illustrative assumption*). It has one offer ID, so the same amount, rate and expiry appear in the app, on the agent screen and at the POS terminal. The customer can accept it in any channel.
- **Each channel has one job.** The app is where the full offer lives and where self-service completion happens. Push and Zalo say the offer exists and link into the app. Branches and call centre agents handle the bigger decisions, the complex cases and tier A customers. POS agents serve customers who come back to buy and see their pre-approved limit, with no new application. Social media builds trust and teaches money skills, and never carries personal offers.
- **Support routing by preference and value.** Tier A customers get a priority queue, a named advisor and the channel they choose. Tiers B and C go app-first, with a callback the same day when they get stuck. Tier D is self-service first. The preferred channel is inferred from actual behaviour (logins, call pickups, branch visits) as well as from what the customer declared.
- **Consistent words.** Every channel uses one approved message library per offer, so a call centre agent and an app banner describe the same terms in the same words.

**Speaker note:** The test asks for three things: consistent messaging, synchronized offers and prioritized support. They all depend on one design choice: the offer lives in the customer record, not in a channel's campaign. Once that is true, a branch cannot quote a different rate from the app because it has nothing else to quote. The rest of Task 4 is about handing the customer between channels without losing that offer. Zalo, SMS, push and POS agents are added for Vietnam; the test lists only app, social, email, branch and call centre.

---

## Slide 2. Handoff journeys and the test that proves the offer stayed consistent

**Title:** Task 4: The customer moves between channels, and the offer moves with them

- **Journey 1, seen in the app, completed at a branch.** A tier B customer opens a pre-approved cash loan offer in the app, does not accept, and visits a branch 3 days later. The branch screen opens on that offer, with the same amount, rate and expiry. The advisor explains it and completes it; the app then shows the loan as disbursed. The advisor does not start a new application or quote a branch promotion instead.
- **Journey 2, app drop-off, then one call centre follow-up.** A tier A or B customer stops a cash loan application at document upload and does not return within 24 hours (*illustrative assumption*). The call centre makes one call. The agent sees the exact step where the customer stopped and the active offer. If the customer says "not now", the offer is marked declined and no channel repeats it for 30 days (*illustrative assumption*).
- **Journey 3, POS repeat purchase.** A customer who repaid a first POS loan well returns to a partner electronics store. The POS agent sees the pre-approved instalment limit and closes the sale on the existing profile. If the customer qualifies for a credit card, the agent mentions it only when the card is the active offer.
- **Test case: offer consistency, app to branch.**
  - *Given:* a tier B customer whose active offer is cash loan offer ID X (VND 30m, 2.0% per month, expires on day 14; *illustrative assumption*), viewed in the app on day 1.
  - *Action:* on day 4 the customer visits a branch and asks about a loan. In parallel, a credit card campaign tries to assign a new offer to the same customer.
  - *Expected:* the branch screen shows offer X, unchanged. The card campaign does not replace X while it is active. The branch quote matches the app.
  - *Evidence to collect:* app event log (offer ID X shown on day 1), branch screen capture or session record (offer ID X on day 4), the offer history for the customer showing no change between day 1 and day 4, and the loan contract terms matching offer X.
- **Failure cases tested before scale-up:** the customer's status changes just before contact (new overdue → offer withdrawn in every channel); the offer expires during the branch visit; the deep link in Zalo opens the wrong screen; the customer withdraws marketing consent after viewing the offer.

**Speaker note:** A handoff works only if the next channel picks up where the customer stopped, with the same offer. The test case is built so that a pass needs evidence from both ends: what the app showed and what the branch quoted, tied together by one offer ID. If the IDs differ, the integration failed, whatever the agent says. Running these cases in the pilot region before scale-up is what turns "seamless experience" into something we can check.

---

## Slide 3. Implementation challenges in Vietnam and how we address them

**Title:** What can break this in Vietnam, and what we do about it

- **Cash and branch trust, plus thin credit files.** Many first-time borrowers start at a POS counter, have no previous bureau history and trust a person more than an app. *Response:* staff stay the main channel for these customers. The app supports the staff, and the POS agent helps the customer install the app at the first loan. We track the move to digital over time and do not force it.
- **Zalo as the everyday channel.** Many customers read Zalo before SMS or email, especially outside the big cities. *Response:* the official Zalo OA handles reminders and offer notices. It links into the app and always carries the same offer ID as the app. Zalo template and consent rules need checking with the platform.
- **Call fatigue and scam fear.** Customers get many unknown calls, and scams that pretend to be lenders make them wary of any finance call. *Response:* at most 1 marketing call per month for tiers A and B and none for tiers C and D (*illustrative assumption*). Calls come only from registered, identifiable numbers, with a prior notice in the app or Zalo. Collections calls use separate numbers and never include a sales offer.
- **Rural vs urban.** Urban professionals use the app and email and have choices from banks and digital lenders. Rural customers depend on POS, branches and Zalo, and their income varies with the season. *Response:* each region gets its own channel mix and its own timing (around harvest and Tet, for example). The same offer rules apply everywhere.
- **Vietnamese law (to verify against original text before submission; not stated as fact):**
  - Decree 13/2023/ND-CP on personal data protection, and the Personal Data Protection Law if it is already in force. To check: consent for each purpose (profiling, CIC data, marketing) and withdrawal of consent.
  - Decree 91/2020/ND-CP on spam messages, emails and calls. To check: advertising call hours, frequency limits, opt-out handling and the do-not-call list.
  - SBV rules on consumer lending by finance companies and on debt collection, along with the Law on Credit Institutions 2024. To check: disclosure of loan terms in offers and limits on collection contact.

**Speaker note:** The design above depends on customer trust and on lawful contact, so these are not side issues. Each legal point is listed as something to verify. I have not cited article numbers because the original texts still need to be checked by Legal. The practical effect is the same either way: consent, contact frequency and the separation of collections from sales are built into the customer record from the start, not added later.

---

## Slide 4. Executive implementation plan: 4 phases over 12 months

**Title:** From diagnosis to national rollout in 12 months (all timings are illustrative assumptions)

- **Phase 0, Diagnose (months 0 to 2).** *Workstreams:* contact audit (contacts per customer per month by channel and product, including branch and call centre activity); a first CLV model and tiering; a churn reason survey of tier A customers who left. *Milestone:* a baseline of contact load, opt-out, retention and NPS by channel and product. *Exit criteria:* we know whether over-contact or price and speed drive churn, and we have a baseline for every KPI in Task 5.
- **Phase 1, Foundation (months 2 to 5).** *Workstreams:* one customer ID across systems (merging duplicate phones and accounts); a customer profile with tier, stage, consent and active offer; an offer catalogue and message library for POS, cash loan and card; agent screens at branch, call centre and POS; contact frequency caps by tier. *Milestone:* every channel in the pilot region reads the same profile and the same active offer. *Exit criteria:* all pre-launch test cases pass (slide 2), and offer mismatch across channels stays below 1% of sampled contacts (*illustrative assumption*).
- **Phase 2, Pilot (months 5 to 9).** *Workstreams:* run the three handoff journeys in pilot branch clusters or provinces, against control clusters; hold out a company-wide no-marketing group (5% of customers; *illustrative assumption*); compare CLV-based contact budgets with a simple equal cap. *Milestone:* a 6-month read of incremental profit per customer after credit losses. *Exit criteria:* incremental profit is positive, and opt-out, complaints and early delinquency are no worse than control.
- **Phase 3, Scale and optimize (months 9 to 12, then ongoing).** *Workstreams:* national rollout region by region, starting with urban regions and then rural POS-led regions; next-best-offer and uplift models replace the fixed rules; quarterly retuning of tiers and caps. *Milestone:* all regions on the shared profile and the one-offer rule. *Exit criteria:* tier A retention and cross-sell ratio are above baseline by an agreed margin, with the guardrails held.
- **Stop rules in every phase:** if opt-out or complaints break the agreed threshold for 2 weeks in a row (*illustrative assumption*), or if early delinquency on new loans rises, pause the rollout in that region and fix it before going further.

**Speaker note:** The plan earns the right to scale in stages. Phase 0 answers the question the test does not give data for: do customers leave because of too many messages or because of price and speed? Phase 1 is mostly data and screens, and it is where most of the effort goes. Phase 2 proves value against a control before money is spent nationally. If the pilot clusters are too few to read results with confidence, we say the pilot only tests operations and extend it, rather than claim impact.
