# Task 5: win-back email, what changed and who signs off

Draft, 8 December 2026. Nothing has been sent. The email is `payla-winback-email.html`.

**Audience, from the source file:** customers with an approved credit line who "took one draw months ago, and have gone quiet". This is a different audience from the first-loan brief in Task 4.

## The message

- **Subject:** Your BillEase credit line is still open
- **Preheader:** See the full cost and due dates before you decide.
- **Body:** The line is open, there's nothing to do if you don't need it, and the full cost comes before any decision. It includes a cost example and a repayment reminder.
- **One call to action:** See my options and costs
- **No cashback or limit increase:** the angle is clarity about cost. That is a hypothesis; the data doesn't say why these customers went quiet.

## What is wrong with the original

**Fix first: these could mislead or harm a customer**

| Original line | Problem | What I did |
|---|---|---|
| "0% interest forever" | A credit price claim with no terms or support | Removed. Approved cost example instead |
| "no questions asked" | Implies guaranteed approval with no credit check | "Each loan is subject to approval" |
| "pay us back whenever you want" | Contradicts having due dates, and could lead people into late payment | Due dates and late-payment consequences stated |
| "ACTION REQUIRED" and "expires in 2 hours so act fast" | Looks like an account alert; nothing supports the deadline | Removed, no deadline |
| "your ₱50000 is waiting!!!" and "borrow up to ₱50000 right now" | Presents credit as the customer's own money, shows everyone the same limit, and pushes the maximum | No amount offered. Their limit is shown after login |
| `draw?mobile={{phone}}&id={{client_id}}&amt=50000` | Puts a phone number and customer ID in the link, where logs and forwarded emails can expose them, and presets the maximum loan | Link with no personal data and no preset amount, login required |
| No costs, lender details, privacy notice or unsubscribe link | The customer can't judge the cost, check the sender or opt out | All added, with placeholders for approved values |

**Fix next: these weaken the message**

| Original line | Problem | What I did |
|---|---|---|
| "easiest cash you will ever get" and "just treating yourself" | Makes debt sound casual | "Borrow only what you need and can repay on time" |
| "thousands of Filipinos are already enjoying their cash today" | Unsupported social pressure | Removed |
| "we have unlocked your credit line again" | Implies it was locked; the audience already has an approved line | "Your credit line is still open", checked at send time |
| "tap the button, or reply to this email, or call our hotline, or visit any partner store", plus "See all our other offers" | Five competing actions | One button; support and legal links in the footer |
| "Lorem ipsum dolor sit amet" | Placeholder text left in the preheader | Written preheader |
| Image-only button with `alt=""`, `http://` images, `#BBBBBB` 13px text on white | The action disappears when images are blocked, images load insecurely, and the text is hard to read | Text button, no images, dark 16px body text |

## Who must not receive it

Check these against live systems just before sending, not only when the list is built. If a status is missing or unknown, don't send.

- Delinquent or past due on any loan
- Opted out of marketing, or no valid email marketing consent
- In hardship or restructuring, or with an open complaint, dispute or collections case
- Fraud flag, blocked or closed account, or credit line no longer open
- Failing Credit Risk's current eligibility or affordability check
- Borrowed again since the list was built, or in the test's no-message group
- Email address that hard-bounced, or frequency cap reached

**Why it matters:** the log shows messages delivered to 1,425 customers now marked delinquent and 902 now marked opted out. The flags have no dates and the messages include servicing ones, so this doesn't prove a breach. It does mean the supplied flags aren't enough to build a live list. Source: `payla-data-check.md`.

## Sign-off before it ships

All items are **open**.

| Owner | What they confirm |
|---|---|
| Legal / Compliance | Final wording, the legal points below, `LEGAL_ENTITY_NAME`, `REGISTRATION_AND_LICENSE_NUMBERS`, `REGISTERED_ADDRESS`, `REQUIRED_REGULATORY_STATEMENT`, `TERMS_URL` |
| Credit Risk | Who is eligible, that "still open" is true for everyone on the list, the affordability rule, and the late-payment limit that stops the campaign |
| Product | The cost example matches a real current loan (`EXAMPLE_AMOUNT`, `EXAMPLE_PAYMENT_SCHEDULE`), the app shows full cost before acceptance, `APPROVED_LATE_PAYMENT_CONSEQUENCES`, and `APPROVED_APP_LINK` requires login and doesn't start a loan |
| Finance | The arithmetic in `EXAMPLE_NET_PROCEEDS`, `EXAMPLE_TOTAL_CHARGES`, `EXAMPLE_TOTAL_REPAYMENT` and `EXAMPLE_EIR_WITH_PERIOD` |
| Data Privacy Officer | Basis for using loan history to target marketing, email consent records, no personal data in links, `PRIVACY_NOTICE_URL` |
| Customer Support | `SUPPORT_CONTACT_AND_HOURS`, plus a script for cost and payment-difficulty questions |
| Brand | Tone, logo, color, and whether a Filipino or Taglish version is needed |
| CRM Operations | Exclusions run at send time, unsubscribe works, no unfilled placeholders, sender authentication, test sends on common phones and email apps |
| Lifecycle Lead (Haji) | Final go or no-go after everyone above approves |

## Legal points for Legal to confirm

These are questions, not legal conclusions. I couldn't look up the current texts in this step, so check the citations too.

1. **Cost disclosure (RA 3765, Truth in Lending Act):** what must a marketing email show, and what can wait until the app? Is the example enough?
2. **Consumer protection (RA 11765 and its rules):** do the wording, targeting and complaint contact meet the fair-treatment and disclosure rules?
3. **Lending advertisements (SEC Memorandum Circular 19, series of 2019):** which company name, license numbers and advisory text are required? Is it current, and does it cover email?
4. **Interest and fee caps (SEC and BSP rules):** does any current cap apply to the loan in the example?
5. **Privacy (RA 10173, Data Privacy Act):** does existing consent cover marketing based on loan history?

## How I would read the result

Randomly hold out some eligible customers and compare 30-day loans per customer assigned, using the loan ledger, not email clicks or `converted_7d`. Also watch late payments, opt-outs and complaints. Auditor to size the group before launch; a small one may only support a pilot.
