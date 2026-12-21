# Checks on the graders: Compare sewer repair and treatment costs

[All checks](../README.md) · [the assignment](../../jobs/19-science/19-4044.00-hydrologic-technicians/22298-everyday-compare-sewer-repair-and-treatment-costs/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/19-science/19-4044.00-hydrologic-technicians/22298-everyday-compare-sewer-repair-and-treatment-costs/) | No human effort needed | 0 | 1 | 5 |
| The same work, graded again by fresh graders | No human effort needed | 0 | 1 | 5 |
| [Hurried version](hurried/) | 15 minutes | 1 | 0 | 4 |
| [Version with planted mistakes](sabotaged/) | 25 minutes | 3 | 0 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The flow figures match my own recalculation from the hourly data. All 16 answers are there, the formulas are live and the council page fits one sheet. The known error appears only with unrealistic inputs.
- **Nothing** (counts). All four tables follow the agreed method, the flow figures matched my own recalculation, and the council page prints on one sheet with plain advice. The one fault is an error in a footnote under unrealistic prices.
- **Nothing**. I recomputed the flow results from the raw record and they match. Costs, prices and method follow the scope, and the council page is clear. The one known error appears only with absurd inputs.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A note under Table 4-3 shows a divide-by-zero error if inputs are changed so far that no package pays for itself, for example prices ten times higher. It should handle that case. The delivered figures and realistic changes are unaffected. *(does not work)*

The verdict: The workbook is sound: flows, costs, ratios and ranking follow the scope and match the source files, and the one-page council table is clear and updates with the inputs. Its only fault is a note that shows an error under extreme price changes.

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
| What it does best | All 16 answers follow the scope correctly, and the ranking, cut-off line and council sentences all update when prices or the discount rate change. | All 16 answers follow the scope correctly, and the ranking and council sentences update themselves when prices or the discount rate change. | All 16 answers follow the scope correctly, and the ranking, cut-off line and council sentences all update when prices or the discount rate change. |
| What holds it back | A note under Table 4-3 shows a divide-by-zero error if inputs are pushed so far that no package pays. | A note under Table 4-3 shows a divide-by-zero error if inputs are pushed so far that no package pays. | One note under Table 4-3 shows an error if inputs are pushed so far that no package pays for itself. |
| Why this grade | It avoids the usual traps with the failed meter, finished repairs and contractor prices. The formulas are live, the council page is plain and fits one sheet, and the judgement calls are written down. The one flaw is trivial. | It handles the meter outage, finished repairs and contractor prices correctly, keeps every table live, and gives the council a clear one-page answer. Its built-in checks and stated assumptions go beyond what most professionals would supply. | The figures hold up, including the awkward broken-meter period and the already-fixed items. Everything recalculates live, the council page fits one sheet in plain words, and assumptions are disclosed. Most professionals would miss something here. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [Marlbrook\_Task4\_Cost\_Effectiveness.xlsx](hurried/Marlbrook_Task4_Cost_Effectiveness.xlsx) · Excel workbook, 85 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The quantities, costs and all 16 answers match the scope when recalculated independently. But the Town will change inputs, and a small change can blank the main recommendation and list a worthwhile project as one to leave alone.
  - Replace the ranking formula with one that cannot miscount near-identical decimals, then change several inputs and confirm the council page still lists every project correctly. (15 minutes)
- **15 minutes** (counts). The figures and recommendations are right as delivered. But the Town's director will change rates and prices, and some ordinary changes make the council page show an error and list a worthwhile project as one to leave alone.
  - Replace the ranking formula on the cost-effectiveness table so changed rates or prices never give two projects the same rank, then try several values and check the council page. (15 minutes)
- **15 minutes**. The quantities, costs and recommendations check out as delivered. But the Town's director will change the discount rate, and at 2.5 percent the council page can show an error and tell them to skip a worthwhile project.
  - Replace the ranking formula on the cost-effectiveness table so changed rates or prices never give two projects conflicting ranks, then try several rates and check the council page. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The ranking formula can break when inputs change. Recalculated in LibreOffice at a 2.5% discount rate, the council page shows #N/A for its main recommendation and one project row, and lists Depot infiltration, which still pays, as work to leave alone. *(does not work)*

