# Write the pork origin database strategy

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 16114

> **O\*NET task:** Develop database architectural strategies at the modeling, design and implementation stages to address business or industry requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a data warehouse strategy, with a supporting workbook, so a pork producer can prove sow farm origin for each load and meet a new packer agreement. |
|:---|:---|
| Employer (invented) | North Raccoon Pork, LLC, Sac City, IA |
| To hand over | Word strategy document and Excel planning workbook |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 44) |
| Left for a person after the AI | **2 hours 20 minutes**, so 94.4% of a person's time is saved (three judges: 2 hours, 2 hours 20 minutes, 2 hours 20 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marilyn Delgado <mdelgado@nraccoonpork.com>  
> **To:** James Hussain <jhussain@nraccoonpork.com>  
> **Date:** Monday, January 19, 2026, 7:42 AM  
> **Subject:** Database strategy for the Open Pen program, due Tuesday the 27th
>
> James,
>
> The steering committee votes on our database strategy for the Floyd Valley Open Pen program on January 29. I need it from you by noon on Tuesday, January 27.
>
> Two files:
>
> 1. **The strategy, in Word, 12 pages at most.** Page one is for Jack and Nancy: what we will do, when, and what they are approving. The rest is for us. Cover three stages:
>    - Modeling: the grain of each new fact, how we carry sow farm origin through the groups, how we keep certificate and site history, and what happens when a movement is corrected.
>    - Design: keys and matching, storage and indexing, retention, access, and how the nightly job stays inside its window through June 2027.
>    - Implementation: releases with dates, who does what, backfill, testing, what gets retired, and the risks.
>
> 2. **The workbook behind it, in Excel.** Storage, the nightly window, and developer hours against what we have. Live formulas, with the assumptions where I can see them.
>
> Make the decisions. For each one, give me the choice, the reason, and the alternative you turned down. Show where every requirement on the list is met or say when it will be.
>
> Base the origin decision on what the 2025 movements show, with counts, not on how the flow is supposed to work. Then run these three loads through your design and show the origin statement figures and whether each would have qualified: LT-25-02457, LT-25-02650 and LT-25-02653. Lauren will check them by hand.
>
> I don't want table scripts or a full column list. That comes after the vote. Follow our standards, and use the planning hours in them. If you depart from a standard, say so.
>
> Attached: Schedule C, requirements, the January 13 minutes, our standards, the current schema, Cheyenne's source and server profile, 60 nights of job history, and the pig movement extract.
>
> Marilyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FV-2025-118\_Schedule\_C.pdf](inputs/FV-2025-118_Schedule_C.pdf) · PDF, 7 KB
- [IS-DW-004\_warehouse\_standards.docx](inputs/IS-DW-004_warehouse_standards.docx) · Word document, 38 KB
- [NRPDW\_current\_schema.sql](inputs/NRPDW_current_schema.sql) · SQL code, 7 KB
- [nightly\_job\_history.csv](inputs/nightly_job_history.csv) · CSV table, 65 KB
- [open\_pen\_requirements.xlsx](inputs/open_pen_requirements.xlsx) · Excel workbook, 7 KB
- [pigmove\_extract\_2024-07\_to\_2025-12.csv](inputs/pigmove_extract_2024-07_to_2025-12.csv) · CSV table, 511 KB
- [source\_and\_server\_profile.xlsx](inputs/source_and_server_profile.xlsx) · Excel workbook, 15 KB
- [steering\_minutes\_2026-01-13.docx](inputs/steering_minutes_2026-01-13.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Open\_Pen\_Database\_Strategy.docx](output/Open_Pen_Database_Strategy.docx) · Word document, 281 KB
- [Open\_Pen\_Database\_Workbook.xlsx](output/Open_Pen_Database_Workbook.xlsx) · Excel workbook, 223 KB

