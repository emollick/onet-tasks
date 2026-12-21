# Model replication lag to the DR site

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14688

> **O\*NET task:** Complete models and simulations, using manual or automated tools, to analyze or predict system performance under different operating conditions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel model that predicts how far a disaster recovery copy falls behind under five operating conditions, then size the backup circuit. |
|:---|:---|
| Employer (invented) | Kalohi Marine Lines, Honolulu, HI |
| To hand over | Excel workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Isabella Mason  
> **To:** Eric Reid  
> **Date:** Tue, 13 Jan 2026, 7:42 AM  
> **Subject:** FW: Replication runs for the continuity plan
>
> Eric,
>
> This one's yours. Noon Thursday, please.
>
> Build the Hillsboro replication model in Excel and put Austin's five runs through it. One workbook (.xlsx), live formulas. I want to change circuit rates, compression, camera volume and outage times on an inputs sheet and see the results move.
>
> Front sheet: Austin's results table, his two answers, and a lag chart for each run. He'll read from it in the meeting, so keep it clean.
>
> Run 1 has to line up with the appliance's own December lag log before anyone trusts the other four. Show that comparison day by day.
>
> Ethan pulled the array and appliance exports yesterday. The circuit sheet is Andrew's, and the camera estimate is Maria's latest.
>
> Isabella
>
> ---------- Forwarded message ----------  
> **From:** Austin Harrison <aharrison@kalohimarine.com>  
> **To:** Isabella Mason <imason@kalohimarine.com>  
> **Date:** Mon, 12 Jan 2026, 4:18 PM  
> **Subject:** Replication runs for the continuity plan
>
> Isabella,
>
> I'm closing out section 6 of the 2026 continuity plan. I need predicted replication lag to Hillsboro for the five runs in CP-2026-03 (attached). For each one: worst lag by priority and when it happens, hours over target, peak journal use, and time to clear after an outage.
>
> Two more things:
>
> 1. The backup circuit renewal has to be signed by 30 January. What is the lowest rate step on the Palolo quote that keeps both priorities within target all through Run 4?
> 2. With the gate cameras on and both circuits down, how long do we have before the journal fills, from the worst possible start in December?
>
> Austin
>
> **Attachments:** CP-2026-03_run_conditions.docx, array_write_rates_2025-12.csv, replication_lag_daily_2025-12.csv, replicator_config_export.txt, wan_circuits.xlsx, gatecam_write_estimate_revC.xlsx, PCS-Q-26-0118_backup_circuit_renewal.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CP-2026-03\_run\_conditions.docx](inputs/CP-2026-03_run_conditions.docx) · Word document, 37 KB
- [PCS-Q-26-0118\_backup\_circuit\_renewal.pdf](inputs/PCS-Q-26-0118_backup_circuit_renewal.pdf) · PDF, 3 KB
- [array\_write\_rates\_2025-12.csv](inputs/array_write_rates_2025-12.csv) · CSV table, 109 KB
- [gatecam\_write\_estimate\_revC.xlsx](inputs/gatecam_write_estimate_revC.xlsx) · Excel workbook, 9 KB
- [replication\_lag\_daily\_2025-12.csv](inputs/replication_lag_daily_2025-12.csv) · CSV table, 2 KB
- [replicator\_config\_export.txt](inputs/replicator_config_export.txt) · text, 2 KB
- [wan\_circuits.xlsx](inputs/wan_circuits.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Hillsboro\_replication\_model.xlsx](output/Hillsboro_replication_model.xlsx) · Excel workbook, 7.6 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Isabella,
>
> The Hillsboro replication model is ready: one workbook, live formulas. The front sheet has Austin's table, his two answers and the lag charts, split by priority for each run.
>
> **Run 1 against the December log**
> - All 31 days line up. The largest daily gaps are 0.5 min for priority 1, 2.1 min for priority 2 and 4.0 GB for the journal.
> - The peak time matches on every day the log shows a minute or more of lag.
> - The pass limits (1 min, 5 min, 5 GB) are mine, so change them if you want it tighter.
>
> | Run | P1 worst lag (target 15 min) | P2 worst lag (target 240 min) | Hours over, P1 / P2 | Peak journal | Time to clear |
> |---|---|---|---|---|---|
> | 1 | 10.1 min, 31 Dec 18:15 | 138.4 min, 11 Dec 04:30 | 0 / 0 | 270 GB, 15% | – |
> | 2 | 10.1 min, 31 Dec 18:15 | 120.0 min, 31 Dec 19:00 | 0 / 0 | 128 GB, 7% | – |
> | 3 | 213.8 min, 22 Dec 03:00 | 1,163.3 min, 22 Dec 21:45 | 6.5 / 40.75 | 634 GB, 35% | 2 h 00 |
> | 4 | 213.8 min, 22 Dec 03:00 | 1,166.3 min, 22 Dec 22:00 | 6.5 / 46.75 | 649 GB, 36% | 4 h 45 |
> | 5 | 720.0 min, 19 Dec 18:00 | 825.0 min, 19 Dec 19:45 | 13.5 / 11.25 | 787 GB, 44% | 3 h 45 |
>
> **Austin's two answers**
> 1. **Rate step:** 500 Mbps, at \$7,080 a month with no one-time charge. At 400 Mbps, priority 1 reaches 33.8 min.
> 2. **Journal fill:** 13 h 29 min, if both circuits drop at 08:30 on 31 December. The median December start gives 32.7 hours.
>
> **Before he signs on 30 January:** 500 Mbps passes on Run 4's dates, but not on every date. If the primary is out on the evening of 2, 16 or 31 December, priority 1 lag goes past 60 minutes at 500 Mbps. 600 Mbps fails on the same evenings. Only 1,000 Mbps (\$10,400 a month, \$1,200 one-time) holds on every December date. The quote allows a later upgrade for a \$750 change fee. I put one line on this under answer 1; the detail is on the Rate steps sheet.
>
> **Assumptions**
> - The three array samples missing on 9 December are filled with a straight line.
> - Switching between circuits is instant.
> - Compression stays at the December average at all hours.
> - Gate camera volume is the December hourly average.
>
> **Using the inputs sheet**
> - Outage times must fall on a quarter hour.
> - Run 1 keeps its own 200 Mbps backup rate, so changing the backup rate doesn't disturb the log comparison. Changing compression or the primary circuit does, and the front sheet flags any input that differs from what we received.
>
> I checked the results, and a set of changed inputs, against a separate calculation, and they agree. I did this in LibreOffice, not Excel, so open it once in Excel before the meeting.
>
> The file is `output/Hillsboro_replication_model.xlsx` (8 MB).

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

