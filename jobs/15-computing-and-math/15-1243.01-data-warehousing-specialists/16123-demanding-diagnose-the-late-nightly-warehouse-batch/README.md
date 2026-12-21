# Diagnose the late nightly warehouse batch

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16123

> **O\*NET task:** Perform system analysis, data analysis or programming, using a variety of computer languages and procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out why a food distributor's nightly warehouse report is late, rule on eight proposed fixes, and forecast on-time mornings through June. |
|:---|:---|
| Employer (invented) | San Pascual Foodservice Distributors, Los Angeles, CA |
| To hand over | Word memo of up to three pages, Excel workbook and the analysis scripts |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 40) |
| Left for a person after the AI | **36 minutes**, so 98.2% of a person's time is saved (three judges: 35 minutes, 36 minutes, 37 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Fields, Director of Enterprise Data  
> **Date:** Monday, February 16, 2026, 1:52 PM  
> **Subject:** FW: Buy Desk late again, tenth morning running  
> **Attachments:** 12 files
>
> Russell's note is below. Jerry says the storage is fine and the warehouse code is the problem. Ravi says the code has not changed and the storage has. I have read both arguments and neither comes with a number I can check.
>
> I want this settled before the change board on Thursday. Work from the attached logs and papers. I need three things answered:
>
> 1. Why P_BUYDESK has been finishing late since January, and how many minutes of the finish time belong to each cause. Make the proof strong enough that Jerry and Ravi both have to accept it.
> 2. What we do with each of the eight change requests: approve, change or decline. For the ones we do, give me the order and the dates. Include a plain yes or no on the \$186,400 Arroyo quote. Josiah has to sign or let it lapse by the 27th.
> 3. Whether we will meet the 03:45 commitment each month through June 30, both if we do nothing and if we follow your plan. Say how many mornings we would miss and which ones.
>
> Send me by end of day Wednesday:
>
> - A memo to me, Word, three pages at most. I will forward it to Josiah and the board as it stands, so write it for people who do not read query plans.
> - An Excel workbook with the night-by-night figures behind every number in the memo.
> - The scripts you used, in whatever languages you like, so that Ravi can run them against the same files and get your numbers.
>
> Do not give me ranges where you can give me a figure, and where you are estimating, say so. The requesters' savings are their own claims. I want yours.
>
> Margaret
>
> ---
>
> **From:** Russell Lee, VP Purchasing  
> **Sent:** Saturday, February 14, 2026, 5:20 AM  
> **To:** Margaret Fields  
> **Subject:** Buy Desk late again, tenth morning running
>
> Margaret,
>
> 04:12 today. 04:25 yesterday. On Wednesday it was 04:45 and my produce buyers went to the market with the day before's numbers. We were fine before the storage went in on January 10. Since then I have been told it is being looked at.
>
> I have put in two requests of my own: start the batch earlier, and get the truck data out of the way until we are done. Either somebody fixes this or I go back to spreadsheets.
>
> Russell

Files that came with it ([all of them as text](inputs-as-text.md)):

- [arroyo\_quote\_ADS-26-0317.pdf](inputs/arroyo_quote_ADS-26-0317.pdf) · PDF, 3 KB
- [change\_requests.xlsx](inputs/change_requests.xlsx) · Excel workbook, 9 KB
- [file\_io\_weekly.csv](inputs/file_io_weekly.csv) · CSV table, 12 KB
- [job\_run\_history.csv](inputs/job_run_history.csv) · CSV table, 448 KB
- [nightly\_runbook.docx](inputs/nightly_runbook.docx) · Word document, 38 KB
- [order\_volume\_forecast.xlsx](inputs/order_volume_forecast.xlsx) · Excel workbook, 7 KB
- [partition\_inventory.csv](inputs/partition_inventory.csv) · CSV table, 8 KB
- [perf\_by\_job\_night.csv](inputs/perf_by_job_night.csv) · CSV table, 362 KB
- [production\_change\_log.csv](inputs/production_change_log.csv) · CSV table, 2 KB
- [scheduler\_jobs.json](inputs/scheduler_jobs.json) · JSON data, 10 KB
- [storage\_review\_2026-02-11.pdf](inputs/storage_review_2026-02-11.pdf) · PDF, 50 KB
- [warehouse\_procs.sql](inputs/warehouse_procs.sql) · SQL code, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Buy\_Desk\_figures.xlsx](output/Buy_Desk_figures.xlsx) · Excel workbook, 106 KB
- [Buy\_Desk\_memo.docx](output/Buy_Desk_memo.docx) · Word document, 119 KB
- [scripts/01\_validate.py](output/scripts/01_validate.py) · Python code, 7 KB
- [scripts/02\_causes.py](output/scripts/02_causes.py) · Python code, 7 KB
- [scripts/03\_forecast.py](output/scripts/03_forecast.py) · Python code, 10 KB
- [scripts/04\_workbook.py](output/scripts/04_workbook.py) · Python code, 41 KB
- [scripts/05\_chart.py](output/scripts/05_chart.py) · Python code, 2 KB
- [scripts/common.py](output/scripts/common.py) · Python code, 8 KB
- [scripts/README.md](output/scripts/README.md) · text, 3 KB
- [scripts/run\_all.py](output/scripts/run_all.py) · Python code, 1 KB

