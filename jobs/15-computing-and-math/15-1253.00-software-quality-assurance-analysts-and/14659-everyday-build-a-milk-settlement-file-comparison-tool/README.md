# Build a milk settlement file comparison tool

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14659

> **O\*NET task:** Design or develop automated testing tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a command-line tool that compares old and new milk payment files, reports differences beyond agreed tolerances, and prove it on two sets of files. |
|:---|:---|
| Employer (invented) | Split Rock Dairy Systems, Sioux Falls, SD |
| To hand over | Zip with Python script, settings files, comparison reports, automated checks and a short how-to |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janet Campbell, Producer Payroll Manager, Coteau Ridge Dairy Cooperative, Watertown  
> **To:** Tuan Clark, QA, Split Rock Dairy Systems, Sioux Falls  
> **Cc:** Dylan Yazzie (Split Rock); Logan Powell, Reggie Garza (Coteau Ridge)  
> **Date:** Thursday, December 10, 2026, 8:12 AM  
> **Subject:** Compare tool for the parallel runs
>
> Tuan,
>
> Dylan says you are building our compare tool. We run November final settlement on both PatronPay and DairyLedger on Thursday the 17th. I need the tool by noon Wednesday the 16th.
>
> What it does: takes a PatronPay extract and the DairyLedger export for the same run, compares them producer by producer, and lists every difference we haven't already agreed to live with. The rules we settled on December 4 are in the workbook. Build to those.
>
> Reggie's conditions:
> - Python script, run from the command line on Windows. Our PCs have Python 3.12 and nothing else. No add-on packages, no internet.
> - It will also run overnight from Task Scheduler, so the exit codes matter.
> - Tolerances, deduction codes, crosswalk and the accepted list will change during the parallel. Keep them in settings files Logan can edit in Excel or Notepad. He does not touch code.
>
> Two sets of files are attached to build against. Logan checked the November advance by hand and found nothing beyond the accepted list. We gave up partway through October final. There are real differences in it and I want to see all of them.
>
> Send me one zip with:
> 1. The script and its settings files, loaded with what is in the workbook now
> 2. The report and summary from running both sets
> 3. The automated checks you used to prove it works, so Reggie can rerun them after a change
> 4. A how-to for Logan, one or two pages, Word or PDF: how to run it, how to read the report, how to change the settings
>
> You don't need to chase down why DairyLedger is off in October. I'll send your report to Dylan's developers.
>
> Janet
>
> Attached:
> - Parallel_Compare_Rules.xlsx
> - PatronPay_Extract_Layout_r7.pdf
> - DairyLedger_Settlement_Export_3.1.docx
> - PATRONPAY_20261031_F.DAT and settlement_export_2026-10-31_F.json
> - PATRONPAY_20261115_A.DAT and settlement_export_2026-11-15_A.json

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DairyLedger\_Settlement\_Export\_3.1.docx](inputs/DairyLedger_Settlement_Export_3.1.docx) · Word document, 37 KB
- [PATRONPAY\_20261031\_F.DAT](inputs/PATRONPAY_20261031_F.DAT) · DAT file, 276 KB
- [PATRONPAY\_20261115\_A.DAT](inputs/PATRONPAY_20261115_A.DAT) · DAT file, 95 KB
- [Parallel\_Compare\_Rules.xlsx](inputs/Parallel_Compare_Rules.xlsx) · Excel workbook, 12 KB
- [PatronPay\_Extract\_Layout\_r7.pdf](inputs/PatronPay_Extract_Layout_r7.pdf) · PDF, 6 KB
- [settlement\_export\_2026-10-31\_F.json](inputs/settlement_export_2026-10-31_F.json) · JSON data, 228 KB
- [settlement\_export\_2026-11-15\_A.json](inputs/settlement_export_2026-11-15_A.json) · JSON data, 147 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Compare\_Tool.zip](output/Compare_Tool.zip) · ZIP archive, 160 KB

Covering note. The graders had it too.

