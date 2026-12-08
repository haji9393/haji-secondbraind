# BillEase PayLa data check

**Usable with conditions** for the synthetic assignment. Use the loan ledger for outcomes and keep send-level attribution diagnostic. The file set supports a provisional campaign comparison. The assignment manifest, as-of customer eligibility, ledger coverage watermark, and historical consent are unavailable.

- **Winback.** No client is labeled in multiple arms. However, 556 of 883 control clients also had a different campaign logged as delivered within seven days, and one anchor per arm is in February, after the ledger ends. Treat the control as a potential campaign holdout and validate the assignment and window before reading lift.
- **Channel and device comparisons.** The frontend 7-day flag disagrees with the ledger check on 16,998 of 123,392 rows (13.8%). Push and in-app opens are entirely blank, and over 93% of clicks are blank on each. Comparisons based on those tracking fields or same-window loans alone cannot establish which channel or device merits more budget.
- **December.** Manila calendar counts are 2,694 loans in November and 3,828 in December, versus 2,704 and 3,870 in UTC. The extract contains future-dated rows relative to December 8. The month-to-month rise describes this file, and incremental promo impact remains unverified.
- **Eligibility.** The log shows delivered real-channel rows for 1,425 customers currently marked delinquent, 902 currently opted out, and 1,560 currently uninstalled. Campaign Ops needs timestamped eligibility and consent records to establish who was eligible at send.

## File inventory and provenance

Read-only source folder `/Users/haji/Downloads/Payla`, assignment and data dictionary in #1278. The checks ran on the supplied synthetic extract using Python and an independent in-memory SQLite query. SHA-256 values pin the source versions. The gzip file is canonical as specified in #1278. Its decompressed bytes exactly equal the uncompressed copy.

| File | Bytes | Role | SHA-256 |
| --- | --- | --- | --- |
| .DS_Store | 6,148 | macOS metadata | `2da6131c3aa1d62c28c4b0145f413cc0f73d55811483d2d9e1fb720b83953d81` |
| bad_email_example.html | 1,809 | Task 5 source, copied byte-for-byte to team folder | `fdfa1c71e3f091544172339c32546fb7025711f0408df1e45389d04ad65fa17c` |
| campaign_costs.csv | 78 | Assignment input | `aac264848ecd6a45252facb2c7f6ca3e2ae82956cf83a0ad710299d031ba247b` |
| channel_cost_revenue.csv | 711 | derived channel summary, outside the assignment inputs | `1667697c5c11e4b450c6662a2c30b7c8a7119c35dad9a5ace602401342bb882a` |
| comms_log.csv | 9,715,707 | uncompressed duplicate of canonical gzip | `fb571560d13a05d7d3b3cbc3f1c4fab6ecaef029dc6b11adc83109e51d66fcaa` |
| comms_log.csv.gz | 1,556,651 | Assignment input | `ba5360c5ce883a3a8ab403f13437a8203a2368084653ff9cd7415d506717b6db` |
| transactions.csv | 897,831 | Assignment input | `f7f4bc6b4f5bbe6c88a90fba5df385f913755d0892b27806f31051c822332d0e` |
| users.csv | 1,524,255 | Assignment input | `5b59a2a58e29e2394b31def8ba6431c8304bdc6379584058eca1dd1568143cc7` |

## Dictionary, keys and joins

All four CSV headers match #1278 exactly, in order. There are 12,000 user records, 123,954 comms records and 9,998 loan records, matching the exact or approximate counts in the dictionary. The cost file contains five rows.

| Source | Key | Raw rows | Distinct full rows | Distinct keys | Duplicated keys on raw rows | Blank keys |
| --- | --- | --- | --- | --- | --- | --- |
| users.csv | client_id | 12,000 | 12,000 | 12,000 | 0 | 0 |
| comms_log.csv.gz | send_id | 123,954 | 123,456 | 123,394 | 559 | 0 |
| transactions.csv | loan_id | 9,998 | 9,998 | 9,998 | 0 | 0 |
| campaign_costs.csv | channel | 5 | 5 | 5 | 0 | 0 |

- `users.csv` (14 fields) has blank fields as follows. approved_date = 1,708, first_availment_date = 5,592, region = 234.
- `comms_log.csv.gz` (11 fields) has blank fields as follows. variant = 120,412, opened = 75,429, clicked = 71,988.
- `transactions.csv` (8 fields) has blank fields as follows. none.
- `campaign_costs.csv` (2 fields) has blank fields as follows. none.

