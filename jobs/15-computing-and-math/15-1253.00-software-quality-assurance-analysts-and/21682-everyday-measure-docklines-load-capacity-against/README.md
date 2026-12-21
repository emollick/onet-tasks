# Measure DockLine's load capacity against requirements

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 21682

> **O\*NET task:** Store, retrieve, and manipulate data for analysis of system capabilities and requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Load a freight company's latest load-test results and new requirements into its results database, then build a workbook showing what the system can carry. |
|:---|:---|
| Employer (invented) | Hellgate Motor Freight, Missoula, MT |
| To hand over | Updated SQLite results database and Excel workbook |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Julie Cook <jcook@hellgatemotorfreight.com>  
> **To:** Theresa Estrada <testrada@hellgatemotorfreight.com>  
> **Date:** Thursday, December 10, 2026, 9:14 AM  
> **Subject:** FW: What can DockLine carry with Palouse on it?
>
> Hi Theresa,
>
> Would you take this one for Steven? You did such a nice job with the September numbers.
>
> Tuan's December 8 run isn't in the results database yet. Please load the run and the version 3.0 requirements into perf_results.db first, then build Steven's workbook from it. Everything is attached, and the README has our rules for the database.
>
> Send me two files by noon on Wednesday the 16th: the updated perf_results.db and the Excel workbook (.xlsx). Steven and Jennifer will open the workbook without either of us in the room, so please make the first sheet one they can read by itself.
>
> Thank you so much. There's fudge in the break room, courtesy of Rosemary.
>
> Julie
>
> ---------- Forwarded message ----------  
> **From:** Steven Schmidt <sschmidt@hellgatemotorfreight.com>  
> **To:** Julie Cook  
> **Cc:** Jennifer Padilla  
> **Date:** Wednesday, December 9, 2026, 4:40 PM  
> **Subject:** What can DockLine carry with Palouse on it?
>
> Hi Julie,
>
> Jennifer and I are sitting down on the 17th to settle server sizes and the order the six Palouse terminals come over in February. Could your team put Tuan's load results in a workbook for us? We'd like to see:
>
> 1. Each requirement in version 3.0: the limit, what we measured, and whether we meet it.
> 2. How far up the load each response time, error and server limit holds, and the highest step where all of them hold at once.
> 3. The figures behind that at every step, 300 to 900 users, with a chart or two so we can see where things bend.
> 4. December against September at the loads both runs covered, since 4.2 is a new build.
>
> Many thanks to you all. I know December is a lot.
>
> Steven

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DockLine\_Performance\_Requirements\_v3.0.docx](inputs/DockLine_Performance_Requirements_v3.0.docx) · Word document, 39 KB
- [dockline\_load\_2026-12-08.jtl](inputs/dockline_load_2026-12-08.jtl) · JTL file, 2.2 MB
- [perf\_results.db](inputs/perf_results.db) · SQLite database, 64 KB
- [perf\_results\_README.md](inputs/perf_results_README.md) · text, 2 KB
- [perfmon\_2026-12-08.csv](inputs/perfmon_2026-12-08.csv) · CSV table, 17 KB
- [run\_log\_2026-12-08.txt](inputs/run_log_2026-12-08.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DockLine\_4.2.0\_Load\_Results\_2026-12-08.xlsx](output/DockLine_4.2.0_Load_Results_2026-12-08.xlsx) · Excel workbook, 52 KB
- [perf\_results.db](output/perf_results.db) · SQLite database, 64 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Julie,
>
> The updated `perf_results.db` and Steven's workbook are ready. DockLine 4.2.0 can't yet carry Hellgate and Palouse together within the version 3.0 limits. The first sheet says so and can be read without us.
>
> **What it shows**
> - **Highest load where every limit holds:** 450 users. Hellgate alone peaked at 440 in October, and the combined peak is 600.
> - **Requirements:** 12 of 16 are met.
>
> | Load | Missed | Limit | Measured |
> |---|---|---|---|
> | 600 users | Manifest build, 95th percentile | 8,000 ms | 9,111 ms |
> | 600 users | POD uploads failed | 1.0% | 1.93% |
> | 750 users | Manifest build, 95th percentile | 10,000 ms | 15,153 ms |
> | 750 users | Rate quote, 95th percentile | 3,125 ms | 3,408 ms |
> | 750 users | All transactions failed | 1.0% | 2.18% |
>
> - **Servers:** They are inside their limits at 600. At 750 the database connection pool is all but used up, at 199 of 200, so bigger servers alone may not fix it.
> - **Against September at 600 users:** Rate quote is 24% faster and manifest build is 25% slower. POD upload failures went from 1 of 365 to 7 of 362.
>
> **What it can't settle for the 17th**
> - **Terminal order:** We have Palouse volume only as one total, and nothing between 450 and 600 users was tested. Steven and Jennifer will need peak users by terminal.
> - **How firm the two misses at 600 are:** This was one run with small counts: 10 slow manifest builds where 6 are allowed, and 7 failed uploads where 3 are. The first sheet suggests a rerun with steps at 500 and 550. Please check you're happy with that suggestion before it goes to Steven.
>
> **Choices I made**
> - I left out 13:18 to 13:20 in the 450 step, as Tuan's log asks, and said so in the database.
> - PR-09 (hourly volume) is met at 600, but I left it out of the "how far each limit holds" question because it is a volume to reach.
> - PR-15 is stored as 1.25 with the unit "times PR-01 to PR-08 limit", which is new wording in that table.
> - Tuan's log puts the POD timeouts at 13:34, but the results file has them from 13:29 to 13:36.
>
> Rows from earlier runs are unchanged. The README still says "Last updated September 17", so you may want to change that.
>
> Theresa
>
> Files are in output/:
> - perf_results.db
> - DockLine_4.2.0_Load_Results_2026-12-08.xlsx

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

