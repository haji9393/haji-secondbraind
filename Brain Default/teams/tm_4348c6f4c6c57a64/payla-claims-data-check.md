# PayLa shared data checks and cleaning rules v1.0

**Usable with conditions for descriptive analysis.** Cleaning retains 9,968 positive-principal loans, 122,509 real-channel attempts and 883 winback holdout anchors. For a seven-day comparison across the full send extract, remove 13,390 attempts whose windows run past the last recorded qualifying loan. That leaves 109,119 attempts before any OS or campaign filters.

- Push opens are blank for every attempt on both OSs. Push clicks are blank for 94.10% of Android and 94.48% of iOS attempts. Use the ledger and attribution flag comparison for the OS claim.
- The only labeled holdout is for `winback_nov`. The only promo campaign ID is `promo_q4`, which spans September through February in the extract. Identifying a specific holiday send requires a dated campaign roster or a stated proxy. The comms log has no real-channel rows for December 29–31 or January, although the ledger has December 29–31 and January 1–3 activity. The source owner needs to confirm extract coverage and the meaning of those gaps.
- The ledger has a single historical date on January 1, 2026, then no positive rows in February–August 2026. The four months from September to December contain records on every Philippine calendar day. January 2027 ends on the third in the extract. The observed history cannot support a prior-year December comparison.

The rules below were fixed before this step calculated any conversion outcomes for claims 2 and 3. Claim 1 uses [measurement rules v1.1](payla-measurement-rules.md). The [prior data check](payla-data-check.md) established source grains, key and join checks, and the winback-specific cohort caveats. This step reconciles the shared counts during cleaning and extends coverage, campaign and tracking diagnostics. Input definitions and the UTC convention come from the owner’s message #1238 and the step brief.

## Fixed cleaning rules for claims 2 and 3

- Use the supplied extract dates as recorded. Interpret zone-free timestamps as UTC and use UTC+8 for day and month reporting. Apply a half-open elapsed window `[send_ts, send_ts + 168 hours)` to ledger outcomes linked to a send. The timestamp range extends beyond the audit date. Treat it as extract-relative and confirm the source watermark before certifying coverage.
- Use one row per client for profile enrichment. Collapse exact rows across inputs, then quarantine any blank keys and unresolved conflicting keys. For comms only, resolve a repeated `send_id` when the records differ solely by client ID and exactly one recipient matches a retained profile. Drop remaining unmatched comms rows from the Claims 2/3 comparisons because OS and recipient identity cannot be established together. Keep unknown OS values as their own stratum. Keep repeated sends with distinct valid IDs. Report unique recipients separately from send rows.
- Define a qualifying loan as a valid timestamp and a uniquely keyed ledger row with finite PHP principal greater than zero. Keep distinct IDs in the primary ledger even when the same client, product and principal occur within 60 minutes, inclusive. Show a sensitivity with only the earliest loan per adjacent-gap cluster under that definition, using loan ID to break timestamp ties. Treat those clusters as candidates pending source reconciliation. Keep pre-signup loans and report the date inconsistency. A loan with a valid client ID and no profile remains in ledger totals and has unknown profile attributes.
- Treat `channel=none` as winback holdout membership. Keep it visible in the campaign map and exclude it from actual-send and delivery denominators. Include failed deliveries in attempted-send denominators, and use `delivered=1` for delivered-only analyses and the holiday promo reached cohort. A blank open or click is missing telemetry. The tracking tables use all cleaned attempts as the denominator and show delivered-only blank shares as well.
- For seven-day comparisons, apply the same observable window to frontend and ledger metrics and report any exclusions. Exclude sends that predate the earliest qualifying loan timestamp or whose seven-day endpoint exceeds the latest qualifying loan timestamp. These limits are observed event bounds. Use the full extract for campaign mapping and label truncated edge months in descriptive calendar tables. Show matched elapsed periods or full interior months when comparing monthly figures. Interior months still require source coverage confirmation.
- Keep `converted_7d` as an attribution diagnostic and use the ledger for loan outcomes. A loan can qualify for multiple overlapping send windows when measuring per-send conversion. For monthly ledger totals, count each loan ID once. Classify new versus repeat using prior qualifying ledger history and label first observed borrowing as such. Profile product, engagement and segment values are snapshot attributes without verified pre-send dates.