Exact comms deduplication removes 498 rows and leaves 62 conflicting send IDs. The reporting view keeps the sole profile-matched row when one exists and excludes all rows for unresolved IDs. Data and Campaign Ops can check the original send log for the true recipients.

| Rows per conflicting ID | Rows linked to a profile | Fields that differ | IDs |
| --- | --- | --- | --- |
| 2 | 1 | client_id | 60 |
| 2 | 2 | send_ts | 2 |

Rerun spend using one row per verified send ID. The two unresolved time conflicts both have a linked customer on each row. Excluding them avoids an arbitrary anchor for the conversion window. The only comms channel absent from the five-row cost schedule is `none`, the holdout marker.

| Fact to users | Before join | Left join rows | Inner join rows | Orphan rows | Orphan clients | Matched clients |
| --- | --- | --- | --- | --- | --- | --- |
| Raw comms | 123,954 | 123,954 | 123,894 | 60 | 60 | 12,000 |
| Exact-deduped comms | 123,456 | 123,456 | 123,396 | 60 | 60 | 12,000 |
| Reporting comms | 123,392 | 123,392 | 123,392 | 0 | 0 | 12,000 |
| Loans | 9,998 | 9,998 | 9,998 | 0 | 0 | 5,744 |

Users left-joined to loans produce 16,254 rows. There are 6,256 profiles without a loan record. Aggregate loans to the desired grain before joining to comms. A direct comms-to-loan join can multiply the records on both sides.

## Calendar, date ranges and coverage

| Field | Populated | First UTC | Last UTC | First Manila | Last Manila | Day shifts | Month shifts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| signup_date | 12,000 | 2026-06-01 00:52:00 | 2026-12-20 23:58:00 | 2026-06-01 08:52:00 | 2026-12-21 07:58:00 | 4,053 | 123 |
| approved_date | 10,292 | 2026-06-01 00:52:00 | 2026-12-23 22:01:00 | 2026-06-01 08:52:00 | 2026-12-24 06:01:00 | 3,476 | 92 |
| first_availment_date | 6,408 | 2026-06-03 17:45:00 | 2027-02-05 16:26:00 | 2026-06-04 01:45:00 | 2027-02-06 00:26:00 | 2,138 | 61 |
| send_ts | 123,954 | 2026-09-01 01:00:00 | 2027-02-01 00:00:00 | 2026-09-01 09:00:00 | 2027-02-01 08:00:00 | 40,932 | 931 |
| availed_ts | 9,998 | 2026-01-01 00:00:00 | 2027-01-03 00:00:00 | 2026-01-01 08:00:00 | 2027-01-03 08:00:00 | 2,484 | 121 |
| due_date | 9,998 | 2026-09-16 00:00:00 | 2027-03-06 00:00:00 | 2026-09-16 08:00:00 | 2027-03-06 08:00:00 | 2,489 | 98 |

The dictionary declares UTC. Source values carry no offsets. Convert to Asia/Manila for calendar reporting and use elapsed UTC time for the 168-hour loan match. Date shifts include month shifts. The audit uses the full extract, which includes future-dated rows relative to the December 8 session context. Any as-of decision needs an explicit cutoff and Data confirmation of extract completeness.

| Month | Raw comms UTC | Raw comms Manila | Reporting comms UTC | Reporting comms Manila | Loans UTC | Loans Manila |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-01 | 0 | 0 | 0 | 0 | 20 | 20 |
| 2026-09 | 8,388 | 8,214 | 8,351 | 8,178 | 1,051 | 1,040 |
| 2026-10 | 25,936 | 25,725 | 25,798 | 25,586 | 2,013 | 2,008 |
| 2026-11 | 36,233 | 36,246 | 36,089 | 36,102 | 2,704 | 2,694 |
| 2026-12 | 53,277 | 53,649 | 53,036 | 53,408 | 3,870 | 3,828 |
| 2027-01 | 0 | 0 | 0 | 0 | 340 | 408 |
| 2027-02 | 120 | 120 | 118 | 118 | 0 | 0 |

