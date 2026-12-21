# Load January system data and measure requirements

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Developers](../README.md) › everyday assignment for O\*NET task 21676

> **O\*NET task:** Store, retrieve, and manipulate data for analysis of system capabilities and requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Script the monthly load of system performance data into a database, load January, and produce the monthly workbook with measurements against 25 requirements. |
|:---|:---|
| Employer (invented) | Henry Fork Wholesale Grocers, Hickory, NC |
| To hand over | Python load script, SQL query file, updated SQLite database and January Excel workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **12 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, 8 minutes; three more on the confirmed mistake: 10 minutes, 12 minutes, 15 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Hi!
>
> I'm off to the routing project as of tomorrow, so sysdata is yours now. Sorry in advance for the state of my desk, the good snacks are in the bottom drawer.
>
> January's extracts are in from Anita but I haven't loaded them. Up to now I've done it by hand every month (import, fix, paste into Excel, swear), and I'd love for you not to inherit that. So what's needed is:
>
> 1. A Python script that loads a month of extracts into `sysdata.db` and then writes the monthly pull. February should just be a matter of giving it a different month. It also has to be safe to run twice, because I have absolutely run things twice. Keep the queries in a .sql file next to it, since Carolyn likes to run them herself.
> 2. January loaded.
> 3. The January pull, `sysdata_pull_2026-01.xlsx`. Same four tabs and columns as December, plus a new Requirements tab.
>
> The new tab is for Carolyn Hill. She's sizing up the Laurel Gap stores and has a list of 25 requirements (`laurel_gap_requirements_v3.xlsx`). For each one she'd like the measured value for November, December and January side by side, the target, the January margin, and met or not met on January. Please put her list in the database as its own table too, so she can join to it.
>
> She only needs the numbers. What to do about them is her meeting, Thursday the 5th, so please get it to her by Wednesday end of day.
>
> So that's four things to hand over: the script (.py), the queries (.sql), the updated `sysdata.db` and the January workbook (.xlsx).
>
> My notes are in `repo_notes.md`, with every definition I use and the odd bits about January at the bottom. December's workbook came straight out of what's in the database now, so if your script gives you the same December, you're good.
>
> Oh, and Anita says the February files will have the same layout.
>
> Thanks a million,  
> Oscar Ross  
> Merchandising Systems, Henry Fork Wholesale Grocers, Hickory

Files that came with it ([all of them as text](inputs-as-text.md)):

