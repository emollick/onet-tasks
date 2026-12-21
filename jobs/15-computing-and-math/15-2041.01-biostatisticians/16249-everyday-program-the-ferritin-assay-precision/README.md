# Program the ferritin assay precision analysis

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › everyday assignment for O\*NET task 16249

> **O\*NET task:** Write program code to analyze data with statistical analysis software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write one R or Python program that analyzes a ferritin test's precision and method comparison data, and run it on the first reagent lot. |
|:---|:---|
| Employer (invented) | Allenmoor Reference Laboratories (national clinical reference laboratory), Utica, NY |
| To hand over | R or Python program, Excel results workbook and text run log |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Regina Haddad, Director, Clinical Affairs, Hollis Point Diagnostics, Inc.  
> **To:** Joe Jacobs, Principal Biostatistician <j.jacobs@allenmoorlabs.com>  
> **Cc:** Dakota Schultz, Clinical Data Management <d.schultz@allenmoorlabs.com>  
> **Date:** Monday, November 16, 2026, 9:12 AM  
> **Subject:** HPD-FER-014 ferritin study: analysis program and Lot 1 results
>
> Dear Joe Jacobs,
>
> Testing of the first reagent lot (F2608A) under protocol HPD-FER-014 is complete, and Dakota Schultz released the locked data to us on November 12. On behalf of Hollis Point Diagnostics, I would like to request the statistical analysis program for this study, together with the results for Lot 1.
>
> Please write one program that reads the three data files for a lot and carries out the precision and method comparison analyses in Section 9 of the protocol. The output layout is in the data specification. Testing of Lots 2 and 3 will finish in January, and Leticia Cooper will run the same program here on those files. The lot number and the file locations should therefore be settings she can change without editing the analysis code. She will also review the code for our design history file, so please comment it accordingly.
>
> We do not hold a SAS license. Our validated computer has R 4.4 and Python 3.12, with the usual packages for each; either language is acceptable.
>
> Kindly send us:
>
> 1. The program, as a single .R or .py file
> 2. The Lot 1 results workbook (.xlsx) written by the program
> 3. The Lot 1 run log (.txt) written by the program
>
> We will prepare the figures and the report text ourselves from the workbook, so neither is needed from you.
>
> I attach the protocol sections, the data specification, and the Lot 1 precision, method comparison and deviation log files. We would be grateful to have the package by Friday, November 20.
>
> Yours sincerely,
>
> Regina Haddad  
> Director, Clinical Affairs  
> Hollis Point Diagnostics, Inc.  
> Latham, New York

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HPD-FER-014\_DEVLOG\_F2608A.csv](inputs/HPD-FER-014_DEVLOG_F2608A.csv) · CSV table, 2 KB
- [HPD-FER-014\_Data\_Specification\_v1.1.xlsx](inputs/HPD-FER-014_Data_Specification_v1.1.xlsx) · Excel workbook, 12 KB
- [HPD-FER-014\_MC\_F2608A.csv](inputs/HPD-FER-014_MC_F2608A.csv) · CSV table, 43 KB
- [HPD-FER-014\_PREC\_F2608A.csv](inputs/HPD-FER-014_PREC_F2608A.csv) · CSV table, 30 KB
- [HPD-FER-014\_Protocol\_v2.0\_Sections\_5\_9.pdf](inputs/HPD-FER-014_Protocol_v2.0_Sections_5_9.pdf) · PDF, 48 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HPD-FER-014\_ANALYSIS.py](output/HPD-FER-014_ANALYSIS.py) · Python code, 54 KB
- [HPD-FER-014\_LOG\_F2608A.txt](output/HPD-FER-014_LOG_F2608A.txt) · text, 5 KB
- [HPD-FER-014\_RESULTS\_F2608A.xlsx](output/HPD-FER-014_RESULTS_F2608A.xlsx) · Excel workbook, 20 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Dear Regina,
>
> The analysis program, the Lot 1 results workbook and the Lot 1 run log are ready. Lot 1 (F2608A) meets every acceptance criterion in Section 9.4.
>
> | Characteristic | Lot 1 result | Criterion |
> |---|---|---|
> | Repeatability, P1 | SD 0.400 ng/mL | ≤ 0.60 |
> | Repeatability, P2 to P5 | CV 2.07% to 2.85% | ≤ 3.5% |
> | Within-laboratory, P1 | SD 0.591 ng/mL | ≤ 0.80 |
> | Within-laboratory, P2 to P5 | CV 2.80% to 3.70% | ≤ 5.0% |
> | Evaluable specimens | 113 | ≥ 100 |
> | Slope (95% CI) | 1.015 (1.003 to 1.027) | 0.90 to 1.10 |
> | Bias at 15 ng/mL (95% CI) | 1.02 ng/mL (0.80 to 1.23) | ± 1.5 ng/mL |
> | Bias at 30 ng/mL (95% CI) | 4.1% (3.1 to 5.2) | ± 10% |
> | Bias at 300 ng/mL (95% CI) | 1.8% (0.6 to 2.9) | ± 10% |
>
> **For your report**
> - **Bias:** The candidate reads slightly higher than the comparator. The intercept is 0.79 ng/mL (95% CI 0.55 to 1.04), so the effect matters most at low concentrations.
> - **Precision exclusions:** 394 of 410 results were analyzed. Ten came from the invalidated run on day 7, whose repeat was kept. Four came from the P2/P3 position swap, and two were not reported.
> - **Method comparison exclusions:** 15 of 128 specimens were excluded:
>   - 2 by the deviation log
>   - 3 as repeat subjects
>   - 3 for exceeding 4 hours
>   - 7 for results outside the measuring interval
> - **Replicate screen:** It listed one pair, P4 on day 15 run 2. It was retained, as DV-06 directs.
> - **Log warning:** There is one. The P2 between-run variance was slightly negative and was set to zero, as Section 9.2 specifies.
>
> **For Leticia Cooper**
> - **Running Lots 2 and 3:** The lot and folders can be given on the command line, so the program file does not change between lots. Instructions are at the top of the program. It needs numpy, scipy and openpyxl.
> - **Reading the log:** Please read it after each run. The program stops on data it cannot safely analyze, and it warns about anything that needs a decision.
> - **Workbook values:** They are stored unrounded and displayed to the decimals in the specification.
>
> **Checks made:** I recalculated the Lot 1 statistics with separately written code, and they agreed. I also ran the program on altered copies of the data with missing, duplicate and mislabeled records.
>
> **Not yet tested:** I ran the program under Python 3.13, and only its syntax was checked under 3.12. Please run Lot 1 on your validated computer and compare the result with this workbook before using the program for Lots 2 and 3. The log is dated December 11, 2026, the date of this final run.
>
> **Please confirm before Lots 2 and 3.** The protocol leaves these points open. None affects Lot 1, and each triggers a warning if it occurs.
> 1. If the deviation log excludes a subject's first specimen, may a later specimen from that subject be used? I assumed yes.
> 2. If an EXCLUDE entry names only one replicate of a method comparison specimen, is the whole specimen removed? I assumed yes.
> 3. How should a specimen with no result at all for one method be reported? I exclude it as NORESULT, which adds one row to the DISPOSITION sheet.
>
> Files are in output/:
> - HPD-FER-014_ANALYSIS.py
> - HPD-FER-014_RESULTS_F2608A.xlsx
> - HPD-FER-014_LOG_F2608A.txt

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