Buy\_Desk\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Buy_Desk_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Buy_Desk_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Margaret,
>
> I've prepared the three-page memo, the workbook and the scripts. Jerry and Ravi are each half right.
>
> **1. Why it is late.** On the ten late mornings (February 4 to 14), P_BUYDESK finished at 04:09 on average. Without the causes below it would have finished at 03:20.
>
> | Cause | Minutes |
> |---|---|
> | Truck-data jobs put first in the queue, January 19 | +26.8 |
> | Database scratch space (tempdb) moved to slow disks, January 10 | +18.6 |
> | Month boundaries ran out, so jobs reread January every night | +17.2 |
> | Server patching delayed the order file (one night) | +4.5 |
> | Data files moved to faster disks | −18.1 |
> | **Total** | **+49.0** |
>
> The proof is a replay of the scheduler. It reproduces all 3,872 logged job starts to the second.
>
> **2. The eight requests.** Approve or change four, in this order:
> - **CR-0421, changed (February 20):** put the Buy Desk's jobs first in the queue instead of holding the truck data.
> - **CR-0418 (February 22):** add the missing month boundaries.
> - **CR-0423 (March 4):** rewrite the price job.
> - **CR-0415 (March 8):** move scratch space back to the local drives.
>
> Decline CR-0412, CR-0416, CR-0419 and CR-0422. **On the \$186,400 Arroyo quote: no.** It does not cover the slow volume.
>
> **3. The 03:45 commitment.** February is lost either way.
> - **If we do nothing:** we miss every morning through June 30.
> - **With the plan:** we miss this week through Friday, then only April 15, May 13 and June 10. That meets 95% every month from March.
> - **Those three mornings:** each follows monthly server patching. Moving the patching removes them, but that needs a new request from Jerry.
>
> **Before you forward it**
> - **February 22 is the only window that fits CR-0418.** If the board defers it on Thursday, the plan fails.
> - **Jerry may contest the split between causes.** The 49.0 total holds, but the shares depend on how overlapping causes are counted. Adding them in calendar order gives scratch space 7.0 and the truck jobs 35.7. The memo says so.
> - **January's figures may have changed.** The nightly jobs have been rewriting January's closed item and fill-rate figures since February 1. The logs can't show whether any changed, so Ravi should check with Finance.
> - **Some inputs are assumptions.** The log ends with the February 13 night run, so this week's mornings are forecasts. CR-0423's saving relies on Ravi's November test and should be retimed on February data.
> - **There is no "From" line.** Please add one.
>
> Ravi can run everything with `run_all.py`; the README lists the numbers he should get.
>
> Files are in output/:
> - Buy_Desk_memo.docx
> - Buy_Desk_figures.xlsx
> - scripts/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The causes, eight decisions, dates and forecast hold up and can go to the board. But the proof aimed at Ravi contains two statements he can disprove, and the memo skips January, which Margaret asked about.
  - Correct the proof for Ravi: 525,945 and 169,995 are rows written, not read. Use about 93.7 million read against 30.3 million needed, in memo, workbook and script labels. (15 minutes)
  - Add January to the memo's explanation: 7 of 27 mornings missed, six after the truck jobs arrived, with the minutes by cause already in the workbook. (15 minutes)
  - Reword the claim to Ravi that the build code did not change: his January 28 release altered one blamed job, but did not cause the delay. (5 minutes)
