# Compare production costs of two door operators

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electro-Mechanical and Mechatronics Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22007

> **O\*NET task:** Conduct statistical studies to analyze or compare production costs for sustainable and nonsustainable designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use pilot-build records to work out whether a recycled-content door operator costs too much more to make than the current one, and report the result. |
|:---|:---|
| Employer (invented) | Kedvale Entrance Systems, Inc., Chicago, IL |
| To hand over | Word study report and Excel workbook with live formulas |
| Time a person needs from scratch | **23 hours** (three estimates: 22, 23, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order:** ME-26-0038  
> **Opened:** Monday, January 12, 2026  
> **Requested by:** Priya Garza, Manufacturing Engineering Manager (pgarza@kedvale-entrance.com)  
> **Assigned to:** Process Lab, electromechanical technician  
> **Due:** Tuesday, January 20, 2026  
> **Reference:** ECR-2291, KS-40R pilot
>
> **Subject:** Production cost study, KS-40 vs. KS-40R
>
> The pilot lots are finished and I need the cost study for the January 22 design review. KS-40 is our current swing door operator. KS-40R is the recycled-content, serviceable version. We built 18 pairs of lots on Line 3 from October to December.
>
> Beverly Adams in Product Management will use the study to decide whether KS-40R goes ahead. Her limit is \$6.00 per unit over KS-40, one-time cost included.
>
> Please work out:
>
> 1. Unit production cost of each design and the difference, with 95% confidence intervals.
> 2. Where the difference comes from, by cost element, and which elements really differ between the designs.
> 3. Whether the extra labor on KS-40R leveled off once the crews were qualified.
> 4. Whether KS-40R meets the \$6.00 limit, for all 18 pairs and for the 12 qualified pairs, and what you recommend.
> 5. What the change would cost per year at plan volume.
>
> Follow MEP-114. Use the FY2026 rates and standard costs for everything, even though the lots were built in 2025.
>
> Hand over:
>
> - The study report (Word), written so Beverly can read it without the workbook
> - The study workbook (Excel), with live formulas so Julie Fields can change a rate and see the result move
>
> Attached:
>
> - PB-25-017_KS-40R_pilot_build_plan.pdf
> - MEP-114_cost_comparison_studies.docx
> - pilot_lot_log.xlsx (lots, meter readings, scrapped parts, waste)
> - pilot_labor_tickets.csv
> - KS40_KS40R_costed_BOM.xlsx
> - FY2026_cost_rates.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FY2026\_cost\_rates.xlsx](inputs/FY2026_cost_rates.xlsx) · Excel workbook, 7 KB
- [KS40\_KS40R\_costed\_BOM.xlsx](inputs/KS40_KS40R_costed_BOM.xlsx) · Excel workbook, 12 KB
- [MEP-114\_cost\_comparison\_studies.docx](inputs/MEP-114_cost_comparison_studies.docx) · Word document, 39 KB
- [PB-25-017\_KS-40R\_pilot\_build\_plan.pdf](inputs/PB-25-017_KS-40R_pilot_build_plan.pdf) · PDF, 6 KB
- [pilot\_labor\_tickets.csv](inputs/pilot_labor_tickets.csv) · CSV table, 48 KB
- [pilot\_lot\_log.xlsx](inputs/pilot_lot_log.xlsx) · Excel workbook, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KS-40R\_cost\_study\_report.docx](output/KS-40R_cost_study_report.docx) · Word document, 207 KB
- [KS-40R\_cost\_study\_workbook.xlsx](output/KS-40R_cost_study_workbook.xlsx) · Excel workbook, 162 KB

