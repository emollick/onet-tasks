# Recommend usability changes to a log-scaling app

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14653

> **O\*NET task:** Provide feedback and recommendations to developers on software usability and functionality.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review pilot evidence on a timber company's handheld log-entry screen and advise its developers what to change, what to reject, and in what order. |
|:---|:---|
| Employer (invented) | Long Tom Timber Systems, Inc., Eugene, OR |
| To hand over | Word report up to eight pages, Excel analysis workbook, and PNG screen mock-up |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 36) |
| Left for a person after the AI | **55 minutes**, so 96.9% of a person's time is saved (three judges: 50 minutes, 55 minutes, 60 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Kaplan <dkaplan@longtomtimber.com>  
> **To:** Eric Flores <eflores@longtomtimber.com>  
> **Cc:** Hiroshi Olson <holson@longtomtimber.com>  
> **Date:** Monday, November 16, 2026, 8:12 a.m.  
> **Subject:** QA recommendations on RampBook log entry for 6.1
>
> Eric,
>
> Hiroshi and his developers have sent me their proposals for the log entry screen in RampBook 6.1. Their memo is attached. The planning meeting is this Friday, November 20, and I would like them to have your written recommendations before they commit their time.
>
> Please review how log entry in 6.0 is working for the scalers at the four pilot ramps, both in use and in what it records, and advise the developers on what should change. I need the following from you by end of day Thursday:
>
> 1. A report in Word, no longer than eight pages, addressed to Hiroshi, Jack Garrett and Peter Chavez. It should set out what you found and how sure you are of it, what you recommend and in what order, and your answer on each of their proposals, P1 to P8. Please include the list of items you would build in the 6.1 window, within the hours they have. For each item you would build, say how the screen should behave in enough detail that they can work from it, and how we will know afterward that it has worked.
>
> 2. An Excel workbook with the analysis behind your figures, so that Hiroshi can follow each one back to the source files.
>
> 3. A mock-up of the log entry screen as you recommend it, as a PNG at the handheld's own resolution, showing a mixed-species load with a deduction keyed.
>
> If you believe something should be done at the ramps before 6.1 reaches them in January, please say so in the report and state who should do it.
>
> The tickets are already logged, so I do not need them listed again. The developers will read this closely and will have questions, so please give your reasons, including where you disagree with them. I will forward the report to Russell Griffin, so the first page should make sense to someone who was not at the ramps this fall.
>
> Everything I have is in the folder: the memo, the estimates, the exports from the pilot, Lawrence Sorensen's check scale workbook, Minh Weber's session notes, the tickets, the screens and screen settings, and Peter's reference notes.
>
> Thank you,
>
> Deborah Kaplan  
> Director of Product  
> Long Tom Timber Systems, Inc.  
> Eugene, Oregon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [6.1\_estimates.xlsx](inputs/6.1_estimates.xlsx) · Excel workbook, 10 KB
- [check\_scale\_2026.xlsx](inputs/check_scale_2026.xlsx) · Excel workbook, 106 KB
- [dev\_memo\_6.1\_proposals.docx](inputs/dev_memo_6.1_proposals.docx) · Word document, 37 KB
- [loads\_export.csv](inputs/loads_export.csv) · CSV table, 49 KB
- [log\_entries\_export.csv](inputs/log_entries_export.csv) · CSV table, 1.6 MB
- [log\_entry\_screen\_config\_6.0.1.json](inputs/log_entry_screen_config_6.0.1.json) · JSON data, 4 KB
- [rampbook\_reference\_notes.pdf](inputs/rampbook_reference_notes.pdf) · PDF, 6 KB
- [screen\_6.0\_log\_entry.png](inputs/screen_6.0_log_entry.png) · picture, 75 KB
- [screens\_5.4\_log\_entry\_and\_6.0\_close\_load.png](inputs/screens_5.4_log_entry_and_6.0_close_load.png) · picture, 124 KB
- [support\_tickets\_6.0.csv](inputs/support_tickets_6.0.csv) · CSV table, 5 KB
- [ui\_events\_export.csv](inputs/ui_events_export.csv) · CSV table, 93 KB
- [user\_sessions\_october\_2026.docx](inputs/user_sessions_october_2026.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RampBook\_6.0\_log\_entry\_analysis.xlsx](output/RampBook_6.0_log_entry_analysis.xlsx) · Excel workbook, 4.0 MB
- [RampBook\_6.1\_log\_entry\_mockup.png](output/RampBook_6.1_log_entry_mockup.png) · picture, 108 KB
- [RampBook\_6.1\_log\_entry\_QA\_report.docx](output/RampBook_6.1_log_entry_QA_report.docx) · Word document, 369 KB

