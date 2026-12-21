# Run quarterly groundwater statistics for Field 4

[All jobs](../../../README.md) › [Science](../../README.md) › [Environmental Science and Protection Technicians, Including Health](../README.md) › everyday assignment for O\*NET task 1562

> **O\*NET task:** Perform statistical analysis of environmental data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate background limits, flag first-quarter results above them, test for trends and list the wells to resample at a potato processor's wastewater spray field. |
|:---|:---|
| Employer (invented) | Prestile Valley Foods, Inc., Mars Hill, ME |
| To hand over | Excel workbook of statistical tables with the data used |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#field4-groundwater**, Monday, April 20, 2026
>
> **Ruth Edwards** 8:12 AM  
> The Q1 round for Field 4 is validated. I need the statistical evaluation done under the new plan, GW-SEP-01. It's the first one under the renewed license, so it sets the pattern for every quarter after it.
>
> **Ruth Edwards** 8:14 AM  
> Files are attached: the plan, the results workbook through Q4 2025, the lab's EDD for March, and Keoni's field summary. March is not in the results workbook yet. Specific conductance for March is only on the field summary.
>
> **Ruth Edwards** 8:19 AM  
> Hand back one Excel workbook, Field4_GW_Statistics_2026-Q1.xlsx:
> - Tables A, B, C and D, one sheet each, with the columns the plan lists. All 48 pairs in A, B and C. No pair left out because it looks uninteresting.
> - A sheet with the data you actually ran, in the plan's units, one row per result, so nobody has to guess what went in.
>
> Follow the plan as written. If a pair can't be tested, say so in its row.
>
> **Kenneth Mensah** 8:31 AM  
> I will be rerunning it before it goes to the DEP, so I have to be able to trace every limit. Use live formulas where Excel can do the math. Where a number comes from R, Python or ProUCL, paste the value and label it with the software. Full precision underneath, please. I don't want to chase rounding.
>
> **Keoni Lockhart** 8:40 AM  
> We're planning to resample Wednesday the 29th. I'm ordering bottles off Table D, so it needs to print on one page and make sense by itself.
>
> **Ruth Edwards** 8:43 AM  
> Thursday noon, then. No narrative. I write the cover letter, and I'll write it from your tables.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AAS\_2603-0417\_EDD.csv](inputs/AAS_2603-0417_EDD.csv) · CSV table, 8 KB
- [Field4\_GW\_results\_2019Q4-2025Q4.xlsx](inputs/Field4_GW_results_2019Q4-2025Q4.xlsx) · Excel workbook, 90 KB
- [Field\_summary\_2026-Q1.pdf](inputs/Field_summary_2026-Q1.pdf) · PDF, 4 KB
- [GW-SEP-01\_Rev0\_Statistical\_Evaluation\_Plan.pdf](inputs/GW-SEP-01_Rev0_Statistical_Evaluation_Plan.pdf) · PDF, 105 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Field4\_GW\_Statistics\_2026-Q1.xlsx](output/Field4_GW_Statistics_2026-Q1.xlsx) · Excel workbook, 281 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ruth, Kenneth, Keoni: the Q1 evaluation is in `Field4_GW_Statistics_2026-Q1.xlsx`. All 48 pairs are in Tables A, B and C, and 10 are initial exceedances.
>
> **Initial exceedances (Tables B and D)**
>
> | Well | Parameters above limit |
> |---|---|
> | MW-401 (upgradient) | Chloride |
> | MW-403 | Nitrate+nitrite, chloride, sodium, potassium, specific conductance |
> | MW-404 | Ammonia, dissolved arsenic, dissolved manganese |
> | MW-406 | Ammonia (0.08 mg/L; all earlier results were nondetect, so the limit is the reporting limit, 0.05) |
>
> **Trends (Table C)**
> - **Increasing (14):**
>   - MW-401: chloride, sodium, specific conductance
>   - MW-403: the same five as above
>   - MW-404: ammonia, chloride, sodium, arsenic, manganese
>   - MW-405: chloride
> - **Decreasing (2):** nitrate+nitrite at MW-402 and MW-404.
> - **No significant trend:** 25 pairs.
> - **Not tested (7):** over 50% nondetect. These are ammonia at every well but MW-404, and arsenic at MW-401 and MW-406.
>
> **Ruth, for the letter**
> - MW-404's falling nitrate may not be an improvement. Ammonia, arsenic and manganese are rising there, and the field sheet shows DO 0.6 mg/L, ORP -38 mV and a sulfur odor. That pattern suggests reducing conditions, but the plan doesn't test for it.
> - MW-401 is upgradient, so its chloride exceedance needs careful wording.
>
> **Kenneth**
> - **Pasted values:** only the Shapiro-Wilk W and p values are pasted (SciPy 1.18.1, labeled on Calc A). All other statistics and limits are live formulas. I added three sheets for tracing: Calc A, Calc C and Plan inputs.
> - **Checks:** a separate Python calculation matched all 48 pairs. I recalculated the workbook in LibreOffice, not Excel.
> - **Data run:** 1,238 results. Early arsenic and manganese were converted from mg/L to µg/L. The two rejected MW-405 results (chloride and sodium, 2020-Q4) are out, so n = 9 and κ = 3.15. MW-403 has no 2023-Q1 round.
> - **My reading of the plan:** Sen slopes use the scheduled year, so the April 2024 round counts as Q1.
> - **Worth a look:** the lognormal manganese limit at MW-405 is 289 µg/L, against a highest background result of 124. It follows the plan, but that pair will rarely flag.
>
> **Keoni**
> - Wednesday, April 29 is inside the 30-to-60-day window for all 10 rows. Table D prints on one page.
> - Nine rows need lab analysis. Specific conductance at MW-403 is a meter reading, so no bottle.
> - The list doesn't count bottles for a duplicate or blank.
>
> **Next quarter:** add the new rows to Data and change the current round on Plan inputs. Titles, notes and the number of rows in Table D need updating by hand. Calc C has columns through 2026-Q4.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every limit, exceedance and trend from the original files, and all 48 pairs match. The plan's rules are followed, the formulas are live and traceable, and the resampling list is correct and prints on one page.
- **Nothing** (counts). I recalculated every limit, comparison and trend from the original files and all 48 pairs matched. The formulas are live, pasted figures are labelled with their software, and the resampling list prints clearly on one page.
- **Nothing**. I recalculated all 48 limits, comparisons and trends from the original files and every one matched. The workbook follows the plan, its figures can be traced, and the one-page resampling list gives the right wells and dates.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook follows the plan for all 48 well and parameter pairs. Every limit, exceedance, trend and resample date held up when recalculated from the source files. Formulas are live, data are traceable, and the resampling list prints on one page. No mistakes found.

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
| What it does best | Every limit and trend traces by live formula from a source-referenced data row to the final table, with the plan's rules followed exactly. | All 48 limits, comparisons and trends match an independent recalculation, and live formulas trace each one back to a sourced data row. | Every limit and trend runs on live formulas from a sourced data sheet, with correct handling of unit changes, rejected results and the missed round. |
| What holds it back | The calculation sheets and array-style formulas are dense, and the wide Data sheet prints too small to read on paper. | The calculation and data sheets are wide and dense, with long formulas that take the reviewer some effort to follow. | The calculation and data sheets are dense and print very small, so checking them takes some patience on screen. |
| Why this grade | All 48 pairs are evaluated correctly, the traps in the data (mixed units, rejected results, a late round) are handled, the reviewer can trace every number, and the resampling list prints on one clear page. | I recalculated every limit, exceedance and trend and found no errors. It avoids the unit, rejected-data and late-round traps, labels the pasted statistics, and gives the field crew a clear one-page resampling list. | All 48 pairs are evaluated as the plan requires, and the data I checked matched the source. The reviewer can trace every number, and the one-page resampling list is ready for ordering bottles. Most professionals would leave more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent recalculation from the source files matched every limit, exceedance and trend for all 48 pairs. The resampling list fits one page and is correct. The incomplete update instructions only matter next quarter.
- **Nothing** (counts). I recalculated all 48 limits, comparisons and trends from the source files and every one matched. The tables follow the plan and the bottle list prints on one page. The incomplete update notes only matter next quarter.
- **Nothing**. An independent recalculation matched every limit, exceedance and trend for all 48 pairs. The formulas can be traced, and the resampling page prints on one sheet. The incomplete update instructions affect only next quarter.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message's list of hand updates for next quarter is incomplete. The expected result count (1238), the planned resample date and Table D's row-by-row decimal formats also need changing, or checks fail and some limits show wrongly rounded. This quarter's results are unaffected. *(reasoning or advice)*

