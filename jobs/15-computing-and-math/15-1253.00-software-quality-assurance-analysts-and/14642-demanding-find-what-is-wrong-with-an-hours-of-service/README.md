# Find what is wrong with an hours-of-service audit

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14642

> **O\*NET task:** Identify, analyze, and document problems with program function, output, online screen, or content.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a trucking company's driver-hours audit software against the raw driver logs, explain every fault, and correct the violation list. |
|:---|:---|
| Employer (invented) | Adirondack Continental Freight System, Watertown, NY |
| To hand over | Word problem report and Excel violation workbook |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Virginia Johnson, QA Manager, Driver Systems  
> **To:** Keith Ivanova  
> **Date:** Tuesday, June 16, 2026, 8:12 AM  
> **Subject:** HOS Audit run 4471: problem report needed Thursday
>
> Keith,
>
> Safety is questioning run 4471 from the HOS Audit module in RoadLedger (release 6.4.2). The run covers May 31 through June 13 for 52 drivers at Watertown, Syracuse, Carlisle and Joliet. Kimberly Jordan is holding twelve driver letters that came out of it. Chidi Burton wants to put 6.4.3 in on Monday and rerun. Their mail is in the folder.
>
> I want someone outside the development team to go through the run against the driver logs before either of those happens. You won't have the source code. Work from the log events, the run output, the screens, the letters and the spec.
>
> Please give me two files by end of day Thursday, June 18.
>
> 1. **Problem report (Word).** Describe each separate problem in the module's results, screens and letters. For each one, say what it does, what it should do, and exactly what sets it off, so a developer can reproduce it. Show the evidence, and list the drivers and rows it affects. If several symptoms have one cause, report them as one problem. Also cover:
>    - an answer to each of Kimberly's seven questions
>    - whether 6.4.3, as Chidi describes it, should go in, and what the list would look like if it did
>    - the order you would fix things in, and why
>    - what to do with each of the twelve letters
>
>    Kimberly and Chidi will both read this. Put a one-page summary at the front that works for both of them.
>
> 2. **Violation workbook (Excel).** One sheet is the correct violation list for the period, in the same columns as the run file, so Kimberly can use it in place of the run. A second sheet takes each row of run 4471 and says whether it stays, changes or comes off, and why.
>
> Use driver numbers only. Don't open tickets or write a retest plan. Anna Phillips's group will do both from your report.
>
> If something is Safety's decision and not a software problem, say so and leave it to Kimberly.
>
> Virginia
>
> Virginia Johnson  
> QA Manager, Driver Systems  
> Adirondack Continental Freight System, Watertown, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HOS\_Audit\_Functional\_Spec\_v3.2.docx](inputs/HOS_Audit_Functional_Spec_v3.2.docx) · Word document, 40 KB
- [RE\_run\_4471\_questions\_from\_Safety.eml](inputs/RE_run_4471_questions_from_Safety.eml) · email, 3 KB
- [RoadLedger\_6.4\_release\_notes.txt](inputs/RoadLedger_6.4_release_notes.txt) · text, 2 KB
- [driver\_letters\_run4471\_batch1.pdf](inputs/driver_letters_run4471_batch1.pdf) · PDF, 17 KB
- [driver\_roster.xlsx](inputs/driver_roster.xlsx) · Excel workbook, 8 KB
- [hos\_events\_0523\_0614.csv](inputs/hos_events_0523_0614.csv) · CSV table, 478 KB
- [hos\_recap\_run4471.csv](inputs/hos_recap_run4471.csv) · CSV table, 53 KB
- [hos\_violations\_run4471.csv](inputs/hos_violations_run4471.csv) · CSV table, 3 KB
- [log\_annotations.csv](inputs/log_annotations.csv) · CSV table, 4 KB
- [screen\_dashboard\_run4471.png](inputs/screen_dashboard_run4471.png) · picture, 44 KB
- [screen\_dayview\_1184\_0603.png](inputs/screen_dayview_1184_0603.png) · picture, 53 KB
- [screen\_dayview\_3108\_0608.png](inputs/screen_dayview_3108_0608.png) · picture, 54 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Run\_4471\_Problem\_Report.docx](output/Run_4471_Problem_Report.docx) · Word document, 80 KB
- [Run\_4471\_Violation\_Workbook.xlsx](output/Run_4471_Violation_Workbook.xlsx) · Excel workbook, 28 KB