RampBook\_6.1\_log\_entry\_mockup.png:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RampBook_6.1_log_entry_mockup.png, page 1" width="300"></a>

RampBook\_6.1\_log\_entry\_QA\_report.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="RampBook_6.1_log_entry_QA_report.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="RampBook_6.1_log_entry_QA_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deborah,
>
> The report (six pages), the analysis workbook and the screen mock-up are ready.
>
> **RampBook 6.0 records more logs wrongly than 5.4 did, and the scaler usually can't tell.** On routine check scales, 14 of 40 loads on 6.0 were outside the 2.0 percent allowed per load, against 2 of 40 on 5.4. The 1.8 percent in Hiroshi's memo is added up correctly. But it averages overs against unders, and it includes 13 loads that a mill or landowner had already questioned.
>
> There are three causes:
> - **Deductions:** scalers who learned on 5.4 still key board feet into a field that now wants a percent.
> - **Species:** the last log's species carries over to the next log on mixed loads.
> - **Void:** the Void button sits beside Save, so a thumb going for Save voids the log before.
>
> **Answers on the proposals:** I advise against P1, P2, P4, P5, P6 and P7, and agree with holding P3 and P8 for 6.2. P1 would do harm: it would have recorded 68 logs in our sample at no value. The list I would build instead takes 91 of the 102 hours available.
>
> **These need you or a decision soon:**
> 1. **Settlements.** Landowners may have been under-credited by about \$115,000 since September 8. The sample is small, so the range is \$6,000 to \$229,000. November should be corrected before it settles on December 10, and September can be reopened only until January 8. Reopening is your decision. You may want to settle how to raise this before the report goes to Russell, because the figure is on page one.
> 2. **Settings at the ramps.** Peter can change three from the host next week, without a release. The species one must be tried on a single handheld first, because I could not tell whether 6.0.1 would save a log with no species.
> 3. **January 18.** I recommend holding the release to the other eleven ramps until a check on January 15 passes. Lawrence would need to check-scale 16 loads a week instead of four for two weeks.
> 4. **A question for Hiroshi on Friday.** Can the pilot ramps go back to 5.4 until January?
>
> **Limits:** I worked only from the files, and the mock-up has not been tried on a handheld, in sun or with gloves. I also changed how Undo works from the developers' estimate, which may take some of the 11 hours I left unassigned.
>
> Files are in output/:
> - RampBook_6.1_log_entry_QA_report.docx
> - RampBook_6.0_log_entry_analysis.xlsx
> - RampBook_6.1_log_entry_mockup.png

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The findings, priorities and screen design are sound and well evidenced. But developers would build a void rule that blocks real corrections, one statement about the money is untrue, and page one uses unexplained codes.
  - Rewrite the Undo rule so a scaler who meant one void can still void later logs, and match the wording under the picture of that screen. (20 minutes)
  - Correct the claim that two methods agree on the cost of deduction errors: they give about \$123,000 and \$53,000. Also correct "most of the money" and "most loads". (15 minutes)
  - Say on page one, in a few words each, what the rejected and postponed proposals are and whose memo they come from, keeping the summary to one page. (10 minutes)
  - Add an instruction to remove or ignore the temporary "% GROSS" label when the new version arrives, so the box is not labelled with the wrong unit. (5 minutes)
- **55 minutes** (counts). The findings, answers and build list are sound and traceable. But developers would build a cancel rule that blocks genuine corrections, two claims contradict the report's own figures, and page one loses an outside reader.
  - Rewrite the cancel-a-log rule so a scaler who meant the first cancellation can still cancel a later log on the same truck, and match the pictured screen state. (25 minutes)
  - Correct two overstated claims: the two estimates of deduction losses differ more than twofold, and the species fix rescues half the failing loads, not most. (15 minutes)
  - On page one, say in a few words what each rejected proposal is, so the outside executive can follow what is being turned down. (10 minutes)
  - Add an instruction that the temporary "percent" label on the deduction box is removed or ignored when the new version arrives in January. (5 minutes)
