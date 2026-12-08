# PayLa claim 2 | OS conversion and push budget

**Usable with conditions for descriptive conversion.** The headline “10.8% vs 6.0%, almost twice as well” is **wrong as a description of ledger conversion** in the comparable send population. In the same 168-hour windows, the frontend flag was **11.15% iOS vs 6.01% Android**. The ledger was **18.14% vs 17.53%** across channels and **18.77% vs 17.74%** for push. The iOS–Android per-attempt gaps were **+0.61 pp** (95% CI −0.54 to +1.76) and **+1.04 pp** (−0.31 to +2.38), respectively. The push per-user gap was **+2.22 pp** (+0.32 to +4.13) among people who were sent push. [Reproducible calculation](payla-claim2.py)

**Budget recommendation: not proven.** The only labeled holdout is `winback_nov/control`, which withholds the winback campaign and includes other campaign exposure. The extract contains no verified push holdout by OS. `campaign_costs.csv` lists **PHP 0.00 per push attempt** on both OSs. Keep the current allocation on this evidence. To decide where additional push capacity goes, randomize eligible clients to push versus no push within each OS, hold the other channels and offer constant, and compare incremental seven-day ledger borrowers and net contribution per 1,000 assigned clients. Estimate the difference in uplift across OSs with an interval, predefine a minimum decision-relevant lift and track assignment, cross-arm sends and device OS at send time. [Shared campaign map](payla-claims-data-check.md) · [Winback control documentation](payla-measurement-rules.md) · [Reproducible calculation](payla-claim2.py)

## Why the reported gap is misleading