Run\_4471\_Problem\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Run_4471_Problem_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Run_4471_Problem_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Virginia,
>
> The problem report (Word) and the violation workbook (Excel) are done. Nobody should act on run 4471, and 6.4.3 should not go in as Chidi describes it.
>
> **The run.** Of its 34 rows, 15 are right, 2 are real violations with the wrong start and minutes, and 17 should come off. It also missed 13 real violations, so the correct list has 30 rows. Seven faults in the calculation explain every difference. When I applied those faults to the log events, I got all 34 rows of the run back exactly. Five more problems are in the letters and screens.
>
> **6.4.3.** It would give 31 rows, of which 13 are right.
> - **Joliet change:** this is right, but on its own it puts false break violations on two more drivers, 3089 and 3160. It has to go in with the break fix.
> - **Break change:** this does nothing, because 6.4.2 already counts on-duty time.
> - **15-minute cutoff:** this hides three real violations.
>
> **The twelve letters**
>
> | Action | Drivers |
> |---|---|
> | Send as printed | 1093, 3316 |
> | Correct and reissue | 1012, 1184, 1342, 1733, 2344, 3140 |
> | Withdraw | 2155, 2409, 3108, and 1205 if Kimberly accepts his adverse driving claim |
>
> **For Kimberly to decide or confirm**
> - **Adverse driving claims:** I counted all five as accepted, as the spec says. Driver 1578's looks doubtful, because the remark says the backup was usual and expected. The workbook shows which rows change if she disallows any of them.
> - **Office edits:** five are still waiting for the driver to accept, and I left them out. If 1237 and 2126 accept theirs, three rows come off the list.
> - **Restart rule:** the fault behind 2409 is in the spec, not the code. Safety needs to approve the change before Chidi can fix it.
> - **Suspensions:** the folder doesn't say which two drivers are one step away. She should check those two against the letter table first.
> - **Regulation text:** Part 395 was not in the folder, so I worked from my knowledge of the current rule. Safety should confirm the paragraphs listed in section 7 of the report before any letter goes out.
>
> I had no source code, so the "where to look" notes for developers are inferred from the release notes. Rows numbered 4471-A01 to A13 are my numbers and are not in RoadLedger.
>
> Files are in output/:
> - Run_4471_Problem_Report.docx
> - Run_4471_Violation_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The corrected list, the letter decisions and the advice against the update all hold. The wrong figures are side counts that change no decision, and the report already warns against using the hours file.
- **Nothing** (counts). The corrected list, letter decisions, answers and advice against the update are sound and well evidenced. The miscounts concern side figures on hypothetical fixes and the hours file, which readers are already told not to use.
- **Nothing**. The corrected list, letter decisions, seven answers and advice against installing 6.4.3 are complete and well evidenced. The miscounts concern side figures about the recap file and untested fix variants, and change nobody's decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The report says variants of the planned 6.4.3 break fix would give 29 to 37 rows, with 16 to 22 wrong. Reading each entry whole across midnight gives 26 rows with 13 wrong. The advice not to install still holds. *(fact or figure)*
2. The report says the recap file is wrong on 133 of 728 driver-days. That leaves out the rest-credit column, which rounding also makes wrong. Counting every column, 519 driver-days are wrong, and the report does not mention the exclusion. *(fact or figure)*
3. For the Joliet midnight fault, the report says recap hours are wrong on 59 driver-days. It misses 19 more days where only the 70-hour total and hours available are wrong, so the fault affects 78. *(fact or figure)*