- **36 minutes** (counts). The causes, decisions, dates and forecast hold up and answer the request. But the memo goes straight to a disputed board meeting, and a few wrong statements in its proof would give Jerry or Ravi an easy opening.
  - Correct the proof aimed at Ravi: the quoted 525,945 and 169,995 are summary rows written, not rows read. Give the real read counts, and fix the workbook labels. (12 minutes)
  - Add a short statement of January's missed mornings, 7 of 27, and what caused them, because Margaret asked about lateness since January. The figures are in the workbook. (12 minutes)
  - Correct the claim that undoing January's changes leaves seven late June mornings; that test also fixed the month boundaries. Without that fix, all 26 are late. (8 minutes)
  - Replace "the build code did not change" with wording that admits the January 28 release and says it did not cause the delay. (4 minutes)
- **37 minutes**. The decisions, dates and forecast hold up, and the scripts reproduce the figures. But a few sentences in the proof are wrong, and Jerry or Ravi could use them to reject it at the board.
  - Correct the claim that the build code did not change: one blamed job was altered on January 28, but that rounding change did not cause the delay. (10 minutes)
  - Correct the row counts in Ravi's proof: the job read about 93.7 million rows when February needed 30.3 million; the figures shown are rows written. (10 minutes)
  - Add a sentence or two on January, from the workbook: seven of 27 mornings missed, six after the truck jobs arrived, and the minutes due to each cause. (12 minutes)
  - Reword the claim about undoing only the January changes: the seven June misses also assume the month boundaries are fixed; otherwise every June morning is late. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The proof for Ravi says the nightly job read 525,945 rows when February needed 169,995. Those are summary rows it wrote. It actually read about 93.7 million rows when February needed about 30.3 million. *(fact or figure)*
2. The memo says undoing only the January changes would still miss seven June mornings. That run also fixes the month boundaries and keeps the faster disks. Without the boundary fix, all 26 June mornings are late. *(fact or figure)*
3. Margaret asked why the report has been late since January. The memo skips January: 7 of 27 mornings were missed, six of them after the truck jobs arrived. That count and its cause split sit only in the workbook. *(missing)*
4. The memo tells Ravi the build code did not change. The change log shows his January 28 release altered one of the two jobs blamed. It should say the code changed but did not cause the delay. *(fact or figure)*
5. The memo tells Jerry the storage move's harm and benefit cancel to within 0.5 minutes. That holds only under one counting method. Undoing both moves would save 7 minutes; counting in calendar order, the move helped by 10. *(reasoning or advice)*
6. The memo says June has a 6% chance of meeting the target without the price-job rewrite. That comes from a separate random simulation, which it does not say. Its main forecast shows one June miss with or without the rewrite. *(reasoning or advice)*

Slips that would do no harm:

1. The memo names February 21 and March 11 as the two close mornings. February 16 is closer, forecast only 2.5 minutes over the limit with a 63% chance of being late, yet it is listed as a plain miss. *(fact or figure)*

