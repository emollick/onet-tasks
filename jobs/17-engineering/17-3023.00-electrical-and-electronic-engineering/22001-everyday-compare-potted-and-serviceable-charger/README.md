# Compare potted and serviceable charger production costs

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronic Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22001

> **O\*NET task:** Conduct statistical studies to analyze or compare production costs for sustainable or nonsustainable designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use production lot records to test whether a repairable, recyclable battery charger costs more to build than the potted one, and write the report for a design review. |
|:---|:---|
| Employer (invented) | Falling Creek Power Products, Inc., Richmond, VA |
| To hand over | Word report with charts and Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Michelle Bowman, Manager, Product Engineering  
> **To:** Alan Alvarado, Engineering Technologist  
> **Date:** Monday, March 16, 2026  
> **Subject:** OBC-2425 cost study, potted vs. serviceable
>
> Alan,
>
> I need the production cost comparison on the two OBC-2425 charger designs for the design review on Thursday, March 26. The current one is the potted unit, 41-2425-06. The new one is the serviceable unit, 41-2425-10, with the gasketed die-cast housing and UV coating in place of the potting. It can be opened, repaired and taken apart for recycling, which is why we want it. The question for the review is what it costs us to build.
>
> Please follow EP-417. Use a standard lot of 120 for both designs. The gate for this review is \$4.50 a unit: the serviceable design can cost up to that much more than the potted one.
>
> The first four -10 production lots after the first article were the crew learning the job. Keep them in for the main result, but also show me the comparison without them.
>
> I also want to see where the difference comes from. People here assume the savings are in oven energy and I'd like to know if that's true.
>
> Production cost only. Monique Collins has the die-cast tooling and warranty side and will present it separately.
>
> Send me:
>
> 1. The report, in Word, two to four pages with the charts in it. It goes to the review board as is. Bernice Price and Peggy Boyd will be reading it without having seen any of the data, so put the answer up front.
> 2. The Excel workbook behind it. Joyce Austin will want to trace individual lots.
>
> I'd like both by end of day Friday, March 20.
>
> Attached are EP-417, the costed BOMs with the FY26 rates, the MES lot operations and material transactions, the cure energy log, and Agnieszka Hussain's notes on the odd lots.
>
> Thanks,  
> Michelle
>
> Michelle Bowman  
> Falling Creek Power Products, Inc.  
> Richmond, VA  
> mbowman@fallingcreekpower.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EP-417\_RevD\_Production\_Cost\_Comparison.pdf](inputs/EP-417_RevD_Production_Cost_Comparison.pdf) · PDF, 6 KB
- [L3\_Cure\_Energy\_Log.xlsx](inputs/L3_Cure_Energy_Log.xlsx) · Excel workbook, 10 KB
- [MES\_LotOps\_OBC-2425\_2026-03-13.csv](inputs/MES_LotOps_OBC-2425_2026-03-13.csv) · CSV table, 20 KB
- [MES\_MatlTrans\_OBC-2425\_2026-03-13.csv](inputs/MES_MatlTrans_OBC-2425_2026-03-13.csv) · CSV table, 9 KB
- [OBC-2425\_Costed\_BOMs\_FY26.xlsx](inputs/OBC-2425_Costed_BOMs_FY26.xlsx) · Excel workbook, 14 KB
- [RE\_OBC-2425\_lots\_for\_the\_cost\_study.eml](inputs/RE_OBC-2425_lots_for_the_cost_study.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OBC-2425\_Cost\_Study\_Report.docx](output/OBC-2425_Cost_Study_Report.docx) · Word document, 301 KB
- [OBC-2425\_Cost\_Study\_Workbook.xlsx](output/OBC-2425_Cost_Study_Workbook.xlsx) · Excel workbook, 108 KB

OBC-2425\_Cost\_Study\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OBC-2425_Cost_Study_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OBC-2425_Cost_Study_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Michelle,
>
> The report (Word, four pages) and the workbook behind it are done. The serviceable charger meets the \$4.50 gate.
>
> | Serviceable minus potted, \$ per good unit | Difference | 95% confidence interval | Gate |
> |---|---|---|---|
> | All production lots (main result) | \$2.00 | \$0.32 to \$3.69 | Meets |
> | Without the first four -10 lots | \$0.91 | −\$0.35 to \$2.17 | Meets |
>
> On average the potted unit costs \$131.11 and the serviceable unit \$133.11. Without the learning lots, the data no longer show a clear cost difference between the two.
>
> **The savings are not in oven energy.** Running the oven costs about 11 cents a unit, and the new design saves 10 of them. The large savings are potting compound (\$5.36) and scrap (\$3.83). The new design's parts cost \$11.49 more, which takes back all of the savings and leaves the \$2.00.
>
> **Points the board may raise**
> - **Part prices:** the main result has \$0.81 of room under the gate. If the serviceable parts came in more than about that much over standard cost, it would no longer pass.
> - **Lots left out:** I left out only the first article (25-4276) and the bio-compound trial (25-4401). The other odd lots Agnieszka listed are in, as EP-417 requires.
> - **One sensitive finding:** without the first four lots, the difference just becomes statistically significant if potted lot 25-4267 (twelve scrapped) is also dropped. It still meets the gate.
> - **Status LED lots:** the two -10 lots with the dim LEDs add about 12 cents to the serviceable average. I left them in.
>
> **For Joyce:** the Lot_Trace sheet works any lot in the study step by step from its records. Rates and the standard lot size are on one sheet, and the calculations are live formulas. The exception is the normality test figures, which Excel can't calculate, so I pasted them in and marked them.
>
> The report is dated March 20 and covers production cost only. It says Monique will present tooling and warranty separately.
>
> Alan
>
> Files are in output/:
> - OBC-2425_Cost_Study_Report.docx
> - OBC-2425_Cost_Study_Workbook.xlsx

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