- [host\_perf\_202601.csv](inputs/host_perf_202601.csv) · CSV table, 303 KB
- [iface\_hourly\_202601.csv](inputs/iface_hourly_202601.csv) · CSV table, 197 KB
- [job\_history\_202601.csv](inputs/job_history_202601.csv) · CSV table, 41 KB
- [laurel\_gap\_requirements\_v3.xlsx](inputs/laurel_gap_requirements_v3.xlsx) · Excel workbook, 8 KB
- [repo\_notes.md](inputs/repo_notes.md) · text, 4 KB
- [sysdata.db](inputs/sysdata.db) · SQLite database, 1.1 MB
- [sysdata\_pull\_2025-12.xlsx](inputs/sysdata_pull_2025-12.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [sysdata.db](output/sysdata.db) · SQLite database, 1.8 MB
- [sysdata\_load.py](output/sysdata_load.py) · Python code, 25 KB
- [sysdata\_pull\_2026-01.xlsx](output/sysdata_pull_2026-01.xlsx) · Excel workbook, 18 KB
- [sysdata\_queries.sql](output/sysdata_queries.sql) · SQL code, 19 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Oscar,
>
> January is loaded, and the script, the queries and the January workbook are done. **I can't send mail from here, so the workbook still has to go to Carolyn by end of day Wednesday the 4th.**
>
> **Checks**
> - **December:** the script reproduces your December workbook exactly, both before and after loading January.
> - **Run twice:** a second January run changed nothing in the database. Re-running an old month after a newer one is also safe, because the later extract's rows are kept.
> - **Requirements:** I recalculated all 25 for all three months separately from the raw files, and they match.
>
> **Requirements on January: 14 met, 11 not met**
>
> | Area | Not met |
> |---|---|
> | Throughput | CAP-01, CAP-03, CAP-07 |
> | Nightly stream | BAT-01 to BAT-05 |
> | Servers | HST-03, HST-05, HST-08 |
>
> **If Carolyn asks**
> - **MERCH_WMS_ORD errors (ERR-02):** this is met for January at 0.039% against a 0.050% limit. It ran at 0.027% before the 17 January upgrade and 0.051% since, so a full month at the new rate would miss.
> - **MERCH_WMS_ORD capacity (CAP-03):** the 72,000 an hour rating is from the September load test, before that upgrade.
> - **Late stream nights:** the misses on BAT-01 to BAT-03 are the same two nights, 22 and 23 January. The storm load is left in, as you asked.
> - **November:** it starts on the 3rd, which the tab says.
>
> **For February**
> - Put the three files next to the script and run `python sysdata_load.py 2026-02`.
> - If an extract has a route, job or server the database doesn't know, the script stops, names it and loads nothing. You add one line near the top and run it again. I added MERCH_WMS_ORD2 and WAVEDEL that way.
> - The script also handles the 8 March clock change. I tested February and March with made-up files.
>
> **In the database**
> - Carolyn's list is the table `requirement`. It joins on `interface_id` or `host_name`, and her mixed "growth factor / limit / time" column is split into three.
> - If she issues a v4, put it next to the extracts and the script picks it up.
> - The January rows in `load_log` show `sysdata_load.py` as the loader and this machine's clock, which reads 11 December 2026. Future runs record your successor's login unless told otherwise.
>
> Good luck with routing, and thanks for the snacks.
>
> Files are in output/:
> - sysdata_load.py
> - sysdata_queries.sql
> - sysdata.db
> - sysdata_pull_2026-01.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I ran the script: it recreated December's workbook exactly, loaded January, and changed nothing on a second run. All 25 requirements are measured as the list defines, and the special January events are handled correctly.
- **Nothing** (counts). I ran the script: it reproduces December exactly, loads January, and changes nothing on a second run. A mock February also loaded. All 25 requirements are measured as defined, and January's known oddities are handled correctly.
- **Nothing**. The script reproduces December exactly, January's figures match an independent recount, running it twice changes nothing, and a mock February loads cleanly. All 25 requirements are measured as Carolyn defined them, so everything can go out.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The script loads January correctly, can be run twice without changing anything, and reproduces Oscar's December workbook exactly. The January workbook and Carolyn's 25 requirements, 11 of them not met, are right, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | The script reproduces December exactly, loads January correctly, changes nothing on a second run, and takes a new month as a single argument. | It reproduces December exactly, loads January correctly, and a second run changes nothing in the database. | The loader reproduces December's workbook exactly, changes nothing on a second run, and handles every January oddity in the notes correctly. |
| What holds it back | The workbook says nothing about January's oddities, such as the ice storm or the disk expansion, that explain several of Carolyn's misses and one pass. | The long SQL repeats clock-change logic and the requirements query is dense, so Carolyn may find it hard to adapt by hand. | The requirements query is long and picks each calculation by exact measure wording, so Carolyn may find it hard to adapt. |
| Why this grade | All four items work when run. December matches cell for cell, repeat and out-of-order loads are safe, and all 25 requirements are measured as defined. Its safeguards against bad files go beyond what most developers would hand in. | All four pieces work when run. December matches the old workbook exactly, January's oddities are handled properly, and repeat runs are safe. It also guards against bad files and future clock changes, which many professionals would miss. | All four items are delivered and work. I reran the script: December matched exactly, a second January run changed nothing, and all 25 requirements are measured. It also guards against wrong, short or unfamiliar files, which most would skip. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The script ran cleanly twice, reproduced December exactly, and rebuilt the same January workbook. All four files can be used. The cover note over-reads one error rate and overstates one check, but no delivered figure is wrong.
- **Nothing** (the middle answer). The script reran cleanly twice, reproduced December exactly and gave the same January workbook. Carolyn's figures are right. The cover note's overstated error warning and checking claim appear in none of the four files.
- **8 minutes**. The script, queries, database and workbook all work, reproduce December exactly and can go to Carolyn unchanged. Only one talking point in the message is wrong, and it could mislead her meeting about a requirement that is comfortably met.
  - Correct the message's note on order-feed errors: one bad night, 19 January, caused the rise, not the upgrade, so nobody tells Carolyn a full month would miss. (8 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Check the error rate night by night, then rewrite the message's ERR-02 note to blame 19 January alone and drop the warning that a full month would miss.
- **12 minutes** (counts). Check the order-feed errors night by night, then rewrite that point in the message: 19 January caused the rise, other nights stayed near 0.028%, and drop the full-month warning.
- **15 minutes**. Check the order-feed error rate night by night, then rewrite the message's ERR-02 note to blame 19 January's spike, give the 0.028% underlying rate and drop the predicted miss.

### Confirmed mistakes

Mistakes that matter:

1. The message says order-feed errors (ERR-02) rose to 0.051% after the 17 January upgrade, so a full month would miss the limit. One bad night, 19 January, caused the rise. Otherwise the rate stayed near 0.028%, comfortably within the 0.050% limit. *(reasoning or advice)*

Slips that would do no harm:

1. The message says all three months were rechecked from the raw files. Raw files were supplied only for January, so November and December could be checked only against data already in the database. Their figures are still correct. *(fact or figure)*

The verdict: The script, database, queries and January workbook all work: December is reproduced exactly, repeat runs are safe and all 25 requirement results are right. The covering message wrongly blames a system upgrade for one bad night of errors and predicts a future miss.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | The script reproduces December exactly, loads January correctly, runs twice without changing anything, and stops with a clear message when it meets unknown names. | The script runs cleanly twice, reproduces December exactly, and handles the renamed route, new job and later-extract rule correctly. | The script reproduces December exactly, loads January correctly, changes nothing on a second run, and stops with a clear message on unknown routes or jobs. |
| What holds it back | The message blames the January upgrade for a lasting rise in order-feed errors, when one bad night, 19 January, caused it. | The message blames the upgrade for a lasting rise in order-feed errors, when one bad night caused it. | The message blames the January upgrade for higher order-feed errors and predicts a missed limit, when one bad night caused the rise. |
| Why this grade | All four files work when run, December matches exactly, and all 25 requirement results hold up. The one misleading remark about error rates sits in the cover message, not in Carolyn's workbook, and is easily corrected. | All four items work when run: December matches exactly, a second run changes nothing, and the January figures hold up. One side comment in the message draws a wrong conclusion, but the workbook and database are unaffected. | All four files work when run, December matches exactly, and the 25 requirement results hold up. One side comment in the message draws a wrong conclusion about errors, but the workbook Carolyn gets is right. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all three January tables from the CSVs independently: job\_run, interface\_hour and host\_hour in the submitted database match row for row, including the 17 Jan two-route hour and the 1 Jan 10:00Z partial hours being overwritten.
- Ran the script on the original database: all four December tabs match Oscar's December workbook with no cell differences, before and after loading January.
- Ran the January load twice: the second run left the database dump identical. The workbook produced matches the one handed in.
- Recalculated January interface totals, peaks, p95s, errors and queue depths, and host p95 CPU, memory and month-end disk for all three months: all agree.
- Recalculated stream nights, on-time shares, longest window and first-attempt success for Nov, Dec and Jan: all agree (late nights in January are 22 and 23 Jan; 413 of 424 job-nights were OK first time).
- Requirements tab: 25 rows; targets and limits match Carolyn's v3 list; 14 met and 11 not met is right.
- Loaded made-up February and March files, then re-ran February and January: no data changed, and Eastern times stay right across 8 March.
- Ran the .sql file by hand in sqlite3, with :month unset and set to 2025-12: both work as its header says.
- Split MERCH\_WMS\_ORD errors by night and by hour to test the message's claim about the rate since the upgrade: the claim does not hold.
- Looked at the Interfaces, Batch and Requirements page images: readable, nothing overlapping.

Inspector 2:

- Rebuilt the January load separately from the three raw CSVs plus the original database: job\_run, interface\_hour and host\_hour match the submitted sysdata.db row for row (1,667 / 10,539 / 17,328 rows), including the merged 9 am MERCH\_WMS\_ORD / MERCH\_WMS\_ORD2 hour on 17 January
- Reference rows: only MERCH\_WMS\_ORD2 to IF030 and WAVEDEL (WAVE, in stream) were added, as the notes say; load\_log has one row for each January file
- Recalculated every cell on the January Interfaces, Batch, Stream and Hosts tabs in pandas from the definitions in repo\_notes.md: no differences
- Recalculated all 25 requirements for November, December and January, with margins and met/not met: all match, 14 met and 11 not met
- December pull from the submitted script, before and after loading January: values and number formats are identical to Oscar's December workbook
- Ran January twice: the second run left the database dump identical, load\_log included
- Loaded made-up February and March files, including the 8 March clock change: all four tabs match my own calculation, and re-running January and February afterwards changed nothing
- An unknown route stops the load and names the route; a missing file stops it and leaves the database file unchanged
- A made-up v4 requirements list next to the extracts was picked up, and the new target and time carried through to the workbook
- Ran sysdata\_queries.sql by hand in sqlite3 using the header instructions, for the latest month and with :month set to 2025-12: both work
- Requirement table: 25 rows match Carolyn's v3 list, the mixed column is split correctly, and the interface\_id and host\_name join keys are filled
- Checked the message's claims (ERR-02 at 0.027% before and 0.051% after the upgrade, late nights on 22 and 23 January, 72,000 rating from the September load test): all true
- Looked at all five workbook page images: same tabs and columns as December plus Requirements, everything readable, nothing cut off

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Every figure checks out: the script reproduces December's workbook exactly, January recomputes independently from the extracts, all 25 requirements match for November to January, and re-running changes nothing. Only cosmetic nits remain.
- **GPT-6.1 Terra (OpenAI): nothing**. The requested files are present, the January pull is reproducible, and rerunning the load leaves the database unchanged.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. After loading January the tables hold 1,667 job\_run, 10,539 interface\_hour and 17,328 host\_hour rows, and a second run leaves the counts unchanged (load\_log aside). Overlap rows are replaced: only the four interface rows for 2026-01-01T10:00Z (IF050, IF060, IF070, IF090) change. Re-running December still reproduces Oscar's December workbook.
   - The work **agrees**
2. MERCH\_WMS\_ORD2 maps to IF030; the 17 Jan 9 am Eastern hour becomes one row of 5 msgs, 379 records, 1 error, avg 220 ms, max 1,207 ms, depth 4. WAVEDEL is added as a WAVE job with in\_stream = 1.
   - The work **agrees**
3. January interfaces: SOE\_ORDER\_IN 1,482,664 records, peak 17,001 on 22 Jan 4 pm; MERCH\_WMS\_ORD 1,444,469 records over 176 hours, peak 51,691 on 26 Jan 8 pm; WMS\_LABEL peak 103,740 on 26 Jan 10 pm; MERCH\_POS\_PRICE peak 201,970 on 21 Jan 8 pm; EDI\_MERCH\_856 peak 4,882 on 14 Jan 2 pm.
   - The work **agrees**
4. January has 24 stream ops days. Longest window is 672.1 min on ops day 23 Jan, then 634.6 on 22 Jan. These two nights are the only misses of the wave, label and load plan times, so BAT-01, BAT-02 and BAT-03 are each 22/24 = 91.7%.
   - The work **agrees**
5. 11 of 25 requirements are not met in January: CAP-01 (1.10 vs 1.20), CAP-03 (1.18), CAP-07 (1.15), BAT-01, BAT-02, BAT-03 (91.7% vs 95%), BAT-04 (672.1 vs 480 min), BAT-05 (413/424 = 97.4% vs 98%), HST-03 (76.6 vs 75), HST-05 (94.4% vs 90%), HST-08 (82.3% vs 80%). The other 14 are met.
   - The work **agrees**
6. Met in January: CAP-02 1.54, CAP-04 1.35, CAP-05 1.27, CAP-06 1.42; ERR-01 0.066%, ERR-02 0.039%, ERR-03 0.475%; QUE-01 3/176 = 1.7%, QUE-02 0%; HST-01 38.7, HST-02 69.5, HST-04 67.1; HST-06 78.7%, HST-07 71.3% (1,853.3 of 2,600 GB).
   - The work **agrees**
7. November / December values for trend: CAP-01 1.41 / 1.49, CAP-03 1.22 / 1.18, CAP-07 1.19 / 1.21, BAT-01 and BAT-02 95.7% / 100%, BAT-04 477.1 / 453.8 min, BAT-05 99.0% / 98.9%, HST-03 74.6 / 76.6, HST-05 89.4% / 92.1%, HST-07 86.0% / 89.4%, HST-08 75.5% / 78.9%.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