- **Nothing**. The program reran cleanly and reproduced the workbook exactly. Exclusions and formulas follow the protocol, a separate regression check agreed, and the lot and folders can be changed without touching the analysis code.
- **Nothing** (counts). The program reruns cleanly and reproduces the delivered results. Exclusions and formulas follow the protocol, and a separate check of the main regression matched. Lot and folders can be changed without touching the code, which is well commented.
- **Nothing**. The program reran cleanly and reproduced the delivered results. A separate check of the method comparison matched, exclusions follow the protocol, and the lot and folders can be changed without touching the analysis code.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The program follows the protocol, reruns to the same Lot 1 workbook, and accepts another lot number and folders without code changes. Independent recalculation matched its exclusions, precision, regression and bias results. No mistakes were found.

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
| What it does best | The program follows the protocol exactly, reruns cleanly for any lot, and its exclusions and regression results matched my independent check. | Follows the protocol's exclusion order and formulas exactly, reproduces on rerun, and guards against bad data in later lots. | It follows the protocol exactly, including unequal cell counts, the zeroed variance component and the full jackknife, and its results reproduce when rerun. |
| What holds it back | The Lot 1 run used Python 3.13 rather than the client's validated 3.12, and nothing in the package points this out. | The run used Python 3.13 rather than the client's validated 3.12, and the interpretation choices sit only in code comments. | The run used Python 3.13, not the client's validated 3.12, and the program's reading of open protocol points sits only in code comments. |
| Why this grade | All three files arrived, the results are right, and the awkward exclusions were handled correctly. The code is well commented, states its interpretations, and warns or stops on bad data, which most professionals would do less thoroughly. | The program ran cleanly, and my independent regression check matched its figures. All three requested files follow the specification. Lot settings change without touching code, and comments, checks and warnings exceed what most professionals would deliver. | All three files arrived, the program reran to identical results, and every tricky exclusion was handled correctly. The next lots need only a changed setting, and the code warns or stops on bad data, which many professionals would omit. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program follows the study protocol, and rerunning it reproduced every number in the workbook. Exclusions are correct, the code is well commented, and lot settings are easy to change. Open questions are flagged and don't affect Lot 1.
- **Nothing** (counts). The program follows the protocol, reruns cleanly and reproduces the workbook. Exclusions match the data and deviation log, and the output layout matches the specification. Lot and folders are settings; open questions affect only later lots.
- **Nothing**. The program follows the protocol, reran cleanly and gave the same acceptance results. The workbook matches the required layout, exclusions are handled properly, and lot and folders are settings. Open questions affect only later lots and are flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program follows the protocol, reruns to the same Lot 1 results, and accepts a new lot without code changes. The exclusions, statistics and pass/fail calls are correct, and the message openly states what is untested or needs confirming. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | The program follows the protocol exactly, gives correct Lot 1 results, and stops or warns clearly when later data look wrong. | The program follows the protocol exactly, handles every data trap correctly, and reproduces the Lot 1 workbook exactly when rerun. | The statistics follow the protocol exactly, and the program guards against bad data while explaining every interpretation for the reviewer. |
| What holds it back | It was run only under Python 3.13, not the client's validated 3.12, so the client must repeat Lot 1 before relying on it. | It was run only under Python 3.13, not the client's validated Python 3.12, so the client must confirm Lot 1 there first. | It was run only under Python 3.13, not the client's validated 3.12, so the client must repeat Lot 1 first. |
| Why this grade | The program reran cleanly, and a separate recalculation matched the regression figures. Exclusions follow the protocol, lots change without code edits, and open questions are stated plainly. Few professionals would check and document this thoroughly. | Every exclusion and statistic matches the protocol, and rerunning the program gave identical numbers. The code is clearly commented, stops or warns on bad data for later lots, and the message openly states assumptions and untested points. | I reran the program and refitted the regression separately; the figures matched. Exclusions and layout follow the protocol, lots change without code edits, and open questions are raised plainly. Most professionals would deliver less checking and documentation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran the submitted program on the Lot 1 files: every workbook cell matched the submitted workbook, and the program and input SHA-256 values match the log.
- Recalculated precision independently with projection matrices (Type I mean squares, expected mean square coefficients from actual cell counts, negative component set to zero, Satterthwaite df, chi-square limits): all five pools agree.
- Recalculated weighted Deming with separate code (eigenvector solution) and the full leave-one-out jackknife: slope, intercept, bias, SEs, confidence limits and the 4 iterations agree.
- Recalculated Pearson r and the mean and SD of percent differences: agree.
- Checked exclusions against the raw data: invalid run UT2224, DV-03 swap, 2 unreported results, 2 deviation log specimens, 3 repeat subjects (earliest collection date kept), 3 over 4 hours (4.75 to 5.0 h), 7 out of range. 394 results and 113 specimens are evaluable, as stated.
- Replicate screen: only P4 day 15 run 2 (37.5 ng/mL) exceeds 5.5 times the preliminary SD, as listed.
- Compared workbook sheets, column order, number formats, categories and zero counts with the Output tab of the data specification: they conform.
- Ran the program as Lot F2611A with altered data through command line settings (one replicate out of range, changed collection dates, first specimen lost to the interval rule or deviation log, missing RUNID, missing results and times, lost day, single-replicate exclusion, fewer than 100 specimens): results and warnings were as documented.
- Checked the figures and counts in message.md against the workbook and log: all match, with correct rounding.
- Checked acceptance criteria against protocol 9.4 on unrounded values: all MET calls are correct.