> Janet,
>
> The compare tool is ready: `Compare_Tool.zip`, with the script, settings, both sets of results, the checks and Logan's two-page how-to. I tested it on Python 3.12, but not on a Windows PC. Please have Reggie unzip it to `C:\Compare` and run `py checks\run_checks.py` on one of yours before Thursday. It should end with "30 of 30 checks passed".
>
> **Results**
>
> | | November advance | October final |
> |---|---|---|
> | Result | PASS (exit code 0) | FAIL (exit code 1) |
> | DIFFERENCE lines | 0 | 49, across 17 producers |
> | MISSING lines | 0 | 3 |
> | ACCEPTED lines | 7 | 205 |
>
> November agrees with Logan's hand check. I also worked out both sets with a second, separate program, and every line matched. The October report is ready to forward to Dylan's developers.
>
> **Before the 17th**
> 1. **CRD-7656, second stop charge:** Do you want to raise the limit on AD-10 and AD-11? It is 40.00, but the charge was 62.50 on October final (31.25 on the November advance). It will probably show as a DIFFERENCE again on November final. I left the limit as agreed.
> 2. **CRD-8799, ACH sign-up:** Which pay method is right? AD-06 says this producer signed up for ACH on 9/21. In October DairyLedger had ACH and PatronPay had CHECK. On the November advance both have CHECK, so the tool has nothing to report.
> 3. **CRD-3643, no milk in October:** PatronPay shows a \$185.00 health plan deduction and net pay of -185.00. DairyLedger only exports producers with milk, so anyone in this position will show as MISSING IN NEW and fail the run. Under rule 5 that can't be accepted.
>
> **Where the rules were silent, I assumed:**
> - A deduction code that isn't in the settings is reported as a DIFFERENCE and noted in the summary.
> - The tool stops with exit code 2 if a producer appears twice in a file, a settings file has a mistake, or DairyLedger changes its export version.
> - When a run stops, the reason is saved in the output folder, so an overnight failure leaves a record.
> - Each run gets its own file names, so earlier reports are never overwritten.
>
> For overnight runs, Logan has to change the two file names in the Task Scheduler task each time. The how-to covers this.
>
> The zip includes your four data files because the checks use them, so treat it as payroll data.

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

