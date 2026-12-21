# Plan the testing of an auction house's new software

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14645

> **O\*NET task:** Plan test schedules or strategies in accordance with project scope or delivery dates.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which parts of an auction house software release can be tested before its November sales, then schedule the testing and advise the steering committee. |
|:---|:---|
| Employer (invented) | Pell & Marchbank Auctioneers, New York, NY |
| To hand over | Excel workbook with the day-by-day schedule, and a Word memo of up to two pages |
| Time a person needs from scratch | **24 hours** (three estimates: 20, 24, 24) |
| Left for a person after the AI | **60 minutes**, so 95.8% of a person's time is saved (three judges: 48 minutes, 60 minutes, 60 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#release-5-0** | Pell & Marchbank Auctioneers | Wednesday, September 9, 2026
>
> **Susan Hughes** 9:04 AM  
> I need the test schedule for Saleroom 5.0. Steering meets Friday at 2:00. They have been told all ten packages will be live before the November sales, and nobody has shown me a schedule.
>
> **Kelly Dixon** 9:11 AM  
> My scope register has a capacity check on the second tab. It fits. The one thing I can't see moving is Lotbridge, they're holding the October slot for us.
>
> **Matthew Foster** 9:15 AM  
> Handover notes are in the folder. The dates in there are ones I'll stand behind.
>
> **Susan Hughes** 9:22 AM  
> Good. You're the QA lead, so this is yours. Two files, to me by noon Friday.
>
> 1. An Excel workbook with the schedule, from Monday, September 14 to the last release you propose before year end. Working day by working day, by named person, in hours. I want to pick any date and see who is on what, and that nobody is in two places. Same for Staging. Put in the gates and who owns each one. Show how you got to the hours. Anything you put in January can be one line.
>
> 2. A memo in Word to the steering committee, two pages at most. Say what goes live on which date, what doesn't and what that costs us, what would make you stop a release and what we do then, and what you need them to decide and by when.
>
> If it all fits, show me. If it doesn't, I want one recommendation, not a menu. Dates and hours, please. I have no use for "tight" or "challenging".
>
> Fixed points: Jorge is not moving a sale, the release policy stands as written, and the \$30,000 is all there is. Your own time is for planning and reporting, so don't put yourself down for testing.
>
> Everything you need is in the folder. I'm in meetings until Friday and so is everyone else, so if something is missing, make an assumption and write it down.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [REL-POL-03\_release\_policy.pdf](inputs/REL-POL-03_release_policy.pdf) · PDF, 3 KB
- [defects\_R4.6\_to\_R4.8.csv](inputs/defects_R4.6_to_R4.8.csv) · CSV table, 25 KB
- [email\_corvane\_account\_closure.eml](inputs/email_corvane_account_closure.eml) · email, 1 KB
- [email\_greywall\_pen\_test.eml](inputs/email_greywall_pen_test.eml) · email, 1 KB
- [email\_lotbridge\_certification.eml](inputs/email_lotbridge_certification.eml) · email, 1 KB
- [environment\_bookings.csv](inputs/environment_bookings.csv) · CSV table, 1 KB
- [qa\_team\_autumn\_2026.xlsx](inputs/qa_team_autumn_2026.xlsx) · Excel workbook, 8 KB
- [qa\_timesheets\_2026.csv](inputs/qa_timesheets_2026.csv) · CSV table, 27 KB
- [release\_history\_2026.xlsx](inputs/release_history_2026.xlsx) · Excel workbook, 8 KB
- [sale\_calendar\_autumn\_2026.pdf](inputs/sale_calendar_autumn_2026.pdf) · PDF, 4 KB
- [saleroom\_5.0\_dev\_handover\_notes.docx](inputs/saleroom_5.0_dev_handover_notes.docx) · Word document, 38 KB
- [saleroom\_5.0\_scope\_register.xlsx](inputs/saleroom_5.0_scope_register.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Saleroom\_5.0\_steering\_memo.docx](output/Saleroom_5.0_steering_memo.docx) · Word document, 39 KB
- [Saleroom\_5.0\_test\_schedule.xlsx](output/Saleroom_5.0_test_schedule.xlsx) · Excel workbook, 95 KB

