# Review the nightly fuel card job flowchart

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › everyday assignment for O\*NET task 1314

> **O\*NET task:** Review workflow charts developed by programmer analyst to understand tasks computer will perform, such as updating records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a programmer analyst's flowchart for a nightly fuel card job and complete the database review form, with table access, comments, DDL, job conflicts and a decision. |
|:---|:---|
| Employer (invented) | Oquirrh Freight Systems, Salt Lake City, UT |
| To hand over | Completed Excel review form |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **47 minutes**, so 91.3% of a person's time is saved (three judges: 35 minutes, 47 minutes, 53 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **CHG0048213 – DBA review: Fuel Card Posting (FCP_POST), new nightly job**
>
> Requested by: Tamika Hernandez, Settlements & Fuel Applications (tamika.hernandez@oquirrhfreight.com)  
> Assigned to: Soo-ah Garcia, Database Services  
> Opened: Tue 08/11/2026 10:52  
> Needed by: Wed 08/12/2026, end of day
>
> Soo-ah, quick one between meetings, sorry. Kevin's flowchart for the nightly fuel card job is done (v3) and I need your DBA review before he starts coding. The job replaces the import the Fuel Desk runs by hand every morning.
>
> Please go through the chart step by step and fill in your DBS-014F review form, all five tabs:
>
> - every table each step reads or changes, how it finds the rows, and how many rows on an average night and on the biggest night
> - your comments for Kevin
> - any tables or indexes we need, with the DDL written out
> - the other jobs it will run into, and what to do about each
> - approved or returned, on the front page
>
> Kevin starts on v4 Thursday morning and I'd rather not set up a meeting, so write the comments so he can redraw straight from them.
>
> Attached:
>
> - the flowchart (PDF) and Kevin's step notes
> - scripts for the FleetOps tables it touches
> - last night's table and index stats
> - the Agent job list
> - the Fuel Desk's import log, May 1 to yesterday, for volumes
> - your batch standard (DBS-014) and the blank form
>
> First run is planned for Monday 08/24 at 01:00. If that has to move, say so on the front page.
>
> Send back just the filled-in form (.xlsx) on this ticket. It goes to Kevin and George Hoffman, and I'm taking it to the change board Thursday at 2. Nothing else needed.
>
> Thanks, Tamika

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DBS-014F\_review\_form\_CHG0048213.xlsx](inputs/DBS-014F_review_form_CHG0048213.xlsx) · Excel workbook, 11 KB
- [DBS-014\_batch\_job\_standard.pdf](inputs/DBS-014_batch_job_standard.pdf) · PDF, 42 KB
- [FCP\_flowchart\_v3.pdf](inputs/FCP_flowchart_v3.pdf) · PDF, 65 KB
- [FCP\_step\_notes\_v3.docx](inputs/FCP_step_notes_v3.docx) · Word document, 39 KB
- [fleetops\_fcp\_tables.sql](inputs/fleetops_fcp_tables.sql) · SQL code, 12 KB
- [fleetops\_stats\_20260810.xlsx](inputs/fleetops_stats_20260810.xlsx) · Excel workbook, 10 KB
- [fuel\_import\_log\_may-aug2026.csv](inputs/fuel_import_log_may-aug2026.csv) · CSV table, 9 KB
- [sqlagent\_jobs\_SLCSQLP04.csv](inputs/sqlagent_jobs_SLCSQLP04.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DBS-014F\_review\_form\_CHG0048213.xlsx](output/DBS-014F_review_form_CHG0048213.xlsx) · Excel workbook, 26 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Tamika,
>
> The DBS-014F form is filled in, all five tabs. The chart is **returned**, with 16 must-fix comments. Kevin can redraw v4 from tab 3; comment 21 lists the new step order.
>
> **The first run has to move.** 08/24 doesn't leave time to redraw, review again, code and test. I propose Wednesday 09/09 at 01:00. That is after the large Labor Day file and gives five runs before the first settlement on 09/15. The Fuel Desk keeps running the morning import until then.
>
> **Main reasons it was returned**
> - **Run time:** about 32 hours on an average night, not 25 minutes. The duplicate check reads all 19.5 million fuel lines for every line in the file. I scaled this from Kevin's DEV run. Even on a much kinder assumption it is 8 hours.
> - **Blocking:** everything is one transaction, so dispatch, telematics and Tuesday's settlement would wait on it.
> - **Driver/cash cards:** these lines have no truck, and one is enough to fail the whole file. 70 of the 85 files since May 1 had at least one.
> - **Wrong loads:** about 416 lines a night have no load and would be charged to the previous line's load.
> - **Fuel tax:** no IFTA gallons would be recorded from 09/01, because only the morning import creates those rows.
>
> With the changes I estimate under 10 minutes on the biggest night. The DEV test has to prove that.
>
> **For the change board Thursday:** you could ask for the new date and approval to build the table and indexes (tab 4) on Sunday 08/23.
>
> **Questions for you**
> 1. Will Settlements agree to start the balance check, SETTLE_CALC and SETTLE_PRINT one after another behind this job, instead of by the clock? Without that, a late Tuesday file can miss the week's checks.
> 2. Can the exceptions screen take a truck number and a new site, and does it work without the morning import? Joshua should know.
> 3. Do the Fuel Desk and Tax agree to delete resolved exceptions after 180 days? They can't be brought back.
> 4. Does anything read the "settled" flag on Tuesdays? It would now change early Wednesday.
> 5. Does today's import add cash advances to fuel owed and to load fuel cost? If it does, nothing changes.
>
> The review is dated 08/11. The 1,000-miles-a-day odometer limit is my own figure, and Maintenance can change it.
>
> The file is `/work/output/DBS-014F_review_form_CHG0048213.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 47 minutes | 4 | 2 |
| Without it | 30 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The review is thorough and rightly returns the chart. But the developer will redraw straight from it, and two instructions would build in faults: a rejected file blocking later ones, and follow-on jobs not starting after a failure.
  - Correct the redesigned file loop so a rejected file gets its own record and is skipped that night, instead of being picked again and blocking newer files. (15 minutes)
  - Rewrite the failure path so the balance check and settlement jobs still start when this job fails; as written, the procedure stops before reaching that step. (10 minutes)
- **30 minutes** (counts). The decision to return the chart, the findings and the index scripts are sound. But the developer will redraw straight from these comments, and two instructions would build in a stuck file loop and a broken hand-off to settlement.
  - Correct the file-loop instructions so each file has its own control record and a rejected file is skipped, not picked up again endlessly ahead of newer files. (20 minutes)
  - Redraw the error path so the balance check and Tuesday settlement still start after a failure, for example as a separate job step, because raising the error stops everything after it. (10 minutes)
- **30 minutes**. The review is thorough and rightly returns the chart. But the developer will redraw straight from its comments, and two instructions would build in faults: an endless loop on a rejected file, and follow-on jobs not starting after a failure.
  - Rewrite the file-handling instructions so a rejected file is skipped, not picked up again endlessly, and each file gets its own control record; correct the matching step list. (20 minutes)
  - Correct the failure path so the balance check and settlement jobs still start after an error, for example from a separate job step, everywhere the form describes it. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The redesigned file loop mishandles a rejected file. It is marked failed, which still counts as "not done", so the job picks it again and can block newer files. Each file needs its own control record, and a rejected one must be skipped. *(reasoning or advice)*
2. The error path ends by raising an error, which stops the procedure, yet the next step drawn is starting the balance check and settlement chain. After a failure that step would not run. It should start before the error or as a separate job step. *(reasoning or advice)*
3. The test list says the June 1 file holds both May and June purchases. It covers Saturday May 30 and Sunday May 31, so it is effectively all May and will not test a file split across two tax months. *(fact or figure)*

Slips that would do no harm:

1. The front page says the weekly settled-flag update could reach about 12,900 rows. That total follows the old Tuesday-to-Monday week; on the proposed schedule the highest week in the log is about 10,900. *(fact or figure)*

The verdict: A thorough, well-evidenced review that rightly returns the chart, with accurate volumes, usable index scripts and sound schedule advice. Its redrawn flow has two gaps to fix before the developer follows it: rejected files get picked again, and the follow-on jobs do not start after a failure.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the hidden data-loss faults, such as missing trucks, stale loads and lost tax gallons, and gives exact replacement SQL for each. | It finds the hidden data-loss traps, such as missing fuel-tax rows, cards with no truck and stale load numbers, and gives Kevin working fixes. | It finds nearly every serious fault in the chart and gives Kevin working SQL, index scripts and a full step order to redraw from. |
| What holds it back | The redrawn control flow has two faults: a rejected file gets picked up again, and the settlement chain never starts after an error. | The redesigned flow has two logic faults: a rejected file can be picked again endlessly, and the settlement chain would not start after an error. | Its own redesign has two flow errors: a rejected file can be picked again, and the settlement chain is drawn after an error that stops the procedure. |
| Why this grade | It rightly returns the chart, moves the first run date and catches more serious faults than most reviewers would, with ready-to-use fixes. The mistakes in its proposed redesign are real, but can be corrected when version 4 is reviewed. | All five tabs are filled with sound counts, ready-to-run index scripts and a correct "returned" decision. Most reviewers would miss several problems it catches. Its two redesign faults are real, but version 4 is reviewed again before coding. | All five tabs are filled with sound figures, and hidden faults such as lost tax gallons and fuel charged to wrong loads are caught. The two redesign slips are real, but version 4 is reviewed again before coding. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The review is thorough and rightly returns the chart. But the developer will redraw straight from it, and three instructions would build in new faults: settlement run twice, an endless loop on bad files, and untracked files.
  - Add a check so that restarting the fuel job after Tuesday's driver settlement cannot launch the settlement a second time, in the comments, step order and other-jobs tab. (15 minutes)
  - Change the file search instructions so a rejected file is skipped for the rest of that night, instead of being picked up and rejected endlessly. (10 minutes)
  - Move the step that opens the tracking record to after each file is picked, so second and later files are also recorded as done. (10 minutes)
- **47 minutes** (counts). The decision to return the chart, the reasons and the database scripts are sound. But the developer will redraw straight from these comments, and three instructions would build in a double settlement, an endless loop and untracked files.
  - Add a check that this week's driver settlement has not already run before the job chain starts it, so a Tuesday restart cannot run settlement twice. (20 minutes)
  - Change the file search instructions so a rejected file is skipped for the rest of that night, instead of being picked and emailed again endlessly. (10 minutes)
  - Move the tracking record step to after each file is picked, in both the comment and the new step order, so every file gets its own record. (12 minutes)
  - Correct the test list: the June 1 file covers only May 30 and 31, so ask for a made-up file spanning two months. (5 minutes)
- **53 minutes**. The decision to return the chart is sound and well supported. But the developer will redraw straight from these comments, and a few would build in new faults: a repeated driver settlement, an endless loop and untracked files.
  - Add a check so a restarted job cannot launch the weekly driver settlement a second time, and reflect it in the comments, step order and other-jobs tab. (20 minutes)
  - Change the file search so a rejected file is skipped for the rest of that night, instead of being picked up and rejected again without end. (10 minutes)
  - Move the step that opens the tracking record to after each file is picked, so a second file in one night gets its own record. (10 minutes)
  - Give lines with a blank vendor reference another identifier, such as file name and line number, so a restart does not list them twice. (8 minutes)
  - Correct the test list: the June 1 file holds only May purchases, so ask for a made-up file that spans two months. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Every run, including a restart, ends by starting a chain that launches the weekly driver settlement on Tuesdays. Restarting after settlement, as the form allows, would run it twice and close the new pay week early. A check for an already completed settlement is needed. *(reasoning or advice)*
2. A rejected file is marked failed, but the new file search picks up every file not marked done, oldest first. The same bad file would be chosen, rejected and emailed endlessly, blocking newer files. Rejected files must be skipped for that run. *(does not work)*
3. The new step order opens the tracking record once, before looking for files, then loops back past that step for further files. A second file gets no record and is never marked done. The record should be opened after each file is picked. *(does not work)*
4. The test list says the June 1 file holds May and June purchases. The import log shows it covers Saturday May 30 and Sunday May 31. It cannot prove that fuel tax gallons split correctly across two months; a made-up file is needed. *(fact or figure)*

Slips that would do no harm:

1. Lines with a blank vendor reference go to the exceptions list, but repeats are caught only by that reference. Restarting the job would list those lines twice. They need another key, such as file name and line number. *(reasoning or advice)*
2. The 'as drawn' count of load updates (5,471 average, 10,867 biggest) includes only lines that matched a load. The form itself says unmatched lines also update the previous load, so the count should be near 5,886 and 11,698. *(fact or figure)*

The verdict: A thorough, accurate review that rightly returns the chart and finds the serious faults, with sound volumes and index scripts. But its replacement step order has flaws: a rejected file loops forever, extra files go untracked, and a Tuesday restart could run settlement twice.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | Finds nearly every serious flaw in the chart, sizes each from the supplied data, and gives the developer ready-to-use SQL and index scripts. | It finds nearly every serious fault in the chart, including silent wrong-load charges and lost fuel tax gallons, and gives specific, usable fixes. | It catches nearly every serious fault in the chart and gives exact fixes, with row counts, SQL and index scripts ready to use. |
| What holds it back | Its new step order has control-flow faults: a Tuesday restart could rerun settlement, and a rejected file would be picked up endlessly. | Its own redesigned step order could run the weekly settlement twice after a restart and loop endlessly on a rejected file. | Its own redesign adds faults: a Tuesday restart could run settlement twice, and a rejected file would be picked again endlessly. |
| Why this grade | It rightly returns the chart, moves the date and catches hidden failures most reviewers would miss. The faults in its restart and file-loop advice are real, but a second review and testing come before anything runs. | All five tabs are filled in and the return decision is right and well evidenced. The new step order has real restart and looping faults, but version 4 must be reviewed and tested before coding or use. | The decision to return the chart is right and well supported, and all five tabs are usable. Some restart and file-loop instructions are wrong, but the required second review before coding should catch them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the import log: 85 files, average 5,946 lines, biggest 11,825 on 05/26, 70 files with no-truck lines (403 lines), 8 files with new sites. All match the form.
- Rebuilt the rows-changed totals (30,646 and 60,913 for posting; 6,049,015 and 6,085,161 as drawn). They match.
- Rescaled the DEV run (0.245 s a line x 78): 31.6 h average and 62.8 h biggest. Matches 32 and 63.
- Checked tab 2 steps, indexes and row counts against the DDL and stats. They agree apart from trivial rounding.
- Checked the comments against DBS-014 sections 2 to 7: severities, the 2,000-row commit size, the Returned disposition and the count of 16 must-fix comments are all right.
- Read the DDL for objects 1 to 5: names, filegroups, ONLINE, compression, index-count limit, build slot and size estimates are sound. Not run, no SQL Server here.
- Checked dates and weekdays: 08/23 is a Sunday, 09/09 a Wednesday, 09/15 a Tuesday, with five runs before the first settlement. All right.
- Traced the proposed v4 control flow (comments 12, 14, 15, 21 and tab 5) through a late Tuesday, a restart and a rejected file. Two paths fail.
- Checked the named DEV test files against the log. The description of CFC\_20260601 is wrong.
- Looked at the summary, comments and objects page images. No clipped or unreadable text.

Inspector 2:

- Recomputed volumes from the 85-row import log: 5,946 average lines, 11,825 on Tue 05/26, 5,886 and 11,698 posted. All match the form.
- Rebuilt rows changed from the per-step counts: 30,646 average, 60,913 biggest, 6,049,015 and 6,085,161 totals. All add up.
- Rechecked the run-time scaling (0.245 s x 78 x lines): about 32 h and 63 h, or 8 h and 16 h at a quarter. Matches.
- Checked the driver/cash-card count (70 of 85 files, 403 lines), new sites (8 files, 12 lines) and no-load lines (about 416, \$88,000). All correct.
- Compared step-by-step table access with the chart, step notes, schema and indexes, including the trigger and foreign-key reads. Complete, apart from the small count slip at step 142.
- Checked the DDL against DBS-014 section 5 (names, filegroups, ONLINE, compression, index limit) and the column profile. Sound.
- Checked the job list against tab 5: every job is covered, and the Tuesday latest-case times (03:30, 04:00, 04:11) add up.
- Checked dates and weekdays: 09/09 is a Wednesday, Labor Day is 09/07, and there are five runs before 09/15. Correct.
- Walked the v4 step order in comment 21 against comments 12 and 15 for normal, multi-file and rejected-file nights. It breaks on second files and on rejected files.
- Checked the proposed test files against the import log. The 06/01 file does not cover two months.
- Checked the page images and row heights for cut-off text. None of consequence.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Disposition is Returned: DBS-014 section 7 requires it when any comment is must-fix, and there are several (single transaction, missing index, IFTA update with no insert, NULL truck and no error path, step 170 filter).
   - The work **agrees**
2. Volumes from the 85 files in the import log: average 5,946 lines; biggest 11,825 on Tuesday 05/26/2026 (three days of purchases, no file on Memorial Day), which is a SETTLE\_CALC night. Average / biggest by step: exceptions (92) 53 / 110; posted lines (100, 130) 5,886 / 11,698; truck odometer (112) roughly one per stop at most, 3,266 / 6,502, plus the same again in eqp.TractorAudit by trigger; loads (142) 5,471 / 10,867; deductions and balances (152, 154) 1,832 / 3,660 each; IFTA (162) 3,154 / 6,216. Upper estimate of rows changed in the posting loop is about 30,647 / 60,913, before the landing-table load and steps 170 and 180.
   - The work **agrees**
3. Steps 60-190 are one transaction. It breaks the 2,000-row commit limit and the 5-second lock limit on ops.LoadHeader and eqp.Tractor, with READ\_COMMITTED\_SNAPSHOT off, so TELEMATICS\_ODO\_LOAD, LOAD\_STATUS\_SYNC and DRV\_BAL\_RECON would be blocked. A posted line changes at most 8 rows counting the audit row, so 250 lines per commit always stays within 2,000. Each line's FuelTxn, deduction, balance, load and IFTA changes must share a commit. Once split, restart needs dbo.BatchControl and a guard so exceptions (not covered by the step 80 check) are not written twice.
   - The work **agrees**
4. Step 80 has no index on fuel.FuelTxn.VendorRef: a scan of 390,257 pages (19,512,846 rows) per line, about 2.3 billion page reads on an average night, so the 25-minute DEV estimate does not hold. Fix is a unique index on VendorRef filtered WHERE VendorRef IS NOT NULL, since 9,588,214 older rows are NULL and the other 9,924,632 are distinct; ONLINE, PAGE compression, filegroup INDEXES.
   - The work **agrees**
5. Step 162 only updates fuel.IFTAStateGallons. The rows are created today by the import being retired (about 40,000 new rows a month), so a truck's diesel gallons in a state would be lost without error in any month with no row yet. It needs an insert-if-missing path.
   - The work **agrees**
6. Driver/cash cards have NULL TractorID (126 active) but FuelTxn.TractorID is NOT NULL, so step 130 fails; 70 of 85 files had such lines. Sites missing from ref.TruckStop fail the foreign key; 8 of 85 files. No error path is drawn, so one line rolls back the whole file. Both should go to fuel.FuelException (codes UNT and SIT already exist).
   - The work **agrees**
7. Step 170 updates every row with a SettlementID, 6,012,377 rows every night, and changes ModifiedDt so DW\_EXTRACT\_FLEET would pull them all again. It needs AND SettleStatus = 'O', which leaves roughly 11,000 rows once a week. First run of step 180 deletes 72,955 rows, so it must be done in chunks or cleared beforehand. Step 120: IX\_LoadHeader\_Tractor is on TractorID only and is best widened to (TractorID, DispatchDt) including DeliverDt, replacing the existing index.
   - The work **agrees**
8. Schedule: on Tuesday SETTLE\_CALC starts at 02:00 and needs the fuel deductions, but FCP\_POST can wait for a file until 02:00, so the two must be chained, not timed; SETTLE\_PRINT at 04:15 also runs on the clock. At the DEV rate the biggest file takes about 48 minutes (01:00 to 01:48). There is no file on Sunday and IDX\_MAINT\_WEEKLY starts Sunday 01:00, so run FCP\_POST Monday to Saturday. DRV\_BAL\_RECON at 01:30 overlaps and should follow FCP\_POST.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
