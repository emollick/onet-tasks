# Compare hotel design energy use to baseline

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 19590 of [Architects, Except Landscape and Naval](../../../jobs/17-engineering/17-1011.00-architects-except-landscape-and-naval/README.md)

> **O\*NET task:** Calculate potential energy savings by comparing estimated energy consumption of proposed design to baseline standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/17-engineering/17-1011.00-architects-except-landscape-and-naval/19590-everyday-compare-service-garage-energy-to-code/README.md).

| What was asked | Calculate how much energy and cost a proposed 118-room Memphis hotel saves against a standard baseline, and write the two-page statement for the company's investment committee. |
|:---|:---|
| Employer (invented) | Chickasaw Bluff Hospitality Company, Memphis, TN |
| To hand over | Excel energy comparison workbook and a two-page PDF energy performance statement |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **Chickasaw Bluff Hospitality Company**  
> Architecture and Construction
>
> **To:** Amber Dominguez, AIA, Project Architect  
> **From:** Karen Bergstrom, AIA, Director of Architecture  
> **cc:** Luis Austin, Energy & Utilities; Jacob Lucas, Preconstruction  
> **Date:** Monday, July 13, 2026  
> **Subject:** Landing House Suites, Appling Road (26-0417): energy savings against baseline for the DD package
>
> The Appling Road hotel goes to the Capital Committee on Thursday, July 23, with its 100% Design Development package. Please prepare the energy comparison required by DS-07, showing the savings we can expect from the proposed design against the 90.1-2019 baseline.
>
> Delta Ridge has issued Run Set 3, which matches the July 10 drawings. Their scope ends at the monthly run results, so the pricing and the comparison are ours to complete.
>
> Please deliver the following by noon on Friday, July 17:
>
> 1. The Energy Comparison Workbook (.xlsx).
> 2. The Energy Performance Statement (.pdf, two pages at most), ready to bind into the package.
>
> DS-07 Section 6 lists the contents of both. The Committee members are finance and operations executives, and most will read only the Statement.
>
> Mr. Lucas begins value engineering with the contractor on July 27. The Statement should therefore make clear which of the five measure groups the project cannot give up without missing a target.
>
> The following are enclosed:
>
> - Delta Ridge model report, Run Set 3 (.pdf)
> - Run Set 3 monthly results (.csv)
> - DS-07 Energy Performance, Rev. 4 (.docx)
> - FY27 utility planning rates, Memphis (.xlsx)
> - DD area schedule, 26-0417 (.xlsx)
>
> Karen Bergstrom, AIA  
> Director of Architecture  
> k.bergstrom@chickasawbluffhospitality.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-0417\_DD\_Area\_Schedule.xlsx](inputs/26-0417_DD_Area_Schedule.xlsx) · Excel workbook, 9 KB
- [DS-07\_Energy\_Performance\_Rev4.docx](inputs/DS-07_Energy_Performance_Rev4.docx) · Word document, 39 KB
- [LHS-Appling\_Energy\_Model\_Results\_RunSet3.pdf](inputs/LHS-Appling_Energy_Model_Results_RunSet3.pdf) · PDF, 10 KB
- [LHS-Appling\_RunSet3\_monthly.csv](inputs/LHS-Appling_RunSet3_monthly.csv) · CSV table, 11 KB
- [UPR-27-MEM\_Utility\_Planning\_Rates.xlsx](inputs/UPR-27-MEM_Utility_Planning_Rates.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0417\_Energy\_Comparison\_Workbook.xlsx](output/26-0417_Energy_Comparison_Workbook.xlsx) · Excel workbook, 99 KB
- [26-0417\_Energy\_Performance\_Statement.pdf](output/26-0417_Energy_Performance_Statement.pdf) · PDF, 44 KB

26-0417\_Energy\_Performance\_Statement.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0417_Energy_Performance_Statement.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="26-0417_Energy_Performance_Statement.pdf, page 2" width="300"></a>

Covering note. The graders did not see it.