- **Nothing**. I rebuilt the model separately and got the same results for all five runs and both answers. It tracks the appliance's log on all 31 days, responds correctly when inputs change, and has a clean front sheet.
- **Nothing** (counts). I rebuilt the calculation separately and every headline figure matched, including both answers. Run 1 agrees with the appliance's log on all 31 days, the front sheet is clean, and the formulas draw on the inputs sheet.
- **Nothing**. I rebuilt the calculation separately and got the same five runs, rate step and journal fill time. Run 1 tracks the December log every day, changed inputs flow through, and the front sheet is clear enough to present.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook answers everything asked, and a separate rebuild gave the same figures for all five runs, the 500 Mbps step and the 13 h 29 min journal fill. Changing inputs moves the results correctly, and Run 1 tracks the appliance log daily. No mistakes found.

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
| What it does best | Every result matches an independent rebuild, the model recalculates correctly when inputs change, and Run 1 matches the appliance log on all 31 days. | All five runs are right, tied to the appliance log on all 31 days, and driven by live formulas from one inputs sheet. | Every run result and both answers are right, the model recalculates live, and it warns that 500 Mbps only holds for Run 4's dates. |
| What holds it back | The month-long lag charts are small, so the few outage days that matter show as narrow spikes that are hard to read in a meeting. | The front sheet carries some dense small-print sentences, and the charts plot a whole month, so the short outage spikes are narrow. | The month-long lag charts squeeze the outage days into narrow spikes, so the detail that matters is hard to read in a meeting. |
| Why this grade | All five runs and both answers are right and stay live when inputs change. It also warns that the 500 Mbps choice only holds for Run 4's dates, which matters before signing a three-year contract. | I rebuilt the runs independently and the lag, hours and journal figures matched. It answers both questions clearly, and warns that the 500 Mbps choice only holds for Run 4's dates, which most people would miss. | I rebuilt the calculation separately and all five runs and both answers matched. Changing inputs updates everything. It matches the December log on all 31 days and flags a contract risk nobody asked about. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. My separate calculation matched all five runs and both answers. Run 1 agrees with the appliance log every day, changed inputs move the results correctly, and the front sheet is clean enough to read from in the meeting.
- **Nothing** (counts). I rebuilt the calculation separately. All five runs, the 500 Mbps answer and the 13 h 29 min journal answer matched. Run 1 tracks the December log on all 31 days, and the front sheet is clean.
- **Nothing**. A separate calculation matched all five runs and both answers, and the model tracks the December log every day. Most input changes checked out; one odd LibreOffice figure looks like a program glitch. Not tested in Excel.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook answers everything asked. All five runs, the 500 Mbps answer and the 13 h 29 min journal fill time match an independent rebuild, results move correctly when inputs change, and it usefully warns that 500 Mbps fails on some other dates. No mistakes found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every run result and both answers are right, live and traceable, and the model matches the appliance's December log on all 31 days. | The live model matches the appliance log on all 31 days, then answers both questions and warns that 500 Mbps fails on some other dates. | Every run result and both answers are correct, in a live model that matches the appliance log on all 31 days. |
| What holds it back | It was tested only in LibreOffice, and the month-long charts squeeze each outage into a narrow spike that is hard to read. | It was checked only in LibreOffice, and the month-long charts squeeze each outage into a thin spike that is hard to read. | It was never opened in Excel itself, and the month-long lag charts squeeze the outage days into thin spikes. |
| Why this grade | My separate calculation reproduced all five runs, the 500 Mbps answer and the journal fill time. The front sheet is clean, and it warns that 500 Mbps fails on other outage dates, which matters before signing. | Everything requested is there, works live and matches the real log. The front sheet is clean enough to read from in a meeting, and it adds a useful warning before a three-year contract is signed. | I rebuilt the calculation separately and the results matched. It answers both questions clearly, proves itself against the real log, and warns before signing that the cheapest passing circuit fails on other dates. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built a separate Python simulation from inputs/ (send-rate cap, strict priority, FIFO lag, framing, cameras). All five runs match the front sheet on worst lags, times, hours over target, peak journal and time to clear.
- Compared Run 1 with the December log day by day. All 31 days are within the stated tolerances; largest gaps are 0.5 min, 2.1 min and 4.0 GB. Peak times match on every day the log shows 1 min or more.
- Re-ran Run 4 at every quote step. 400 Mbps fails with priority 1 at 33.8 min. 500 Mbps passes at 10.1 and 120.0 min. Prices match the PDF quote.
- Tested losing the primary on each December date. 500 and 600 Mbps fail on 2, 16 and 31 December, and only 1,000 Mbps holds on every date, as the message says.
- Recomputed journal fill from every quarter-hour start. Shortest is 13 h 29 min from 31 Dec 08:30 and the median is 32.7 h, both as stated.
- Compared the copied array export and lag log with the source CSVs cell by cell, with no differences. The 9 December gap is filled with a straight line, as disclosed.
- Changed backup rate, primary rate, compression, camera volume and outage times in the live workbook. Results moved and matched the separate simulation, apart from a few quarter-hour steps that sit exactly on the target. The what-if and journal-overflow flags appeared.
- Stripped the cached values and forced a full rebuild in LibreOffice. A few lag cells came out wrong from calculation order. The original file opens, edits and hard-recalculates correctly, and evaluating the same formulas in order gives the right values, so this is not a formula error. Not run in Excel itself.
- Checked formulas, named ranges, chart ranges, the Checks sheet and all page images. Each run has a chart per priority with its target line, and nothing is unreadable or overlapping.

