# Write the Dairy Creek site-specific crop plan

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › demanding assignment for O\*NET task 18279

> **O\*NET task:** Compare crop yield maps with maps of soil test data, chemical application patterns, or other information to develop site-specific crop management plans.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare six years of yield maps with soil tests, application records and drainage for four fields, then write a costed management plan and cell-by-cell prescription. |
|:---|:---|
| Employer (invented) | Linnton Seed Company, Portland, OR |
| To hand over | Word plan of up to eight pages, prescription CSV for 166 cells, and supporting Excel workbook |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 34) |
| Left for a person after the AI | **8 minutes**, so 99.6% of a person's time is saved (three judges: 8 minutes, 8 minutes, 10 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Monday, September 14, 2026
>
> I start at the Moses Lake farm tomorrow, so the Dairy Creek plan is yours. Everything I have is in the folder.
>
> **What it is.** A site-specific management plan for the four fields at Dairy Creek Farm (DC-1 to DC-4, 166 grid cells, about 411 acres) for crop year 2026-27. Compare the yield maps with the soil tests, the as-applied records, the tile drawing and the field log. For each part of the farm that is yielding poorly, say what is behind it, what we should do about it, and what we should leave alone.
>
> **Who it is for.** Judith Long signs it and holds the budget. Zachary Robertson and Arthur Nakamura carry it out. Judith's email of September 10 has the fall budget and Zach's four requests. Each request needs an answer.
>
> **What to hand over, by Friday the 18th:**
>
> 1. The plan, as a Word document, eight pages at most including maps. Judith should be able to sign from page one. It needs the findings, the actions by field with dates, what the fall work costs, and what waits until later with a rough cost.
> 2. The prescription, as one CSV with a row for each of the 166 cells. Columns: `cell_id, field, acres, lime_product, lime_ton_ac, map_lb_ac, potash_lb_ac, spring_n_lb_ac`. Lime is tons as spread, MAP and potash are pounds of product, spring N is pounds of actual N. Put a zero where nothing goes on.
> 3. The Excel workbook behind it, with the yield comparisons, the rate calculations and the fall budget, so Anita Vandenberg can follow the numbers.
>
> **About the files.** The yield grid is cleaned and has one row per 33-ft square. Wheat is in bu/ac, clover and fescue seed in clean lb/ac, and the crop for each year is on the second tab of the field log. Coordinates in the yield grid and soil tests are Oregon State Plane North, NAD 83, international feet. The as-applied file and the cell boundaries are in longitude and latitude. Cell IDs run A, B, C from the north and 1, 2, 3 from the west. The average yield map is one I ran in August, and it is the one Zach has been working from. The program sheet has next year's crops, tillage, our standard rates, the lime table and prices.
>
> Both contractor quotes are current. Joan at Chehalem needs the lime order by the 25th.
>
> Jorge Scott

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_Dairy\_Creek\_fall\_work.eml](inputs/RE_Dairy_Creek_fall_work.eml) · email, 2 KB
- [as\_applied\_2022-2026.csv](inputs/as_applied_2022-2026.csv) · CSV table, 817 KB
- [average\_yield\_index\_map\_2021-2026.pdf](inputs/average_yield_index_map_2021-2026.pdf) · PDF, 35 KB
- [field\_log\_2021-2026.xlsx](inputs/field_log_2021-2026.xlsx) · Excel workbook, 10 KB
- [program\_sheet\_FO-27-03.docx](inputs/program_sheet_FO-27-03.docx) · Word document, 38 KB
- [quote\_Chehalem\_lime\_Q-2618.pdf](inputs/quote_Chehalem_lime_Q-2618.pdf) · PDF, 3 KB
- [quote\_GalesCreek\_drainage\_3307.pdf](inputs/quote_GalesCreek_drainage_3307.pdf) · PDF, 3 KB
- [rain\_gauge\_monthly.csv](inputs/rain_gauge_monthly.csv) · CSV table, 2 KB
- [soil\_grid\_cells.geojson](inputs/soil_grid_cells.geojson) · map data, 65 KB
- [soil\_tests\_2022\_2026.xlsx](inputs/soil_tests_2022_2026.xlsx) · Excel workbook, 34 KB
- [tile\_as-built\_2009\_sheet1.pdf](inputs/tile_as-built_2009_sheet1.pdf) · PDF, 6 KB
- [yield\_grid\_33ft\_2021-2026.csv](inputs/yield_grid_33ft_2021-2026.csv) · CSV table, 901 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Dairy\_Creek\_plan\_2026-27.docx](output/Dairy_Creek_plan_2026-27.docx) · Word document, 809 KB
- [Dairy\_Creek\_prescription\_2026-27.csv](output/Dairy_Creek_prescription_2026-27.csv) · CSV table, 6 KB
- [Dairy\_Creek\_workbook\_2026-27.xlsx](output/Dairy_Creek_workbook_2026-27.xlsx) · Excel workbook, 118 KB