KS-40R\_cost\_study\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="KS-40R_cost_study_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="KS-40R_cost_study_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Priya,
>
> The cost study for ME-26-0038 is finished: a four-page report for Beverly and a live workbook for Julie. **KS-40R meets the \$6.00 limit on the 12 qualified pairs, and I recommend going ahead. On all 18 pairs the data does not settle it.**
>
> | Per good unit | All 18 pairs | 12 qualified pairs |
> |---|---|---|
> | KS-40 | \$260.57 (\$259.93 to \$261.22) | \$260.63 (\$259.77 to \$261.49) |
> | KS-40R | \$265.14 (\$263.85 to \$266.42) | \$263.62 (\$263.05 to \$264.18) |
> | Difference | \$4.56 (\$3.18 to \$5.94) | \$2.98 (\$2.05 to \$3.92) |
> | Difference with one-time cost | **\$5.90 (\$4.51 to \$7.28)** | **\$4.32 (\$3.38 to \$5.26)** |
> | Added cost per year, one-time cost included | \$56,600 | \$41,500 |
>
> Ranges are 95% confidence intervals.
>
> - **Where the difference comes from (qualified pairs):** Material adds \$5.47 and direct labor \$0.60. Energy takes off \$1.06 and waste \$0.78, and all four of these differences are real. Scrap is \$1.09 lower, which is likely but not firm. Rework shows no difference.
> - **Labor:** The extra labor leveled off, but not to zero. It fell from about \$6.93 per unit on each crew's first lot to an average of \$0.60 after sign-off, with no significant trend since.
>
> **Before the review**
> 1. **Beverly needs to agree that the 12 qualified pairs decide it.** The build plan asks for both sets but does not say which one governs. I used the qualified pairs because production will be built by qualified crews.
> 2. **The recycled extrusion price is the main risk.** A rise of about 2.7% would push the top of the interval to \$6.00. I suggest getting a firm price before release.
> 3. **Crew 2 on its own is not settled.** Its six qualified pairs average \$5.02, with an interval of \$3.60 to \$6.44. The gap from crew 1 is almost all scrap and could be chance. With no credit for lower scrap, the 12 pairs together still meet the limit.
>
> **Records:** All 36 lots stay in. I left out one voided ticket and three down-time tickets, as MEP-114 requires. I added the two meter readings from the meter change on L3-2419. The 20-piece lot is costed on 20 units.
>
> Julie can change the yellow cells on the Rates and BOM sheets and the results will update. The report's numbers are fixed, so a rate change means updating the report too. It shows "Process Lab" as the preparer; add a name if you want one.
>
> Files are in output/:
> - KS-40R_cost_study_report.docx
> - KS-40R_cost_study_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The report answers all five questions, follows the company procedure and is backed by a live workbook whose totals agree. The two known gaps are small and would not change the decision or any conclusion.
- **Nothing** (counts). I rebuilt the main cost differences from the raw records and they match. The report answers all five questions, and the workbook updates when a rate changes. The two known gaps would not change Beverly's decision.
- **Nothing**. Recalculating from the raw records gave the same costs, ranges and limit result. All five questions are answered clearly, and the workbook's formulas are live. The two confirmed gaps are minor and would not change the decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The report gives a 95% range for extra labor over all 18 pairs but does not say this data failed the study's own normality check, which the workbook records. The company procedure asks for assumption checks to be shown. The conclusions do not change. *(missing)*
2. The report says every figure is in the workbook, but the first-year cash figure of about \$67,100 is not there. The number is correct, but it cannot be traced and will not update when a rate changes. *(fact or figure)*

The verdict: The study answers all five questions correctly, with a clear recommendation, honest limits and a live workbook. Its only faults are small: one failed statistical check goes unmentioned in the report, and one correct cash figure is missing from the workbook.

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
| What it does best | It gives a clear, correct go-ahead on page one, then tests how easily that answer could change, backed by a fully live workbook. | It gives a clear go-ahead on page one, backed by the correct paired analysis, honest limits and a fully live, cross-checked workbook. | It gives a correct, clear go-ahead answer, then stress-tests it against scrap, crew, price and volume changes, backed by a live workbook. |
| What holds it back | The report is dense with statistics for a product manager, and does not mention that the 18-pair labor data failed its normality check. | The report omits that the 18-pair labor data failed its normality check, and its dense statistics tables ask a lot of a product manager. | The report does not say that the 18-pair extra-labor data failed the normality check recorded in its own workbook. |
| Why this grade | All five questions are answered correctly under the company procedure, and the traps in the records were handled. The manager gets a usable decision with its risks stated. The two confirmed slips change nothing. | All five questions are answered correctly under the company procedure, record traps such as the meter change and voided ticket are handled, and the recommendation is tested against realistic risks. The two slips change nothing. | All five questions are answered correctly under the company procedure, and the traps in the shop records were caught. The manager gets a clear decision with its risks stated. The two confirmed slips change nothing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main costs from the raw records and they match. All five questions are answered by the company procedure, and the workbook is live. The two known gaps are small and would not change the decision.
- **Nothing** (counts). Recalculating from the raw records gave the same cost differences, and the workbook updates when rates change. All five questions are answered clearly. The two known gaps are small side points that would not change the decision.
- **Nothing**. I recalculated the main cost differences from the raw records and they match. All five questions are answered by the company's rules. The two confirmed gaps are small and change neither the result nor the recommendation.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The report's "Assumptions checked" paragraph gives only the passing normality check. It does not say that the extra-labor difference over all 18 pairs failed the same check in the workbook, yet it prints that range (\$0.77 to \$2.95) without a caution. *(missing)*
2. The report says every figure is in the workbook, but the first-year cash figure of about \$67,100 is not calculated there. The figure is correct, but it will not update if a rate is changed. *(fact or figure)*

