# PayLa live session: run plan for Haji

Draft, 8 December 2026. These are your private notes. Keep them off the shared screen.

## The five answers

| Task | Decision | Number to remember |
|---|---|---|
| 1. CEO claims | Stop all three as written | Cashback 14.03%, limit increase 9.97%, no offer 14.29% |
| 2. Winback | Scale neither. Retest B only with a clean holdout and Risk approval | A is PHP 44,554 per 1,000 assigned worse than no offer and B is PHP 18,923 worse, counting all ledger loans |
| 3. Channels | Keep push and email as they are, test SMS and in-app, stop expanding Viber promos | SMS is 4.76 points ahead of push raw, 0.60 behind on a like-for-like program mix |
| 4. Campaign | Test a first-loan message with no incentive, only if the test fills within 4 months | 2,064 customers, about PHP 21,500 at +3 points |
| 5. Email | Rewritten, not ready to send | 15 values to fill and 5 legal questions open |

## Before the call

1. Open Terminal and run this. Keep the quotes, because the path has spaces.

```sh
cd "/Users/haji/Optimization/Agent tự động/javis/brains/Brain Default/teams/tm_4348c6f4c6c57a64"
cp payla-live.py payla-live-backup.py
python3 payla-live.py > payla-output.txt
```

2. Expect about 2 seconds. The default run worked on this Mac on 8 December. The Auditor also ran the what-if commands below. Time a full spoken rehearsal on your machine.
3. Check that `payla-output.txt` shows A-control at -43,194 and B-control at -15,316 in the borrower-based proxy.
4. Open `bad_email_example.html` and `payla-winback-email.html` in a browser. The new email hasn't been previewed yet.
5. Open `payla-agent-setup.md`, `payla-claims-winback.md`, `payla-channels.md` and `payla-campaign-brief.md`.
6. Close personal chats, email and notifications. Share one window, not the whole desktop.

## 60-minute plan

| Minutes | Part |
|---|---|
| 0-4 | Opening and agent setup |
| 4-14 | Task 1: three claims |
| 14-24 | Task 2: winback decision |
| 24-34 | Task 3: channels |
| 34-44 | Task 4: campaign brief |
| 44-51 | Task 5: email |
| 51-58 | Their changed figure |
| 58-60 | Close |

If they change a figure earlier, do it then and shorten Task 3 first.

### 0-4: opening

> "Before we start: I used AI agents to prepare the analysis and the drafts before this call. I'll show you how they're set up, rerun the numbers here, and explain the decisions. If you'd rather I start from the raw files, I'm happy to do that."

Show `payla-agent-setup.md` for one minute.

If they want a fresh start, close the prepared files. Open the CSVs and work in this order: remove duplicate sends, join to the loan ledger, compare A, B and control, then subtract costs. Ask whether you may use an agent for the code.

### 4-14: Task 1, three claims

Spend 1 minute on the data and 3 on each claim. Show `payla-claims-winback.md`, then run:

```sh
python3 payla-live.py | tee payla-output.txt | sed -n '/^CLAIM 1/,/^TASK 3/p'
```

**Data, 1 minute**

> "I use the loan ledger for results. The frontend flag disagrees with it on about 13% of the sends I checked, so I don't use the flag to make decisions."

**Claim 1, cashback beat the limit increase: stop**

> "I couldn't reproduce 10.5% against 7.3%. In the ledger it's 14.0% for cashback and 10.0% for the limit increase, but customers with no offer borrowed at 14.3%. So the report compared two offers and left out the group that got neither."

The limit to admit: the groups weren't alike. 70% of A was recently engaged, against 22% of B and 46% of control.

**Claim 2, iOS converts almost twice as well: stop**

> "That gap comes mostly from the frontend flag. On push, it marked 473 iOS sends as converted with no matching loan in the ledger, against 6 on Android. The ledger shows 18.8% for iOS and 17.7% for Android, and that doesn't justify moving budget."

If they ask about missed loans: the flag misses them at about the same rate on both, roughly 11% of push sends.

The limit to admit: two different filters give the reported numbers, so I can't say which one the report used. There is also no push holdout by device.