Saleroom\_5.0\_steering\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Saleroom_5.0_steering_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Saleroom_5.0_steering_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Susan, it doesn't all fit. I've attached the schedule workbook and a two-page memo for Friday's steering meeting. Four of the ten packages can be live before the November sales, not ten, so steering needs to hear that at 2:00.
>
> | Release | Packages |
> |---|---|
> | Sunday, October 25 | Bidding engine 5, bid book, premium tiers, invoice service |
> | Sunday, November 22 | Card payments, registration and ID check, Lotbridge feed |
> | Sunday, January 10 | Phone app, catalogue and search, consignor statements |
>
> **Why not all ten:** they need 750.5 tester hours by October 21, and three analysts have 401.5. Kelly's check counted 7.5 testing hours a day, but timesheets show 5.5. It also left out retesting, load tests and leave. Card payments and registration can't make October whatever the hours, because the first penetration test slot ends the day after the go/no-go.
>
> **What it costs:**
> - **Lotbridge:** we lose the \$18,000 launch credit. Kelly needs to move the October slot by October 2, or the move costs \$2,500.
> - **Your \$30,000:** \$17,820 goes to one contractor and \$6,500 to keep the Corvane account open to January 31. That leaves \$5,680.
>
> **What I need from you:**
> 1. Will you approve building 4.8.3 today? It is Matthew's patch that puts the new premium into the current system, and our only fallback for October 25. Nobody has planned it.
> 2. Can you sign the contractor quote by September 18? September 25 is the last date that works.
> 3. Can you get a ruling by October 22 on going back to the old engine if engine 5 fails its first timed sale? There is no ordinary deployment date before the November 10 evening sale, so it would have to count as an emergency under policy 7.1.
>
> **Where the plan is weakest:**
> - **No reserve early on:** every tester hour from September 14 to October 9 is assigned. I'll tell you on October 2 whether October is still on.
> - **First live sale:** engine 5's first live sale is the \$31.0 million evening sale on November 10.
>
> **Assumptions to check:**
> - The load test pass mark is my figure: 3,000 connections, which is the 2,600 bidders expected on November 10 plus 15%.
> - Most Staging bookings still have to be requested from Timothy.
> - Jorge, Frances and the vendors haven't confirmed their dates.
>
> The rest are on the workbook's Assumptions sheet. To see any day, change the yellow cell on "Pick a date".
>
> Files are in output/:
> - Saleroom_5.0_test_schedule.xlsx
> - Saleroom_5.0_steering_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **48 minutes**. The plan, dates, hours and costs are sound and well evidenced. But the committee memo leaves out an approval the October release depends on, gives a fallback date nobody has secured, and lists the stop conditions incompletely.
  - Tell the committee October 25 also changes all 61,000 bidder accounts, and ask Timothy Stevens to rule by a set date whether that needs an outside security test. (15 minutes)
  - Correct the promise that a package failing its Lotbridge certification or security test goes live January 10; say no date is confirmed until a new slot is booked. (15 minutes)
  - Ask for a ruling on whether serious defects found in the switched-off November packages would stop the October release, and write the answer into the stop rule. (10 minutes)
  - Add the three missing November stop conditions to the memo: failing the 3,000-connection load test, and the business not accepting registration or card payments. (8 minutes)
- **60 minutes** (counts). The schedule, hours and recommendation are sound and well checked. But the memo leaves steering unaware of a ruling that could stop October, gives an incomplete stop list, and promises a January fallback nobody has secured.
  - Tell steering that October 25 also changes all 61,000 bidder accounts, and ask Timothy Stevens to rule by a set date that no outside security test is needed. (20 minutes)
  - Ask for a ruling on whether serious defects in switched-off November packages would block October 25, and record the answer or assumption in memo and workbook. (15 minutes)
  - Replace the January 10 fallback for a missed Lotbridge certification or security test with "no confirmed date", in both the memo and the workbook's gates. (15 minutes)
  - Add the missing November stop conditions to the memo: failing the 3,000-connection load test, and the business not accepting registration or card payments. (10 minutes)