The verdict: The study answers all five questions correctly, gives a sound and candid go-ahead recommendation, and comes with a workbook that updates when rates change. Its only faults are small: one failed statistical check goes unmentioned in the report, and one cash figure is missing from the workbook.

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
| What it does best | Gives a correct, clearly qualified answer on the \$6.00 limit, then tests it against scrap, crew and price changes in a live workbook. | It puts a correct, properly paired cost answer on page one, then stress-tests the \$6.00 verdict and shows what could overturn it. | It answers the \$6.00 question correctly on page one, then stress-tests that answer against scrap, crew, short-lot and price changes. |
| What holds it back | The report is dense with statistics for a product manager, and it leaves out one failed normality check on the 18-pair labor figure. | The report is dense with statistics for a product manager and omits that the 18-pair labor figures failed the normality check. | The report is dense with statistics for a product manager and omits that the 18-pair labor difference failed the normality check. |
| Why this grade | All five questions are answered correctly under the company procedure. Traps in the records were handled, the decision is on page one, and the real risks are named. Most professionals would test the result far less. | All five questions are answered correctly, the traps in the records were handled, and the spreadsheet recalculates when rates change. It gives a clear recommendation with honest limits. The only slips are small and change no decision. | All five questions are answered correctly under the company's procedure. The traps in the records were handled, the workbook recalculates, and the recommendation names its real risks. The two known slips would not change any decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 36 lot costs from the tickets, meters, scrap, waste, BOMs and FY2026 rates: every unit cost, difference, SD and 95% interval in Tables 1 and 2 matches
- Limit check, one-time cost included: 18 pairs \$5.90 (\$4.51 to \$7.28) not settled, 12 qualified pairs \$4.32 (\$3.38 to \$5.26) meets; both agree with MEP-114 section 6
- Record traps (voided ticket 418644, three DWN tickets, meter change on L3-2419, meter multipliers, 20-piece lot, grade by operation): all handled correctly
- Labor by operation, leveling means and slopes, and trend, crew and build-order p values: all reproduced
- Table 4 cases, extrusion price margin, one-time cost and volume room, and requalification cost: all reproduced
- Yearly cost table and first-year cash figure: correct
- Raw data in the workbook compared with inputs cell by cell (493 tickets, lots, meters, scrap, waste, both BOMs): no mismatches
- Changed a labor rate, electricity, special waste, cover price, operation grade, volume, limit and confidence level, then recalculated: results and verdicts moved, with no errors and all tie-outs OK
- Viewed all four report pages and both figures: readable, and they match the data
- Checked deliverables against the brief and MEP-114 section 7: all five questions answered, four pages, result on page one, plots and limits of the study included

Inspector 2:

- Rebuilt all 36 lot costs from the raw tickets, meters, scrap, waste, BOMs and FY2026 rates. Every unit cost, difference, SD and 95% CI in Tables 1 and 2 matched (18 pairs \$5.90, \$4.51 to \$7.28; 12 qualified pairs \$4.32, \$3.38 to \$5.26).
- Checked the record traps: voided ticket 418644, three DWN tickets (92 min), meal minutes, M-34 meter change, x40 and x10 multipliers, and the 20-piece lot. All were handled correctly, and no posted tickets overlap for any employee.
- Compared the workbook's copied tickets, meter readings, scrap, waste and lot rows with inputs/. All were identical.
- Recomputed Table 3 material and labor by operation, and the leveling figures (\$6.93, \$2.33, \$1.08, \$0.60, slope -0.10, p = 0.21). All matched.
- Recomputed the Table 4 cases, the crew gap, the extrusion break-even (2.7%), the one-time cost and volume room, and the Table 5 yearly costs. All matched.
- Changed the G3 rate, electric and waste rates, an op grade, extrusion prices and plan volume, then recalculated in LibreOffice. Results and verdicts moved as they should, with no formula errors.
- Checked the MEP-114 rules: limit rule, three-year spread with no interest, exclusions, report length of four pages, plots, named method, and the result on page one. All were followed.
- Viewed the report pages and workbook page images. The charts match the data and nothing overlaps or is cut off.
- Compared the report's assumption statement with the workbook Checks sheet. One failed check is not disclosed in the report.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Unit production cost, all 18 pairs, mean of lot unit costs: KS-40 \$260.57 (95% CI 259.93 to 261.22), KS-40R \$265.14 (263.85 to 266.42). For the 12 qualified pairs: KS-40 \$260.63 (259.77 to 261.49), KS-40R \$263.62 (263.05 to 264.18). Lot cost is BOM material, SET and RUN labor, RWK labor, scrapped parts, kWh with meter multipliers, and waste, divided by good units. DWN and voided tickets are left out.
   - The work **agrees**
2. Difference before one-time cost, paired t on lot pairs: all 18 pairs +\$4.56 (SD 2.78, 95% CI 3.18 to 5.94, p &lt; 0.001). Qualified pairs 7 to 18: +\$2.98 (SD 1.48, CI 2.05 to 3.92, p &lt; 0.001).
   - The work **agrees**
3. One-time cost is \$38,400 over 28,800 units (3 years x 9,600), or \$1.33 per unit. With it the difference is +\$5.90 (CI 4.51 to 7.28) for all pairs and +\$4.32 (CI 3.38 to 5.26) for qualified pairs.
   - The work **agrees**
4. Against the \$6.00 limit under MEP-114 section 6: all 18 pairs do not settle it, because the mean is under but the interval crosses \$6.00. The 12 qualified pairs meet it, because the upper end is \$5.26. A sound recommendation is to go ahead on the basis of qualified crews, saying plainly that the all-pairs result is unsettled and that start-up lots cost more.
   - The work **agrees**
5. Difference by element, KS-40R minus KS-40, all pairs / qualified pairs: material +5.47 / +5.47 (fixed, from BOM totals \$242.984 and \$237.512); direct labor +1.86 / +0.60; rework -0.15 / -0.16; scrap -0.76 / -1.09; energy -1.07 / -1.06; waste -0.80 / -0.78.
   - The work **agrees**
6. Elements that differ: labor, scrap, energy and waste have 95% intervals that exclude zero in both sets. Scrap is the weakest (p = 0.032 for all pairs, 0.019 for qualified). Rework does not differ (p = 0.11 and 0.17). Material is a known standard-cost difference, so it has no sampling error.
   - The work **differs, and the work is right**: Same intervals and p values; it calls scrap 'likely, not firm' because five elements are tested at once, a sound caution.
7. Labor leveled off. The direct labor gap fell from about 11.5 to 12.1 min per unit in pairs 1 and 2 to about 3.5 to 4.0 in pairs 5 and 6, and averaged 0.78 min (\$0.60) over pairs 7 to 18. The slope of the dollar gap over pairs 7 to 18 is -\$0.04 per pair, p = 0.27, so no trend is left. A small steady gap remains.
   - The work **agrees**
8. Annual cost at 9,600 units: qualified pairs about \$28,700 recurring, or \$41,500 with one-time cost spread over three years (CI about \$32,400 to \$50,500). All pairs: about \$43,800 recurring, or \$56,600 with one-time cost (CI about \$43,300 to \$69,900).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