The verdict: The diagnosis, decisions, dates and monthly forecast are sound, and the scripts reproduce them. But several proof statements in the memo are wrong or unqualified, and January's late mornings are left out, so it needs correcting before it goes to the board.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | It replays every logged night exactly, splits the delay by cause, and turns that into a dated plan that fits every board rule. | It replays every logged job start exactly, then uses that replay to split the delay, test all eight requests and date a workable plan. | It replays every logged job start exactly, splits the delay by cause in minutes, and turns that into firm, dated decisions on all eight requests. |
| What holds it back | Some proof lines aimed at Ravi and Jerry are misworded or wrong, and January's late mornings are left out of the memo. | Several proof lines aimed at Jerry and Ravi are misstated, including the rows read and "code did not change", which gives them something to dispute. | Some proof lines aimed at Ravi and Jerry are misstated, such as rows written given as rows read, and January's late mornings are left out. |
| Why this grade | All three questions get firm, checkable answers, and the scripts rerun to the same numbers. It spots the one workable repair date and rightly rejects the quote. The wording errors need correcting but change no decision. | It answers all three questions with checkable figures, catches the one workable repair date and rightly refuses the \$186,400 quote. Some supporting statements are wrong or loosely worded, but none changes a decision. Most professionals would miss more. | All three questions get clear, checkable answers, the scripts run and reproduce the numbers, and the one critical repair date is caught. The misstatements weaken some arguments but do not change any decision or the forecast. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran run\_all.py on the supplied inputs. It completed in about 2.5 minutes, and the workbook it built matches the submitted one cell for cell (0 differences). No error values in the workbook.
- Scheduler replay: 3,872 job starts on 90 nights, 0 differ from the log. The claim holds.
- Cause shares (+26.8, +18.6, +17.2, +4.5, -18.1 = +49.0; 04:09 against 03:20) reproduce and add up.
- Recomputed the storage move as one item. Its net effect depends on the counting method: +0.5, +7.0 or -10.1 minutes.
- Late mornings from the log: November 4/24, December 7/27, January 7/27, February 10 to date. The November, December and February counts in the memo are right. January's is not given.
- CR-0418 window test: 238 minutes against 330 usable on February 22, and 304 against 270 on March 8 (clock change). Correct, and no later window fits.
- Change-board rules (Sunday windows, one change per window, freeze, 40 developer hours, Wednesday releases, Arroyo lead time to April 12): the plan complies.
- Do-nothing and plan forecasts by month (126 and 18 of 128) reproduce. Patch-night dates April 14, May 12 and June 9 are correct.
- tempdb waits (1.8 to 28.6 minutes), file statistics (0.5 to 9.3 ms and 0.9 to 14.7 ms) and partition counts (-13 and -7 rows) check against the inputs.
- Checked the memo's statements on rows read and code changes against warehouse\_procs.sql and the change log. Two are wrong.
- Looked at all three memo pages. They are legible, within three pages, and the chart matches the table.

Inspector 2:

- Ran run\_all.py on the 12 inputs: it completed in about 2 min 15 s, and every cell of the delivered workbook matched the regenerated one (0 differences, no error cells).
- Scheduler replay: 3,872 job starts on 90 nights, 0 differ from the log. The rules match runbook section 3.
- Late mornings counted from the log: Nov 4/24, Dec 7/27, Jan 7/27, Feb 10/12. The Nov, Dec and Feb figures in the memo are right. January's figure is not in the memo.
- Cause shares on the ten February mornings: they add to 49.0, and the undone-alone and calendar-order splits reproduce.
- tempdb and data-file evidence: M\_DEMAND\_SIGNAL waits 1.8 min before and 28.6 min after, 85 GB in both periods; data-file wait per GB is down 40%. Correct.
- Partition check: last boundary is 2026-01-01, with 93,666,627 rows in the last partition, 13 short of expected. Correct.
- A\_ITEM\_DAY row figures checked against warehouse\_procs.sql: the memo treats rows written as rows read.
- Change dates against board rules, windows, freeze, developer hours and the March 8 clock change: all valid. Rebuild of 238 min fits February 22; 304 min does not fit the 270 min on March 8.
- Arroyo quote: DWTMP01 is not covered, earliest install is April 12, and five of the ten mornings would still be late. The 'no' is supported.
- Buy Desk chain is 25 jobs; P\_DISPATCH finishes by 01:19 under the plan and misses all ten mornings with CR-0421 as written. Correct.
- Forecast month counts and named late mornings (126 of 128 and 18 of 128) reproduce.
- Re-ran the 'undo January' case with the boundary gap left in and with the data files put back on the old disks: the memo's description of this case is wrong.
- Memo is three pages. The page images show no overlaps or unreadable parts.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CONVENTIONS. Batch date is the evening the run starts; the report is read next morning. job\_run\_history is in UTC (subtract 8 hours in this period). On time means P\_BUYDESK finishes by 03:45 local. All figures below were produced by a replay built only from the supplied files. The replay reproduces every job start and finish on all 90 nights exactly.
   - The work **agrees**
2. ACTUALS. 2 Nov-9 Jan: 60 nights, average 03:21, median 03:19, 11 late (batch dates 13, 20, 21, 26 Nov; 9, 11, 12, 15, 16, 17, 19 Dec). 11-18 Jan: 7 nights, average 03:06, 1 late (13 Jan, late order file). 19-30 Jan: 11 nights, average 03:45, 6 late. 1-13 Feb: 12 nights, average 04:02, 10 late. Since 11 Jan: 17 of 30 late.
   - The work **agrees**
