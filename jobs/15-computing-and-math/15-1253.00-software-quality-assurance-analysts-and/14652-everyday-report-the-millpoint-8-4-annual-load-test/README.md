# Report the MillPoint 8.4 annual load test

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14652

> **O\*NET task:** Install, maintain, or use software testing programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Process two JMeter load test runs of a tax payment portal and write the contractual performance test report and results workbook for the client tax bureau. |
|:---|:---|
| Employer (invented) | Fallowfield Municipal Software, Inc., Pittsburgh, PA |
| To hand over | Performance test report (Word or PDF) and Excel results workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janice Thomas, Deputy Director, Three Runs Joint Tax Bureau <jthomas@threerunstax.org>  
> **To:** Ama Yang, Quality Assurance, Fallowfield Municipal Software <ayang@fallowfieldmunicipal.com>  
> **Cc:** Tyrone Rodriguez  
> **Date:** Thursday, June 18, 2026, 3:42 PM  
> **Subject:** MillPoint 8.4 annual performance test: report due Monday, June 22, noon
>
> Ms. Yang,
>
> Mr. Rodriguez tells me the JMeter runs on MillPoint 8.4 were finished on June 16 and 17, and that you are writing the report. He says the result files, the JMeter plan, the run log, the server counters and the environment sheet are in your project folder. I have attached Schedule C of our agreement and last year's report for 8.2.
>
> Please send me by noon on Monday, June 22:
>
> 1. The performance test report, as a Word document or PDF, with everything listed in C-8.
> 2. The results workbook, in Excel.
>
> I will take the report to Donna Jackson, our Director, that afternoon, and she takes it to the Bureau's board on Wednesday, June 24. We mail 41,212 bills on July 1. The board members are not technical people. They will read the first page, so it must make sense to them without help. Our IT contractor will read the rest and will check your figures against the result files.
>
> Please keep to the following.
>
> - Measure as C-7 says, for both runs, and state which minutes were counted. In 2024 I had to ask twice.
> - "Met" or "Not met" for each requirement. I do not want "substantially met" or "met with observations."
> - If something was not met, say so at the top and say what it would mean for a taxpayer trying to view or pay a bill.
> - Where the evidence shows a cause, give it and show the evidence. Where it does not, say that.
> - Do not give a date for a correction unless somebody at Fallowfield has actually set one.
>
> Use the transaction codes and names from C-2 so that the two years can be read side by side.
>
> Janice Thomas  
> Deputy Director  
> Three Runs Joint Tax Bureau, Pittsburgh, PA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MP82\_Performance\_Test\_Report\_2025.pdf](inputs/MP82_Performance_Test_Report_2025.pdf) · PDF, 62 KB
- [MP84\_environment.xlsx](inputs/MP84_environment.xlsx) · Excel workbook, 8 KB
- [MP84\_jmeter\_results.zip](inputs/MP84_jmeter_results.zip) · ZIP archive, 1.2 MB
- [MP84\_peak\_step.jmx](inputs/MP84_peak_step.jmx) · JMX file, 54 KB
- [MP84\_run\_log.txt](inputs/MP84_run_log.txt) · text, 4 KB
- [MP84\_server\_counters.csv](inputs/MP84_server_counters.csv) · CSV table, 33 KB
- [Schedule\_C\_Annual\_Performance\_Test.pdf](inputs/Schedule_C_Annual_Performance_Test.pdf) · PDF, 54 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MP84\_Performance\_Test\_Report\_2026.pdf](output/MP84_Performance_Test_Report_2026.pdf) · PDF, 669 KB
- [MP84\_Performance\_Test\_Results\_2026.xlsx](output/MP84_Performance_Test_Results_2026.xlsx) · Excel workbook, 107 KB