The reported pair rounds correctly in **35 of 24,244 tested comparisons**, all using the frontend flag per send. No tested push-only, standalone program or mature ledger cut matched. The simplest clean match was across programs and channels, among delivered sends to profiles with `product_first=bnpl_merchant`, over the full send extract. The numerator was flagged sends and the denominator was delivered sends for each OS, yielding **1,854/17,095 iOS (10.845%)** and **2,288/38,050 Android (6.013%)**. This full-extract denominator includes sends whose ledger follow-up is incomplete. A mature, all-channel and all-program match was November attempts to profiles marked `opted_out=False`, with **938/8,673 iOS (10.815%)** and **1,124/18,715 Android (6.006%)**. The November ledger rates on those same attempts were **1,201/8,673 (13.85%)** and **2,440/18,715 (13.04%)**. The mature portion of the delivered BNPL-first slice gave ledger rates of **2,812/15,164 (18.54%)** and **5,908/33,914 (17.42%)**. These are possible source populations. The original report query or population definition is required to identify which, if any, it used. [Search and matched-scope cross-tabs](#reconstruction-of-the-reported-rates)

The search used raw matched real sends, all clean real sends and mature clean real sends, with attempted and delivered-only denominators, per-send and per-user outcomes, and ledger comparisons on mature clean sends. It covered the full populations, each of channel, program, campaign, month, variant, open and click values, first product, current segment, recency, region, acquisition channel, opt-out, uninstall and delinquency status, every two-field combination, plus month × campaign × channel and campaign × variant × channel. Repeated scopes across populations count as separate tests. [Reproducible calculation](payla-claim2.py)

On mature attempts, the flag missed **61.24% of iOS** and **65.89% of Android** ledger-positive windows across all channels. It was also positive without a matching loan on **1,371 iOS attempts** versus **22 Android attempts**. For push, the corresponding miss shares were **60.01% vs 63.15%**, and flag-only counts were **473 vs 6**. These disagreements show that the flag measures a different outcome and varies by OS. The extract cannot establish why a particular flag disagreed. [Attribution cross-tab](#attribution-flag-versus-the-ledger)

The flag miss share rose from **44.30% to 66.43%** on iOS and **54.27% to 71.97%** on Android from September to the observed December window. Across channels it ranged from **52.76% to 71.53%** on iOS and **58.62% to 76.41%** on Android. The ordering reversed for the winback and small always-on repayment campaigns. Logged push delivery was **98.35% iOS vs 98.36% Android**, with no blank or invalid delivery flags. Push opens were blank on both OSs and push clicks were blank on **94.53% iOS vs 94.02% Android**. These fields cannot establish comparative opens, clicks or on-device display. [Attribution cross-tab](#attribution-flag-versus-the-ledger) · [Telemetry counts](#telemetry-coverage-on-the-comparison-attempts)

Joint standardization across channel, program, first product, engagement recency, current segment and credit-limit band yielded **+0.47 pp overall** and **+1.00 pp for push**, with almost all attempts covered. Requiring at least 20 attempts per OS per cell yielded **+0.62 pp** and **+1.44 pp**. These are descriptive comparisons using snapshot attributes. The snapshot may postdate the send, and profile OS can differ from the device that received a message. [Stratified results](#like-for-like-ledger-comparisons)

## Method and run evidence

- Source is the PayLa extract at `/Users/haji/Downloads/Payla` supplied in request #1238. [Shared cleaning v1.0](payla-claims-data-check.md) reconciles 498 exact send duplicates, 60 unmatched conflicting-recipient rows and 4 unresolved send rows. It finds zero unmatched ledger IDs, zero zero-principal rows and 30 negative-principal rows. OS comes from the one-row-per-client profile join. All retained attempts in this extract have one of the two OS values. The script retains both candidate near-duplicate loan pairs in the primary data and reports how many send outcomes change if each pair is collapsed to the earliest loan.
- One attempted send is one retained real-channel send ID, including delivery failures. The ledger outcome is 1 if any qualifying distinct positive-principal loan by the same client has `send_ts <= availed_ts < send_ts + 168h`. Per-send rate is positive attempts divided by attempts. A loan can qualify in several overlapping windows. Per-user rate is distinct clients with any positive attempt divided by distinct clients with any included attempt in that scope. This is a union of each client's observed windows. The per-user rate depends on how often and when users are sent messages. The frontend numerator uses `converted_7d = 1` on those same rows. [Reproducible calculation](payla-claim2.py)
- UTC timestamps determine the 168 elapsed hours. Philippine time (UTC+8) determines send months. The main denominator excludes attempts with incomplete follow-up at the observed ledger edge. December is only the eligible part of that month's sends. Dates are taken as recorded and extend beyond the audit date. Event bounds do not establish an extract watermark or coverage. [Shared coverage audit](payla-claims-data-check.md)
- Clustered intervals use a client-level ratio of sums. Let `g` be client clusters, `y_i` the client's positive sends, `n_i` the client's attempts, `N = Σ n_i`, and `p = Σ y_i / N`. Variance is `[g/(g−1)] × Σ(y_i − p n_i)^2 / N^2`. For unique users, `y_i` is any positive attempt and `n_i = 1`. The 95% interval is the rate ± 1.96 SE. The OS difference uses the sum of the two variances, since the snapshot assigns each client to one OS. Intervals quantify sampling variation under independent client clusters. [Reproducible calculation](payla-claim2.py)
- Credit-limit bands in PHP use cutoffs 0, 5,000 and 10,000, with unknown and negative levels separate if present. For a joint cell `c` with both OSs represented, standardize each OS as `Σ w_c × (positive_OS,c / attempts_OS,c)`, where `w_c` is the cell's pooled attempt share among retained cells. Thresholds of 1 and 20 attempts per OS show the overlap sensitivity. Modeled distribution cost is the sum of real-channel attempts times the matching schedule rate. The schedule has no OS multiplier and does not measure other costs or incremental value. [Reproducible calculation](payla-claim2.py)

Run `PYTHONDONTWRITEBYTECODE=1 python3 payla-claim2.py /Users/haji/Downloads/Payla` with pandas and NumPy. The script imports the shared cleaning functions and prints aggregate results. A SQLite `EXISTS` query independently checks the Python binary-search match for every mature send ID using the cleaned inputs. A five-case synthetic fixture also checked the exact send time, the exact +168-hour endpoint, one microsecond before each endpoint, and a client with no loan. The second member's separate run remains pending at handoff. [Shared cleaning script](payla-claims-data-check.py) · [Second-member run status](payla-claims-recalc.md)

## Inputs and counts
Python 3.13.18, pandas 3.1.1, NumPy 2.5.5.

| CSV input | Raw rows | SHA-256 |
| --- | --- | --- |
| users.csv | 12000 | 5b59a2a58e29e2394b31def8ba6431c8304bdc6379584058eca1dd1568143cc7 |
| comms_log.csv | 123954 | fb571560d13a05d7d3b3cbc3f1c4fab6ecaef029dc6b11adc83109e51d66fcaa |
| transactions.csv | 9998 | f7f4bc6b4f5bbe6c88a90fba5df385f913755d0892b27806f31051c822332d0e |
| campaign_costs.csv | 5 | aac264848ecd6a45252facb2c7f6ca3e2ae82956cf83a0ad710299d031ba247b |

Retained 12,000 profiles, 9,968 qualifying loans and 123,392 matched comms rows. 60 raw comms rows lack a matched profile or valid timestamp. Qualifying ledger bounds in PH time are 2026-01-01 08:00:00+08:00 to 2027-01-03 08:00:00+08:00. The near-duplicate sensitivity drops 2 loans.
122,509 real-channel attempts and 883 holdout anchors. Excluded 13,390 attempts outside the observed ledger bounds. Near-duplicate removal changes 1 mature send outcomes.
Independent SQLite time-window matching agreed for all 109,119 send IDs.

| Holdout program | Campaign | Variant | Rows | Unique clients |
| --- | --- | --- | --- | --- |
| winback | winback_nov | control | 883 | 883 |


| OS | Clean attempts | Mature attempts |
| --- | --- | --- |
| Android | 85124 | 75857 |
| iOS | 37385 | 33262 |

Mature clean has 0 blank or invalid attribution flags among the two OS groups.
Full clean has 0 blank or invalid attribution flags among the two OS groups.
Raw matched has 0 blank or invalid attribution flags among the two OS groups.
## Reconstruction of the reported rates
Search fixed to iOS and Android, with both percentages required to round to the reported one decimal place in the same cohort and denominator. All-attempt and delivered-only variants are tested. Distinct users qualify if any included row has the flag or outcome.

| Population | Delivery filter | Paired comparisons tested |
| --- | --- | --- |
| mature clean | attempts | 5932 |
| mature clean | delivered | 5932 |
| full clean | attempts | 3094 |
| full clean | delivered | 3094 |
| raw matched | attempts | 3096 |
| raw matched | delivered | 3096 |

Exact rounded pairs found: 35.

| Population | Delivery filter | Scope | Outcome | Unit | iOS | Android |
| --- | --- | --- | --- | --- | --- | --- |
| mature clean | attempts | month=2026-11, opted_out=False | flag | send | 938/8,673 (10.815%) | 1,124/18,715 (6.006%) |
| mature clean | attempts | region=NCR, acquisition_channel=merchant_pos | flag | send | 330/3,049 (10.823%) | 415/6,881 (6.031%) |
| mature clean | attempts | acquisition_channel=merchant_pos, is_delinquent=False | flag | send | 673/6,231 (10.801%) | 832/13,915 (5.979%) |
| mature clean | delivered | month=2026-11, opted_out=False | flag | send | 923/8,544 (10.803%) | 1,110/18,414 (6.028%) |
| mature clean | delivered | region=NCR, acquisition_channel=merchant_pos | flag | send | 324/2,992 (10.829%) | 406/6,758 (6.008%) |
| mature clean | delivered | acquisition_channel=merchant_pos, is_delinquent=False | flag | send | 662/6,127 (10.805%) | 817/13,679 (5.973%) |
| full clean | attempts | channel=inapp, opted_out=False | flag | send | 442/4,104 (10.770%) | 533/8,836 (6.032%) |
| full clean | attempts | month=2026-11, opted_out=False | flag | send | 938/8,673 (10.815%) | 1,124/18,715 (6.006%) |
| full clean | attempts | variant=(blank), product_first=bnpl_merchant | flag | send | 1,826/16,977 (10.756%) | 2,255/37,820 (5.962%) |
| full clean | attempts | product_first=cash_loan, acquisition_channel=paid_social | flag | send | 351/3,257 (10.777%) | 435/7,285 (5.971%) |
| full clean | attempts | product_first=bnpl_merchant, is_delinquent=False | flag | send | 1,669/15,482 (10.780%) | 2,026/33,564 (6.036%) |
| full clean | attempts | acquisition_channel=organic, is_delinquent=False | flag | send | 1,112/10,290 (10.807%) | 1,284/21,423 (5.994%) |
| full clean | delivered | product_first=bnpl_merchant | flag | send | 1,854/17,095 (10.845%) | 2,288/38,050 (6.013%) |
| full clean | delivered | channel=inapp, uninstalled=False | flag | send | 392/3,630 (10.799%) | 485/8,091 (5.994%) |
| full clean | delivered | month=2026-11, opted_out=False | flag | send | 923/8,544 (10.803%) | 1,110/18,414 (6.028%) |
| full clean | delivered | variant=(blank), product_first=wallet_loan | flag | send | 887/8,184 (10.838%) | 1,129/18,765 (6.017%) |
| full clean | delivered | product_first=bnpl_merchant, region=Luzon | flag | send | 531/4,929 (10.773%) | 689/11,533 (5.974%) |
| full clean | delivered | product_first=bnpl_merchant, region=NCR | flag | send | 801/7,414 (10.804%) | 955/15,876 (6.015%) |
| full clean | delivered | acquisition_channel=organic, is_delinquent=False | flag | send | 1,100/10,148 (10.840%) | 1,271/21,115 (6.019%) |
| raw matched | attempts | product_first=bnpl_merchant | flag | send | 1,890/17,429 (10.844%) | 2,333/38,818 (6.010%) |
| raw matched | attempts | channel=inapp, opted_out=False | flag | send | 445/4,117 (10.809%) | 534/8,867 (6.022%) |
| raw matched | attempts | month=2026-11, opted_out=False | flag | send | 938/8,699 (10.783%) | 1,126/18,779 (5.996%) |
| raw matched | attempts | variant=(blank), acquisition_channel=organic | flag | send | 1,210/11,162 (10.840%) | 1,436/23,847 (6.022%) |
| raw matched | attempts | product_first=bnpl_merchant, region=NCR | flag | send | 821/7,568 (10.848%) | 977/16,199 (6.031%) |
| raw matched | attempts | product_first=cash_loan, acquisition_channel=paid_social | flag | send | 354/3,276 (10.806%) | 436/7,313 (5.962%) |
| raw matched | attempts | product_first=bnpl_merchant, is_delinquent=False | flag | send | 1,673/15,533 (10.771%) | 2,037/33,711 (6.043%) |
| raw matched | attempts | acquisition_channel=organic, is_delinquent=False | flag | send | 1,113/10,326 (10.779%) | 1,289/21,503 (5.995%) |
| raw matched | delivered | product_first=bnpl_merchant | flag | send | 1,859/17,156 (10.836%) | 2,299/38,210 (6.017%) |
| raw matched | delivered | channel=inapp, uninstalled=False | flag | send | 394/3,641 (10.821%) | 487/8,120 (5.998%) |
| raw matched | delivered | month=2026-11, opted_out=False | flag | send | 923/8,570 (10.770%) | 1,112/18,477 (6.018%) |
| raw matched | delivered | variant=(blank), product_first=wallet_loan | flag | send | 890/8,228 (10.817%) | 1,131/18,838 (6.004%) |
| raw matched | delivered | product_first=bnpl_merchant, region=Luzon | flag | send | 532/4,942 (10.765%) | 690/11,586 (5.955%) |
| raw matched | delivered | product_first=bnpl_merchant, region=NCR | flag | send | 804/7,445 (10.799%) | 963/15,940 (6.041%) |
| raw matched | delivered | acquisition_channel=paid_social, opted_out=False | flag | send | 845/7,818 (10.808%) | 1,096/18,117 (6.050%) |
| raw matched | delivered | acquisition_channel=organic, is_delinquent=False | flag | send | 1,101/10,184 (10.811%) | 1,276/21,193 (6.021%) |

### Matched scopes recalculated on mature clean attempts
Each distinct filter that reproduced the rounding is reapplied to the mature clean population. Counts here use identical attempts for both outcomes.

| Delivery filter | Scope | OS | Attempts | Both | Flag only | Ledger only | Neither | Flag rate | Ledger rate | Flag miss share |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| attempts | acquisition_channel=merchant_pos, is_delinquent=False | Android | 13915 | 829 | 3 | 1730 | 11353 | 832/13,915 (5.98%) | 2,559/13,915 (18.39%) | 1,730/2,559 (67.60%) |
| attempts | acquisition_channel=merchant_pos, is_delinquent=False | iOS | 6231 | 436 | 237 | 702 | 4856 | 673/6,231 (10.80%) | 1,138/6,231 (18.26%) | 702/1,138 (61.69%) |
| attempts | acquisition_channel=organic, is_delinquent=False | Android | 19035 | 1142 | 5 | 2154 | 15734 | 1,147/19,035 (6.03%) | 3,296/19,035 (17.32%) | 2,154/3,296 (65.35%) |
| attempts | acquisition_channel=organic, is_delinquent=False | iOS | 9173 | 634 | 381 | 1003 | 7155 | 1,015/9,173 (11.07%) | 1,637/9,173 (17.85%) | 1,003/1,637 (61.27%) |
| attempts | channel=inapp, opted_out=False | Android | 7863 | 468 | 2 | 627 | 6766 | 470/7,863 (5.98%) | 1,095/7,863 (13.93%) | 627/1,095 (57.26%) |
| attempts | channel=inapp, opted_out=False | iOS | 3662 | 252 | 150 | 301 | 2959 | 402/3,662 (10.98%) | 553/3,662 (15.10%) | 301/553 (54.43%) |
| attempts | month=2026-11, opted_out=False | Android | 18715 | 1116 | 8 | 1324 | 16267 | 1,124/18,715 (6.01%) | 2,440/18,715 (13.04%) | 1,324/2,440 (54.26%) |
| attempts | month=2026-11, opted_out=False | iOS | 8673 | 549 | 389 | 652 | 7083 | 938/8,673 (10.82%) | 1,201/8,673 (13.85%) | 652/1,201 (54.29%) |
| attempts | product_first=bnpl_merchant | Android | 34465 | 2079 | 8 | 3928 | 28450 | 2,087/34,465 (6.06%) | 6,007/34,465 (17.43%) | 3,928/6,007 (65.39%) |
| attempts | product_first=bnpl_merchant | iOS | 15415 | 1068 | 629 | 1792 | 11926 | 1,697/15,415 (11.01%) | 2,860/15,415 (18.55%) | 1,792/2,860 (62.66%) |
| attempts | product_first=bnpl_merchant, is_delinquent=False | Android | 29954 | 1817 | 8 | 3380 | 24749 | 1,825/29,954 (6.09%) | 5,197/29,954 (17.35%) | 3,380/5,197 (65.04%) |
| attempts | product_first=bnpl_merchant, is_delinquent=False | iOS | 13734 | 955 | 556 | 1608 | 10615 | 1,511/13,734 (11.00%) | 2,563/13,734 (18.66%) | 1,608/2,563 (62.74%) |
| attempts | product_first=bnpl_merchant, region=NCR | Android | 14347 | 866 | 3 | 1568 | 11910 | 869/14,347 (6.06%) | 2,434/14,347 (16.97%) | 1,568/2,434 (64.42%) |
| attempts | product_first=bnpl_merchant, region=NCR | iOS | 6635 | 472 | 265 | 836 | 5062 | 737/6,635 (11.11%) | 1,308/6,635 (19.71%) | 836/1,308 (63.91%) |
| attempts | product_first=cash_loan, acquisition_channel=paid_social | Android | 6493 | 387 | 4 | 739 | 5363 | 391/6,493 (6.02%) | 1,126/6,493 (17.34%) | 739/1,126 (65.63%) |
| attempts | product_first=cash_loan, acquisition_channel=paid_social | iOS | 2894 | 191 | 128 | 269 | 2306 | 319/2,894 (11.02%) | 460/2,894 (15.89%) | 269/460 (58.48%) |
| attempts | region=NCR, acquisition_channel=merchant_pos | Android | 6881 | 414 | 1 | 839 | 5627 | 415/6,881 (6.03%) | 1,253/6,881 (18.21%) | 839/1,253 (66.96%) |
| attempts | region=NCR, acquisition_channel=merchant_pos | iOS | 3049 | 222 | 108 | 399 | 2320 | 330/3,049 (10.82%) | 621/3,049 (20.37%) | 399/621 (64.25%) |
| attempts | variant=(blank), acquisition_channel=organic | Android | 21030 | 1265 | 5 | 2399 | 17361 | 1,270/21,030 (6.04%) | 3,664/21,030 (17.42%) | 2,399/3,664 (65.47%) |
| attempts | variant=(blank), acquisition_channel=organic | iOS | 9847 | 679 | 413 | 1099 | 7656 | 1,092/9,847 (11.09%) | 1,778/9,847 (18.06%) | 1,099/1,778 (61.81%) |
| attempts | variant=(blank), product_first=bnpl_merchant | Android | 33631 | 2012 | 8 | 3899 | 27712 | 2,020/33,631 (6.01%) | 5,911/33,631 (17.58%) | 3,899/5,911 (65.96%) |
| attempts | variant=(blank), product_first=bnpl_merchant | iOS | 15025 | 1036 | 602 | 1764 | 11623 | 1,638/15,025 (10.90%) | 2,800/15,025 (18.64%) | 1,764/2,800 (63.00%) |
| delivered | acquisition_channel=merchant_pos, is_delinquent=False | Android | 13679 | 815 | 2 | 1700 | 11162 | 817/13,679 (5.97%) | 2,515/13,679 (18.39%) | 1,700/2,515 (67.59%) |
| delivered | acquisition_channel=merchant_pos, is_delinquent=False | iOS | 6127 | 430 | 232 | 689 | 4776 | 662/6,127 (10.80%) | 1,119/6,127 (18.26%) | 689/1,119 (61.57%) |
| delivered | acquisition_channel=organic, is_delinquent=False | Android | 18756 | 1130 | 5 | 2131 | 15490 | 1,135/18,756 (6.05%) | 3,261/18,756 (17.39%) | 2,131/3,261 (65.35%) |
| delivered | acquisition_channel=organic, is_delinquent=False | iOS | 9045 | 629 | 376 | 989 | 7051 | 1,005/9,045 (11.11%) | 1,618/9,045 (17.89%) | 989/1,618 (61.12%) |
| delivered | acquisition_channel=paid_social, opted_out=False | Android | 16085 | 982 | 3 | 1355 | 13745 | 985/16,085 (6.12%) | 2,337/16,085 (14.53%) | 1,355/2,337 (57.98%) |
| delivered | acquisition_channel=paid_social, opted_out=False | iOS | 6909 | 462 | 296 | 572 | 5579 | 758/6,909 (10.97%) | 1,034/6,909 (14.97%) | 572/1,034 (55.32%) |
| delivered | channel=inapp, uninstalled=False | Android | 7222 | 431 | 2 | 536 | 6253 | 433/7,222 (6.00%) | 967/7,222 (13.39%) | 536/967 (55.43%) |
| delivered | channel=inapp, uninstalled=False | iOS | 3222 | 219 | 135 | 237 | 2631 | 354/3,222 (10.99%) | 456/3,222 (14.15%) | 237/456 (51.97%) |
| delivered | month=2026-11, opted_out=False | Android | 18414 | 1102 | 8 | 1305 | 15999 | 1,110/18,414 (6.03%) | 2,407/18,414 (13.07%) | 1,305/2,407 (54.22%) |
| delivered | month=2026-11, opted_out=False | iOS | 8544 | 543 | 380 | 636 | 6985 | 923/8,544 (10.80%) | 1,179/8,544 (13.80%) | 636/1,179 (53.94%) |
| delivered | product_first=bnpl_merchant | Android | 33914 | 2047 | 7 | 3861 | 27999 | 2,054/33,914 (6.06%) | 5,908/33,914 (17.42%) | 3,861/5,908 (65.35%) |
| delivered | product_first=bnpl_merchant | iOS | 15164 | 1057 | 612 | 1755 | 11740 | 1,669/15,164 (11.01%) | 2,812/15,164 (18.54%) | 1,755/2,812 (62.41%) |
| delivered | product_first=bnpl_merchant, region=Luzon | Android | 10318 | 620 | 3 | 1220 | 8475 | 623/10,318 (6.04%) | 1,840/10,318 (17.83%) | 1,220/1,840 (66.30%) |
| delivered | product_first=bnpl_merchant, region=Luzon | iOS | 4382 | 295 | 182 | 442 | 3463 | 477/4,382 (10.89%) | 737/4,382 (16.82%) | 442/737 (59.97%) |
| delivered | product_first=bnpl_merchant, region=NCR | Android | 14109 | 852 | 3 | 1542 | 11712 | 855/14,109 (6.06%) | 2,394/14,109 (16.97%) | 1,542/2,394 (64.41%) |
| delivered | product_first=bnpl_merchant, region=NCR | iOS | 6528 | 467 | 255 | 820 | 4986 | 722/6,528 (11.06%) | 1,287/6,528 (19.72%) | 820/1,287 (63.71%) |
| delivered | region=NCR, acquisition_channel=merchant_pos | Android | 6758 | 405 | 1 | 824 | 5528 | 406/6,758 (6.01%) | 1,229/6,758 (18.19%) | 824/1,229 (67.05%) |
| delivered | region=NCR, acquisition_channel=merchant_pos | iOS | 2992 | 219 | 105 | 391 | 2277 | 324/2,992 (10.83%) | 610/2,992 (20.39%) | 391/610 (64.10%) |
| delivered | variant=(blank), product_first=wallet_loan | Android | 16706 | 993 | 2 | 2039 | 13672 | 995/16,706 (5.96%) | 3,032/16,706 (18.15%) | 2,039/3,032 (67.25%) |
| delivered | variant=(blank), product_first=wallet_loan | iOS | 7298 | 511 | 288 | 840 | 5659 | 799/7,298 (10.95%) | 1,351/7,298 (18.51%) | 840/1,351 (62.18%) |

## Attribution flag versus the ledger
Each row below partitions the same attempts. Flag miss share is ledger-only divided by both plus ledger-only. PH month uses send time.

| Scope | OS | Attempts | Both | Flag only | Ledger only | Neither | Flag rate | Ledger rate | Flag miss share |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| All | Android | 75857 | 4536 | 22 | 8762 | 62537 | 4,558/75,857 (6.01%) | 13,298/75,857 (17.53%) | 8,762/13,298 (65.89%) |
| All | iOS | 33262 | 2339 | 1371 | 3695 | 25857 | 3,710/33,262 (11.15%) | 6,034/33,262 (18.14%) | 3,695/6,034 (61.24%) |
| month=2026-09 | Android | 5762 | 332 | 1 | 394 | 5035 | 333/5,762 (5.78%) | 726/5,762 (12.60%) | 394/726 (54.27%) |
| month=2026-09 | iOS | 2416 | 166 | 106 | 132 | 2012 | 272/2,416 (11.26%) | 298/2,416 (12.33%) | 132/298 (44.30%) |
| month=2026-10 | Android | 17902 | 1006 | 6 | 1468 | 15422 | 1,012/17,902 (5.65%) | 2,474/17,902 (13.82%) | 1,468/2,474 (59.34%) |
| month=2026-10 | iOS | 7684 | 500 | 325 | 611 | 6248 | 825/7,684 (10.74%) | 1,111/7,684 (14.46%) | 611/1,111 (55.00%) |
| month=2026-11 | Android | 24351 | 1441 | 8 | 2389 | 20513 | 1,449/24,351 (5.95%) | 3,830/24,351 (15.73%) | 2,389/3,830 (62.38%) |
| month=2026-11 | iOS | 10869 | 683 | 458 | 993 | 8735 | 1,141/10,869 (10.50%) | 1,676/10,869 (15.42%) | 993/1,676 (59.25%) |
| month=2026-12 | Android | 27842 | 1757 | 7 | 4511 | 21567 | 1,764/27,842 (6.34%) | 6,268/27,842 (22.51%) | 4,511/6,268 (71.97%) |
| month=2026-12 | iOS | 12293 | 990 | 482 | 1959 | 8862 | 1,472/12,293 (11.97%) | 2,949/12,293 (23.99%) | 1,959/2,949 (66.43%) |
| channel=email | Android | 20376 | 744 | 5 | 2410 | 17217 | 749/20,376 (3.68%) | 3,154/20,376 (15.48%) | 2,410/3,154 (76.41%) |
| channel=email | iOS | 8931 | 388 | 226 | 975 | 7342 | 614/8,931 (6.87%) | 1,363/8,931 (15.26%) | 975/1,363 (71.53%) |
| channel=inapp | Android | 10597 | 639 | 4 | 1180 | 8774 | 643/10,597 (6.07%) | 1,819/10,597 (17.17%) | 1,180/1,819 (64.87%) |
| channel=inapp | iOS | 4714 | 337 | 186 | 507 | 3684 | 523/4,714 (11.09%) | 844/4,714 (17.90%) | 507/844 (60.07%) |
| channel=push | Android | 25198 | 1647 | 6 | 2822 | 20723 | 1,653/25,198 (6.56%) | 4,469/25,198 (17.74%) | 2,822/4,469 (63.15%) |
| channel=push | iOS | 11043 | 829 | 473 | 1244 | 8497 | 1,302/11,043 (11.79%) | 2,073/11,043 (18.77%) | 1,244/2,073 (60.01%) |
| channel=sms | Android | 10089 | 943 | 5 | 1336 | 7805 | 948/10,089 (9.40%) | 2,279/10,089 (22.59%) | 1,336/2,279 (58.62%) |
| channel=sms | iOS | 4420 | 487 | 283 | 544 | 3106 | 770/4,420 (17.42%) | 1,031/4,420 (23.33%) | 544/1,031 (52.76%) |
| channel=viber | Android | 9597 | 563 | 2 | 1014 | 8018 | 565/9,597 (5.89%) | 1,577/9,597 (16.43%) | 1,014/1,577 (64.30%) |
| channel=viber | iOS | 4154 | 298 | 203 | 425 | 3228 | 501/4,154 (12.06%) | 723/4,154 (17.40%) | 425/723 (58.78%) |
| program=activation | Android | 18379 | 919 | 5 | 2098 | 15357 | 924/18,379 (5.03%) | 3,017/18,379 (16.42%) | 2,098/3,017 (69.54%) |
| program=activation | iOS | 8090 | 471 | 275 | 949 | 6395 | 746/8,090 (9.22%) | 1,420/8,090 (17.55%) | 949/1,420 (66.83%) |
| program=first_avail_nudge | Android | 6834 | 467 | 4 | 564 | 5799 | 471/6,834 (6.89%) | 1,031/6,834 (15.09%) | 564/1,031 (54.70%) |
| program=first_avail_nudge | iOS | 3002 | 229 | 127 | 272 | 2374 | 356/3,002 (11.86%) | 501/3,002 (16.69%) | 272/501 (54.29%) |
| program=promo | Android | 21700 | 951 | 5 | 2262 | 18482 | 956/21,700 (4.41%) | 3,213/21,700 (14.81%) | 2,262/3,213 (70.40%) |
| program=promo | iOS | 9488 | 489 | 305 | 898 | 7796 | 794/9,488 (8.37%) | 1,387/9,488 (14.62%) | 898/1,387 (64.74%) |
| program=repayment_reminder | Android | 17666 | 1674 | 6 | 2465 | 13521 | 1,680/17,666 (9.51%) | 4,139/17,666 (23.43%) | 2,465/4,139 (59.56%) |
| program=repayment_reminder | iOS | 7695 | 858 | 484 | 997 | 5356 | 1,342/7,695 (17.44%) | 1,855/7,695 (24.11%) | 997/1,855 (53.75%) |
| program=upsell_limit | Android | 9468 | 395 | 2 | 1292 | 7779 | 397/9,468 (4.19%) | 1,687/9,468 (17.82%) | 1,292/1,687 (76.59%) |
| program=upsell_limit | iOS | 4153 | 230 | 127 | 536 | 3260 | 357/4,153 (8.60%) | 766/4,153 (18.44%) | 536/766 (69.97%) |
| program=winback | Android | 1810 | 130 | 0 | 81 | 1599 | 130/1,810 (7.18%) | 211/1,810 (11.66%) | 81/211 (38.39%) |
| program=winback | iOS | 834 | 62 | 53 | 43 | 676 | 115/834 (13.79%) | 105/834 (12.59%) | 43/105 (40.95%) |
| campaign_id=activation_q4 | Android | 18379 | 919 | 5 | 2098 | 15357 | 924/18,379 (5.03%) | 3,017/18,379 (16.42%) | 2,098/3,017 (69.54%) |
| campaign_id=activation_q4 | iOS | 8090 | 471 | 275 | 949 | 6395 | 746/8,090 (9.22%) | 1,420/8,090 (17.55%) | 949/1,420 (66.83%) |
| campaign_id=first_avail_nudge_q4 | Android | 6834 | 467 | 4 | 564 | 5799 | 471/6,834 (6.89%) | 1,031/6,834 (15.09%) | 564/1,031 (54.70%) |
| campaign_id=first_avail_nudge_q4 | iOS | 3002 | 229 | 127 | 272 | 2374 | 356/3,002 (11.86%) | 501/3,002 (16.69%) | 272/501 (54.29%) |
| campaign_id=promo_q4 | Android | 21700 | 951 | 5 | 2262 | 18482 | 956/21,700 (4.41%) | 3,213/21,700 (14.81%) | 2,262/3,213 (70.40%) |
| campaign_id=promo_q4 | iOS | 9488 | 489 | 305 | 898 | 7796 | 794/9,488 (8.37%) | 1,387/9,488 (14.62%) | 898/1,387 (64.74%) |
| campaign_id=repay_alwayson | Android | 240 | 35 | 1 | 28 | 176 | 36/240 (15.00%) | 63/240 (26.25%) | 28/63 (44.44%) |
| campaign_id=repay_alwayson | iOS | 85 | 7 | 6 | 7 | 65 | 13/85 (15.29%) | 14/85 (16.47%) | 7/14 (50.00%) |
| campaign_id=repayment_reminder_q4 | Android | 17426 | 1639 | 5 | 2437 | 13345 | 1,644/17,426 (9.43%) | 4,076/17,426 (23.39%) | 2,437/4,076 (59.79%) |
| campaign_id=repayment_reminder_q4 | iOS | 7610 | 851 | 478 | 990 | 5291 | 1,329/7,610 (17.46%) | 1,841/7,610 (24.19%) | 990/1,841 (53.78%) |
| campaign_id=upsell_limit_q4 | Android | 9468 | 395 | 2 | 1292 | 7779 | 397/9,468 (4.19%) | 1,687/9,468 (17.82%) | 1,292/1,687 (76.59%) |
| campaign_id=upsell_limit_q4 | iOS | 4153 | 230 | 127 | 536 | 3260 | 357/4,153 (8.60%) | 766/4,153 (18.44%) | 536/766 (69.97%) |
| campaign_id=winback_nov | Android | 1810 | 130 | 0 | 81 | 1599 | 130/1,810 (7.18%) | 211/1,810 (11.66%) | 81/211 (38.39%) |
| campaign_id=winback_nov | iOS | 834 | 62 | 53 | 43 | 676 | 115/834 (13.79%) | 105/834 (12.59%) | 43/105 (40.95%) |

## Telemetry coverage on the comparison attempts

| Channel | OS | Attempts | Delivered | Delivery blank/invalid | Open blank | Click blank | Delivered open blank | Delivered click blank |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| All | Android | 75857 | 74,677/75,857 (98.44%) | 0 | 45,884/75,857 (60.49%) | 43,720/75,857 (57.63%) | 45,151/74,677 (60.46%) | 43,021/74,677 (57.61%) |
| All | iOS | 33262 | 32,741/33,262 (98.43%) | 0 | 20,177/33,262 (60.66%) | 19,289/33,262 (57.99%) | 19,839/32,741 (60.59%) | 18,966/32,741 (57.93%) |
| email | Android | 20376 | 20,073/20,376 (98.51%) | 0 | 0/20,376 (0.00%) | 0/20,376 (0.00%) | 0/20,073 (0.00%) | 0/20,073 (0.00%) |
| email | iOS | 8931 | 8,802/8,931 (98.56%) | 0 | 0/8,931 (0.00%) | 0/8,931 (0.00%) | 0/8,802 (0.00%) | 0/8,802 (0.00%) |
| inapp | Android | 10597 | 10,419/10,597 (98.32%) | 0 | 10,597/10,597 (100.00%) | 9,939/10,597 (93.79%) | 10,419/10,419 (100.00%) | 9,770/10,419 (93.77%) |
| inapp | iOS | 4714 | 4,638/4,714 (98.39%) | 0 | 4,714/4,714 (100.00%) | 4,430/4,714 (93.98%) | 4,638/4,638 (100.00%) | 4,357/4,638 (93.94%) |
| push | Android | 25198 | 24,785/25,198 (98.36%) | 0 | 25,198/25,198 (100.00%) | 23,692/25,198 (94.02%) | 24,785/24,785 (100.00%) | 23,304/24,785 (94.02%) |
| push | iOS | 11043 | 10,861/11,043 (98.35%) | 0 | 11,043/11,043 (100.00%) | 10,439/11,043 (94.53%) | 10,861/10,861 (100.00%) | 10,269/10,861 (94.55%) |
| sms | Android | 10089 | 9,947/10,089 (98.59%) | 0 | 10,089/10,089 (100.00%) | 10,089/10,089 (100.00%) | 9,947/9,947 (100.00%) | 9,947/9,947 (100.00%) |
| sms | iOS | 4420 | 4,340/4,420 (98.19%) | 0 | 4,420/4,420 (100.00%) | 4,420/4,420 (100.00%) | 4,340/4,340 (100.00%) | 4,340/4,340 (100.00%) |
| viber | Android | 9597 | 9,453/9,597 (98.50%) | 0 | 0/9,597 (0.00%) | 0/9,597 (0.00%) | 0/9,453 (0.00%) | 0/9,453 (0.00%) |
| viber | iOS | 4154 | 4,100/4,154 (98.70%) | 0 | 0/4,154 (0.00%) | 0/4,154 (0.00%) | 0/4,100 (0.00%) | 0/4,100 (0.00%) |

## Ledger conversion and modeled channel costs

| Scope | Unit | OS | Converted | Denominator | Client clusters | Rate | Clustered 95% CI |
| --- | --- | --- | --- | --- | --- | --- | --- |
| All | send | iOS | 6034 | 33262 | 3671 | 18.14% | 17.19% to 19.09% |
| All | send | Android | 13298 | 75857 | 8242 | 17.53% | 16.88% to 18.18% |
| All | user | iOS | 1608 | 3671 | 3671 | 43.80% | 42.20% to 45.41% |
| All | user | Android | 3465 | 8242 | 8242 | 42.04% | 40.97% to 43.11% |
| Push | send | iOS | 2073 | 11043 | 3192 | 18.77% | 17.65% to 19.90% |
| Push | send | Android | 4469 | 25198 | 7228 | 17.74% | 16.99% to 18.48% |
| Push | user | iOS | 971 | 3192 | 3192 | 30.42% | 28.82% to 32.02% |
| Push | user | Android | 2038 | 7228 | 7228 | 28.20% | 27.16% to 29.23% |
| All delivered | send | iOS | 5942 | 32741 | 3667 | 18.15% | 17.20% to 19.10% |
| All delivered | send | Android | 13103 | 74677 | 8233 | 17.55% | 16.90% to 18.20% |
| All delivered | user | iOS | 1596 | 3667 | 3667 | 43.52% | 41.92% to 45.13% |
| All delivered | user | Android | 3448 | 8233 | 8233 | 41.88% | 40.81% to 42.95% |
| Push delivered | send | iOS | 2035 | 10861 | 3178 | 18.74% | 17.61% to 19.87% |
| Push delivered | send | Android | 4406 | 24785 | 7192 | 17.78% | 17.03% to 18.52% |
| Push delivered | user | iOS | 958 | 3178 | 3178 | 30.14% | 28.55% to 31.74% |
| Push delivered | user | Android | 2021 | 7192 | 7192 | 28.10% | 27.06% to 29.14% |


| Scope | Unit | iOS minus Android (pp) | Clustered 95% CI (pp) |
| --- | --- | --- | --- |
| All | send | +0.61 | -0.54 to +1.76 |
| All | user | +1.76 | -0.16 to +3.69 |
| Push | send | +1.04 | -0.31 to +2.38 |
| Push | user | +2.22 | +0.32 to +4.13 |
| All delivered | send | +0.60 | -0.55 to +1.75 |
| All delivered | user | +1.64 | -0.28 to +3.57 |
| Push delivered | send | +0.96 | -0.40 to +2.32 |
| Push delivered | user | +2.04 | +0.14 to +3.95 |


| Channel | OS | Attempts | PHP per send | Modeled PHP |
| --- | --- | --- | --- | --- |
| email | Android | 20376 | 0.10 | 2,037.60 |
| email | iOS | 8931 | 0.10 | 893.10 |
| inapp | Android | 10597 | 0.00 | 0.00 |
| inapp | iOS | 4714 | 0.00 | 0.00 |
| push | Android | 25198 | 0.00 | 0.00 |
| push | iOS | 11043 | 0.00 | 0.00 |
| sms | Android | 10089 | 0.60 | 6,053.40 |
| sms | iOS | 4420 | 0.60 | 2,652.00 |
| viber | Android | 9597 | 0.35 | 3,358.95 |
| viber | iOS | 4154 | 0.35 | 1,453.90 |


| OS | All-channel modeled PHP |
| --- | --- |
| Android | 11,449.95 |
| iOS | 4,999.00 |

## Like-for-like ledger comparisons
Rates in each row are per attempt. Differences are iOS minus Android in percentage points.

| Scope | Field | Level | iOS | Android | Gap (pp) |
| --- | --- | --- | --- | --- | --- |
| All | channel | email | 1,363/8,931 (15.26%) | 3,154/20,376 (15.48%) | -0.22 |
| All | channel | inapp | 844/4,714 (17.90%) | 1,819/10,597 (17.17%) | +0.74 |
| All | channel | push | 2,073/11,043 (18.77%) | 4,469/25,198 (17.74%) | +1.04 |
| All | channel | sms | 1,031/4,420 (23.33%) | 2,279/10,089 (22.59%) | +0.74 |
| All | channel | viber | 723/4,154 (17.40%) | 1,577/9,597 (16.43%) | +0.97 |
| All | program | activation | 1,420/8,090 (17.55%) | 3,017/18,379 (16.42%) | +1.14 |
| All | program | first_avail_nudge | 501/3,002 (16.69%) | 1,031/6,834 (15.09%) | +1.60 |
| All | program | promo | 1,387/9,488 (14.62%) | 3,213/21,700 (14.81%) | -0.19 |
| All | program | repayment_reminder | 1,855/7,695 (24.11%) | 4,139/17,666 (23.43%) | +0.68 |
| All | program | upsell_limit | 766/4,153 (18.44%) | 1,687/9,468 (17.82%) | +0.63 |
| All | program | winback | 105/834 (12.59%) | 211/1,810 (11.66%) | +0.93 |
| All | product_first | bnpl_merchant | 2,860/15,415 (18.55%) | 6,007/34,465 (17.43%) | +1.12 |
| All | product_first | cash_loan | 1,781/10,231 (17.41%) | 4,170/24,024 (17.36%) | +0.05 |
| All | product_first | wallet_loan | 1,393/7,616 (18.29%) | 3,121/17,368 (17.97%) | +0.32 |
| All | engaged_recency | lapsed | 3,264/17,799 (18.34%) | 7,214/42,564 (16.95%) | +1.39 |
| All | engaged_recency | recent | 2,770/15,463 (17.91%) | 6,084/33,293 (18.27%) | -0.36 |
| All | segment_current | Active | 1,867/9,670 (19.31%) | 4,469/22,699 (19.69%) | -0.38 |
| All | segment_current | Churned | 1,165/5,301 (21.98%) | 2,359/11,655 (20.24%) | +1.74 |
| All | segment_current | Dormant | 1,589/7,937 (20.02%) | 3,413/17,790 (19.18%) | +0.84 |
| All | segment_current | New | 1,413/10,354 (13.65%) | 3,057/23,713 (12.89%) | +0.76 |
| All | credit_band | PHP 0–4,999 | 3,232/17,130 (18.87%) | 6,646/37,508 (17.72%) | +1.15 |
| All | credit_band | PHP 10,000+ | 978/5,403 (18.10%) | 2,087/12,178 (17.14%) | +0.96 |
| All | credit_band | PHP 5,000–9,999 | 1,824/10,729 (17.00%) | 4,565/26,171 (17.44%) | -0.44 |
| Push | program | activation | 624/3,321 (18.79%) | 1,263/7,456 (16.94%) | +1.85 |
| Push | program | first_avail_nudge | 211/1,081 (19.52%) | 410/2,487 (16.49%) | +3.03 |
| Push | program | promo | 435/2,843 (15.30%) | 970/6,539 (14.83%) | +0.47 |
| Push | program | repayment_reminder | 545/2,254 (24.18%) | 1,236/5,239 (23.59%) | +0.59 |
| Push | program | upsell_limit | 225/1,254 (17.94%) | 513/2,825 (18.16%) | -0.22 |
| Push | program | winback | 33/290 (11.38%) | 77/652 (11.81%) | -0.43 |
| Push | product_first | bnpl_merchant | 971/5,088 (19.08%) | 1,979/11,441 (17.30%) | +1.79 |
| Push | product_first | cash_loan | 638/3,411 (18.70%) | 1,443/8,045 (17.94%) | +0.77 |
| Push | product_first | wallet_loan | 464/2,544 (18.24%) | 1,047/5,712 (18.33%) | -0.09 |
| Push | engaged_recency | lapsed | 1,117/5,895 (18.95%) | 2,416/14,139 (17.09%) | +1.86 |
| Push | engaged_recency | recent | 956/5,148 (18.57%) | 2,053/11,059 (18.56%) | +0.01 |
| Push | segment_current | Active | 596/3,097 (19.24%) | 1,431/7,363 (19.44%) | -0.19 |
| Push | segment_current | Churned | 388/1,723 (22.52%) | 797/3,785 (21.06%) | +1.46 |
| Push | segment_current | Dormant | 526/2,586 (20.34%) | 1,097/5,755 (19.06%) | +1.28 |
| Push | segment_current | New | 563/3,637 (15.48%) | 1,144/8,295 (13.79%) | +1.69 |
| Push | credit_band | PHP 0–4,999 | 1,095/5,720 (19.14%) | 2,235/12,489 (17.90%) | +1.25 |
| Push | credit_band | PHP 10,000+ | 329/1,743 (18.88%) | 694/4,047 (17.15%) | +1.73 |
| Push | credit_band | PHP 5,000–9,999 | 649/3,580 (18.13%) | 1,540/8,662 (17.78%) | +0.35 |

Joint standardization uses pooled send counts as fixed weights within common-support cells. Two sensitivity thresholds are shown for the minimum sends per OS in a cell. These point estimates are descriptive.

| Scope | Min per OS | Cells | iOS coverage | Android coverage | Std iOS | Std Android | Std gap (pp) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| All | 1 | 1210 | 33,259/33,262 (99.99%) | 75,743/75,857 (99.85%) | 17.98% | 17.50% | +0.47 |
| All | 20 | 580 | 27,126/33,262 (81.55%) | 60,070/75,857 (79.19%) | 18.25% | 17.63% | +0.62 |
| Push | 1 | 306 | 11,043/11,043 (100.00%) | 25,198/25,198 (100.00%) | 18.71% | 17.71% | +1.00 |
| Push | 20 | 197 | 9,962/11,043 (90.21%) | 22,094/25,198 (87.68%) | 19.09% | 17.64% | +1.44 |