2,883 loan rows are timestamped at midnight UTC, 1,740 predate their customer profile signup, and 11 are in excess of unique client/timestamp/product triples despite unique loan IDs. Confirm timestamp precision and coverage before using time ordering as an eligibility rule. The ledger contains 30 nonpositive-principal rows. The primary reconciliation uses positive principal and the sensitivity keeps all loan IDs.

## Open and click tracking coverage

Counts use the provisional reporting view, all logged delivery statuses and UTC send month. Device is the value on the linked profile. Each blank is missing instrumentation or an unrecorded value. Explicit zeros are observed zeros. `none` is a holdout marker.

| channel | Rows | Opened blank | Clicked blank |
| --- | --- | --- | --- |
| email | 32,890 | 0 (0.0%) | 0 (0.0%) |
| inapp | 17,164 | 17,164 (100.0%) | 16,090 (93.7%) |
| none | 883 | 883 (100.0%) | 883 (100.0%) |
| push | 40,667 | 40,667 (100.0%) | 38,314 (94.2%) |
| sms | 16,381 | 16,381 (100.0%) | 16,381 (100.0%) |
| viber | 15,407 | 0 (0.0%) | 0 (0.0%) |

| device | Rows | Opened blank | Clicked blank |
| --- | --- | --- | --- |
| Android | 85,761 | 52,094 (60.7%) | 49,672 (57.9%) |
| iOS | 37,631 | 23,001 (61.1%) | 21,996 (58.5%) |

| month | Rows | Opened blank | Clicked blank |
| --- | --- | --- | --- |
| 2026-09 | 8,351 | 5,057 (60.6%) | 4,846 (58.0%) |
| 2026-10 | 25,798 | 15,607 (60.5%) | 14,855 (57.6%) |
| 2026-11 | 36,089 | 22,137 (61.3%) | 21,101 (58.5%) |
| 2026-12 | 53,036 | 32,214 (60.7%) | 30,788 (58.1%) |
| 2027-02 | 118 | 80 (67.8%) | 78 (66.1%) |

<details><summary>Tracking by channel, device and UTC send month</summary>