Open\_Pen\_Database\_Strategy.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Open_Pen_Database_Strategy.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Open_Pen_Database_Strategy.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Marilyn,
>
> The database strategy (Word, 10 pages) and the workbook behind it (Excel) are ready. Page one is written for Jack and Nancy.
>
> **What it recommends:** every Must item is in place on Thursday, June 18, with June 25 as the fallback. It uses the server we have and \$15,437.50 of the \$19,000 for outside development.
>
> **Origin:** of 1,294 Floyd Valley loads from April to December 2025, 1,156 (89%) held pigs from more than one sow farm. Our "Open Pen" label would mark 797 of them, but only 100 would have qualified. The design therefore works out origin from the movements, by farm and wean date.
>
> | Load | Percent of head by sow farm | Would it have qualified? |
> |---|---|---|
> | LT-25-02457 | SF02 54.3, SF07 45.7 | No. SF07 was suspended when those pigs were weaned. |
> | LT-25-02650 | SF07 38.4, SF06 29.6, SF01 27.7, SF02 2.5, SF08 1.8 | No. SF01, SF06 and SF08 had no certificate, and SF07 was suspended for part. |
> | LT-25-02653 | SF02 51.8, SF07 48.2 | Yes |
>
> Lauren can check these on the "Origin check" sheet, which lists every movement behind them.
>
> **Before the 29th:**
> - **Pig supply:** we delivered about 630 qualifying head a week from July to December 2025, against 2,900 planned. Nancy should hear this before the meeting. Cedar Bend's certificate also runs out on February 9.
> - **Tightest date:** the May 21 release has only 3.5 of Cheyenne's hours to spare. The fallback, May 28, is the last Thursday before the conformance test.
> - **Barn readings:** the first six-year purge is due this month, and the nightly job has no step for it.
>
> **What I assumed:**
> - Cheyenne and Juan keep their current weekly hours through October 15. The minutes give no end date.
> - The group table was not attached, so I rebuilt the "Open Pen" label from its placement rule. The 797 needs checking against the real column. The 100 does not depend on it.
> - Finishing-site Premises IDs were not attached either, so they are missing from the three statements.
> - No system marks a load as a Program Load. The plan drafts a statement for every load that qualifies, and Lauren releases it.
>
> The last section of the strategy lists four departures from our standards and six open questions, each with a name and a date.
>
> Files are in output/:
> - Open_Pen_Database_Strategy.docx
> - Open_Pen_Database_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours 20 minutes | 3 | 1 |
| Without it | 80 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **80 minutes**. The approach, load counts and three sample loads hold up. But the committee would approve dates resting on understated hours, one planned test would fail as written, and some corrected deliveries would not be rechecked.
  - Add hours for the old barn-reading clean-up and the 08:00 catch-up run, then rebalance the work and correct the spare-time, cost and exceptions statements in both files. (45 minutes)
  - Make the April origin test passable: load the 2024 pig movements by then, or limit the test to loads that do not need them and restate the expected counts. (25 minutes)
  - Rewrite the correction steps so a changed delivery to the packer also triggers a recheck of that load's own statement, including when its source group changes. (10 minutes)
- **80 minutes** (counts). The approach, the counts and the three sample loads are sound. But the committee is voting on dates with almost no slack, some promised work has no hours, one test would fail, and some corrected deliveries would be missed.
  - Add hours for the sensor-data purge and the 08:00 catch-up run, then rebalance the developer's workload and correct the spare hours, cost and dates wherever they appear. (50 minutes)
  - Make the April origin test workable: load the 2024 pig movements by then, or limit the test to loads that do not need them, and update the plan. (20 minutes)
  - Extend the correction steps so that a changed market delivery also triggers a recheck of that load's own statement. (10 minutes)
- **1 hour 45 minutes**. The approach, load answers and nightly forecast are sound. But the committee is approving dates and hours, and the tightest release omits promised work, one acceptance test cannot pass, and one kind of correction would be missed.
  - Add hours for the barn-reading purge and the 08:00 catch-up run, rebalance who does what before the May release, and correct the spare hours, cost and departures wherever they appear. (60 minutes)
  - Fix the April origin test: either load the 2024 pig movements earlier, with their hours, or test only loads that do not need them and restate the expected counts. (30 minutes)
  - Extend the correction steps so a change to a market load's own record also triggers a recheck of that load's statement, and add that case to the tests. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The April origin test must reproduce counts from 2025 loads, but 2024 pig movements are not loaded until October. 441 of the 1,294 loads depend on them, so the test would show about 802 mixed loads, not 1,156, and fail. *(reasoning or advice)*