## Review before running

- Measurement review of v1.0 used the supplied schema and prior duplicate and orphan findings. Distinct loan IDs with nearby times stay in the primary ledger because the extract cannot distinguish a replay from separate borrowing. The sensitivity quantifies the possible impact.
- Operational review of v1.0 used the prior observed date bounds and the owner’s definition of holdout and missing tracking. The campaign map retains assignment rows and gives delivery a separate real-send denominator. Window-based exclusions and partial-calendar flags are specific to their analyses so the extraction edge cannot silently remove rows elsewhere.

## Run evidence

Python 3.13.18, shared check v1.0. Read-only input directory `/Users/haji/Downloads/Payla`.

| Input file | Rows | SHA-256 |
| --- | --- | --- |
| users.csv | 12000 | 5b59a2a58e29e2394b31def8ba6431c8304bdc6379584058eca1dd1568143cc7 |
| transactions.csv | 9998 | f7f4bc6b4f5bbe6c88a90fba5df385f913755d0892b27806f31051c822332d0e |
| comms_log.csv | 123954 | fb571560d13a05d7d3b3cbc3f1c4fab6ecaef029dc6b11adc83109e51d66fcaa |
| campaign_costs.csv | 5 | aac264848ecd6a45252facb2c7f6ca3e2ae82956cf83a0ad710299d031ba247b |

The gzip SHA-256 is `ba5360c5ce883a3a8ab403f13437a8203a2368084653ff9cd7415d506717b6db`. Its decompressed bytes match the CSV.

### Raw timestamp ranges

| Source field | Earliest PH time | Latest PH time | Blank | Invalid nonblank |
| --- | --- | --- | --- | --- |
| Profiles.signup_date | 2026-06-01 08:52:00+08:00 | 2026-12-21 07:58:00+08:00 | 0 | 0 |
| Profiles.approved_date | 2026-06-01 08:52:00+08:00 | 2026-12-24 06:01:00+08:00 | 1708 | 0 |
| Profiles.first_availment_date | 2026-06-04 01:45:00+08:00 | 2027-02-06 00:26:00+08:00 | 5592 | 0 |
| Ledger.availed_ts | 2026-01-01 08:00:00+08:00 | 2027-01-03 08:00:00+08:00 | 0 | 0 |
| Ledger.due_date | 2026-09-16 08:00:00+08:00 | 2027-03-06 08:00:00+08:00 | 0 | 0 |
| Comms.send_ts | 2026-09-01 09:00:00+08:00 | 2027-02-01 08:00:00+08:00 | 0 | 0 |

The cost schedule has no timestamp field.

### Key and profile join checks

| Source | Raw rows | Exact duplicate excess | Repeated IDs in raw rows | Conflicting IDs after exact deduplication | Unmatched rows after exact deduplication | Distinct unmatched client IDs |
| --- | --- | --- | --- | --- | --- | --- |
| Profiles | 12000 | 0 | 0 | 0 | n/a | n/a |
| Ledger | 9998 | 0 | 0 | 0 | 0 | 0 |
| Comms | 123954 | 498 | 559 | 62 | 60 | 60 |


| Raw ledger principal check | Rows |
| --- | --- |
| blank principal | 0 |
| invalid principal | 0 |
| zero principal | 0 |
| negative principal | 30 |

### Sequential cleaning counts

| Stage | Profiles | Ledger | Comms |
| --- | --- | --- | --- |
| Exact duplicate rows removed | 0 | 0 | 498 |
| Blank key rows removed | 0 | 0 | 0 |
| Conflicting recipient rows removed after profile match | 0 | 0 | 60 |
| Unresolved key conflict rows removed | 0 | 0 | 4 |
| Blank client id rows removed | 0 | 0 | 0 |
| Remaining unmatched comms rows removed | 0 | 0 | 0 |
| Invalid or missing loan timestamp rows removed | 0 | 0 | 0 |
| Blank principal rows removed | 0 | 0 | 0 |
| Invalid principal rows removed | 0 | 0 | 0 |
| Zero principal rows removed | 0 | 0 | 0 |
| Negative principal rows removed | 0 | 30 | 0 |
| Invalid or missing send timestamp rows removed | 0 | 0 | 0 |
| Retained | 12000 | 9968 | 123392 |