| Channel | Device | UTC month | Rows | Opened blank | Clicked blank |
| --- | --- | --- | --- | --- | --- |
| email | Android | 2026-09 | 1,586 | 0 (0.0%) | 0 (0.0%) |
| email | Android | 2026-10 | 4,913 | 0 (0.0%) | 0 (0.0%) |
| email | Android | 2026-11 | 6,294 | 0 (0.0%) | 0 (0.0%) |
| email | Android | 2026-12 | 10,075 | 0 (0.0%) | 0 (0.0%) |
| email | Android | 2027-02 | 21 | 0 (0.0%) | 0 (0.0%) |
| email | iOS | 2026-09 | 645 | 0 (0.0%) | 0 (0.0%) |
| email | iOS | 2026-10 | 2,084 | 0 (0.0%) | 0 (0.0%) |
| email | iOS | 2026-11 | 2,952 | 0 (0.0%) | 0 (0.0%) |
| email | iOS | 2026-12 | 4,313 | 0 (0.0%) | 0 (0.0%) |
| email | iOS | 2027-02 | 7 | 0 (0.0%) | 0 (0.0%) |
| inapp | Android | 2026-09 | 819 | 819 (100.0%) | 771 (94.1%) |
| inapp | Android | 2026-10 | 2,548 | 2,548 (100.0%) | 2,387 (93.7%) |
| inapp | Android | 2026-11 | 3,233 | 3,233 (100.0%) | 3,013 (93.2%) |
| inapp | Android | 2026-12 | 5,251 | 5,251 (100.0%) | 4,926 (93.8%) |
| inapp | Android | 2027-02 | 16 | 16 (100.0%) | 15 (93.8%) |
| inapp | iOS | 2026-09 | 344 | 344 (100.0%) | 324 (94.2%) |
| inapp | iOS | 2026-10 | 1,152 | 1,152 (100.0%) | 1,088 (94.4%) |
| inapp | iOS | 2026-11 | 1,459 | 1,459 (100.0%) | 1,364 (93.5%) |
| inapp | iOS | 2026-12 | 2,339 | 2,339 (100.0%) | 2,199 (94.0%) |
| inapp | iOS | 2027-02 | 3 | 3 (100.0%) | 3 (100.0%) |
| none | Android | 2026-11 | 636 | 636 (100.0%) | 636 (100.0%) |
| none | Android | 2027-02 | 1 | 1 (100.0%) | 1 (100.0%) |
| none | iOS | 2026-11 | 246 | 246 (100.0%) | 246 (100.0%) |
| push | Android | 2026-09 | 1,958 | 1,958 (100.0%) | 1,853 (94.6%) |
| push | Android | 2026-10 | 6,055 | 6,055 (100.0%) | 5,690 (94.0%) |
| push | Android | 2026-11 | 8,123 | 8,123 (100.0%) | 7,591 (93.5%) |
| push | Android | 2026-12 | 12,070 | 12,070 (100.0%) | 11,405 (94.5%) |
| push | Android | 2027-02 | 30 | 30 (100.0%) | 30 (100.0%) |
| push | iOS | 2026-09 | 847 | 847 (100.0%) | 809 (95.5%) |
| push | iOS | 2026-10 | 2,551 | 2,551 (100.0%) | 2,389 (93.6%) |
| push | iOS | 2026-11 | 3,592 | 3,592 (100.0%) | 3,403 (94.7%) |
| push | iOS | 2026-12 | 5,433 | 5,433 (100.0%) | 5,137 (94.6%) |
| push | iOS | 2027-02 | 8 | 8 (100.0%) | 7 (87.5%) |
| sms | Android | 2026-09 | 774 | 774 (100.0%) | 774 (100.0%) |
| sms | Android | 2026-10 | 2,296 | 2,296 (100.0%) | 2,296 (100.0%) |
| sms | Android | 2026-11 | 3,396 | 3,396 (100.0%) | 3,396 (100.0%) |
| sms | Android | 2026-12 | 4,871 | 4,871 (100.0%) | 4,871 (100.0%) |
| sms | Android | 2027-02 | 17 | 17 (100.0%) | 17 (100.0%) |
| sms | iOS | 2026-09 | 315 | 315 (100.0%) | 315 (100.0%) |
| sms | iOS | 2026-10 | 1,005 | 1,005 (100.0%) | 1,005 (100.0%) |
| sms | iOS | 2026-11 | 1,452 | 1,452 (100.0%) | 1,452 (100.0%) |
| sms | iOS | 2026-12 | 2,250 | 2,250 (100.0%) | 2,250 (100.0%) |
| sms | iOS | 2027-02 | 5 | 5 (100.0%) | 5 (100.0%) |
| viber | Android | 2026-09 | 743 | 0 (0.0%) | 0 (0.0%) |
| viber | Android | 2026-10 | 2,242 | 0 (0.0%) | 0 (0.0%) |
| viber | Android | 2026-11 | 3,277 | 0 (0.0%) | 0 (0.0%) |
| viber | Android | 2026-12 | 4,509 | 0 (0.0%) | 0 (0.0%) |
| viber | Android | 2027-02 | 7 | 0 (0.0%) | 0 (0.0%) |
| viber | iOS | 2026-09 | 320 | 0 (0.0%) | 0 (0.0%) |
| viber | iOS | 2026-10 | 952 | 0 (0.0%) | 0 (0.0%) |
| viber | iOS | 2026-11 | 1,429 | 0 (0.0%) | 0 (0.0%) |
| viber | iOS | 2026-12 | 1,925 | 0 (0.0%) | 0 (0.0%) |
| viber | iOS | 2027-02 | 3 | 0 (0.0%) | 0 (0.0%) |

</details>

## Winback group and current profile flags

| View | Label | Rows | Clients | Unmatched clients | Clients in multiple labels across all arms |
| --- | --- | --- | --- | --- | --- |
| Raw log | A | 1,297 | 1,292 | 1 | 0 |
| Raw log | B | 1,358 | 1,356 | 1 | 0 |
| Raw log | control | 887 | 884 | 1 | 0 |
| Exact-deduped log | A | 1,292 | 1,292 | 1 | 0 |
| Exact-deduped log | B | 1,356 | 1,356 | 1 | 0 |
| Exact-deduped log | control | 884 | 884 | 1 | 0 |
| Reporting view | A | 1,291 | 1,291 | 0 | 0 |
| Reporting view | B | 1,355 | 1,355 | 0 | 0 |
| Reporting view | control | 883 | 883 | 0 | 0 |

