# Set 2027 corn hybrids and seeding rates

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › everyday assignment for O\*NET task 18288

> **O\*NET task:** Recommend best crop varieties or seeding rates for specific field areas, based on analysis of geospatial data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the corn hybrid and seeding rate for every management zone in six irrigated fields, then produce the planting plan, seed order and planter prescription file. |
|:---|:---|
| Employer (invented) | Three Crossings Cattle Company, Farm Division, Fort Collins, CO |
| To hand over | Excel planting plan with seed order, and GeoJSON prescription file |
| Time a person needs from scratch | **13 hours** (three estimates: 11, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Jackson, Precision Ag Manager <djackson@threecrossingscattle.com>  
> **To:** Noah Stone <nstone@threecrossingscattle.com>  
> **Cc:** Abebe Wong  
> **Date:** Wednesday, November 18, 2026  
> **Subject:** 2027 corn: hybrids and seeding rates by zone
>
> Noah,
>
> I need the 2027 corn planting plan for our six corn pivots: KE-04, KE-11 and KE-15 at Kersey, and NU-02, NU-06 and NU-09 at Nunn. Pick the hybrid and seeding rate for each management zone. We have been planting a flat 32,000 everywhere, and this plan replaces that.
>
> Use our own 2025 and 2026 population trial for the yield response, and follow Abebe's planting standards (FD-AG-014) for placement, rates and the file format. Corn price for 2027 is \$4.30 a bushel. Use Earl Zhou's early-order net seed prices.
>
> Please send me two files by Tuesday, November 24:
>
> 1. **Planting plan, Excel workbook.**
>    - The plan: one line per zone with field, zone, acres, hybrid, seeding rate, expected yield, and a short reason for the choice. Harold and Layla will each print their farm's fields, so make it easy to read on paper.
>    - The seed order: units and cost by hybrid for each farm. I will send this tab to Earl before the December 4 price deadline.
>    - The trial results behind it: the response and best rate for each hybrid in each zone class, so Abebe can check the numbers.
> 2. **Prescription file, GeoJSON,** for all six fields, ready to load in the data portal.
>
> Attached:
>
> - Mgmt_Zones_2027_Corn.geojson (the six fields plus the two trial sites)
> - Corn_Population_Trial_2025-2026.xlsx
> - Crop_Plan_2027_v3.xlsx
> - FD-AG-014_Corn_Planting_Standards_r6.docx
> - Kestrel_Ridge_2027_Corn_Guide_and_Quote.pdf
>
> The zones are final, so please don't redraw them.
>
> Thanks,  
> Denise

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corn\_Population\_Trial\_2025-2026.xlsx](inputs/Corn_Population_Trial_2025-2026.xlsx) · Excel workbook, 40 KB
- [Crop\_Plan\_2027\_v3.xlsx](inputs/Crop_Plan_2027_v3.xlsx) · Excel workbook, 8 KB
- [FD-AG-014\_Corn\_Planting\_Standards\_r6.docx](inputs/FD-AG-014_Corn_Planting_Standards_r6.docx) · Word document, 37 KB
- [Kestrel\_Ridge\_2027\_Corn\_Guide\_and\_Quote.pdf](inputs/Kestrel_Ridge_2027_Corn_Guide_and_Quote.pdf) · PDF, 6 KB
- [Mgmt\_Zones\_2027\_Corn.geojson](inputs/Mgmt_Zones_2027_Corn.geojson) · map data, 73 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TCC\_2027\_Corn\_Planting\_Plan.xlsx](output/TCC_2027_Corn_Planting_Plan.xlsx) · Excel workbook, 104 KB
- [TCC\_2027\_Corn\_Prescription.geojson](output/TCC_2027_Corn_Prescription.geojson) · map data, 57 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Denise,
>
> The 2027 corn planting plan and the prescription file are ready. All six fields are covered, 19 zones and 677.5 acres.
>
> | Field | Hybrid by zone | Seeds/ac |
> |---|---|---|
> | KE-04 | KR 9924 on A and B, KR 9207 on C | 35,500 / 32,500 / 25,500 |
> | KE-11 | KR 9618 on A, KR 9453 on B and both C zones | 33,000 / 29,500 / 22,500 |
> | KE-15 | KR 9924 on A, KR 9207 on B and C | 35,500 / 29,500 / 25,500 |
> | NU-02 | KR 9207 | A 30,500 / B 29,500 / C 25,500 |
> | NU-06 | KR 9453 | A 32,000 / B 29,500 / C 22,500 |
> | NU-09 | KR 9207 | B 26,000 / both C zones 25,500 |
>
> **Seed order:** 262 units, \$74,894.50. Kersey is 149 units at \$43,318.02 and Nunn is 113 units at \$31,576.48. With the same hybrids, the zone rates return about \$8/ac more than a flat 32,000, based on the trial.
>
> **Please note**
> - **December 4 price deadline:** If the order is not confirmed by then, list price adds about \$4,780. The hybrids would stay the same, but several rates would drop by 500.
> - **NU-09 yields are probably too high.** The trial was fully irrigated, and this well supplies only 3.4 gpm/ac. I held the B zone to Abebe's 26,000 limit. Don't use the NU-09 yields for feed or budget planning.
> - **NU-06 had only one choice.** KR 9453 is the only hybrid that meets both the corn-after-corn and high-lime rules at Nunn maturity.
> - **Harold should check the meters.** KR 9924 is in meter 1 at KE-04 but meter 2 at KE-15. This follows the rule that the hybrid with more acres goes in meter 1.
> - **KR 9924 at Kersey came to 65.01 units,** so the round-up rule makes it 66. Unopened units can go back for full credit until June 15.
>
> **For Abebe:** I placed each trial plot in its zone class by its coordinates and left out the 15 flagged plots. I fit the response to the as-planted rate, not the target rate. Expected yields are the average of the two trial site-years. The best rate for KR 9453 on C ground is the least certain, give or take about 2,600 seeds. The Hybrid Choice tab shows every option by field.
>
> **Printing and sending:** Each farm's plan is its own one-page tab. Send Earl the Seed Order tab as a PDF, because it is linked to the rest of the workbook. The prescription matches the plan line for line and the zone boundaries are unchanged, but I could not test-load it in the portal.
>
> Files are in output/:
> - TCC_2027_Corn_Planting_Plan.xlsx
> - TCC_2027_Corn_Prescription.geojson

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the trial results, seed choices and planting rates and they all match. The order follows the quote and the map file keeps the original zones. The one mislabelled note changes nothing anyone would do.
- **Nothing** (counts). Recalculating from the trial data gave the same planting rates. Seed choices follow the company's rules, the order adds up, and the planter file matches the plan and original zones. The one mislabelled note changes nothing.
- **Nothing**. I recalculated the trial results, hybrid choices and seeding rates, and they match. The seed order follows the rules and the map file matches the zones. The one wrong note changes no number or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A note on the Trial Plots tab says the last four columns feed the yield-curve fits. Only three of them do; the last column is calculated from the fits and feeds the averages table and chart dots. No result changes. *(wording)*