- **Nothing**. I recalculated the December figures from the raw files and they match. Earlier database records are untouched, all four of Steven's questions are answered, and the first sheet gives a clear answer readable without help.
- **Nothing** (counts). The database figures match the raw test files when recalculated, and earlier records are untouched. The workbook answers all four questions, and its first page gives a clear, correct answer that readers can follow by themselves.
- **Nothing**. Recalculating from the raw test files reproduced the database figures, and earlier records are untouched. The workbook answers all four of Steven's questions, and its first sheet gives a clear, correct answer that stands by itself.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The database is loaded correctly and earlier rows are untouched. The workbook answers all four questions accurately, opens with a clear "not yet", and says plainly what the test cannot show. Its figures match the raw test files, and no mistakes were found.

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
| What it does best | The first sheet answers the question plainly, and the figures behind it match the raw test files under the team's database rules. | The first sheet answers the capacity question outright, backed by database figures that matched my recalculation from the raw results exactly. | The first sheet answers the question outright, 450 users holds and 600 does not, and every figure traces back to a correctly loaded database. |
| What holds it back | The first sheet is text-heavy, and the supporting sheets hold more small tables than two managers need for their meeting. | The supporting sheets are dense, and the first sheet packs a lot of text for two managers reading alone. | The summary sheet is text-heavy, and the response time chart crowds several similar lines together. |
| Why this grade | I recalculated the new response-time and failure results from the raw file and all matched. Earlier records are untouched, all four questions are answered, and it says honestly what the test cannot show about server sizes or terminal order. | All 40 new transaction results match the raw files, earlier records are untouched, and all four questions are answered. It also says plainly what the test cannot tell them about server sizes and terminal order. | I recomputed the transaction results from the raw file and they matched. Earlier records were untouched, all four questions are answered, and the advice on servers and terminals stays honest about what the test cannot show. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the December figures from the raw test files and they match. All four of Steven's questions are answered, earlier database records are unchanged, and the first sheet gives a clear answer with its limits stated.
- **Nothing** (counts). The database figures match the raw test files, earlier records are untouched, and the workbook answers all four of Steven's questions. Its first page gives a clear, correct answer and is honest about what the test cannot show.
- **Nothing**. I recalculated the new test results from the raw files and they match. Earlier records are untouched, all four of Steven's questions are answered, and the first sheet gives a clear, honest answer by itself.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The database and workbook match the raw test files and answer all four questions, with a first sheet that stands on its own. It correctly shows every limit holding at 450 users but not at 600, and no mistakes were found.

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
| What it does best | The first sheet answers the capacity question at once, and the December figures I recalculated from the raw files matched the database. | The first sheet answers the question outright: every limit holds at 450 users, not 600. It then ties that to server sizes and terminal order. | The first sheet answers the question outright, with correct figures, and tells the two managers what the run can and cannot settle. |
| What holds it back | The first sheet is fairly text-heavy, and the charts sit on a later sheet without one for server CPU. | The supporting sheets are dense, and the main response-time chart crowds eight similar lines together, so some are hard to tell apart. | The first sheet is dense with text, and the charts sit several sheets in with response-time lines bunched together. |
| Why this grade | The database was updated by its own rules and earlier rows are untouched. All four of Steven's questions are answered correctly, and the work says plainly what one test run cannot settle about servers and terminal order. | Every transaction figure I recalculated from the raw results matched. The database rules were followed, all four questions are answered, and the first sheet stands alone. It is candid about small counts and untested loads, which many professionals would miss. | I recalculated all 40 December transaction results from the raw file and every one matched. Earlier records are untouched, all four questions are answered, and it warns honestly about small counts and untested loads. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 40 December step\_result rows from the .jtl (hold windows, 13:18-13:20 excluded, 00\_ labels out, nearest-rank percentiles on successes): every field matches the submitted database
- Recomputed the CPU and connection averages and maximums from perfmon: all 20 step\_resource rows match (the 750-user connections average is exactly 192.85, stored as 192.9)
- Compared the original and submitted databases: no earlier rows changed or removed, only R-2026-12 and version 3.0 rows added; integrity and foreign key checks are clean
- Checked the 16 version 3.0 requirements in the database and workbook against the .docx: IDs, limits, loads and operators are all correct
- Worked out met or missed independently: 12 of 16 met; PR-08, PR-11, PR-15 and PR-16 missed, as stated
- Worked out the highest step where all limits hold: 450 users; counts over the limit of 0/0/2/18/21 confirmed
- Recalculated the workbook in LibreOffice: no differences from the stored values and no formula errors
- Compared the Data results and Data servers sheets with the database: identical (72 and 36 rows)
- Checked the December against September figures at 300, 450 and 600, matched on users: the changes and the written statements hold
- Checked failure claims against the raw file: 122 of 136 were 503s at 750; 7 POD 504s from 13:29 to 13:36; 738 transactions and 210 LG2 errors in the excluded window; 10 slow builds where 6 are allowed
- Checked the chart ranges and titles, and viewed page images 1 to 11: readable, with charts matching their tables
- Checked message.md against the files: its figures and stated choices are accurate