The only labeled campaign is `winback_nov`. All control rows carry `channel=none`; 872 nevertheless have `delivered=1`. Treat these as enrollment records. The February anchors (A = 1, control = 1, B = 1) have no mature follow-up in this ledger. The multi-label check establishes what is recorded in the file. Assignment, actual exposure, and allocation integrity require Campaign Ops evidence.

Other campaigns have a delivered real-channel row within 168 hours of the logged anchor for control = 556, A = 561, B = 615 distinct labeled users in the reporting view. The control comparison can at most describe withholding this campaign amid other communications, subject to verifying assignment and timing.

A real-channel row is a logged send attempt. A row with `delivered=1` is logged as delivered. Each flag cell shows flagged rows / distinct flagged customers. Flags overlap and are taken from the current user snapshot, which has no as-of timestamp. These counts cannot establish a consent breach or eligibility at send. An uninstall flag alone does not establish that an email or SMS was ineligible.

| Program | Status | Matched rows | Matched clients | Delinquent | Opted out | Uninstalled |
| --- | --- | --- | --- | --- | --- | --- |
| All programs | Attempted | 122,509 | 12,000 | 14,821 / 1,425 | 28,031 / 902 | 35,565 / 1,560 |
| All programs | Delivered | 120,641 | 11,990 | 14,606 / 1,425 | 27,559 / 902 | 35,019 / 1,560 |
| activation | Attempted | 29,770 | 10,292 | 3,602 / 1,225 | 7,228 / 801 | 9,036 / 1,375 |
| activation | Delivered | 29,301 | 10,231 | 3,555 / 1,216 | 7,109 / 800 | 8,895 / 1,372 |
| first_avail_nudge | Attempted | 11,031 | 3,884 | 1,389 / 472 | 2,528 / 281 | 3,284 / 514 |
| first_avail_nudge | Delivered | 10,850 | 3,863 | 1,369 / 471 | 2,487 / 280 | 3,232 / 512 |
| promo | Attempted | 34,963 | 12,000 | 4,183 / 1,425 | 8,136 / 902 | 10,363 / 1,560 |
| promo | Delivered | 34,427 | 11,945 | 4,116 / 1,419 | 7,990 / 902 | 10,198 / 1,558 |
| repayment_reminder | Attempted | 28,705 | 6,408 | 3,459 / 753 | 5,531 / 520 | 7,184 / 861 |
| repayment_reminder | Delivered | 28,282 | 6,407 | 3,403 / 753 | 5,436 / 520 | 7,078 / 861 |
| upsell_limit | Attempted | 15,394 | 6,408 | 1,885 / 753 | 4,389 / 520 | 5,357 / 861 |
| upsell_limit | Delivered | 15,171 | 6,354 | 1,862 / 747 | 4,320 / 517 | 5,277 / 856 |
| winback | Attempted | 2,646 | 2,646 | 303 / 303 | 219 / 219 | 341 / 341 |
| winback | Delivered | 2,610 | 2,610 | 301 / 301 | 217 / 217 | 339 / 339 |

For a live send, use current campaign-time Risk eligibility and channel-level consent. Validate app availability for app channels and keep service-message policy separate from marketing policy.

## Frontend versus ledger in the same 168-hour window

The unit is one resolved send or holdout marker, regardless of logged delivery. The ledger bit is 1 when the same client has at least one positive-principal loan with `send_ts <= availed_ts < send_ts + 168 hours`. This uses any ledger product and ignores last-touch attribution. A loan may match several rows, so these rates cannot be summed into attributed or incremental loans. Flag only means frontend 1 / ledger 0. Ledger only means frontend 0 / ledger 1. Rows with both 0 agree. `(blank)` variant means an unlabeled row.

| Rows | Frontend 1 | Ledger 1 | Both 1 | Flag only | Ledger only | Both 0 | Mismatch |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 123,392 | 9,237 | 23,173 | 7,706 | 1,531 | 15,467 | 98,688 | 16,998 (13.8%) |