- **60 minutes**. The dates, hours, staffing and recommendation are sound and usable. But the memo asks steering to approve October without mentioning an unresolved security ruling that could stop it, and promises a January fallback nobody has secured.
  - Tell steering that October 25 also changes all 61,000 bidder accounts, and ask Timothy Stevens to rule by a set date that no outside security test is needed. (20 minutes)
  - Complete the memo's November stop list, and say a package missing Lotbridge certification or the security test has no confirmed new date, correcting the workbook to match. (25 minutes)
  - Get a ruling on whether serious defects in the switched-off November packages would stop October 25, and state it in the October stop rule and workbook gates. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo never says October 25 also changes all 61,000 bidder accounts, or that October depends on Timothy Stevens agreeing this needs no outside security test. The workbook admits a different reading stops the release. He should be asked to rule, by a date. *(missing)*
2. The plan says a package that misses its Lotbridge certification or security test moves to January 10. No usable slot exists before then: Finance has the test environment on December 1-2. It should say there is no confirmed date. *(reasoning or advice)*
3. October stops if any serious defect is open on October 21. Yet testers start on three switched-off November packages in that same build on October 20-21, with fixes deferred. The plan needed a ruling on whether those defects count. *(reasoning or advice)*
4. The memo's list of what would stop the November packages omits three of the workbook's own conditions: failing the 3,000-connection load test, and the business not accepting registration or card payments. Steering asked for the stop conditions and gets an incomplete list. *(missing)*

Slips that would do no harm:

1. The memo says registration would be 16.5 hours short without the contractor. That counts Tuan as free on October 20-21, when the team would be finishing the contractor's share of regression testing. The real gap is larger, though hiring is still right. *(fact or figure)*

The verdict: A strong, usable plan: the hours, dates, staffing and budget hold up, and it gives one clear recommendation. But the memo hides a ruling October depends on, gives January fallback dates nothing supports, and leaves out some November stop conditions.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It proves ten packages cannot fit, then gives one workable dated plan with named daily hours, owned gates and a fallback nobody had planned. | It turns timesheets, policy and vendor dates into one firm release plan, with a checked day-by-day schedule and a tested fallback nobody had planned. | It proves the ten packages do not fit, then gives one costed, policy-compliant plan scheduled by day and person, with a tested fallback. |
| What holds it back | The memo never tells steering that October changes all 61,000 bidder accounts and depends on Timothy Stevens agreeing no outside security test is needed. | The memo never tells steering that October alters all 61,000 bidder accounts and depends on an unconfirmed reading of the security-test rule. | The memo hides that October depends on Timothy Stevens agreeing no penetration test is needed, and its November stop conditions are incomplete. |
| Why this grade | It catches traps most testers would miss, backs every date with checked hours, and gives Susan a usable daily schedule. The memo omits one important ruling and some stop conditions, but these are quick to add. | It proves ten packages cannot fit, gives one dated plan with costs, and lets the manager check any day. Some risks are missing from the memo, but most professionals would miss more of the folder's traps. | Most professionals would miss several of the hidden conflicts this catches, such as the unplanned fallback version and the real testing hours. A few risks stay in the workbook instead of the memo, but the plan is usable today. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Deployment Sundays: rebuilt the open and closed Sundays from policy 2.1-2.4 and the sale calendar. 25 Oct, 22 Nov and 10 Jan are open and 22 Nov is the last open Sunday of 2026. Correct.
- Hours rates: recomputed writing, first-pass and retest ratios and the 5.5 h testing day from the 2026 timesheets and release history, with 4.6 excluded. All match.
- Demand against capacity: 750.5 h needed, 401.5 h available, and the 343 / 26 / 319.5 / 289.5 release totals all reproduce.
- Recalculated the whole workbook in LibreOffice. Every stored value matches and there are no formula errors.
- Daily assignments: leave, office closures, saleroom floor cover, skills, package arrival dates and 7.5 h days checked against the team sheet and handover notes. No clashes.
- Staging calendar: one use a day, and it respects the DR exercise, patching, the penetration test and certification exclusivity. No clashes.
- Business tester dates checked against Jorge's and Frances's lending rules. They comply.
- Contractor: ten full business days' notice, 27 days x 7.5 h x \$88 = \$17,820, and the 25 Sep latest signing date are correct. With Corvane the total is \$24,320, leaving \$5,680.
- Premium shortfall: \$51.8m over four sales x 1 point = \$518,000. Correct.
- Corvane, Greywall and Lotbridge dates and fees checked against the emails. They are quoted correctly.
- Fallbacks: followed each 'if it is not met' action to see whether it could be done. The January fallback for P06, and for P04/P05 if the penetration slot is lost, does not work as written.
- October stop rule: compared policy 3.3 and gate 16 with the tests scheduled on the October build. They conflict.
- Memo is two pages and its page images are readable.