MP84\_Performance\_Test\_Report\_2026.pdf (the first 2 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="MP84_Performance_Test_Report_2026.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MP84_Performance_Test_Report_2026.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Thomas,
>
> The performance test report (PDF, 8 pages) and the results workbook (Excel) are attached. **MillPoint 8.4 does not meet Schedule C.** C-1, C-3 and C-4 were met. C-2, C-5 and C-6 were not.
>
> **Not met**
>
> | Requirement | Measured | Limit |
> |---|---|---|
> | C-2 Response time | View bill, 4.71 s | 4.00 s |
> | C-5 150 percent load | View bill, 14.88 s | 6.00 s |
> | | Online receipt, 13.06 s | 6.00 s |
> | | Counter receipt, 12.74 s | 6.00 s |
> | | Failed transactions, 1.92% | 1.00% |
> | C-6 Servers | DOC1 processor, 73.3% average | 70% |
>
> **For a taxpayer**
> - **300 online at once:** every bill opened, but about 1 in 9 took longer than 4 seconds.
> - **450 online at once:** bills typically took about 12 seconds, and about 1 in 12 requests was refused. All payments were accepted, but about 1 in 11 online receipts was then refused.
>
> **Cause:** DOC1, the server that makes the PDF bills and receipts, runs short of processor capacity. The evidence does not settle whether the new two-page bill or the upgraded PDF software is responsible. The report says so.
>
> **Minutes counted**
> - **Measured hour:** June 16, 10:10 to 11:10 a.m.
> - **150 percent load:** June 17, 10:25 to 10:40 a.m.
>
> **Before Wednesday's meeting**
> - **No correction date.** As of June 18, Fallowfield had not decided on or scheduled a correction. After one is made, C-9 requires all six requirements to be tested again.
> - **The June 27 upgrade comes first.** Production stays on 8.2.6 until then, and you mail on July 1. Version 8.2.6 was not part of this test; last year's passing test was on an earlier build, 8.2.3.
> - **Some failures were not MillPoint's fault.** In the measured hour, 15 came from a fault in our test's own check and 4 from a restart of the payment simulator. All 19 are counted, as C-7(e) requires.
>
> **For your IT contractor:** section 9 gives the exact time bounds and method for checking our figures against the result files. The 2025 figures are copied from last year's report, because I did not have last year's result files.
>
> The report is dated June 22 and names no reviewer, because I have no record of a review. Last year's report named one.
>
> Ama Yang  
> Quality Assurance, Fallowfield Municipal Software
>
> Files are in output/:
> - MP84_Performance_Test_Report_2026.pdf
> - MP84_Performance_Test_Results_2026.xlsx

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

- **Nothing**. The figures I recalculated from the raw test files match the report. The first page states plainly what failed and what it means for taxpayers, everything the agreement lists is there, and no repair date is invented.
- **Nothing** (counts). I recalculated the response times and failure counts from the raw test files and they match. The first page is plain, says clearly what failed and what taxpayers would see, and everything the agreement requires is there.
- **Nothing**. I recalculated the main figures from the raw test files and they matched. The first page states the failure plainly, says what it means for taxpayers, and gives no invented correction date. Everything the agreement requires is there.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report says plainly that the software failed its test, what that means for taxpayers, and how far the evidence explains the cause. Its figures match the raw test files when recalculated, the workbook supports them, and no mistakes were found.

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
| What it does best | Every response time and failure count I recomputed from the raw result files matches, and the first page explains the failure in terms a taxpayer would understand. | Every response-time and failure figure reproduces from the raw result files, and the cause is argued from evidence with its limits plainly stated. | Every figure I recalculated from the raw result files matched, and the first page tells board members plainly what failed and what taxpayers would experience. |
| What holds it back | The later pages are dense, and workbook percentiles are pasted values, so the contractor must return to the raw files to recompute them. | Workbook response times are pasted values rather than live calculations, and the later pages are dense for anyone but the IT contractor. | The first page notes the June 27 go-live and July 1 mailing without spelling out the risk or the Bureau's choices. |
| Why this grade | It gives a plain "does not meet" verdict, measures exactly as the contract says, and traces the slowdown to one overloaded server. It admits what the test cannot prove and invents no repair date. | The first page tells a lay board plainly that the test failed and what taxpayers would experience. The figures match the raw files, every contract item is covered, and it neither softens results nor invents a fix date. | It measures exactly as the contract says, gives a blunt pass or fail for each requirement, explains the cause with evidence, admits what is unproven, and its figures match the raw files. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The figures I recalculated from the raw test files match the report. The first page gives a plain verdict and what it means for taxpayers, and everything the contract asks for is there.
- **Nothing** (counts). I recomputed the response times, failures and server averages from the raw files and they match. The first page gives the board a clear result and what it means for taxpayers, and everything the contract asks for is there.
- **Nothing**. The response times, failure counts and server averages I recalculated from the raw test files match the report. Page one gives the failed result plainly, with its effect on taxpayers, and everything the agreement asks for is there.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The report correctly says the software fails the agreement's test, explains plainly what that means for taxpayers, and shows the evidence for the cause without overclaiming. Its figures match the raw result files, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every response time and failure count I recomputed matches the result files, and page one gives the board a plain, unhedged verdict. | Figures recompute exactly from the raw result files, and the first page tells a lay board plainly what failed and what taxpayers would experience. | Every figure I recalculated from the raw result files matches, and the first page tells board members plainly what failed and what taxpayers would experience. |
| What holds it back | Page one lists the June 27 go-live and July 1 mailing without spelling out the decision the board now faces. | The risk of putting a failing version into service days before mailing is left for the reader to infer on page one. | The later pages are dense, and the first page leaves readers to work out for themselves the risk of upgrading days before the mailing. |
| Why this grade | The figures match the raw files, every item the contract lists is present, failures are stated plainly with their effect on taxpayers, and the cause is proven only as far as the evidence allows. Few professionals deliver this completely. | Every contract item is covered with clear met or not met verdicts. Response times and failure counts I recalculated matched. The cause is evidenced without overclaiming, no correction date is invented, and the contractor can check everything. | It measures exactly as the contract says, gives clear met or not met verdicts, explains the failure with evidence, admits what is unproven, and promises no correction date. Most professionals would slip on at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated run, failed, mean, median, 95th percentile (nearest rank, successes only) and longest for all 11 transactions in all four counted periods from the .jtl files: every workbook cell matched, and the report tables agree after rounding
- C-1: allThreads is 320 and grpThreads is 300/20 for every transaction in the measured hour; last-session start times and the epoch bounds in Table 13 are correct
- C-3 and C-4: 35 of 31,276 (0.11%), 4 of 2,259 (0.18%) and 1,734 successful T06 all confirmed
- C-5: T04 14.88 s, T07 13.06 s, K03 12.74 s and 214 of 11,118 failed (1.92%) confirmed
- C-6: server averages recalculated from the counters file; DOC1 73.3% processor and DB1 75.7% memory confirmed, as were the averages at the higher loads
- Failed list: all 1,312 rows match the result files by time, transaction, elapsed time and thread; counts by response code agree with Table 5
- Five-minute 95th percentiles behind Figures 1 and 2 recalculated and matched; View bill is over 4.00 s in 11 of 12 intervals and at 4.48 s without the first
- Cause evidence checked: 7,162 against 7,191 PDF requests, 155 and 159 PDFs made per minute, about 11.5 s queue wait, first 503 at 10:22:41, queue peak of 16; all hold
- 2025 figures in Tables 7, 10 and 11 compared with last year's report: copied correctly
- Environment, differences from production, run log facts, think times and text checks traced to the environment sheet, run log and .jmx: all agree
- Plain-language taxpayer statements (1 in 9, 1 in 12, 1 in 11, about 12 seconds, 577 payments accepted) checked against the data: correct
- Workbook formulas scanned: no errors or empty results, and the Met/Not met logic is right
- C-8(a) to (h) and the points in the request checked off: all present, with no correction date invented
- All 8 report page images and the first 12 workbook page images viewed: no overlaps, cut-off text or unreadable charts
- Covering message compared with the report and inputs: consistent

Inspector 2:

- Recalculated all four counted periods (measured hour, 100% repeat, 150%, 200%) from the raw .jtl files: run and failed counts, mean, median, nearest-rank 95th percentile and longest time all match the report tables and workbook.
- Checked the period bounds in epoch milliseconds, the last session start times, and the session counts (300 + 20 throughout the hour; up to 5 over at step edges): all correct.
- C-3 and C-4: 35 of 31,276 (0.11%), 4 of 2,259 payments (0.18%) and 1,734 completed payments all confirmed.
- C-5: 214 of 11,118 failed (1.92%); T04 14.88 s, T07 13.06 s and K03 12.74 s against 6.00 s all confirmed.
- C-6 and Tables 6 and 9: server averages recomputed from the counters CSV match. All rows in the 'Servers by minute' sheet match the CSV for processor and memory.
- Failed transactions by code match the result files. The 'Failed list' sheet matches row for row for the measured hour, 150% and 200%; the 100% repeat matches on count (7).
- First-page plain-language claims confirmed: 1 in 9 bills over 4 s (558 of 4,912), 1 in 12 bills refused, 1 in 11 online receipts refused, 577 payments all accepted.
- Section 8 cause evidence confirmed: 7,162 against 7,191 PDF requests, 155 and 159 made per minute, about 11.5 s queue wait, first 503 at 10:22:41, highest queue 16 in the measured hour.
- Five-minute chart data recomputed: T04 is over 4.00 s in 11 of 12 intervals, and is 4.48 s with the first interval left out, so the claim holds.
- 2025 comparison figures checked against last year's report: all copied correctly, and the changes are right.
- Environment, differences from production, run log facts and JMX claims (think times, which steps check for text) match the inputs.
- Workbook formulas traced: summary results, limits and cross-sheet references point to the right cells.
- Viewed all 8 report pages except where text was enough: charts are readable and agree with the data, with no overlaps.
- C-8(a) to (h) and the requests in the brief are all present. No correction date is invented, and only 'Met' or 'Not met' is used.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overall result: 'Does not meet Schedule C' (C-9). C-1, C-3 and C-4 Met; C-2, C-5 and C-6 Not met. All of C-1 to C-6 must be retested on the corrected system; no correction date exists (run log, June 18).
   - The work **agrees**
2. Measured hour is June 16, 10:10:00 to 11:10:00 EDT (epoch ms 1781619000000 to 1781622600000, by start time): 31,276 transactions, 35 failed = 0.11% (limit 0.50%). 300 + 20 sessions (allThreads 320) throughout.
   - The work **agrees**
3. C-2: T04 View bill 95th percentile is 4.71 s against 4.00 s, Not met (4,912 run, 0 failed, mean 2.86, median 2.63, longest 9.11). The other ten are within limit: T01 1.11, T02 1.94, T03 2.34, T05 1.58, T06 4.99, T07 2.83, T08 0.60, K01 1.29, K02 2.09, K03 2.77.
   - The work **differs, and the work is right**: Only T01, T05, K01 differ: 1.115, 1.585, 1.295 s round half up to 1.12, 1.59, 1.30.
4. C-3 payments: 4 failed of 2,259 (T06 1,738 + K02 521) = 0.18% (limit 0.25%), Met. C-4: 1,734 successful T06 against 1,500, Met. Failures in the hour: T02 code 500 x15, T03 code 200 x15 (test check fault on exempt parcels, still counted), T06 code 504 x4 (simulator restart at 10:47), T01 code 502 x1.
   - The work **agrees**
5. C-5, June 17, 10:25 to 10:40 EDT, 450 + 30 sessions: 11,118 transactions, 214 failed = 1.92% (limit 1.00%). T04 14.88 s (limit 6.00), T07 13.05 (6.00), K03 12.74 (6.00) all over; the rest within. 208 of the 214 are code 503 (T04 145, T07 53, K03 10). Not met.
   - The work **differs, and the work is right**: Only T07 differs: the file gives 13.055 s, which rounds half up to 13.06.
6. C-6: DOC1 averaged 73.3% processor over the measured hour (limit 70%), Not met. Other servers: APP1 45.9, DB1 42.1, WEB2 28.2, WEB1 27.3. Highest memory is DB1 at 75.7% (limit 85%).
   - The work **agrees**
7. Cause: PDF creation on DOC1. At 150% its processor averages 96.6% and the render queue sits at its limit of 30, so requests are refused with 503; only the three PDF transactions suffer. Against 2025, T04 rose from 2.31 to 4.71 s and DOC1 from 35.6% to 73.3% while others barely moved, coinciding with the two-page bill (MP-3302) and document service 3.1.0 (MP-3318). The evidence does not separate those two changes.
   - The work **agrees**
8. For information, 200% load, June 17, 10:45 to 11:00: 14,974 transactions, 1,056 failed = 7.05%; T04 95th percentile 15.13 s, T07 13.28, K03 13.21; no limit applies.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
