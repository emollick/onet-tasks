# Cost a shower unit and study its heaters

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logisticians](../README.md) › everyday assignment for O\*NET task 8952

> **O\*NET task:** Perform system lifecycle cost analysis and develop component studies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the 12-year life cycle cost of a mobile shower trailer and recommend whether to scrap, repair or exchange its failed water heaters. |
|:---|:---|
| Employer (invented) | Box Springs Camp Services, Riverside, CA |
| To hand over | Excel life cycle cost workbook and a two to three page Word component study |
| Time a person needs from scratch | **23 hours** (three estimates: 22, 23, 24) |
| Left for a person after the AI | **75 minutes**, so 94.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 70 minutes, 75 minutes, 85 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Karen Mensah <karen@boxspringscamp.com>  
> **To:** Liam Harris <liam@boxspringscamp.com>  
> **Cc:** Brian Sullivan  
> **Date:** Monday, September 14, 2026  
> **Subject:** Life cycle cost of a shower unit, and the water heater study
>
> Liam,
>
> Our incident agreements come up for rebid this winter. Before I set a day rate I want to know what one shower unit costs us from purchase to auction. I also want to settle what we do with dead water heaters.
>
> I need two things by Friday, September 18:
>
> 1. **Life cycle cost of one shower unit (Excel).** Follow our ground rules. Show it year by year and by cost element, in 2026 dollars and in present value, with the cost per deployed day. Break corrective maintenance out by system so we can see what is eating the money. Keep the formulas live and the rates in one place, because I will be changing fuel prices and deployed days.
>
> 2. **Component study on the water heaters (Word, two to three pages).** Today we pull a bad one, scrap it and buy new. Compare that with Brian fixing them in our shop, and with Inland's exchange program. Tell me which to do, how many spares to keep on the shelf, what we have to spend up front, and what your choice does to the life cycle cost of a unit. Put the calculations in the same workbook.
>
> Use the 2021 through 2025 records. This season is still running, so leave 2026 out of the history. We are staying with the same heater model, so no need to look at others.
>
> Carmen and I will decide on the heaters Monday the 21st. She keeps the rates but has not seen the rest of this, so the study has to make sense to her by itself.
>
> Attached:
> - LCC_ground_rules_rev3.docx
> - 2026_rates_and_prices.xlsx
> - Shower_unit_deployments_2021-2025.xlsx
> - Work_order_log_2021-2025.xlsx
> - Inland_Hydronic_quote_Q26-1183.pdf
> - Brian_heater_shop_numbers.eml
>
> Karen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026\_rates\_and\_prices.xlsx](inputs/2026_rates_and_prices.xlsx) · Excel workbook, 9 KB
- [Brian\_heater\_shop\_numbers.eml](inputs/Brian_heater_shop_numbers.eml) · email, 3 KB
- [Inland\_Hydronic\_quote\_Q26-1183.pdf](inputs/Inland_Hydronic_quote_Q26-1183.pdf) · PDF, 4 KB
- [LCC\_ground\_rules\_rev3.docx](inputs/LCC_ground_rules_rev3.docx) · Word document, 37 KB
- [Shower\_unit\_deployments\_2021-2025.xlsx](inputs/Shower_unit_deployments_2021-2025.xlsx) · Excel workbook, 18 KB
- [Work\_order\_log\_2021-2025.xlsx](inputs/Work_order_log_2021-2025.xlsx) · Excel workbook, 61 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Shower\_unit\_LCC\_and\_heater\_study.xlsx](output/Shower_unit_LCC_and_heater_study.xlsx) · Excel workbook, 194 KB
- [Water\_heater\_study.docx](output/Water_heater_study.docx) · Word document, 41 KB

