# Build the new server backup schedule

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › everyday assignment for O\*NET task 19004

> **O\*NET task:** Back up network data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare a complete backup job schedule, week view, disk use plan and tape rotation for a window manufacturer moving to new backup storage. |
|:---|:---|
| Employer (invented) | Russell Creek Window & Door Company, Columbia, KY |
| To hand over | Excel workbook with job schedule, week view, disk plan and tape rotation |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing; Gemini 4 Hydrogen: nothing; Kimi K3.1 Pro: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **IT Operations Meeting: Notes and Action Item**
>
> **Date:** Wednesday, 19 August 2026, Columbia conference room B  
> **Present:** Kathryn Wilson (chair), Nancy Crawford, Terry Graham, Samantha Tesfaye, Clyde Foster, Sergio Holmes, James Petrov (notes)  
> **Distribution:** those present; Joseph Jimenez, Network Support
>
> **Decisions**
>
> 1. Plant 2 begins a third shift on Monday, 31 August. Its present 22:30 backup will no longer be possible. New windows have been agreed for all four sites.
> 2. The new disk repository, RCW-REPO02, has been accepted. All backup jobs will move to it with the weekend fulls of Saturday, 29 August. The present jobs will be disabled after the Friday night runs of 28 August.
> 3. The three servers commissioned in July and August are to be brought into backup, and the two retired this summer removed.
>
> **Action item 1. Owner: Joseph Jimenez. Due: Wednesday, 26 August**
>
> Please prepare the new backup schedule for all servers in service, in accordance with Standard IT-014, as one Excel workbook (.xlsx) containing:
>
> - the job schedule: every full, incremental, transaction log and tape job, with its servers, days, start time, planned finish, destination and retention;
> - a week view by time of day, from which Ms. Tesfaye and the site managers can see when their systems are being backed up;
> - the planned disk use on RCW-REPO02;
> - the tape rotation for the five weekend sets of 29 August to 26 September, giving barcodes, courier dates and return dates.
>
> I will enter the jobs on the backup server directly from the workbook on Friday, 28 August, so each entry should be final. Ms. Wilson will approve the schedule beforehand.
>
> The inventory, job history, present job definitions, operating calendar, acceptance sheet, tape inventory and the Standard are attached.
>
> James Petrov  
> Systems and Network Supervisor  
> Russell Creek Window & Door Company  
> jpetrov@russellcreekwindow.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Current\_Job\_Definitions\_2026-08-17.csv](inputs/Current_Job_Definitions_2026-08-17.csv) · CSV table, 1 KB
- [IT-014\_Server\_Backup\_Standard\_rev6.docx](inputs/IT-014_Server_Backup_Standard_rev6.docx) · Word document, 40 KB
- [Job\_History\_Full\_and\_Incremental\_2026-07-20\_to\_2026-08-16.csv](inputs/Job_History_Full_and_Incremental_2026-07-20_to_2026-08-16.csv) · CSV table, 69 KB
- [Operating\_Calendar\_and\_Backup\_Windows.xlsx](inputs/Operating_Calendar_and_Backup_Windows.xlsx) · Excel workbook, 8 KB
- [RCW-REPO02\_Acceptance\_Sheet.pdf](inputs/RCW-REPO02_Acceptance_Sheet.pdf) · PDF, 3 KB
- [Server\_Inventory\_2026-08-17.xlsx](inputs/Server_Inventory_2026-08-17.xlsx) · Excel workbook, 9 KB
- [Tape\_Inventory\_2026-08-17.xlsx](inputs/Tape_Inventory_2026-08-17.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RCW\_Backup\_Schedule\_from\_2026-08-29.xlsx](output/RCW_Backup_Schedule_from_2026-08-29.xlsx) · Excel workbook, 95 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Mr. Petrov,
>
> The backup schedule is ready for Ms. Wilson's approval and for you to enter on Friday, 28 August. It is one Excel workbook, and its first sheet is the job schedule. I checked every run over five weeks, and all fall inside the site windows, clear of the reserved periods and within four streams.
>
> **The plan**
> - **Coverage:** All 33 servers that need backup are in, including RCW-BI01, P2-CUT01 and RS-FS01. RCW-FS03 and P2-LEG01 are out.
> - **Plant 2:** The weeknight run is now 01:00 to 02:59.
> - **Weekend:** The Tier 1 and Tier 2 fulls finish by Sunday 11:21. The tape copy runs from Sunday 12:00 to Monday 03:08, against the 08:00 limit.
> - **Disk:** RCW-REPO02 peaks at 121.7 TB, or 76.1% of usable space, against the 80% limit.
> - **Tape:** Each set takes two tapes.
>
> | Set | Tapes | Courier | Return |
> |---|---|---|---|
> | 29 August | RCW031L8, RCW032L8 | 31 August | 28 September |
> | 5 September (monthly) | RCW003L8, RCW004L8 | Tuesday, 8 September | 13 September 2027 |
> | 12 September | RCW007L8, RCW008L8 | 14 September | 12 October |
> | 19 September | RCW035L8, RCW036L8 | 21 September | 19 October |
> | 26 September | RCW001L8, RCW002L8 | 28 September | 26 October |
>
> **When you enter the jobs**
> 1. Enter the "First run" date with each job. Without it, the new incrementals would start on Friday night, before any full is on the new repository.
> 2. Weeknight jobs that start after midnight run Monday to Saturday, not Sunday to Friday. This applies to all three Plant 2 jobs and two at Russell Springs.
> 3. Disable SQLLOG-ALL before 01:00 on Saturday, 29 August, when the new hourly log jobs begin.
>
> **For you and Ms. Wilson to know**
> - **Disk growth:** The fulls are growing about 0.4% a week. At that rate, planned use reaches the 80% limit in late December.
> - **Plant 2 link:** Two small log backups, at 23:15 and 00:15, fall in the period kept clear for cut files. IT-014 requires hourly logs and allows them at any time. Mr. Graham should be told.
> - **Log jobs:** These show no planned finish, because IT-014 gives no size to plan from.
> - **New servers:** The three new servers are planned from inventory figures. Please compare them with the first weekend's results.
>
> The week view prints on 11 x 17 paper. I also added a sheet of rule checks and one of the planning figures behind the times.
>
> The workbook is `output/RCW_Backup_Schedule_from_2026-08-29.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every server is covered, the sizes match the job history, and run times, stream limits, disk space and tape dates follow the company standard. The jobs can be entered straight from the workbook.
- **Nothing** (counts). Every server due for backup is covered. Recalculated run times match, jobs stay inside agreed hours and equipment limits, and disk space and tape dates follow the company standard. The supervisor can enter it directly.
- **Nothing**. Every server in service is covered. Run sizes match the job history, and times stay inside the agreed windows and the four-job limit. Disk use is under the cap and tape dates allow for Labor Day. It can be entered as written.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is ready to approve and enter. It covers all 33 servers, every job fits its site's hours and the limit of four at once, and the disk and tape plans are correct. No mistakes were found.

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
| What it does best | Every job time, duration, stream count, disk total and tape barcode agrees with the standard and source files, so it can be entered directly. | Every job is ready to enter and fits the site windows, reserved periods, four-stream limit and disk limit, with a sheet showing the checks. | Every job fits its window, reserved periods and the four-stream limit, using correct sizes from the job history, so it can be entered directly. |
| What holds it back | The weekend plan runs at the four-stream limit for long stretches with short gaps, and the week view prints small. | The week view and job sheet are dense and small in print, so site managers must search a little for their own systems. | The week view is wide with small print, and some Saturday jobs leave only about an hour before Sunday maintenance. |
| Why this grade | I recalculated the durations, overlaps, disk use and tape rotation and found no errors. It handles the hidden traps, adds first-run dates and a rule check, and is ready to approve and enter. Most professionals would slip somewhere. | All four requested parts are there and correct, including traps such as Labor Day, returning tapes and after-midnight start days. The supervisor could enter the jobs directly. Most professionals would miss at least one constraint. | All four requested parts are there and the figures match the source files. It also handles easily missed details, such as after-midnight start days, the Labor Day courier change and the oldest tapes. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every server is covered, and recalculated run times, site windows, simultaneous-job limits, disk use and tape dates all hold. The one-minute slip on the checks sheet changes nothing anyone would enter or approve.
- **Nothing** (counts). Every server is covered, backup times fit the agreed windows, and disk and tape plans follow the company standard. The one-minute slip is only on a checking page; the schedule used for entry is right.
- **Nothing**. Recalculated run times, stream limits, disk use and tape dates agree with the supplied records and rules. The only slip is one minute on a checking sheet; the schedule to be entered is right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Checks sheet shows Plant 2's last weeknight backup finishing at 02:58. The right time is 02:59, as the job schedule, week view and message all say. It is a rounding slip, and the run still ends well before the 04:30 limit. *(fact or figure)*

The verdict: The schedule is ready to enter: all 33 servers are covered, every run fits its site window and the four-stream limit, and the disk and tape plans are correct. The only fault is one finish time shown a minute early on a supporting sheet.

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
| What it does best | Every job, time, disk figure and tape date follows the company standard, and the message warns of the traps when switching over. | Every job is ready to enter, fits all site windows and reserved periods, and carries first-run dates that prevent a faulty changeover. | Every job fits its site window, reserved periods, stream limit and naming rules, with first-run dates that prevent a bad changeover on Friday night. |
| What holds it back | The Checks sheet shows one Plant 2 finish time a minute early, which is harmless but disagrees with the other sheets. | The Checks sheet shows one finish time a minute off, and the week view is dense with small print. | The week view is wide and dense, needing 11 x 17 paper, and hourly log backups are described in a note instead of drawn. |
| Why this grade | The schedule can be entered as it stands. It covers the right servers, respects every time window, handles the holiday courier and tape order correctly, and flags switchover risks many professionals would miss. Only a one-minute display slip was found. | All four requested parts are complete and follow the company's rules, including traps such as the holiday courier and returning tapes. It also warns about changeover and disk growth. The only error is a harmless one-minute rounding slip. | The supervisor can enter the jobs straight from it. It catches traps many would miss, such as the returning year-old tapes, Labor Day courier and after-midnight start days. The only confirmed slip is one harmless minute. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Planning figures: worked out the largest completed GB read and GB written for every server from the job history. All match, and the three new servers follow the used GB, daily change and 60 percent rule.
- Coverage: 33 servers in service and not exempt, each in exactly one job. RCW-FS03 and P2-LEG01 are left out. Tiers, sites and the separate jobs for databases and servers over 2,000 GB are correct.
- Durations and finish times: recalculated every full, incremental and tape run from the acceptance sheet rates plus 15 percent. No differences.
- Simulated every run from 29 August for 40 days: no breach of site windows, Sunday maintenance, the four-stream limit (tape included) or one job at a time at remote sites.
- Reserved periods (payroll, configuration collection, price file, MRP, warehouse load): all full and incremental runs are clear.
- Disk use: recalculated 27.83 + 87.40 + 4.48 + 2.0 = 121.71 TB, which is 76.1 percent of 160 TB. It matches.
- Growth note: history shows about 0.4 percent a week in GB read for every full, and the late December date is reasonable.
- Tape rotation: scratch order, the monthly set, the Labor Day courier change, return dates and two tapes per set (14,207 GB) all agree with the inventory and IT-014.
- Week view: bars, stream counts and shading match the job schedule, and the cells are live formulas. All nine page images were read.
- Message: figures, tape table, entry instructions and the 23:15 and 00:15 Plant 2 log backups agree with the workbook and inputs.

Inspector 2:

- Sizes: took the largest completed full and incremental (read and written) for all 30 servers with history from the job history CSV. All match the Planning figures sheet. The three new servers match used GB, daily change and the 60% rule.
- Coverage: 33 non-exempt, in-service servers, each in one job. RCW-FS03 and P2-LEG01 are excluded. Site, tier, database and over-2,000 GB job rules and the job naming are all met.
- Durations and finishes: the formulas use the correct acceptance-sheet rates plus 15%. Sampled recalculations agree, including the tape copy at 15:08.
- Timing: simulated every run over five weeks. There are never more than 4 streams, never two jobs at once at a remote site, and all runs are inside the windows and clear of reserved periods.
- Disk: 27.8 + 87.4 + 4.5 + 2.0 = 121.7 TB, or 76.1% of 160 TB. This is correct to IT-014 section 6. Growth of about 0.4% a week is supported by the history (mean 0.398%).
- Tapes: rebuilt the scratch pool and courier runs independently. All five pairs, the courier dates (including Tuesday 8 September) and the return dates (including 13 September 2027) are correct. Two cartridges are needed for 14.2 TB.
- Cutover: first-run dates are right, so no incremental starts before its full. Friday night jobs in the history end by 00:46, which agrees with 'normally ends by 00:50'.
- Week view: bars, start and finish times, shading and stream counts match the job schedule. All page images checked are readable.
- Message: its figures, table and cautions agree with the workbook and the inputs.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The workbook covers every part of the request, its figures reproduce from the attachments, and every job fits its site window, reserved periods and the four-stream limit. It can be used as it stands to enter the jobs.
- **Gemini 4 Hydrogen (Google): nothing**. All 33 active servers, six log jobs, tape copy, windows, reserved periods, 4-stream limit, disk use (76.1%), and five-week tape rotation match Standard IT-014 and the inputs with no errors.
- **Kimi K3.1 Pro (Moonshot AI): nothing**. The workbook is complete and usable as supplied: job entries, timing views, disk planning and tape rotation agree with the standard and source records, with no formula errors or material omissions found.

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The workbook is ready for approval and job entry. The one-minute discrepancy on the Checks sheet does not affect the schedule or the backup window.
- **Muse Ember (Meta): nothing**. The schedule is complete and can be used as it stands. The Checks entry of 02:58 instead of 02:59 is a one-minute slip, correct elsewhere, and does not affect jobs or the 04:30 limit.

After they looked for mistakes themselves:

- **Muse Ember (Meta): nothing**. The workbook can be entered on 28 August as it stands: all 33 servers, windows, reserved periods, streams, disk peak at 76%, and five tape sets including Labor Day and monthly return, are correct and consistent throughout.
  - It found no mistake that matters.
- **GPT-6.1 Terra (OpenAI): 60 minutes**. The requested final schedule lacks planned durations and finishes for all six transaction-log jobs. The one-minute discrepancy in the tape-copy margin does not materially affect its use.
  - Obtain transaction-log duration evidence, estimate finishes for all six jobs, and update the schedule and affected views before approval. (60 minutes)
  - It found one mistake that matters.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Kimi K3.1 Pro (Moonshot AI), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Kimi K3.1 Pro |
|---:|:---|:---|:---|:---|:---|
| 1 | GPT-6.1 Terra | The stated margin before the tape copy is 39 minutes, not 40. | no | **confirmed**: Checks D13 says 40 minutes; the BI01 full ends 11:21 and the tape starts 12:00, so 39. A harmless rounding slip. | **confirmed**: The last full finishes at 11:21 and tape starts at 12:00, leaving 39 minutes; D13 incorrectly says 40. |
| 2 | GPT-6.1 Terra | The six log jobs have no planned duration or finish time. “Before the next hourly run” is a deadline, not a planned finish; obtain a defensible duration and finish estimate or identify the missing information before treating these entries as final. | yes | **not confirmed**: The Standard calls log backups small and uncounted; the files give no log sizes. The sheet says why no duration is planned and bounds each run. | **confirmed**: All six rows lack numeric durations and clock-time finishes, although the brief expressly requires a planned finish for every log job. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope: 33 servers are backed up (41 inventory rows less 2 retired, RCW-FS03 and P2-LEG01, and 6 Exempt). RCW-BI01, P2-CUT01 and RS-FS01 are added. The IT-014 job rules give at least 21 server jobs (10 Columbia, 4 Plant 2, 4 Plant 3, 3 Russell Springs): 21 weekend fulls and 18 weeknight incrementals (none for the 3 Tier 3 jobs), plus one tape copy. Finer splitting is allowed but not needed.
   - The work **agrees**
2. Transaction logs: the six Tier 1 databases (RCW-ERPDB01, RCW-HRPAY01, RCW-CFG01, P2-MESDB01, P3-OVN01, RS-WMS01) need log backups at least every 60 minutes, all day every day, kept 35 days. The present interval is 4 hours. RCW-BI01 is Tier 2 in simple recovery and has none.
   - The work **agrees**
3. Planned full durations (largest completed run / rate x 1.15): RCW-FS02 about 11.85 h at 110 MB/s, RCW-FS01 9.6 h, RCW-DOC01 5.3 h, RCW-ERPDB01 4.55 h at 200 MB/s; P2-FS01 with P2-CUT01 9.2 h at 50 MB/s; P3-FS01 6.2 h at 18.75 MB/s; RS-WMS01 4.0 h at 12.5 MB/s. RCW-FS02 must start between Saturday 16:00 and 17:00 to finish before Sunday maintenance at 05:00 (a Sunday 08:00 start would end at 19:51, too late for the tape copy).
   - The work **agrees**
4. Plant 2 weeknights: all incrementals run 01:00 to 04:30, Monday to Saturday mornings, one at a time at 25 MB/s. They need about 1.7 h in total (P2-MESDB01 38 min, P2-DC01 4 min, P2-FS01 with P2-CUT01 59 min), so they fit. Plant 3 needs about 1.1 h and Russell Springs about 1.6 h.
   - The work **agrees**
5. Reserved periods: the RCW-ERPDB01 incremental (about 40 min) finishes before 00:30, so it starts between 21:00 and 23:45; ERP application servers avoid 00:30 to 03:00; RCW-NMS01 runs after 21:40; RCW-HRPAY01 not before 22:00 on Thursday; RCW-CFG01 avoids 22:00 to 22:30; RCW-BI01 avoids 03:15 to 04:15; nothing runs Sunday 05:00 to 08:00; never more than four streams including tape. A schedule meeting every rule was built and checked.
   - The work **agrees**
6. Disk use on RCW-REPO02 at the weekly peak: about 121.7 TB of 160 TB, or 76 percent, under the 80 percent (128 TB) limit. Tier 1: 7 x 2.51 + 36 x 0.285 = 27.8 TB. Tier 2: 6 x 11.70 + 30 x 0.574 = 87.4 TB. Tier 3: 4 x 1.12 = 4.5 TB. Logs 2.0 TB.
   - The work **agrees**
7. Tape copy: Tier 1 and Tier 2 fulls come to about 14.2 TB, so two LTO-8 cartridges per set, and about 15.1 h at 300 MB/s plus 15 percent. It starts after the last Tier 1 or Tier 2 full ends and no later than Sunday 16:45, to finish by Monday 08:00.
   - The work **agrees**
8. Tape rotation (tapes; courier out; due back): 29 Aug weekly, RCW031L8 and RCW032L8, 31 Aug, 28 Sep 2026. 5 Sep monthly, RCW003L8 and RCW004L8, Tue 8 Sep (Labor Day), 13 Sep 2027. 12 Sep weekly, RCW007L8 and RCW008L8 (back 8 Sep, oldest written), 14 Sep, 12 Oct 2026. 19 Sep weekly, RCW035L8 and RCW036L8, 21 Sep, 19 Oct 2026. 26 Sep weekly, RCW001L8 and RCW002L8, 28 Sep, 26 Oct 2026.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