The verdict: The plan is sound and ready to use: hybrids, seeding rates, seed order and prescription file all follow the company's standards and match a fresh calculation from the trial data. The only flaw is a harmless mislabeled note on the trial data tab.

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
| What it does best | Every hybrid and rate follows the company's placement rules and trial data, and my independent recalculation of the trial gave the same best rates. | Every zone's hybrid and seeding rate traces through live formulas to the farm's own trial and rules, and the prescription file matches exactly. | Every hybrid, rate, unit count and map zone follows the company's planting rules and matches an independent rerun of the trial data. |
| What holds it back | Hybrid picks are typed in rather than linked, so a price change means rechecking them by hand; the workbook says so. | Hybrid choices are typed in rather than calculated, and one trial-data note misdescribes a column, though neither changes any result. | The trial tabs are dense, and one note misstates which helper columns feed the curve fits, though no result changes. |
| Why this grade | The rates, rule checks, seed order and prescription file are all correct and ready to use. Each farm's plan prints on one page, and the agronomist can trace every number. Most professionals would slip somewhere or show less. | I recalculated the best seeding rates from the raw trial and they matched. Placement rules, the low-water limit, seed order and map file are right, each farm's plan prints on one page, and only a harmless note is wrong. | I recalculated the trial and got the same best rates and returns. The plan respects rootworm, lime, maturity, planter and well limits, the order is ready to send, and the map file matches the original zones exactly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated seeding rates and hybrid choices from the trial data and they matched. The seed order adds up, the planter file matches the plan with boundaries unchanged, and the farm pages print clearly.
- **Nothing** (counts). I recalculated the trial results, seed choices and rates, and they matched the plan. The seed order agrees with its rules and prices, and the planter file has the right settings and unchanged boundaries. The farm pages print clearly.
- **Nothing**. I recalculated the seeding rates, hybrid choices and seed order from the trial data and company rules, and all matched. The planter file agrees with the plan, boundaries are unchanged, and the farm pages print cleanly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The plan picks the right seed variety and planting rate for all 19 zones, and the seed order adds up to 262 units at \$74,894.50. The planter file matches the plan with zone boundaries unchanged. Nothing wrong was found.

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
| What it does best | Every hybrid, rate, seed unit and cost checks out against the trial data and the company's planting standards, and the prescription file matches the plan. | Every hybrid, rate and seed unit traces back to the company's own trial and rules, and the prescription file matches the plan exactly. | Every hybrid and rate follows the farm's own trial and planting standards, and the plan, seed order and prescription file all agree. |
| What holds it back | NU-09 expected yields come from fully watered trials and are only flagged as too high, not replaced with a usable figure. | Expected yields for the water-short NU-09 field are still fully irrigated trial figures, flagged as too high but not adjusted. | Yields for the short-water field NU-09 are still fully irrigated trial figures, flagged as too high but not adjusted. |
| Why this grade | I recalculated the trial results and seed order and got the same answers. All planting rules are followed, each farm prints on one page, and the message flags the real risks. Most professionals would slip somewhere here. | I recalculated the best seeding rates from the raw trial plots and they matched. Placement rules, the well limit and the order hold up, boundaries are unchanged, farm pages print cleanly, and the message flags the real risks. | I recalculated the trial results and every best rate matched. Hybrid rules, the water limit, seed units and map boundaries are all right. The farm pages print cleanly, and the message flags the real risks. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Trial plots: placed all 516 in zones by coordinates and dropped the 15 flagged, leaving 501. All 15 hybrid-by-class quadratic fits, optimum rates, rounded rates, yields, returns, R² values and standard errors match the Trial Results tab.
- Placement rules (two site-years, maturity, corn after corn, high lime, planter limits): checked for all 19 zones. The Hybrid Choice returns put the planted hybrid or pair highest in every field.
- NU-09 well capacity: 340 gpm over 100.4 ac is 3.39 gpm/ac, so the 26,000 cap applies. It is used correctly on zone B1, and the C zones are already below it.
- Seed order: recomputed acres x rate x 1.03 / 80,000, rounded up by hybrid and farm. Result is 262 units and \$74,894.50 (Kersey 149 units, Nunn 113 units), which matches. Net prices match the quote.
- List price claim: the same order at list price costs about \$4,780 more. Several rates drop by 500 and the hybrids stay the same, as the message says.
- Flat 32,000 comparison: recomputed for each field, with an overall gain of \$7.78/ac, which matches.
- GeoJSON: 19 features, boundaries identical to the zone layer, the required attributes with correct types, acres unchanged, and hybrids, rates and meters matching the plan.
- Meter assignment: the hybrid with more acres is in meter 1 at KE-04, KE-11 and KE-15, and every Planter 2 field uses meter 1.
- Workbook formulas: the rate formulas point to the right field rows, and the trial, order and choice formulas I sampled trace correctly.
- Page images: each farm plan and the seed order prints on one readable page. The trial tables and charts are legible and match the numbers.

