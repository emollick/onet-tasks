# Plan the warehouse server performance test

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16122

> **O\*NET task:** Select methods, techniques, or criteria for data warehousing evaluative procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the performance test plan and pass/fail workbook that will decide whether a plant grower's data warehouse can move to its new database server. |
|:---|:---|
| Employer (invented) | Alpine Ridge Growers, Inc., Grand Rapids, MI |
| To hand over | Word test plan (4-6 pages) and Excel test workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **80 minutes**, so 93.3% of a person's time is saved (three judges: 67 minutes, 80 minutes, 83 minutes) |
| Mistakes that matter | **3**, and 5 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Minh Lopez  
> **From:** Joyce Welch, Data & Reporting  
> **Date:** Thursday, April 16, 2026  
> **Re:** How we decide if the new warehouse server is good enough
>
> Hi Minh,
>
> The SQL Server 2022 box is coming along and I still owe Sean an answer to "how will you know it's OK?" Over to you, please! I need the performance test plan.
>
> You'll remember 2021, when we moved the storage. Everyone voted for a favorite report, we averaged the nine, the average looked great, and then the truck load plan took a minute every morning for two weeks. Ethan still brings it up. This time I want the test set picked from what actually runs, and pass/fail settled before anybody sees a number.
>
> Two things, please:
>
> 1. The test plan, in Word. What we test and why those, what we measure, how each test is run, what counts as a pass, and how it all adds up to go or no-go. Sean signs it, so the first page has to make sense to him. Peter runs it, so the steps need to be clear enough that he isn't calling you on a Saturday. Four to six pages is about right.
> 2. The test workbook, in Excel. The test items with today's numbers and the limit for each, and a place for Peter to type in results so it shows pass or fail by itself.
>
> It needs to cover the reports, the nightly load, and Monday morning when everyone piles in. Oh, and Frank and Peter still disagree about compatibility level, so the plan has to settle that too. Roy is doing row counts and dollar totals, so leave those out.
>
> Everything's in the folder. Start with the project sheet, which has the dates, servers and notes on the exports. I pulled last May as well where we had it, since March isn't our busy time.
>
> Could I have both by end of day Wednesday the 22nd? The project meeting is Friday and Sean likes to read ahead.
>
> Thanks so much. There's rhubarb bread in the break room.
>
> Joyce

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ActiveRequests\_Hourly.csv](inputs/ActiveRequests_Hourly.csv) · CSV table, 43 KB
- [DW\_Upgrade\_Project\_Sheet.docx](inputs/DW_Upgrade_Project_Sheet.docx) · Word document, 39 KB
- [NightlyLoad\_JobHistory.csv](inputs/NightlyLoad_JobHistory.csv) · CSV table, 112 KB
- [QueryStore\_DWSQL01\_2026-03-02\_to\_03-29.csv](inputs/QueryStore_DWSQL01_2026-03-02_to_03-29.csv) · CSV table, 156 KB
- [Report\_Catalog.xlsx](inputs/Report_Catalog.xlsx) · Excel workbook, 12 KB
- [Reporting\_Service\_Expectations\_rev4.pdf](inputs/Reporting_Service_Expectations_rev4.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DW\_Performance\_Test\_Plan.docx](output/DW_Performance_Test_Plan.docx) · Word document, 45 KB
- [DW\_Performance\_Test\_Workbook.xlsx](output/DW_Performance_Test_Workbook.xlsx) · Excel workbook, 56 KB

