# PayLa cashback test data check and measurement plan

**Audit status: Usable with conditions for data profiling. Causal effectiveness and actual payout cost are unverified.** The source links user profiles to loans cleanly, but campaign records have conflicting recipient IDs, suspect timestamps, no assignment manifest and no message creative. There is a campaign-level control label with substantial exposure to other campaigns. No campaign outcomes were calculated.

## Source snapshot and reconciliation

Read-only files from `/Users/haji/Downloads/Payla`, checked on 2026-12-08 using Python 3.13.18 and SQLite in memory. [Audit script v1](payla-data-check.py) prints aggregate checks, source SHA-256 hashes and the independent SQL. Reproduce with `python3 payla-data-check.py /Users/haji/Downloads/Payla`. Programmatic lookups and SQL agree on 12,000 retained users, 9,998 matched loans, 16,254 rows after a user-left join, zero orphan loans, distinct arm sizes and zero cross-labeled A/B users.

| Source | Raw rows | Grain and key checks | Blank fields |
|---|---:|---|---|
| `users.csv` | 12,000 | One row per `client_id`. Zero duplicate rows or keys. | `approved_date` 1,708, `first_availment_date` 5,592, `region` 234 |
| `transactions.csv` | 9,998 | One row per `loan_id`. Zero duplicate rows or loan IDs. 11 rows in excess of unique client/timestamp/product triples, which may be separate loans. | Zero |
| `comms_log.csv` | 123,954 | 498 exact duplicate rows, 123,456 rows after exact deduplication, 123,394 unique `send_id` values. 62 send IDs still have conflicting rows. | `variant` 120,412, `opened` 75,429, `clicked` 71,988 on raw rows |
| `campaign_costs.csv` | 5 | Channel cost schedule only. Fields are `channel` and `cost_per_send_php`. | No payout or user-level fields |

Source columns:

- Users — `client_id, signup_date, approved_date, first_availment_date, acquisition_channel, product_first, region, device_os, credit_limit, segment_current, engaged_recency, is_delinquent, opted_out, uninstalled`.
- Transactions — `loan_id, client_id, product, principal, availed_ts, due_date, repaid_on_time, channel_attributed`.
- Comms — `send_id, client_id, channel, program, campaign_id, variant, send_ts, delivered, opened, clicked, converted_7d`.

Join users to loans on `client_id` (one-to-many). All 9,998 loans match 5,744 profiles. The remaining 6,256 profiles have zero transaction rows. A left join preserves those profiles. Comms to users is many-to-one, with 60 comms clients/rows unmatched after exact deduplication, including three campaign rows. Aggregate transactions to customer before bringing in other comms records to avoid multiplying loans.

| Field | Earliest | Latest |
|---|---|---|
| `signup_date` | 2026-06-01 00:52 | 2026-12-20 23:58 |
| `approved_date` | 2026-06-01 00:52 | 2026-12-23 22:01 |
| `first_availment_date` | 2026-06-03 17:45 | 2027-02-05 16:26 |
| `availed_ts` | 2026-01-01 00:00 | 2027-01-03 00:00 |
| `due_date` | 2026-09-16 00:00 | 2027-03-06 00:00 |
| `send_ts`, all campaigns | 2026-09-01 01:00 | 2027-02-01 00:00 |

All date-time strings lack a zone or offset. There are 2,883 midnight loan timestamps across the full export, so confirm timestamp precision, timezone and any date-only/default records. Source records extend beyond the audit date and there is no source watermark. Treat calendar comparisons below as checks on the supplied timestamps.

## Assignment, overlap and follow-up

All labeled arms appear in `program=winback`, `campaign_id=winback_nov`. Use that as the candidate campaign. The log carries labels for A, B and `control`, with `channel=none` on all control rows. Creative and assignment rules are absent, so Campaign Ops needs to confirm the campaign ID, which message each label received, eligibility, randomization, target allocation and scheduled assignment anchors. The control `delivered` flag is set on 873 of 884 rows despite the channel being `none`, so the flag alone cannot establish receipt.

| Check | A | B | Control |
|---|---:|---:|---:|
| Raw campaign rows | 1,297 | 1,358 | 887 |
| Distinct labeled clients after exact-row deduplication | 1,292 | 1,356 | 884 |
| Profile-linked clients | 1,291 | 1,355 | 883 |
| Profile-linked November anchors | 1,290 | 1,354 | 882 |
| Failed delivery flag after exact deduplication | 15 | 21 | 11 |
| Other delivered campaign within 7 days of logged anchor | 561 | 615 | 556 |

After exact deduplication, each client has one row in this campaign. No client appears in more than one label, including zero with delivered A and B records. Three send IDs each map to two client IDs that differ only in `client_id`, with one profile match and one orphan per ID, one conflict per arm. The profile matches are plausible recipients pending reconciliation with the original send or assignment file. Other-campaign overlap counts use deduplicated delivered records on real channels and the provisional interval `[send_ts, send_ts + 7 days)`. They remain provisional where other sends have conflicting IDs. Every profile-linked campaign client has a delivered message from another campaign somewhere in the full log. The control can represent withholding this campaign once confirmed, under the other communications present in the test environment.

