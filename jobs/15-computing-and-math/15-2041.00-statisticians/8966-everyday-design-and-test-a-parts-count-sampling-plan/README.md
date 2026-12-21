# Design and test a parts-count sampling plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › everyday assignment for O\*NET task 8966

> **O\*NET task:** Develop and test experimental designs, sampling techniques, and analytical methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a stratified sample to replace a full year-end spare-parts count, test it on last year's full count, and draw the lines to be counted. |
|:---|:---|
| Employer (invented) | Ridgedale Floor Group, Chattanooga, TN |
| To hand over | Sampling plan (Word) and design workbook with count list (Excel) |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MRO year-end count: notes from Thursday 12/10**  
> Regina Greene (typing), Maria Allen, Marvin Larson, Soo-ah Berry
>
> Nobody wants to do last year's count again. Three days, 11,100 lines, nine storerooms, and it moved the books about half a percent. William at Hollis Brandt is OK with us sampling this year. His list of what he needs is in the attached email.
>
> What we settled:
>
> - Maria's crews count Tue 12/29 and Wed 12/30. She can cover 800 lines total, tops. Fewer is nice, but not if it makes the numbers shaky.
> - Draw from Marvin's 12/9 on-hand file. Owned stock only, consignment is out.
> - Storerooms lock at close on Sun 12/27 and nothing moves until 1/4. Marvin re-pulls book qty and cost for every line at the lock. Lines stay in whatever stratum they were drawn in. Any line added after 12/9 just gets counted (he expects a handful).
> - Every storeroom should have at least some lines on the list. We don't need a number for each one.
> - Counts are blind, so no book quantities or dollars on anything the crews see.
>
> **Action item: Soo-ah, by Wed 12/16**
>
> Work out the sample design, try it out on last year's full count, and draw the sample. Two files please:
>
> 1. **Sampling plan (Word)**, a few pages, goes to William for his file and to me. Cover the points in his email, including how the test on last year's count came out and how we get from the counts to the total afterward.
> 2. **Workbook (Excel)** with the strata and allocation, the test results, and the selected lines with stratum and weight. Plus a count list tab Maria can split off and hand out: sorted by storeroom and bin, with item, description and unit, and blanks for count and initials.
>
> If you have to make a judgment call, make it and say so in the plan.
>
> Attached: Marvin's 12/9 on-hand file, the final December 2025 count, William's email.
>
> Thanks all. Regina

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MRO\_full\_count\_Dec2025\_final.xlsx](inputs/MRO_full_count_Dec2025_final.xlsx) · Excel workbook, 762 KB
- [MRO\_onhand\_2026-12-09.xlsx](inputs/MRO_onhand_2026-12-09.xlsx) · Excel workbook, 697 KB
- [Papadakis\_email\_2026-12-08.eml](inputs/Papadakis_email_2026-12-08.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MRO\_sample\_workbook\_2026.xlsx](output/MRO_sample_workbook_2026.xlsx) · Excel workbook, 1.3 MB
- [MRO\_sampling\_plan\_2026.docx](output/MRO_sampling_plan_2026.docx) · Word document, 43 KB

MRO\_sampling\_plan\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MRO_sampling_plan_2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MRO_sampling_plan_2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> The sampling plan (4 pages, Word) and the workbook (Excel) are ready, and the sample is drawn. The crews will count **753 of the 11,088 owned lines**. That is all 213 lines that are \$10,000 or more or negative, plus a random 540 from the rest.
>
> The design meets William's targets, both in the test on last year's count (10,000 repeat samples) and in the plan for this year:
>
> | | Result | William's target |
> |---|---|---|
> | Planned precision, this year's file | ±0.87% (about \$164,000) | 1.0% or better |
> | Average half-width in the test | 0.89% | 1.0% or better |
> | Intervals containing the actual counted value | 94.8% | 93% or better |
> | Bias | -\$199 on \$17.9 million | Shown |
>
> **What to know before it goes out**
> - **It could still come in wider than 1.0%.** That happened in 22% of the test samples. The plan then has Regina and William either accept the wider interval or add more lines before 1/4. Added lines would go past Maria's 800, and the first result would be needed by Thursday 12/31.
> - **Added lines may be more than a handful.** At this past year's pace, about 38 lines would be added between 12/9 and the lock. I stopped at 753 to leave 47 spaces. Marvin should send Maria the added lines on Monday 12/28.
> - **Recounts are assumed.** Last year's final numbers came after recounts, so the plan assumes the same, about 75 this year. I did not count them against the 800, so Maria should confirm she can cover them.
>
> **Question for William**
> - How should we treat a line that reaches \$10,000 or goes negative after 12/9? He wants those counted, but your notes keep lines in the stratum they were drawn in. The plan counts and corrects them separately and leaves them out of the estimate. I expect about three.
>
> **Using the files**
> - **Count list:** Copy only the Count list tab into a new file for the crews. Other tabs show book quantities and dollars.
> - **Estimate tab:** I added this tab, which works out the total once the lock figures and counts are entered.
> - **"Prepared by":** This line in the plan is blank for you to fill in.
>
> Files are in output/:
> - MRO_sampling_plan_2026.docx
> - MRO_sample_workbook_2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers every auditor point, the draw repeats exactly to the same 753 lines, and the count list is blind and ready. The unexplained five-line trims change no sample size, weight or result.
- **Nothing** (counts). Re-running the draw gave the same 753 lines, and a repeat of last year's test met the auditor's limits. All eight of his points are answered. The unexplained five-line trims change no count, weight or result.
- **Nothing**. The draw repeats exactly, last year's test results hold up when rerun, and every auditor point is answered. The unexplained trimming of four groups by five lines changes no count, weight or result.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The plan and workbook say the 540 lines were split by formula, raised to at least 40 and rounded to the nearest 5. Those steps give 560. Four larger groups were each cut by 5 lines to reach 540, and this is not stated. *(wording)*