**Claim 3, the December promo worked: stop**

> "December loans are up 42% on November in this file. But they were rising before the late-December sends, and they also rose among customers with no logged promo delivery in that burst. I can't say the promo caused it."

Two limits to admit:
- The file includes dates after 8 December. In the first seven days, December had 646 loans and November had 710.
- I'm reading the 26-28 December send spike as the holiday promo. The file has only one promo ID, which started in September.

The 42% uses 3,816 and 2,684 loans with a positive amount, by Manila date. Keeping the 22 zero or negative rows in those two months gives 3,828 and 2,694, and the increase is still about 42%. The full extract has 30 zero or negative rows.

### 14-24: Task 2, winback

```sh
python3 payla-live.py | grep -E "^(PayLa|A-|B-|A break-even)"
```

> "I'd scale neither. Cashback pays PHP 300 to everyone who borrows, including people who'd have borrowed anyway, so only PHP 50 of the PHP 350 margin is left. Counting every ledger loan, A loses PHP 44,554 per 1,000 assigned versus the logged holdout. With the observed loans per borrower held fixed, A would need 71.84% borrower conversion to break even."

> "B costs almost nothing, so it's the better one to retest. I'd want a clean holdout and Risk's approval of the limit increase first."

| Against no offer | Lift, points (95% interval) | Borrower-proxy net PHP per 1,000 (95% interval) |
|---|---:|---:|
| A, cashback | -0.25 (-3.30 to +2.69) | -43,194 (-51,336 to -35,051) |
| B, limit increase | -4.32 (-7.19 to -1.56) | -15,316 (-25,145 to -5,486) |

The limit to admit: 63% of the control group got another campaign within seven days, against 43% of A and 45% of B. The intervals don't cover that problem. Say "B trailed the holdout", not "B reduced borrowing".

### 24-34: Task 3, channels

Show the funding list in `payla-channels.md`, then run:

```sh
grep "All | Unmeasured" payla-output.txt
sed -n '/^CHANNEL MIX/,$p' payla-output.txt
```

> "No channel has proven that it adds loans, because none has its own holdout. Attribution tells me who was touched before a loan, not who borrowed because of it."

> "SMS looks best because 80% of it is repayment reminders, which go to people already borrowing. On a like-for-like program mix it's slightly behind push, and it's 53% of send cost. I'd keep the required reminders and test one extra activation SMS."

- SMS is overrated by the raw numbers. In-app may be underrated, because 94% of its clicks are blank.
- Don't trust push, in-app or SMS opens: all are blank. Over 93% of push and in-app clicks are blank, and all SMS clicks are.

The limit to admit: the like-for-like comparison still isn't an experiment. Don't call the attributed PHP figures profit.

### 34-44: Task 4, campaign brief

Show `payla-campaign-brief.md`. `payla-live.py` doesn't calculate this task, so do the sum aloud.

> "I'd test a first-loan message for approved customers who haven't borrowed. It's the biggest audience available today, 2,064 people. There's no cashback, because Task 2 showed what that costs."

> "The money is modest: about PHP 21,500 if borrowing rises 3 points. So I'd only start if live data shows the test can fill within four months. At the projected 711 new customers a month it passes by just 28 people, and at November's 300 it fails."

`2,064 × 3% × PHP 350 = PHP 21,672`, less PHP 158 for sends, is about PHP 21,500.

The limits to admit: 3 points is a planning assumption, and the audience is counted at 8 December. The four-month limit, and holding any scale-up until first repayments are in, are judgment calls, not findings from the data.

### 44-51: Task 5, email

Show the old email, then the new one, then the sign-off table in `payla-email-signoff.md`.

> "The original promises 0% forever and says pay us back whenever you want. For a lender, those lines can harm customers, so I fixed them before the style."

> "The new one has one button, shows the cost first, and says it's fine to do nothing. I left the loan terms blank because I won't invent them. Product, Finance and Legal fill and approve those."

The limit to admit: the legal citations haven't been checked against current Philippine texts. They are questions for Legal.

### 51-58: their changed figure