The verdict: The workbook is sound: all 48 limits, comparisons and trend results match an independent recalculation from the source files, and the resampling list is correct and prints on one page. The only fault is an incomplete note on updating it next quarter.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | All 48 limits and trends are correct and traceable through live formulas back to each source row, with pasted software values labeled. | Every limit and trend traces through live formulas to a row-referenced data sheet, and the results for all 48 pairs are correct. | Every limit and trend for all 48 pairs is correct and traceable through live formulas back to the source row. |
| What holds it back | The instructions for reusing the workbook next quarter leave out a few manual updates, such as the result count and resample date. | The instructions for updating the workbook next quarter leave out a few manual changes, such as the expected result count and Table D's number formats. | The instructions for reusing the workbook next quarter leave out a few items that must be changed by hand. |
| Why this grade | It follows the plan exactly, handles the traps in the old data, and gives each of the three readers what they need. The only confirmed slip affects next quarter's setup, not these results. | It follows the plan exactly, handles the rejected results, unit changes and missed round correctly, and lets the reviewer trace every number. The resampling list is ready to use. Most professionals would slip somewhere or leave less traceable work. | I recalculated all 48 limits and trends independently and every one matched. The data traps were handled correctly, the formulas can be traced, and the one-page resampling list is ready to use. Only next quarter's update notes are incomplete. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 48 background limits in Python from inputs/ (nondetect rule, Shapiro-Wilk, log step, kappa for n = 9 and 10, nonparametric, quantification rule). Every mean, SD, W, p, method and limit in Table A matched to within 1e-9.
- Compared all 48 March 2026 results, dates and statuses in Table B with the EDD, field summary and limits. All matched, with the same 10 initial exceedances.
- Recomputed Seasonal Kendall S, tie-corrected variance, Z, p and Sen slope for every pair. All of Table C matched: 14 increasing, 2 decreasing, 25 no trend, 7 not tested.
- Checked Table D's 10 rows and 30/60-day windows (Apr 16 to May 16; Apr 17 to May 17). Correct, April 29 is inside every window, and the sheet prints on one page.
- Traced all 1,238 Data rows to their cited source row or line. Values, qualifiers, units, dates and sample IDs agree. Duplicates, blanks, sulfate, pH and the two R results are excluded, and the mg/L to µg/L conversion is right.
- Checked formula patterns down every column of Tables A to D, Data, Calc A and Calc C. They are consistent, with no pasted values except the labeled SciPy W and p.
- Recalculated the workbook in LibreOffice: no errors and the same values.
- Reran Shapiro-Wilk in SciPy 1.18.1: the pasted values match at full precision.
- Checked the message's counts and statements (exceedances, trends, MW-405 manganese 289 vs 124, MW-404 field readings, 9 lab rows) against the files. All true.
- Viewed the page images of Tables A to D and sample Data pages. Required columns are present, display rounding follows the plan, and nothing in Tables A to D is cut off or overlapping.

