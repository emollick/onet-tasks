# Review the nightly close workflow charts

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › demanding assignment for O\*NET task 1314

> **O\*NET task:** Review workflow charts developed by programmer analyst to understand tasks computer will perform, such as updating records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a programmer's workflow charts for a new overnight database job, work one real night through them, and correct them before coding starts. |
|:---|:---|
| Employer (invented) | Barham Cine Rentals, Inc. (film and TV equipment rental house), Los Angeles, CA |
| To hand over | Word memo (3 pages or fewer), Excel workbook, and revised workflow charts v0.5 as PDF |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 34) |
| Left for a person after the AI | **80 minutes**, so 95.6% of a person's time is saved (three judges: 70 minutes, 80 minutes, 85 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#nightly-close** · Monday, June 15, 2026
>
> **Betty Wright** 8:52 AM  
> morning. Scott's workflow charts for the new Nightly Close are finished (v0.4, in the folder). he and Frank want to start coding Thursday. before they do I need our DBA to go through them and tell me what this thing is really going to do to RentalDB
>
> **Betty Wright** 8:53 AM  
> so that's you. in back to back budget stuff till Wed so typing fast
>
> **Scott Sandoval** 8:55 AM  
> Everything's in the folder: charts, the requirements everybody signed (BR-0261), DDL and procs, the job schedule, and my timings from last week. Box numbers are on the charts.
>
> **Betty Wright** 8:58 AM  
> what I need by end of day Wed:
>
> 1. memo to me, Word, 3 pages max. can we build from these charts, yes or no. what has to change and why, worst first. Nadia will read it and she's the COO, not a database person, so page 1 has to work for her
>
> 2. Excel workbook. box by box, what each one reads and writes, rows on a normal night, how long it runs, what it holds up. plus the Thursday thing, see Ashley
>
> 3. the charts redone as v0.5, PDF, same box numbering style. Scott codes from these so they need to be complete. pages you wouldn't touch can go in as is
>
> **Ashley Cook** 9:04 AM  
> Thursday thing: I'd like to see Thursday June 11's close worked through on real data. What the charts as drawn would have billed and what balances and holds they'd leave, next to what they should be under BR-0261. Totals, and by customer. Assume it runs start to finish with no errors for that part. Extract is in thu_extract.
>
> **Bruce Washington** 9:11 AM  
> and which Friday pickups would have got a pick ticket and which wouldnt. thats the bit I care about
>
> **Betty Wright** 9:13 AM  
> anything that's a judgment call, make the call and say so in the memo. don't wait for me, I won't be looking at this again before Wed
>
> **Betty Wright** 9:14 AM  
> gotta run. thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BR-0261\_Nightly\_Close\_Requirements.docx](inputs/BR-0261_Nightly_Close_Requirements.docx) · Word document, 39 KB
- [NightlyClose\_Workflow\_v0.4.pdf](inputs/NightlyClose_Workflow_v0.4.pdf) · PDF, 21 KB
- [Prototype\_timings\_2026-06-09.eml](inputs/Prototype_timings_2026-06-09.eml) · email, 2 KB
- [RentalDB\_environment\_and\_jobs.xlsx](inputs/RentalDB_environment_and_jobs.xlsx) · Excel workbook, 15 KB
- [RentalDB\_objects.sql](inputs/RentalDB_objects.sql) · SQL code, 15 KB
- [thu\_extract/Asset.csv](inputs/thu_extract/Asset.csv) · CSV table, 276 KB
- [thu\_extract/Customer.csv](inputs/thu_extract/Customer.csv) · CSV table, 27 KB
- [thu\_extract/EquipType.csv](inputs/thu_extract/EquipType.csv) · CSV table, 155 KB
- [thu\_extract/OrderLine.csv](inputs/thu_extract/OrderLine.csv) · CSV table, 404 KB
- [thu\_extract/README.txt](inputs/thu_extract/README.txt) · text, 1 KB
- [thu\_extract/RentalOrder.csv](inputs/thu_extract/RentalOrder.csv) · CSV table, 47 KB
- [thu\_extract/ScanStaging.csv](inputs/thu_extract/ScanStaging.csv) · CSV table, 94 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NightlyClose\_Review\_Memo.docx](output/NightlyClose_Review_Memo.docx) · Word document, 40 KB
- [NightlyClose\_Review\_Workbook.xlsx](output/NightlyClose_Review_Workbook.xlsx) · Excel workbook, 802 KB
- [NightlyClose\_Workflow\_v0.5.pdf](output/NightlyClose_Workflow_v0.5.pdf) · PDF, 30 KB

