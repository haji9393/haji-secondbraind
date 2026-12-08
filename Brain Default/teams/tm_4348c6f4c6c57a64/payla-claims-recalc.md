# PayLa claims: independent recalculation

**Status, 2026-12-08: not run. There are no recalculated totals in this file.** The script is written, but Javis blocked the command below before it started, so the script is also untested.

```
cd "/Users/haji/Optimization/Agent tự động/javis/brains/Brain Default/teams/tm_4348c6f4c6c57a64" && time python3 -I payla-claims-recalc.py /Users/haji/Downloads/Payla
```

It reads three CSVs (`users.csv`, `transactions.csv`, `comms_log.csv`), prints tables and writes nothing. The exact call is recorded as an approval request.

## Independence

- The code is my own. I did not open the claim 1, 2 or 3 files, `payla-independent-repro` (script or results) or the primary audit.
- I had already seen the claim 1 totals in the group chat before writing the code. For claim 1 this can confirm the arithmetic, but it is not a blind check. I have seen no results for claims 2 or 3.
- It uses the same cleaning rules and measurement rules as the auditor, so it cannot catch a mistake in those rules.

## What the script calculates

| Claim | Population | Measure |
|---|---|---|
| 1 | `winback_nov`, November 2026 sends. Stops unless the arms are A 1,290, B 1,354, control 882 | Users, borrowers and loans with `send_ts <= availed_ts < send_ts + 168h` and principal above 0: total, recent, lapsed. Wilson and Newcombe 95% intervals. Engagement-weighted A and B. The same for `converted_7d`, to trace the reported 10.5% and 7.3% |
| 1, money | A and B | `350 x (loans_A/N_A - loans_B/N_B) x N_A - 300 x borrowers_A`, 10,000 bootstrap resamples |
| 2 | Push, and all real sends (no `none`). Main table keeps sends with a full 168-hour window; a second table keeps all clean sends | Converting sends / sends by `device_os`, for `converted_7d` and for the ledger. Also by channel, program and winback arm, and weighted to the same program, engagement, segment and product mix. Interval resampled by client, because one client gets many sends |
| 2, source | One-way and two-way cuts of five send populations | Lists cuts that round to 10.8% iOS and 6.0% Android. With many cuts tested, a match is a lead on the source and not proof |
| 3 | All loans with principal above 0, in UTC+8 | Loans, unique borrowers and principal by month, and by day from 1 November. Organic, promo-attributed and first-observed borrowers. Daily promo sends and users signed up to date |
| 3, before/after | First send with `program = promo` | Loans per day before and after; loans per client for promo recipients and non-recipients |

## Two limits already visible in the shared data check

Both come from the [data check](payla-claims-data-check.md), not from my run.

1. **The requested before/after test for claim 3 cannot work.** `promo_q4` starts on 1 September, the same day regular ledger coverage starts. The only earlier loans are 20 dated 1 January 2026. There is no usable "before", so any before/after ratio would be meaningless. The test needs the actual holiday send date. Daily promo volume can suggest one, but only the campaign roster can confirm it.
2. **Some records are dated in the future.** Today is 8 December 2026, yet the ledger runs to 3 January 2027 and sends run to 1 February 2027. Most of "December" has not happened yet. The data owner must say whether this is sample data, shifted dates or an export error before any December result is treated as real.

## Claim 2: how push could differ by OS

### What the data check shows

All figures cover clean push sends.

| | Android | iOS |
|---|---|---|
| Logged as delivered | 27,782/28,236 (98.39%) | 12,228/12,431 (98.37%) |
| Open captured | 0% | 0% |
| Click field blank | 94.10% | 94.48% |

Logged delivery is almost the same on both, and opens cannot be compared at all. Neither explains a near-double gap in conversion. The only labeled holdout is the winback one, so there is no general push holdout and no measure of what push adds on either OS.

### Hypotheses, not shown by this data

| Hypothesis | Possible effect | Evidence needed |
|---|---|---|
| iOS asks users to allow notifications. Android has done so only since version 13, and older versions allow them by default | Reachable iOS users may be a keener, self-selected group, so a higher rate would reflect who they are | Permission status and OS version at send time |
| `delivered` may mean Apple (APNs) or Google (FCM) accepted the message, not that the phone showed it | Real reach could differ while the logged rates match | The push vendor's definition, plus display receipts |
| Battery limits on some Android phones delay or drop notifications | Android reach and speed could be overstated | Display receipts by phone maker |
| iOS Focus and notification summaries hold messages back | iOS response could come later or be missed | Time from send to app open |
| Deep links, SDK versions or tracking consent differ by OS | `converted_7d` could miss more conversions on one OS | Flag versus ledger by OS (in the script), then SDK and link logs |
| `device_os` is one profile value, not the device that got the push | Users who switched phones are counted under the wrong OS | Device token and OS per send |

**To test the recommendation:** hold out a random share of push-eligible users within each OS, then compare extra ledger borrowers per 1,000 users. Move budget only if iOS shows the larger gain. Push cost and any limit on sending should be checked too, since adding iOS sends may not require cutting Android.

## Next

Once the command is approved and run, add the totals here and compare them with the auditor's. Any mismatch is explained before verdicts are written.
