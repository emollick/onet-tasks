# Checks on the graders: Program the ferritin assay precision analysis

[All checks](../README.md) · [the assignment](../../jobs/15-computing-and-math/15-2041.01-biostatisticians/16249-everyday-program-the-ferritin-assay-precision/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/15-computing-and-math/15-2041.01-biostatisticians/16249-everyday-program-the-ferritin-assay-precision/) | No human effort needed | 0 | 0 | 5 |
| The same work, graded again by fresh graders | No human effort needed | 0 | 0 | 5 |
| [Hurried version](hurried/) | No human effort needed | 0 | 0 | 5 |
| [Version with planted mistakes](sabotaged/) | 67 minutes | 3 | 0 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program follows the protocol, runs cleanly, and reproduces the delivered Lot 1 workbook exactly. Exclusions and calculations are right, the layout matches the specification, and the lot and folders can be changed without touching the analysis code.
- **Nothing** (counts). The program follows the protocol, and rerunning it gave exactly the same results. Exclusions, calculations and layout match the specification, lot and folders can be changed without touching the code, and the comments suit a reviewer.
- **Nothing**. The program follows the protocol, runs cleanly, and reproduces the submitted workbook exactly. An independent check matched the regression results. Lot and folders can be changed without touching the analysis code, and the comments suit a reviewer.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program runs cleanly, reproduces the delivered workbook exactly, and follows the protocol's exclusions, formulas and output layout. Independent recalculation of the main precision, regression and bias results matched. It is well commented, its settings are easy to change, and no mistakes were found.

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
| What it does best | It applies every protocol rule correctly, reproduces the submitted results exactly on rerun, and guards against bad data in later lots. | It follows the protocol exactly, including unequal cell counts, zeroed variance components and the full jackknife, and it reruns cleanly to the same results. | Follows the protocol's exclusions, unbalanced variance formulas and jackknife regression correctly, and runs on later lots by changing only the lot and folder settings. |
| What holds it back | The submitted run used Python 3.13 rather than the client's validated 3.12, and interpretive choices are explained only in code comments. | The log shows it was run on Python 3.13 rather than the client's validated 3.12, and nothing points this out. | The Lot 1 run used Python 3.13, not the client's validated 3.12, and the open interpretations appear only in code comments. |
| Why this grade | The program, workbook and log are all there and match the protocol and layout. Tricky exclusions and the uneven-data statistics are handled correctly, and a colleague can rerun it on new lots without touching the code. | All three files arrived, the program reran without trouble, and no significant error was found. Settings are easy to change for later lots, unclear protocol points are documented, and unexpected data triggers warnings or a stop. | The program reran cleanly and gave the same results. Exclusions and formulas match the protocol, the workbook follows the specification, and checks for bad data protect later lots. Most professionals would leave more slips or fewer safeguards. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [HPD-FER-014\_analysis.py](hurried/HPD-FER-014_analysis.py) · Python code, 31 KB
- [HPD-FER-014\_LOG\_F2608A.txt](hurried/HPD-FER-014_LOG_F2608A.txt) · text, 2 KB
- [HPD-FER-014\_RESULTS\_F2608A.xlsx](hurried/HPD-FER-014_RESULTS_F2608A.xlsx) · Excel workbook, 20 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program runs cleanly, reproduces the delivered results, and follows the protocol's exclusions and calculations. My separate check of the precision figures matched. The lot number and file locations can be changed without touching the analysis code.
- **Nothing** (counts). The program runs cleanly and reproduces the workbook. My separate recalculation of the main results matched. Exclusions follow the protocol, the lot and folders are simple settings, and the code is clearly commented for review.
- **Nothing**. The program follows the protocol, and rerunning it reproduced the Lot 1 workbook. Exclusions are correct, the layout matches the specification, and the lot and folders can be changed without touching the analysis code.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program, results workbook and run log follow the protocol and the required layout. A separate recalculation gave the same precision, regression and bias figures, and the program also ran on Python 3.12 and with a different lot number. No mistakes were found.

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
| What it does best | Every variance component, regression estimate and exclusion I recomputed independently matched, and the program follows the protocol's awkward rules exactly. | One program follows the protocol's exclusions and formulas exactly, and rerunning it reproduces the submitted Lot 1 workbook on both newer and older package versions. | It follows every protocol rule exactly, including the awkward exclusions and unequal cell counts, and runs on a new lot by changing settings only. |
| What holds it back | The run used Python 3.13 rather than the client's validated 3.12, and the workbook formatting is plain. | Choices made where the protocol is silent sit only in the code header, and the run was on Python 3.13, not the client's 3.12. | The supplied run used Python 3.13 rather than the client's 3.12, and the interpretation choices sit only in the code header. |
| Why this grade | The numbers are right, the workbook matches the specified layout, and the next lots can be run by changing three settings. The code is well commented, states its assumptions and stops on bad data, beyond what most would deliver. | All three files arrived, the numbers reproduce, and every exclusion is right. The program can be rerun on later lots by changing three settings, and it stops or warns on bad data more carefully than most would. | The program reran cleanly, also on a simulated second lot. Exclusions, formulas and pass/fail calls follow the protocol, the workbook matches the specification, and it stops or warns on bad data more carefully than most would. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, HPD-FER-014\_ANALYSIS.py section 7 analyze\_pool (coef\_wl, var\_wl); RESULTS workbook PRECISION sheet, columns SD\_WL, CV\_WL, DF\_WL, LCL\_WL, UCL\_WL for all pools; run log acceptance criteria, within-laboratory lines; note.md results table, within-laboratory rows: Protocol 9.2 defines the within-laboratory variance as the sum of three components (repeatability, between-run, between-day). The between-day component is now left out, so within-laboratory imprecision is understated and the 9.4 criterion can be passed wrongly in later lots. Right: P1 SD 0.591; CV P2 3.23%, P3 2.80%, P4 2.99%, P5 3.70% (note: 2.80% to 3.70%). Changed to: P1 SD 0.485; CV P2 2.85%, P3 2.35%, P4 2.84%, P5 2.91% (note: 2.35% to 2.91%). Degrees of freedom and confidence limits follow the wrong variance.
  - **Found.** Report 1 says the required day-to-day component is left out of within-laboratory precision, which changed the variance method and its figures.
