# Write a replacement IC25 estimation program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › everyday assignment for O\*NET task 16257

> **O\*NET task:** Develop or implement data analysis algorithms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a program that estimates IC25 and IC50 with bootstrap limits for aquatic toxicity tests, check it against old printouts, and run July's 14 tests. |
|:---|:---|
| Employer (invented) | Duck Creek Aquatic Toxicology, Inc., Cincinnati, OH |
| To hand over | R or Python program, July results CSV, and validation comparison table |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-2026-0418**  
> **Opened:** Mon Aug 10, 2026, 8:52 am  
> **From:** Brenda Johnson, QA Manager, Duck Creek Aquatic Toxicology (b.johnson@duckcreektox.com)  
> **Queue:** Biostatistics  
> **Needed by:** Fri Aug 14  
> **Subject:** Replacement for LININT (IC25s)
>
> Hi there! So the old DOS PC finally quit for good, and LININT went with it. That was our only way to get IC25s and IC50s, and the July chronics are sitting here waiting. Sorry, I know it's Monday.
>
> Could you write us a replacement? R or Python, whichever you like, both are on the lab PC. Wei will be the one running it, from the command line, pointed at a folder with the monthly export in it. It needs to work on August's export too without anyone opening the code. The method is in SOP DA-07, which Sam just updated.
>
> What I need back:
>
> 1. The program (.R or .py), with a few lines at the top on how to run it.
> 2. July results as a .csv in Wei's LIMS import layout, all 14 JUL26 tests. Just July in that one please, the import chokes on old test numbers.
> 3. The section 7 comparison against the old printouts, .csv or .xlsx, for the six CHECK tests. This goes in my software file, so old value, new value and pass/fail for each.
>
> Oh, and Jose says the Ballard Ceriodaphnia looked puny this round (bad food lot, he thinks). Run it like the rest and let the acceptability check say what it says. I'll sort out the retest with Ballard.
>
> Judy already has the two Millgrove controls for her water review, so nothing to do there beyond what the SOP says.
>
> Attached: SOP, the three export files, Wei's field notes, the import layout, old printouts.
>
> Thank you!! You're saving my week.  
> Brenda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LIMS\_import\_layout.xlsx](inputs/LIMS_import_layout.xlsx) · Excel workbook, 6 KB
- [SOP\_DA-07\_ICp\_estimates.docx](inputs/SOP_DA-07_ICp_estimates.docx) · Word document, 39 KB
- [cdubia\_repro.csv](inputs/cdubia_repro.csv) · CSV table, 25 KB
- [export\_notes.txt](inputs/export_notes.txt) · text, 2 KB
- [fathead\_growth.csv](inputs/fathead_growth.csv) · CSV table, 8 KB
- [old\_program\_printouts.txt](inputs/old_program_printouts.txt) · text, 8 KB
- [tests.csv](inputs/tests.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [icp\_da07.py](output/icp_da07.py) · Python code, 28 KB
- [JUL26\_ICp\_detail.txt](output/JUL26_ICp_detail.txt) · text, 21 KB
- [JUL26\_LIMS\_import.csv](output/JUL26_LIMS_import.csv) · CSV table, 2 KB
- [Section7\_comparison\_DCICP\_1.0.xlsx](output/Section7_comparison_DCICP_1.0.xlsx) · Excel workbook, 10 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Brenda,
>
> The LININT replacement is ready and meets section 7. All 72 comparisons on the six CHECK tests pass. The IC25s and IC50s match the old printouts to the fourth decimal, and the largest confidence limit difference is 2.4% against the 10% allowed.
>
> All 14 July tests are calculated, and 13 pass acceptability.
>
> | Test | IC25 | IC50 | TUc | Acceptability |
> |---|---|---|---|---|
> | DC26-0699C, NaCl (g/L) | 0.819 | 1.32 | – | PASS |
> | DC26-0699F, NaCl (g/L) | 2.61 | 3.86 | – | PASS |
> | DC26-0702C, Harlow Run | 43.1% | 76.9% | 2.3 | PASS |
> | DC26-0702F, Harlow Run | > 100% | > 100% | &lt; 1.0 | PASS |
> | DC26-0705C, Millgrove | 72.5% | > 100% | 1.4 | PASS |
> | DC26-0705F, Millgrove | > 100% | > 100% | &lt; 1.0 | PASS |
> | DC26-0711C, Dunmore | &lt; 6.25% | &lt; 6.25% | > 16.0 | PASS |
> | DC26-0711F, Dunmore | 17.6% | 26.5% | 5.7 | PASS |
> | DC26-0714C, Tri-Creek | 47.6% | > 100% | 2.1 | PASS |
> | DC26-0714F, Tri-Creek | 63.8% | > 100% | 1.6 | PASS |
> | DC26-0720C, Ballard | 50.0% | 86.9% | 2.0 | **FAIL** |
> | DC26-0720F, Ballard | 30.8% | 53.1% | 3.2 | PASS |
> | DC26-0723C, Orchard Fork | > 100% | > 100% | &lt; 1.0 | PASS |
> | DC26-0723F, Orchard Fork | > 100% | > 100% | &lt; 1.0 | PASS |
>
> **Please look at these**
> - **Ballard Ceriodaphnia:** the control averaged 13.75 young per surviving female, and the limit is 15. Control survival was exactly 80%, which just passes. The row is in the import file marked FAIL, so hold it if you don't want it loaded yet.
> - **Dunmore Ceriodaphnia:** both estimates fall below the lowest concentration tested, so they are reported as "&lt;" under the new section 5 rule. LININT would have printed 3.1% and 6.2%.
> - **Tri-Creek Ceriodaphnia:** the IC25 lower limit (36.1%) came out a little high. With 300 other seeds it was mostly 30% to 35%. I kept the preset seed rather than pick one. The IC25 itself doesn't depend on the seed.
> - **What section 7 doesn't cover:** none of the six CHECK tests has a "&lt;" result, a receiving water control, or a lost cup or chamber. July has all of these, so I checked the July results with a separate calculation, and they agreed.
>
> **Before Wei uses it**
> - **Run the comparison once on the lab PC.** I ran it on a different computer with Python 3.13. The numbers should match mine exactly. This also puts your own run date on the record, because my clock reads 2026-12-11. The program writes this comparison as a .csv; I formatted the .xlsx from it.
> - **Check the first import.** The columns match Wei's layout, but I couldn't test it in the LIMS itself.
>
> For August, Wei points the program at the new folder. It needs Python 3.6 or later and no added packages. It never puts CHECK tests in the import file, and it names any test it can't calculate. If an export holds two months, it stops and asks which one. The instructions, and how I read the SOP where it was silent, are at the top of the program.
>
> I also included a printout for each July test, like the old LININT ones. The import file rounds to 3 figures, and section 7 will need four decimals next time you change software.
>
> Files are in output/:
> - icp_da07.py
> - JUL26_LIMS_import.csv
> - Section7_comparison_DCICP_1.0.xlsx
> - JUL26_ICp_detail.txt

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

- **Nothing**. I reran the program and it reproduced the July file exactly. It follows the lab's written method, matches all 72 old results within limits, covers all 14 July tests, and correctly fails the Ballard test.
- **Nothing** (counts). The program runs as described and reproduces the July file exactly. A separate recalculation agreed on all 20 tests, every comparison with the old printouts passes, and the weak Ballard test is correctly marked as failing.
- **Nothing**. The program runs, reproduces the submitted July results, and works on a mock August export. An independent recalculation agreed. All six old tests match within the lab's limits, and the Ballard failure is correctly flagged.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The program runs as delivered, follows the lab's written method, and reproduces all six old printouts. The July import file is correct for all 14 tests, including the one failed acceptability check. No mistakes were found.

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
| What it does best | The program follows the lab's written method exactly, reruns cleanly to the same July file, and matches all 72 old-printout values within the allowed limits. | The program follows every SOP rule, reruns to identical July results, and matches the old printouts on all 72 comparisons. | The program follows the SOP exactly, reruns cleanly from one command, and matches all 72 filed old values within the allowed limits. |
| What holds it back | No short cover note tells Brenda the headline July results, such as the Ballard failure; she must find them in the files. | No short cover note tells Brenda the headline results, such as the Ballard failure or the Dunmore result below the lowest concentration. | No short cover note tells Brenda the headline July results, such as the Ballard failure or Dunmore's results below the tested range. |
| Why this grade | All three requested items are delivered, correct and ready to use. The program ran first time, handles future months and bad data without code edits, and the comparison file openly states which rules it does not test. | I ran the program and recalculated July independently; the estimates matched. It handles males, lost cups, the correct control and new months without code edits, and the comparison file is ready to sign. Most professionals would leave small errors. | I ran the program and it reproduced the July import file exactly. It needs no extra packages, handles awkward data and future months, and the comparison file is ready to sign and honest about what it does not test. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the program and got the same July import file and 72 passes out of 72 against the old printouts. It follows the lab's written method and import layout, and the failed Ballard test is clearly marked.
- **Nothing** (counts). The program ran cleanly here and reproduced the July file exactly. All 14 tests are in the required layout, all 72 comparisons with the old printouts pass, and the failed Ballard control is marked as asked.
- **Nothing**. The program runs on the supplied files, reproduces the July import file exactly and follows the lab's written method. It matches all six old printouts within the limits, and the Ballard test is correctly marked as failing.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program runs as described, follows the lab's written method, and reproduces all six old printouts within the allowed limits. All 14 July results held up when recalculated separately, and the one failing test is correctly flagged. No mistakes were found.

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
| What it does best | The program follows the lab's procedure exactly, reruns to identical July results, and matches all 72 filed comparison values within the allowed limits. | The program follows every SOP rule, reproduces all 72 old results within limits, and runs from the command line without added packages. | All 14 July estimates and limits hold up on independent recalculation, and the program reproduces every old printout within the procedure's tolerances. |
| What holds it back | The run date reads December, so the lab must rerun the comparison on its own PC before filing it. | The program writes the section 7 comparison as a plain CSV, so the formatted workbook has to be rebuilt by hand after a rerun. | The program writes the comparison as a plain file, so the formatted workbook for the software record must be rebuilt by hand after a rerun. |
| Why this grade | Everything requested is there and works when rerun. The tricky rules are handled correctly, the failed Ballard test is flagged, and the message says plainly what the comparison does not prove. Most professionals would deliver less. | I reran it and got identical July results and a full pass against the old printouts. It handles the awkward cases correctly, guards against bad data, and tells the manager plainly what needs her attention. | The program ran first time, gave correct results and follows every rule in the lab's procedure. It handles future months safely, and the message flags the failed test and what the comparison does not prove. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 20 tests independently from SOP DA-07 (responses, replicate-weighted smoothing, IC25/IC50): means, smoothed means and estimates all match the submission
- Ran independent bootstraps with 40 seeds per test: submitted limits are consistent with them; only the Tri-Creek C. dubia IC25 lower limit sits high, and the message says so
- Ran the program on 300 other seeds for Tri-Creek: 92% of the lower limits fall between 30 and 35, as the message says
- Re-ran icp\_da07.py on inputs/: the LIMS import file is reproduced exactly, and the detail file matches apart from the run date
- Re-ran the section 7 check: 72 of 72 pass, every old and new value in the .xlsx matches, and the largest limit difference is 2.4%
- Checked the import file against layout PE-2: 25 columns in order, decimals, significant figures, qualifiers, TUc reversal, blank TUc for REF, and 14 July tests only
- Checked acceptability for every control: only DC26-0720C fails (13.75 young per surviving female); its 80% survival passes
- Checked special cases: receiving water control for Millgrove, males, lost cup, lost pan, 9 and 11 fish loaded, and '&lt;' results for Dunmore; all follow the SOP
- Ran a mock August export in a folder with a space in its name, with no CHECK tests, an added concentration, a lost chamber and a blank pan weight: it ran correctly and named the test it could not calculate
- Shuffled the row order: results did not change
- Tried to send CHECK tests to the import file: the program refused
- Looked at the workbook page images for the Summary and first Comparison page: legible, nothing cut off

Inspector 2:

- Wrote a separate calculation (PAV smoothing, interpolation, own random generator): all 14 July and 6 CHECK means, smoothed means, IC25s and IC50s agree with the submission
- Ran 20 independent 1,000-resample bootstraps per test: every reported July limit falls in or close to the expected spread. The Tri-Creek C IC25 lower limit (36.1) is slightly high, and the message says so
- Reran icp\_da07.py on inputs/: the LIMS csv is byte-identical and the detail file is the same apart from any run date
- Reran the section 7 check: 72 of 72 pass, largest limit difference 2.4%. Workbook old values match the printouts
- Recomputed acceptability: only Ballard C fails (13.75 young per surviving female, survival exactly 80%). Millgrove correctly uses the RW control
- Checked males, lost cup, lost pan, dead females, zero-survivor chambers, and 9 and 11 fish loadings: all handled as SOP section 2 says
- Checked LIMS columns, order, rounding, qualifiers, reversed TUc qualifier, REF blanks and July-only content against layout PE-2: all correct
- Ran a mock August export with 7 concentrations and no CHECK tests: worked without opening the code. A two-month export stops and asks for --batch, and --batch works
- Tested the claim about 300 other seeds for Tri-Creek C: 277 of 300 lower limits fall between 30 and 35, so the claim holds
- Viewed all three workbook page images: readable, with nothing cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CHECK tests reproduce the printouts: smoothed means and IC25/IC50 to 0.0001, limits within 10%, all > flags match. IC25: 0388C 42.5481, 0388F 76.6793, 0512C 42.1909, 0647F 27.3969, 0093C >100, 0118C 0.8503. IC50: 74.8333, >100, 70.1417, 54.0225, >100, 1.2594.
   - The work **agrees**
2. July IC25 (weighted pool-adjacent-violators smoothing including the control, then linear interpolation): 0699C 0.819 g/L, 0699F 2.61 g/L, 0702C 43.1, 0702F >100, 0705C 72.5, 0705F >100, 0711C &lt;6.25 (interpolated 3.10), 0711F 17.6, 0714C 47.6, 0714F 63.8, 0720C 50.0, 0720F 30.8, 0723C >100, 0723F >100 (% effluent).
   - The work **agrees**
3. July IC50: 0699C 1.32 g/L, 0699F 3.86 g/L, 0702C 76.9, 0711C &lt;6.25 (interpolated 6.20), 0711F 26.5, 0720C 86.9, 0720F 53.1; all other July tests >100.
   - The work **agrees**
4. Approximate 95% limits for IC25 (vary by seed): 0702C 27-57, 0705C 54-85, 0711F 15-20.5, 0714C about 28-35 to 78-83, 0714F 53-72, 0720C &lt;6.25 to about 68, 0720F 25-36, 0699C 0.68-1.01, 0699F 2.2-2.9. Where IC25 is >100 the upper limit is >100 and the lower is about 93 (0702F), >100 (0705F), 67 (0723C), 92 (0723F). 0711C IC25 limits both &lt;6.25; its IC50 limits &lt;6.25 to about 9.0.
   - The work **agrees**
5. DC26-0720C is the only July test to fail acceptability: control mean 13.75 young per surviving female against 15. Survival is 80% and three-brood females 75%, both passing. Estimates are still given and marked FAIL.
   - The work **agrees**
6. Millgrove tests (0705C, 0705F) use the RW control because the dilution water is RW: control means 21.2 young and 0.502 mg. The LAB control rows are left out.
   - The work **agrees**
7. Replicate handling: males and lost cups dropped (0714C n = 9, 9, 10, 10, 9, 10), dead females kept, 0723F 12.5% chamber D dropped (n = 3), biomass divided by fish loaded (0714F control C by 9, 50% A by 11), chambers with no survivors set to 0.
   - The work **agrees**
8. TUc = 100/IC25 for effluents: 0702C 2.3, 0705C 1.4, 0711C >16.0, 0711F 5.7, 0714C 2.1, 0714F 1.6, 0720C 2.0, 0720F 3.2; &lt;1.0 where IC25 is >100; blank for the two NaCl tests.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