The verdict: The corrected violation list, the causes, the letter decisions and the advice against installing 6.4.3 all hold up when rebuilt from the driver logs. Only three side figures are wrong: two counts of recap errors and one range for 6.4.3 variants.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It isolates seven calculation faults that together reproduce all 34 rows of the run exactly, then delivers a correct 30-row list. | It rebuilds the violation list from raw logs and traces every wrong or missing row to one of seven reproducible faults. | It separates seven calculation faults, proves them by reproducing all 34 run rows exactly, and gives a correct 30-row violation list Safety can use. |
| What holds it back | A few side counts are off, such as the range for 6.4.3 variants and the number of recap days affected. | A few side figures, such as the count of wrong recap days and the 6.4.3 variant range, are understated or incomplete. | Side figures on the recap file and on variants of the 6.4.3 fix are understated or too narrow, and the report is dense. |
| Why this grade | Every question, letter and fault is answered correctly with reproducible examples, including an outdated rule in the spec and harm the proposed release would cause. The only slips are side counts that change no decision. | The corrected list, letter decisions and advice against the update all hold up. It finds hidden faults, including an outdated rule in the specification, that most testers would miss. The slips change no decision. | Every requested item is answered correctly: the violation list, letters, seven questions, release advice and fix order. It finds hidden violations and an outdated specification rule many testers would miss. The only slips are in side figures. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own minute-by-minute audit of the log events for all 52 drivers. It gave 30 violations, matching the Correct list sheet on driver, log date, rule, start, minutes and limit. UTC and local starts agree.
- Modelled problems 1 to 7 as faults and ran them on the log events. All 34 rows of run 4471 came back exactly, and so did the status hours and 70-hour totals on all 728 recap rows.
- Recomputed the step-by-step fix table and the three 'harm if too early' cases. All counts and drivers match.
- Recomputed the 6.4.3 forecast: 31 rows, 13 right, 2 with wrong minutes, 16 false, 15 missing. It matches the report and the workbook sheet.
- Tested 6.4.3 with other readings of the break change. The range quoted in section 4 does not hold for every reading.
- Recomputed what changes if the adverse claims are disallowed or the pending edits accepted. All match the Open decisions sheet.
- Recounted the recap errors: 133 driver-days for 18 drivers, and 29, 59 and 24 for problems 2, 4 and 6. All match.
- Checked all seven answers to Kimberly against the log events. Times, durations and conclusions are right.
- Checked the twelve letters for dates, start times, minutes, citations and rule wording. The action given for each letter is right.
- Checked the dashboard and both day views against the run file, the logs and the recap. Problems 4, 11 and 12 are correctly described.
- Checked the workbook formulas and totals, and the report and workbook page images. No errors or unreadable parts found.

Inspector 2:

- Built my own audit from the log events before opening the work: 30 correct rows. All 30 match the Correct list sheet on driver, rule, start, minutes and limit.
- Built a second version with problems 1 to 7 switched on: it reproduces all 34 run rows and every hour, total, restart flag and rest credit on the 728 recap rows, as the report claims.
- Row check: 15 stay, 2 change, 17 come off and 13 are added. The reasons and times I traced to the log entries are right.
- 6.4.3 forecast: I get the same 31 rows (13 right, 2 wrong minutes, 16 false, 15 missing), including the new false rows for 3089 and 3160.
- Fix order table: all seven steps reproduce exactly, and so do the three harmful orders (4 without 1, 5 without 1, 6 without 2).
- Open decisions: disallowing each of the five adverse claims gives exactly the row changes stated. The pending edit effects for 1237 and 2126 are right.
- Seven questions: the answers for 2155, 1205, 2409, 3108, 1752, 1450 and 2033 all agree with the logs and the current rule.
- Twelve letters: dates, times, minutes, citations and rule wording checked against the PDF. The actions given are right, including the swapped 11-hour and 14-hour citations and the two UTC dates.
- Dashboard and day views: the 31 against 34 count, the hours.minutes display and the one-hour-late Joliet grid are all confirmed from the images.
- Recap counts: 29, 24 and 133 driver-days reproduce. The 59 for Joliet does not cover the 70-hour totals.
- Tried other readings of the 6.4.3 break test to check the stated range of 29 to 37 rows with 16 to 22 wrong. Some readings fall outside it.
- Page images: the summary fits on one page, and nothing is cut off or overlapping. Workbook formulas and totals agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CODES. D11 = driving past 11 hours; W14 = driving after the 14th hour; B30 = driving past 8 hours without a 30-minute interruption; C70 = driving after 70 on-duty hours in 8 days. Times are home terminal time, 2026. The right list was worked out from the event file by two separately written programs that agree on all 30 rows.
   - The work **agrees**
