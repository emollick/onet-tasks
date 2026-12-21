# Test a new ridership elasticity method

[All jobs](../../../README.md) › [Science](../../README.md) › [Transportation Planners](../README.md) › everyday assignment for O\*NET task 16938

> **O\*NET task:** Develop or test new methods or models of transportation analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test whether route-change history gives better ridership forecasts than a Tampa transit agency's old rule of thumb, then build the calculator and write up the decision. |
|:---|:---|
| Employer (invented) | Hillsborough Bay Transit Authority, Tampa, FL |
| To hand over | Excel workbook with calculator, and Word technical note of up to three pages |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 24) |
| Left for a person after the AI | **10 minutes**, so 99.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Julia Walker <jwalker@hbta-transit.org>  
> **To:** Kai Bennett <kbennett@hbta-transit.org>  
> **Cc:** Lucas Little; Sophia Long  
> **Date:** Monday, April 20, 2026, 8:12 AM  
> **Subject:** SP-07 replacement: run the elasticity test
>
> Kai,
>
> Curtis has signed off on the test plan for replacing the +0.50 elasticity in SP-07. Eric's ridership file is final through March and Terry's log is current, so please run it. I need two things by noon Friday.
>
> 1. An Excel workbook with the full test:
>    - every log entry, marked used or left out, with the reason
>    - the before and after figures and elasticity for each case
>    - the estimated values
>    - the test results for all three methods
>    - a calculator tab that Lucas and Sophia can use themselves, with the six August changes already run through it. Show the SP-07 figure beside the new one for each.
>
>    Keep the formulas live. I will be tracing numbers back to the ridership file.
>
> 2. A technical note to Curtis in Word, three pages at most. First line: do we replace Section 4 or not, and with which method. Then the evidence, where the new method is weak, and what changes for August. I also want a straight answer on whether three headway groups are worth having over one value. If a candidate passes, end with the replacement wording for Section 4, with a worked example, ready to paste in.
>
> Follow the plan as written. If you think a rule in it is wrong, say so in the note, but do not change it in the numbers. The pass criteria were agreed before anyone saw results and they stay put.
>
> The August forecasts go straight into the board package and the Title VI file, so check them by hand before you send.
>
> Attached: test plan v1.2, SP-07, service change log, ridership file with Eric's notes, August proposals.
>
> Julia
>
> Julia Walker  
> Manager of Service Planning  
> Hillsborough Bay Transit Authority, Tampa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SP-07\_frequency\_ridership\_estimates.pdf](inputs/SP-07_frequency_ridership_estimates.pdf) · PDF, 47 KB
- [aug2026\_proposed\_changes.xlsx](inputs/aug2026_proposed_changes.xlsx) · Excel workbook, 6 KB
- [ridership\_avg\_weekday\_2022-01\_2026-03.csv](inputs/ridership_avg_weekday_2022-01_2026-03.csv) · CSV table, 94 KB
- [ridership\_data\_notes.txt](inputs/ridership_data_notes.txt) · text, 2 KB
- [service\_change\_log.xlsx](inputs/service_change_log.xlsx) · Excel workbook, 13 KB
- [test\_plan\_headway\_elasticities\_v1.2.docx](inputs/test_plan_headway_elasticities_v1.2.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SP-07\_elasticity\_test.xlsx](output/SP-07_elasticity_test.xlsx) · Excel workbook, 154 KB
- [SP-07\_technical\_note.docx](output/SP-07_technical_note.docx) · Word document, 99 KB