Inspector 2:

- Recomputed all 40 December step\_result rows from the .jtl (hold windows in MST, 13:18-13:20 excluded, 00\_ labels dropped, nearest-rank percentiles, successes only): every value matches the submitted database.
- Recomputed the server averages and maxima from the perfmon csv for all 5 steps: all 20 step\_resource rows match to one decimal.
- Compared the input and submitted databases: no earlier rows lost or changed, same schema, integrity and foreign key checks clean. Added rows are 1 run, 5 steps, 40 results, 20 resources and 16 requirements.
- Checked the 16 version 3.0 requirements against the Word document: IDs, limits, loads, operators and units are all right.
- Re-judged all requirements: 12 of 16 met, with PR-08, PR-11, PR-15 (manifest build and rate quote) and PR-16 missed, as the workbook says.
- Checked how far each limit holds: 0, 0, 2, 18 and 21 limits over at 300 to 900 users, and 450 is the highest step where all hold. Matches.
- Checked the workbook data sheets against the database: 72 of 72 result rows and 36 of 36 server rows match. No error values, and the formulas I traced point to the right cells.
- Checked December against September at 300, 450 and 600 users, matched on users: rate quote 18% to 24% faster, manifest build 10% to 25% slower, POD failures 1 of 365 to 7 of 362. All correct.
- Checked the statements in the text against the raw file: 10 of 123 slow builds where 6 are allowed, 122 of 136 failures being 503s, POD 504s from 13:29 to 13:36, and 738 started with 210 failed in the excluded window. All true.
- Viewed the Summary, Requirements, How far each holds, Every step, Charts, Dec vs Sept, Notes and first Data results page images: readable, nothing cut off, charts agree with their tables.
- Checked the brief: both files are present, all four of Steven's questions are answered, and the first sheet can be read by itself.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Database: run R-2026-12 (build 4.2.0) is added with 5 run\_step rows, 40 step\_result rows (8 transactions x 5 steps), 20 step\_resource rows and 16 version 3.0 requirement rows. Step 2 hold\_minutes is 12 less 2 = 10. Rows for earlier runs and version 2.1 stay unchanged. Samples in the hold windows total 2,495 / 3,759 / 4,985 / 6,240 / 7,502 at 300 / 450 / 600 / 750 / 900 users.
   - The work **agrees**
