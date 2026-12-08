# PayLa cashback test: fixed measurement rules v1.1

v1.1 (2026-12-08) clarifies the engagement check only. Cohort, window, metrics, formula and winner test are the same as v1. It replaces the group message that said engagement should not affect the winner call.

Fixed on 2026-12-08, before any outcome by variant was calculated. Parts c and d both use these definitions. Any later change gets a new version and a stated reason. Counts come from the [data check](payla-data-check.md). These rules take the place of its provisional options.

## Primary rules

| Item | Rule |
|---|---|
| Campaign | `campaign_id = winback_nov`. Label A = PHP 300 cashback message, B = limit increase message, as described by Haji. The log holds no message text to confirm this. |
| Cleaning | Remove exact duplicate rows. Where a send ID has two client IDs, keep the one found in `users.csv`. |
| Cohort | Clients found in `users.csv` with a November 2026 `send_ts`. **A 1,290, B 1,354, control 882.** This drops one unmatched ID and one February 1 send per arm. |
| Denominator | Every client in the cohort, including failed deliveries and people with no loan. |
| Window | Per client: `send_ts <= availed_ts < send_ts + 168 hours`, timestamps as supplied. |
| Qualifying loan | Distinct `loan_id`, `principal > 0`, any of the three products. Loans dated before signup stay in. Do not use `converted_7d` or `channel_attributed`. |
| Primary metric | Clients with at least one qualifying loan / cohort clients |
| Secondary metric | Qualifying loans / cohort clients |
| Conversion uncertainty | Wilson 95% interval per arm, Newcombe 95% interval for A minus B, two-sided pooled two-proportion z-test |
| Loans and contribution uncertainty | Bootstrap of clients within each arm, 10,000 resamples, seed 20261208, percentile 95% interval |

## Contribution of A versus B

`PHP 350 x (loans_A / N_A - loans_B / N_B) x N_A - PHP 300 x borrowers_A`

- `N_A` = 1,290, `N_B` = 1,354. `borrowers_A` = all A cohort clients with a qualifying loan.
- Cashback is modeled once per borrower. There is no payout ledger, so this is not a verified cost.
- PHP 350 is already net of expected credit loss and is applied equally to both arms. If B's higher limit changes loan size or losses, B's margin needs its own figure.
- Message costs are excluded.

**Break-even.** Let `a`, `b` be conversion rates and `kA`, `kB` loans per borrower. A matches B when `a = 350 x kB x b / (350 x kA - 300)`.

- One loan per borrower: `a = 7b`. If B converts above 14.3% (1/7), A cannot break even.
- 1.2 loans per borrower in both arms: `a = 3.5b`. The result depends heavily on repeat loans inside the window, so report `kA` and `kB`.

## Sensitivity checks, all reported

1. **Engagement mix.** Results within each `engaged_recency` value, then both arms weighted to the pooled A+B mix. Recently engaged users are 69.6% of A, 46.5% of control and 22.3% of B. The field has no blanks and `users.csv` includes signups up to December 20, so the values were probably set after the November send and the campaign may have influenced them. But B sits far below control, which a limit increase message is unlikely to cause, so a different starting mix is the more likely reason. Neither is proven. Report raw and weighted results side by side and do not replace the raw result. If they point in opposite directions, report no reliable winner.
2. **Existing customers only.** `signup_date` and `approved_date` both before `send_ts`. About 23% of each arm has a signup date after the send, which is odd for a winback.
3. **Calendar-day window.** Loan date from the send date through send date + 7, because many loans are stamped 00:00.
4. **Loan type.** `cash_loan` and `wallet_loan` only, in case `bnpl_merchant` does not earn cashback.
5. **Delivered only.** `delivered = 1`.
6. **February sends.** Add back one client per arm, first as a non-borrower, then as a one-loan borrower.

## Control group

Report A versus control and B versus control with the same definitions, as context only. For B versus control there is no cashback term. Control anchors are all November 3 09:00, while A and B run November 3 to 5. Other campaigns reached 556 of 884 control clients (63%) in their windows, against 561 of 1,292 in A (43%) and 615 of 1,356 in B (45%).

## Reading the result

- Name a conversion winner only if the 95% interval for A minus B excludes zero and checks 1 to 5 keep the same direction. Otherwise report no reliable winner.
- Name a contribution winner by the same test on the contribution interval.
- Assignment is unverified, so call either result an observed difference and not a proven effect.
- A and B differ in both cashback and limit increase. The comparison ranks two packages and cannot isolate the effect of cashback.