- **60 minutes**. The findings, build list and screen are sound and traceable. But developers would build a void rule that blocks real corrections, a leftover label could bring back the main error, and a few statements contradict the report's own figures.
  - Rewrite the Undo rule, and its small picture, so a scaler who meant one void can still void a later log on the same load. (30 minutes)
  - Correct the claims about money and tolerance: the two deduction estimates differ twofold, deductions are under half the loss, and the species fix rescues half the failing loads. (15 minutes)
  - Say that the temporary "% GROSS" label must be removed or ignored when the new version arrives, or scalers will key the wrong unit again. (5 minutes)
  - On page one, say in a few words what each rejected proposal is and what the memo is, so Russell Griffin can follow it. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. After a void, the new screen offers no further void until the first is undone, re-keyed or the load closes. A scaler who meant the first void cannot correct later logs. In the pilot data this would have blocked 10 voids on 6 loads. *(does not work)*
2. The report says a second method gives "a similar size" for the cost of deduction errors. It gives about \$123,000 against about \$53,000, over twice as much. On the main method deductions are 46% of the loss, not "most of the money". *(fact or figure)*
3. As a stopgap, the deduction box is relabelled "% GROSS" from the host. Nothing says to remove that label, or have 6.1 ignore it, when the box changes to board feet in January. A leftover label would cause the same unit error in reverse. *(missing)*
4. The report flags only two requests as possibly outside the developers' hour estimates. It also asks them to move two buttons, shrink the top bar, rearrange the fields and enlarge text, none of it estimated. The 91-hour plan and 11-hour reserve are less safe than stated. *(reasoning or advice)*
5. Page one rejects "P1, P2, P4, P5, P6 or P7" and cites "the memo" without saying what any of them is. The request wanted a first page that makes sense to an outsider, who could not tell what is being turned down. *(missing)*

Slips that would do no harm:

1. The build table says the species fix "brings most loads back inside tolerance". The report's own figures show it rescues 7 of the 14 failing loads, which is half. *(wording)*

The verdict: A strong, well-evidenced review that finds the three real causes of wrong records and gives developers a usable plan and mock-up. Before use, fix the void rule, the leftover percent label, the overstated deduction cost evidence, the unestimated work and the unexplained proposal codes.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | It traces the bad records to three screen faults, shows why the developers' reassuring figures miss them, and gives a buildable plan within the hours. | It traces the bad records to three screen faults, shows why the developers' reassuring figures missed them, and turns that into a buildable, costed plan. | It traces the recording errors to three screen faults, proves each from the pilot data, and shows why the developers' reassuring averages hid them. |
| What holds it back | The void design blocks a second void while Undo is showing, and the extra layout work is not flagged against the hour estimates. | The Undo design blocks any further void until the first is resolved, and unestimated layout changes make the 91-hour plan tighter than stated. | The void design blocks a second correction, and layout changes nobody estimated make the 91-hour build plan less safe than the report says. |
| Why this grade | It finds the real causes, answers every proposal with evidence, and supplies a traceable workbook and a usable mock-up. The void rule, one overstated cost comparison and unexplained proposal codes need fixing, but Friday's decisions still stand. | It finds the real causes, answers every proposal with evidence and gives developers usable screen rules, ramp actions and pass marks. The Undo flaw, an overstated cross-check and unexplained proposal codes on page one are fixable in discussion. | It answers everything asked, with traceable figures, a buildable screen, dated ramp actions and a real pass test. The void gap, loose cost comparison and unexplained proposal codes need fixing, but most professionals would dig less deeply. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the check-scale comparison from the source files: 14 of 40 routine loads outside 2.0 percent on 6.0, 2 of 40 on 5.4, 11 of 13 queried loads outside, -1.35 percent overall. All match.
- Recomputed the \$115,000 headline, its \$6,000 to \$229,000 bootstrap range and the 420 to 960 load range. All match.
- Recomputed wrong species (40 of 425 on mixed loads; 51 of 52 carried forward, all with a green dot), wrong deducts (22 of 259, none of 57 by fall hires) and the 54 and 2 per thousand fault rates. All match.
- Classified all 293 voids independently: 166 mis-hits, 20 logs lost, 65 and 62 corrections. All match.
- Checked the 68 E-214 events: 52 in board feet, all then saved as the right percent, and 16 slips. Also checked the 10 zero nets and the 2,056-deduct round trip with 3 differences. All match.
- Recomputed weekly speed medians, S07's times, refusals per thousand and contrast ratios. All match.
- Checked hours: 168 less 66 leaves 102, the build list is 91, and the memo's items are 97. Dependencies between items are respected.
- Checked settlement dates (January 8 and February 8), message lengths (14 and 47 characters) and the January gate odds (1.3 and 91 percent). All correct.
- Checked the ticket and session readings: 15 tickets from S07, 4 asking for species keys, and 3 right, 4 prompted, 2 wrong on the mixed load. All correct.
- Measured the mock-up: 720 x 1280, and positions match the dp figures in the report. Gross 610 and net 580 are right, and it shows a mixed load with a deduct keyed.
- Compared the deduct-only cost from the check scale with the second method cited at [7]. They do not agree as the report says.
- Walked the Void/Undo specification through the pilot void log. It blocks later corrections in the same load.
- Review list: 118 rows covering 114 distinct logs, and every faulty 6.0 check-scaled log is on it.
- Report is six pages, addressed as asked, and answers P1 to P8.