Inspector 2:

- Recalculated all 48 background limits in Python from the raw inputs (n, nondetects, mean/SD, Shapiro-Wilk, method, κ or false positive rate): all match Table A
- Recalculated all 48 Q1 2026 comparisons from the EDD and field summary: the same 10 initial exceedances as Tables B and D
- Recalculated Seasonal Kendall S, tie-corrected variance, Z, p and Sen slope for all 48 pairs: all match Table C (14 increasing, 2 decreasing, 25 no trend, 7 not tested)
- Traced all 1,238 Data rows to their source rows: sample IDs, dates, results, qualifiers, RLs and units all agree; duplicates, blanks and R results are excluded; mg/L metals are converted
- Checked formulas down the columns: consistent, with no error cells; only the Shapiro-Wilk W and p values are pasted, and they are labelled SciPy 1.18.1
- Recalculated the workbook in LibreOffice: no difference from the stored values
- Checked resample windows: 16 Apr to 16 May and 17 Apr to 17 May are right, and 29 April falls inside all ten
- Viewed the pages for Tables A to D: each prints on one page, with limits and slopes to three significant figures and p shown as &lt;0.001 where due
- Checked the message's counts and figures (10 exceedances, κ 3.15, 289 vs 124 µg/L, 7 untested pairs): all correct
- Simulated the next-quarter rollover by adding 48 Q2 rows and changing the current round: the statistics update correctly, but some fixed items not named in the message go stale

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Ten of 48 well-parameter pairs are initial exceedances in 2026-Q1 (result vs limit): MW-401 chloride 25.2 vs 17.1 mg/L; MW-403 nitrate 9.48 vs 5.88, chloride 43.9 vs 21.1, sodium 17.2 vs 8.03, potassium 4.20 vs 2.90 mg/L, specific conductance 568 vs 504 uS/cm; MW-404 ammonia 0.16 vs 0.09 mg/L, arsenic 4.4 vs 3.31 ug/L, manganese 225 vs 101 ug/L; MW-406 ammonia 0.08 vs 0.05 mg/L (all-nondetect background). The other 38 are within limits.
   - The work **agrees**
