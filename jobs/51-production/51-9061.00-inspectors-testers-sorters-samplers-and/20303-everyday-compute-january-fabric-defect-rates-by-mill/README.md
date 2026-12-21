# Compute January fabric defect rates by mill

[All jobs](../../../README.md) › [Production](../../README.md) › [Inspectors, Testers, Sorters, Samplers, and Weighers](../README.md) › everyday assignment for O\*NET task 20303

> **O\*NET task:** Compute defect percentages or averages, using formulas and calculators.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Score a month of fabric inspection records with the four-point system and compute defect averages and percentages by roll, lot, mill and defect type. |
|:---|:---|
| Employer (invented) | Tarryall Equipment Company, Denver, CO |
| To hand over | Excel workbook |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wanda Sorensen <wsorensen@tarryallequipment.com>  
> **To:** Ravi Rojas <rrojas@tarryallequipment.com>  
> **Cc:** Betty Wang <bwang@tarryallequipment.com>  
> **Date:** Tuesday, February 3, 2026, 7:42 AM  
> **Subject:** January fabric defect figures, due Thursday noon
>
> Ravi,
>
> I need the January fabric defect figures worked up from the raw inspection lines. Betty takes them into her calls with the mills on Friday, so they have to be right.
>
> One Excel workbook (.xlsx), with these tabs:
>
> 1. **Defects.** Every January defect line with its points, set out so I can see where the 4-point yard cap was applied.
> 2. **Rolls.** One row per roll: average width, yards, square yards, points, points per 100 sq yd, the limit, over or not.
> 3. **Lots.** Average points per 100 sq yd against the lot limit, and percent of rolls over limit.
> 4. **Mills.** The same two figures for each mill and for all mills together, next to the full-year 2025 figures and the change.
> 5. **Defect types.** Count and percentage by code, for each mill and for the total.
>
> Score everything per WI-QC-014 Rev E. The frame export is two files, rolls and defects, joined on INSP_NO. The frame computer was down January 22 and 23, so Folake's four rolls from lot R26-0018 are on paper. Key them in with the rest. Mill and class for each lot are on the receiving log.
>
> Use live formulas from the defect lines through to the mill figures. No typed-in results. I will pick three rolls and check them by hand, and I will trace one mill back to its lines.
>
> I don't need a write-up. Lot dispositions are mine and are already done.
>
> Attached:
> - frame2_rolls_2026-01.csv
> - frame2_defects_2026-01.csv
> - paper_tallies_F14-0033_to_0036.pdf
> - receiving_log_jan2026.xlsx
> - mill_history_2025.xlsx
> - WI-QC-014_RevE_fabric_grading.pdf
>
> Wanda
>
> Wanda Sorensen  
> Quality Manager, Tarryall Equipment Company, Denver, CO

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WI-QC-014\_RevE\_fabric\_grading.pdf](inputs/WI-QC-014_RevE_fabric_grading.pdf) · PDF, 6 KB
- [frame2\_defects\_2026-01.csv](inputs/frame2_defects_2026-01.csv) · CSV table, 14 KB
- [frame2\_rolls\_2026-01.csv](inputs/frame2_rolls_2026-01.csv) · CSV table, 6 KB
- [mill\_history\_2025.xlsx](inputs/mill_history_2025.xlsx) · Excel workbook, 10 KB
- [paper\_tallies\_F14-0033\_to\_0036.pdf](inputs/paper_tallies_F14-0033_to_0036.pdf) · PDF, 29 KB
- [receiving\_log\_jan2026.xlsx](inputs/receiving_log_jan2026.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [fabric\_defects\_2026-01.xlsx](output/fabric_defects_2026-01.xlsx) · Excel workbook, 156 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Wanda,
>
> The January workbook is done, with your five tabs in the order you listed and live formulas from the defect lines through to the mill figures. I rescored every roll separately outside the workbook, and points, square yards and over/not over all matched.
>
> | Mill | Jan pts/100 sq yd | 2025 | Change | Jan % rolls over | 2025 | Change (pct. points) |
> |---|---|---|---|---|---|---|
> | CRW | 12.7 | 11.6 | +1.1 | 8.3% | 7.4% | +0.9 |
> | HYT | 13.0 | 10.1 | +2.9 | 0.0% | 9.2% | -9.2 |
> | JCT | 14.6 | 13.0 | +1.6 | 25.0% | 10.4% | +14.6 |
> | PVF | 21.1 | 16.5 | +4.6 | 30.8% | 19.0% | +11.8 |
> | TRM | 16.8 | 17.2 | -0.5 | 25.0% | 16.5% | +8.5 |
> | **All** | **15.6** | **13.3** | **+2.3** | **17.2%** | **12.0%** | **+5.2** |
>
> January covers 58 rolls, with 10 over the roll limit. Three lots average over their lot limit of 18.0: R26-0006 (18.5), R26-0021 (19.5) and R26-0024 (20.8).
>
> **For Betty's calls**
> - **TRM change:** it shows -0.5, though 16.8 less 17.2 looks like -0.4. I took the change at full precision and then rounded, per section 6.5.
> - **Small roll counts:** each mill had only 8 to 13 rolls in January, so one roll moves its percent over by about 8 to 12 points.
> - **PVF 2025:** this covers May to December only, since its first receipt was in May.
>
> **How I handled the lines**
> - **Void pass:** 26-0034 is left out, and its rerun 26-0035 is used. Its four lines stay on Defects, greyed at zero, and the pass is listed below the Rolls table.
> - **Zone S:** these lines are also shown greyed at zero and left out of all counts.
> - **Yard cap:** capped yards are amber, and the cap removed 54 points in all. Where a CONT entry shares a yard with other defects, I charged the 4 points to the CONT line and zero to the others. The roll total is the same either way.
>
> **For your checks:** to trace a mill, filter the Mill column on Rolls and then on Defects. Row 3 on each tab totals the rows showing.
>
> I added three tabs at the back because the formulas read from them: the Rev E rules with tie-out checks, the receiving log and the 2025 history.
>
> The file is output/fabric_defects_2026-01.xlsx.
>
> Ravi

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

- **Nothing**. Every defect line matches the inspection files and paper forms, and rescoring all 58 rolls independently gave the same points. The requested tabs are there, formulas run live from lines to mill figures, and the yard cap is easy to see.
- **Nothing** (counts). Every roll's points, recalculated independently, matched. The four paper rolls are keyed correctly, the scoring rules are followed, and live formulas run from defect lines to mill figures. Wanda can check and trace it as she planned.
- **Nothing**. Every roll's points, recomputed from the raw files and paper forms, matched. All five tabs are there, with live formulas from defect lines to mill figures, and the four-point cap is clearly marked. It can be used as it stands.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is correct and ready to use. Every defect line matches the source files, the points and yard cap follow the grading rules, and live formulas carry the figures through to each mill. No mistakes were found.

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
| What it does best | Every defect line is scored correctly by live formula, with capped yards highlighted and explained, and it traces cleanly through to the mill figures. | Every roll's points follow the written procedure exactly, with live formulas running from each defect line to the mill figures. | Every defect line, roll and mill figure is correct and live-linked, with each capped yard highlighted and explained in words. |
| What holds it back | The cap formulas on the Defects tab are long and hard to read for anyone auditing them cell by cell. | The scoring and yard-cap formulas are long and hard to read for someone checking the logic by hand. | The cap formulas on the Defects tab are long and hard to follow for someone tracing them cell by cell. |
| Why this grade | An independent rescore of all 575 lines matched its 1,358 points exactly. It handles the paper rolls, void pass, edge defects and old oil-spot code correctly, and adds built-in checks most people would skip. | My independent rescoring matched every machine-recorded roll, and the paper rolls were keyed correctly. The void run, edge defects, old oil code and yard cap are all handled properly. Capped yards are highlighted and built-in checks agree. | My recheck matched every roll's points and all paper entries. It handles the void roll, edge-zone defects, old oil code and yard cap correctly, and traces easily from mill to line. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rescored all 58 rolls from the raw files and paper forms, and every point total and over-limit result matched. The formulas are live from defect lines to mill figures, and all five requested tabs are there.
- **Nothing** (counts). Every roll was rescored from the raw lines and matched. The paper forms were keyed correctly, the scoring rules were followed, and the formulas run live through to the mill figures. Wanda can check it and pass it to Betty.
- **Nothing**. I rescored all 58 rolls from the raw lines and paper forms, and every point total and over-limit call matched. All five tabs are there, with live formulas through to the mill figures and special cases handled by the rules.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook delivers all five tabs with live formulas, and every roll, lot, mill and defect-type figure matches a fresh rescoring from the raw lines and paper forms. The yard cap is easy to see, and nothing was found wrong.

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
| What it does best | Every roll score is right, and live formulas run from each defect line to the mill figures, with capped yards clearly marked. | Every roll's points and rate are right, and live formulas run from each defect line through to the mill figures. | Every roll scores correctly under the written procedure, with live formulas from each defect line through to the mill figures and capped yards clearly marked. |
| What holds it back | The formulas on the Defects tab that apply the yard cap are long and hard to follow by eye. | The yard-cap formulas are long and hard to follow by hand, and the covering message says more than she asked for. | The yard-cap formulas are long and hard to read, and the covering message says more than a requester who wanted no write-up needed. |
| Why this grade | My own rescoring of the frame rolls matched every one, and the paper rolls were keyed correctly. The voided pass, edge defects, old code and yard cap were all handled by the rules, and figures are easy to trace. | I rescored all the machine-recorded rolls and every figure matched. The paper rolls were keyed correctly, the abandoned inspection was excluded, capped yards are easy to see, and the mill comparison is ready for Friday's calls. | My independent rescoring matched every counted roll. The void pass, edge defects, old stain code, paper rolls and rounding were all handled by the rules. It is easy to trace, and most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rescored all 575 lines (537 frame, 38 paper) independently from the CSVs and paper forms: 1,412 points before cap, 54 cut, 1,358 charged. Matches the workbook.
- Compared every Defects line with the CSVs and the four F-014 page images (yard, code, length, zone). No keying differences.
- Compared all 58 rolls for width, square yards, points, rate, class limit and over/not over. All match; 10 are over.
- Void pass 26-0034 is excluded and rerun 26-0035 is used. The 46 zone S lines carry no points and are left out of counts. OS is counted as ST.
- Recalculated averages and percent over for all 14 lots. All match; R26-0006, R26-0021 and R26-0024 are over the lot limit.
- Recalculated January, full-year 2025 and change for the five mills and all mills from summed points and square yards. All match, including TRM -0.5 (full-precision change -0.458).
- Recounted defect types by mill and in total (525 counted entries). All counts and percentages match.
- Checked formula consistency down every column. There are no typed-in results from the defect lines through to the mill figures, and no error cells.
- Recalculated the workbook in LibreOffice. No values differ from the saved ones, and all nine built-in checks read OK.
- Compared the receiving log and 2025 history tabs with the source files. The data are identical.
- Checked every amber capped-yard flag, the filter totals in row 3, and the rendered Defects, Rolls, Lots, Mills and Defect types tabs. They are correct and readable.
- Checked the message's table, counts, lot list and notes against the workbook. They agree. The claimed separate rescore outside the workbook cannot be verified, but its stated result is true.

Inspector 2:

- Scored all 58 rolls myself from the raw CSVs and paper tallies (CONT per yard, HL/TR scale, OS to ST, zone S out, void out, 4-point yard cap). Points, sq yd, rate, limit and over/not over match on every roll.
- Compared all 575 defect lines (537 frame, 38 paper) with the sources on yards, code, length and zone. No differences, and none missing or extra.
- Read the four F-014 paper tallies as images. Yards, widths, dates, roll numbers and lines are keyed correctly.
- Checked widths, yards, lots, mills, dates and roll numbers for every frame roll against the CSV. All match, and void pass 26-0034 is excluded with rerun 26-0035 used.
- Recalculated the 14 lot averages and percent over. They match, and three lots are over the limit: R26-0006 at 18.5, R26-0021 at 19.5 and R26-0024 at 20.8.
- Recalculated January mill figures and the totals: 1,358 points, 8,711.8 sq yd, 15.6 per 100 sq yd, 10 of 58 rolls over (17.2%). They match.
- Recalculated full-year 2025 from the history file using summed points and sq yd, and compared the copied tab. Figures and changes match, including TRM at -0.5 from full precision.
- Counted defect types by mill and in total (525 counted defects). Every count and percentage matches.
- Checked the formulas for consistency down the columns and for hard-coded results. They are live from the defect lines through to Mills.
- Recalculated the workbook in LibreOffice. No cell changed and there were no errors.
- Checked the cap display. Flagged yards are the ones over 4 points, and the total cut is 54 as the message says.
- Checked the message's table and claims against the workbook. They agree.
- Viewed a sample of pages, including Defects, Rolls, Mills, Defect types and Rules. All are readable, with no truncated numbers.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 58 rolls count for January: 54 COMPLETE frame passes plus 4 paper rolls (F14-0033 to 0036). Void pass 26-0034 is left out; its roll HY012011 is scored on rerun 26-0035.
   - The work **agrees**
2. All mills: 1,358 points on 8,711.8 sq yd = 15.6 points per 100 sq yd. 10 of 58 rolls over limit = 17.2%. Points follow WI section 5 with the 4-point cap per linear yard and zone S at zero.
   - The work **agrees**
3. Mill averages, total points x 100 / total sq yd (rolls over limit): CRW 180 pts, 12.7 (1 of 12, 8.3%); HYT 289 pts, 13.0 (0 of 13, 0.0%); JCT 302 pts, 14.6 (3 of 12, 25.0%); PVF 400 pts, 21.1 (4 of 13, 30.8%); TRM 187 pts, 16.8 (2 of 8, 25.0%).
   - The work **agrees**
4. 2025 figures from summed points, sq yd and rolls, not averaged months: CRW 11.6 / 7.4%; HYT 10.1 / 9.2%; JCT 13.0 / 10.4%; PVF 16.5 / 19.0%; TRM 17.2 / 16.5%; all 13.3 / 12.0%. Change in points per 100: CRW +1.1, HYT +2.9, JCT +1.6, PVF +4.6, TRM -0.5 (-0.4 if rounded figures are subtracted), all +2.3.
   - The work **agrees**
5. Lot averages: R25-0418 10.2; R25-0419 17.2; R25-0421 11.9; R26-0002 8.3; R26-0003 14.7; R26-0006 18.5 (18.5495 at full precision); R26-0007 12.8; R26-0011 13.6; R26-0012 13.9; R26-0015 23.1; R26-0018 16.3; R26-0020 15.2; R26-0021 19.5; R26-0024 20.8.
   - The work **agrees**
6. Rolls over the roll limit (class A 20.0, class B 28.0): 26-0007 27.4; 26-0008 20.8; 26-0021 27.0; 26-0039 32.4; 26-0045 21.9; 26-0048 27.1; 26-0050 22.9; 26-0051 27.5; 26-0052 26.3; 26-0055 23.9. Lots over the lot limit (A 18.0, B 24.0): R26-0006, R26-0021, R26-0024.
   - The work **agrees**
7. Defect types, 525 counted lines (OS merged into ST, zone S and the void pass excluded): CS 87 (16.6%), SL 82 (15.6%), BP 68 (13.0%), CK 60 (11.4%), CR 60 (11.4%), ST 59 (11.2%), EO 43 (8.2%), SN 25 (4.8%), MP 19 (3.6%), HL 13 (2.5%), SB 9 (1.7%), TR 0. By mill: CRW 90, HYT 138, JCT 99, PVF 123, TRM 75.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