Inspector 2:

- Rebuilt check scale results from source: routine 14 of 40 outside on 6.0, 2 of 40 on 5.4, queried 11 of 13, -1.35% and -1.83%: all match
- Re-ran the bootstrap: \$115,000, range \$6,000 to \$229,000: matches
- Recounted wrong species (40/425, 0/719, 51 of 52 carried and green), wrong deducts (22/259, 0/57 new hires), 3 missing logs: match
- Reclassified all 293 voids by time to next Save and re-key: 65 corrections, 166 mis-hits, 20 lost; all 20 loads closed one short: match
- Checked all 68 E-214 events: 52 board feet, 16 slips, \$20,146 of value: match
- Ran 5.4 deducts through the host percent formula: 3 of 2,056 differ by 10 bf: matches
- Recomputed speed by week, S07, new hires and species pick times: match
- Compared the report's two deduct-cost methods: about \$53,000 against \$123,000, not a similar size
- Checked hours (168 less 66 = 102; build list 91) and settlement dates: correct
- Checked host text lengths (14 and 47 characters) and what happens to those overrides when 6.1 arrives: never cleared
- Measured the mock-up: 720 x 1280, positions match the dp list, 40 ft x 19 in, 30 off 610 gives 580: correct
- Checked build spec against the estimate sheet items: some layout work has no hours
- Read page one as an outsider: P-numbers and the memo are not explained
- Scanned the workbook for error values: none; Review list is 114 distinct logs as stated
- Report is six pages, under the eight-page limit; no overlaps seen on pages 1, 4, 5 and 6

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. KEY FIGURES, recomputed from the supplied files. Join on load\_id and log\_no, using SAVED rows only. Saved logs 9,299 (5.4) and 9,285 (6.0). Validation messages 218 and 137, as the memo says. ROUTINE CHECK LOADS (R): 40 loads on each version, 1,156 and 1,147 logs. Wrong species 2 and 40. On 6.0: mixed loads 40 of 425, single-species 0 of 722; by ramp MAP 22, GOS 10, NOT 8, CRS 0; 12 of 15 mixed loads have at least one. Deducted logs on 6.0: 259. Keyed as board feet: 55 where the entry equals the check scale figure and is more than 1 point from the correct percent (56 if within 10 bf is allowed); a generous rule reaches about 75. Off by more than 10 bf: 29, of which 27 take off too much. By experience 55 of 202 against 0 of 57. Over-deduction costs landowners about \$1,130 net over the 40 loads, about \$28 a load. Logs missing from the record: 3 in routine checks (worth \$857), 20 in the whole 6.0 export, none on 5.4. Recorded value against check, pooled: routine -0.02% (5.4) and -1.35% (6.0); all checks on 6.0 -1.83%; Q loads on 6.0 -2.96%. Loads outside 2%: 2 of 40 and 14 of 40 routine; 2 of 42 and 25 of 53 all. Average shortfall on routine 6.0 loads is about \$61 a load, with a 95% range of roughly \$4 to \$122, because it rests on 40 loads. Over the 1,900 pilot loads that is about \$115,000, anywhere from about \$8,000 to \$230,000. A report that gives such a total should give a range or say it is rough. SPEED: medians 9.7 and 10.1 s. Experienced scalers on 6.0 by week: 13.8, 11.3, 10.2, 9.7, 9.3, 8.8, 8.7, 9.1, 8.5, 8.6. Weeks 7 to 10: 8.7 overall, 8.3 on single-species loads (5.4: 9.6) and 9.7 on mixed (5.4: 9.8). List pick 3.4 s, 5.4 key 1.0 s. Carried logs per load CRS 27, GOS 26, MAP 21, NOT 24, so turning carry-forward off with the present list adds up to 93, 88, 72 and 82 s a load. On mixed loads, species keys add about 1.0 s to 2,370 carried logs and save about 2.4 s on 1,208 picked ones, a net gain of about 0.15 s a log. VOIDS: 62 on 5.4, all keyed again with changed values. 231 on 6.0: 146 keyed again unchanged, 65 changed, 20 never keyed again. Of those 20 loads, 19 were closed with OK. CLOSE-LOAD SCREEN on 6.0: median 0.82 s; count did not match the ticket on 26 loads, 25 closed with OK. E-214: 68 messages, 54 multiples of 10, 2 from new hires. CONTRAST: #9E9E9E on white 2.68, on #F5F5F5 2.46; #BDBDBD on white 1.88; white on #43A047 3.30; white on #E53935 4.23; white on #F58220 2.59; #212121 on #F58220 6.21. Published minimums (WCAG AA) are 4.5:1 for normal text and 3:1 for large text; outdoors, higher is better. The red and green species dot relies on color alone (S01 says he cannot tell them apart). TOUCH SIZE: keys are 44 dp high, under the usual Android minimum of 48 dp; SAVE and VOID LAST are 4 dp apart. Four rows of 72 dp need 288 dp plus gaps, out of 568 dp usable. A workable single screen: header 40, species keys 52, fields 64, net line 24, grade 48, keypad 220, Save 56, last-log strip 48, total 552 dp. ROUNDING: for every gross up to 1,000 bf and every deduct in tens, sending the nearest whole percent gives back the exact net. Above 1,000 bf the result is at most 10 bf off; 131 of 9,285 saved 6.0 logs are 1,000 bf or more. HOURS: 30 + 78 + 60 = 168; less 18 + 36 + 12 = 102. Core E02 26, E03 5, E06 24, E07 14, E14 14 = 83. With E11 8 and E19 6 = 97. Or the core with E16 = 99. ANSWERS ON THE PROPOSALS: P1 no. P2 no. P3 no or later. P4 only with dark text, best folded into E11. P5 no, but return the species keys. P6 no, use E14. P7 no as drawn, raise key height on one screen. P8 yes, in 6.2. ORDER: deduction first or species first are both acceptable if argued. The deduction error runs one way and hits every ramp; the species error has the larger gross value (about \$2,680 in routine checks against about \$1,130) but is confined to mixed loads and partly cancels. Voids come next. INTERIM: carry-forward can be switched off by ramp from the host. MAP (75% mixed) is the clear case and NOT (44%) is reasonable; GOS (26%) can go either way; CRS (9%) should stay on. Turning it off everywhere is acceptable only if the added time is stated and accepted. Delaying the January 18 rollout until the fixes are proven at the pilot ramps is a sound extra. SETTLEMENT: September loads settled October 10 can be reopened to January 8, 2027, four days after 6.1 reaches the ramps; October loads to February 8, 2027; November loads settle December 10. HOW WE WILL KNOW: good measures are wrong species on mixed loads and wrong deductions in routine checks, loads outside 2%, voids keyed again unchanged and missing log numbers. A count of validation messages is not a good measure.
   - The work **differs, and the work is right**: Nearly all figures match; wrong deductions over 10 bf recompute to 22 as the work says, not 29.