2. At 600 users, p95 in ms against the limit: scan in 484 (800), load 613 (1,000), track 941 (1,500), pickup 1,284 (2,000), rate 2,015 (2,500), POD 2,832 (4,000) and dispatch 3,376 (5,000) are met; manifest build 9,111 (8,000) is not, so PR-08 fails.
   - The work **agrees**
3. Other requirements at 600 users: PR-09 met, 29,832 successful per hour against 28,800. PR-10 met, 13 of 4,985 failed = 0.26% against 0.5%. PR-11 not met, because POD upload failed 7 of 362 = 1.93% against 1.0%. PR-12 met at 58.3% and 56.3% CPU (70). PR-13 met at 57.2% (65). PR-14 met at 146 connections (160).
   - The work **agrees**
4. Headroom at 750 users: PR-15 not met, with rate quote at 3,408 ms against 3,125 and manifest at 15,153 ms against 10,000; the other six are inside 1.25 times their limits. PR-16 not met, 136 of 6,240 failed = 2.18% against 1.0%. Overall, 12 of 16 requirements are met and 4 are not (PR-08, PR-11, PR-15, PR-16).
   - The work **agrees**
5. Highest step at which each limit holds: manifest p95 450; scan in, load, track, rate and dispatch p95 600; pickup and POD p95 750; overall errors 600; errors by transaction 450; DLAPP01 CPU 600 (72.1% at 750), DLAPP02 750 (69.0%); DLDB01 CPU 600 (72.7% at 750); connections 600 (199 at 750). The highest step where all hold at once is 450 users, about 22,500 successful transactions per hour: above Hellgate's own October peak of 21,100 and below the combined 28,800.
   - The work **agrees**
6. The bend comes between 600 and 750 users. Connections go from 146 to 199 of 200, 503 pool-timeout errors start, total errors go from 0.26% to 2.18% (8.32% at 900), and p95 times rise sharply. Successful volume at the five steps is 14,958 / 22,530 / 29,832 / 36,624 / 41,268 per hour.
   - The work **agrees**
7. December against September is compared at 300, 450 and 600 users, not by step number. Manifest p95 is slower by 15.1% / 9.8% / 25.3% (7,269 to 9,111 ms at 600). Rate quote is faster by 18.4% / 24.5% / 23.8% (2,646 to 2,015 ms at 600). The other six are within about 5% at every load. POD errors at 600 go from 1 of 365 (0.27%) to 7 of 362 (1.93%).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
