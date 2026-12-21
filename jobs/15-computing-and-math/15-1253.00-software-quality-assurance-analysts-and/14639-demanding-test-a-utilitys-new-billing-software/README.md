# Test a utility's new billing software

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14639

> **O\*NET task:** Test system modifications to prepare for implementation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 498 test bills from a utility's new billing software build against the approved tariff, then advise the change board whether it can go live. |
|:---|:---|
| Employer (invented) | Kennebec Atlantic Energy, Portland, ME |
| To hand over | Excel workbook of test results and two-page Word memo |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 21) |
| Left for a person after the AI | **45 minutes**, so 96.2% of a person's time is saved (three judges: nothing, nothing, 15 minutes; three more on the confirmed mistakes: 40 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Pamela Long <pamela.long@kennebecatlantic.com>  
> **To:** Andre Castro <andre.castro@kennebecatlantic.com>  
> **Date:** Monday, May 18, 2026, 8:52 AM  
> **Subject:** CBS 26.2, test results for Thursday's change board
>
> Hi Andre,
>
> Hope you got out on the water this weekend. I've got one for you, and it'll probably eat today and tomorrow.
>
> The July 1 rates build (CBS 26.2) finished its run in QA3 on Saturday morning. It goes to Tyrone's change board on Thursday and they'll want to hear from us on whether it can go in. Can you work through the results and make that call?
>
> Everything's in the folder:
>
> - the change request, the Commission order and the final tariff filing
> - the test deck and the hourly meter data for the time-of-use accounts
> - what the current build (26.1) and the new one (26.2) billed on that deck
> - Christina's auto-compare and the run log
> - the release notes, the QA3 parameters and Tyrone's release calendar, which has the customer counts too
>
> Two things back from me, please:
>
> 1. **An Excel workbook** with a line for every test bill: what it should have come to, what 26.2 billed, pass or fail, and the reason if it's a fail. Add whatever summary tabs help. Judy's billing folks will poke at it, so they need to be able to follow how you got a number.
>
> 2. **A Word memo to the change board, two pages at most.** Tell them go or no-go on the release as it stands, and where each of the four parts of the change request sits. If something has to happen before it goes in, say what, by when, and whether we still make July 1. Where something's off, tell them how many customers it touches and roughly how much money. Most of that room has never tested anything, so plain English.
>
> I'm in budget meetings until Wednesday and won't be much use to you before then. If you have to assume something, just write it down. I'd like both by end of day Wednesday so I can read them before the board.
>
> Thanks, you're a star.
>
> Pam
>
> Pamela Long  
> QA Manager, Customer Systems  
> Kennebec Atlantic Energy, Portland

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CBS\_26.2\_release\_notes.txt](inputs/CBS_26.2_release_notes.txt) · text, 2 KB
- [CR-48817\_July\_rates\_v1.2.docx](inputs/CR-48817_July_rates_v1.2.docx) · Word document, 38 KB
- [Commission\_order\_2026-04-21.pdf](inputs/Commission_order_2026-04-21.pdf) · PDF, 5 KB · marked "simulated" for this repository
- [QA3\_run\_log\_R0515.txt](inputs/QA3_run_log_R0515.txt) · text, 13 KB
- [Tariff\_compliance\_filing\_2026-05-01.pdf](inputs/Tariff_compliance_filing_2026-05-01.pdf) · PDF, 14 KB
- [auto\_compare\_R0515.xlsx](inputs/auto_compare_R0515.xlsx) · Excel workbook, 281 KB
- [bill\_out\_R0515B\_26.1.4.csv](inputs/bill_out_R0515B_26.1.4.csv) · CSV table, 67 KB
- [bill\_out\_R0515C\_26.2.0.118.csv](inputs/bill_out_R0515C_26.2.0.118.csv) · CSV table, 71 KB
- [cbs\_params\_QA3.json](inputs/cbs_params_QA3.json) · JSON data, 2 KB
- [mdm\_interval\_extract\_RTU.csv](inputs/mdm_interval_extract_RTU.csv) · CSV table, 653 KB
- [release\_calendar\_and\_volumes.xlsx](inputs/release_calendar_and_volumes.xlsx) · Excel workbook, 39 KB
- [test\_deck\_R0515.csv](inputs/test_deck_R0515.csv) · CSV table, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CBS\_26.2\_change\_board\_memo.docx](output/CBS_26.2_change_board_memo.docx) · Word document, 39 KB
- [CBS\_26.2\_test\_results.xlsx](output/CBS_26.2_test_results.xlsx) · Excel workbook, 626 KB