The retained ledger has 0 rows with unknown profiles.

### Near-duplicate loans
Same client, product and principal within 60 minutes yields 2 pairs, 4 distinct flagged loans and 2 rows removed in the cluster sensitivity. The primary cleaning removes zero rows for proximity alone.

## Campaign and tracking map

The raw map reconciles source records, including duplicates and unmatched rows. The clean map uses retained rows. Dates are Philippine calendar dates. Delivery is delivered real-channel rows divided by retained real-channel attempts in each group. Holdout records are included in row counts.


| Program | Channel | Campaign | Variant | Raw records | Clean records | Unique clients | First PH date | Last PH date | Delivered | 7d past ledger end |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| activation | email | activation_q4 | (blank) | 8849 | 8803 | 5377 | 2026-09-01 | 2027-02-01 | 8,666/8,803 (98.44%) | 952 |
| activation | inapp | activation_q4 | (blank) | 5939 | 5924 | 4083 | 2026-09-02 | 2027-02-01 | 5,835/5,924 (98.50%) | 638 |
| activation | push | activation_q4 | (blank) | 12223 | 12164 | 6649 | 2026-09-02 | 2027-02-01 | 11,969/12,164 (98.40%) | 1387 |
| activation | sms | activation_q4 | (blank) | 2898 | 2879 | 2353 | 2026-09-03 | 2027-02-01 | 2,831/2,879 (98.33%) | 324 |
| first_avail_nudge | email | first_avail_nudge_q4 | (blank) | 2655 | 2643 | 1793 | 2026-09-02 | 2027-02-01 | 2,596/2,643 (98.22%) | 288 |
| first_avail_nudge | inapp | first_avail_nudge_q4 | (blank) | 2846 | 2829 | 1811 | 2026-09-02 | 2027-02-01 | 2,782/2,829 (98.34%) | 315 |
| first_avail_nudge | push | first_avail_nudge_q4 | (blank) | 4004 | 3990 | 2280 | 2026-09-04 | 2027-02-01 | 3,927/3,990 (98.42%) | 422 |
| first_avail_nudge | viber | first_avail_nudge_q4 | (blank) | 1576 | 1569 | 1183 | 2026-09-04 | 2026-12-28 | 1,545/1,569 (98.47%) | 170 |
| promo | email | promo_q4 | (blank) | 12126 | 12070 | 7017 | 2026-09-01 | 2027-02-01 | 11,908/12,070 (98.66%) | 1277 |
| promo | inapp | promo_q4 | (blank) | 5329 | 5309 | 3910 | 2026-09-01 | 2027-02-01 | 5,212/5,309 (98.17%) | 560 |
| promo | push | promo_q4 | (blank) | 10590 | 10538 | 6369 | 2026-09-02 | 2027-02-01 | 10,367/10,538 (98.38%) | 1156 |
| promo | viber | promo_q4 | (blank) | 7072 | 7046 | 4793 | 2026-09-02 | 2027-02-01 | 6,940/7,046 (98.50%) | 782 |
| repayment_reminder | email | repayment_reminder_q4 | (blank) | 4264 | 4239 | 2921 | 2026-09-02 | 2027-02-01 | 4,175/4,239 (98.49%) | 527 |
| repayment_reminder | push | repayment_reminder_q4 | (blank) | 8477 | 8437 | 4590 | 2026-09-01 | 2027-02-01 | 8,307/8,437 (98.46%) | 944 |
| repayment_reminder | sms | repay_alwayson | (blank) | 328 | 326 | 326 | 2026-11-03 | 2027-02-01 | 318/326 (97.55%) | 1 |
| repayment_reminder | sms | repayment_reminder_q4 | (blank) | 12877 | 12814 | 5518 | 2026-09-01 | 2027-02-01 | 12,630/12,814 (98.56%) | 1547 |
| repayment_reminder | viber | repayment_reminder_q4 | (blank) | 2901 | 2889 | 2234 | 2026-09-01 | 2027-02-01 | 2,852/2,889 (98.72%) | 325 |
| upsell_limit | email | upsell_limit_q4 | (blank) | 4642 | 4618 | 2826 | 2026-09-01 | 2027-02-01 | 4,562/4,618 (98.79%) | 539 |
| upsell_limit | inapp | upsell_limit_q4 | (blank) | 3113 | 3102 | 2151 | 2026-09-02 | 2027-02-01 | 3,060/3,102 (98.65%) | 340 |
| upsell_limit | push | upsell_limit_q4 | (blank) | 4610 | 4594 | 2908 | 2026-09-02 | 2027-02-01 | 4,513/4,594 (98.24%) | 515 |
| upsell_limit | viber | upsell_limit_q4 | (blank) | 3093 | 3080 | 2135 | 2026-09-02 | 2027-02-01 | 3,036/3,080 (98.57%) | 379 |
| winback | email | winback_nov | A | 253 | 253 | 253 | 2026-11-03 | 2026-11-06 | 249/253 (98.42%) | 0 |
| winback | email | winback_nov | B | 264 | 264 | 264 | 2026-11-03 | 2026-11-06 | 262/264 (99.24%) | 0 |
| winback | none | winback_nov | control | 887 | 883 | 883 | 2026-11-03 | 2027-02-01 | n/a | 1 |
| winback | push | winback_nov | A | 467 | 466 | 466 | 2026-11-03 | 2027-02-01 | 460/466 (98.71%) | 1 |
| winback | push | winback_nov | B | 478 | 478 | 478 | 2026-11-03 | 2027-02-01 | 467/478 (97.70%) | 1 |
| winback | sms | winback_nov | A | 177 | 177 | 177 | 2026-11-03 | 2026-11-06 | 176/177 (99.44%) | 0 |
| winback | sms | winback_nov | B | 186 | 185 | 185 | 2026-11-03 | 2026-11-06 | 183/185 (98.92%) | 0 |
| winback | viber | winback_nov | A | 400 | 395 | 395 | 2026-11-03 | 2026-11-06 | 391/395 (98.99%) | 0 |
| winback | viber | winback_nov | B | 430 | 428 | 428 | 2026-11-03 | 2026-11-06 | 422/428 (98.60%) | 0 |