- **Nothing**. I recalculated the costs from the source records and they match the report. It follows the company procedure, puts the answer first, settles the oven-energy question, and the workbook lets any lot be traced.
- **Nothing** (counts). I recalculated every lot from the source files and the costs, ranges and gate result matched. The report answers first, covers everything asked in four pages, and the workbook lets anyone trace a lot.
- **Nothing**. Recalculating every lot from the source records gave the same costs, difference and gate result. The report puts the answer first, answers the oven question, follows the company procedure, and the workbook lets anyone trace a lot.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report correctly shows the serviceable charger costs \$2.00 more per unit and passes the \$4.50 gate, and that the savings are not in oven energy. Recalculating from the source records reproduced its figures, the workbook traces every lot, and no real mistakes were found.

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
| What it does best | Puts the gate answer first and backs it with a live-formula workbook where any single lot can be traced step by step. | It gives the correct gate answer first, with and without the learning lots, and backs it with a live workbook that traces any lot. | It answers the gate question, the learning-lot question and the oven-energy question up front, with correct figures traceable to live lot-level formulas. |
| What holds it back | The checks section is dense with p-values and test names for board members who have not seen the data. | The checks section is dense with statistics for board members who have not seen the data. | The checks section is heavy on statistics for board members who have not seen the data. |
| Why this grade | It follows the company procedure fully, gets the costs right, including the oven meter multiplier, and answers all three of the manager's questions on page one. Most professionals would miss a step or deliver a less traceable workbook. | I recalculated the lot costs and main results from the source records and they matched. The report follows the company procedure, settles the oven-energy question, states its limits and could go to the board unchanged. | The report follows the company procedure closely, avoids the traps in the data, and gives a clear, correct answer. The workbook lets Accounting trace any lot. Most professionals would miss a required check or present it less clearly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the costs from the raw records and got the same answer: \$2.00 more per unit, within the \$4.50 limit. The report follows the company procedure, answers every question up front, and the workbook lets any lot be traced.
- **Nothing** (counts). I recalculated the lot costs and main comparisons from the source records, and they match. The right lots are excluded, company procedure is followed, the answer comes first, and the workbook lets accounting trace any lot.
- **Nothing**. Recalculating every lot from the source records gave the same costs, intervals and pass result. The report answers all her questions up front in four pages, and the workbook lets accounting trace any lot.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The study correctly shows the serviceable charger costs \$2.00 more per unit and passes the \$4.50 gate, with savings from compound and scrap, not oven energy. The figures hold up when recalculated from the source records, any lot can be traced, and nothing material is wrong.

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
| What it does best | It gives the correct gate result up front, shows savings come from compound and scrap rather than oven energy, and backs it with a fully traceable workbook. | It gives the gate answer first, backed by correct figures and a live workbook that traces any lot step by step. | The gate answer is correct, comes first, and can be traced from any single lot through live formulas. |
| What holds it back | The checks section is dense with statistics for board members who have not seen the data, and the last page is mostly empty. | The checks section is dense with statistics for board members who have not seen the data. | The checks section is dense with statistics for board members who have not seen the data. |
| Why this grade | I recalculated the main figures from the raw records and they matched exactly. It follows the company procedure, answers every question asked, warns how thin the margin is, and lets accounting trace any lot. | My own recalculation from the raw records matched the average costs. The report follows the company procedure, settles the oven-energy question, states its limits honestly, and could go to the board as is. | I recalculated the cost difference from the raw records and it matched. The report follows the company procedure, answers the oven-energy question plainly, states its limits, and comes with a workbook that checks itself. Few professionals would deliver this much. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 39 study lots from the MES, energy log, BOM and rate files using EP-417 4.2-4.3: every total and all seven elements match the Lot\_Cost sheet to rounding error
- Reran the Welch comparison: all lots \$2.00 (0.32 to 3.69, p 0.022) and without the first four \$0.91 (-0.35 to 2.17, p 0.150); both match and both meet the \$4.50 gate
- Reran the element differences and confidence intervals, with and without the first four lots: Table 3 matches
- Reran the outlier repeats (less 25-4267, less 25-4336, and first four plus 25-4267), the rank tests and Shapiro-Wilk: Table 4 and the text match
- Checked lot exclusions and lots kept against EP-417 2.2 and the Hussain email: only 25-4276 and 25-4401 are left out, correctly
- Checked the oven meter multiplier of 40, purge disposal, the scrap charge and credit, and bulk material taken from DISP rather than the BOM: all handled correctly
- Checked the supporting figures (parts \$24.61 vs \$13.12, scrap 91/2,920 and 2/1,160, rework 4.9% vs 2.5%, labor by operation, oven step \$1.16, LED effect 12 cents, margins \$0.81 and \$2.33): all correct
- Compared the MES data in the workbook with the source CSVs cell by cell: no differences
- Recalculated the workbook in LibreOffice: no errors, all 17 checks read OK, formulas are live, and the pasted Shapiro-Wilk values are labelled
- Ran Lot\_Trace on 25-4190, 25-4336, 26-4520 and 26-4669: every line agrees with Lot\_Cost
- Viewed all four report pages and the workbook pages supplied as images: the report charts are readable and match the tables, the length is within two to four pages, and the result comes first
- Compared message.md with the files: its figures and its claims about the workbook hold