The verdict: A sound, ready-to-use plan: the sample can be redrawn exactly, the test on last year's count holds up, and every auditor requirement is covered. The one flaw is a description of how sample sizes were set that omits a small final trim.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The sample can be redrawn exactly from the written seed and short program, and every point in the auditor's email is answered by number. | Every auditor point is answered, the draw reproduces exactly from the printed seed and program, and the test on last year's count is reported candidly. | It meets all eight auditor points with a reproducible draw, an honest test on last year's count, and a ready-made sheet for the final estimate. |
| What holds it back | The stated rule for splitting the 540 lines does not quite produce the final numbers, so an auditor retracing it would have to ask. | The stated rounding rule for splitting the 540 lines gives 560, and the trimming of four groups is not disclosed. | The stated allocation steps give 560 lines, not 540, and the trimming of four strata to reach 540 is never disclosed. |
| Why this grade | It meets every auditor requirement, stays under the 800-line limit, and openly reports the 22% chance of missing the precision target. The count list is blind and ready to use. Only a small undisclosed rounding adjustment is off. | The plan meets all eight auditor requirements within the crew limit, and I re-ran the draw and got the same 753 lines. It warns of a 22% chance of missing precision and says what to do. Its one slip is harmless. | Re-running the printed program gave the same 753 lines. The plan answers every auditor point, admits a 22% chance of missing the precision target, and handles changes before the lock. The one slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It meets every point in the auditor's email. I redrew the same 753 lines and got near-identical test results. The undisclosed trim of five lines in four groups changes nothing, because the actual group sizes are stated and tested.
- **Nothing** (counts). The plan covers every point the auditor asked for, and re-running the draw gave the same 753 lines. The rounding description is slightly off, but the actual group sizes are stated, tested and meet the targets.
- **Nothing**. The draw repeats exactly, last year's test holds up when rerun, and every auditor point is covered. The unexplained trim of five lines in four groups changes no count, weight or result, since actual group sizes are stated.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The plan and workbook say group sizes came from a formula, a 40-line minimum and rounding to the nearest 5. That gives 560 lines, not 540. Four groups were each cut by 5 without saying so; the text should disclose it. *(missing)*

The verdict: The plan and workbook meet the auditor's requirements: the sample can be redrawn exactly, and the test on last year's count holds up when rerun. The one flaw is an undisclosed trim of four group sizes, which does not affect the results.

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
| What it does best | It meets every auditor point with a reproducible draw, an honest 10,000-run test, and a clear statement that 22% of samples could miss the target. | The sample can be redrawn exactly from the printed program, and the test on last year's count is thorough and honest about its limits. | It meets all eight auditor requirements with a tested, repeatable sample, and openly says how often precision could miss the 1.0% target. |
| What holds it back | The stated rule for group sizes gives 560 lines, not 540, and the trimming of four groups is not disclosed. | The stated rule for group sizes gives 560 lines, not 540, and the plan does not disclose the trimming. | The stated rule for group sizes gives 560 lines, not 540, and the plan does not say four groups were trimmed. |
| Why this grade | The auditor can approve it and crews can count from it. The published program reproduces the same 753 lines, targets are met, risks are stated plainly, and the only confirmed slip is a small undisclosed rounding adjustment. | It meets every point the auditor listed, and rerunning the draw gave the same 753 lines. It warns of the 22% chance of missing the precision target and adds a ready-made estimate sheet. The only slip is minor. | The sample redraws exactly, the test on last year's count passes the auditor's limits, and the count sheet hides book figures. It also plans for late changes and a missed target. The only slip is a small undisclosed rounding adjustment. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Population: 11,275 lines less 187 consignment = 11,088 owned, book \$18,762,650.88. No duplicate storeroom and item keys. Matches the plan.
- Strata: line counts and book values for all ten strata, recomputed from the on-hand file, match.
- Stratum boundaries: the cumulative square-root-of-frequency rule with \$20 to \$25 classes gives 400/900/1,600/2,600/4,000/6,200, as stated.
- Redraw with seed 20261209, sorted by storeroom then item: gives exactly the same 753 lines. Strata and random numbers on the Selected lines tab also match.
- Planned precision: recomputed half-width is \$163,937, or 0.874% of book. Matches.
- Independent 10,000-run test on the December 2025 count: negligible bias, average half-width 0.887%, coverage 94.85%, 23% of runs over 1.0%. Consistent with the submission's 0.89%, 94.8% and 22%.
- Extension rule, simulated over 5,000 runs: about 2% stay over 1.0%, with coverage at or above 93%. Consistent with the plan.
- Side figures recomputed and correct: 21 of 473 zero-balance lines had stock worth \$17,083; 727 new lines; about 38 additions; about 3 threshold crossings; about 75 recounts.
- Estimate tab: filled with dummy counts and recalculated. The total and half-width match an independent calculation.
- Count list: 753 lines sorted by storeroom and bin. Item, description and unit match the source. No book quantities, dollars or strata are shown. Count and initials are blank.
- Allocation rule: applying the stated minimum of 40 and rounding to the nearest 5 to column F does not reproduce the sample sizes used.
- William's eight points are all covered in the plan. Plan pages are readable and dates match the calendar.