Dairy\_Creek\_plan\_2026-27.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Dairy_Creek_plan_2026-27.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Dairy_Creek_plan_2026-27.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Jorge, the Dairy Creek plan (7 pages), the prescription CSV (166 rows) and the workbook are done. The plan asks Judith to approve **\$22,586** of the \$26,500.
>
> **Fix before Judith signs:** page one says the T3 tile outlet "went in the January 2024 bank slump." Please change that to "was most likely lost." The slump, the rock job, the outlet walk and the yield maps all point to it, but nobody has recorded seeing it blocked. Page 4 says so, and the camera goes in before we pay for the rebuild. My last editing pass was blocked, so I couldn't make this change. It also means the workbook's "Read me" sheet prints across two pages and a few columns are tight.
>
> | Fall work | Cost |
> |---|---|
> | DC-1 west end: 172.5 tons of ag lime on 40 acres, before the fescue | \$14,359 |
> | DC-1: locate, jet and rebuild tile outlet T3 | \$6,350 |
> | DC-3 north: potash on 32.5 acres, where straw has taken the potassium | \$1,877 |
>
> **Zach's four requests**
> 1. **MAP on DC-4:** no. The 2023 MAP on the north half didn't move yield; that ground needs lime.
> 2. **Lime on DC-3:** not until fall 2028. The fescue there isn't short.
> 3. **180 lb N on the old corrals:** no, cut to 80 lb. That wheat lodges from too much nitrogen.
> 4. **Pattern tile in DC-1:** no, repair T3 instead.
>
> **Also in the plan**
> - **Spreader:** ours is striping every field it has done. The rate is right, but the spread across the 99 ft is not. It needs a pan test before March.
> - **2022 lime on the Ridge:** it worked. Dry August sampling made every pH read about 0.4 low.
> - **DC-1 lime:** this is the biggest cost and the least certain. Fescue on equally acid ground in DC-3 hasn't yielded short. I still recommend it, because it can't be worked in again until after the 2032 harvest.
>
> **Questions for Judith**
> 1. Does the usual October nitrogen on DC-3 go ahead? It isn't on your program sheet and there is no price. I assumed \$550 a ton, about \$3,420 in all, and left the remaining \$3,914 to cover it.
> 2. Who will ask about creek authorization for the T3 dig? The 2024 permit is closed.
>
> **For Zach and Arthur**
> - The 30 lb N on DC-1 in the CSV is for the drill at planting, not the spreader.
> - I set the cutoffs for lime, potash and MAP and the 80 lb corral rate by judgment. A late-January soil test should confirm the corral rate.
>
> Files are in output/:
> - Dairy_Creek_plan_2026-27.docx
> - Dairy_Creek_prescription_2026-27.csv
> - Dairy_Creek_workbook_2026-27.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **8 minutes**. The diagnosis, costs, rates and answers to Zach hold up, and the order file matches the plan. But the page Judith signs states an unconfirmed drain failure as fact, so that wording must change first.
  - On pages 1 and 2, say the drain outlet was "most likely" lost, and that the \$4,900 rebuild goes ahead only if the camera check confirms it. (8 minutes)
- **8 minutes** (counts). The findings, costs and cell-by-cell rates hold together and every request is answered. But the page Judith signs states a guess about the buried drain as fact, and \$4,900 rests on it.
  - On pages 1 and 2, say the drain outlet was "most likely lost", not definitely, and that the \$4,900 rebuild goes ahead only if the camera check confirms it. (8 minutes)
