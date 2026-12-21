# Analyze ladder rack drag from coastdown tests

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › everyday assignment for O\*NET task 16437

> **O\*NET task:** Design or analyze automobile systems in areas such as aerodynamics, alternate fuels, ergonomics, hybrid power, brakes, transmissions, steering, calibration, safety, or diagnostics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from road-test data how much air drag and driving range two roof ladder racks cost an electric van, and report whether the new design meets its target. |
|:---|:---|
| Employer (invented) | Padden Creek Vehicle Engineering, Bellingham, WA |
| To hand over | Test report (PDF) and Excel data-reduction workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Abigail Garza <abigail@tenmilerack.com>  
> **To:** Arthur Johnston <arthur@paddencreekvehicle.com>  
> **Cc:** Vincent Peters <vincent@tenmilerack.com>  
> **Date:** Tuesday, January 13, 2026, 9:12 AM  
> **Subject:** E-Transit rack coastdowns, plan PC-25-031
>
> Arthur,
>
> Here is everything from our coastdown day in October on the E-Transit. We ran it to the test plan Christine wrote for us: bare roof, our current LR-200 ladder rack, the new LR-300 prototype, then bare again. Jerry drove and Brittany ran the logger and the weather station.
>
> Please work up the data and send us:
>
> 1. A test report (PDF) with the results listed in section 7 of the plan for all three roofs, and what each rack adds over the bare van. A few pages with the charts you would normally include is fine.
> 2. The Excel workbook behind it, run by run, so we can see which runs were used and how the numbers were reached.
>
> Two things get decided from the report, so please answer them plainly near the front:
>
> - Does the LR-300 meet our target of adding no more than half the drag area the LR-200 adds? Vincent is holding the extrusion tooling order for this. The die quote is good through January 30.
> - How many miles of range does each rack cost at a steady 65 mph, empty? We want to print one number per rack on the product sheet, so give us figures you would stand behind, and tell us what conditions have to be printed with them.
>
> Vincent owns the shop and will read the report himself. He knows vans and racks well but has not seen a coastdown report before.
>
> We need both files by Friday, January 23.
>
> Attached:
> - PC-25-031_test_plan.pdf
> - run_log_2025-10-18.xlsx (run log, plus a second sheet with the van, scale weights and racks)
> - set1_bare_AM.csv, set2_LR200.csv, set3_LR300.csv, set4_bare_PM.csv (logger files)
> - weather_2025-10-18.csv
>
> Thanks,  
> Abigail Garza  
> Product Manager, Tenmile Rack & Upfit  
> Ferndale, WA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PC-25-031\_test\_plan.pdf](inputs/PC-25-031_test_plan.pdf) · PDF, 6 KB
- [run\_log\_2025-10-18.xlsx](inputs/run_log_2025-10-18.xlsx) · Excel workbook, 9 KB
- [set1\_bare\_AM.csv](inputs/set1_bare_AM.csv) · CSV table, 291 KB
- [set2\_LR200.csv](inputs/set2_LR200.csv) · CSV table, 348 KB
- [set3\_LR300.csv](inputs/set3_LR300.csv) · CSV table, 319 KB
- [set4\_bare\_PM.csv](inputs/set4_bare_PM.csv) · CSV table, 253 KB
- [weather\_2025-10-18.csv](inputs/weather_2025-10-18.csv) · CSV table, 21 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PC-25-031\_coastdown\_report.pdf](output/PC-25-031_coastdown_report.pdf) · PDF, 393 KB
- [PC-25-031\_coastdown\_workbook.xlsx](output/PC-25-031_coastdown_workbook.xlsx) · Excel workbook, 339 KB