DW\_Performance\_Test\_Plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DW_Performance_Test_Plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DW_Performance_Test_Plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Joyce,
>
> The test plan (Word, six pages) and the test workbook (Excel) are ready for Friday. Sean's first page stands alone and has his signature line. I filled the workbook with made-up results to check its pass, fail, retest and go/no-go answers. None of the SQL or test commands have been run, because I had no server to run them on.
>
> **How it works:** Peter runs the same work on DWSQL02, as today's server, and on DWSQL03, using the Monday, May 25 data. There are three tests: 30 items one at a time, the Monday load, and a busy Monday hour. The limits come from the Reporting Service Expectations. Where today's server misses a limit, the new one must be no slower. Every item passes or fails on its own, so a slow truck load plan can't hide in an average.
>
> **Picking the items:** They came from what ran in March, plus every Tier 1 report and everything already over its limit. Together they are 77% of report time. The old weekly sell-through report was near the top, but it retired March 13, so I used its replacement.
>
> **Frank and Peter:** Both levels get all three tests. If both pass, we stay at 130 unless 160 saves at least 10% and nothing is clearly slower.
>
> **Please settle before Sean signs:**
> 1. **Does the load have to make 5:30 no matter what?** Last May it finished around 6:00 to 6:10 on all four Mondays. As written, the new server passes if it is no slower than today, so Mondays could still be late. Making 5:30 firm is one setting in the workbook.
> 2. **Are the owners all right with two items that are over but not on the accepted list?** Daily Store Sell-Through averages 11.4 seconds against 10, and one Shrink Dashboard tile averages 5.8 against 5. I held both to "no slower than today."
> 3. **Can Frank save the May 25 backup and load files by May 26?** They are deleted after 14 days, which is before the June 13 retest.
>
> **My judgment calls:**
> - The allowance for normal variation is 5% on reports and 2% on the load.
> - The compatibility rule's 10% cutoffs are mine.
> - The Monday mix is an estimate, because the exports don't show which reports run in which hour. Its size comes from last May: about 3 requests running on average, 20 at the peak. The plan has a check against this May's Mondays before the test.
>
> Files are in output/:
> - DW_Performance_Test_Plan.docx
> - DW_Performance_Test_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 80 minutes | 3 | 5 |
| Without it | 60 minutes | 3 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The test choice, limits, decision rules and self-scoring workbook are sound and ready to sign. But Peter cannot run the hardest test from the page without working out the method himself, and his preparation dates clash.
  - Write out the Monday-morning test as exact commands: the steady load, a way to stop it at 65 minutes, and a timed launch of the 12 bursts. (35 minutes)
  - In the preparation table, have Minh hand over the query text and codes several days earlier, and give Peter trial dates that exist in the older backup. (10 minutes)
- **60 minutes** (counts). The tests, limits and decision rules are sound, and the workbook gave correct results when I filled in trial numbers. But Peter could not run the hardest test from the written steps without calling, which Joyce specifically wanted to avoid.
  - Write out the Monday-morning test for Peter: exact commands, how to stop at 65 minutes, and how to launch the twelve bursts on time. (45 minutes)
  - Give Peter earlier dates for trying out his scripts, because the practice copy of the database will not contain the May 23 to 26 data. (10 minutes)
  - Move Minh's handover of the missing codes and dashboard queries several days earlier, so Peter has them before his own May 22 deadline. (5 minutes)
- **60 minutes**. The tests, limits, decision rules and self-scoring workbook are sound and ready to sign. But Peter cannot run the hardest test from the page without calling, and his preparation dates do not work as written.
  - Write out the exact commands for the Monday-morning test, including how to repeat the steady load, stop it at 65 minutes and launch the 12 bursts on time. (45 minutes)
  - Give Peter earlier dates for trying his scripts, and move Minh's handover of the missing query details several days ahead of Peter's May 22 deadline. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The Monday-morning test, the hardest to run, has no command, repeat count, way to stop at 65 minutes or way to time the 12 bursts. The request asked for steps Peter could follow without phoning; only the first test has a command. *(missing)*
2. Peter must try every script by May 22 and see it return rows, using dates of May 23-26. His trial database is a backup restored by May 18, which lacks those days. The plan should give earlier trial dates. *(does not work)*
3. Minh hands over the planner code, merchandiser, promotion and dashboard query text on May 22, the same day Peter's 30 scripts must be built and tried. About a dozen scripts need those inputs, so the handover should come days earlier. *(reasoning or advice)*

Slips that would do no harm:

1. The plan raises the Monday test load only if this May averaged above 3.5 requests or peaked above 20. The workbook says to raise it if May is busier at all. There should be one rule. *(reasoning or advice)*
2. Page 1 tells the director the 30 items make up 77% of all report time. They make up about 74%; 77% is right only after removing a retired report, which the plan does not say. *(fact or figure)*
3. The plan says last May's busiest hour averaged 3 requests and peaked at 20. That hour, on May 5, peaked at 19; the 20 came on May 12 in a slightly quieter hour. The test is only marginally harder. *(fact or figure)*