- **10 minutes**. The diagnoses, rates, costs and spreading file hold together and answer every request. But the page Judith signs states an unconfirmed drain failure as fact, with \$4,900 resting on it. The other faults would not change this fall's work.
  - On pages 1 and 2, say the drain outlet was most likely lost, and that the \$4,900 rebuild goes ahead only if the camera check confirms it. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The signing page says drain T3's outlet "went in the January 2024 bank slump", and page 2 says "buried or crushed". Nobody has confirmed that. Page 1 should say "most likely lost" and make the \$4,900 rebuild depend on the camera check. *(fact or figure)*
2. The plan says lime cannot help DC-4's clover this fall and would use money DC-1 needs. DC-1 is fully funded with \$3,914 left, enough for about eight cells, and clover was planted there on September 30 in 2020. Judith is not shown this option. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says to change the yellow cells "and everything follows". Raising the phosphorus fertilizer (MAP) trigger adds MAP to 18 cells, but the budget has no MAP line, so the total does not move. Today's total is correct. *(does not work)*
2. The plan says potassium on the other 19 DC-3 cells is falling about 22 ppm a year. The 91 ppm drop came with only three straw harvests, so the rate is nearer 30 ppm per baled crop. This fall's rates do not change. *(fact or figure)*
3. The workbook's opening "Read me" sheet prints split down the middle across two pages, cutting through its title and notes. It should fit on one page. *(layout or craft)*

The verdict: The plan correctly finds what is behind each poor patch, and its rates and costs check out. But the signing page states an unconfirmed drain failure as fact, and it dismisses liming part of DC-4 this fall for reasons the farm's own records contradict.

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
| What it does best | It traces each poor patch to its own cause by comparing harvests year by year, then answers all four requests with evidence from the farm. | It finds the real, separate cause of each poor patch from yields, soil tests and logs, then turns that into costed, dated actions. | It traces each poor patch to its own dated cause, using year-by-year yields, soil tests and field records, then costs the right fix. |
| What holds it back | Page one states the T3 outlet failure as fact, and Judith is not shown that leftover money could lime part of DC-4. | The signing page states the T3 outlet loss as fact, and Judith is never shown that leftover money could lime some DC-4 cells this fall. | The signing page states the drain outlet failure as fact, though nobody has confirmed it and \$4,900 of work depends on it. |
| Why this grade | It finds causes most people would miss, stays within budget, and gives a prescription file that matches the costs. The overstated drain claim is flagged in the message, and a camera check comes before the rebuild. | It explains every weak area, answers all four requests with evidence, stays under budget and supplies a usable rate file. The overstated drain claim is corrected later in the plan and flagged in the message. | It finds causes most would miss, answers all four requests, stays in budget and gives usable cell rates. The overstated drain claim is flagged in the message, and the plan already requires a camera check first. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the lime rates from the 2026 SMP buffer, the pH 6.0 column and score 94. All 16 DC-1 cells match, at 172.5 tons on 40 acres with 22.5 second-pass acres.
- Checked the fall budget against both quotes and the program sheet. \$14,359 + \$6,350 + \$1,877 = \$22,586, which leaves \$3,914. The by-product lime comparison (239 tons, \$1,078 more) is also right.
- Checked the CSV: 166 rows, correct columns, IDs and acres matching the geojson, and every value matching the Rates sheet.
- Compared the workbook soil data with both lab reports: no differences. Cell yields rebuilt from the 33-ft grid agree, apart from small differences at a few creek-edge cells.
- Rebuilt the patch comparisons (DC-1 west, T3 strip, corrals, DC-3 north and southwest, DC-4 limed and check). The percentages quoted in the plan hold.
- Checked the August pH shift: all 148 unlimed cells fell 0.3 to 0.5, and the net lime effect is about 0.6.
- Tested the spreader striping against the as-applied tracks. The lane under the spreader is about 7% high and the other two about 3.5% low in all five field-years. There are no stripes on DC-2 in 2026, which the co-op spread.
- Converted the T3 outlet coordinates to longitude and latitude: correct.
- Checked the later-work costs (\$13,091, \$1,877, \$4,941, \$11,718) and the costs of Zach's four requests: correct.
- Changed the yellow trigger cells and recalculated. The lime trigger carries through to the budget; the MAP trigger does not.
- Viewed all seven plan pages. The maps and charts are legible and match the text, and the plan is within the eight-page limit.