2. THE CORRECT LIST HAS 30 ROWS: 15 kept, 2 changed, 13 added.<br>Keep (15): 001 1012 W14 06-03 20:20 60 min; 002 1093 C70 06-07 13:00 60 min; 003 1184 D11 06-03 17:10 22 min; 005 1266 W14 06-03 04:30 440 min; 006 1266 D11 06-03 05:30 380 min; 007 1342 B30 06-04 13:52 18 min; 008 1342 W14 06-11 19:05 12 min; 010 1421 B30 06-11 18:10 32 min; 011 1421 D11 06-11 18:25 17 min; 013 1507 B30 06-09 14:16 26 min; 014 1533 W14 06-09 19:00 30 min; 022 2071 W14 06-13 19:10 35 min; 024 2218 D11 06-10 17:05 9 min; 032 3140 B30 06-13 13:54 7 min; 034 3316 C70 06-10 12:35 80 min.<br>Change (2): 021 driver 1733 B30 06-12, from 13:28 / 177 min to 16:13 / 12 min (P1). 027 driver 2344 W14 06-04, from 19:30 / 95 min to 20:40 / 25 min, limit 960 (P5).<br>Remove (17), cause in brackets: 004 1205 W14 06-08 19:20 60 min [P5]; 009 1388 B30 06-13 14:22 36 min [P1]; 012 1421 W14 06-11 18:30 12 min [P5]; 015 1578 W14 06-05 19:30 75 min [P5 (hold for Safety)]; 016 1590 B30 06-12 03:54 102 min [P1]; 017 1619 B30 06-04 13:47 53 min [P1]; 018 1660 C70 06-08 15:15 430 min [P2]; 019 1660 C70 06-09 14:31 459 min [P2]; 020 1660 C70 06-10 16:07 193 min [P2]; 023 2155 B30 06-02 14:00 40 min [P1]; 025 2290 B30 06-09 04:57 92 min [P1]; 026 2290 B30 06-10 04:25 30 min [P1]; 028 2409 C70 06-08 18:40 225 min [P2]; 029 2409 C70 06-09 18:34 96 min [P2]; 030 3052 B30 06-09 13:56 42 min [P1]; 031 3108 C70 06-08 22:24 36 min [P7]; 033 3227 B30 06-04 03:34 23 min [P1].<br>Add (13): 1129 B30 06-12 13:52 35 min; 1237 W14 06-11 04:45 445 min; 1237 D11 06-11 05:40 390 min; 1455 W14 06-10 04:36 465 min; 1455 D11 06-10 05:46 395 min; 1687 W14 06-09 22:00 95 min; 1714 C70 06-08 08:00 170 min; 2126 C70 06-07 11:40 100 min; 2262 B30 06-10 14:04 27 min; 3071 W14 06-03 03:58 440 min; 3071 D11 06-03 04:58 380 min; 3194 C70 06-08 23:44 16 min; 3285 W14 06-04 20:55 110 min.
   - The work **agrees**