| Channel | Profile device OS | Attempts | Delivered | Open blank | Click blank | Open blank among delivered | Click blank among delivered |
| --- | --- | --- | --- | --- | --- | --- | --- |
| email | Android | 22889 | 22,560/22,889 (98.56%) | 0/22,889 (0.00%) | 0/22,889 (0.00%) | 0/22,560 (0.00%) | 0/22,560 (0.00%) |
| email | iOS | 10001 | 9,858/10,001 (98.57%) | 0/10,001 (0.00%) | 0/10,001 (0.00%) | 0/9,858 (0.00%) | 0/9,858 (0.00%) |
| inapp | Android | 11867 | 11,674/11,867 (98.37%) | 11,867/11,867 (100.00%) | 11,112/11,867 (93.64%) | 11,674/11,674 (100.00%) | 10,929/11,674 (93.62%) |
| inapp | iOS | 5297 | 5,215/5,297 (98.45%) | 5,297/5,297 (100.00%) | 4,978/5,297 (93.98%) | 5,215/5,215 (100.00%) | 4,899/5,215 (93.94%) |
| push | Android | 28236 | 27,782/28,236 (98.39%) | 28,236/28,236 (100.00%) | 26,569/28,236 (94.10%) | 27,782/27,782 (100.00%) | 26,140/27,782 (94.09%) |
| push | iOS | 12431 | 12,228/12,431 (98.37%) | 12,431/12,431 (100.00%) | 11,745/12,431 (94.48%) | 12,228/12,228 (100.00%) | 11,556/12,228 (94.50%) |
| sms | Android | 11354 | 11,195/11,354 (98.60%) | 11,354/11,354 (100.00%) | 11,354/11,354 (100.00%) | 11,195/11,195 (100.00%) | 11,195/11,195 (100.00%) |
| sms | iOS | 5027 | 4,943/5,027 (98.33%) | 5,027/5,027 (100.00%) | 5,027/5,027 (100.00%) | 4,943/4,943 (100.00%) | 4,943/4,943 (100.00%) |
| viber | Android | 10778 | 10,620/10,778 (98.53%) | 0/10,778 (0.00%) | 0/10,778 (0.00%) | 0/10,620 (0.00%) | 0/10,620 (0.00%) |
| viber | iOS | 4629 | 4,566/4,629 (98.64%) | 0/4,629 (0.00%) | 0/4,629 (0.00%) | 0/4,566 (0.00%) | 0/4,566 (0.00%) |