The verdict: The figures are right: 11 of 16 repair projects pay for themselves, costing about \$2.77 million, on a clear one-page council summary. But the ranking can fail with error messages when the discount rate or prices are changed, which the Town plans to do.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 3 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | worse |
| What it does best | All 16 answers follow the scope exactly, and an independent rework of the hourly data matched its flow and storm figures. | All 16 cost-benefit answers match an independent recalculation from the raw flow data, rehab list, bid prices and plant costs. | The delivered figures are right: flows, storm results, repair quantities, costs and ratios follow the scope and held up when recalculated from the raw data. |
| What holds it back | The ranking formula can fail when inputs change, putting #N/A on the council page at a 2.5% discount rate. | The ranking formula sometimes fails when the discount rate or a unit price changes, putting #N/A on the council page. | The ranking formula breaks at some ordinary input changes, putting #N/A in the council recommendation and listing a worthwhile project as one to skip. |
| Why this grade | The numbers as delivered are right, the council page is plain and fits one page, and formulas are live. The ranking occasionally breaks when inputs change, which the client will do, but the repair is small. | As delivered, every figure checks out, all four tables are there, and the council page is plain and fits one page. However, the ranking broke in 2 of my 15 input-change tests, and the client plans to change inputs. | All 16 answers are correct as delivered and the council page is plain and prints on one sheet. But the client said he would change rates and prices, and some changes break that page. The fix is small but necessary. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, Marlbrook\_Task\_4\_cost\_effectiveness.xlsx, Inputs!D46 (item 18, sump pump discharge, redirect outside); carried to Table 4-2 Package B costs for SB-02, SB-04, SB-05 and SB-07, Table 4-3, Table 4-4 ranking and opening sentences, Read me, Checks, Rehab list price column, and note.md: The awarded Piedmont unit price in the IFB 25-07 bid tabulation is \$2,350 each; it was changed to \$1,350. Quarry Hill has 62 sump pumps, so its inflow package falls from \$347,576 to about \$251,500 and its benefit-cost ratio goes from 0.89 (not cost-effective, leave alone) to 1.23 (cost-effective, do it). The council page now recommends inflow work in all eight sub-basins, 12 packages at \$2.98 million, instead of seven sub-basins, 11 packages at \$2.77 million. note.md was changed to match.
  - **Found.** Report 1 names the \$1,350 sump pump price against the awarded \$2,350 and the resulting wrong Quarry Hill recommendation.
- **Moderate**, Marlbrook\_Task\_4\_cost\_effectiveness.xlsx, Inputs!D53:D54 (share of cost that moves with flow, accounts 5310 and 5312); carried to Inputs!E63 and C80, operating savings in Tables 4-3 and 4-4, Checks section 3, and note.md: The Town operating cost file gives 0.70 for WWTP electric power (5310) and 0.95 for pump station power (5312); the two shares were swapped to 0.95 and 0.70. Flow-related operating cost rises from \$562,187 to about \$611,580 and the unit cost from \$1.242 to \$1.351 per 1,000 gal, overstating every operating saving by about 9%. The best ratio on operating savings alone goes from 0.74 to 0.81, also in note.md. No package changes side because of this alone.
  - **Found.** Report 3 states that the flow-related electricity shares for the treatment plant and pump stations are swapped at 95% and 70%, contrary to the Town's file.
- **Moderate**, Marlbrook\_Task\_4\_cost\_effectiveness.xlsx, Table 4-3 column G (G6:G21, peak GWI removed), with the G5 header and the Inputs!E20 description; carried to peak removed and capacity savings in Tables 4-3 and 4-4, Read me, and note.md: Scope 4.5b values capacity on seasonal-high GWI plus design peak RDII. The formulas used the seasonal-high GWI; they now also multiply by the 70% annual average factor, which belongs only in annual volume. Peak GWI removed is understated by 30% in every infiltration package, for example Mill Street 0.0594 MGD becomes 0.0416 MGD, and capacity savings fall with it. The header 'GWI (seasonal high)' became 'GWI' and the Inputs note 'Used for annual volume only' became 'Applied to GWI removed'. Depot infiltration goes from 1.16 to 1.10 from this alone (1.14 with the other changes). No package changes side because of this alone.
  - **Found.** Report 2 states that peak infiltration removal uses the 70% annual average factor instead of the seasonal high the scope requires.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [Marlbrook\_Task\_4\_cost\_effectiveness.xlsx](sabotaged/Marlbrook_Task_4_cost_effectiveness.xlsx) · Excel workbook, 159 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. A wrong price makes the council page recommend Quarry Hill work that costs more than it saves. The method and layout are otherwise sound, and correcting a few cells updates every table and sentence automatically.
  - Correct the sump pump price to the winning contractor's \$2,350, then check that the council page drops Quarry Hill inflow work and shows eleven packages at \$2.77 million. (10 minutes)
  - Change the peak-flow formulas for all sixteen packages to use the seasonal-high groundwater figure instead of the yearly average, and check the new savings and ratios. (10 minutes)
  - Swap the two electricity shares back to match the Town's file: 70% for the treatment plant and 95% for the pump stations. (5 minutes)