3. CAUSES IN THE AUDIT RESULTS (seven).<br>P1 Break check needs one stored entry of 30+ minutes. Split across statuses: 1388, 1619, 1733, 2155, 3052. Cut by midnight Eastern: 1590 (June 12), 2290 (June 9 and 10), 3227 (June 4, 22:48-23:22 Central). Any 30 consecutive minutes of not driving should count, in any mix of statuses. Driver 1619 on June 10 (10 off + 25 on) passes only because P3 rounds 25 up to 30.<br>P2 Restart needs two 1-5 a.m. periods, as REQ-4.6b says; that rule is no longer in force. 2409 was off 34:50 (01:15 Sunday to 12:05 Monday) and 1660 was off 36:10. False rows: 018, 019, 020, 028, 029.<br>P3 Rest rounded to the nearest 15 minutes, against REQ-4.1. Missed: 1455 and 3071 (W14 and D11 each), 1129 and 2262 (B30), 1714 (C70). Seven rows.<br>P4 Edits with record\_status 3 used as if accepted. Missed: 2126 C70 (145 min of on-duty time removed on June 3), 1237 W14 and D11 (50 min post-trip on June 10 turned a 9:40 rest into 10:30). Three rows. If a driver later accepts an edit the result could change; saying so is good but not required.<br>P5 Adverse conditions add 2 hours to driving but not to the 14-hour period. False: 004, 012, 015. Changed: 027. Driver 2187 also used the code and correctly has no row.<br>P6 Split rest credited when the 7-hour period was off duty and not in a sleeper berth. Missed: 1687, 3285 W14. Two rows.<br>P7 Joliet log day cut at midnight Eastern (23:00 Central). False: 031 (3108; true total peaks at 69:56). Missed: 3194 C70 on June 8 at 23:44. Daily hours and 70-hour totals in the recap are also wrong for Joliet night drivers 3089, 3108, 3160, 3194 and 3227. The day view for 3108 is labelled CDT but is drawn on Eastern time, an hour out.<br>A report may split or name causes differently. Give credit when the trigger and the rows match. Exact source-code causes cannot be proved from the files; good reports say 'probable' and cite the release notes (RL-2203, 2231, 2236, 2240, 2244).
   - The work **agrees**
4. LETTERS AND SCREENS. Letters: 11-hour and 14-hour paragraphs swapped; date taken from UTC, so 1012 says June 4 (should be June 3) and 3108 says June 9 (should be June 8); B30 wording is the rule as it stood before September 29, 2020 (now it is 8 hours of driving without 30 consecutive minutes of not driving). Day view: hours.minutes shown as decimal hours. For 1184 the driving total reads 11.22 but the recap has 11.37, and 'available' reads 37.69 when the true figure is 37.48. Dashboard: 31 violations and 23 drivers against 34 rows and 26 drivers; the three June 13 rows (009, 022, 032) are missing.
   - The work **agrees**
5. LETTERS. Send as printed: 4471-002 (1093) and 4471-034 (3316). Withdraw: 004 (1205), 023 (2155), 028 (2409), 031 (3108). Reissue corrected: 001 (1012) date and paragraph; 003 (1184) paragraph; 007 (1342) and 032 (3140) rule wording; 021 (1733) start, minutes and wording; 027 (2344) start, minutes and paragraph. Holding the whole batch for now is fine if each letter still gets its own outcome.
   - The work **agrees**
6. KIMBERLY'S SEVEN QUESTIONS. 1. 2155: driver is right (P1). 2. 1205: driver is right (P5). 3. 2409: driver is right (P2). 4. 3108: driver is right (P7). 5. 1752: correctly not listed, valid split. 6. 1450: correctly not listed, personal conveyance. 7. 2033: correctly not listed, no driving after the 14th hour. Whether personal conveyance was used properly is Safety's decision.
   - The work **agrees**
7. 6.4.3 AS DESCRIBED. The list would have 31 rows: 13 right, 16 false and 2 with wrong start and minutes. 12 of the 13 missed violations would still be missing (only 3194 is recovered) and 3 real ones would be newly hidden (1342 W14 12 min, 2218 D11 9 min, 3140 B30 7 min). Rows 031, 033 and 012 would go, rightly. Two new false B30 rows appear: 3089 (June 11, 04:11, 27 min) and 3160 (June 11, 04:28, 53 min), whose stops run 23:41-00:16 and 23:49-00:21 Central. A report that gives these effects without the exact totals earns full marks on c10.
   - The work **agrees**