## Window maturity and calendar coverage

The qualifying ledger ranges from 2026-01-01 08:00:00+08:00 to 2027-01-03 08:00:00+08:00 PH time. A row is past the observed end when its send timestamp plus 168 hours exceeds the last loan timestamp. Holdout anchors are shown separately. The raw row count includes duplicate records.

| Input | Row type | Rows with parsed timestamp | Before ledger starts | 7d past ledger end |
| --- | --- | --- | --- | --- |
| Raw | Actual-channel attempts | 123067 | 0 | 13452 |
| Raw | Holdout anchors | 887 | 0 | 1 |
| Clean | Actual-channel attempts | 122509 | 0 | 13390 |
| Clean | Holdout anchors | 883 | 0 | 1 |

### Clean positive ledger

| PH month | Rows | Distinct PH dates | First to last date observed | Range position |
| --- | --- | --- | --- | --- |
| 2026-01 | 20 | 1 | 1 to 1 | partial edge |
| 2026-09 | 1039 | 30 | 1 to 30 | interior |
| 2026-10 | 2003 | 31 | 1 to 31 | interior |
| 2026-11 | 2684 | 30 | 1 to 30 | interior |
| 2026-12 | 3816 | 31 | 1 to 31 | interior |
| 2027-01 | 406 | 3 | 1 to 3 | partial edge |

### Clean actual-channel sends

| PH month | Rows | Distinct PH dates | First to last date observed | Range position |
| --- | --- | --- | --- | --- |
| 2026-09 | 8178 | 30 | 1 to 30 | partial edge |
| 2026-10 | 25586 | 31 | 1 to 31 | interior |
| 2026-11 | 35220 | 30 | 1 to 30 | interior |
| 2026-12 | 53408 | 28 | 1 to 28 | interior |
| 2027-02 | 117 | 1 | 1 to 1 | partial edge |

### Clean profile signups

| PH month | Rows | Distinct PH dates | First to last date observed | Range position |
| --- | --- | --- | --- | --- |
| 2026-06 | 1811 | 30 | 1 to 30 | partial edge |
| 2026-07 | 1837 | 31 | 1 to 31 | interior |
| 2026-08 | 1880 | 31 | 1 to 31 | interior |
| 2026-09 | 1678 | 30 | 1 to 30 | interior |
| 2026-10 | 1777 | 31 | 1 to 31 | interior |
| 2026-11 | 1798 | 30 | 1 to 30 | interior |
| 2026-12 | 1219 | 21 | 1 to 21 | partial edge |

Interior months sit between the observed edge months. Missing dates can reflect either zero events or incomplete extraction. Timestamp bounds alone cannot distinguish these cases.


## Reproduction and cross-check

Run `python3 payla-claims-data-check.py /Users/haji/Downloads/Payla` from the team folder. The script prints the aggregate tables above and accepts the CSV or gzip comms input. In a separate in-memory SQLite calculation on the same CSVs, `SELECT DISTINCT` and a profile inner join followed by a unique-send-ID filter matched the exact, orphan and unresolved removals of 498, 60 and 4. For all 60 orphan cases a separate payload grouping confirmed that the matching send differed only in client ID. A positive-principal filter yielded 9,968 ledger events, the same-key self-join at an absolute timestamp difference of at most 3,600 seconds yielded 2 pairs, and `datetime(send_ts,'+7 days') > max(availed_ts)` against the positive ledger yielded 13,390 attempts and 1 holdout anchor past the observed end. SQLite also matched the push tracking numerators and denominators for both OSs. The discrepancy across these checks was zero.