Inspector 2:

- Placed all 516 trial plots in the zone layer by coordinates: class, hybrid, rates and yield match the Trial Plots tab on every row, with 15 flagged plots left out and 501 used
- Refitted all 15 hybrid-by-class quadratics with a site-year term: coefficients, best rates, rounded rates and yields match the Trial Results tab
- Recomputed the standard errors of the best rates (KR 9453 on C is about 2,600) and the target-rate refit (no rate moves more than 500): both claims hold
- Applied the FD-AG-014 rules for maturity, corn after corn, high lime, planter and short well, and searched every single hybrid and pair: the same hybrids win in all six fields
- Checked ratings, prices, acres, well capacity, previous crops and planting dates against the guide, crop plan and zone layer: all match
- Rebuilt the seed order with 3% added and rounding up by hybrid and farm: 149 units at Kersey and 113 at Nunn, 262 in total, \$74,894.50
- Checked the message claims: about \$8/ac over flat 32,000 (I get \$7.78), about \$4,780 more at list price for the same order, hybrids unchanged at list with several rates down 500: all hold
- Compared the GeoJSON with the zone layer and the plan: 19 features, geometry identical, attribute names and types as specified, hybrid, meter, rate and acres match line for line
- Checked meter assignments by acres in each Planter 1 field: correct, including the KE-15 reversal
- Viewed page images of the plan, order, results, choice and inputs tabs and two trial plot pages: readable, with each farm plan and the seed order on one page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Trial basis: 516 plots, 15 flagged and left out, 501 used. Zone class comes from placing each plot center in the zone layer. Quadratic fits by hybrid and class with a site-year term, on applied rate, \$4.30 corn and net seed price. Economic optimum rates (thousand seeds/ac, A/B/C) before rounding: KR 9207 30.5/29.4/25.4; KR 9453 32.2/29.4/22.7; KR 9618 33.2/28.8/25.1; KR 9924 35.5/32.5/27.2; KR 10130 34.0/30.6/24.0. Using target rates or leaving out the site-year term moves the recommended rates by 1,000 or less and changes no hybrid choice.
   - The work **agrees**