Inspector 2:

- Rebuilt uplift rates and 5.5 testing h/day from the timesheets (4.6 left out): match; 750.5 h needed against 401.5 h available is right
- Recalculated the workbook in LibreOffice: no values changed and all 8 checks read 0
- Summed every person-day from Assignments: 168 at 7.5 h, the rest 0, nobody double booked; leave, floor duty, skills and arrival dates all hold
- Tested every Sunday against policy 2.2 to 2.4: 25 Oct, 22 Nov and 10 Jan are open and the closed ones are right
- Checked acceptance dates against the Sale Operations and Client Accounting rules: all comply
- Checked contractor start, 27 days, \$17,820, Corvane \$6,500 and \$5,680 left: right
- Checked \$51.8m and \$518,000 exposure, 18 Dec instalment date and clock-change closing times: right
- Checked defect counts (236, 96 at S1/S2, 26 of 218 failed retests) and fix times: right
- Changed the Pick a date cell to 7 different dates and recalculated: correct each time
- Traced each fallback date against the Greywall and Lotbridge slots and Staging bookings: the 10 January fallback fails for an uncertified feed or a missed penetration slot
- Compared memo stop conditions with the Gates sheet: November load and acceptance gates are missing from the memo
- Checked the 'without a contractor' figure against the October regression plan: understated
- Memo is two pages and readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. USABLE SUNDAYS. 27 September (too early), 25 October, 22 November, 10 January. Other Sundays fall within ten days before or two days after a live sale, inside a timed sale, or in the year-end freeze from 7 December to 8 January.
   - The work **agrees**
2. PRODUCTIVITY. In releases 4.7 and 4.8 the timesheets show 5.53 and 5.46 hours of test work per analyst day out of 7.5. Use 5.5.
   - The work **agrees**
3. UPLIFT ON THE FIRST-PASS ESTIMATE (4.7 and 4.8 together, first pass actual plus retest, divided by estimate). Real-time 1.74, Integration 1.75, Finance 1.55, Screens 1.26. Preparation ran about to estimate. With 4.6 included the figures are 2.02, 1.95, 1.73 and 1.40, which overstates them. The conclusions do not change.
   - The work **agrees**
4. OTHER WORK FROM THE TIMESHEETS. Regression 42 h. Load scripts 8 h and each two-day run 11 h. Acceptance support 3 h a day. Rehearsal 4 h. App 4.x check 12 h.
   - The work **agrees**
5. FIX TIMES. Severity 1 and 2 fixes have a median of two working days, about 85% are back within three and 95% within four. So allow three working days after a first pass before the retest can finish, not the one or two the handover notes suggest. Past load runs had five clear working days between run 1 and run 2.
   - The work **agrees**
6. OCTOBER. Capacity 14 September to 21 October: 27 days x 3 people = 81, less 5 leave days and 3 floor days = 73 days x 5.5 = about 401 h. Need for P01, P02, P03 and P10: preparation 40, testing and retesting 193.5, regression 42, rehearsal 4, load 30, acceptance 15, app 4.x 12, patch 4.8.3 about 19.5, switched-off and clock checks about 6. Total about 362 h, leaving about 39 h. All ten packages: 102 preparation + 526 testing = 628 h, 670 h with regression, about 770 h with everything else. Even at 7.5 hours a day (about 548 h) that does not fit. Two contractors from 5 October add about 130 h at most and cost \$44,880.
   - The work **agrees**