| channel | Rows | Frontend 1 | Ledger 1 | Both 1 | Flag only | Ledger only | Both 0 | Mismatch |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| email | 32,890 | 1,499 | 5,429 | 1,244 | 255 | 4,185 | 27,206 | 4,440 (13.5%) |
| inapp | 17,164 | 1,300 | 3,162 | 1,095 | 205 | 2,067 | 13,797 | 2,272 (13.2%) |
| none | 883 | 57 | 126 | 46 | 11 | 80 | 746 | 91 (10.3%) |
| push | 40,667 | 3,280 | 7,788 | 2,754 | 526 | 5,034 | 32,353 | 5,560 (13.7%) |
| sms | 16,381 | 1,930 | 3,949 | 1,616 | 314 | 2,333 | 12,118 | 2,647 (16.2%) |
| viber | 15,407 | 1,171 | 2,719 | 951 | 220 | 1,768 | 12,468 | 1,988 (12.9%) |

| program | Rows | Frontend 1 | Ledger 1 | Both 1 | Flag only | Ledger only | Both 0 | Mismatch |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| activation | 29,770 | 1,843 | 5,352 | 1,532 | 311 | 3,820 | 24,107 | 4,131 (13.9%) |
| first_avail_nudge | 11,031 | 932 | 1,850 | 789 | 143 | 1,061 | 9,038 | 1,204 (10.9%) |
| promo | 34,963 | 1,907 | 5,359 | 1,573 | 334 | 3,786 | 29,270 | 4,120 (11.8%) |
| repayment_reminder | 28,705 | 3,405 | 7,181 | 2,867 | 538 | 4,314 | 20,986 | 4,852 (16.9%) |
| upsell_limit | 15,394 | 848 | 2,989 | 707 | 141 | 2,282 | 12,264 | 2,423 (15.7%) |
| winback | 3,529 | 302 | 442 | 238 | 64 | 204 | 3,023 | 268 (7.6%) |

| variant | Rows | Frontend 1 | Ledger 1 | Both 1 | Flag only | Ledger only | Both 0 | Mismatch |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| (blank) | 119,863 | 8,935 | 22,731 | 7,468 | 1,467 | 15,263 | 95,665 | 16,730 (14.0%) |
| A | 1,291 | 133 | 181 | 107 | 26 | 74 | 1,084 | 100 (7.7%) |
| B | 1,355 | 112 | 135 | 85 | 27 | 50 | 1,193 | 77 (5.7%) |
| control | 883 | 57 | 126 | 46 | 11 | 80 | 746 | 91 (10.3%) |

<details><summary>Reconciliation by channel, program and variant together</summary>