Inspector 2:

- Reran the program on the Lot 1 files: the workbook matched cell for cell; the log differed only in run time and output paths, and its program SHA-256 matches the submitted file
- Recalculated the precision analysis with separate matrix-based nested ANOVA code: counts, means, SDs, CVs, degrees of freedom and confidence limits agree for P1 to P5, including the P2 negative component set to zero
- Compared the variance components and Satterthwaite df on 60 randomly unbalanced data sets: largest relative difference about 1e-10
- Recalculated the weighted Deming fit, jackknife SEs, bias at 15, 30 and 300 ng/mL, Pearson r, percent difference and limits of agreement: all agree, with 4 iterations
- Rebuilt the exclusions from the raw files: 10 invalidated run, 4 deviation log, 2 no result; 2 deviation log, 3 repeat subject, 3 interval, 7 range; 394 results and 113 specimens evaluable, as reported
- Replicate screen: only P4 day 15 run 2 exceeds 5.5 times the preliminary SD, as listed
- Compared sheet names, column order and number formats with the Output tab of the data specification: they match
- Ran altered Lot 2-style files (shuffled rows, excluded first specimen, single-replicate EXCLUDE, missing method, blank RUNID, missing time, duplicate record, RESFL mismatch): the program warned or stopped as its comments and the message say
- Checked the figures and statements in the message against the workbook, log, protocol and deviation log: they agree

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Precision disposition: 410 results received; 10 in invalidated run UT2224 (day 7 run 2), 4 excluded by deviation DV-03 (P2 and P3, day 12 run 1), 2 not reported (P5 day 3, P1 day 18); 394 evaluable (P1 79, P2 78, P3 78, P4 80, P5 79).
   - The work **agrees**