November A/B anchors span November 3 00:00 through November 5 23:00. November control anchors all use November 3 09:00. The November windows therefore end by November 12 23:00, inside the observed transaction span, which has records on all 30 November dates. One profile-linked anchor per arm, three total, is February 1 00:00 and its window extends beyond the latest recorded availment of January 3. A maximum transaction date measures the last observed event, and Data must confirm the coverage watermark before certifying any window. The timestamp outliers, control timing difference and possible rounding affect eligibility and attribution. Keep them visible and use a verified cohort/anchor rule before scoring.

## Balance diagnostics

Percentages use profile-linked labels across all dates (A 1,291, B 1,355, control 883). Time-ordered signals use the logged anchor as the reference. The raw shares are approximately 36.6% A, 38.4% B and 25.0% control across distinct labeled clients. An allocation check requires the intended split and any randomization strata.

| Attribute | A | B | Control |
|---|---:|---:|---:|
| Signup before anchor | 1,001 (77.5%) | 1,041 (76.8%) | 673 (76.2%) |
| Approval before anchor | 993 (76.9%) | 1,035 (76.4%) | 668 (75.7%) |
| At least one transaction timestamp before anchor | 439 (34.0%) | 457 (33.7%) | 271 (30.7%) |
| Profile first availment before anchor | 928 (71.9%) | 970 (71.6%) | 633 (71.7%) |
| Customer-level disagreement between prior borrowing signals | 771 | 769 | 530 |
| NCR region | 541 (41.9%) | 612 (45.2%) | 340 (38.5%) |
| Android | 865 (67.0%) | 946 (69.8%) | 637 (72.1%) |
| Recorded as recently engaged | 899 (69.6%) | 302 (22.3%) | 411 (46.5%) |

The recorded recent-engagement gap is 47.4 percentage points (standardized difference 1.08). Engagement recency, credit limit, current segment and flags lack as-of timestamps, so establish whether they precede assignment before using them to assess randomization or adjust estimates. Full category counts are available in the audit script output. Loan history and profile history disagree materially. Across the full dataset, 1,740 loans precede the linked signup timestamp. As a sensitivity check on history only, requiring positive principal and transaction timestamps at or after signup reduces prior counts to 264 A, 299 B and 179 control. Confirm whether signup is a migration or registration date and whether history is complete before imposing a rule.

## Proposed measurement after agreement

1. Confirm assignment and creative with Campaign Ops, the timestamp basis and extraction coverage with Data, and funded loan eligibility, reversals and payout ledger availability with Finance. Reconcile conflicts and all late/unmatched candidates with the source manifest. Take an assignment-based user denominator with failed deliveries retained if a complete manifest supports it. Use actual send timestamps for offer-eligible exposures and a pre-specified comparable planned-send anchor for undelivered/control clients if needed. Show assignment-based and delivered-only diagnostics, and report cohort losses explicitly. If manifest or randomization remains unverified, describe the comparison as observational.
2. Candidate event is a funded/availed loan at `availed_ts` with positive `principal` and a distinct `loan_id` in the half-open 168-hour window from the agreed anchor. Confirm whether `bnpl_merchant`, `cash_loan` and `wallet_loan` all qualify. There are 30 nonpositive rows in the full extract and no disbursement status, cancellation, reversal, or loan lifecycle status fields. `repaid_on_time` describes repayment and `channel_attributed` is an attribution label. Reconcile exact-boundary events and test day-level sensitivity if event precision is date-only. Avoid using `converted_7d` from the comms log to define outcomes.
3. Compute unique qualifying borrowers and distinct qualifying loans per assigned customer, including zero-event users. Compare A minus B in percentage points and loans per customer, with per-arm numerators and denominators and 95% intervals, such as user-level bootstrap within arm or assignment strata for loan counts and contribution. Reproduce core totals independently in SQL and Python. Assess baseline balance with verified pre-assignment covariates and report sensitivity to cohort restrictions, timing and other campaign overlap. Retain post-assignment co-exposures in the primary assigned comparison.
4. Model A-minus-B contribution per assigned customer as PHP 350 × (A loans per assigned user − B loans per assigned user) − PHP 300 × (cashback-eligible A borrowers ÷ assigned A users), before differences in messaging costs. PHP 300 is modeled once per qualifying A recipient under the supplied offer terms. For the observed A cohort, multiply this per-user difference by A's denominator. There is no cashback ledger in these files. A verified payout amount requires ledger reconciliation. A versus B answers the relative performance of the two message packages. A verified campaign holdout would separately support incremental impact versus withholding this campaign with other communications present, subject to matching timing and assignment assumptions.