| channel | program | variant | Rows | Frontend 1 | Ledger 1 | Both 1 | Flag only | Ledger only | Both 0 | Mismatch |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| email | activation | (blank) | 8,803 | 378 | 1,456 | 309 | 69 | 1,147 | 7,278 | 1,216 (13.8%) |
| email | first_avail_nudge | (blank) | 2,643 | 117 | 348 | 96 | 21 | 252 | 2,274 | 273 (10.3%) |
| email | promo | (blank) | 12,070 | 492 | 1,768 | 411 | 81 | 1,357 | 10,221 | 1,438 (11.9%) |
| email | repayment_reminder | (blank) | 4,239 | 266 | 914 | 227 | 39 | 687 | 3,286 | 726 (17.1%) |
| email | upsell_limit | (blank) | 4,618 | 199 | 886 | 165 | 34 | 721 | 3,698 | 755 (16.3%) |
| email | winback | A | 253 | 24 | 33 | 21 | 3 | 12 | 217 | 15 (5.9%) |
| email | winback | B | 264 | 23 | 24 | 15 | 8 | 9 | 232 | 17 (6.4%) |
| inapp | activation | (blank) | 5,924 | 491 | 1,161 | 411 | 80 | 750 | 4,683 | 830 (14.0%) |
| inapp | first_avail_nudge | (blank) | 2,829 | 284 | 523 | 244 | 40 | 279 | 2,266 | 319 (11.3%) |
| inapp | promo | (blank) | 5,309 | 329 | 829 | 278 | 51 | 551 | 4,429 | 602 (11.3%) |
| inapp | upsell_limit | (blank) | 3,102 | 196 | 649 | 162 | 34 | 487 | 2,419 | 521 (16.8%) |
| none | winback | control | 883 | 57 | 126 | 46 | 11 | 80 | 746 | 91 (10.3%) |
| push | activation | (blank) | 12,164 | 885 | 2,298 | 742 | 143 | 1,556 | 9,723 | 1,699 (14.0%) |
| push | first_avail_nudge | (blank) | 3,990 | 403 | 735 | 352 | 51 | 383 | 3,204 | 434 (10.9%) |
| push | promo | (blank) | 10,538 | 607 | 1,656 | 486 | 121 | 1,170 | 8,761 | 1,291 (12.3%) |
| push | repayment_reminder | (blank) | 8,437 | 1,018 | 2,101 | 866 | 152 | 1,235 | 6,184 | 1,387 (16.4%) |
| push | upsell_limit | (blank) | 4,594 | 284 | 888 | 241 | 43 | 647 | 3,663 | 690 (15.0%) |
| push | winback | A | 466 | 46 | 67 | 40 | 6 | 27 | 393 | 33 (7.1%) |
| push | winback | B | 478 | 37 | 43 | 27 | 10 | 16 | 425 | 26 (5.4%) |
| sms | activation | (blank) | 2,879 | 89 | 437 | 70 | 19 | 367 | 2,423 | 386 (13.4%) |
| sms | repayment_reminder | (blank) | 13,140 | 1,806 | 3,462 | 1,520 | 286 | 1,942 | 9,392 | 2,228 (17.0%) |
| sms | winback | A | 177 | 21 | 27 | 14 | 7 | 13 | 143 | 20 (11.3%) |
| sms | winback | B | 185 | 14 | 23 | 12 | 2 | 11 | 160 | 13 (7.0%) |
| viber | first_avail_nudge | (blank) | 1,569 | 128 | 244 | 97 | 31 | 147 | 1,294 | 178 (11.3%) |
| viber | promo | (blank) | 7,046 | 479 | 1,106 | 398 | 81 | 708 | 5,859 | 789 (11.2%) |
| viber | repayment_reminder | (blank) | 2,889 | 315 | 704 | 254 | 61 | 450 | 2,124 | 511 (17.7%) |
| viber | upsell_limit | (blank) | 3,080 | 169 | 566 | 139 | 30 | 427 | 2,484 | 457 (14.8%) |
| viber | winback | A | 395 | 42 | 54 | 32 | 10 | 22 | 331 | 32 (8.1%) |
| viber | winback | B | 428 | 38 | 45 | 31 | 7 | 14 | 376 | 21 (4.9%) |

</details>

Sensitivity counts use the same grain. The latest recorded availment is only a proxy for coverage. Restricting to windows that end by that timestamp highlights right-censoring risk without verifying extract completeness.

| Scope | Rows | Frontend 1 | Ledger 1 | Both 1 | Flag only | Ledger only | Both 0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Raw log | 123,954 | 9,270 | 23,251 | 7,731 | 1,539 | 15,520 | 99,164 |
| Exact-deduped log | 123,456 | 9,243 | 23,174 | 7,707 | 1,536 | 15,467 | 98,746 |
| Reporting, all principal values | 123,392 | 9,237 | 23,228 | 7,729 | 1,508 | 15,499 | 98,656 |
| Reporting, include exact +168-hour boundary | 123,392 | 9,237 | 23,223 | 7,707 | 1,530 | 15,516 | 98,639 |
| Reporting, window ends by last ledger event | 110,001 | 8,325 | 19,458 | 6,921 | 1,404 | 12,537 | 89,139 |

Python sorted timestamp lookups and SQLite correlated `EXISTS` agreed on all counts in 46 group rows, with zero differences. Join and cross-label counts also matched. The match includes holdout rows only for tracking diagnostics. Causal estimates need a verified user-level assignment population and coverage cutoff.

### Reconciliation query used

Load `loans` from `transactions.csv`. For `comms`, remove exact duplicate rows from the gzip, then resolve each conflicting ID with its sole profile match or exclude that ID when no unique match exists. The query returns one bit per row. For each grouping, sum `converted_7d=1` and the ledger bit, then count their four combinations.

```sql
SELECT c.*, EXISTS (
    SELECT 1
    FROM loans AS l
    WHERE l.client_id = c.client_id
      AND CAST(l.principal AS REAL) > 0
      AND l.availed_ts >= c.send_ts
      AND l.availed_ts < datetime(c.send_ts, '+7 days')
) AS ledger
FROM comms AS c
```

Run evidence uses Python 3.13.18 and SQLite 3.54.1. No source files were edited.