</details>

<details>
<summary>Complications built into the files</summary>

- Deduction unit. 5.4 took board feet, 6.0 takes percent; the only cue is a pale hint that vanishes on the first digit. The memo reads the 68 E-214 messages as slips and blames new hires. The answer needs the check scale workbook joined to the log export, the event values, the roster in the reference notes and an understanding of old habits carried into a new screen. A professional goes back to board-foot entry and rejects the cap.
- Carried species. The validation count fell because 6.0 stopped asking, not because scalers erred less. Errors show only against the check scale, only on mixed loads, and as the previous log's species. The green dot still shows because the wrong species is on the declared list (39 of 40 cases). A professional ties carry-forward to the declared list and adds one-touch keys, because removing it alone would slow every load.
- Errors that cancel. Species errors run both ways (about +\$1,230 and -\$1,440 on routine loads), so the pooled figure looks fine. The agreement in the reference notes applies per load, where 14 of 40 fail. Check loads marked Q were called for because someone complained, so rates should come from loads marked R.
- Confirmation dialogs. P2 and P6 are the obvious fixes and poor ones. The pilot already has a routine confirmation, the close-load screen, and people clear it in under a second even when a log is missing.
- Slow times and loud complaints. The 6.0 median is raised by learning weeks and three new hires. All 15 layout tickets are from one scaler who is now faster than he was on 5.4, yet his request for the species keys is sound.
- Session results. Moderator prompts and unnoticed errors were counted as completed, the deduction card gave away the unit, and two thirds of those tested had never used 5.4.
- Frozen host record and limited hours. The host takes only whole percent until January 31, 2027, which looks like a bar to board-foot entry but is not. Set-aside time cuts 168 hours to 102, so the sound items (E16 and E17 included) cannot all be built.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds that 6.0 deductions are being keyed in board feet into a percent field, with numbers. | States that scalers still key board feet (the 5.4 unit and how they work out defect) into a field that now takes percent, and supports it by matching the check scale with the export. Expected, routine 6.0 loads: about 55 of 259 deducted logs (accept 45 to 75; about 21%) hold the board-foot figure as if it were percent; about 29 of them (accept 25 to 35) miss by more than 10 bf. Also reads E-214 correctly: 54 of the 68 rejected entries are multiples of 10 from 110 up, which are board feet, not typing slips. |
| c2 | 9 | Explains who makes the deduction error and why training or time will not cure it. | Shows the errors come from experienced 5.4 users, not new hires as the memo says: about 55 of 202 deducted logs for S01 to S12 against 0 of 57 for S13 to S15 (routine loads). Explains it as old habit carried into a changed field. Adds at least one of: the rate does not clearly fall over the ten weeks (about 30% before October 12, 24% after); the unit hint disappears on the first digit; nothing tells the scaler it went wrong. |
| c3 | 9 | Finds that carry-forward silently records the wrong species on mixed loads, with rates. | From routine loads only: 6.0 wrong species about 40 of 1,147 logs (3.5%) against 2 of 1,156 (0.2%) on 5.4; about 40 of 425 (9.4%) on mixed loads and 0 of 722 on single-species loads. Shows that 39 of the 40 were carried from the previous log. Small differences in counts are fine. |
| c4 | 9 | Shows why "errors down" and "inside 2% tolerance" in the memo are both misleading. | Both parts. (1) The validation count sees only entries the app rejects; 6.0 accepts wrong species and wrong deductions silently, so fewer messages does not mean fewer errors. (2) The 2.0% limit applies to each load and the pooled figure lets overs and unders cancel: 14 of 40 routine 6.0 loads are outside 2% against 2 of 40 on 5.4 (with Q loads, 25 of 53 against 2 of 42), though the pooled routine figure is only -1.35%. |
| c5 | 9 | Rejects P1 (cap at 100) and recommends board-foot entry that works within the frozen host record. | Rejects P1 because a board-foot entry over 100 would become a 100% deduction and the log would be recorded as worth nothing (the 68 logs average about \$296, about \$20,100 in the sample). Recommends E02 with E03: key board feet, unit always visible, net shown before Save. Confirms it needs no host change: the handheld sends a whole percent and the host rounds net to 10 bf, which returns the exact net for logs up to 1,000 bf gross and is at most 10 bf off above that. Keeping percent with the label alone, or the bf/percent switch, does not earn full points. |
| c6 | 8 | Recommends species fix that pairs conditional carry-forward with on-screen species keys, and weighs the time cost. | Recommends E07 with E06 together: carry forward only on single-species loads, blank until chosen on mixed loads, one-touch keys from the declared list. Explains why not E08 (removing it everywhere) or E07 alone: the list takes about 3.4 s a pick against about 1.0 s for a 5.4 key, so removal with the list adds about 70 to 95 s a load. Notes that with keys the change costs about nothing on mixed loads, or gives a comparable estimate from the data. |
| c7 | 7 | Rejects or replaces both confirmation dialogs (P2 and P6), with evidence from the pilot. | Advises against P2 and P6 because people dismiss routine dialogs without reading. Cites pilot evidence: close-load screen dismissed in about 0.8 s (median), and 25 of 26 loads whose count did not match the ticket were still closed with OK. For voids, recommends moving the button away from Save and offering Undo (E14), and shows that most voids are slips: 146 of 231 were keyed again with identical values (accept 140 to 150) and 20 logs were never keyed again, so they are missing from the record. |
| c8 | 7 | Advises against P5 (bringing back the 5.4 screen) using a fair comparison of speed and complaints. | Shows the slower median (10.1 against 9.7 s) comes from the first weeks and new hires: the twelve experienced scalers reach about 8.7 s in weeks 7 to 10 (accept 8.5 to 8.9). Shows all 15 layout tickets come from one person, S07 (Cruz), who is himself faster now (8.5 to about 7.4 s). Still takes the valid part of his request: the species keys. |
| c9 | 6 | Judges P3 dark theme and P4 orange accent on daylight legibility, with contrast figures. | P4: white on #F58220 is about 2.6:1, below the 3:1 (large text) and 4.5:1 minimums and worse than the present green (3.3:1); suggests dark text (about 6.2:1) or a darker fill. P3: advises against or defers, because dark text on a light screen reads better in bright daylight, and the washed-out text is a contrast fault (#9E9E9E about 2.7:1, #BDBDBD about 1.9:1 on white) fixed by E11 in 8 hours. |
| c10 | 5 | Discounts the October sessions properly instead of repeating 9 of 9 and SUS 82.5. | Makes at least two of these points. T4: only 3 of 9 finished correctly without help (P4, P7, P9); 4 were prompted by the moderator (P1, P3, P5, P8) and 2 saved a wrong species unnoticed (P2, P6). T3: the card said "10 percent", so it could not reveal the unit problem. Six of nine people had never used 5.4. SUS measures satisfaction, not accuracy (P6 scored 92.5 with a wrong load). |
| c11 | 5 | The 6.1 build list fits the real hours and respects dependencies. | Net time is 102 hours (168 less 66 set aside). List totals 102 or less from the estimates and includes E02+E03, E06+E07 and E14 (83 h). Expected remainder: E11 and E19 (97 h total), or E16 in their place (99 h); other choices are fine if defended. Says what waits for 6.2, with P8 (E17, 28 h) and P7 (E15) addressed. P7: 72 dp keys force a second page; a modest increase to 48 dp or more on one screen is the better course. |
| c12 | 5 | Recommends action at the ramps before January, matched to what can be changed without a release. | Uses the remote settings in the config file: label or message override so the deduction unit is always shown (for example "Deduct % gross", 14 characters), and carry-forward turned off by ramp, at least at Mapleton, with a reason for leaving it on where loads are mostly single-species (Creswell). Also calls for review of deductions and short loads already recorded, with owners named, and notes the 90-day limit: September loads, settled October 10, close January 8, 2027. |
| c13 | 5 | Each item to be built is specified well enough to code and to check afterward. | For the deduction, species and void changes, states the behavior including awkward cases (for example deduct larger than gross, a species not on the declared list, how long Undo lasts, blank species at Save) and gives a measure with a starting value and a target, drawn from check scale or log records (for example wrong species on mixed loads from 9.4% to under 1%). Does not use the count of validation messages as the measure. |
| c14 | 5 | Mock-up is a usable log entry screen that carries out the recommendations and would work on the device. | PNG is 720 x 1280. Shows a mixed load with species keys from the declared list, a deduction with a "bf" unit visible beside the keyed value, net volume before Save, and Void or Undo apart from Save. Everything fits between the status and navigation bars, touch controls look at least 96 pixels (48 dp) high, text is dark on light and legible, nothing overlaps, and figures shown agree (gross less deduct equals net). |

Fatal mistakes:

- Recommends capping deductions over 100 at 100 (P1), which would record defective but valuable logs as worth nothing.
- Reports that 6.0 records logs more accurately than 5.4, or that its recorded values are sound, on the strength of the validation count or the pooled 1.8% figure.
- Contains no usable recommendation on either of the two errors that misstate what landowners are paid: the deduction unit and the carried species.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