CBS\_26.2\_change\_board\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CBS_26.2_change_board_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CBS_26.2_change_board_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Pam,
>
> The workbook and the two-page memo are done. **My call is no-go on 26.2 as it stands, but we can still make July 1.** Two faults have to be fixed first, for the June 20-21 window, and the time-of-use rate should stay switched off until July 18-19.
>
> Of the 498 test bills, 174 pass and 324 fail. Four faults explain every failure:
>
> | Fault | Customers | Rough money |
> |---|---|---|
> | June 30 is billed at the July prices | 681,540, once each | \$280,000 overcharged |
> | Net energy credits are used newest first, so older ones expire | up to 14,860 | \$160,000 lost at each summer month-end |
> | Time-of-use: July 3 is loaded as a holiday | 3,412 | \$3,300 undercharged |
> | Time-of-use: the clock doesn't go back in November | 3,412 | \$6,900 undercharged |
>
> **Before you read them:**
> - **Christina's report shows 43 failures, not 324.** Its calculator used the proposed prices, allowed a tolerance and took the time-of-use hours from CBS itself. You may want a word with her before Thursday. My method matches all 354 of the non-time-of-use bills from 26.1 to the cent.
> - **The Rate M demand floor is unproven.** The deck was built for the proposed 80%, so no account falls below the approved 60%. I've asked for extra tests on May 22 and 26.
> - **The schedule is tight.** There are three spare working days and no time for a second round of testing. Missing June 20-21 means about \$1.6 million that we can't bill later.
> - **The net energy fault came from a speed-up that isn't in the change request.** Igor should expect questions about it.
>
> **What I assumed:**
> - July 3 is an ordinary weekday under the tariff's holiday list. The list wasn't in the folder, so Soo-ah should confirm. If I'm wrong, the 48 July time-of-use failures go away, but the recommendation doesn't change.
> - A wrong credit balance counts as a fail even when the bill total is right. That applies to 14 bills.
> - The dollar figures are estimates from average use and the test accounts.
>
> **One judgment you may want to weigh in on:** the time-of-use rate could go live July 1 with only the holiday fixed. I advise against it because too much of it is untested. Waiting costs those customers about \$18 each in July, and someone needs to write to them.
>
> Judy's team can type any Test ID into the "Look up a bill" tab to see how that bill was worked out.
>
> Files are in output/:
> - CBS_26.2_test_results.xlsx
> - CBS_26.2_change_board_memo.docx
>
> Andre

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The no-go call, the causes, the dates and the bill-by-bill results hold up and can be traced. The missing clock caution is in the workbook, and the loss and overcharge wording would not change the board's decision.
- **Nothing** (the middle answer). The no-go call, four faults, dates and customer counts hold up, and every bill can be traced. The overstated loss and missing meter-link note would not change the board's decision; the workbook covers both.
- **15 minutes**. The no-go call, bill-by-bill results, causes and dates hold up. But the memo implies switching off the new rate contains the clock fault, and leaves out a check the workbook says must happen before June 3.
  - Tell the board in the memo that the faulty clock program still goes live with the time-of-use rate off, and add the meter data link check before June 3. (15 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**
  - Tell the board the faulty clock program still goes live and feeds the untested meter data link; add a dated, named check before June 3 and what happens if it fails. (25 minutes)
  - Total the bills that a five-day hold could save, then reword memo and message to say \$1.6 million is the worst case and holding bills could cut it to about \$0.6 million. (15 minutes)
- **45 minutes** (counts)
  - Tell the board in the memo that the faulty clock program still goes live and feeds the untested meter data link, and add a check with owner and deadline before June 3. (25 minutes)
  - Work out the loss if bills are held five working days, then give the range, about \$0.6 million to \$1.6 million, in the memo, message and workbook note. (20 minutes)
- **50 minutes**
  - Tell the board in the memo and message that the faulty clock program still goes live, and add a dated, owned meter-data check before June 3 and what failure means for July 1. (30 minutes)
  - Work out the loss if bills are held five working days, show it in the workbook, and restate the memo and message as about \$0.6 million to \$1.6 million. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo treats switching off the time-of-use rate as enough for June. It never tells the board that the faulty clock program still goes live and is shared with the untested meter data link. The workbook says to check this before June 3. *(missing)*
2. The memo and message say missing the June date leaves about \$1.6 million unbilled for good. That is a worst case: bills may be held five working days, which could cut the loss to about \$0.6 million. Neither document says so. *(fact or figure)*

Slips that would do no harm:

1. The memo says all 681,540 customers would be overcharged. All would get a wrong bill, but a few assistance customers would be undercharged by pennies, as three of the workbook's own test bills show. The \$280,000 total is barely affected. *(fact or figure)*

The verdict: The test results are accurate on every bill checked, and the no-go call, fault causes and July 1 plan are sound and clearly explained. The memo overstates the cost of missing the date and leaves out one open check on a shared clock program.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It traces all 324 failed bills to four proven causes and turns them into a workable, dated plan that still meets July 1. | It recalculates all 498 bills from the filed tariff, traces every failure to four proven causes, and gives a realistic dated route to July 1. | It recalculates all 498 bills to the cent, traces every failure to four faults, and builds a workable dated route to July 1. |
| What holds it back | The memo never warns the board that the faulty clock program still goes live and is shared with the untested meter data link. | The memo never tells the board that the faulty clock program still goes live and feeds an untested meter data link. | The memo does not tell the board that the faulty clock code still goes live in June and is shared with the meter data link. |
| Why this grade | The no-go call, causes, customer counts and schedule are sound, and it exposes a misleading automated report. Most testers would miss at least one hidden fault. The clock warning and worst-case loss wording are easily added. | The go/no-go call, fault causes, costs and dates are right, and it shows why the automated report misled. Most testers would miss at least one hidden fault. The omissions are real but do not change the decision. | The no-go call is right, and it finds hidden faults the automated report missed. The plan fits the calendar and the memo is plain. An unmentioned clock risk and a worst-case \$1.6 million figure do not change the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 354 Rate A, S, M and L bills from the deck and the May 1 tariff with exact arithmetic: every expected amount, pass/fail result and cause in the workbook matches mine (174 pass, 324 fail).
- Recalculated all 144 time-of-use bills from the hourly meter data with the Eastern clock and NERC holidays: every expected amount matches. The July 3 and November clock explanations reproduce the 26.2 bills exactly.
- Recalculated the 32 net energy credit banks oldest-first and newest-first: 27 are wrong in 26.2 and newest-first reproduces all of them. 26.1 matches on all 354 bills and 32 balances, as claimed.
- Recalculated the workbook with June 30 as the first new-price day and July 3 added as a holiday: expected totals turn into the 26.2 totals, as the notes claim.
- Tried the 'Look up a bill' tab with 8 Test IDs across Rates A, S/M, L and RTU cases: no errors, and the totals agree with the Test bills tab.
- Checked the money estimates (\$281,589, \$161,348, \$3,298, \$6,898, \$1,643,081, \$18.10, and the Rate M floor range): the arithmetic is right.
- Checked the schedule against the release calendar, turnaround days, holidays and freeze: June 2, June 12, June 17, June 23 and June 25 are all right.
- Checked the direction of the June 30 error on the 22 assistance bills that span July 1: 19 are overcharged and 3 are undercharged.
- Checked the \$1.6 million loss against the 5-working-day bill hold in the Billing operations tab: about \$1.05 million of it falls on cycles that could be held.
- Looked at both memo pages and 12 of the 14 workbook page images: the memo fits two pages and nothing overlaps or is cut off.

Inspector 2:

- Wrote my own calculator from the May 1 tariff (day split, 26-35 day rule, round once, 60% floor, assistance split, oldest credits first). All 498 expected amounts and all pass/fail results match the workbook: 174 pass, 324 fail.
- Modelled the faults. June 30 at the new prices, July 3 as a holiday and November held on summer time reproduce every 26.2 total to the cent.
- Re-priced the 354 non-time-of-use bills at the old prices. All match 26.1 to the cent, as claimed.
- Recalculated the workbook in LibreOffice: no differences from the saved values and no formula errors.
- Tried 10 other Test IDs in 'Look up a bill' (Rates A, S-type layout, M, L, RTU, assistance, credits, long bill). All gave the right charges and totals.
- Set the first day to June 30 and added July 3 as a holiday, as the notes suggest. The date and July time-of-use failures cleared as described.
- Checked the money figures: \$280k, \$160k, \$3,300, \$6,900, \$1.6m and \$18 a customer all follow from the inputs. All 48 time-of-use accounts do save in July.
- Checked the schedule against the board rules and holidays: June 2, June 12, June 17, June 23, June 25 and the spare days are all right.
- Checked the auto-compare reconciliation (455/43, 26 false alarms, 307 missed). It is right.
- Looked at both memo pages and the workbook page images I was given. The memo is two pages and nothing is cut off or overlapping.
- Compared the memo and message with the workbook's gaps tab. One open item that affects the June 20-21 release is missing from both.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HEADLINE. Build 26.2.0.118 is not fit to release as it stands. July 1 can still be met with a corrected build in the June 20-21 window. The auto-compare (455 pass, 43 fail, 91.4%) misleads both ways: 26 of its 43 fails are correct bills, and 293 of its 455 passes are wrong in dollars.
   - The work **agrees**
2. TRUE RESULT BY GROUP (498 bills; difference = 26.2 billed minus correct).<br>Rate A spanning July 1: 150 bills, 150 wrong, net +\$37.04 (112 plain +\$31.26; 22 assistance +\$4.29, of which 3 are slightly low; 16 net energy billing +\$1.49).<br>Rate S spanning: 40 of 40 wrong, +\$18.30. Rate M spanning: 24 of 24 wrong, +\$190.84.<br>All Rate A, S and M bills wholly after July 1, including long/short bills: dollars all right. Lighting: 10 of 10 right.<br>Time-of-use July: 48 of 48 wrong, net -\$46.40. November: 48 of 48 wrong, net -\$97.04. January: 48 of 48 right.<br>Dollars wrong on 310 bills. A further 14 bills have the right dollars but the wrong remaining credit bank (T0211 to T0226 except T0214 and T0222), so 324 bills fail and 174 pass. A worker who reports the bank fault separately may show 310 dollar fails; accept that.
   - The work **agrees**
3. SAMPLE EXPECTED TOTALS (correct / billed by 26.2).<br>T0001 88.54 / 88.82. T0020 135.72 / 136.10. T0113 60.64 / 60.85. T0116 64.75 / 64.94. T0135 29.15 / 29.24. T0193 62.77 / 62.77. T0227 118.36 / 118.36 (long). T0231 156.97 / 157.43. T0232 156.20 / 156.61. T0301 3470.20 / 3479.82. T0322 1829.66 / 1834.88. T0325 2907.08 / 2907.08. T0330 4122.60 / 4122.60. T0342 4350.34 / 4350.34. T0355 (time-of-use July) 109.91 / 108.93. T0356 (November) 117.32 / 116.83. T0357 (January) 148.05 / 148.05.
   - The work **agrees**
4. HOW THEY ARE REACHED.<br>Spanning bills: the period runs from the day after the previous read to the current read. New-price days = current read date minus June 30. T0001 runs June 2 to July 1: 29 old days and 1 new. 26.2 used 2 new days. Customer charge 27.15 x 29/30 + 29.88 x 1/30 = 27.24; 26.2 billed 27.33. The likely cause is in the release notes (build 114 holds effective dates as UTC) and the run log (price set active from 2026-07-01T00:00:00Z, which is 8 p.m. June 30 in Maine).<br>Time-of-use: meter data is stamped in Eastern Standard Time all year; the tariff uses local clock time. In July local time is one hour ahead of the stamp. July needs the last hour of June 30 in the file. November has 721 local hours. The run log shows 720 for 26.2, and the November kWh billed across the 48 accounts is 53.95 kWh less than the deck. The same fault will occur in reverse in March 2027.<br>July 3: average 7.2 kWh on-peak per account billed at the off-peak price. 7.18 x (0.214600 - 0.079850) = \$0.97.
   - The work **agrees**
5. SIZE.<br>Extra day: each customer once, on the July bill. Customers x price change / days in period: Rate A \$171,600, Rate S \$33,000, Rate M \$76,900, total about \$281,600 over 681,540 customers. Scaling test-deck averages (A \$0.25, S \$0.46, M \$7.95) gives about \$270,000; also fine. Far too many for the 900-a-day hand billing desk.<br>Time-of-use: 3,412 pre-enrolled customers. July about \$3,300 under-billed; November about \$6,900 under-billed. Small money, but every bill is wrong.<br>Credit bank: up to 14,860 customers. In the deck, August and September 2025 credits left unused total 5,123 kWh under 26.2 and 0 under the correct order.<br>60% rule: 874 Rate M customers were under 60% in July 2025, 1,293 in October 2025 and 2,310 in January 2026.
   - The work **agrees**
6. SCHEDULE. Board Thursday May 21; development starts May 22; May 25 and June 19 are not working days. Day count 3 + credit bank 4 = 7 days, ending June 2. Regression 8 days, June 3 to June 12. Pack due June 17, so 3 working days spare. With the clock fix: 13 days, ending June 10; regression June 11 to June 23: misses. The June 6-7 window cannot be met. If the 60% rule proves faulty, 10 days of development ends June 5 and regression ends June 17, with nothing to spare; hence testing it at once (May 22 to 26). The holiday table is a table change (1 day, no build) that can be made alongside and verified in the same cycle. Freeze June 24 to July 10. Missing June 20-21 means July 18-19, after most July spanning bills have gone out at the old prices with no recovery allowed.
   - The work **agrees**
7. FOUR PARTS. 1 Prices: fail, fix and retest (price values themselves are right). 2 Time-of-use: fail, separate timetable. 3 Billing demand: not tested. 4 Assistance credit: calculation is right (18 of 18 full-period bills); spanning bills inherit only the extra-day error. The 4 assistance fails in the auto-compare are that same error, not a credit fault.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Either time-of-use route in c12. The holiday table could also be corrected in the July 18-19 window, since July time-of-use bills go out on August 5. "Conditional go" wording is acceptable only if build 118 itself is clearly not released. If the 60% rule cannot be made to work in time, turning its switch off breaks the order unless the affected bills are worked by hand; about 874 in July is within the desk's capacity. Pointing out that no time-of-use test account is on assistance, though 286 enrolled customers are, is a good extra finding and earns no separate points.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Extra day at the new price on every bill spanning July 1 (26.2 bill output against deck and tariff Sheet 2.1). It sits inside the compare tolerance and passes. A professional recalculates, sees the errors run one way, and applies the rule that a utility may charge only its filed price.
- July 3, 2026 loaded as a holiday (parameter file, corporate calendar) while the tariff uses NERC holidays. The files do not give the NERC rule. A professional knows a Saturday holiday stays on Saturday.
- November clock fault (meter file header, tariff Sheet 2.1, bill output, run log). Hidden because the auto-compare re-priced 26.2's own hour totals. A professional rebuilds the hour totals from the raw meter data.
- The 60% billing-demand rule was never exercised. The deck was built for the proposed 80% (change request) and the final filing says 60%. A professional compares each account with its prior peak and reports "not tested".
- Net energy billing credits used newest first after a rewrite the release notes call "no change to bills". Visible only in the remaining-balance column. A professional compares every output field with the 26.1 run, not just the total.
- Not every fix fits before the June 17 sign-off. The order fixes July 1 for three parts and allows until October 1 for time-of-use. A professional fixes the day count and credit bank now and puts the clock fix in a later build.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The workbook gives the correct expected amount for every test bill. | Expected totals for all 498 bills, worked out from the final tariff and the raw deck and meter data. Check at least 12 of the 17 sample bills in "answers"; all must match to within \$0.01. Samples must include bills spanning July 1, Rate M, long/short, and time-of-use bills for all three months. |
| c2 | 9 | Finds that bills spanning July 1 are charged one day too many at the new price. | States that 26.2 counts one extra day (June 30) at the new price on every Rate A, S and M bill that spans July 1: 214 of 214 test bills are wrong, against 0 of the bills wholly after July 1. Naming the cause (effective date held as midnight UTC, which is 8 p.m. June 30 in Maine) is a plus but not needed. |
| c3 | 8 | Treats the spanning-bill error as a release blocker although the auto-compare tolerance passed it. | Says this must be fixed before release because a utility may charge only its filed price and the errors run one way, so a \$0.25 or 0.5% tolerance does not excuse them. Sizes it at about 680,000 customers and about \$280,000 in total (accept \$200,000 to \$360,000), or about \$0.29 a home, \$0.46 a small business, \$6.84 a Rate M customer. |
| c4 | 9 | Finds that Friday, July 3, 2026 is wrongly treated as a time-of-use holiday. | States that July 3 should have on-peak hours. The tariff uses NERC holidays, and NERC does not move a Saturday holiday to Friday (July 4, 2026 is a Saturday). 26.2 uses the corporate calendar. All 48 July time-of-use test bills are too low, by \$0.97 on average. December 24 and 31, 2027 are wrong for the same reason; naming them is a plus. |
| c5 | 9 | Finds that November time-of-use bills use the wrong clock after daylight saving time ends. | States that 26.2 keeps summer time for all of November, so from November 1 hours are put in the wrong price period by one hour and the last hour of the month is dropped (720 hours billed, should be 721). All 48 November bills are too low, by \$2.02 on average; January is right. |
| c6 | 7 | Explains why the 144 time-of-use passes in the auto-compare prove nothing about hours. | Says the auto-compare took the on-peak, off-peak and super off-peak kWh from 26.2's own bill record and only re-priced them, so an hour put in the wrong period could never show as a fail. |
| c7 | 9 | Reports the Rate M 60% billing-demand rule as untested, not as passed. | States that no Rate M test bill has measured demand under 60% of the prior 11-month peak (the lowest is 61.8%, T0322), so the rule never came into play and the deck cannot show whether it works. Links this to the deck having been built for the proposed 80%. Says cases under, at and over 60% are needed. |
| c8 | 9 | Finds that net energy billing credits are used newest first instead of oldest first. | States that 26.2 leaves the wrong credits in the bank on 27 of the 32 net energy billing test bills, though this does not change those bills' dollars. Old credits will expire that should have been used, starting with the July month-end job, which cannot be reversed. Treats it as a blocker. Up to 14,860 customers. |
| c9 | 6 | Shows that the Rate M price and long/short-bill failures are faults in the compare, not in 26.2. | Says the calculator used the proposed \$13.97 demand charge instead of the final \$13.42, and took a full monthly charge on bills outside 26 to 35 days. 26 of the 43 reported fails are correct bills. Also says the Rate M spanning bills still carry the extra-day error. |
| c10 | 7 | Recommends no-go on build 118, with a fixed build in the June 20-21 window to keep July 1. | Clear no-go on 26.2.0.118 as it stands, and a clear route to July 1 through the June 20-21 window (pack due June 17). Says prices, the demand rule and the assistance credit are ordered for July 1, and that delayed revenue cannot be recovered. Places all four parts. |
| c11 | 7 | Splits the fixes: day count and credit bank before July 1, clock fix in a later build. | Shows with dates that day count (3 days) plus credit bank (4 days) finish June 2 and regression finishes June 12, ahead of June 17. Adding the clock fix (6 days) moves the end to June 23 and misses the window. Accept dates within one working day if the method is sound. |
| c12 | 4 | Gives a dated, workable plan for the time-of-use rate separate from the rest. | Either: switch it off for July 1 and open it after the clock fix, by October 1 (July 18-19 or September 12-13 window); or: start July 1 with the holiday table corrected in the June release and the clock fix live before November bills go out in early December. Gives the reason. |
| c13 | 3 | Runs the missing 60% demand tests now on the current build, while fixes are being written. | Asks for the extra Rate M cases straight away on build 118 (two working days, QA3 is free), so that a fault could still be fixed for June 17. Adding 3 development days would end regression exactly on June 17. |
| c14 | 3 | A board member who has never tested software can act on the memo. | Two pages or fewer. The no-go and the July 1 answer are in the first few lines. Each problem is told by what happens to customers, and terms such as regression or UTC are avoided or explained. |

Fatal mistakes:

- Recommends releasing build 26.2.0.118 as it stands, or tells the board it passed.
- Takes the auto-compare's expected amounts or pass/fail results as its own without recalculating from the tariff.
- The workbook or the memo is missing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