- **Nothing**. The tool follows the agreed rules, and rerunning October gave the same report. November shows only accepted differences, matching the hand check. The settings match the workbook, all 30 checks pass, and the guide is two clear pages.
- **Nothing** (counts). The tool follows every agreed rule, reran with identical October results, and passes its 30 checks. November matches Logan's hand check. Settings match the workbook, and the two-page guide is clear.
- **Nothing**. The tool follows the agreed rules, its settings match the workbook, and all 30 checks passed when rerun. November shows only accepted differences, October's real ones are all listed, and Logan's guide is clear and short.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The compare tool follows every agreed rule: a separate recomputation matched all 257 October lines and all 7 November lines. Settings are editable, all 30 checks pass on rerun, and the two-page guide is clear. No mistakes were found.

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
| What it does best | It applies all thirteen agreed rules correctly, finding every real October difference while the November advance comes out clean, matching Logan's hand check. | It finds exactly the right differences in both runs, matching an independent recalculation line for line, with correct exit codes and clear notes on lapsed or exceeded agreements. | It applies every agreed rule correctly, finds all the real October differences, and backs this with 30 rerunnable checks that pass. |
| What holds it back | The overnight task needs its two file names retyped for each run, and October's related lines are not grouped by likely cause. | The overnight task needs its two file names edited by hand for every run, and the checks were only shown running on Linux, not Windows. | The overnight task needs its file names edited by hand for each run, and no short cover note sums up the October findings. |
| Why this grade | I reran the tool and recounted the October money and milk differences separately; the counts agreed. Its 30 checks pass, settings mistakes are caught by file and line, and the two-page guide suits someone who avoids code. | Every requested piece is there and works. I recomputed both comparisons separately and got the same 257 and 7 lines. The settings survive Excel editing, all 30 checks rerun cleanly, and the two-page guide is plain and usable. | The tool ran cleanly, reproduced its own reports and matched my separate count on the main fields. November passes as Logan found. Settings mistakes are caught and named, and the two-page guide is usable by a non-programmer. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The tool follows the agreed rules. A separate recalculation of both file sets matched every reported line, all 30 checks passed when rerun, and the settings and how-to are clear enough for Logan to use.
- **Nothing** (counts). The tool follows the agreed rules. My own separate comparison gave the same 257 October and 7 November lines, all 30 checks passed when rerun, and everything requested is included, with a clear two-page guide.
- **Nothing**. The tool follows every agreed rule, its results reproduce exactly, and my separate spot count agreed. All 30 checks pass, the guide is clear, and the message honestly says it still needs a quick run on a Windows PC.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The tool follows every agreed rule. A separate recalculation gave the same 257 October and 7 November lines, and all 30 checks rerun cleanly. The guide is clear, and the message openly says it was not tested on Windows. No mistakes were found.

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
| What it does best | It applies all thirteen agreed rules exactly, and an independent recalculation matched every reported line on both October and November. | It follows every agreed rule, reproduces Logan's clean November result, and lists all 49 October differences and three missing producers. | Every reported difference in both data sets matches an independent recalculation, and bad files or settings stop the run with a clear, saved reason. |
| What holds it back | It was not tried on a Windows PC, and someone must edit file names in Task Scheduler before each overnight run. | It was not tested on a Windows PC, and overnight runs need the file names edited by hand each time. | It was never run on a Windows PC, and overnight runs need the file names edited by hand each time. |
| Why this grade | The tool runs, gives correct results on both sets, handles bad files and settings safely, includes 30 rerunnable checks and a clear two-page guide, and warns the manager about issues likely to affect the 17th. | The tool works as agreed, all 30 checks passed when rerun, and bad files or settings stop it with clear reasons. The message also raises three real payroll questions before the 17th. Few professionals would deliver this much care. | My own recalculation found exactly the same differences in both runs. The tool follows the agreed rules, its 30 checks pass, the guide is short and usable, and the message raises the decisions Janet must make. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote a separate compare from the workbook, PDF layout and DOCX spec. October gave 257 lines (49 DIFFERENCE, 3 MISSING, 205 ACCEPTED) and November 7 ACCEPTED. Every line, value, difference, status and accepted ID matches the delivered reports.
- Summary counts: 6 zero-activity patrons in October and 4 in November agree with my count. DIFFERENCE lines cover 17 producers, as the message says.
- Re-ran the script on the October files with Python 3.12: exit code 1, and a report byte-identical to the one delivered.
- Ran the supplied checks on Python 3.12: 30 of 30 passed. Read the check code and it tests what each line claims.
- Compared the settings CSVs with the workbook by eye (fields, deduction codes, crosswalk, accepted list): all entries and tolerances match. The live settings and the checks' copy are identical.
- The four data files in the zip are byte-identical to the inputs.
- Read the script against rules 1 to 13: control totals, same-run check, matching, names, hauling sign, SCC scaling, deduction roll-up, accepted logic, sort order, summary and exit codes. No departures found.
- Checked the message's points on CRD-7656 (62.50 and 31.25 against the 40.00 limit), CRD-8799 (CHECK on both sides in November, AD-06 expired 9/30) and CRD-3643 (185.00 health plan, net -185.00): all true in the files.
- Rendered the how-to: two pages, readable. Its commands, exit codes, October example and settings instructions match how the tool behaves.
- All four requested items are in the zip: script with settings, both sets of results, checks, and how-to.

Inspector 2:

- Wrote a separate compare from the rules workbook, the layout PDF and the export doc, then ran it on both sets. October: 257 lines (49 DIFFERENCE, 2 MISSING IN NEW, 1 MISSING IN OLD, 205 ACCEPTED). November: 7 ACCEPTED. Every line, value and accepted ID matches the submitted reports.
- Recomputed the control totals for all four input files. All balance, and the pounds and net totals match the summaries.
- Ran compare\_runs.py on both sets. Exit codes were 1 (October) and 0 (November), and the reports are byte-identical to those in results/.
- Ran checks/run\_checks.py on Python 3.13 on Linux: 30 of 30 passed in about 9 seconds. Not run on Windows, which the message also says.
- Read the check script. The checks run the real script and cover tolerance edges, control totals, missing producers, accepted limits and dates, exit codes and settings mistakes.
- Compared the four settings CSVs with the workbook tabs. All fields, tolerances, codes, crosswalk entries and accepted entries match.
- Changed the settings: raised the AD-10/AD-11 limits, added AD-12 entries, and tried a semicolon file and a UTF-16 file. Good edits took effect, and bad files stopped with exit 2 and a clear reason.
- Ran mismatched files (October final against November advance). It stopped with exit 2, named the run type and period mismatches, and wrote no report.
- Checked the message's claims on CRD-7656 (62.50 and 31.25), CRD-8799 pay methods, CRD-3643 (-185.00 health plan) and 17 producers. All are true in the files.
- Rendered the how-to. It is two pages, readable, with nothing cut off, and its commands, example figures and exit codes match the tool.
- Checked the zip contents against the four items requested. All are present, and the data copies are identical to the inputs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. October final population: 222 PatronPay producers, 215 DairyLedger producers, 214 matched after the 8-row crosswalk, 6 zero-activity patrons skipped, 2 missing in new (CRD-6940, net 27,272.72; CRD-3643, zero pounds but net -185.00 from a deduction), 1 missing in old (CRD-8601, net 8,897.25). All four files pass their control totals.
   - The work **agrees**
2. October final result: 49 DIFFERENCE lines plus 3 MISSING lines, 205 ACCEPTED lines, FAIL, exit code 1.
   - The work **agrees**
3. October DIFFERENCE lines by field: NET 13, SCC\_ADJ 6, GROSS 6, HAULING 6, DEDUCT\_TOTAL 3, DED:ASSIGN 2, and 1 each for NAME, ROUTE, PAY\_METHOD, POUNDS, BF\_VALUE, PROT\_VALUE, OSOL\_VALUE, PPD\_VALUE, DED:CAPRET, DED:MKTFEE, DED:PROMO, DED:MISC, DED:STORE. ACCEPTED: OSOL\_VALUE 91, GROSS 55, NET 55, NAME 2, HAULING 1, ROUTE 1.
   - The work **agrees**
4. November advance result: 222 old, 218 new, 218 matched, 4 zero-activity, no DIFFERENCE or MISSING lines, 7 ACCEPTED lines (HAULING 2, NET 2, NAME 2, ROUTE 1), PASS, exit code 0. Agrees with the hand check in the brief.
   - The work **agrees**
5. Accepted-list limits apply: CRD-8799 PAY\_METHOD is a DIFFERENCE in October because AD-06 was valid only through 9/30/2026. CRD-7656 HAULING (+62.50) and NET (-62.49) are DIFFERENCE because they exceed the 40.00 maximum, while its November differences (31.25 and -31.26) are ACCEPTED.
   - The work **agrees**
6. Differences exactly at tolerance are matches: 41 such values in October and 15 in November. Binary floating point without rounding misjudges 13 and 4 comparisons, so decimal arithmetic or equivalent rounding is needed to reach the counts above.
   - The work **agrees**
7. October totals old / new: pounds 124,179,417 / 124,022,037; gross 24,801,495.20 / 24,772,065.47; hauling 720,780.60 / 719,689.84; deductions 10,218,317.50 / 10,203,448.95; net 13,862,397.10 / 13,848,926.68.
   - The work **agrees**
8. November totals old / new: pounds 61,279,180 both; gross 9,927,227.12 / 9,927,227.08; hauling 355,419.27 / 355,464.93; deductions 101,405.78 / 101,405.98; net 9,470,402.07 / 9,470,356.17.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