> Karen,
>
> The Energy Comparison Workbook and the two-page Energy Performance Statement are ready. The proposed design meets both DS-07 extended-stay targets.
>
> | Target | Required | Proposed design | Margin |
> |---|---|---|---|
> | Energy cost savings against baseline | 35.0% or more | 39.2% (\$68,000 a year) | 4.2 points |
> | Site energy use intensity (kBtu/sf-yr) | 63.0 or less | 60.6 | 2.4 |
>
> **For value engineering on July 27**
> - **Cannot be given up:** lighting (R-3); heating, cooling and ventilation (R-4); and service water heating (R-5).
> - **Service water heating is the easiest to misjudge.** It saves only about \$3,000 a year. Without it, use intensity rises to 65.7 and misses the target, though cost savings still pass at 37.5%.
> - **Can be given up one at a time:** envelope (R-1) or windows (R-2). Delta Ridge did not run the two together.
> - **Order a combined R-1 and R-2 run before July 27.** Simply adding the two effects gives about 63.1 kBtu/sf-yr and 34.3% savings, so both targets would be narrowly missed. DS-07 does not allow adding measure savings, so those two figures appear only in this note. The Statement says a combined run is needed first.
> - **Partial cuts were not modeled either.** A cheaper heat pump, for example, would need its own run.
>
> **If the Committee asks**
> - The 39.2% is measured against the Appendix G reference building. It is not a margin over the energy code, and the Statement says so.
> - Cost falls further than site energy (30.9%) mainly because the highest monthly peak demand drops from 381 kW to 147 kW.
>
> **Please check**
> - I dated the Statement July 17, 2026, the day it is due. It carries no preparer name or signature, so add one if the package needs it.
> - A few rows may differ by one in the last digit because each figure is rounded separately. A footnote says so.
>
> The area schedule agrees with the modeled building at 68,944 sf and 118 keys. The workbook calculations are live, and its Statement_Figures sheet traces the calculated figures in the PDF to their source cells.
>
> Files are in output/:
> - 26-0417_Energy_Comparison_Workbook.xlsx
> - 26-0417_Energy_Performance_Statement.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating from the consultant's data gave the same costs, savings and target results. The Statement is complete and says plainly which measures must stay. The two known faults are loose wording and change no figure or decision.
- **Nothing** (counts). I recalculated the main results from the consultant's raw data and they match. The Statement clearly says which features must stay. The two known faults are loose wording and an incomplete cross-reference list; neither affects any decision.
- **Nothing**. I recalculated the costs, savings and energy use from the supplied data and they match. The statement clearly names the three groups that must stay. The loose sentence on peak demand and four unlisted chart totals change no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Statement says the fall in the highest monthly peak, from 381 to 147 kW, takes \$26,700 a year off demand charges. The amount is right, but it comes from lower peaks in all twelve months, each billed separately. *(wording)*
2. The workbook says one sheet lists every figure printed in the Statement. Four combined values on the Statement's chart (1,097, 745, 553 and 198) are not there, only their parts. The printed values are correct. *(fact or figure)*

The verdict: The energy savings, target results and the three features that cannot be cut are all correct, clearly explained and traceable to the source data. Only two harmless wording slips remain: one about demand charges, one about what a workbook sheet contains.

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
| What it does best | It tells executives up front which three measure groups must stay, and catches that low-dollar water heating is essential to the energy use target. | Page one tells executives that both targets are met and which three measure groups cannot be cut, including the easily missed water heating. | It tells finance executives at once that both targets are met and which three measure groups cannot be cut, backed by a fully traceable workbook. |
| What holds it back | The Statement is dense for finance readers, and one sentence credits the yearly demand savings to the single highest monthly peak. | Page two is dense for finance readers, and one sentence loosely credits the yearly demand saving to the single highest monthly peak. | The second page is dense, and one sentence loosely credits the whole demand-charge saving to the drop in the single highest monthly peak. |
| Why this grade | My own repricing of every model run matched its costs and percentages. Everything the company standard requires is there, the value engineering warnings are practical, and the two-page Statement can be bound in as is. Remaining slips are trivial. | Everything the company standard asks for is there, correctly priced and traceable in live formulas. The two-page statement answers the committee's question at once and warns the cost-cutting team about untested combinations. Only trivial wording slips remain. | The figures are right, everything the company standard requires is there, and the statement is ready to bind. It also warns cost-cutters about the hot water trap and untested combined cuts, which many professionals would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Priced all 120 run-months independently from the CSV and UPR-27-MEM rates: baseline \$173,351, proposed \$105,376, savings 39.21%. All match the submission.
- Recomputed floor area (68,944 sf, porte-cochere and patio excluded) and keys (118) from the DD area schedule: both match.
- Recomputed site energy, EUI (87.8 / 60.6), source energy and emissions with the DS-07 factors: all match.
- Recomputed the five measure runs for cost, energy, emissions, savings, EUI and targets still met: all match. R-3, R-4 and R-5 each miss at least one target; R-1 and R-2 each pass alone.
- Compared Model\_Data with the CSV cell by cell, and the Area sheet with the source schedule: no differences in values.
- Checked the rates, seasons, targets and factors in Inputs against UPR-27-MEM and DS-07: correct.
- Checked formula consistency down Monthly\_Calc and across Annual\_Results: no breaks. A full recalculation in LibreOffice gave no differences and no errors.
- Compared the Statement's tables, chart labels and margins with the recomputed values and DS-07 rounding: all agree.
- Checked the Statement against the DS-07 section 6 content list: every item is present, on two letter-size pages, legible with no overlaps.
- Checked the monthly demand-charge saving behind the \$26,700: the total is right, but it is built from all twelve monthly peaks.
- Checked the Statement\_Figures claim to hold every printed figure: four combined chart values are not there.