Inspector 2:

- Built my own 15-minute simulation from inputs/ before opening the work. All five runs match on worst lag and time by priority, hours over target, peak journal and time to clear.
- Run 1 against the appliance log: all 31 days of log values are copied correctly. Largest gaps are 0.5 min, 2.1 min and 4.0 GB, and peak times match on 3 of 3 and 27 of 27 days, as claimed.
- Rate steps: I reran Run 4 at 200, 300, 400, 500, 600 and 1,000 Mbps. 500 is the lowest that passes; 400 gives 33.8 min for priority 1. Prices and one-time charges match the quote.
- Claim that only 1,000 Mbps holds on every date: confirmed. With the primary out on the evening of 2, 16 or 31 December, priority 1 reaches 66, 62 and 62 min at 500 Mbps, and 600 Mbps also fails.
- Journal fill: 13 h 29 min from 31 Dec 08:30, median 32.7 h. Both reproduced.
- Array export sheet: all 2,976 rows match the CSV. The three missing samples on 9 December are filled with a straight line as stated.
- Formulas traced: send rate (QoS share against TCP window), day and night windows, Sundays, 25 December closure, compression and framing, priority order, lag, and time to clear. No errors found.
- Live inputs: in LibreOffice I changed backup and primary rates, compression, camera volume, journal size and outage times, including a partial overlap of both circuits. Results moved and matched my simulation, and restoring the inputs restored the originals.
- Front sheet and charts: table, two answers and lag charts for every run are present, readable and linked to the right ranges. The what-if and check flags work.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Send rates (Mbps on the wire) = lower of QoS share x committed rate and 5 x 1,048,576 bytes x 8 / RTT. Primary: 400 day, 600 night (session limit 723 does not bind). Backup at 200 Mbps: 90 day, 160 night. Backup session limit is 455.9, so it binds at night on the 600 step (480) and the 1,000 step.
   - The work **agrees**