1. Repeat the change back: "So cashback drops to 100, and everything else stays the same?"
2. Say which way you expect the answer to move.
3. Run the command, then read out the first line to confirm the inputs.
4. State the new decision, or say that it hasn't changed and why.

### 58-60: close

> "I'd stop all three claims, scale neither offer, and keep channel spend where it is until we have holdouts. The first thing I'd fix is the test setup, because it's behind most of these open questions."

## Extension to 90 minutes

| Minutes | Part |
|---|---|
| 60-70 | Second changed figure, or the lapsed-only question below |
| 70-80 | Give an agent one small live request, then check its answer against the script |
| 80-87 | Design a clean winback test on a blank page |
| 87-90 | Close |

At 60 minutes, move the close to the end.

For the live request, you could ask: "Recalculate A against control for lapsed customers only and show the formula." Check it against the lapsed numbers below.

For the clean test, cover these six points: lapsed customers only, random split at one time, the same rule for other messages, ledger loans per assigned customer, sample size set beforehand, and repayment as a guardrail.

## What-if questions

The Auditor reproduced these calculator outputs with SQLite. The net figures below use the borrower-based proxy. For the assignment's per-loan economics, use the ledger-loan formula under Hard questions.

Add `| grep -E "^(PayLa|A-|B-|A break-even)"` to each command to keep the output short.

| Change | Command | A vs no offer, per 1,000 | B vs no offer, per 1,000 | Decision |
|---|---|---:|---:|---|
| Margin 500 | `python3 payla-live.py --margin 500` | -43,576 | -21,788 | Same. Margin can't help when there's no extra borrowing |
| Margin 300 | `python3 payla-live.py --margin 300` | -43,066 | -13,158 | Same. The whole margin goes to cashback |
| Cashback 100 | `python3 payla-live.py --cashback 100` | -15,132 | -15,316 | Same. A and B are about level, both behind no offer |
| Cashback 0 | `python3 payla-live.py --cashback 0` | -1,101 | -15,316 | Same. The recorded lift is below zero even before cashback |
| 14-day results, 7-day cashback | `python3 payla-live.py --window 14` | -47,699 | -20,808 | Same |
| 14-day results and cashback | `python3 payla-live.py --window 14 --cashback-days 14` | -65,606 | -20,808 | Same. More people get paid |
| Margin 300, cashback 100, 14-day results | `python3 payla-live.py --margin 300 --cashback 100 --window 14` | -18,866 | -17,866 | Same. Checked by the Auditor |

**How to judge a new answer.** Look at A and B against control first, then at A against B. If the net value is above zero but the interval includes zero, call it a reason to test, not to scale. If it's clearly above zero, the group-balance problem still has to be fixed before scaling.

**Changed send cost.** Edit line 17 of `payla-live.py`, for example `SEND_COSTS = {"sms": 0.70}`, save and rerun. Set it back to `{}` afterwards. SMS at 0.70 needs 2.0 extra loans per 1,000 sends, up from 1.7. Doubling every send cost only moves A by about PHP 209 per 1,000, so it doesn't change Task 2.

**Changed margin in Task 4.** Use `2,064 × lift × margin - 158`. At +3 points, a margin of 200 gives about PHP 12,200, and 500 gives about PHP 30,800.

**Changed lift in Task 4.** Using the stated 15.32% baseline and power assumptions, a 2-point lift needs 5,359 customers per group, 3 points needs 2,440 and 5 points needs 919. Smaller effects need much bigger tests.

## Hard questions

**"The margin is per loan. Why do you count borrowers?"**
"I count each customer once for conversion and cashback, then count every qualifying ledger loan for margin. A is PHP 44,554 per 1,000 behind the logged holdout and B is PHP 18,923 behind. The calculator also shows the one-loan-per-borrower proxy."
The loan counts are 195 for A's 1,290 customers, 141 for B's 1,354 and 139 for control's 882. Multiply the difference in loans per assigned customer by the margin, then subtract cashback per assigned customer and the difference in send cost. Multiply by 1,000.