SP-07\_technical\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SP-07_technical_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SP-07_technical_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Julia,
>
> The test is done. The workbook and the note to Curtis (three pages) are attached.
>
> **Result: replace Section 4, using three headway groups (Candidate 2).** It met every criterion. The single value (Candidate 1) failed two: it beat SP-07 by 1.8 points where 2.0 were needed, and it did worse than SP-07 on routes over 40 minutes.
>
> | 13 test cases | SP-07 | One value | Three groups |
> |---|---|---|---|
> | Average error | 6.6% | 4.8% | **2.7%** |
> | Bias | +5.7% | −0.1% | **+0.9%** |
>
> Of the 68 log entries, 36 were usable: 23 to set the values and 13 to test them.
>
> **August forecasts, checked by hand**
>
> | Route | Base | SP-07 | New |
> |---|---|---|---|
> | 30 | 2,100 | 2,360 | **2,240** |
> | 34 | 2,515 | 2,830 | **2,690** |
> | 42 | 610 | 760 | **700** |
> | 16 | 1,318 | 1,150 | **1,190** |
> | 51 | 400 | 500 | **500** |
> | 60 | 812 | 1,020 | **1,010** |
>
> **Before these go in the board package and Title VI file**
> 1. **Routes 30 and 34 are probably low.** Both start at 15 minutes. Routes 1 and 22 made the same step and gained 13.0% and 9.6%; the new method gives 6.8%. I kept the plan's numbers and say so in the note.
> 2. **Gerald Smith approves SP-07.** The new method needs his sign-off as Rev. 3 before we use it for August.
> 3. **Earlier SP-07 figures may be in circulation.** Please check whether any went into the Route 34 grant application or to Council District 7 for Route 51.
>
> **Are three groups worth having?** Yes, over one value. Nearly all the gain comes from separating routes over 40 minutes, though. The split at 20 minutes is not proven.
>
> **The one plan rule I think is wrong** is the low and high range. Plus or minus 2.7% is the average miss, not a limit, and 4 of the 13 tests missed by more. I left it as written.
>
> **Choices I made**
> - The new values carry three decimals, so a hand calculation matches the calculator.
> - The replacement wording also covers SP-07 Section 5, because its example uses +0.50.
> - The Side checks tab is outside the plan and feeds nothing.
>
> Kai
>
> Files are in output/:
> - SP-07_elasticity_test.xlsx
> - SP-07_technical_note.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | 10 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I rebuilt the test from the ridership file and every key figure matched, including the August forecasts. The misleading caution appears only for cuts to 15-minute routes. August has none, and no forecast changes.
- **Nothing** (the middle answer). I re-ran the test from the source files and the main results matched; the August forecasts agree with their hand check. The misworded warning affects only future cuts on 15-minute routes, changes no figure and touches no August proposal.
- **Nothing**. I rebuilt the test from the source files and the results, new values and August forecasts all matched. The one fault is a caution worded the wrong way for cuts to 15-minute routes, and no August route is affected.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Change the Calculator tab's check formula, in all 18 rows, so 15-minute routes show "May be high" for cuts and "May be low" for increases, then test both.
- **10 minutes** (counts). Change the calculator's Check formula to say "May be high" when trips are cut and "May be low" when added, copy it to all 18 route rows, and test both.
- **10 minutes**. Change the warning formula in all 18 rows of the calculator's Check column to say "May be high" for cuts and "May be low" for increases, then test both.

**Confirmed mistakes**

Mistakes that matter:

1. For any route now running every 15 minutes, the calculator warns that the estimate "May be low", even when service is being cut. For a cut the estimate is more likely too high, because the calculator understates the riders lost. *(reasoning or advice)*

The verdict: The test follows the plan, its figures trace back to the ridership file, and the recommendation and August forecasts are right. One fault: the calculator's warning for 15-minute routes points the wrong way when service is cut.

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
| What it does best | It runs the agreed test exactly, with live traceable formulas, and openly warns that the Route 30 and 34 forecasts are probably low. | It follows the agreed test plan exactly, and its case selection, elasticities and pass or fail results all reproduce from the raw ridership file. | It runs the agreed test exactly, and every result I recalculated from the ridership file matched, including all six August forecasts. |
| What holds it back | The calculator's "May be low" warning for 15-minute routes points the wrong way when someone enters a service cut. | The calculator's "May be low" warning points the wrong way when a planner enters a service cut on a 15-minute route. | The calculator warns "May be low" for any 15-minute route, which points the wrong way when service is being cut. |
| Why this grade | I rebuilt the test from the raw files and the case counts, elasticities, error rates and pass results matched. The note answers every question within three pages. The one wrong warning affects no August forecast. | The numbers are right and traceable, the note answers every question in three pages, and it warns that two August forecasts look low. The one wrong warning affects only future cuts, not the August figures. | The decision, test figures and August forecasts are all correct and traceable. The note answers every question plainly and flags where forecasts are weak. The one wrong warning affects only future cuts on 15-minute routes, none of them in August. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the test from the source files and every main result and August forecast matched. The note answers everything asked. The misworded warning affects only future cuts on 15-minute routes, changes no number, and touches no August proposal.
- **Nothing** (the middle answer). I reworked the test from the source files and every key figure matched, including all six August forecasts. The plan was followed and weak spots are disclosed. The miswarning affects only cuts on 15-minute routes, and August has none.
- **Nothing**. I recalculated the case selection, estimates, test results and six August forecasts from the source files, and all match. The calculator's one misleading caution affects only future cuts on 15-minute routes, none of them in August.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Change the check formula in all 18 calculator rows so service cuts from 15 minutes say "May be high" and increases still say "May be low", then test both.
- **10 minutes** (counts). Change the Check column formula on the calculator tab so 15-minute routes show "May be high" for cuts and "May be low" for increases, copy it to all 18 rows, and test both.
- **10 minutes**. Change the Check column formula in all 18 calculator rows so 15-minute routes show "May be high" when trips are cut and "May be low" when added, then test both.