2. Limit methods: 36 pairs normal, 2 lognormal (MW-401 manganese 66.5 ug/L, MW-405 manganese 289 ug/L), 3 nonparametric at 1.5% per-test false positive rate (MW-403 arsenic 1.7 ug/L with 4 of 10 nondetect, MW-404 ammonia 0.09 mg/L with 6 of 10 nondetect, MW-406 manganese 23.8 ug/L failing both Shapiro-Wilk tests), 7 under the quantification rule (ammonia at MW-401, 402, 403, 405, 406; arsenic at MW-401, 406).
   - The work **agrees**
3. MW-405 chloride and sodium have n = 9, because the 2020-Q4 results are R-qualified, so kappa is 3.15: limits 20.7 and 8.59 mg/L. All other background sets have n = 10 (kappa 2.99). MW-402 arsenic has 1 of 10 nondetect, replaced by 0.5 ug/L, limit 2.85 ug/L. Arsenic and manganese through 2020-Q4 must be converted from mg/L to ug/L.
   - The work **differs, and the work is right**: MW-405 chloride limit is 15.3556 + 3.15 × 1.6794 = 20.646, so 20.6, not 20.7. Everything else matches.
4. Fourteen significant increasing trends (Seasonal Kendall, two-sided 0.05): MW-401 chloride, sodium, specific conductance; MW-403 nitrate, chloride, sodium, potassium, specific conductance; MW-404 ammonia, chloride, sodium, arsenic, manganese; MW-405 chloride. Two decreasing: nitrate at MW-402 (-0.325 mg/L per year) and MW-404 (-0.282). No significant trend in 25 pairs.
   - The work **agrees**
5. Seven pairs are not tested for trend because over 50% of operating-period results are nondetect: ammonia at MW-401, 402, 403, 405, 406 and arsenic at MW-401, 406. MW-406 ammonia is therefore an initial exceedance with no trend test.
   - The work **agrees**
6. Trend check values: MW-403 nitrate n = 15 (2023-Q1 missed), S = 20, Var S = 28.67, Z = 3.549, p &lt; 0.001, slope 1.28 mg/L per year; MW-401 chloride n = 16, S = 22, Var S = 34.67, Z = 3.567, slope 2.75 mg/L per year; MW-404 manganese S = 16, Z = 2.548, p = 0.011, slope 29.5 ug/L per year; MW-404 ammonia S = 14, Var S = 30.00, p = 0.018, slope 0.0167 mg/L per year.
   - The work **agrees**
7. Resample windows, 30 to 60 days after sampling: MW-401 and MW-403 (sampled 17 March 2026) 16 April to 16 May 2026; MW-404 and MW-406 (sampled 18 March) 17 April to 17 May 2026. The planned 29 April date falls inside both. The list has ten rows over four wells.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