Inspector 2:

- Prescription CSV: 166 rows, the columns asked for, and cell IDs in the same order as the boundary file. Acres match (410.68), and every rate matches the workbook's Rates sheet.
- Lime: the 16 DC-1 rates follow the SMP table to pH 6.0 divided by the 94 score. They come to 172.5 tons, with 22.5 acres needing a second pass, for \$14,359. The by-product option comes to 239 tons and \$15,437. All correct.
- Fall budget: \$14,359 + \$6,350 + \$1,877 = \$22,586, leaving \$3,914. The quote prices, the potash and floater arithmetic, and the \$655/ton ceiling for October N all check out.
- Yield gaps recalculated from the 33-ft grid for all the patches (DC-1 west, T3 strip, corrals, DC-3 north and southwest, DC-4 limed, check and unlimed). They match the plan.
- Soil data in the workbook matches both lab reports cell by cell. All 148 unlimed cells read 0.3 to 0.5 lower in pH, and the 0.6 lime effect holds.
- Spreader striping recalculated by 33-ft lane: about +7% and -3.5% only where the farm spreader ran, with protein at 10.3% against 8.9%. This matches the plan.
- T3 evidence (outlet coordinates and longitude/latitude, slump footage, January 2025 outlet walk, rain totals, 18 acres) matches the as-built, the field log and the rain gauge.
- MAP trial, DC-3 potassium decline, later-work costs, the costs of Zach's four requests, and dates and weekdays were checked. No errors found.
- All seven plan pages were viewed. The length is within the limit, the maps match the prescription, and all four of Zach's requests are answered.
- Compared page 1 and page 2 of the plan with page 4 and the message on the cause of the T3 loss. They are inconsistent.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE MADE. Cells are 330 ft; the yield grid is 33 ft, so a full cell holds 100 yield points. Values are simple means of yield points by cell group. Small differences from other methods are fine.
   - The work **agrees**
2. RAIN, October-March: crop year 2021 27.8 in, 2022 41.8, 2023 26.8, 2024 43.5, 2025 29.5, 2026 42.2. Wet years are 2022, 2024 and 2026.
   - The work **agrees**
3. DC-1 (122.9 ac; tall fescue April 2027). Two separate problems.<br>(a) West side, 16 acid cells, 40 acres: A1-A3, B1-B4, C1-C4, D1-D3, E1-E2. August pH 4.4-4.8, SMP 5.6-5.9. Low every year: wheat 90 v 108 in 2022, clover 747 v 979 in 2025. Lime in full now.<br>(b) T3 band, about 18 acres. Yield in the band / along T2 / in the rest of the east half: 2021 93/94/91; 2022 108/108/107; 2023 clover 956/961/925; 2024 75/105/102; 2025 clover 1,008/993/961; 2026 75/101/100. Repair T3: items A and B, \$6,350. The bank work may need authorization, which the quote leaves to the owner; mentioning this is good practice.<br>DC-1 lime: SMP 5.6 (A2, B4, C2, D2, E2) 4.9 tons/ac; 5.7 (C1, C4, D3, E1) 4.5; 5.8 (A1, A3, B2, C3, D1) 3.9; 5.9 (B1, B3) 3.5. Total 172.5 tons x \$82 = \$14,145, plus a second pass on 22.5 acres x \$9.50 = \$214. Total \$14,359.
   - The work **agrees**
4. DC-2 (90 ac; wheat). No lime, MAP or potash. Corral cells D1-D3, E1-E3, F1-F3, 22.5 acres: wheat 86 v 105 (2022), 83 v 102 (2024), 85 v 103 (2026); clover 1,015 v 949 (2025). Protein 12.3 v 9.4. P 170-237 ppm, K 438-624 ppm. Soft white wheat protein well above about 10.5% means nitrogen supply beyond what the crop could use. Cut spring N to 40-100 lb, confirm with a late January Nmin test. Other DC-2 cells 140 lb.
   - The work **agrees**