### Confirmed mistakes

Mistakes that matter:

1. The calculator warns "May be low" for any route starting at every 15 minutes, even when service is being cut. For a cut the method understates the riders lost, so the estimate is probably too high and the warning should say so. *(does not work)*

The verdict: The test follows the plan, its figures and August forecasts hold up when recalculated, and the note is candid about weak spots. The one fault is a calculator warning that points the wrong way when service is cut on a 15-minute route.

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
| What it does best | Runs the plan exactly as written, with live traceable formulas and correct results, then flags that the Route 30 and 34 forecasts are probably low. | Runs the agreed test exactly, with live formulas back to the ridership file, and openly warns that two August forecasts are probably low. | It runs the plan exactly, with every figure traceable and correct, and openly warns which August forecasts are probably too low. |
| What holds it back | The calculator's "May be low" warning points the wrong way when someone enters a service cut on a 15-minute route. | The calculator's "May be low" warning points the wrong way when someone enters a service cut on a 15-minute route. | The calculator's "May be low" warning points the wrong way when someone enters a service cut on a 15-minute route. |
| Why this grade | I recalculated the case selection, test results and all six August forecasts, and they matched. The note answers every question plainly within three pages. The one faulty warning affects none of the August figures. | I recalculated the test from the raw files and every key figure matched. The note answers each question plainly within three pages. The one confirmed fault is a misleading warning that affects none of the August forecasts. | I reran the test from the raw files and the case counts, elasticities and test results all matched. The note answers every question within three pages. The one faulty warning does not affect any August forecast. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole test in separate code from the CSV and log: 68 entries, 36 used (23 estimation, 13 test), 32 left out. Every reason and count matched.
- Control group (Rtes 4, 10, 19, 31, 38, 46, 51, 60), trend ratios, dropped E months and all 36 case elasticities matched.
- Estimation and all-case means, standard errors and counts matched (-0.297, -0.355, -0.536).
- MAPE, bias, RMSE and within-10% counts matched for all three methods, overall and by group. Pass/fail logic follows plan s.7.
- August forecasts for all six routes matched: base, SP-07, new, low and high, and totals of 7,755, 8,620 and 8,330.
- Claims in the note matched: 15-min and 20-min averages, merged A+B at 2.6%, Rte 51 as group B at 460, same-step averages, 6 cuts, 10 two-month cases, 5 pending cases.
- Replacement wording and worked example (1,383, rounded to 1,380; low 1,350; high 1,420) recalculated correctly. The note is three pages.
- Ridership tab is identical to the CSV on all 2,183 lines. Formulas are live and there are no error cells.
- Entered eight trial changes in the Calculator and recalculated in LibreOffice. Estimates, groups and limits were right, but the CHECK message was wrong for a cut from 15 minutes.
- Viewed all three note pages and the main workbook page images. Nothing was cut off or overlapping, and the chart matches the case values.

Inspector 2:

- Re-ran the whole test plan independently in Python from the CSV and the log: same 36 usable cases (23 estimation, 13 test) and the same 32 left out, with the same reasons and counts (19/5/3/3/1/1).
- Control group rebuilt: the same 8 routes (4, 10, 19, 31, 38, 46, 51, 60). Trend ratios and E-flag month drops match.
- Estimation values -0.402 and -0.305/-0.379/-0.529, final values -0.297/-0.355/-0.536, standard errors and counts all match.
- MAPE, bias, RMSE and within-10% for all three methods, overall and by group, all match. Pass/fail logic is correct: Candidate 1 fails on the 1.8-point gain and on group C; Candidate 2 passes.
- Six August forecasts, SP-07 figures, low/high figures, totals (8,620, 8,330, -290, +575, +865) and the same-step comparisons recomputed: all match.
- Side claims checked and correct: merged A+B MAPE 2.6%, 15-minute mean -0.458 against -0.237 at 20 minutes, 2,320 and 2,780 alternatives, 4 of 13 above the MAPE, 10 two-month cases, 6 cuts, Rte 51 at 460 if group B.
- Ridership tab matches the CSV row for row, and the Log tab matches the source log cell for cell.
- Recalculated the workbook in LibreOffice with no errors or changed values. Calculator tried with 11 entries (increases, cuts, odd headways, missing and zero inputs, 40-minute boundary): results and warnings correct.
- Replacement SP-07 wording and worked example recalculated (c = 0.071, 1,383 to 1,380, 1,350 to 1,420): correct, and consistent with the plan and SP-07 rounding.
- Note pages and the main workbook page images viewed: three pages, answer in the first line, all requested parts present, figure matches the case data, nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Screening: 68 log entries give 36 usable cases (23 estimation: A 7, B 9, C 7; 13 test: A 4, B 5, C 4) and 32 left out. By first failing rule: 19 not coded FREQ alone, 3 express, 1 under 10% (Rte 2, Apr 2024), 5 with the after window incomplete (Rtes 39, 45, 32 in Aug 2025; 48, 28 in Jan 2026), 3 overlapping another change (Rte 36 Jan 2024, Rte 1 Aug 2024, Rte 33 Jan 2025), 1 with too few good months (Rte 41, Aug 2022). An entry may fail more than one rule, so counts by reason can differ.
   - The work **agrees**
2. The control group is the eight local routes with no log entry other than RTA: 4, 10, 19, 31, 38, 46, 51, 60. After/before ratios run from about 1.13 (April 2022 changes) to about 0.98 (January and April 2025 changes), with October 2024 dropped from both sides where it falls in a window.
   - The work **agrees**
3. Elasticities from the estimation set (midpoint arc, on headway): A -0.305 (SE 0.051), B -0.379 (SE 0.050), C -0.529 (SE 0.043); single value -0.402 (n 23, SE 0.033).
   - The work **agrees**
4. Test MAPE / bias / RMSE / cases within 10%: SP-07 6.6% / +5.7% / 104 / 10 of 13; single value 4.8% / -0.1% / 61 / 11 of 13; three groups 2.7% / +0.9% / 42 / 13 of 13. MAPE in groups A, B, C: SP-07 7.4, 8.4, 3.4; single value 3.6, 3.5, 7.5; three groups 2.8, 3.1, 2.0.
   - The work **agrees**
5. Verdict: replace Section 4 with Candidate 2 (three groups). Its MAPE is 3.9 points below SP-07, bias is inside 3%, and it is better in every group. Candidate 1 fails twice: its gain is only 1.8 points (2.0 needed) and it is worse than SP-07 in group C (7.5% against 3.4%).
   - The work **agrees**
6. Three groups are worth having on test accuracy, mainly because infrequent routes respond more. A and B differ by only 0.07, about one standard error of the difference, so the data do not clearly separate them; C is clearly different from A and, less strongly, from B. Other weak points: few cases per group, only one service cut in the test set (Rte 9), and a largest test miss of about +10% on Rte 53.
   - The work **agrees**
7. Values re-estimated on all 36 cases for SP-07 and the calculator: A -0.297 (n 11), B -0.355 (n 14), C -0.536 (n 11). Forecast = base x (2 + E\*m)/(2 - E\*m), where m = (H2 - H1)/((H1 + H2)/2).
   - The work **agrees**
8. August 2026 forecasts from the Jan-Mar 2026 base (base; SP-07; new, rounded to 10): Rte 30 2,100; 2,360; 2,240. Rte 34 2,515; 2,830; 2,690. Rte 42 610; 760; 700. Rte 16 1,318; 1,150; 1,190. Rte 51 400; 500; 500. Rte 60 812; 1,015 before rounding (1,020 or 1,010); 1,010. Low and high are the forecast plus or minus 2.7%.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