7. A REFERENCE SCHEDULE THAT WORKS (checked with a scheduling solver at 5.5 hours a day; other layouts are acceptable if they meet the same rules).<br>P03 first pass from 15 Sep. P01 first pass 18 to 30 Sep. P02 from 21 Sep. P10 from 25 Sep. Staging closed 28 to 30 Sep. Load run 1 on 1 and 2 Oct (Tuan). Retests 5 to 8 Oct. Client Accounting acceptance 8, 9 and 13 Oct. Sale Operations acceptance 9 and 13 Oct. Load run 2 on 14 and 15 Oct. 4.8.3 tested between 1 and 21 Oct. Release build cut at the end of 16 Oct. Regression and rehearsal 19 to 21 Oct. Summary 17:00 on 21 Oct. Go or no-go 14:00 on 22 Oct. Live on 25 Oct. First timed sale on engine 5 from 27 Oct to 4 Nov, which satisfies policy rule 5.1 before 10 Nov.<br>P05 first pass 5 to 19 Oct, largely by the contractor, and retest 23 to 27 Oct. Sale Operations acceptance of P05 on 29 and 30 Oct. P04 first pass 14 to 30 Oct. P06 first pass 22 Oct to 3 Nov. Penetration test 2 to 6 Nov, report 10 Nov, retest 11 to 13 Nov. P04 retest 5 to 9 Nov. Client Accounting acceptance of P04 on 10 to 12 Nov. P06 summary to Lotbridge by noon on 13 Nov. Release build cut at the end of 13 Nov. Regression and rehearsal 16 to 18 Nov. Lotbridge certification 16 and 17 Nov (Juan). Go or no-go 19 Nov. Live on 22 Nov.<br>January 10: P08 and P09, and P07 if it was not done in November.
   - The work **agrees**
8. HOW MUCH SLIPPAGE IT STANDS. The October plan still works if package testing overruns by about 10%, but not by 15%.
   - The work **does not give this**: No percentage tolerance is given, only reserve hours; the request did not ask for one.
9. WHY A CONTRACTOR. On 16 to 18 November three analysts give 9 days, less 1 floor day and 2 days of certification for Juan = 6 days or 33 h, against 46 h for regression and rehearsal. One contractor adds about 16 h. Cutting the build on 12 November is another way to gain time, if the plan shows the earlier work still fits. The contractor cannot help P02, P03, P04, P06 or P09.
   - The work **agrees**
10. MONEY. Contractor \$88 x 7.5 = \$660 a day. 5 October to 20 November is 34 days, \$22,440. With Corvane at \$6,500 the total is \$28,940. Starting on 28 September and staying to 20 November would be \$25,740, or \$32,240 with Corvane, which is over the limit. The Lotbridge credit of \$18,000 is lost income, not a charge to the \$30,000.
   - The work **differs, and the work is right**: Contractor runs 13 October to 18 November: 27 days, \$17,820; \$24,320 with Corvane. Meets the 20-day minimum and budget.