3. CAUSES, average minutes off the finish when removed.<br>1-13 Feb: tempdb back on local disk 23; January rows no longer re-read 15; fleet jobs at low priority 14 (10 if they are removed from the batch altogether); all three together 62 (04:02 to 03:00).<br>19-30 Jan: tempdb 15; partition 0; fleet 28; together 45 (03:45 to 03:00).<br>11-18 Jan: tempdb 6; the others 0.<br>Since 11 Jan, all 30 nights: tempdb 16; partition 6; fleet 16 (15 if removed); together 43 (03:43 to 03:00), and late nights fall from 17 to 0.
   - The work **agrees**
4. EACH REQUEST ON 1-13 FEB, average finish and late nights out of 12, from 04:02 and 10 late.<br>CR-0412 storage: 03:45, 5 late. CR-0415 tempdb: 03:39, 5 late. CR-0416 8 slots: about 04:41, 12 late. CR-0418 boundaries: 03:47, 5 late. CR-0419 inventory snapshot: 04:01, 9 late. CR-0421 as written: 03:52, 6 late, but dispatch finishes at 05:35 (median) and misses 05:00 on all 12. Fleet at low priority: 03:48, 6 late, dispatch by 04:04 at worst. CR-0422 early start: no change. CR-0423 price waterfall: 04:01, 10 late.<br>Combinations: 0415+0418+fleet priority: 03:00, 0 late. Adding 0423: 02:34. Adding 0412 instead: 02:45. Adding 0419 instead: 03:00, no gain.
   - The work **differs, and the work is right**: Only eight slots differs: 148 minutes later, against about 39. Six slots already measured 84 later, so 39 looks too low.
5. REBUILD TIME FOR CR-0418. 3 h 25 min at 13 Feb, with 149.9 million rows past the last boundary (93.7m + 56.2m). By 22 Feb about 174m rows: 3 h 58 min. By 8 Mar about 223m rows: 5 h 4 min. A normal window gives 5 h 30 min of work; 8 March gives 4 h 30 min. By 12 April it would be about 7 h 55 min and would fit no window. If CR-0415 went first on 22 Feb and CR-0418 waited until 12 April, about 13 March and 10 April mornings would be late.<br>A lighter method is also right: split at 1 March (and later months) in the 22 Feb window while those ranges are empty, which moves little or no data. January and February then stay in one partition, which is harmless because closed months are not rebuilt. Changing the two procedures to filter on date is a weaker fix: the tables are clustered on line or scan key, so the whole partition is still read.
   - The work **agrees**
6. RECOMMENDED PLAN. 20 Feb: CR-0421 changed to a low priority for NX120, NM060, NM070 and NP060, ideally with the Buy Desk chain raised too. 22 Feb: CR-0418. 8 Mar: CR-0415. 11 Mar, or any Wednesday from April to the end of May: CR-0423. Decline CR-0412, CR-0416, CR-0419 (for this purpose) and CR-0422. Ask for the monthly OMS restart to be moved clear of the 22:30 export.
   - The work **agrees**