Inspector 2:

- Rebuilt the cost of all 41 lots from the MES, BOM, rate and meter files using EP-417 4.2 at N = 120. All 39 study lots match the workbook.
- Re-ran the main Welch comparison: \$131.11 against \$133.11, difference \$2.00, interval \$0.32 to \$3.69, p = 0.022. It matches and meets the \$4.50 gate.
- Re-ran the comparison without the first four -10 lots (25-4305, 25-4336, 25-4352, 25-4389): \$0.91, interval -\$0.35 to \$2.17, p = 0.150. It matches.
- Recomputed all seven element differences and their intervals. They match Table 3, and cure energy saves only about \$0.10 a unit.
- Re-ran the checks without 25-4267, without 25-4336, and without the first four lots plus 25-4267. All match Table 4.
- Re-ran the rank test with its median shift and interval, and Shapiro-Wilk. They match the report and the pasted values.
- Checked lot exclusions and odd-lot treatment against EP-417 2.2 and the Hussain email. They are correct.
- Checked the oven meter multiplier of 40, the purge disposal charge, the scrap disposal cost and credit, and that the BOM BULK line is not double counted. All are handled correctly.
- Checked the narrative figures: parts \$24.61 against \$13.12, labor by operation, rework 4.9% against 2.5%, scrap 91 and 2 units, LED effect 12 cents, gate margins \$0.81 and \$2.33. All are correct.
- Compared the MES sheets with the source CSVs (259 and 121 rows) and the BOM lines with the source. No data differences.
- Recalculated the workbook in LibreOffice. There were no errors or changed values, and all 17 checks read OK.
- Changed the Lot\_Trace lot and the standard lot size. The trace agreed with Lot\_Cost for the three lots tried.
- Viewed all four report pages and the workbook page images. The charts are legible and match the data, and the report is within the two to four pages asked for.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Lots used: 25 potted (41-2425-06) and 14 serviceable (41-2425-10). Left out: first article 25-4276 and engineering trial 25-4401. All other lots stay in, including 25-4267 and 26-4520 (EP-417 2.2 and the lot notes).
   - The work **agrees**
2. Mean production cost per good unit at the 120-unit standard lot: potted \$131.11 (SD \$2.67), serviceable \$133.11 (SD \$2.36), from the EP-417 4.2 formula applied to each lot with FY26 rates.
   - The work **agrees**
3. Main result: serviceable costs \$2.00 more per unit, 95% CI \$0.32 to \$3.69, p = 0.022 (two-sample t, unequal variances, df about 30). The upper limit is below \$4.50, so the gate is met.
   - The work **agrees**
4. Without the first four serviceable production lots (25-4305, 25-4336, 25-4352, 25-4389): serviceable mean \$132.03, difference \$0.91, 95% CI -\$0.35 to \$2.17, p = 0.15, so no statistically clear difference. The gate is still met.
   - The work **agrees**
5. Cost elements, serviceable minus potted: fixed material +\$11.49, bulk material -\$5.37, setup -\$0.40, run labor -\$0.66 (CI -\$1.67 to \$0.34, not significant), rework +\$0.87, cure energy -\$0.11, scrap -\$3.83. They add to +\$2.00.
   - The work **agrees**
6. Oven energy is not where the savings are. Cure energy is about \$0.115 a unit potted (1.31 kWh, oven register times 40) against \$0.010 serviceable (0.11 kWh), a saving of about 10 cents. The savings come from eliminating potting compound (\$5.37) and from lower scrap (\$3.83), and the housing parts more than use them up.
   - The work **agrees**
7. Checks: the serviceable costs are skewed by the run-in (Shapiro-Wilk p about 0.008). The rank test agrees with the t result (Mann-Whitney p about 0.015). Without potted lot 25-4267 the difference is \$2.27 (CI \$0.64 to \$3.89). Without serviceable lot 25-4336 it is \$1.49 (CI \$0.14 to \$2.84). The gate is met in both cases.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