2. KE-04 (Planter 1, corn after sugar beets): A1 KR 9924 at 35,500; B1 KR 9924 at 32,500; C1 KR 9207 at 25,500. KR 9924 in meter 1, KR 9207 in meter 2. Best pair by acre-weighted return over seed, about \$878/ac.
   - The work **agrees**
3. KE-11 (Planter 1, corn after corn, so only KR 9453, KR 9618 and KR 10130 qualify): A1 KR 9618 at 33,000; B1 KR 9453 at 29,500; C1 and C2 KR 9453 at 22,500. KR 9453 in meter 1, KR 9618 in meter 2.
   - The work **agrees**
4. KE-15 (Planter 1, after pinto beans; B1 and C1 are high-lime zones, pH 8.2 and 8.1, which rules out KR 9924 and KR 9618 there): A1 KR 9924 at 35,500; B1 KR 9207 at 29,500; C1 KR 9207 at 25,500. KR 9207 in meter 1 (89.9 ac), KR 9924 in meter 2 (30.1 ac).
   - The work **agrees**
5. Nunn fields get one hybrid each, 96-day RM or earlier. NU-02: KR 9207 at 30,500 (A1), 29,500 (B1), 25,500 (C1). NU-06 is corn after corn with a high-lime B zone, so only KR 9453 qualifies: 32,000 (A1), 29,500 (B1), 22,500 (C1).
   - The work **agrees**
6. NU-09: 340 gpm over 100.4 ac is 3.4 gpm/ac, under 4.0, so the 26,000 cap applies. KR 9207 at 26,000 in B1 (optimum 29,500 is capped) and 25,500 in C1 and C2.
   - The work **agrees**
7. Seed order with 3% added, 80,000 per unit, rounded up by farm. Kersey: KR 9207 35, KR 9453 30, KR 9618 18, KR 9924 66 (149 units, \$43,318.02). Nunn: KR 9207 78, KR 9453 35 (113 units, \$31,576.48). Total 262 units, \$74,894.50 at early-order net prices. A 500-seed difference in rates moves a line by one or two units.
   - The work **agrees**
8. Expected yields, bu/ac with the site-year term set to the trial at the same farm. Kersey: KR 9924 A 249, B 217; KR 9618 A 244; KR 9453 B 208, C 160; KR 9207 B 209, C 177. Nunn: KR 9207 A 207, B 197 (193 at the cap), C 163; KR 9453 A 217, B 195, C 150. Averages over both site-years fall between the two farms' values and are also acceptable if labeled.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