Inspector 2:

- Population: 11,275 lines less 187 consignment gives 11,088 owned lines and \$18,762,650.88, matching the file's control totals. Last year's 10,916 lines and its book and counted values also match.
- Strata: all ten line counts, book values, weights and last-year standard deviations recomputed and matched.
- Boundaries: the cumulative square-root-of-frequency rule with \$20 classes gives 400/900/1,600/2,600/4,000/6,200 after rounding, as stated.
- Planned half-width: recomputed at \$163,937, or 0.87% of book, as stated.
- Draw: repeated from the 12/9 file with seed 20261209. The same 753 lines came out, and all random numbers and orders on the Population tab match.
- Selected lines and Count list: every bin, description, unit, cost, quantity and stratum matches the 12/9 file. The list is sorted by storeroom and bin, carries no book data, and breaks pages by storeroom.
- Test on last year's count: my own 10,000 samples gave an average half-width of 0.89%, coverage of 94.6%, 22% of samples over 1.0% and negligible bias, in line with the plan.
- Extension rule and the average-counted-value alternative: simulated at 1.65% of samples still over 1.0% and a 1.48% half-width, in line with the plan.
- Estimate tab: filled with made-up counts and recalculated. The total and half-width match an independent calculation.
- Side figures: about 75 recounts, 38 added lines, 3 lines crossing into count-all, 146 extra lines at 1.1%, and the first-sample example all check out.
- Allocation rule: applied as written to the workbook's column F, it does not give the sample sizes used (see mistake).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sampling frame: 11,088 owned lines (Own = O) out of 11,275 on the 12/9/2026 file, after dropping 187 consignment lines. Owned book value is \$18,762,650.88, matching the Field notes tab.
   - The work **agrees**
2. Count-all group: 213 lines, made up of 204 lines at \$10,000 or more extended book value (\$3,064,470.07) plus 9 negative-balance lines (-\$2,779.74). These carry weight 1.
   - The work **agrees**
3. Zero-balance lines: 408 owned lines on the 12/9 file. They stay in the population as a sampled stratum (or inside one) with at least 30 selected. In December 2025, 473 such lines existed and about 4% had stock.
   - The work **agrees**
4. Precision target: 1.0% of owned book is about \$187,627 half-width, so the standard error of the estimated total can be no more than about \$95,700 at 95% confidence.
   - The work **agrees**
5. Sample size: using December 2025 count-minus-book standard deviations, a difference estimator and Neyman allocation over 4 to 7 value strata, the sampled part needs about 425 to 440 lines, so roughly 640 to 655 lines in total with the count-all group. Any total from there to the 800-line cap can be right; some headroom over the minimum is sensible. Stratifying by book value alone and estimating with mean per unit needs far more (about 1,040 in total with six nonzero strata, over 1,300 with five or fewer).
   - The work **agrees**
6. Worked example at 700 lines: value breaks at \$600, \$1,500, \$2,900 and \$5,200, sampled n = 32 (zero), 55, 81, 98, 115, 106 plus 213 count-all. Planned precision is 0.93% of 2026 book. 750 lines gives 0.88%.
   - The work **differs, and the work is right**: Different valid design: 753 lines, other value breaks, planned precision 0.87%; recomputed and it meets every requirement.
7. Test on the December 2025 full count: true owned counted value \$17,930,538.45 against book \$18,027,784.38 (net -\$97,245.93, -0.54%). The 700-line example over 10,000 repeat samples gave bias near zero (about \$270), average half-width 0.94% of book, and 94.5% of intervals containing the true value, above the 93% floor. Reasonable designs of 700 to 800 lines land at about 94% to 95.5%.
   - The work **agrees**
8. Storeroom coverage: all nine storerooms should appear on the count list. At 700 lines, even unrestricted draws within value strata gave the smallest storeroom (Ringgold, RNG, 425 lines on file) at least 15 lines in 200 trial draws. Weights are N/n within each stratum, or within each stratum-by-storeroom cell if allocated that way, and sum to 11,088.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
