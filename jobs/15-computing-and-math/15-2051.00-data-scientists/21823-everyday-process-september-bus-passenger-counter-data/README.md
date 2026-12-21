# Process September bus passenger counter data

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › everyday assignment for O\*NET task 21823

> **O\*NET task:** Analyze, manipulate, or process large sets of data using statistical software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a month of stop-level bus passenger counts into expanded ridership, load and coverage tables for a transit agency, with the script that builds them. |
|:---|:---|
| Employer (invented) | Figueroa Transport Analytics, Los Angeles, CA |
| To hand over | Excel workbook (seven sheets) and the Python or R script that produced it |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Susan Salazar, Senior Transit Planner, Ballona Valley Transit  
> **To:** Dylan Elliott <dylan.elliott@figueroatransport.com>  
> **Cc:** Maria Zhou <maria.zhou@figueroatransport.com>  
> **Date:** Tuesday, October 6, 2026, 8:12 AM  
> **Subject:** September APC processing, due Tuesday October 13
>
> Dylan,
>
> The September 2026 passenger counter data is ready for processing. Please send me two things by noon on Tuesday, October 13:
>
> 1. The September ridership and load workbook (.xlsx), with the seven sheets set out in our processing standard, PL-014 rev. 3, Section 5.
> 2. The script that produced it (Python or R). It must run from the files as I have sent them and rebuild every figure in the workbook.
>
> Attached:
>
> - apc_stop_events_2026-09.zip: stop-level counts, about 175,000 rows
> - schedule_trips_2026-06-14.csv: the schedule in effect all month
> - stops_by_pattern.csv
> - service_calendar_2026-09.csv
> - missed_trips_2026-09.xlsx: the log from Operations Control
> - PL-014_APC_Processing_Standard_rev3.docx
>
> Follow PL-014 as written, including the order of the screening tests and the rounding. Averaging across whatever trips happened to be counted is not acceptable. Each scheduled trip counts once, as Section 4 says. Labor Day ran Sunday service and the calendar shows it that way.
>
> The Route Day and Max Load sheets go straight into the Operations Committee packet on October 15, so they need to print cleanly on letter paper, landscape, with full column headings and units. Jeffrey Ortiz in our scheduling group will load the Trips sheet into his run-cutting software. Keep that one to a single header row, one row per trip, with no merged cells and no totals.
>
> I will check that boardings agree across the sheets before I forward anything. Please make sure they do before you send it.
>
> Susan Salazar  
> Senior Transit Planner  
> Ballona Valley Transit

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PL-014\_APC\_Processing\_Standard\_rev3.docx](inputs/PL-014_APC_Processing_Standard_rev3.docx) · Word document, 39 KB
- [apc\_stop\_events\_2026-09.zip](inputs/apc_stop_events_2026-09.zip) · ZIP archive, 1.4 MB
- [missed\_trips\_2026-09.xlsx](inputs/missed_trips_2026-09.xlsx) · Excel workbook, 8 KB
- [schedule\_trips\_2026-06-14.csv](inputs/schedule_trips_2026-06-14.csv) · CSV table, 40 KB
- [service\_calendar\_2026-09.csv](inputs/service_calendar_2026-09.csv) · CSV table, 1 KB
- [stops\_by\_pattern.csv](inputs/stops_by_pattern.csv) · CSV table, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [apc\_monthly\_processing.py](output/apc_monthly_processing.py) · Python code, 28 KB
- [APC\_Ridership\_Load\_2026-09.xlsx](output/APC_Ridership_Load_2026-09.xlsx) · Excel workbook, 114 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Susan,
>
> Attached are the September workbook, with the seven PL-014 sheets, and the Python script that builds it from your files as sent. Boardings agree across Route Day, Period, Stops and Trips for every service type and route. I also recalculated every figure with separate code, and all of them matched.
>
> | | Weekday | Saturday | Sunday | Month |
> |---|---|---|---|---|
> | Boardings | 15,830 per day | 7,135 per day | 4,799 per day | 382,830 total |
> | Boardings per revenue hour | 32.1 | 24.9 | 23.2 | |
>
> - **Records:** Of 8,729 trip records, 8,031 are usable, which is 60.0% of trips operated. We rejected 59 as duplicates, 235 as incomplete, 137 with no count and 267 out of balance.
> - **Heaviest load:** Route 4 southbound in the weekday PM peak averages 32.0 passengers leaving Sepulveda & Washington, a load factor of 0.84. On 28.8% of usable records there, the load was above the 38 seats.
>
> **Two things to know before the packet goes out**
>
> 1. **Weekday block 1108 on Route 1 has no counts at all.** None of its 16 trips was counted in September, so all 16 are filled from other trips in the same period and direction, as Section 4b requires. They make up about 492 of Route 1's 4,705 weekday boardings (10%). Putting a counter-equipped bus on that block would fix this. Two Saturday trips are also filled: 120032 and 420045.
> 2. **Bus 4017 appears to have a failing exit counter.** From September 15 its offs run at about 60% of its ons, and 114 of its 135 records from then on failed the balance test. Another 13 passed, and I kept them because PL-014 has no rule for removing them. Leaving them out would change average daily boardings by less than 0.2% on any route, and no maximum load point would move. The bus should be checked before more October data is lost.
>
> **Layout**
>
> - **Printing:** Route Day prints on one letter landscape page and Max Load on two. I checked the pages in LibreOffice, not Excel, so please look at the print preview first.
> - **Route names:** I added a route name column to every sheet except Stops and Trips.
> - **Rounding:** Cells hold full precision, so displayed rows can differ from totals by 1.
> - **For Jeffrey:** On Trips, scheduled start is text, as in the schedule file, because times run past 24:00. Service types use the WKD, SAT and SUN codes.
>
> To rerun it: `python apc_monthly_processing.py <input folder> <output file>`. It needs pandas and openpyxl, and it stops with a message if boardings do not agree.
>
> Files are in output/:
> - APC_Ridership_Load_2026-09.xlsx
> - apc_monthly_processing.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script runs on the files as sent and rebuilds every figure. A separate recalculation of ridership matched, boardings agree across sheets, the committee pages print cleanly, and the Trips sheet is ready to load.
- **Nothing** (counts). The script runs on the files as sent and rebuilds every figure. A separate recalculation of the main ridership numbers matched, boardings agree across sheets, and the two committee tables print cleanly on landscape letter paper.
- **Nothing**. The script runs on the files as sent and rebuilds every figure. It follows the agency's written method, boardings agree across sheets, the committee pages print cleanly, and the Trips sheet is ready to load.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook follows the agency's processing standard. Its script rebuilds every figure from the files as sent, boardings agree across the sheets, and the committee pages print cleanly. A separate recalculation matched, and nothing was found wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The script follows the standard exactly, rebuilds every figure from the files as sent, and proves boardings agree across the sheets. | The script runs on the files as sent, follows the processing standard step by step, and rebuilds every workbook figure with boardings agreeing across sheets. | The script runs from the files as sent, follows the standard exactly, and rebuilds every figure with boardings agreeing across all sheets. |
| What holds it back | Bus 4017's faulty counter and the fully uncounted Route 1 block appear only in the script's run log, not in the workbook or a note. | The suspect counters on bus 4017 and the wholly uncounted weekday block appear only in the script's run log, not where Susan would see them. | Useful findings, such as bus 4017's faulty counter and an entire uncounted weekday block, appear only in the script's console output, not for Susan. |
| Why this grade | I reran the script and it reproduced every cell. The counting rules are followed in order, totals match across sheets, and committee pages print cleanly. Most professionals would slip on at least one rule or layout detail. | Rerunning the script reproduced every cell. The rules were applied in the required order, boardings match across sheets, and committee pages print cleanly. Most professionals would slip on a rule or on print layout; only a short warning note is missing. | Rerunning the script reproduced the workbook exactly, and a separate recalculation matched boardings. All seven sheets follow the standard, and the committee pages print cleanly. Most professionals would slip somewhere in these detailed rules. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script runs on the original files and rebuilds every figure in the workbook. It follows the agency's rules, boardings agree across sheets, the committee pages print cleanly, and the message flags the data problems.
- **Nothing** (counts). The script runs on the original files and rebuilds every figure. It follows the agency's standard, boardings agree across sheets, the committee pages print cleanly, and the message flags the counter problems that matter.
- **Nothing**. The script runs from the original files and rebuilds every figure. It follows the agency's written standard, boardings agree across sheets, the committee pages print cleanly, and the message flags the real data problems.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook follows the agency's standard, its boardings agree across sheets, and the script rebuilds every figure from the original files. The committee pages print cleanly, and the message rightly flags an uncounted group of trips and a failing bus counter. No mistakes found.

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
| What it does best | It follows the agency's processing standard exactly, and the script rebuilds every figure in the workbook from the files as sent. | It follows the processing standard exactly, and the script rebuilds every figure in the workbook from the files as sent. | The script rebuilds every workbook figure from the files as sent, following the processing standard exactly, with boardings agreeing across sheets. |
| What holds it back | The filled trips and the failing counter on bus 4017 are explained only in the message, and print layout was not checked in Excel. | Print layout was checked only in LibreOffice, so Susan must still preview the two committee sheets in Excel. | Print layout was checked only in LibreOffice, and the failing counter and uncounted block are explained in the message but not the workbook. |
| Why this grade | The script ran first time and reproduced the workbook exactly. Boardings agree across sheets and the committee pages print cleanly. It also spotted an uncounted bus block and a faulty counter, which many professionals would miss. | I reran the script and it reproduced the workbook exactly. Boardings agree across sheets, the committee pages print cleanly, and the message flags an uncounted bus block and a failing counter that many would miss. | I reran the script and got an identical workbook, and my own check matched the main totals. Sheets print cleanly, and the message flags a failing bus counter and an uncounted block most analysts would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote separate code from PL-014 (screening, balancing, fill, expansion) and compared every figure on all seven sheets: no differences above 1e-6.
- Ran the script on the files as sent, both with arguments and from the input folder: it finished without error, and the rebuilt workbook matches the submitted one in every cell value and number format.
- Screening counts confirmed: 8,729 received, 59 duplicate, 235 incomplete, 137 no count, 267 out of balance, 8,031 usable, 60.0% of 13,383 trips operated.
- Calendar and missed trips confirmed: Labor Day counted as Sunday (21/4/5 days), all 73 missed trips deducted, monthly boardings 382,830.
- Boardings agree: Period to Route Day, Stops to weekday Route Day, and Trips to Route Day.
- Max Load: all 50 rows confirmed for load point, load, factor, usable records and share above seats, including records with loads of exactly 38.
- Message claim on block 1108 confirmed: 16 trips, no records at all, about 492 of 4,705 boardings. Saturday trips 120032 and 420045 are also filled.
- Message claim on bus 4017 confirmed: from September 15, 114 of 135 non-duplicate records failed balance and 13 passed. Leaving those out moves no route by more than 0.19% and moves no maximum load point.
- Printed to PDF in LibreOffice: letter landscape, Route Day on one page, Max Load on two, with full headings and units and nothing cut off.
- Trips sheet: one header row, 1,072 trip rows, no merged cells and no totals.