Inspector 2:

- Repriced all 120 run-months independently from the CSV and UPR-27-MEM (seasons, 50 kW free demand block, 15,000 kWh energy block, fuel adjustment, therm-to-ccf at 1.032): baseline \$173,351, proposed \$105,376, savings 39.2%. Matches the submission.
- Recomputed site and source energy, emissions and use intensity with the DS-07 factors: EUI 87.8 baseline, 60.6 proposed. All Statement section 3 figures match.
- Recomputed the measure review for R-1 to R-5 (cost, site energy, emissions, savings and EUI if taken out, targets still met): all match. R-3, R-4 and R-5 each miss a target; R-1 and R-2 each pass alone.
- Re-added the area schedule: 68,944 sf and 118 keys, with covered exterior areas excluded. Correct.
- Compared the Model\_Data sheet with the CSV and the Area sheet with the source schedule cell by cell: no data differences.
- Recalculated the workbook in LibreOffice: no changed values and no errors. Monthly\_Calc formulas are uniform down every column, and the checks are live.
- Checked the end-use table, the regulated and unregulated subtotals and the chart bar values against the CSV: all correct.
- Checked the value engineering notes: \$7,300 and 2.4 kBtu/sf-yr headroom, 0.9 and 1.3 margins, demand charge saving of \$26,700, peak falling from 381 to 147 kW. All correct.
- Checked DS-07 section 6 contents, rounding, letter size and the two-page limit: all present and compliant.
- Viewed every page image: nothing overlapping, cut off or unreadable.
- Searched the workbook for every value printed on the Statement chart: the combined-bar values are not in it.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Annual energy cost: baseline \$173,351 (average of four orientation runs priced month by month: \$172,806, \$173,829, \$172,881, \$173,890); proposed \$105,376 (electric \$92,921 plus gas \$12,456). Savings \$67,975, or 39.2%. Passes the 35% extended-stay target.
   - The work **agrees**
2. Site energy use intensity on 68,944 sf gross enclosed area: baseline 87.8, proposed 60.6 kBtu/sf-yr (30.9% less). Passes the 63 kBtu/sf-yr target.
   - The work **agrees**
3. Annual electricity: baseline average 1,260,104 kWh, proposed 813,910 kWh (35.4% less). Gas: baseline 17,521.1 therms, proposed 14,027.2 therms (19.9% less).
   - The work **agrees**
4. Source energy use intensity: baseline 201.3, proposed 134.1 kBtu/sf-yr (33.4% less). Emissions: baseline 622.3, proposed 416.3 metric tons CO2e (206.0 tons or 33.1% less).
   - The work **agrees**
5. Site energy, MBtu (thousand kBtu): regulated falls from 4,375.8 to 2,504.0 (42.8% less); unregulated is 1,675.8 in both. Largest end-use savings: cooling 146,399 kWh, heating 127,067 kWh, interior lighting 119,298 kWh.
   - The work **agrees**
6. Annual cost saved by each measure (measure run minus proposed): R-1 envelope \$3,866; R-2 windows \$4,666; R-3 lighting \$18,133; R-4 heating, cooling and ventilation \$32,116; R-5 water heating \$3,024. They overlap and are not to be totaled.
   - The work **agrees**
7. Project result with each measure taken out (cost savings, site EUI): R-1 37.0%, 61.7, meets both; R-2 36.5%, 62.1, meets both; R-3 28.8%, 68.3, misses both; R-4 20.7%, 71.2, misses both; R-5 37.5%, 65.7, meets cost but misses EUI.
   - The work **agrees**
8. The project cannot give up lighting (R-3), heating/cooling/ventilation (R-4) or water heating (R-5). Envelope or windows could be given up singly; combinations were not run, and adding the R-1 and R-2 amounts suggests losing both would leave about 34.3%, under the 35% target.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