**"Loans doubled right after the 26 December sends. Isn't that the promo?"**
"It might be part of it. The daily loan rate rose about 128% for customers who got those sends, and about 83% for those who didn't. But the groups weren't random, and the people who got them were already borrowing more. So it's a good reason to run a holdout, not proof."
The rates are 12.65 to 28.90, and 9.85 to 18.02, loans per 1,000 customers a day.

**"Your control group is contaminated. Why trust it?"**
"I don't trust it for an exact lift. But holding A's result fixed, the no-offer rate would have to be below about 2% in the borrower-based proxy for A to break even, and we recorded 14%. So I'm confident about not scaling A. B is less certain: it would break even if the true no-offer rate were below about 9.9%. That's why B gets a retest."

**"The groups aren't balanced. Can't you just adjust?"**
"Partly. With the same recency mix, A's lead over B drops from 4.1 points to 0.9, and the interval includes zero. But recency is a snapshot and may have been recorded after the campaign, so adjusting isn't a substitute for a proper random split."

**"Winback is for lapsed customers. What happens if you look only at them?"**
"Cashback looks better there: 11.7% borrowed, against 9.8% with no offer. That's 2 points, and the interval is about -2 to +6, so it isn't clear. In the borrower-based proxy, it still loses about PHP 28,400 per 1,000, because we pay all 11.7%. Cashback would have to be PHP 57.70 or less at that rate."

**"So did the limit increase put people off?"**
"I can't say that. B had far fewer recently engaged customers. With the same recency mix, its gap to control shrinks from 4.3 points to about 1.9, and the interval includes zero."

**"Last-touch says SMS brings in 1,437 loans. Why not fund it?"**
"Those loans happened after an SMS. Most of those messages were repayment reminders to active borrowers. A holdout would show how many wouldn't have happened without it."

**"What if we can't run holdouts?"**
"Then I'd stagger the rollout in random waves and compare customers messaged now with those messaged later. Without either, I'd control cost and frequency and not claim lift."

**"What did you do, and what did the AI do?"**
"The agents did the calculations, the checks and the first drafts. The decisions are mine, and I can explain the formula behind each one." Only say this once you've done the rehearsal below.

**If you don't know:** "I don't have that in this data. I'd check it by..." and name the one file or person you need.

## If something fails

| Problem | What to do |
|---|---|
| Script gives an error | Run `python3 payla-live-backup.py`. If that fails too, say so, open `payla-output.txt` and tell them it's a saved run |
| Data folder not found | Add `--data-folder "/path/to/Payla"` |
| Agent is slow or unavailable | Carry on without it. The script doesn't need an agent or the internet |
| A changed figure can't be run | Use the formulas below with a calculator |
| A live answer differs from your notes | Stop and say so. Check the inputs on the first line, then the window, then the customer counts. Don't defend the old number |
| Screen share fails | Read out the decision and its one number from the first table |

## Rehearsal: explain each one without notes

1. **Borrowing rate:** customers who borrowed ÷ everyone assigned, including failed sends. A is 181 ÷ 1,290 = 14.03%.
2. **Lift:** offer rate minus no-offer rate. A is 14.03% - 14.29% = -0.25 points, using unrounded rates.
3. **Borrower-proxy net value per customer, A:** `350 × lift - 300 × A's borrowing rate - send cost`. That is -0.89 - 42.09 - 0.21 = about -43.19. Multiply by 1,000.
4. **Net value per customer, B:** the same without cashback. -15.10 - 0.21 = about -15.32.
5. **Break-even for A in the borrower-based proxy:** `(350 × 126/882 + 269.75/1,290) ÷ (350 - 300)` = 100.42%.
6. **Channel break-even:** `1,000 × send cost ÷ 350`. SMS is 1.71 extra loans per 1,000 sends.
7. **Campaign value:** `customers × lift × 350 - send cost`.
8. **95% interval:** the range of true effects that fit the data. It covers chance, not a badly split test.
9. **Attributed and incremental:** attributed means a loan came after a message. Incremental means it wouldn't have happened without it.
10. **Full run:** do the 60 minutes once aloud with a timer, including one changed figure you haven't practised.