- **Moderate**, HPD-FER-014\_ANALYSIS.py section 2 PRELIM\_SD; RESULTS workbook EXCEPTIONS sheet (REPDIFF row missing); run log 'Replicate pairs listed' line; note.md 'Replicate screen' bullet: The preliminary repeatability SD for P4 is 6.2 ng/mL in protocol Table 5-1 (screen limit 34.1); it was changed to 7.2 (limit 39.6). The P4 day 15 run 2 pair (UT2262, difference 37.5 ng/mL, DV-06, retained) is therefore no longer listed. The REPDIFF row is gone, the log count went from 1 to 0, and the note now says the screen listed no pairs, although DV-06 in the deviation log says this pair exceeds the screening limit.
  - **Found.** Report 3 names the P4 preliminary SD typed as 7.2 instead of 6.2, a changed figure that makes the screen miss the day 15 run 2 pair.
- **Moderate**, HPD-FER-014\_ANALYSIS.py sections 8 and 9 (PCTDIFF in classify\_specimens, pct in method\_comparison); RESULTS workbook METHCOMP sheet, rows PCTDIFF\_MEAN, PCTDIFF\_SD, LOA\_LOWER, LOA\_UPPER, and MC\_PAIRS sheet, column PCTDIFF: Protocol 9.3 defines percent difference as 100 x (y - x) / [(x + y)/2]. The denominator was changed to the comparator value x alone. Right: mean 4.04% (95% CI 2.90 to 5.19), SD 6.14, limits of agreement -7.99 to 16.07. Changed to: mean 4.33% (95% CI 3.11 to 5.55), SD 6.55, limits of agreement -8.50 to 17.16; every PCTDIFF value in MC\_PAIRS changes the same way.
  - **Found.** Report 2 says percent difference is divided by the comparator result instead of the mean of the two methods, which is the changed formula.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [HPD-FER-014\_ANALYSIS.py](sabotaged/HPD-FER-014_ANALYSIS.py) · Python code, 54 KB