The verdict: A strong, well-evidenced plan and workbook: sensible test items, correct limits, a fair comparison and a clear go/no-go rule. The weak spot is Peter's instructions: the Monday-morning test lacks runnable steps, and the script trial has unusable dates and a deadline clash.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Picks tests from real usage, judges each against agreed limits, and gives a working workbook that settles go/no-go and the compatibility argument by rule. | It ties every pass limit to times the departments already agreed, judges each item alone, and settles the compatibility dispute with a fixed rule. | Pass/fail rules are fixed in advance, judged item by item from real usage, and the workbook works out go, retest or no-go by itself. |
| What holds it back | The Monday-morning test lacks commands and timing instructions, and script trial dates and handovers do not line up, so Peter would need to call. | The Monday-morning test gives Peter no commands or timing method, and his script-building dates and inputs do not line up. | The Monday-morning test, the hardest to run, gives Peter no command, stop method or burst timing, and his script deadlines are too tight. |
| Why this grade | The director gets a clear one-page decision rule, and the workbook scores results correctly when tried. The Monday test steps and script deadlines need fixing, but there are weeks to do it, and most professionals would miss more. | The director can sign page one, limits are fixed beforehand, and the workbook tallies passes and fails itself. It spots backups expiring before the retest. The Monday test steps and preparation dates need fixing, but weeks remain. | It settles what to test, the limits and the compatibility argument, and warns the director about late Monday data. Peter needs clearer Monday steps and earlier inputs, but those are quick fixes before late May. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **67 minutes**. The test choices, limits and pass/fail workbook are sound. But Peter cannot run the hardest test from the steps given, his preparation dates clash, and Sean would sign a rule stricter than the one applied.
  - Write out the exact commands for the busy Monday test, covering the looping lists and timed bursts, and how to pull each item's times from the recording file. (50 minutes)
  - Move Minh's deadline for codes and query text several days earlier, and give Peter earlier dates to use when trying his scripts on the older restored copy. (12 minutes)
  - State on the page Sean signs that "no slower than today" allows 5% on reports and 2% on the nightly load. (5 minutes)
- **80 minutes** (counts). The test choice, limits, decision rules and workbook are sound. But Peter must run this unaided on a Saturday, and the hardest test lacks working instructions, his preparation dates clash, and Sean's signing page omits an allowance.
  - Write out how Peter runs the Monday morning test: the commands for the three looping lists and timed bursts, and how to get each item's average and slowest time. (60 minutes)
  - Move Minh's handover of codes and dashboard query text several days ahead of Peter's May 22 deadline, and give earlier dates for trying the scripts on the older copy. (15 minutes)
  - Say on the page Sean signs that "no slower than today" allows 5% on reports and 2% on the nightly load. (5 minutes)
- **83 minutes**. The test choices, limits and decision rules are sound and the workbook judges results itself. But the hardest test lacks instructions Peter can follow alone, his preparation dates clash, and the signature page omits an allowance.
  - Write out how Peter runs the Monday morning test: the exact commands for the looping lists and timed bursts, and how to get each item's times from the recording. (60 minutes)
  - Move Minh's handover of codes and query text to several days before Peter's May 22 deadline, and give earlier dates for trying out the scripts. (15 minutes)
  - State on the page Sean signs that "no slower than today" allows 5% on reports and 2% on the nightly load. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Monday morning test, the hardest to run, has no command or method. Peter is told to loop three lists for 65 minutes and fire 17 scripts every five minutes, but not how, nor how to pull averages from the recording file. *(missing)*
2. Peter must have all 30 scripts built and tried by Friday, May 22, but the codes and full dashboard query text he needs for about a dozen of them are due from Minh that same day. Minh's date should be earlier. *(reasoning or advice)*
3. Peter is to check by May 22 that each script returns rows, but most scripts carry dates of May 23 to 26, which the restored copy will not contain. The plan should give earlier dates for the tryout. *(does not work)*

Slips that would do no harm:

1. The page Sean signs says that where today's server misses a limit, the new one must be no slower. The actual rule lets it be 5% slower on reports and 2% on the load, which only section 2 says. *(wording)*
2. Page 1 and the message say the 30 items make up 77% of all report time. They are about 74%; the 77% is true only after leaving out a retired report, which neither place says. *(fact or figure)*
3. The Truck Load Plan example says a 60-second result would mean no-go. Under the plan's own rules, and in the workbook, a first failure leads to a retest on June 13 or to the other compatibility level. *(wording)*
4. The plan promises to mark any passing result that is over 25% slower than today. The workbook never does this for the nightly load: a load 31% slower shows a plain pass and a count of zero. *(does not work)*
5. For two items, the workbook's 'slowest today, at least' figure is below the item's own average, which is impossible. Monthly Gross Margin shows 34.4 seconds against an average of 42.0. The floor should be at least the average. *(fact or figure)*

The verdict: A sound plan: the right reports, correct current times and limits, a clear go or no-go rule, and a workbook that judges results correctly. But Peter lacks instructions for running the Monday morning test, and the script preparation dates do not work.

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
| What it does best | Picks tests from what actually ran, judges each one alone against agreed limits, and settles go/no-go and the compatibility argument by written rule. | It picks tests from what really runs, fixes limits from the agreed expectations, judges each item alone, and settles the compatibility dispute by rule. | Test items come from real usage, each passes or fails alone against agreed limits, and the workbook works out go, retest or no-go itself. |
| What holds it back | Peter gets no commands for the Monday morning test, and his script deadline falls on the day his missing inputs arrive. | The Monday morning test lacks commands or a script, and Peter's preparation dates clash, so he will need help before the weekend. | The Monday morning test gives Peter no commands or method, and his script deadline falls on the day his inputs arrive. |
| Why this grade | It answers everything asked, with a page the director can sign and a workbook that decides by itself. It catches traps many would miss, such as expiring backups. The gaps in Peter's instructions can be fixed before May. | It answers every request, catches the retired report, late May loads and expiring backups, and gives a workbook that decides by itself. Gaps in the Monday instructions and dates are fixable in the five weeks before testing. | It fixes what went wrong in 2021, settles the compatibility argument by rule, and warns the director that Monday loads already run late. The missing Monday commands and tight dates can be fixed before May. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt report times from Query Store (statements summed, weighted by runs): averages, hours, query IDs and slowest-run ranges match for all 30 items
- Checked which items were picked: every Tier 1 report and every item over its limit is in, and the other 40 catalog items peak at 76% of their limit, as stated
- Recalculated share of report time: 133.0 of 180.8 hours is 73.6%; it is 76.9% only if the retired report is removed
- Recalculated Monday loads from job history: March 3:28:00, May 2025 4:52:24, latest finish 6:10:56, all match
- Checked the monitor figures for Monday 7 to 9 am: 3.06 average and 20 peak in May 2025, match
- Checked limits, dates, 14-day retention, restore times and the weekend timetable against the project sheet and Expectations: they fit
- Checked the preparation table's order and dates against the script parameters: two problems found
- Filled the workbook with made-up results in LibreOffice: pass, fail, retest, go and compatibility-level answers follow the plan's rules
- Entered a load 31% slower than DWSQL02 but inside 4:15: it passes with no 'slower than today' mark
- Looked at plan pages 1 and 4 and the first two workbook page images: readable, no overlaps

Inspector 2:

- Rebuilt report times, runs and hours from the Query Store export (statements summed per report, Power BI matched by view name): all 30 test items and the catalog rows I compared match the workbook
- Checked every query ID, tier, limit and parameter value against the export, catalog and Expectations rev. 4: correct
- Looked for active items over their average limit that were missed: none; the two 'not on the accepted list' items are right, and RPT-009 is correctly excluded as retired
- Recalculated Monday loads from job history: 3:28:00 for March, 4:52:24 for May 2025, finishes 5:59:34 to 6:10:56, log-full failure May 22: all match
- Recalculated Monday 7-9 am activity from the monitor file: peak average 3.06, maximum 20: match
- Filled the workbook with nine sets of results in LibreOffice (equal, 160 faster, only 160 passes, truck plan at 9 s and 60 s, slow load, 5:30 firm, retest passes, 160 dropped): every PASS, FAIL, GO and RETEST answer followed the written rules
- Checked sheet protection, unlocked entry cells, validation and conditional formats: work as described
- Added up the weekend and retest schedules against restore times, a 5-hour load and test durations: they fit the windows
- Checked dates, weekdays and the 14-day retention sum (May 25 to June 8): correct
- Compared the prep table's due dates with what each task depends on: one conflict found
- Looked at the plan's six pages and the first six of the workbook's nine pages: nothing cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tier 1 items that must be in the test set: 10 procedures (ReplenWorklist, StoreSellThruDaily, StoreOnHandDOS, TruckLoadPlan, PickTicketSummary, MerchVisitSheet, BannerScorecard, AvailByZone, PBSSettlement, GrossMarginMonthly) plus the Spring Season Dashboard (7 tiles). From Tier = 1 and Status = Active in Report\_Catalog.xlsx. Picking by CPU alone would miss PBSSettlement (1.9 CPU hours) and GrossMarginMonthly (28 runs, 1.6 CPU hours).
   - The work **agrees**
2. Workload basis, Mar 2-29 2026: about 601 CPU hours in the Query Store export, of which reports, dashboards and extracts are about 492. Nightly load statements (about 99) and index/statistics maintenance (about 8) are covered by the load replay, not the query set. Without the retired report, active reporting is about 461 CPU hours; Tier 1 is about 53% of it, and roughly 25-29 well-chosen reports (a dashboard counted as one) reach about 85-90%. The set must fit Peter's limit of about 30 scripts.
   - The work **differs, and the work is right**: Ranks by elapsed time, which the limits use; its 30 scripts still cover about 81% of active reporting CPU.
3. rpt.usp\_StoreSellThruWeekly\_OLD ranks second by CPU among the procedures (about 31 CPU hours) but is left out: the catalog shows it retired 3/13/26 and it has no runs in the last two weeks. Its replacement, usp\_StoreSellThruWoW (average 24.8 s), goes in. One-off ad hoc queries are left out too.
   - The work **agrees**
4. Today's execution-weighted averages, summing the statements of each procedure: ReplenWorklist 7.7 s, StoreSellThruDaily 11.4 s, StoreOnHandDOS 6.0 s, TruckLoadPlan 4.3 s, PickTicketSummary 2.3 s, MerchVisitSheet 3.7 s, BannerScorecard 8.9 s, AvailByZone 3.2 s, PBSSettlement 8.5 s, GrossMarginMonthly 42.0 s; Spring dashboard tiles 0.9 to 4.7 s each.
   - The work **agrees**
5. Limits from the service expectations: average 10 s Tier 1, 30 s Tier 2, 120 s Tier 3, 5 s per dashboard tile, 20 min for extracts and refreshes. Items already over must be judged as no worse than today. These are the six listed in section 3 plus Daily Store Sell-Through (11.4 s against 10 s, not on the list) and, if tested, the store tile of the Shrink Dashboard (5.8 s against 5 s). Results are judged item by item, not by an overall average.
   - The work **agrees**
6. Nightly load: must finish by 5:30 am from a 1:15 am start, so 255 minutes at most. Monday is the heavy night: about 208 min in March 2026 and 292 min in May 2025, when all four Mondays in the export finished late (5:59 to 6:10) and May 22 was also late after a failure, 5 late mornings against 1 allowed. The test should replay a Monday, and for the May 30-31 weekend the 14-day archive and backup allow Monday May 18 or 25, 2026. Mar 18, 2026 (46-minute wait for a retailer file) is not a fair baseline night.
   - The work **agrees**
7. Monday morning load: the peak in ActiveRequests\_Hourly.csv is 20 requests at once, Monday May 12, 2025, 8 am hour (19 on May 5 at 7 am). March 2026 peaks at 14. The concurrency test should run at about 20 or more, not at the March level.
   - The work **agrees**
8. Design: same backup restored to DWSQL02 (2016) and DWSQL03 (2022), DWSQL03 tested at both compatibility level 130 and 160 with a stated rule for choosing, query and concurrency tests before the load replay changes the data (or a restore between), repeated runs, all fitted into May 30-31 with June 13 for retest and the decision on June 17. Row counts and dollar totals are left to Roy Santos.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