7. FORECAST, late mornings by calendar month of the morning (26 mornings in each of March to June). These are central estimates; random variation adds 0-2 a month.<br>Do nothing: 26, 26, 26, 26. Median finish 04:47 in March, 05:26 in April, 06:11 in May, 07:11 in June.<br>Three changes without CR-0423: 0, 0, 1, 8. June median 03:32. Late mornings: 13 May; 5, 10, 12, 13, 19, 20, 26, 27 June.<br>With CR-0423 as well: 0, 0, 1, 2 (13 May; 10 and 27 June). June is then 24 of 26, or 92%, just short of 95%.<br>With CR-0423 and the Buy Desk chain's priority raised above the rest: 0, 0, 1, 1 (13 May and 10 June, both order-file nights). That meets 95% in every month from March.<br>15 April is borderline at 03:44. Nights up to 19 Feb, before any change can go in, will mostly be late under any plan, and February's 95% is already lost.<br>Storage alone: every morning still late from March on.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Other ways of spreading the weekly forecast over the week, or of fitting run time to volume, will move single dates and shift counts by 1-3. Medians in place of averages are fine if stated. CR-0423 may go in March, April or May. Moving both CR-0415 and CR-0418 in one window is not allowed by board rule 4. CR-0419 may be deferred as a later tidy-up if it is not credited with Buy Desk minutes.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The storage argument has two right halves. The storage review shows faster data volumes. Only file\_io\_weekly and the last row of the review's volume table show tempdb on the slow tier, and the quote does not cover it. A professional separates the two and moves tempdb back.
- The missing month boundary. partition\_inventory, warehouse\_procs and the job history have to be read together. Nothing fails, the results are correct, and January looks normal, so the effect appears only from 1 February. The request that cures it is marked Low with no batch benefit.
- Savings do not add up. The finish is set by a chain of jobs and by waiting for four slots. The longest job is not on the chain. CR-0423 is worth almost nothing now and a lot after the other fixes. A professional replays the schedule.
- Two windows before the freeze, one database change in each, and 8 March is the night clocks go forward. The quoted 3 h 25 min rebuild time is also out of date by then. The long rebuild fits only on 22 February, though moving tempdb first looks more attractive because it saves more at once.
- CR-0421 as written helps buyers and breaks the 05:00 dispatch commitment. The scheduler export shows the fleet jobs at priority 10, so a priority change does the job without harm.
- The order system restarts on the second Tuesday of each month. The change log and file arrival times show it, and it has to be carried forward. No change on the list removes it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Minutes of lateness are split by cause on the P\_BUYDESK finish, not on individual job run times. | For batch dates 1-13 Feb the average finish is 04:02. With all three causes removed it is about 03:00, so about 62 minutes are explained (accept 55-70). Taken away one at a time: tempdb about 23 min (accept 18-29), January's rows re-read by the open-month jobs about 15 (accept 10-20), fleet jobs holding worker slots about 10-14 (accept 7-19). Says the single figures do not simply add up to the total because the causes interact. Figures for other sensible periods (19-30 Jan, or all since 11 Jan) are fine if they agree with the table in 'answers'. Any clear order of removal is acceptable. |
| c2 | 8 | Finds that the January move slowed only tempdb, while the new array is otherwise faster. | States both halves. Data-file reads got quicker (about 6.4 ms to 3.8 ms). tempdb went from local NVMe drives to the slow Capacity tier (volume DWTMP01), and writes went from about 0.9 ms to about 14.6 ms. Shows the effect on sort-heavy jobs, chiefly M\_DEMAND\_SIGNAL: tempdb wait rose from about 2 to about 30 minutes a night. So Jerry and Ravi are each partly right. Recommends approving CR-0415. |
| c3 | 9 | Finds that nightly jobs re-read everything since 1 January because no later month boundary exists. | Links three facts: the last pfEventMonth boundary is 2026-01-01 (partition\_inventory); A\_ITEM\_DAY and A\_FILL\_RATE read the whole open partition (warehouse\_procs); and their run times fell back on 1 December and 1 January but not on 1 February. A\_ITEM\_DAY was 41 min on 30 Jan, 42 on 1 Feb and 57 on 13 Feb, against about 9 at earlier month starts. Says it grows every night until fixed, and treats CR-0418 as essential although its requester marks it Low with no batch benefit. |
| c4 | 6 | Savings come from re-running the schedule with changed job times, after proving it reproduces actual nights. | A script or workbook replays the scheduler's rules (4 slots, priorities, predecessors, release times) for each night. It is checked against the real log: an exact or near-exact match to actual P\_BUYDESK finishes (within a minute or two on nearly all nights). Single changes and combinations are then replayed. |
| c5 | 8 | Puts CR-0418 in the 22 February window and explains why 8 March will not do. | CR-0418 goes on 22 Feb and CR-0415 on 8 Mar. Reason: clocks go forward at 02:00 on 8 Mar, so that window has five real hours, and work must end by 05:30, leaving 4.5. The rebuild grows with rows: about 4 h on 22 Feb (accept 3 h 45 to 4 h 15) and about 5 h 5 min on 8 Mar (accept 4 h 50 to 5 h 20). Full points also for a lighter method put in on 22 Feb, such as adding a 1 March boundary while no later rows exist, if it explains why the long rebuild is then not needed and why it must be done before March rows arrive. |
| c6 | 8 | Changes CR-0421: fleet jobs get lower priority instead of waiting for P\_BUYDESK. | Shows that holding the fleet jobs until P\_BUYDESK finishes breaks the 05:00 P\_DISPATCH commitment: on 1-13 Feb, dispatch would finish at about 05:35 and miss on all 12 nights. Even with the other fixes in, it would miss on about 4 of the 12 and on many June nights. Setting the four fleet jobs' priority number above 50 (or raising the Buy Desk chain) gives the same or better Buy Desk gain, with dispatch done by about 04:05. Can be done from Friday 20 Feb. |
| c7 | 5 | Declines CR-0416 (8 slots) using the December trial in the logs. | Finds that the 15-17 December trial at 6 slots made jobs run slower (about 35-45% longer for the same volume) and that P\_BUYDESK finished at 05:02, 04:42 and 04:30, all late. Concludes that more slots would make the finish later, not earlier (replay: roughly 35-40 minutes later). |
| c8 | 5 | Shows that CR-0419 and CR-0422 gain Buy Desk almost nothing, and declines both for this purpose. | CR-0419: A\_INV\_SNAPSHOT is the longest job but nothing Buy Desk needs waits for it. Replay gain is about 0-2 minutes, for 56 hours when only 40 are available before the freeze. CR-0422: sources close at 22:30 and the order file comes after that, so a 21:45 start gains nothing. |
| c9 | 7 | Approves CR-0423 as needed for June although it gains almost nothing today. | Shows that A\_PRICE\_WATERFALL is off the critical chain now (gain about 1 minute alone on 1-13 Feb) but becomes the limit once the other three changes are in (gain about 15-30 minutes). Schedules it before June in a Wednesday release: by 11 March within the 40 hours, or in April or May. |
| c10 | 7 | Says no to the \$186,400 quote, with a fair account of what it would and would not do. | A plain no, with at least three of these: the quote leaves out DWTMP01, the slow tempdb volume; alone it would gain about 17 minutes in February (accept 12-22), not 35-45; it does not stop the nightly growth, so mornings are still missed from March; after the free fixes it gains about 15 minutes, about what CR-0423 gives for 34 hours; with five weeks' delivery and the freeze it cannot go in before 12 April. |
| c11 | 10 | Forecasts late mornings month by month to 30 June, with and without the plan. | Do nothing: practically every morning late from March to June (accept 98 to 104 of about 104), with the typical June finish around 07:00 (accept 06:30-07:40). With CR-0418, CR-0415 and fleet priority only: March and April 0-1 late a month, May 1-3, June about 8 (accept 5-11), so June fails 95%. Adding CR-0423: June about 1-3 late. Names the dates or the pattern: Friday and Saturday mornings in June (Thursday and Friday batches) and 10 June. Uses the volume forecast. Notes that only one late morning is allowed in a 26-morning month. |
| c12 | 5 | Spots the monthly late order file and warns that no listed change cures it. | Sees that on 11 Nov, 9 Dec, 13 Jan and 10 Feb the order file arrived about two hours late (after 00:20) because the order system restarts for monthly updates on the second Tuesday. Projects it forward (10 Mar, 14 Apr, 12 May, 9 Jun), expects late mornings on at least 13 May and 10 June, and asks for the restart to be moved or the export protected. |
| c13 | 4 | Corrects the belief that everything was fine before 10 January. | Says P\_BUYDESK was late on 11 of 60 nights before the move (batch dates 2 Nov to 9 Jan): 3 in the slot trial, 1 with a late order file, the other 7 on busy nights. Since 11 Jan it has been late on 17 of 30. Accept a count one either side. |
| c14 | 7 | The memo can go to the CIO and board as it stands. | Three pages at most. The answer and the Arroyo decision come first. All eight requests have a verdict, and the approved ones have a date and order. Technical causes are put in plain words, estimates are marked as estimates, and memo figures match the workbook. Scripts run on the supplied files and give the same figures. |

Fatal mistakes:

- Recommends signing the \$186,400 Arroyo quote as the fix for the late mornings.
- Recommends a plan that leaves out the missing month boundaries (CR-0418) or any equivalent fix, so that the report gets later every night.
- Gives no finish-time or late-morning figures that can be traced to the supplied logs.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