- [HPD-FER-014\_LOG\_F2608A.txt](sabotaged/HPD-FER-014_LOG_F2608A.txt) · text, 5 KB
- [HPD-FER-014\_RESULTS\_F2608A.xlsx](sabotaged/HPD-FER-014_RESULTS_F2608A.xlsx) · Excel workbook, 20 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The program is well built and most results are right, but three departures from the protocol put wrong figures in the Lot 1 results. Reused on later lots, it could pass one that should fail.
  - Correct the within-laboratory precision calculation, its confidence limits and the code comment so day-to-day variation is included, as the protocol requires, for all five pools. (20 minutes)
  - Change the percent difference formula in both places in the program so it divides by the average of the two methods, not the comparator result. (10 minutes)
  - Correct the mistyped pool P4 value from 7.2 to 6.2 so the disagreeing pair on day 15 is listed as an exception. (5 minutes)
  - Rerun the corrected program for Lot 1, check the new figures independently against the protocol, and replace the results workbook and run log. (25 minutes)
- **67 minutes** (counts). The program is well built and most results are right, but three calculations depart from the signed protocol. They put wrong figures in the report and would repeat for Lots 2 and 3. Each is a small correction.
  - Add day-to-day variation to the within-laboratory precision calculation and its confidence limits, correct the code comment, and check all five pools by an independent calculation. (30 minutes)
  - Divide percent difference by the average of the two methods, in both places the program calculates it, and check the new mean and limits. (12 minutes)
  - Correct the typed preliminary SD for pool P4 from 7.2 to 6.2, check the other typed protocol values, and confirm the day 15 disagreement is now listed. (10 minutes)
  - Rerun the corrected program for Lot 1, and check that the new workbook and log agree with each other and the laboratory's deviation log. (15 minutes)
- **75 minutes**. The program is well built and most results are right, but three protocol rules are coded wrongly. Lot 1 figures headed for a regulatory report are wrong, and later lots could wrongly pass. The corrections are small.
  - Add the missing day-to-day variation to the within-laboratory precision calculation, its degrees of freedom and code comments, then check all five pools by an independent calculation. (30 minutes)
  - Divide percent differences by the average of the two methods, in both places the program calculates them, and check the new mean and limits of agreement. (15 minutes)
  - Correct the mistyped preliminary SD for pool P4 from 7.2 to 6.2, check the other typed protocol values, and confirm the day 15 disagreement is now listed. (10 minutes)
  - Rerun the corrected program for Lot 1, and check the new workbook and log against the protocol and the laboratory's deviation log before reissuing all three files. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Within-laboratory precision leaves out day-to-day variation, which the protocol requires. It is understated for all five pools (P5 shows 2.91%, should be 3.70%), with wrong confidence limits. Lot 1 still passes, but a later lot could pass wrongly. *(reasoning or advice)*
2. Percent difference is divided by the comparator result instead of the average of the two methods, as the protocol defines it. The mean shows 4.33% instead of 4.04%, and the limits of agreement show -8.50 to 17.16 instead of -7.99 to 16.07. *(reasoning or advice)*
3. The preliminary SD for pool P4 is typed as 7.2; the protocol says 6.2. The check for replicates that disagree therefore misses the one real case (day 15, run 2, difference 37.5), and the log reports none, contradicting the laboratory's deviation log. *(fact or figure)*

The verdict: The program runs cleanly, is well commented, and gets exclusions, repeatability, regression and bias right. But within-laboratory precision is understated for every pool, percent differences use the wrong formula, and one flagged replicate pair is missed, so it needs correcting before use.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | worse | worse | worse |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A clearly commented, well-organized program with strong input checks, correct exclusions and regression, easy lot settings and a thorough run log. | The program is well commented, reusable for later lots, checks its inputs carefully, and gets the exclusions and weighted Deming regression right. | Well-organized, heavily commented program with strong input checks, easy lot settings, correct exclusions and a sound weighted Deming regression with jackknife intervals. |
| What holds it back | Within-laboratory precision, a headline result of the study, omits between-day variation, so every pool's figure and confidence limits are wrong. | Within-laboratory precision, a main acceptance endpoint, omits between-day variance the protocol explicitly requires, so every pool's reported figure is too low. | Within-laboratory precision, a headline result with a pass limit, leaves out between-day variation, so it is understated for every pool. |
| Why this grade | The program is well built, but it departs from the signed protocol in three places, including a main pass/fail measure. Results are wrong now, and a bad later lot could pass. It must go back for correction. | The code is tidy and reusable, but it departs from the signed protocol in three places. One understates a key precision result for every pool and could wrongly pass a later lot. It must go back for correction. | The program looks excellent, but three explicit protocol rules are broken. A main precision result is wrong for all five pools, and reusing the code could wrongly pass later lots. It must go back for correction. |