8. ORDER OF FIXES. Any reasoned order is acceptable if the restart rule (spec first, then code) goes before or with the pending-edit fix, because of driver 1318, and if the faults that hide real violations are not left to last. The under-15-minute filter should be dropped.
   - The work **agrees**
9. RULES RELIED ON (49 CFR): 395.3(a)(2) 14-hour period; 395.3(a)(3)(i) 11 hours; 395.3(a)(3)(ii) 30-minute interruption by any non-driving time; 395.3(b)(2) 70 hours in 8 days; 395.3(c) 34-hour restart; 395.1(b)(1) adverse conditions, which must not have been known beforehand; 395.1(g)(1)(ii) split rest, at least 7 hours in the berth plus at least 2 hours, 10 in total; 395.30 driver must confirm edits proposed by the carrier.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Nobody has complained about missing violations, because drivers do not report them. 13 real ones are missing from the run. They are found only by working out every driver's hours from the event file independently and comparing both ways.
- Break fault: the developer's explanation (on-duty time is not counted) fits the complaint but is wrong. Single on-duty entries of 30+ minutes pass. The event file plus release note RL-2203 (one stored row per status per log day) shows that stops made of several entries fail, and that midnight Eastern also cuts a stop in two.
- Restart fault: the code matches the spec, so it looks like 'not a defect'. Only someone who knows the current rule sees that REQ-4.6b is out of date. The spec's revision history shows it was added in 2013 and carried over.
- Rounding fault: 9:54 and 9:53 rests pass while a 9:50 rest is caught. The recap column rest\_credit\_h holds only quarter-hour values, and release note RL-2231 says the time routine came from payroll. One cause gives three different symptoms.
- Pending edits: needs the record\_status column, the spec's note that the driver accepts or rejects edits, and the knowledge that a proposed edit has no effect until accepted. Driver 1318 has this fault and the restart fault at once; they cancel out and the result looks right.
- Split rest in day cabs: needs the event file, the unit\_type column on the roster and the rule that the long period must be in a sleeper berth.
- Driver 1578's adverse claim: the software fault is real, but the driver's own note says the delay was expected. The professional corrects the software result and refers the claim to Safety without ruling on it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Corrected list adds the 13 real violations that run 4471 left out. | All 13 rows present, start times and minutes within 1 minute: 1129 B30 06-12 13:52 35 min; 1237 W14 06-11 04:45 445 min; 1237 D11 06-11 05:40 390 min; 1455 W14 06-10 04:36 465 min; 1455 D11 06-10 05:46 395 min; 1687 W14 06-09 22:00 95 min; 1714 C70 06-08 08:00 170 min; 2126 C70 06-07 11:40 100 min; 2262 B30 06-10 14:04 27 min; 3071 W14 06-03 03:58 440 min; 3071 D11 06-03 04:58 380 min; 3194 C70 06-08 23:44 16 min; 3285 W14 06-04 20:55 110 min. |
| c2 | 12 | Each of the 34 run rows gets the right outcome: 15 stay, 2 change, 17 come off. | All 34 right. Two change: 4471-021 (driver 1733) becomes start 16:13, 12 min; 4471-027 (driver 2344) becomes start 20:40, 25 min. The 17 to remove and 15 to keep are listed in 'answers'. 4471-015 (driver 1578) may be removed or marked 'on hold for Safety'. |
| c3 | 3 | Report says fixing pending edits before the restart rule creates a new false violation for driver 1318. | Names driver 1318, June 8. The run is right to show nothing, but only because two faults cancel. Counting the 150 minutes on June 4 correctly while still refusing the restart gives a false C70 of 105 min. Restart rule must go first or together. |
| c4 | 9 | Break fault is stated with its true trigger: a 30-minute stop made of two or more stored entries. | Says B30 looks for one single stored entry of 30 minutes or more. A stop fails if it is split between statuses (off duty plus on duty, for example) or cut by midnight Eastern. Treats both as one cause. Shows that single on-duty entries of 30+ minutes already count (2155 on June 8, 1388 on June 5). |
| c5 | 8 | Restart fault is traced to an outdated requirement, not to a coding error. | Says the module follows REQ-4.6b, but the requirement for two 1:00-5:00 a.m. periods dates from 2013 and is no longer in force (suspended December 2014). 34 consecutive hours off is enough. The spec must change as well as the code. Five rows come off: 1660 (three) and 2409 (two). |
| c6 | 8 | One rounding fault is named as the cause of missed short rests, short breaks and a short restart. | Says rest is rounded to the nearest quarter hour before it is compared with the limit. Links all three: 10-hour rests of 9:54 (1455) and 9:53 (3071), breaks of 24 min (2262) and 27 min (1129), restart of 33:54 (1714). Cites the quarter-hour values in rest\_credit\_h or the contrast with 9:50 (1266), which is caught. |
| c7 | 7 | Report finds that office edits the driver has not accepted are treated as final. | Says the module uses record\_status 3 (change requested) as if it were active. The original record stands until the driver accepts. Drivers 2126 (C70 missed) and 1237 (W14 and D11 missed) are named, and rejected edits (status 4) are shown to be handled correctly. |
| c8 | 7 | Report finds that split rest is credited to day-cab drivers who have no sleeper berth. | Says the longer period of a split must be at least 7 consecutive hours in the sleeper berth, and the module accepts plain off-duty time. Names 1687 (June 9, W14, 95 min) and 3285 (June 4, W14, 110 min), both in day cabs, and contrasts a valid split such as 1752 or 3342. |
| c9 | 5 | Adverse-conditions fault is right, and driver 1578's claim is passed to Safety. | Says the exception adds two hours to both the 11-hour limit and the 14-hour period; the module extends only driving. Affects 1205, 1421, 1578 and 2344. Says 1578's note ('usual Friday backup, knew it would be slow') probably does not qualify because it was known beforehand, and leaves that to Safety. |
| c10 | 9 | Report advises against 6.4.3 as described, with the right effect of each of its three items. | Item 1 changes nothing, since single on-duty entries of 30 minutes already count. Item 2 corrects 3108 and 3194 but only moves the midnight cut, so Joliet stops across midnight Central now fail (3089 and 3160, June 11). Item 3 hides three real violations: 1342 W14, 2218 D11, 3140 B30. Most faults remain. |
| c11 | 6 | All twelve letters get the right disposition. | Send as printed: 1093, 3316. Withdraw: 1205, 2155, 2409, 3108. Correct and reissue: 1012, 1184, 1342, 1733, 2344, 3140. |
| c12 | 6 | Report finds the five faults in letters and screens. | (1) Letters swap the 11-hour and 14-hour paragraphs: correct are 395.3(a)(3)(i) and 395.3(a)(2). (2) Letter date is the UTC date, a day late for 1012 and 3108. (3) B30 letters quote the pre-2020 rule. (4) Day view prints hours and minutes as decimals: 11.22 for 11.37. (5) Dashboard leaves out June 13: 31 shown, 34 listed. |
| c13 | 4 | Report tells Kimberly that drivers 1752, 1450 and 2033 are correctly absent from the list. | 1752: valid split (3:05 off duty plus 7:10 sleeper berth). 1450: the 21 miles were personal conveyance, which is off duty, so no driving event is missing. 2033: on duty past 14 hours but did not drive after that. None is a software fault. |
| c14 | 4 | Front page alone lets both the Safety director and the developer act. | One page, plain words, states that the run and letters should not be used as they stand, gives the counts (17 to remove, 2 to change, 13 to add, or the writer's own), names the causes, gives the 6.4.3 advice and says who does what next. |

Fatal mistakes:

- The report tells Safety that the run only over-reports, or that the 12 letters or the run 4471 list can be used as they are.
- The report recommends installing 6.4.3 as described as the fix.
- The corrected violation list is missing, or is the run file with only the rows Kimberly asked about changed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