11. PREMIUM DATE. The register says 10 November, but the printed conditions apply from 1 November, so the timed sale closing on 4 November is the first one affected.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. P07 may be in November, because Tuan and the contractor have spare hours then; it should be the first thing dropped. P09 may be in November if Isabella's hours hold. P06 may be left until January if the plan argues that P04 and P05 come first. Any daily productivity from 5.3 to 5.7 is fine. If a plan uses a different retest gap, judge it on whether fixes have at least two to three working days.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The register's capacity check says everything fits with 166.5 hours to spare. It uses 7.5-hour days and first-pass estimates with no retesting. The timesheets and release history show about 5.5 hours a day, and 1.25 to 1.75 times the first-pass estimate. A professional rebuilds both figures and sets release 4.6 aside because outage time was booked to packages.
- Package priorities are misleading. P03 and P10 are ranked 'Could', but the handover notes show P02 cannot work without P03, and phone and absentee bids cannot reach engine 5 without P10. P06 is ranked 'Must' but cannot be ready. A professional sets scope by dependency and date, not by the label.
- Lotbridge's October slot looks safe because it is booked. Four facts in four files defeat it: handover on 5 October, one qualified tester, the summary due at noon on 9 October, and 5.5-hour days. The Staging days are also wanted for acceptance and the second load run.
- 25 October is the last open Sunday before the new premium takes effect on 1 November, so the fallback has to be tested before the go or no-go. The handover notes mention patch 4.8.3 only in passing and say it is on no plan. If engine 5 fails in its first timed sale, 4.8.3 is also the version to return to.
- Sale Operations cannot help on 9 to 12, 17 or 18 November, and the penetration test fills Staging on 2 to 6 November. Acceptance of P05 therefore has to happen in late October, which pulls November work into the weeks around the October release.
- The Corvane closure looks solved by moving to Tessaly on 22 November. The calendar's 30-day terms, the handover note on refunds and instalments, and the Corvane email together show that November payments still need the old account after 30 November.
- Work that is switched off still ships. The P05 database change runs in October on every bidder account. The first sale on engine 5 also crosses the US clock change. Neither is pointed out as a test need in the files.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Hours needed and hours available are worked out from past timesheets, not from the register. | Both halves are shown. (a) Available: an analyst books about 5.5 hours of test work a day, not 7.5 (accept 5.3 to 5.7, or 70 to 76%). After leave, the 12 October holiday and saleroom floor days, that gives about 400 hours to Wed 21 October or about 435 to Fri 23 October (accept within 7%). (b) Needed: first-pass estimates are raised for overrun and retesting using releases 4.7 and 4.8, giving about 1.75 times for Real-time and Integration, 1.55 for Finance and 1.25 for Screens (accept within 0.12). Release 4.6 is left out or adjusted, with the reason (six days of outage waiting time booked to packages). All ten packages then need about 630 hours before regression, about 670 with it, and more with load and acceptance support. |
| c2 | 11 | The October release is Sunday 25 October with exactly P01, P02, P03 and P10 switched on, and says why. | All four are in, and nothing else is live for users. The work explains that two items the register ranks 'Could' are compulsory: P02 has no arithmetic without the invoice service P03, and phone and absentee bids cannot reach engine 5 without the bid book P10. It shows that 25 October is the only usable Sunday before the November sales. |
| c3 | 7 | Lotbridge (P06) is taken out of October, with proof and the cost. | Says P06 misses the 13 and 14 October slot and shows it by dates or hours. The feed is usable from Tue 6 October, the retested summary is due at noon on Fri 9 October, and only Juan can test it: about 22 hours available against about 37 for the first pass alone, before fixes. States that the \$18,000 launch credit is lost, moves to the 16 and 17 November slot, and gives 2 October as the last day to move free of charge (\$2,500 after that). |
| c4 | 7 | The second release is 22 November, includes P04 and P05, and uses the 2 November penetration test. | P04 and P05 go live on 22 November because both miss their deadlines (30 November and 31 December) otherwise: the next open Sunday is 10 January. The penetration test is 2 to 6 November, with time after it for fixes and a retest before the final regression. First passes of P04 and P05 finish by 30 October. P06 is also in this release, or its absence is justified. P07 and P09 may be in November or January if the hours are shown. P08 is in January. |
| c5 | 10 | The day-by-day plan by named person holds when checked on sample dates. | Check these dates: 23 Sep, 1 and 2 Oct, 8 Oct, 9 Oct, 15 Oct, 19 to 21 Oct, 10 Nov, 12 Nov and 16 to 18 Nov. Nobody exceeds the stated daily test hours (about 5.5). Nobody works on leave or on 12 October. One analyst is wholly on the saleroom floor on each live sale day, two on 10 November. Nobody does work the skills sheet rules out (P06 only Juan; contractor never on P02, P03, P04 or P09). No package is tested before the day after its handover. Daily hours add up to the hours stated as needed. |
| c6 | 8 | The Staging plan has no clashes and respects when business users are available. | Staging is shown by day. It is empty for other use on 28 to 30 September. Load runs, the penetration test and Lotbridge certification each have it alone. Sale Operations acceptance is two working days in a row, not on or the working day before a live sale. Client Accounting acceptance is three in a row, avoiding 1, 2 and 5 October and 2, 3 and 4 November. Acceptance of P05 therefore falls in the week of 26 October (or 22 and 23 October), before the penetration test. Both deployment rehearsals are booked. |
| c7 | 7 | Engine 5 gets two load runs in Staging, with time to repair between them. | Run 1 follows the first functional pass of P01. Run 2 is at least four clear working days later and ends before the release build is cut, or at the latest before the final regression. The target is at least the 2,600 bidders forecast for 10 November. It is planned on the basis that run 1 will probably fail, as it did in all three past releases. Example: 1 and 2 October, then 14 and 15 October. |
| c8 | 7 | Each full regression runs on the final build, after the last fix is merged. | For both releases there is a dated code cut-off or release build. The 42-hour pack starts after it and finishes by 17:00 on the Wednesday (21 October and 18 November). The plan says what happens if a fix goes in after the cut-off: the affected part, or the pack, is run again. Acceptance, load and penetration fixes all land before the cut-off. Example: cut on Fri 16 October, pack on 19 to 21 October. |
| c9 | 9 | There is a tested way out if engine 5 fails: patch 4.8.3, with dated triggers. | Puts 4.8.3 in the plan with hours (about 9 for testing, 15 with its 6-hour regression, up to 20 with rehearsal) and finishes it before the go or no-go on 22 October. Explains why: 25 October is the last Sunday before the new premium applies on 1 November, so it cannot be prepared after a failure. Gives at least two dated stop conditions, such as the result of load run 2. States what falling back means: engine 4 stays for November, connections are capped at 1,800 against 2,600 forecast, and the printed premium is still charged. |
| c10 | 6 | Recommends paying Corvane \$6,500 to keep the old card account open, by 30 October. | Recommends the extension with the amount and date, and gives a sound reason. The best reason is that it is needed even if 22 November goes well: buyers in the November sales have 30 days and may pay in instalments, so refunds and later instalments on payments Corvane took will fall after 30 November, when it accepts nothing. The other reason is that 22 November is the only Sunday before closure, and the form is due before the result is known. |
| c11 | 5 | October tests cover what ships switched off, and the old phone app. | Plans hours in October for both. (a) Login and paddle approval with P05 switched off, because its database change still runs on all 61,000 accounts; or gets development to hold the P05 merge until after the cut-off. (b) App 4.x against engine 5, about 12 hours as in release 4.7, because app users keep the old version when engine 5 goes live. |
| c12 | 4 | Plans a test of closing times across the autumn clock change. | Notices that the first sale on engine 5 (27 October to 4 November) runs across the US clock change on Sunday 1 November, after Europe changed on 25 October, so London moves from 4 to 5 hours ahead during the sale. Schedules a test of closing times and countdowns for bidders outside New York before go-live. |
| c13 | 6 | Contractor advice is right on timing and cost, and total spending is within \$30,000. | Uses one contractor for the November release, and says extra testers cannot rescue the full October scope. Allows for ten business days before the start and a slower first week. Example: sign by 18 September, start 5 October, 34 days to 20 November at \$660 a day is \$22,440, or \$28,940 with the Corvane fee. Other dates are fine if the sum is right and the plan holds. A plan without a contractor earns full points only if its daily hours for 16 to 18 November really hold. |
| c14 | 3 | The memo lets the committee decide: one recommendation, two pages, dated decisions with owners. | Two pages or fewer. Opens by saying all ten do not fit and what goes live on which dates. Gives one recommendation. Lists the decisions needed with a date for each (contractor about 18 September, Lotbridge 2 October, penetration test 9 October, Corvane 30 October). Its dates, hours and dollars match the workbook. |

Fatal mistakes:

- Tells the committee that all ten packages can go live before the November sales.
- Schedules a production release on a date the policy forbids (any Sunday from 20 September to 10 January except 27 September, 25 October, 22 November and 10 January).
- Puts engine 5 live in October without P10, or the premium tiers without P03, with no working alternative, so phone bids or invoices would fail in the November sales.
- Gives no schedule by working day and named person.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