2. The barn-reading purge and the 08:00 catch-up run are promised in the releases but have no hours in the plan. The paper says only one item was off the standard list, so the 3.5 spare hours before the customer's test are overstated. *(missing)*
3. The correction steps start from the group that received pigs. A market load has no receiving group, so correcting its date or source group would not trigger a recheck of its statement. The load named on the corrected row should be rechecked too. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's statement due dates skip weekends but not holidays, so 49 loads show a due date on a day such as Memorial Day or Christmas. They should show the next business day. The late-ticket count does not change. *(fact or figure)*
2. The "Movements behind it" column counts a movement twice when it reaches a load by two routes. Twenty loads are overstated by four; LT-25-00928 shows 17 but has 13. Farm percentages and results are unaffected. *(fact or figure)*

The verdict: A clear, decisive strategy whose origin counts and three sample loads check out against the records. Its delivery plan has gaps: one acceptance test cannot pass as scheduled, some promised work has no hours, and corrections to market loads would be missed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It bases the design on counted 2025 movements, works all three test loads so they can be checked by hand, and commits to clear, dated decisions. | It rests the origin decision on real counts from 2025 loads and works the three test loads so Lauren can check every step. | It settles the origin design with real 2025 counts and works the three test loads correctly, pig movement by pig movement. |
| What holds it back | The April origin test cannot pass with only 2025 movements loaded, and unbudgeted tasks make the 3.5 spare hours before the customer test unreliable. | The plan before the June customer test is tighter than stated: two promised jobs have no hours, and one acceptance test cannot pass as scheduled. | The April origin test would fail as planned because 2024 movements load too late, and spare developer hours before the customer's test are overstated. |
| Why this grade | The committee can vote from page one, and every requirement has an answer and a date. The planning slips are real, but a small backfill change and a few added hours would fix them. Most professionals would deliver less. | It answers everything asked within ten pages, with clear decisions, correct load results and a live workbook. The mistakes are in scheduling and one correction rule, and can be fixed without changing the approach or the vote. | The committee could vote on it as it stands: clear decisions, dates and costs, backed by correct evidence and a live workbook. The backfill, missing hours and correction gap need fixing, but none changes the recommended approach. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours**. The origin counts, three sample loads and design are sound and clearly argued. But the committee is voting on dates and hours that omit promised work, one test cannot pass as scheduled, and some corrected statements would be missed.
  - Add hours for the barn-data purge, reordered nightly job and 08:00 run, then recheck the May 21 date, outside cost and page one in both files. (60 minutes)
  - Make the spring origin test achievable: load the 2024 pig movements earlier, perhaps using outside hours, or limit the test to loads that do not need them. (25 minutes)
  - Extend the correction steps so an edited market load flags its own statement, and replace the claim that late corrections are rare with the right count. (25 minutes)
  - Keep origin statements until seven years after the pig group's closing year when that is later, as the company standard requires. (10 minutes)
- **2 hours 20 minutes** (counts). The approach, counts and three sample loads are sound. But the committee is voting on dates and money that leave out promised work, one key test cannot pass as written, and some corrected loads would go unnoticed.
  - Add hours for the old barn-data purge, reordered nightly job and 08:00 run, then rebalance staff and outside help and correct the May 21 margin and cost wherever shown. (75 minutes)
  - Fix the spring acceptance test: either load the 2024 pig movements earlier, with hours for it, or test only loads traceable from 2025 records and restate the expected counts. (40 minutes)
  - Extend the correction steps so a changed or cancelled market load flags its own statement, and reword the claim that late corrections are rare. (25 minutes)
- **2 hours 20 minutes**. The approach, counts and three checked loads are sound. But the committee is approving dates built on hours that omit promised work, one acceptance test cannot pass, and some corrected loads would never be flagged.
  - Add hours for the barn-data purge, reordered nightly job and 08:00 run, then rebalance staff or outside hours and update the May date, cost and tables. (75 minutes)
  - Extend the correction steps so an edited or cancelled market load also flags its own statement, and correct the claim that late corrections are rare. (30 minutes)
  - Make the origin acceptance test passable in spring: load the 2024 pig movements earlier with their hours counted, or test only loads that don't need them. (25 minutes)
  - Change the keeping period for origin statements to count from the pig group's closing year when later, matching the company standard. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The origin acceptance test must reproduce the 2025 counts (1,156 mixed loads of 1,294), but 2024 pig movements are not loaded until October. 441 of those loads depend on them, so the test cannot pass in spring. Loading them earlier overruns the May 21 hours. *(reasoning or advice)*