PC-25-031\_coastdown\_report.pdf (the first 2 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="PC-25-031_coastdown_report.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PC-25-031_coastdown_report.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Abigail,
>
> The report and the workbook behind it are ready. The two answers are on page 1 of the report.
>
> **Does the LR-300 meet the target? Yes.** It adds 0.87 ft² of drag area, and the LR-200 adds 2.70 ft². That is 32% of the LR-200's figure, against your limit of 50%. Allowing for test scatter, it could be anywhere from 24% to 40%, which is still under the limit.
>
> Drag is no reason for Vincent to hold the tooling order. The result covers the whole prototype as tested: foil bars, lower height and front deflector together. If production changes any of those, or the deflector becomes an option, this result no longer applies.
>
> **Miles lost at a steady 65 mph, rack empty**
>
> | Rack | Calculated | Print |
> |---|---|---|
> | LR-200 | 12.5 ± 1.2 | about 12 miles |
> | LR-300 | 4.9 ± 1.4 | about 5 miles |
>
> The LR-200 figure is 12.49, right between 12 and 13. I recommend 12 because it avoids overstating what the LR-300 saves.
>
> Page 1 has wording you can paste into the product sheet, with the conditions that must be printed alongside. Three of them matter most:
> - **"Empty" means an empty rack, not an empty van.** The van weighed 6,420 lb before the racks went on, with the driver, the logger operator and ballast on board.
> - **The miles apply to the 68 kWh battery.** A van with a bigger battery would lose more miles to the same rack.
> - **Neither rack was tested with ladders on it.** We have no figure for a loaded rack.
>
> **Runs left out**
> - **Runs 17 and 18 (LR-200):** the log marks both "ok", but wind, gusts and crosswind were all over the plan's limits. Including them would change little.
> - **Run 28 (LR-300):** Jerry braked for the pickup. Run 29 replaces it.
>
> That leaves exactly five good pairs for each rack, the plan's minimum, and nine for the bare van. The bare van read the same morning and afternoon, within test scatter.
>
> This was one van, one prototype and one day. I suggest a short repeat on a production LR-300 before you drop "tested as a prototype" from the sheet.
>
> Files are in output/:
> - PC-25-031_coastdown_report.pdf
> - PC-25-031_coastdown_workbook.xlsx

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

- **Nothing**. Both questions are answered plainly on page one. Recalculating from the raw logger files gave the same drag and range figures. The windy and braked runs are rightly left out, and the printing conditions are supplied.
- **Nothing** (counts). Recalculating from the raw logger files gave the same drag and range figures. The bad runs were correctly excluded, both decisions are answered plainly on page one, and the print conditions are supplied.
- **Nothing**. Both questions are answered plainly on page one. Recalculating from the raw test files gave the same drag and range figures. The windy and braked runs were rightly excluded, and the conditions to print are supplied.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report answers both questions plainly on page one: the new rack meets the drag target, and the racks cost about 12 and 5 miles. Recalculating from the raw logger files gave the same results, and no mistakes were found.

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
| What it does best | Answers both decisions on page one with correct, reproducible figures, honest uncertainty, and ready-to-print wording with its conditions. | Answers both decisions on page one with correct figures, honest uncertainty and ready-to-print wording, all traceable run by run in a live workbook. | Answers both decisions plainly on page one, with correct figures, honest error bands and ready-to-print product sheet wording. |
| What holds it back | The curve fits and method cross-checks are pasted into the workbook as values, so the client cannot trace them back to raw logger data. | The curve fits were done outside the workbook and pasted in, and the long tables and ± figures are dense for a shop owner. | The curve fits and alternative-method checks were run outside the workbook and pasted in, so those steps cannot be fully traced there. |
| Why this grade | I recalculated the results from the raw logs and they matched. It caught the windy pair the log marked as fine, answered both questions plainly, and explained limits a shop owner can follow. | My own rework of the raw data gave the same drag and range figures. It caught the windy pair the log marked ok, answers both questions plainly, and limits what the result covers. Few professionals would do all that. | I recalculated the results from the raw logger files and they matched. It caught the windy pair the log had marked ok, gave clear answers a shop owner can act on, and stated the limits honestly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both questions are answered plainly on page 1. Recalculating from the raw logger files gave the same drag and range figures. The right runs were excluded, and the printing conditions and limits are clearly stated.
- **Nothing** (counts). Both decisions are answered plainly on page 1. Recalculating from the raw logger files gave the same drag and range figures. The windy and braked runs were rightly left out, and the print conditions are supplied.
- **Nothing**. Both questions are answered plainly on page 1. Reworking the raw test data gave the same drag and range figures. The windy and braked runs were rightly left out, and the print conditions are supplied.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The report answers both questions plainly on page 1, and its figures hold up when recalculated from the raw test data. It rejects the right runs and states the conditions to print. No real mistakes were found.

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
| What it does best | Answers both decisions on page one with sound numbers, error bands and ready-to-print wording, backed by a traceable run-by-run workbook. | Answers both decisions on page one with correct, traceable figures, honest uncertainty and product-sheet wording ready to paste. | Answers both decisions on page 1 with correct, checkable numbers, honest error bands and ready-to-print product sheet wording. |
| What holds it back | The curve fit for each run was done outside the workbook and pasted in, so that one step cannot be recalculated there. | The curve fits are pasted into the workbook as values, so that one step cannot be recalculated there. | The curve fits for each run are pasted into the workbook as values, so that one step cannot be recalculated there. |
| Why this grade | It gives the shop owner a clear yes on the target and one printable mileage figure per rack, with the needed conditions. It catches the windy runs the log marked ok and tests how firm the answers are. | My own recalculation from the raw logs matched its drag and range figures. It caught the windy runs the log marked "ok", answers both questions plainly, and explains the test clearly to a shop owner. | I reworked the raw logger data and got the same drag and range figures. It caught the windy runs the log marked "ok", explains results plainly to a shop owner, and states clearly what the numbers do not cover. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted all 41 logger runs (70 to 15 mph, two-term) from the CSVs with my own code: F0 and F2 for every run used match the workbook.
- Averaged the weather over each coast with end-of-minute stamps: wind, gust, crosswind, temperature and pressure match for every run.
- Applied plan section 5 limits: only runs 17 and 18 (wind, gust, crosswind) and run 28 (brake) fail. Good pairs are 9 bare, 5 LR-200 and 5 LR-300, as reported.
- Recomputed the reduction (w² term, temperature, air density): CdA is 17.38, 20.08 and 18.25 ft². Added CdA is 2.70 and 0.87 ft², ratio 32%, so the target verdict holds.
- Recomputed range at 65 mph: 12.49 miles lost for the LR-200 and 4.87 for the LR-300, as reported.
- Read through the t-based and Welch intervals and the ratio interval with its shared bare-van mean: formulas are sound and 24% to 40% follows from them.
- Re-ran the three alternative fit windows and wrote my own joint wind and grade fit: added CdA, miles lost and the 0.10% grade agree with the pasted values.
- Traced the Conditions sheet formulas and checked the report's section 7 table, the 5 lbf overlap claim and the 500 lb lighter claim: all agree.
- Recalculated the workbook in LibreOffice: no values changed. The #N/A cells on Fit check are only points outside the fit window, left as chart gaps.
- Compared the Traces sheet with the logger CSVs for all 41 runs: identical.
- Checked weights, ticket numbers, inertia, rack dimensions, dates, names and range inputs against the plan and run log: all match.
- Viewed all five report pages and the workbook pages: charts match the data and nothing is cut off or overlapping.
- Checked every plan section 7 result, both decision answers, the print conditions and the message: all present and consistent with the files.

Inspector 2:

- Refitted all usable runs from the raw logger files (70 to 15 mph): per-run F0 and F2 match the workbook, with at most about 0.02 lbf difference in F0
- Recomputed weather averages, gusts and crosswinds with end-of-minute stamps: only runs 17 and 18 break the wind limits, and only run 28 has brake use, so the exclusions are right
- Recomputed pair averaging, wind, temperature and density corrections: CdA is 17.38, 20.08 and 18.25 ft², as reported
- Recomputed added CdA (2.70 and 0.87 ft²), the 32% share, and the standard errors behind the confidence intervals: they match
- Recomputed energy and range at 55, 65 and 70 mph: they match, including 12.49 and 4.87 miles lost at 65 mph
- Independently repeated the three other fit windows and the joint wind-and-grade fit: share 31% to 33%, LR-200 loss 12.4 to 12.7 miles, grade about 0.10%, as claimed
- Compared the Traces and Weather log sheets with the input files: no mismatches
- Recalculated the whole workbook in LibreOffice: no differences from the stored values; the only #N/A cells are the deliberate blanks on the Fit check chart sheet
- Checked weights, inertia, rack dimensions, limits, range inputs, dates and names against the plan and run log: all agree
- Checked the sensitivity table, the 5 lbf overlap statement, the drift figures and the pair 9 statements: all hold
- Checked the plan section 7 list and the brief's two questions against the report: everything asked for is present
- Viewed all report pages and the workbook page images: charts are readable and agree with the tables

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Runs used: 19 good pairs of 20 (bare 9, LR-200 5, LR-300 5). Pair 9 (runs 17 and 18) is out on wind: run averages about 10 to 12 mph, gusts about 14 to 16 mph, crosswind above 5 mph, against plan limits of 10, 12.3 and 5. Run 28 was braked at about 45 mph and is replaced by run 29 in pair 14.
   - The work **agrees**
2. Effective mass adds about 96.6 kg (213 lb) to scale weight for rotating parts: (4 x 1.85 + 4.1) / 0.345^2. Scale weights are 6,420, 6,580 and 6,520 lb.
   - The work **agrees**
3. CdA at reference conditions: bare about 17.4 ft2 (1.61 m2), LR-200 about 20.1 ft2 (1.87 m2), LR-300 about 18.2 ft2 (1.69 to 1.70 m2). 95% intervals are about +/-0.2 ft2 each. Sound fitting methods agree within about 1%.
   - The work **agrees**
4. Corrected coefficients: bare F0 65.3 lbf, F2 0.0423 lbf/mph2; LR-200 F0 66.7, F2 0.0489; LR-300 F0 67.0, F2 0.0444 to 0.0445. Reference is 68 F, 29.00 inHg, dry air density 1.167 kg/m3.
   - The work **agrees**
5. Added CdA: LR-200 about 2.7 ft2 (0.25 m2), LR-300 about 0.85 ft2 (0.08 m2), each about +/-0.25 ft2. The LR-300 adds about 32% of what the LR-200 adds, so it meets the no-more-than-half target, including after allowing for the scatter (upper end roughly 40 to 45%).
   - The work **agrees**
6. At steady 65 mph: road load about 244, 273 and 255 lbf; battery energy about 570, 637 and 595 Wh/mi; range about 119, 107 and 114 miles (bare, LR-200, LR-300), from 68 kWh, 0.87 efficiency and 0.8 kW accessories.
   - The work **agrees**
7. Range lost at 65 mph, empty rack: LR-200 about 12.5 miles (12 to 13), LR-300 about 5 miles. At 55 mph range is about 149, 135 and 143 miles; at 70 mph about 107, 95.5 and 103 miles.
   - The work **agrees**
8. Drift check: morning and afternoon bare-van sets agree within about 0.5% on CdA and about 1% on corrected F0, so pooling them is justified.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