NightlyClose\_Workflow\_v0.5.pdf (the first 1 of 9 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="NightlyClose_Workflow_v0.5.pdf, page 1" width="420"></a>

NightlyClose\_Review\_Memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="NightlyClose_Review_Memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Betty, the memo, the workbook and the v0.5 charts are done.
>
> **Can we build from v0.4? No.** Scott and Frank can start Thursday from v0.5 instead.
>
> **What v0.4 would do on its first night**
> - **Database stops:** it runs out of log space between about 03:40 and 03:50. Dock scans and checkouts then fail at all three sites until 05:15 at the earliest, and nothing from that night is saved.
> - **Pick tickets:** none at 04:00. Even with enough log space, the job would end at 05:14, after trucks start loading.
>
> **Ashley: Thursday June 11, if it had run clean**
>
> | | v0.4 as drawn | BR-0261 |
> |---|---|---|
> | Charges | \$248,466.85 | \$216,867.40 |
> | Added to balances | \$496,933.70 | \$216,867.40 |
> | Customers held by mistake | 22 | 0 |
> | Holds taken off by mistake | 9 | 0 |
>
> The totals and the by-customer detail are in the workbook.
>
> **Bruce: 79 Friday pickups**
> - 16 would have been refused by mistake, and 6 would have printed for customers who should be on hold.
> - Those 22 are named on page 3 of the memo. All 79 are in the workbook.
>
> **Scott**
> - Every page changed, so none went in as is, and the box numbers start fresh.
> - I added a page, NC-08, with the database changes, the cut-over order and the tests.
>
> **Not proven yet**
> - **Amounts:** I checked v0.5 against Thursday's data outside SQL Server, and it matched a separate calculation to the cent.
> - **Speed:** this is untested. The step that locks the counter has to stay under 10 seconds, because screens time out at 30. Please don't set a go-live date until the tests on NC-08 pass.
>
> **Two things I need from people**
> 1. Ashley, is it OK to save availability separately, after the money? I read "all or nothing" as covering returns, charges, balances and holds. Keeping availability in the same step is what breaks v0.4.
> 2. Nancy and Ashley, what does the old 23:30 job print? It failed on May 26 with "printer offline", and BR-0261 doesn't mention a printout.
>
> My other judgment calls are in the memo. I dated the memo and charts June 17.
>
> Files are in output/:
> - NightlyClose_Review_Memo.docx
> - NightlyClose_Review_Workbook.xlsx
> - NightlyClose_Workflow_v0.5.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The verdict, Thursday figures and pickup lists can be used now. But programmers code directly from the new charts, which would lose or double-send charges to accounting after a missed or late night, and could jam the recovery.
  - Change the charts so the accounting export sends every date the job has just closed, including a missed night, and make the missed-night test check for it. (35 minutes)
  - Add a check so an item due to be billed as lost, but already returned and rented out again, no longer makes the whole night's close fail repeatedly. (20 minutes)
  - Correct the on-call instruction and export change so that after a late close only unsent charges go to accounting, not the day's counter charges a second time. (15 minutes)
- **80 minutes** (counts). The verdict, Thursday figures and pickup lists are sound. But the programmer codes from the new charts, and after a missed or late night they would lose charges, send some twice, or jam. The other slips change nobody's decision.
  - Change the new charts so the accounting export sends charges for every date closed that night, including a missed night, and make the missed-night test check this. (35 minutes)
  - Add a check so an item due to be billed as lost, but since returned and rented out again, no longer makes the whole close fail on every retry. (25 minutes)
  - Correct the on-call instructions and export change so a late close sends accounting only charges not already sent, instead of sending that day's counter charges twice. (20 minutes)
- **85 minutes**. The verdict, Thursday figures and pickup lists can be used now. But the programmer codes from the new charts, and after a missed or late night they would lose charges, send some twice, or jam.
  - Change the new charts so the accounting export sends charges for every date just closed, including missed nights, and make the missed-night test check this. (40 minutes)
  - Fix the late-close instructions and export change so a rerun sends only charges not already sent, instead of sending that day's delivery and other counter charges twice. (20 minutes)
  - Give items billed as lost the same 'already out again' check that returns get, so a late close cannot fail its row count on every retry. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. When a missed night is closed automatically on the next run, its charges never reach accounting, because the 03:30 export only sends yesterday's date. The new charts should export every date closed, and the missed-night test should check it. *(missing)*
2. A catch-up or late close can jam. If an item due to be billed as lost has since been returned and rented out again, the row-count check fails, the whole night is undone, and every retry fails the same way. Loss lines need the check returns get. *(does not work)*
3. After a late close, the on-call note says to rerun the whole accounting export for that date. That sends the day's counter charges, such as deliveries and expendables, a second time. Only charges not yet sent should go. *(reasoning or advice)*

Slips that would do no harm:

1. The memo blames all 22 mistaken credit holds on charges being added twice. That explains 19; the other three customers (2441, 2856, 2877) would still be held because the old charts also bill the wrong rental lines. *(reasoning or advice)*
2. The memo says 687 rentals were "not billed on return day". Only 620 came back on Thursday; the other 67 came back after midnight, so Thursday was an ordinary rental day for them. The dollar total is right. *(wording)*
3. The rule-by-rule sheet says the old design starts blocking the counter at 02:00:43. The workbook's other sheets correctly show about 02:00:10. *(fact or figure)*
4. The box-by-box sheet overstates the indexes updated on the order line table: it says four for status changes and two for the weekly count. The database script shows three and one. *(fact or figure)*

The verdict: The work rightly says not to build from the old charts, and its Thursday billing, balance, hold and pickup figures check out to the cent. The new charts need fixes before coding: recovery after a missed or late night can skip, duplicate or block charges.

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
| What it does best | It shows the old design would run out of log space and bill wrongly, proves it on Thursday's real data, and supplies redrawn charts ready for coding. | It finds the failures that would sink the first night, prices them on Thursday's real data, and hands over redrawn charts Scott can code from. | It finds why the old design would fail on its first night, prices every billing error on real data, and redraws a complete, codable replacement. |
| What holds it back | Recovery after a missed or late night is flawed: charges can miss accounting, be sent twice, or the catch-up run can jam. | The recovery path is incomplete: charges from an automatically closed missed night never reach accounting, and a late re-export sends counter charges twice. | Recovery after a missed or late night is flawed: some charges never reach accounting or go twice, and one case blocks every retry. |
| Why this grade | It gives a clear no, finds the serious faults, answers Ashley and Bruce with traceable figures, and redraws every chart. The remaining faults affect only missed or late nights and can be fixed before go-live. | Clear no, correct money and pickup figures, and a sound redesign with tests before go-live. The remaining faults affect only missed or late nights and are small fixes; most professionals would have missed more. | It gives a clear no, dollar-exact Thursday results, named pickups and complete new charts with tests. The remaining faults affect only missed or late nights and can be fixed before launch; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own replay of Thursday June 11 from thu\_extract, as drawn and under BR-0261. Charges (\$248,466.85 / \$216,867.40), balances, 22 wrong holds, 9 holds removed and 3 holds missed all match.
- Compared all 412 customers, 4,982 order lines and 79 Friday pickups with the workbook row by row: no differences. The 16 refused and 6 printed by mistake are confirmed.
- Recalculated run time (05:14:08), log need (14,613 MB against an 8,192 MB maximum) and log-full times (03:39 to 03:50) from Scott's timings: all correct.
- Checked the side figures: 229 of 256 customers locked, 87 scans worth \$749,050, 265 early notices, 1,266 lines / \$106,878.55 for the Saturday reset, 37 turnarounds, orders closed 121 / 144 / 146. All correct.
- Walked each v0.5 chart page for normal, rerun, missed-night, Sunday and turnaround cases. The logic holds, except that a missed night closed on the next run is not carried to the AR export.
- Checked the new trigger, unique indexes, cut-over dates and 5.8 row counts against the DDL: sound.
- Viewed all nine v0.5 chart pages and memo pages 1 and 3: readable, nothing overlaps, memo is within 3 pages.
- Compared lock start times and index counts across workbook sheets with the DDL: two small slips.

Inspector 2:

- Wrote my own replay of the Thursday June 11 close from thu\_extract. v0.4 gives \$248,466.85 charged and \$496,933.70 added to balances. BR-0261 gives 2,359 DAY charges for \$205,242.40 plus 3 LND for \$11,625.00, \$216,867.40 in all. Every total matches.
- Compared balance and hold under both versions for all 412 customers on 'Thu by customer' with my replay: 0 mismatches.
- Friday pickups: 79 orders, 16 refused by mistake, 6 printed by mistake, 54 right and printing, 3 right and held. The names, order numbers and times on memo page 3 all match.
- Log and run time recalculated from Scott's timings: 14,613 MB needed against 8,192 MB, log full about 03:39 to 03:50, finish 05:14. All correct.
- Side figures checked and correct: 229 of 256 customers locked, 37 turnarounds, 87 late scans worth \$749,050.00, 265 early notices, 1,390 wrong lines, 1,266 full lines worth about \$106,900.
- v0.5 row counts checked and correct: 3,033 order lines updated, 146 orders closed, 1,371 returns.
- Walked the v0.5 charts box by box against BR-0261, the DDL and the procs, including late, failed and missed-night paths. Two faults found in the recovery paths.
- Looked at the page images of the memo (3 pages), v0.5 sheets 1 and 3 to 9, and the workbook Summary page: readable, box numbers present, connectors go where the text says.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VERDICT: No, do not build from v0.4. The job would fail on its first night. NC-06 is nearly all of the rows and about 99% of the time; NC-01 to NC-05 are small (about 2 min 12 s in total row by row).
   - The work **agrees**
2. RUN TIME (Thursday volumes at prototype speed): NC-01 10 s, NC-02 35 s, NC-03 76 s, NC-04 6 s, NC-05 6 s, total about 132 s. NC-06: 3,480 types x 3 sites x 180 days = 1,879,200 passes; 640 s x 18 = 11,520 s = 3 h 12 min. End about 05:14. LOG: (412.6 + 398.0) MB x 18 = 14,591 MB (used 7,427, reserved 7,164). 8,192 MB is reached after about 1,055,000 passes, 1 h 48 min into NC-06, about 03:50. A rollback then usually takes at least as long as the work did, holding locks past the 04:00 pick tickets. READ\_COMMITTED\_SNAPSHOT is off, so readers (web feed, AR export, pick tickets) wait on uncommitted rows.
   - The work **agrees**
3. THURSDAY JUNE 11, RUN AT 02:00 FRIDAY. Use only scans before 02:00: 1,451. Unknown barcode 9. As drawn: 1,377 returns, 65 no open line, 3,605 lines examined, 2,365 DAY = \$200,841.85; 6 LND = \$47,625.00 (due May 28: \$3,025, \$900, \$7,700; due May 29: \$12,600, \$18,000, \$5,400); 373 lines set LATE. Should be: 1,371 returns, 71 no open line (second reads and items with no open line), 2,359 DAY = \$205,242.40; 3 LND = \$11,625.00 (May 28 only); 111 late (due before June 11 and still out).<br>Day-charge gap: not billed but should be 692 lines, \$60,996.80 (690 returned at 10:00 or later, 2 turnaround lines closed in error). Billed but should not be 698 lines, \$56,596.25 (690 checked out at 15:00 or later, 8 returned before 10:00 whose old line stayed open). Net \$4,400.55 under.<br>Return scans before 10:00 Thursday: 457 lines; 10:00 or later: 914.
   - The work **agrees**
4. BALANCES (sum of all 412 customers): start \$13,307,632.69. Charts leave \$13,804,566.39 (start + 2 x \$248,466.85). Should be \$13,524,500.09 (start + \$216,867.40). Overstated by \$280,066.30. 182 customers charged as drawn, 170 should be.
   - The work **agrees**
5. HOLDS: start 14; as drawn 32; should be 22. Held wrongly (22): 2135 limit 25,000, charts leave 25,312.49, should be 23,912.49; 2371 limit 25,000, charts leave 25,248.90, should be 24,477.60; 2413 limit 50,000, charts leave 50,384.78, should be 49,415.98; 2414 limit 15,000, charts leave 16,222.88, should be 14,465.63; 2441 limit 100,000, charts leave 102,831.68, should be 98,703.88; 2457 limit 50,000, charts leave 50,609.76, should be 48,113.26; 2478 limit 100,000, charts leave 100,321.18, should be 98,690.38; 2626 limit 150,000, charts leave 150,900.34, should be 148,696.34; 2702 limit 150,000, charts leave 150,339.05, should be 149,888.95; 2757 limit 100,000, charts leave 100,713.28, should be 99,708.28; 2789 limit 100,000, charts leave 100,149.55, should be 99,592.75; 2856 limit 250,000, charts leave 251,634.43, should be 249,175.23; 2874 limit 10,000, charts leave 10,299.34, should be 9,273.34; 2877 limit 100,000, charts leave 100,998.69, should be 99,361.09; 2925 limit 25,000, charts leave 26,217.07, should be 21,618.57; 3007 limit 15,000, charts leave 15,167.56, should be 14,494.56; 3059 limit 250,000, charts leave 250,377.48, should be 249,719.88; 3086 limit 75,000, charts leave 75,650.43, should be 73,720.43; 3101 limit 40,000, charts leave 40,318.68, should be 39,686.88; 3154 limit 15,000, charts leave 15,878.97, should be 14,756.77; 3203 limit 75,000, charts leave 75,358.87, should be 74,402.72; 3222 limit 40,000, charts leave 40,276.50, should be 39,776.00. Accounting holds wrongly cleared (9): 2091, 2178, 2356, 2553, 2580, 2589, 2669, 2808, 2951. Should go over limit but missed (3): 2619, 2767, 2886. Correct new holds (8): 2258, 2608, 2619, 2698, 2767, 2886, 2944, 3142.<br>FRIDAY PICKUPS (79 orders in RES): tickets as drawn 60, should be 70. Wrongly blocked (16): 119282, 119284, 119285, 119287, 119288, 119290, 119292, 119293, 119295, 119296, 119297, 119298, 119300, 119302, 119303, 119304. Wrongly printed (6): 119310, 119311, 119312, 119313, 119315 (holds cleared) and 119306 (missed hold). Correctly blocked in total (9): 119306, 119308, 119309, 119310, 119311, 119312, 119313, 119315, 119317. Removing only the double count still leaves 3 customers wrongly held.
   - The work **agrees**
6. TURNAROUNDS: 37 items with two OUT lines. Charts close all 37 new lines; 31 old lines stay open, 6 old lines are closed only because the item was scanned twice. SCANS LOST: 87 taken between 02:00 and 05:14 (80 by 05:00, next arrival after 06:00).
   - The work **agrees**
7. MODEL DESIGN: start, set business date and run record, refuse to run twice for a date; claim this run's scans by ScanID; work out matches, charges, late and loss in work tables; one short transaction posts returns (scan time), charges (business date), week counters, late marker, loss, holds (add only, never clear) and marks only the claimed scans; commit. Then availability set-based in batches of about 20,000 rows (Sunday's job: about 21 min, so done around 02:25), starting from the actual calendar day. Then mark the run complete; web feed, AR export and pick tickets check that marker, and WK\_RESET follows Saturday's close. On error in the posting step: roll back all of it, log, retry the whole step, then alert and stop. On error in availability: the money stays posted, rerun availability alone.<br>ACCEPTABLE ALTERNATIVES: leaving NC-03 and NC-04 as single-row inserts (time is not the problem there) if the worker deals with about two minutes of held locks, for example by committing per order with a safe rerun and telling Ashley that O-2 is met by rerun rather than rollback; refreshing only availability rows that changed; turning on READ\_COMMITTED\_SNAPSHOT as an extra, as long as it is not offered as the cure for blocked writers; counting weekly billed days from Charge. Claiming that the row-by-row updates would escalate to a table lock is a small technical error (the 5,000-lock threshold applies per statement); do not deduct more than 1 point in c13. SIMPLE or BULK\_LOGGED recovery is a bad answer: SIMPLE breaks the 15-minute log shipping, and neither lets one open transaction's log be cleared.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Balance trigger (RentalDB\_objects.sql, trg\_Charge\_AI; charts 3.7, 4.6, 5.4). The balance is counted twice as drawn. The usual speed-up, one multi-row insert, breaks the balance the other way because the trigger handles one row. A professional drops 5.4 and either keeps single-row inserts or rewrites the trigger first.
- Nested transactions and the error page (charts NC-00, every page, NC-07). Needs SQL Server knowledge: ROLLBACK goes to the outermost BEGIN TRAN. With box 0.9, a failure loses the night's returns for good. Since NC-06 will fill the log, this happens on the first night.
- Log size (prototype e-mail, environment workbook). Scott tested 1/18 of the work and read only 'log used'. SQL Server also reserves log for a possible rollback, so the need is about 14.6 GB, not 7.4 GB.
- Billing by status (charts 2.9, 3.2; BR-0261 B-2, B-3; extract). Two large errors nearly cancel, so the total looks plausible. Swapping the pages is the obvious fix and makes it worse.
- Turnarounds (usp\_CheckoutLine, chart 2.3, R-2, extract). The counter can check an item out while its old line is still OUT. Match by scan time.
- The move from 23:30 to 02:00 (charts' use of GETDATE, usp\_ARExport, job schedule WK\_RESET). 'Today' becomes the wrong day, and the Sunday reset now lands before Saturday's close. The second appears only if the job schedule is read against the charts.
- LATE status (chart 4.9 against 2.3, 2.10, 3.2, 4.2, 6.6, usp\_CounterOpenItems, usp\_WeekReset, filtered index). Most of the harm starts the next night, so the Thursday walk-through does not show it.
- Scans arriving mid-run (charts 1.2 and 0.9, ScanStaging after 02:00).
- O-2 all or nothing against O-3 no time-outs and O-4 availability by 03:15. All three cannot be met by one transaction. The answer is all or nothing for money and status only, kept short, with availability separate because it can always be rebuilt.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds that the charge trigger already updates balances, and that it only handles one row per insert statement. | Both halves. (1) trg\_Charge\_AI on the Charge table adds every inserted charge to Customer.OpenBalance, so box 5.4 adds the night's charges a second time. (2) The trigger reads a single row from 'inserted', and SQL Server fires a trigger once per statement, so it works for the row-at-a-time inserts in 3.7 and 4.6 but would post only one charge of the whole batch if those boxes became one multi-row INSERT. The redesign is consistent with this: either inserts stay row by row and 5.4 is dropped, or the trigger is rewritten to sum by customer before any multi-row insert (or an equally safe arrangement). |
| c2 | 9 | Explains what ROLLBACK really does here: the whole night is undone, then NC-07 carries on and marks scans processed. | States that the page-level BEGIN/COMMIT inside the outer BEGIN TRAN (0.2) are not independent: inner commits save nothing, and ROLLBACK in 7.2 undoes every page so far, not 'the failed page'. Then follows it through: the retry or next page runs without the earlier work, box 0.9 still marks every scan Y, and that night's returns are never posted. Bonus detail, not required: #Scan disappears on rollback; final COMMIT fails with error 3902. |
| c3 | 7 | Works out full-size run time and log need for NC-06 and concludes the job cannot finish as drawn. | Scales the prototype by 18 (3 sites, 180 days against 1 site, 30 days; 1,879,200 passes). Run time about 3 h 12 min for NC-06, about 3 h 14 min in all, so ends about 05:14, after the 03:15, 03:30 and 04:00 jobs. Log need counts used PLUS reserved: about 7.4 GB + 7.2 GB, roughly 14.6 GB (14,591 MB), against an 8,192 MB maximum on a 10 GB volume; log backups cannot free it while the transaction is open. Log full at about 56% of NC-06, around 03:50. |
| c4 | 9 | Finds that billing by current status errs in both directions; fixes it with times, not by swapping pages. | NC-02 sets returned lines to RET before NC-03 bills only OUT lines, so items scanned in at 10:00 or later on Thursday lose their last day; and items that left at 15:00 or later, or after midnight, are billed for Thursday when they should not be. The corrected chart decides billable from CheckedOutAt (before 15:00 on the business date) and the return scan time (none, or 10:00 or later on the business date), and box 2.9 stores the dock scan time rather than 'now'. Says or shows that moving NC-03 ahead of NC-02 is not a fix. |
| c5 | 6 | Finds that box 2.3 posts returns of turned-around items to the wrong order. | An item returned and sent out again before the close has two OUT lines; 'most recent checkout' closes the new order, whose item is on a truck, and leaves the old one open. Gives the Thursday count: 37 items (37 new lines wrongly closed, 31 old lines left open). Fix: match the latest line checked out at or before the scan time, and do not set the Asset row to IN/QC or clear its order line when a newer checkout exists. |
| c6 | 7 | Catches that 'today' after midnight is the wrong date, shows the effects, and introduces a business date. | At 02:00 GETDATE is the next day. Shows at least two effects: charges dated June 12 so the 03:30 AR export (which picks yesterday's date) misses that night's charges; three items billed as loss a day early (\$36,000); items due Thursday flagged late a day early (265 lines); month-end charges in the wrong month. v0.5 fixes a business date once at the start and uses it in NC-03, NC-04 and NC-05, while NC-06 still starts its 180 days from the actual calendar day the web feed reads. |
| c7 | 6 | Finds that the Sunday 00:15 weekly counter reset now runs before Saturday's close. | WK\_RESET (Sunday 00:15) was safe when the close ran at 23:30. With a 02:00 start it clears DaysBilledThisWk before Saturday is billed, so lines already at their weekly maximum are billed for Saturday, and Saturday is counted in the new week. Fix: run the reset after Saturday's close has finished (or count billed days from Charge by business week). |
| c8 | 8 | Traces what setting a line to LATE does to everything that looks for status OUT. | Names at least three of these, including one of the first two: late lines stop billing from the next night (NC-03 reads only OUT, against B-6); a late item's return finds no open line and goes to rejects (2.3); they never reach loss and damage at 14 days (4.2); same night, availability counts them as free (6.6); they vanish from the counter's open-items screen; WK\_RESET skips them; an order can be closed with late items still out (2.10). Fix: keep the line OUT and record lateness separately, or include LATE everywhere it matters, including existing procs and the filtered index. |
| c9 | 6 | Finds that scans taken while the job runs are marked processed without being posted. | Box 1.2 copies scans at 02:00, box 0.9 marks every N row at the end. Scans arriving in between are never posted. Gives the Thursday count for a run ending about 05:14: 87 scans (80 to 95 accepted, if tied to a stated end time). Fix: mark only the scans this run picked up, by ScanID or run number. |
| c10 | 7 | Thursday charge figures are right, as drawn and as they should be. | As drawn: 2,365 day charges, \$200,841.85, plus 6 loss charges, \$47,625.00; total \$248,466.85. Should be: 2,359 day charges, \$205,242.40, plus 3 loss charges, \$11,625.00; total \$216,867.40. Points out that the small net gap in day charges (\$4,400.55) hides about \$61,000 not billed (692 lines) and about \$56,600 billed wrongly (698 lines). Totals within 0.5% accepted. By-customer figures present and adding up to the totals. |
| c11 | 5 | Thursday holds and Friday pick tickets are right and listed by customer or order. | As drawn 32 customers on hold, should be 22. 22 customers held wrongly, blocking 16 Friday orders. 9 Accounting holds (insurance, bad check, legal) wrongly cleared by box 5.7, letting 5 orders print; 3 customers who should be held are missed, 1 order. Of 79 Friday pickups, 60 would get a ticket as drawn, 70 should. Within 2 on each count is accepted. |
| c12 | 8 | Resolves all-or-nothing against night working and the fixed job times, and tells Betty what gives. | Says O-2 read literally (one transaction over everything) cannot live with O-3 and O-4. Recommends: returns, charges, late/loss, holds and scan marking succeed or fail together in one short transaction, with the heavy work prepared beforehand; availability is outside it, rebuilt set-based in small commits (Sunday's job does this in about 21 min) or only for what changed. Notes that posting row by row in one transaction takes about 2 min 12 s and would time out counter charges after 30 s. Covers a safe rerun (run record or unique key on line, date, type) and stops or alerts later jobs if the close has not finished. Other designs earn full points if they meet or openly trade off the same rules. |
| c13 | 5 | Box-by-box workbook covers every database box, including what triggers write behind it, with row counts. | Every data box on NC-00 to NC-07 lists tables read and written, with Thursday-scale counts near: 1,451 scans copied; 9 unknown barcodes; 1,377 returns; 65 no-open-line rejects; 3,605 lines read for billing and 2,365 charged; 379 past-due lines; 182 customers; 1,879,200 calendar rows deleted and inserted. Shows OrderLineHist written by every OrderLine update (about 4,100 rows) and Customer updated by every Charge insert. Says what is blocked and for how long. |
| c14 | 6 | The v0.5 charts could be coded from without asking a question, and look like professional flowcharts. | Every changed page is redrawn as a real flowchart with v0.4-style box numbers. Every decision has labelled exits, every loop returns, connectors match between sheets, transaction start and end are explicit, and the error page says exactly what is undone and what runs next. Charts agree with the memo. No overlapping or cut-off text. |

Fatal mistakes:

- Tells Betty the charts can be built as drawn, or with cosmetic changes only.
- No revised charts are handed over, or they still hold the whole run, including the 1.9 million row availability rebuild, in one transaction.
- The revised design would still charge or add charges to customer balances twice on an ordinary night.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