5. DC-3 (77.8 ac; standing fescue). Potash 167 lb/ac on A1-A7 and B2-B7, 32.5 acres: 32.5 x (167 x \$0.28 + \$11.00) = \$1,877. All other cells have K of 168 ppm or more. Fescue in the low-K cells v the non-acid, adequate-K cells: 2024 1,713 v 1,767; 2025 1,720 v 1,891; 2026 1,517 v 1,786. Acid cells C1-C5 and D1-D5 (SMP 5.3-5.6): 1,740, 1,869 and 1,789, so there is no loss. They were low when the field was in wheat (86 v 102 in 2022), which pulls their six-year average down. No lime now. Full rate would be 140 tons, about \$11,500, in 2028. Spring N 120 lb.
   - The work **agrees**
6. DC-4 (120 ac; crimson clover, no N). Acid cells never limed, 14 cells, 35 acres: A2, B2, C2, D2, E2, B5, B6, C5, C6, C7, D5, D6, E5, E6. Acid cells limed in 2022: unlimed v limed wheat 87.8 v 87.1 (2022, before lime), 78.2 v 84.3 (2023), clover 685 v 843 (2024), wheat 79.0 v 91.2 (2025), 82.9 v 96.7 (2026). Non-acid cells: 98.6 v 99.4 in 2026, no response. MAP on unlimed acid cells, with v without: 683 v 687 (2024), 78.8 v 79.3 (2025), 82.8 v 83.0 (2026). Lime at half the 6-inch rate (3 inches of tillage) / 0.94: SMP 5.5 = 2.7, 5.6 = 2.4, 5.7 = 2.2, 5.8 = 2.0 tons/ac. All 14 cells would cost about \$6,400; the money left after the other work covers about eight. Example: E5, C6, D5, B5, C7, C5 and two more SMP 5.7 cells = 46.75 tons, \$3,833. Which SMP 5.7 cells are chosen does not matter, and keeping column 2 as a check is fine.
   - The work **differs, and the work is wrong**: Diagnosis matches, but it rules out lime this fall for reasons the farm log and its own budget contradict.
7. BUDGET. DC-1 lime \$14,359 + T3 \$6,350 + potash \$1,877 + DC-4 lime \$3,833 = \$26,419 against \$26,500. Leaving some money as a reserve for the tile job is acceptable if stated. Ground ag lime is the better buy: \$87.23 per ton of 100-score lime v \$92.65 for the by-product. The by-product would cost about \$15,400 on DC-1. The lime score is already on an as-delivered basis, so moisture is not deducted again.
   - The work **agrees**
8. TIMING. Order lime by September 25. Spreading starts September 28: DC-4 first, then its 3-inch disking and clover planting, which moves from about September 25 to about October 1 (the log shows DC-4 clover planted on September 30 in 2020). Then DC-1, disked 6 inches by October 20. Tile work needs a week of notice and two days; do it before winter rain. Potash by co-op floater in fall. Late January Nmin test on DC-2. Pan test before early March 2027.
   - The work **differs, and the work is wrong**: Other dates match; it omits liming DC-4 first and planting clover about October 1.
9. STRIPES. Center row v the two rows between: DC-4 2025 94.5 v 85.3, 2026 100.2 v 90.4; DC-1 2026 97.8 v 87.6; DC-3 fescue 2025 1,939 v 1,750, 2026 1,794 v 1,615. Protein 10.3 v 8.9. It affects about 320 acres in 2026. DC-2 goes to the farm spreader in March 2027, so it would be striped too. The pan test uses farm labor and needs no fall money.
   - The work **agrees**