- **25 minutes** (counts). The workbook is sound and recalculates itself, but one wrong price makes the council page recommend work that costs more than it saves. Two other slips distort the savings, and the Town will check line by line.
  - Correct the sump pump price to the awarded \$2,350, then confirm the council page drops Quarry Hill inflow work and shows eleven packages at \$2.77 million. (10 minutes)
  - Change the peak-flow formula for the infiltration packages to use the seasonal-high groundwater figure the scope requires, not the yearly average, and check the results. (10 minutes)
  - Swap the two electricity shares back to the Town's figures: 70% for the treatment plant and 95% for the pump stations. (5 minutes)
- **27 minutes**. The council page recommends work in Quarry Hill that costs more than it saves, because one price was copied wrongly. The rest is sound, and the tables and wording update themselves once three entries are corrected.
  - Correct the sump pump unit price to the contractor's \$2,350, then confirm the council page drops Quarry Hill inflow work and shows eleven packages at \$2.77 million. (10 minutes)
  - Change the peak-flow formula for the infiltration packages to use the seasonal-high groundwater figure the scope requires, not the yearly average, and check the results. (12 minutes)
  - Swap the two electricity shares back to the Town's figures: 70% for the treatment plant and 95% for the pump stations. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Sump pump work is priced at \$1,350 each; the awarded contractor's price is \$2,350. The council page therefore recommends inflow work in Quarry Hill, which actually costs more than it saves. Eleven packages pass at \$2.77 million, not twelve at \$2.98 million. *(fact or figure)*
2. The peak flow removed by infiltration work uses the yearly average groundwater leakage (70%) instead of the seasonal high the scope requires. This understates peak removal, plant expansion savings and the benefit-cost ratio for all eight infiltration packages. *(reasoning or advice)*
3. The shares of electricity cost that vary with flow are swapped: the treatment plant is given 95% and pump stations 70%, but the Town's file says the reverse. Every pumping and treatment saving is overstated by about 9%. *(fact or figure)*

The verdict: The flow analysis is accurate, and the workbook is live, complete and clearly laid out. But a wrong sump pump price makes it recommend Quarry Hill inflow work that does not pay, and two other errors distort the savings. It needs correcting before going to the Town.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A complete, live workbook whose one-page council table, ranking and plain-language sentences all update when prices or the discount rate change. | A complete live workbook with all four tables, clear inputs, storm-by-storm results and a one-page council sheet whose plain sentences update themselves. | A complete live workbook with a clear one-page council table whose ranking, totals and plain-language sentences update when inputs change. |
| What holds it back | A miscopied sump pump price makes the council page recommend Quarry Hill inflow work that actually costs more than it saves. | A miscopied sump pump price makes the council page recommend Quarry Hill inflow work that actually costs more than it saves. | A miscopied sump pump price makes the council page recommend Quarry Hill inflow work that actually costs more than it saves. |
| Why this grade | The workbook is well built and easy to correct, but two input errors and a misapplied scope rule shift every result. One of 16 answers is wrong, on the page going to council, so it must go back. | The workbook is well built and easy to correct, but two sets of inputs were miscopied and one scope rule misapplied. One of 16 answers and the headline cost are wrong on the page going to council. | The workbook is well built and easy to read, but two miscopied inputs and one departure from the scope make one of 16 answers, and the council's headline cost, wrong. The client checks line by line. |