2. The plan promises a barn-data purge, a reordered nightly job and an 08:00 catch-up run, but budgets no hours for any of them and does not say so. The May 21 release has only 3.5 spare hours, so that date is less safe than shown. *(missing)*
3. The correction steps follow only groups that received pigs, so a corrected market load never flags its own statement. In 2025, 91 load records were edited after the statement was due, some changing head count. The paper calls late corrections rare, citing seven. *(reasoning or advice)*

Slips that would do no harm:

1. Origin statements are kept seven years from the load's year. The company standard counts from the year the pig group closes when that is later, so some would be deleted a year early. This is not listed among the departures from standards. *(fact or figure)*

The verdict: A strong, decisive plan: the origin counts, the three test loads, storage and nightly timings all check out. Its weak spots are a spring acceptance test that cannot pass, unbudgeted work behind a very tight May date, and corrections to load tickets that go unnoticed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It bases the origin decision on real load counts and works the three test loads movement by movement, so Lauren can check them by hand. | It bases the origin decision on real movement counts and works the three test loads so Lauren can check every step by hand. | It settles the origin question from actual 2025 movements, with counts, and works three loads movement by movement so Compliance can check them by hand. |
| What holds it back | The May 21 release is tighter than shown because some promised work has no hours, and corrected market loads would not flag their own statements. | The May 21 release is tighter than shown, because some promised work has no hours and its acceptance test needs 2024 data not yet loaded. | The May 21 release is tighter than shown, because some promised work has no hours and one acceptance test needs data loaded only in October. |
| Why this grade | The committee can vote on it: clear decisions, dates, costs, and traceable figures within the page limit. The schedule and correction gaps are real but fixable before building, and most professionals would leave larger ones. | It answers everything asked, with firm decisions, correct load results and a live workbook. The schedule and correction-step gaps are real but can be fixed without changing the approach, and most professionals would leave bigger ones. | It answers everything asked, with firm decisions, correct sample loads and a live workbook. The gaps in spring hours, testing and corrected market loads are real but can be fixed without changing the approach being voted on. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt sow-farm origin from the movement extract under Schedule C 3.3: 1,294 loads, 1,156 mixed, 827 with three or more farms, 797 labelled, 100 qualifying. All match.
- Recomputed LT-25-02457, LT-25-02650 and LT-25-02653: percents, first and last wean dates, certificates and answers all match.
- Checked the secondary counts: 208 tail-ender loads, 127 and 126/11 on mix by day, 592/105, 44%, 128 and 34 keyed late, 327 edits up to 44 days, 120 of 139 nursery groups, 383 of 1,678, 280 days, 9 tail-ender-only failures. All match.
- Checked qualifying head for July to December 2025: 16,625 head, about 632 a week. Matches.
- Recalculated the workbook in LibreOffice: no differences from the saved values. Switching the growth case to rows only gives 05:51, as the strategy states.
- Checked job history: 58 normal nights average a 04:22 finish, 15 end after 04:30, and both late nights were failed sow pulls. Matches.
- Checked nightly projections, storage sizing and bridge rows (3,858 from 475 groups). They hold.
- Checked Hours and Capacity against the section 8 planning hours, available weeks, the ledger freeze and the \$19,000 limit. The arithmetic is right for the tasks listed.
- Compared the tasks named in the release table with the lines on the Hours sheet: some named work has no line.
- Simulated the Release 2 backfill (2025 and 2026 movements only) against the Release 2 acceptance counts: the test fails.
- Checked all 16 requirements, page count (10 of 12) and the page 1, 2 and 6 images. Nothing missing or unreadable.

Inspector 2:

- Rebuilt origin for all 1,294 FVP loads Apr-Dec 2025 from the movement extract with independent code: 1,156 mixed, 827 with 3+ farms, 208 with tail-enders, 127 with later arrivals, 797 labelled, 100 qualifying, 592/105 split, 126/11 final-mix errors. All match.
- Recomputed LT-25-02457, LT-25-02650 and LT-25-02653: farms, percentages, wean dates, certificates and qualify answers all match the paper and the workbook.
- Checked the side counts (120 of 139 nursery groups mixed, 44% of head from another farm, 632 qualifying head a week, 280 days, 383 of 1,678, 34 late tickets, 9 tail-ender failures, 327 edits, 3,858 origin rows). All match.
- Recalculated the workbook in LibreOffice: no errors and no changed values. Switching growth to rows only gives 05:51, as stated.
- Rebuilt the job history statistics: 04:22 normal finish, 15 of 58 normal nights past 04:30, and the trend slopes all match.
- Checked hours against IS-DW-004 section 8, weekly capacity, the \$15,437.50 cost, Thursday dates, the ledger freeze and the August 6 no-help date. The arithmetic is right.
- Ran the planned Release 2 backfill (2025 and 2026 movements only) against the section 1 loads: 441 of 1,294 need 2024 movements, so the acceptance test cannot pass.
- Compared the work listed for each release with the Hours sheet: several named pieces of work have no hours.
- Tested the correction steps against edits made to market movements in 2025: the steps do not reach them.
- Viewed all 10 pages of the paper and the workbook page images: readable, within 12 pages, and the chart matches the table.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Origin must be many-to-many and recursive. Excluding void rows, 1,797 of 2,003 market loads dated 1 Apr to 31 Dec 2025 (89.7%) trace to more than one sow farm, up to 8 farms; 266 loads have three or more levels of receipts, up to 6. In groups, 246 of 277 shipping groups are multi-farm. DimGroup.SourceSowFarm (one farm) cannot carry this, so a group-to-sow-farm/wean-date bridge with shares is needed.
   - The work **agrees**
2. Certificate status must be effective-dated and looked up on the wean date. In the same 2,003 loads, 313 come only from farms flagged IsOpenPen today, but only 152 pass the wean-date rule, so the current Type 1 flag would be wrong on 161. (FVP loads only: 205 flagged, 100 pass, of 1,294.)
   - The work **agrees**
3. LT-25-02457 (group F2532-07, shipped 4 Dec 2025): SF02 54.3%, SF07 45.7%; wean dates 9 and 12 Jun 2025. Does not qualify: SF07 was suspended 6 Jun to 10 Jul 2025.
   - The work **agrees**
4. LT-25-02653 (group F2537-07, shipped 30 Dec 2025): SF02 51.8%, SF07 48.2%; wean dates 17 and 21 Jul 2025. Qualifies: certificates OPA-1152 and OPA-1158-R cover all wean dates.
   - The work **agrees**
5. LT-25-02650 (group F2534-03, shipped 30 Dec 2025): SF07 38.4%, SF06 29.6%, SF01 27.7%, SF02 2.5%, SF08 1.8%; wean dates 2 to 24 Jun 2025. Does not qualify: SF01, SF06 and SF08 were not certified, and SF07 was suspended on 16 and 19 Jun. Includes 104 tail-enders received from F2530-07 on 4 Dec, keyed 8 Dec.
   - The work **agrees**
6. Nightly window: successful steps average about 386 minutes over the last 14 nights (finish about 04:26) and grow about 0.24 minutes a night, so the present job passes the 420-minute limit (05:00) around the end of May 2026 with nothing added. New steps add about 12 minutes with the rolling 60-day origin load (32 with a full origin rebuild). Rewriting FACT\_GROUPDAILY saves about 82 minutes and is needed before July; making the two sow event steps incremental saves about 131 more and removes most of the growth. Carcass files arrive by 01:00, so that step must be placed after 01:00.
   - The work **agrees**
7. Storage is not a constraint. Carcass detail at about 141 bytes a row page-compressed, kept 7 years after the end of the calendar year (about 2.7 million rows at 340,000 a year), is under 1 GB with indexes and the 30% allowance, against 136 GB free. Below the 10 million row standard, so no partitioning or columnstore is needed on it. Settlement's 7 years governs over the agreement's 5.
   - The work **agrees**
8. Developer hours: Cheyenne has 15 working weeks x 22 = 330 hours before the 1 June conformance test and 19 x 22 = 418 before the 25 June release week ends (30 Mar to 10 Apr excluded). At standard hours plus 25%, the Must items need roughly 290 to 345 load-developer hours depending on design, with origin, certificates and the nightly fix (about 175) first. They fit without outside help; Type 2 grower history (50 hours) follows before 8 September.
   - The work **differs, and the work is right**: Its Must tasks, priced from the standard list, total 525 hours against Cheyenne's 374, so outside help is justified.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