Inspector 2:

- Ran the submitted script on inputs/ as sent: it completes and rebuilds every cell of the submitted workbook (no differences)
- Wrote separate code from PL-014 and compared all seven sheets, including all 1,072 Trips rows and 50 Max Load rows: 0 differences
- Screening counts reproduced: 8,729 received, 59 duplicate, 235 incomplete, 137 no count, 267 out of balance, 8,031 usable
- Calendar and missed trips: 21/4/5 service days with Labor Day as Sunday, and all 73 logged missed trips deducted correctly from days, boardings, miles and hours
- Boardings agree between Route Day, Period, Stops (weekday) and Trips for every route and service type
- Filled trips confirmed: all 16 of weekday block 1108 (492 of 4,705 Route 1 boardings), plus 120032 and 420045
- Bus 4017 claims confirmed: from Sept 15, 114 of 135 non-duplicate records out of balance and 13 passed; dropping the 13 changes any route by under 0.19% and moves no maximum load point
- Message headline figures match the workbook, including Route 4 SB PM peak at 32.0 load, 0.84 load factor and 28.8% over seats
- Page images and PDF conversion: Route Day prints on 1 letter landscape page and Max Load on 2, with full headings and units and nothing cut off
- Trips sheet: one header row, one row per trip, no merged cells, totals or blanks, and it loads cleanly
- Sheet order, columns, number formats and blank periods match PL-014 Sections 5 and 6

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Screening: 8,729 trip records received; 59 duplicate, 235 incomplete, 137 with zero total ons or offs, 267 out of balance; 8,031 usable. These come from applying PL-014 Section 2 in order.
   - The work **agrees**