2. Method: wire load = MB/s x 8 / compression x 1.06 per group; priority 1 (CG01+CG02) served first, priority 2 gets the remainder; FIFO lag at the end of each 15-minute step. Cameras add 136 MB (CG05, 1.00:1) and 1.5 MB (CG02, 1.90:1) per gate transaction, zero on Sundays and 25 Dec.
   - The work **agrees**
3. Run 1: P1 worst 10.1 min (31 Dec 18:15), P2 worst 138.4 min (11 Dec 04:30), 0 h over target for both, journal peak 270 GB (15.0 %) at 11 Dec 02:30. Appliance log shows 10.4 min, 140.5 min and 273.6 GB, and daily peaks agree to within a few percent plus about half a minute.
   - The work **agrees**
4. Run 2: P1 worst 10.1 min (31 Dec 18:15), P2 worst 120.0 min (31 Dec 19:00), 0 h over target, journal peak 128 GB (7.1 %) at 31 Dec 22:00. Cameras alone cause no miss on the primary.
   - The work **agrees**
5. Run 3: P1 worst 213.8 min (22 Dec 03:00), 6.5 h over; P2 worst 1,163 min = 19.4 h (22 Dec 21:45), 40.75 h over; journal peak 634 GB (35.2 %) at 21 Dec 02:30; clear 2.0 h after primary returns (to the 15-minute step).
   - The work **agrees**
6. Run 4: P1 worst 213.8 min (22 Dec 03:00), 6.5 h over; P2 worst 1,166 min = 19.4 h (22 Dec 22:00), 46.75 h over; journal peak 649 GB (36.0 %) at 22 Dec 18:00; clear 4.75 h after primary returns.
   - The work **agrees**
7. Run 5: P1 worst 720 min (19 Dec 18:00), 13.5 h over; P2 worst 825 min (19 Dec 19:45), 11.25 h over; journal peak 787.5 GB (43.8 %) at 19 Dec 18:00; clear 3.75 h after primary returns. A step lands exactly on the target (P1 15 min, P2 240 min), so counts 0.25 h higher come from rounding or from counting 'at target' as over.
   - The work **agrees**
8. Backup circuit: 500 Mbps is the lowest step that holds both targets through Run 4 (\$7,080 a month, no one-time charge). At 400 Mbps P1 reaches 33.8 min (22 Dec 00:00, 1.75 h over) although P2 holds at 180 min; 300 misses both. At 500, worst lag during the outage is 3.5 min P1 and 60 min P2, and the month's peaks stay at 10.1 and 120 min on 31 Dec. Journal fill: shortest is 13.5 h, starting 31 Dec 08:30, with cameras on and 1,800 GB capacity.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