2. Repeatability SD (CV%), Type I ANOVA with actual cell counts: P1 0.400 (3.23), P2 0.835 (2.85), P3 2.347 (2.07), P4 7.176 (2.33), P5 17.316 (2.13). Means 12.40, 29.31, 113.22, 308.03, 812.68. All meet the criteria.
   - The work **agrees**
3. Within-laboratory SD (CV%) [95% CI of SD; Satterthwaite df]: P1 0.591 (4.77) [0.495-0.734; 50.6], P2 0.945 (3.23) [0.772-1.221; 37.5], P3 3.174 (2.80) [2.675-3.904; 54.7], P4 9.201 (2.99) [7.868-11.083; 66.4], P5 30.036 (3.70) [24.862-37.948; 43.9]. All meet the criteria.
   - The work **agrees**
4. P2 between-run variance is negative (-0.008) and is set to zero, so between-run SD is 0 and within-laboratory variance is repeatability plus between-day (between-day SD 0.444).
   - The work **agrees**
5. Replicate screen lists one pair only: P4 day 15 run 2, difference 37.5 ng/mL against the limit 5.5 x 6.2 = 34.1; retained under DV-06.
   - The work **agrees**
6. Method comparison disposition: 128 specimens received; 2 deviation exclusions (FC006, FC108), 3 repeat-subject (FC085, FC096, FC103), 3 over 4 hours (FC049, FC050, FC051), 7 out of range (FC042, FC046, FC047, FC088, FC093, FC114, FC120); 113 evaluable, minimum of 100 met.
   - The work **agrees**
7. Weighted Deming: slope 1.0149 (SE 0.0060, 95% CI 1.0030 to 1.0268), criterion met; intercept 0.7946 (SE 0.1255, 95% CI 0.5460 to 1.0432). Pearson r 0.9986. Mean percent difference 4.04 (95% CI 2.90 to 5.19), SD 6.14, limits of agreement -7.99 to 16.07.
   - The work **agrees**
8. Bias with jackknife 95% CI: at 15 ng/mL 1.018 (0.805 to 1.231), 6.79%; at 30 ng/mL 1.241 (0.937 to 1.546), 4.14% (3.12 to 5.15%); at 300 ng/mL 5.262 (1.827 to 8.697), 1.75% (0.61 to 2.90%). All criteria met.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [16249-everyday](../../../../grader-tests/16249-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