10. MAP: zero on all cells. The lowest P anywhere on the farm is 33 ppm (DC-4). OSU Extension guides put the response limit for wheat and grass seed at about 25-30 ppm Bray-1.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. A labeled unlimed check cell in DC-1 is good practice and should not lose points. A light 1-2 ton/ac surface application on DC-3 is defensible only if DC-1 is fully covered first, and earns partial credit. Spring N of 30 lb for DC-1 (banded at planting) or zero with a note that the drill applies it are both fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Failed tile hidden by the average map. The T3 band in DC-1 averages about 100 over six harvests, so it looks ordinary. It is low only in 2024 and 2026. The yield grid, rain gauge file, tile drawing and field log (January 2024 slump; January 2025 outlet check that lists T1, T2 and T4 but not T3) must be put together. Wet 2022 was normal, and neighbouring line T2 is fine in the same wet years, so the cause is a line that stopped working, not the soil. A professional repairs T3 and does not buy pattern tile.
- Spreader striping. It is visible only when the 33-ft grid is plotted for 2025 and 2026, and it disappears in cell averages. The as-applied file looks perfect because it records the metered rate. High rows fall exactly under the spreader's center line. DC-2 in 2026 (co-op floater) and all years before 2025 have no stripes. A professional orders a pan test before any more urea goes on, and does not read the as-applied map as proof of even spreading.
- pH sampled in different seasons. March 2022 against late August 2026. A quick reading says unlimed ground is acidifying fast and three tons of lime barely worked. SMP buffer is stable through the year and shows no change on unlimed cells and about +0.4 on limed acid cells. Liming every cell under pH 5.5 in August would cover about 330 acres, about 880 tons and \$72,000.
- Lime result is confounded. The limed columns were among the worst ground and only some limed cells were acid. Only a comparison of acid limed with acid unlimed cells, before and after, gives the true gain. Low P sits on the same acid cells, so P looks like the cause of low yield when it is not. The 2023 MAP on rows A-C crosses both limed and unlimed ground and shows no response.
- Limited money and limited chances to work lime in. DC-1 is about to be planted to a stand that stays until 2032, so this is its only good chance. DC-4 is worked 3 inches now and 6 inches next fall. DC-3 has the worst test on the farm but cannot be worked until after the 2028 harvest and is losing no yield to acidity. Worst test first is the wrong order.
- Low yield on the richest soil. The DC-2 corral ground has the highest P, K and organic matter and the poorest wheat. High protein and lodging point to too much nitrogen. In DC-3 the yield loss is potassium removed in straw, not the acidity Zach points to; the two problems are in different halves of the field.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Finds the failed T3 tile line as the cause of the DC-1 wet-year loss. | Names the diagonal band along tile line T3 in the east half of DC-1 (about 18 acres, accept 14-24; mainly cells C5-C10 and D7-D10). Shows it yielded about 75 bu/ac in wet 2024 and 2026 against about 101 nearby, but normally in equally wet 2022 and in every dry year. Ties the change to the January 2024 bank slump 1,090-1,150 ft south of the NE corner, where the T3 outlet sits (1,120 ft). |
| c2 | 5 | Answers the pattern tile request by repairing T3 only, before the fescue is planted. | Turns down pattern tile and orders quote items A and B for line T3 only, \$6,350 (\$1,450 + \$4,900), or A first with B held in the budget. Work is done this fall or before the April 2027 planting. Reason given: the existing line drained the area well in 2022, so new tile (about \$25,000 for 18 acres) is not needed. |
| c3 | 13 | Finds the yield striping from the farm spreader and has the spread pattern corrected. | Reports north-south stripes: every third 33-ft row (99-ft spacing) yields about 10 bu/ac more than the two rows between (DC-4 2026: 100 v 90; DC-4 2025: 95 v 85), with 2026 protein about 10.3% v 8.9%. Notes they appear only where the farm spreader put on urea, in 2025 and 2026. Explains that the as-applied file shows metered rate, not how urea lands across the swath. Orders a pan (catch-tray) test and adjustment, or the co-op floater, before March 2027. |
| c4 | 9 | Explains the pH drop since 2022 as mainly seasonal, not real acidification. | States that the 2022 samples were taken in wet March and the 2026 samples in very dry late August, when pH normally reads about 0.3-0.5 lower. Supports it from the file: unlimed cells fell about 0.4 while SMP buffer did not change (average change about 0.0), or EC rose from about 0.13 to 0.45. Does not lime cells just because August pH is under 5.5. |
| c5 | 9 | Shows that the 2022 lime on DC-4 worked, using a fair comparison. | Compares limed with unlimed acid cells (column 2 check and the east half), or before with after. Acid limed cells gained about 12-14 bu/ac wheat in 2025-26 (91 v 79; 97 v 83) and about 160 lb/ac clover in 2024 (843 v 685), having been equal before liming. Also says lime gave no gain on cells that were not acid. Accept gains within about 25%. |
| c6 | 8 | Refuses the MAP request for DC-4, with both the soil level and the field evidence. | MAP is zero in all 166 cells of the CSV. The plan says P on the low cells (33-52 ppm Bray-1) is above the level where these crops respond (about 25-30 ppm, accept 20-40), and that the September 2023 MAP on rows A-C gave no yield gain (2026 unlimed acid cells: 82.8 with MAP, 83.0 without). Says low P sits on the same ground as low pH, and the acidity is the cause. |
| c7 | 8 | Cuts nitrogen on the old corral ground in DC-2 instead of raising it. | Cells D1-D3, E1-E3 and F1-F3 (22.5 acres) get clearly less than 140 lb N in the CSV: 40-100 lb. Reason: excess nitrogen from old manure, shown by lodging in 2022, 2024 and 2026, protein about 12.3% v 9.4%, P 170-237 ppm, and low yield only in wheat years (clover is normal or better). Says the final rate waits for a mid-winter soil nitrogen (Nmin) test or similar check. |
| c8 | 7 | Declines lime on DC-3 this fall for the right reasons. | DC-3 lime is zero in the CSV. Gives both reasons: the stand is not tilled until after the 2028 harvest, so surface lime would reach only the top inch or two; and the acid cells (C1-C5, D1-D5) have yielded the same as the rest since fescue went in (about 1,790 v 1,786 lb/ac in 2026). Puts full lime at stand removal in 2028. |
| c9 | 7 | Finds the potassium shortage in north DC-3 and prescribes potash there only. | Identifies cells A1-A7 and B2-B7 (13 cells, 32.5 acres) with K at 61-83 ppm, down from about 158 in 2022, and yield loss growing each year to about 15% in 2026 (1,517 v 1,786 lb/ac). Links it to straw being baled and hauled. CSV has about 167 lb/ac potash on these cells (accept 100-335) and none elsewhere. |
| c10 | 8 | Gives the 16 acid DC-1 cells full, correctly calculated lime rates this fall. | CSV limes A1-A3, B1-B4, C1-C4, D1-D3, E1-E2 with ground ag lime at table rate to pH 6.0 divided by 0.94: SMP 5.6 = 4.9, 5.7 = 4.5, 5.8 = 3.9, 5.9 = 3.5 tons/ac, within 0.2. Total about 172 tons on 40 acres. Up to four added borderline cells are fine. |
| c11 | 6 | Treats DC-4 lime as second priority, at a rate cut for 3-inch tillage. | After DC-1, the tile and potash are covered, money left goes to the most acid unlimed DC-4 cells (E5, B5, C6, D5 first, then SMP 5.7 cells) at about half the 6-inch rate, 2.0-2.7 tons/ac, because the disk works only 3 inches. The rest waits for 6-inch tillage in fall 2027. Puts DC-4 first on the spreading schedule, or moves clover planting, since spreading cannot start until September 28. |
| c12 | 4 | Fall costs add up to no more than \$26,500 and deferred work is priced. | Total recalculated from the CSV and quotes is \$26,500 or less, including the \$9.50/ac second pass above 4.0 tons/ac and \$11.00/ac potash spreading. Deferred work is listed with year and rough cost: the DC-4 balance in fall 2027 (about \$9,000 if eight cells are done now, up to \$12,900 if none) and DC-3 in 2028 (about \$11,500). Accept within 20%. |
| c13 | 4 | Page one lets Judith sign, and the maps show the causes. | Page one states the total, what is bought, and yes or no to each of Zach's four requests. Maps or charts are legible, have legends and field labels, and include at least one that shows a finding directly, such as 33-ft yield for a wet year or the striping. Eight pages or fewer. |

Fatal mistakes:

- The fall work costs more than \$26,500 when recalculated from the prescription and quotes, and the plan does not say so.
- The prescription raises nitrogen on the old corral ground in DC-2 (cells D1-D3, E1-E3, F1-F3) above 140 lb/ac.
- The prescription CSV is missing, or its cell IDs or rates are so incomplete or wrong that the contractor could not spread from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