Water\_heater\_study.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Water_heater_study.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Water_heater_study.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Karen,
>
> The life cycle cost workbook and the three-page water heater study are done. One shower unit costs **\$2,197,781** from purchase to auction in 2026 dollars, or \$1,803,327 in present value. That is **\$1,988.58 per deployed day** at our average of 92.1 days a year. For the heaters, I recommend fixing them in our shop.
>
> **One shower unit**
> - Operation is 69% of the cost, and camp attendants alone are 48%.
> - Water heaters are 55% of corrective maintenance: \$4,178 of \$7,594 per unit per year. No other system is above 10%.
> - Before you set a rate, note that the daily cost includes no overhead, profit or standby. To also earn back the 4% discount rate, you would need about \$2,086 a day.
> - If deployed days drop to 75 a year, the cost rises to about \$2,092 a day.
>
> **Water heaters, whole fleet**
>
> | | Buy new (today) | Fix in our shop | Inland exchange |
> |---|---|---|---|
> | 12-year cost, present value | \$214,818 | **\$114,958** | \$158,148 |
> | Up front | \$0 | **\$16,645** | \$6,867 |
> | Spares on the shelf | 3 | **4** | 6 |
>
> - **What to do:** have Brian fix them, but keep scrapping the leakers. A new heat exchanger with labor costs \$85 more than a new heater.
> - **Payback:** the up-front money comes back in the second year.
> - **Effect on one unit:** life cycle cost falls \$22,071, or \$19.97 per deployed day.
> - **Main risk:** Brian expects repaired heaters to last as long as what we run now, but there is no data. If ours failed about 40% more often, Inland would cost the same.
>
> **My assumptions**
> - When you change deployed days, I let breakdowns and generator service move with them. One cell on the Inputs sheet turns that off.
> - For a leaking heater, I counted Inland's 22 days from the day it is pulled. Counting from when it gets home still gives six spares.
>
> To try other numbers, change the yellow cells on the Inputs sheet. Leave the deployed-days cell blank to go back to our history.
>
> Inland's prices are good through December 31.
>
> Liam
>
> Files are in output/:
> - Shower_unit_LCC_and_heater_study.xlsx
> - Water_heater_study.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 75 minutes | 2 | 1 |
| Without it | 75 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The costs, spares and up-front spending follow the ground rules and source prices. The flawed risk figure understates how safe shop repair is, so the recommendation holds. The other two faults would not change Monday's decision.
- **Nothing** (the middle answer). The costs match the company's records, quotes and rules, and the recommendation is sound. The known slips overstate the risk of in-house repair or touch side points, so the decision, spares and budget stay the same.
- **45 minutes**. The costs, spares, setup money and recommendation hold up. But the main risk shown to the two deciders is wrong: repairs could fail far more often than stated before Inland became as cheap.
  - Recalculate the case where repaired heaters fail sooner, counting only repaired ones, then correct the break-even figure on page one, the risk table and the workbook sheet. (45 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **60 minutes**. Rework the what-if sheet's cost and spares formulas so only repaired heaters fail more often, find the new break-even, then correct the case labels and the study's risk statement and table.
- **75 minutes** (counts). Rework the what-if sheet's cost and spares formulas so only repaired heaters fail more often, find the new break-even, then correct the case labels and the study's risk statement and table.
- **75 minutes**. Rework the what-if sheet's shop cost and spares formulas so only repaired heaters fail more often, then correct the break-even and "twice as often" results there and in the Word study.

**Confirmed mistakes**

Mistakes that matter:

1. The study says Inland matches the shop if repaired heaters fail 40% more often, and buying new wins at twice. Its formula raises failures for every heater, new ones included. Counting only repaired heaters, break-even is roughly 65% to 85%, and the shop still beats buying new at twice. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says one cell stops breakdowns from following deployed days. It works on the life cycle sheet but not in the heater study, so changing days with it off overstates the heater savings per unit. The figures as delivered are unaffected. *(does not work)*
2. The study says having Inland take the heaters Brian cannot save could be worth \$9,500. About \$3,500 of that is leaking heaters, which Inland refuses and replaces only with a core charge. The ones it could accept are worth about \$6,000. *(wording)*

The verdict: The life cycle cost, heater comparison, spares and up-front figures are right, and the advice to repair in the shop holds. The main flaw is the headline risk: it overstates how quickly poorer repairs would make Inland the better choice.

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
| What it does best | It follows the company's ground rules closely and gives a clear, correct decision on heaters, spares and up-front spending, backed by a live, self-checking workbook. | A clear, correct recommendation in under three pages, backed by a live workbook that follows the company's costing rules and checks itself. | It gives a clear, correct choice with spares, upfront cost and life cycle effect, backed by a live workbook that follows the company's ground rules. |
| What holds it back | The headline risk figure is wrong: repaired heaters would have to fail about 65% to 85% more often, not 40%, before Inland matched the shop. | The headline risk is wrong: repaired heaters could fail about 65% to 85% more often, not 40%, before Inland's exchange costs the same. | The repair-durability test raises failures for new heaters too, so the headline 40% break-even makes the shop option look more fragile than it is. |
| Why this grade | Core costs, failure counts, spares and recommendation hold up, and the owner can change rates herself. The flawed break-even test makes the advice look riskier than it is but does not change the decision. Most professionals would deliver less. | It answers every question with sound costs, spares and setup figures, and the owner can change prices easily. The break-even error overstates the risk of the recommended choice, so the decision still stands. | Both pieces are complete, the main figures hold, and an outsider could decide from the study alone. The flawed break-even test understates the case for the recommended option but does not change the right decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The costs, spares, up-front spending and recommendation hold up. The tipping-point error understates the shop's advantage, so the choice stands. The other faults are a missing label and a rarely used switch setting.
- **Nothing** (the middle answer). The costs, spares, up-front money and recommendation hold up. The break-even error overstates the risk of the recommended choice, so correcting it only strengthens the advice. The other two faults are small and leave the decision unchanged.
- **Nothing**. The costs, spares and up-front money are sound and follow the company's rules. The known slips are small: the main one overstates the risk of shop repair, so correcting it only strengthens the same recommendation.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **70 minutes**
  - Apply the higher failure rate only to repaired heaters in the what-if sheet's cost and spares formulas, then correct the tipping point and doubled-rate result in workbook, study and message. (50 minutes)
  - Make the heater study's yearly failure count and its deployed-days what-if lines obey the switch, add a check comparing both sheets, and test with the switch off. (20 minutes)
- **75 minutes** (counts)
  - Apply the higher failure rate only to repaired heaters in the what-if sheet, then correct the tipping point, results table, risk wording and advice in the study and message. (50 minutes)
  - Make the heater study's yearly failure count obey the switch, add a check comparing it with the life cycle sheet, and test with the switch off and days changed. (25 minutes)
- **85 minutes**
  - Apply the higher failure rate only to repaired heaters in the what-if sheet, find the new tipping point, and correct the study's risk bullet, table rows and the message. (60 minutes)
  - Make the heater study's yearly failure count, and its deployed-days what-if lines, obey the switch; add a check comparing both sheets, then test with it off and days changed. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The study says Inland would cost the same if shop-repaired heaters failed 40% more often. It wrongly applies the higher rate to new replacement heaters too. The real tipping point is roughly 65 to 70%, and at double the rate the shop still beats buying new. *(reasoning or advice)*
2. The message says one cell stops breakdowns moving with deployed days. It works only on the life cycle cost sheet; the heater study ignores it. With the switch off and days changed, the per-unit heater savings are wrong, and the built-in checks still say OK. *(does not work)*

Slips that would do no harm:

1. The study says using Inland for heaters the shop cannot save is worth about \$9,500 over 12 years, without saying this is present value. In plain 2026 dollars, the basis of the \$22,071 saving, it is about \$12,200. *(wording)*

The verdict: The life cycle cost, heater comparison, spares and up-front figures are right, and the advice to repair in the shop holds. However, the study overstates how easily that advice could flip, and one workbook switch does not do what the message says.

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
| What it does best | It applies the company's ground rules correctly throughout and gives a clear, costed heater decision with the right spares and up-front spend. | The life cycle cost, failure counts, spares and 12-year comparison follow the ground rules, trace to the records and support a clear decision. | It follows the company's ground rules closely and gives a clear, well-supported heater decision with spares, up-front cost and per-unit effect. |
| What holds it back | The headline risk is overstated: Inland only matches the shop at roughly 65 to 70% more failures, not 40%. | The headline risk is wrong: repairs could fail roughly 65–70% more often, not 40%, before Inland matched the shop's cost. | The stated tipping point for repaired heaters failing sooner is wrong: about 40% where it should be roughly 65 to 70%. |
| Why this grade | The main costs, failure counts, spares and recommendation are right, and the workbook recalculates when prices change. The errors sit in a risk test and an optional switch, and neither changes the decision. Most professionals would slip somewhere more important. | The main figures and recommendation are right, and both readers can act on them. The overstated risk errs on the cautious side, and the switch fault appears only when a default setting is changed. Most professionals would deliver less. | The main costs, recommendation, spares and setup money hold up, and the workbook is live and easy to change. The risk test is wrong but errs on the cautious side, and the faulty switch affects only an optional setting. |

<details>
<summary>1 report that did not hold when checked</summary>

- It says the heater line falls from \$4,200 to about \$2,000 per unit per year, straight after a table showing a \$22,071 saving over 12 years. The \$2,000 leaves out the setup, added spare, repeat classes and second cart, and the study does not say so. With those included, as in the table, the figure is about \$2,340.
  - Dropped: The sentence describes the yearly repair line, which does fall to \$2,000. Setup is not a repair cost and is shown separately.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Life cycle cost rebuilt from inputs: acquisition, operation, 3.1, 3.2 by system, 3.3 timing, ownership, disposal. Matches \$2,197,781, PV \$1,803,327 and \$1,988.58/day
- Copied data sheets compared cell by cell with the two input logs: no differences. Hire days recount to 2,763, with no duplicate or overlapping hires
- CM and PM averages recomputed in code (MAJ, ACC and non-shower equipment excluded, index by year opened): all nine systems match; heaters \$4,178 of \$7,594
- Heater removals recounted: 50 removed (20 scaled, 10 leaking, 8 ignition, 5 fan, 4 board, 3 gas valve). One per 221 heater-days is right
- Cost per failed heater for all three choices recomputed from the quote and Brian's hours, including tax, gasket, fire test, freight and core charge: all match
- Spares by Poisson at the 95% rule: 3, 4 and 6 are right. Inland at 28 days for leakers also gives 6, as the message says
- 12-year and PV streams, setup of \$16,645, year-2 payback and effect on one unit (\$22,071, \$19.97/day): all match
- What-if rows checked (44%, 40%, twice, 16 days, half the days). 44% is the exact binomial lower bound for 8 of 10
- Workbook recalculated with changed deployed days, fuel, labor, heater price and cart/class intervals: no errors, all checks stay OK, 75 days gives \$2,092
- Recalculated with the maintenance-follows-days switch at 0%: the heater study still scales with days, so the two parts disagree
- All three Word pages and a sample of the workbook page images viewed: readable, tables match the text, length is within the two to three pages asked

Inspector 2:

- Rebuilt usage from the deployment log: 2,763 hire days over 30 unit-years = 92.1 days; miles, generator hours and fuel all match, and every Hire days entry agrees with its dates.
- Rebuilt 3.1 and 3.2 from the work order log (\$74/hr, cost index by year opened, MAJ, ACC and other equipment left out): PM \$3,763, CM \$7,594, water heaters \$4,178 per unit-year. All match.
- Checked acquisition, ownership, disposal and major work timing (nothing in year 12, generator overhauls in years 5 and 10): LCC \$2,197,781, PV \$1,803,327 and \$1,988.58 per day are right.
- Counted heaters removed: 50 (SC 20, LK 10, IG 8, FM 5, CB 4, GV 3), one per 221.04 heater-days. Matches.
- Recalculated cost per failure by cause for buy new, shop and Inland, with tax, freight, gaskets, fire test and core charge. All match the quote and Brian's email.
- Recalculated resupply days and Poisson spares: 3, 4 and 6. Correct.
- Recalculated 12-year totals and present values for the three choices, and the change per unit (\$22,071, \$19.97 a day). Correct.
- Compared both data sheets in the workbook with the inputs, cell by cell: no differences and no error cells.
- Recalculated the workbook in LibreOffice with changed deployed days and diesel price: totals follow and the checks stay OK. The corrective maintenance switch does not reach the heater study.
- Rebuilt the 'our repairs fail more often' cases allowing for the 28% of replacements that are new heaters: the break-even in the study is wrong.
- Looked at pages 1 and 3 of the study and the Summary sheet image: readable, and the study is three pages as asked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Life cycle cost of one unit, constant 2026 dollars: about \$2,197,800. Acquisition \$368,058; operation \$1,523,767 (attendants \$1,052,150, diesel \$152,220, propane \$90,593, consumables \$106,099, haul \$122,705); preventive \$45,156; corrective \$91,123; major work \$60,850; ownership \$140,760; disposal a net credit of \$31,936.
   - The work **agrees**
2. Present value at 4.0% real, end-of-year, year 0 undiscounted: about \$1,803,300.
   - The work **agrees**
3. Cost per deployed day: about \$1,989. Usage is 2,763 hire days over 30 unit-years = 92.1 days a year, 1,105.2 over 12 years. Generator hours average 1,682 a year, so overhauls fall in years 5 and 10.
   - The work **agrees**
4. Corrective maintenance is about \$7,594 per unit-year after labor at \$74/hr and indexing. Water heaters are \$4,178 of it (55%), far ahead of plumbing at \$696 and the generator at \$646. Only SU assets, type CM count; ACC and MAJ are out.
   - The work **agrees**
5. 50 heaters were removed on 46 work orders in five years, 10 a year for the fleet: 20 scaled, 10 leaking, 8 ignition, 5 fan, 4 board, 3 gas valve. 4 heaters x 2,763 days / 50 = about 221 heater-deployed days between removals.
   - The work **agrees**
6. Fleet 12-year present value, with common swap costs left out and spares counted as added to the 3 on hand: scrap and buy new about \$214,800 (\$22,889 a year); shop repair about \$115,000 (\$9,197 a year in repairs and replacements plus \$620 upkeep, \$14,356 setup, one added spare, class in years 4 and 8, cart in year 6); exchange about \$158,100 (\$16,119 a year plus three added spares). Recommend shop repair, but scrap leaking units: replacing the heat exchanger costs about \$2,374 against \$2,289 for a new heater delivered.
   - The work **agrees**
7. Spares at 95% Poisson protection with 24 heaters deployed (0.109 removals a day): 3 for buy new (10 days, mean 1.09), 4 for shop repair (about 14 days, mean 1.52), 6 for exchange (about 27 to 28 days, mean about 3). Shop repair therefore needs one more than the 3 on hand; up-front spend is about \$16,600 with that spare, paid back in about 1.3 years.
   - The work **agrees**
8. Shop repair lowers the life cycle cost of one unit by about \$22,100 in constant dollars (\$16,600 present value), or about \$20 per deployed day, to roughly \$1,969.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