2. Coverage: usable records are 60.0% of the 13,383 trips operated (13,456 scheduled less 73 in the missed trips log; weekday 21 days, Saturday 4, Sunday 5 including Labor Day).
   - The work **agrees**
3. Filled trips: 18 scheduled trips have no usable record: 16 weekday Route 1 trips (all of block 1108) and Saturday trips 120032 and 420045. They take the route/direction/service type/period mean.
   - The work **agrees**
4. Average daily boardings, system: weekday 15,830; Saturday 7,135; Sunday 4,799 (sum of trip averages over all scheduled trips, after balancing).
   - The work **agrees**
5. Weekday average daily boardings by route: Route 1 4,705; Route 2 1,903; Route 3 598; Route 4 6,841; Route 5 1,784. Boardings per revenue hour: 37.0, 29.6, 15.9, 35.3, 25.2 (system 32.1).
   - The work **agrees**
6. Month totals: 382,830 boardings, 1,388,652 passenger miles, 12,477.3 revenue hours (trip averages times days operated). Route 4 weekday is 143,053 boardings.
   - The work **agrees**
7. Highest weekday average load: Route 4 SB PM Peak at Sepulveda & Washington (stop 2435), 32.0 passengers against 38 seats, load factor 0.84, with 86 of 299 usable records (28.8%) over the seats.
   - The work **agrees**
8. Route 4 NB AM Peak maximum load point is Sepulveda & Venice (stop 2413): average load 25.2, load factor 0.66, 34 of 242 usable records (14.0%) over the seats.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
