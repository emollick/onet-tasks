# Write a site-specific fall fertilizer and lime plan

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › everyday assignment for O\*NET task 18279

> **O\*NET task:** Compare crop yield maps with maps of soil test data, chemical application patterns, or other information to develop site-specific crop management plans.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare a Michigan field's yield maps with its soil tests and spreading logs, then write the grower's fertilizer and lime plan, spreader rate file and cell workbook. |
|:---|:---|
| Employer (invented) | Delray Milling Company, Detroit, MI |
| To hand over | Grower field plan (PDF), spreader rate file (GeoJSON) and cell workbook (Excel) |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Palmer, Grower Services Manager <lpalmer@delraymilling.com>  
> **To:** Sean Perry <sperry@delraymilling.com>  
> **Date:** Monday, September 14, 2026, 8:22 AM  
> **Subject:** FW: Welch, Dixon Rd 113, fall fertilizer and lime
>
> Sean,
>
> Hector's note is below. Please do the fall P, K and lime plan for this field, for the 2027 wheat crop, by GS-07. I need it by noon Thursday, September 17. Send me three things:
>
> 1. The field plan for Jeff, as a PDF of 2 to 4 pages. Show him how the yield maps line up with the soil tests and what has been spread, what is going on in each part of the field, and what we want to do there. Include a rate map for each product, tons to order and cost. Answer his three questions.
> 2. The rate file for Raisin Valley's spreader, as GeoJSON.
> 3. The cell-by-cell workbook for our field folder, as .xlsx, showing the yield, soil test and rate for all 46 cells.
>
> Send everything to me, not to Jeff or the dealer. I'll pass it along.
>
> Latoya
>
> ---------- Forwarded message ----------  
> **From:** Hector Yang <hyang@delraymilling.com>  
> **To:** Latoya Palmer <lpalmer@delraymilling.com>  
> **Date:** Friday, September 11, 2026, 4:47 PM  
> **Subject:** Welch, Dixon Rd 113, fall fertilizer and lime
>
> Latoya,
>
> I was at Jeff Welch's today. He has Raisin Valley booked for the week of the 28th and wants our plan first. The quote is attached with the soil test, yield, spreading logs and Bobby's field sheet. He asked me three things:
>
> - He usually puts on a flat 150 lb of 11-52-0 and 150 lb of potash, no lime. What would our plan cost against that?
> - The low ground on the east side has been poor most years. He wants to put extra fertilizer on it. Should he?
> - The corn along Dixon Road fell off in 2025 and it never had before. Why, and what do we do about it?
>
> Jeff reads maps fine, but he won't read a long report.
>
> Hector

Files that came with it ([all of them as text](inputs-as-text.md)):

- [D113\_asapplied\_2022-2024.csv](inputs/D113_asapplied_2022-2024.csv) · CSV table, 404 KB
- [D113\_cells.geojson](inputs/D113_cells.geojson) · map data, 14 KB
- [D113\_field\_sheet.docx](inputs/D113_field_sheet.docx) · Word document, 99 KB
- [D113\_soil\_26-04417.csv](inputs/D113_soil_26-04417.csv) · CSV table, 4 KB
- [D113\_yield\_2022-2025.csv](inputs/D113_yield_2022-2025.csv) · CSV table, 81 KB
- [GS-07\_fall\_P-K-lime\_standard.pdf](inputs/GS-07_fall_P-K-lime_standard.pdf) · PDF, 5 KB
- [Raisin\_Valley\_quote\_26-F0932.pdf](inputs/Raisin_Valley_quote_26-F0932.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [D113\_cell\_workbook\_fall2026.xlsx](output/D113_cell_workbook_fall2026.xlsx) · Excel workbook, 59 KB
- [D113\_fall2026\_rates.geojson](output/D113_fall2026_rates.geojson) · map data, 16 KB
- [D113\_field\_plan\_2027\_wheat.pdf](output/D113_field_plan_2027_wheat.pdf) · PDF, 1.8 MB

D113\_field\_plan\_2027\_wheat.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="D113_field_plan_2027_wheat.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="D113_field_plan_2027_wheat.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Latoya,
>
> The Welch plan for Dixon Rd 113 is ready: a 4-page PDF for Jeff, the rate file for Raisin Valley, and the 46-cell workbook for our field folder. All rates follow GS-07.
>
> **Jeff's three questions**
> 1. **Cost:** The plan saves money against his flat 150 + 150, even with lime added.
>
> | | His flat 150 + 150 | Our plan | Difference |
> |---|---|---|---|
> | Fertilizer, spread | \$11,740 | \$7,938 | \$3,801 less |
> | With 49 tons of lime | \$11,740 | \$9,482 | \$2,258 less |
>
>    He should order 5.5 tons of 11-52-0, 5.5 tons of potash and 49 tons of lime.
>
> 2. **Low ground:** No extra fertilizer. Water stands there because the tile outlet in F7 is crushed. Those five cells get crop removal only, and the plan tells him to fix the outlet.
> 3. **Corn along Dixon Road:** It was short of potash. Raisin Valley's log for fall 2024 shows about 47 lb/ac on the last five passes by the road, where 250 was ordered. The low yields and the lowest potassium tests on the loam follow the same strip. This plan starts building it back.
>
> **Before you pass it along**
> - **Raisin Valley's shortfall:** The plan tells Jeff what their log shows. The miss is about 2 tons of potash, worth roughly \$910 at this fall's price. I don't know whether he was billed for it, and I left the dollar figure out of his copy. You may want to call Christina Jimenez first.
> - **Dates:** Raisin Valley needs the rate file by Monday, September 21. The quote runs out Friday, September 25.
> - **Our field sheet:** It shows only the 250 lb ordered for fall 2024. It should note the short strip.
>
> **My judgment calls**
> - **F7:** Only its upper half ponds, but I treated the whole cell as wet. That holds back a small build-up there, and in F6, until the tile runs.
> - **Potash finding:** It rests on the log, the soil test, the yield map and Bobby's July 2025 note. There was no tissue test, and his photos weren't saved.
> - **Lime:** C4 and D3 need more than the 3.0-ton limit for one trip, so both are marked for a retest.
> - **Outlet repair:** I added advice to check with the landowner and the county drain office before digging. That isn't in our file.
>
> Sean
>
> Files are in output/:
> - D113_field_plan_2027_wheat.pdf
> - D113_fall2026_rates.geojson
> - D113_cell_workbook_fall2026.xlsx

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

- **Nothing**. Rates, tons, costs and the spreader file agree, and all three of Jeff's questions are answered clearly. One general note overlooks two wet spots, but pages 1 and 3 explain them correctly and nothing spread or ordered would change.
- **Nothing** (counts). Rates in all 46 cells match the company standard, costs add up, and all three questions are answered. One general note overlooks two wet cells, but the maps and two other pages treat them correctly, so nobody would act differently.
- **Nothing**. All 46 spreading rates match the company standard when recalculated, and costs and the spreader file agree. One general note overlooks two wet spots, but the plan states their treatment correctly elsewhere, so nobody would act differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A note on page 4 says every spot mapped as short gets extra fertilizer to build the soil. Two wet cells, F6 and F7, are mapped short but get only what the crop removes. Pages 1 and 3 state this correctly, and the rates are right. *(wording)*

The verdict: The plan answers all three of the farmer's questions correctly, and its rates, tons, costs and spreader file match the source data and company standard. The only fault is one loosely worded note about the wet low ground, which the plan states correctly elsewhere.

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
| What it does best | It finds the real cause of each poor area, answers the grower's three questions on page one, and backs them with correct rates and costs. | Page one answers the farmer's three questions plainly, with costs, causes and actions that trace back to the yield, soil and spreader records. | It finds the real cause in each part of the field and turns that into correct rates, tons and costs the farmer can follow quickly. |
| What holds it back | A general note on page 4 says all short soils get build-up, which is not true of wet cells F6 and F7. | A page 4 note says every short soil gets build-up, which is not true of wet cells F6 and F7. | A general note on page 4 says all short spots get build-up fertilizer, which is not true for wet cells F6 and F7. |
| Why this grade | All three files are ready to use. Rates, tons and costs agree, the spreader file is valid, and the missed potash, broken drain and acid soil are correctly identified. The one loose note changes nothing in the field. | The rates, tons and costs follow the company standard. It spots the potash spreading failure and the broken drain, and the maps are easy to read. The one wrong note changes no rate, so it could go out as is. | All three items are complete and usable. Costs and rates follow the company standard, and the farmer's three questions are answered plainly on page one with evidence. The only slip is one loose note that changes no rate. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 46 spots and every rate, tonnage and cost matched. Jeff's three questions are answered clearly. The loose page 4 note changes nothing, because pages 1 and 3 state the wet-ground treatment correctly.
- **Nothing** (counts). The rates, spreader file, tonnages and costs agree and follow the company standard, and all three questions are answered. One general note overlooks two wet spots, but the maps and two other pages give their treatment correctly.
- **Nothing**. I recalculated all 46 cells' rates, plus tons and cost, and they match the company standard and quote. Jeff's questions are answered. The loose page 4 note changes nothing: rates, maps and pages 1 and 3 handle F6 and F7 correctly.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A note on page 4 says every spot mapped as short gets extra fertilizer to build the soil up. Two wet spots, F6 and F7, are mapped short but get only what the crop removes, as pages 1 and 3 correctly say. *(wording)*

The verdict: The plan is sound and ready to use: rates, tons, costs and the spreader file all check out, and the farmer's three questions are answered clearly and correctly. The only flaw is one page 4 note that forgets the wet-ground exception stated elsewhere.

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
| What it does best | It traces the Dixon Road corn loss to a spreader shortfall in the machine log and answers all three farmer questions on page one. | It traces each poor area to its real cause, such as the missed potash strip and crushed tile outlet, and sets correct rates from that. | It traces the road-side corn loss to the spreader's potash shortfall by lining up the machine log, yield maps, soil tests and field notes. |
| What holds it back | A page 4 note says every short spot gets build-up fertilizer, which is untrue for wet cells F6 and F7. | A general note on page 4 wrongly implies every short cell gets build-up, though wet cells F6 and F7 get removal only. | A page 4 note says every short spot gets build-up fertilizer, which contradicts the correct removal-only treatment of F6 and F7. |
| Why this grade | Rates, tons and costs follow the company standard, all three files are ready to use, and the causes of poor yield are correctly diagnosed. The only confirmed slip is one loosely worded note that changes nothing. | All three files are ready to use, with rates, tons and costs that agree. The farmer's questions are answered plainly on page one, the manager is warned about the dealer's error, and the only slip is harmless. | All three files are ready to use, with no error found in rates, tons or costs. The farmer's questions get direct, well-supported answers, and the manager is warned about the dealer's shortfall. The one slip changes nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Assigned all 1,947 yield points to cells and recalculated yield share and cell wheat yield: matches the workbook for all 46 cells.
- Recalculated GS-07 rates for 11-52-0, potash and lime in all 46 cells (straw removal, CEC split, wet cells, 4-in. depth, ENP 1,640, 1.0 and 3.0 ton limits): no differences from the rate file or rate maps.
- GeoJSON: 46 features, geometry and original fields unchanged, three number fields, no blanks, correct file name.
- Tons, costs, order amounts, flat-program cost and savings recalculated: \$11,740, \$7,938, \$9,482, 5.5 / 5.5 / 49 tons all correct.
- Spreading logs: fall 2024 potash averages about 47 lb on the last five passes in column A and about 250 elsewhere; other runs even. The shortfall of about 2 tons and \$910 checks.
- Yield comparisons in the plan (49 against 91, 152 against 164, 142 against 187, area percentages) recalculated: correct.
- Soil values, dates, quote terms and field notes checked against inputs: correct.
- Workbook formulas sampled on every sheet: links and logic are sound and cached values agree.
- All four PDF pages viewed: readable, and the maps match the data. One general note on page 4 does not hold for two cells.

Inspector 2:

- Recalculated yield share, removal, build-up, rounding and lime for all 46 cells from the raw files under GS-07. All 138 submitted rates in the GeoJSON match.
- Compared the GeoJSON with the input cell file. Geometry and original properties are unchanged, the three numeric fields are present with no blanks, the file name is correct, and lime is in lb/ac.
- Recalculated tons, costs, order amounts and the flat 150 + 150 comparison. \$7,938, \$9,482, \$11,740, \$3,801 and \$2,258 all match, as do the 5.5, 5.5 and 49 ton orders.
- Checked the workbook's Soil, Yield and Spread log values against the raw lab, yield and as-applied files. No mismatches, no formula errors, and the formulas trace to the GS-07 settings.
- Checked the fall 2024 potash log. The last five passes, all in column A, average 46.7 lb/ac and the rest about 250. The shortfall is 4,067 lb, or about \$911.
- Checked the plan's yield, soil test and rate ranges for each area, including low ground 49 vs 91 bu and 152 vs 164 bu, and road strip 142 vs 187 bu. All match.
- Checked dates, quote terms, field-note references and tile outlet position against the inputs. All match.
- Viewed all four PDF pages and two of the workbook page images (Cells, Tons and cost). Maps are readable, and the rate-map labels match the rate file.
- Compared the page 4 notes with the rates and with pages 1 to 3. Found one contradiction, about build-up in F6 and F7.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tons and order: 11-52-0 5.36 tons, order 5.5; 0-0-62 5.18 tons, order 5.5; lime 49.0 tons on 25 acres, order 49. From GS-07 rates by cell times cell acres (112.88 ac total). Small rounding differences of 5 lb in a cell are fine.
   - The work **agrees**
2. Cost against the flat program: plan fertilizer \$6,838 plus spreading \$1,101 = \$7,938; lime \$1,544; total about \$9,482. Flat 150/150 on 112.88 ac at \$7.25/ac spreading is about \$11,740. Plan is about \$2,258 less including lime, \$3,801 less on fertilizer alone.
   - The work **agrees**
3. Dixon Road strip (A1 to A8, 20 ac): run RV24-1266 on 11/14/2024 put on only about 47 lb/ac of 0-0-62 against a 250 target (about 250 elsewhere), while 11-52-0 went on at full rate. A1 to A6 average K is 96 ppm against 117 to 128 in B1 to B6, and their 2025 corn fell to about 0.87 of field average after 1.02 to 1.06 in earlier years. The 7/8/2025 leaf-edge firing fits potassium shortage. Fix: 135 to 155 lb/ac of 0-0-62 across column A. The missed spread should be raised with Latoya.
   - The work **agrees**
4. East low ground (E5, F5, E6, F6, F7): standing water behind a crushed tile outlet in F7, not fertility. No extra fertilizer. Yields were about 0.58 of average in 2024 wheat but 0.94 in dry 2025; P and K are mostly at or above critical. Removal only: 11-52-0 at 70, 0, 70, 70, 80 lb/ac and 0-0-62 at 65, 65, 65, 65, 70 lb/ac in that cell order. Build-up is withheld in F6 (K 113) and F7 (P 26, K 108). Repair the outlet.
   - The work **agrees**
5. No 11-52-0 on six cells with P over 50 ppm: D1, E1, E2, F2, F3, F5. No 0-0-62 on four cells with K over 170 ppm: E1, E2, F2, F3. Old barn manure explains the high tests near the lot.
   - The work **agrees**
6. Lime on 10 cells with pH below 6.2, in ton/ac: A7 1.0, A8 1.3, B7 1.0, B8 1.0, C3 2.9, C4 3.0, C5 2.3, D3 3.0, D4 2.3, D5 1.8. Table rate x 4/8 x 2000/1640. C4 (calculated 3.9) and D3 (3.4) are capped at 3.0 and need a retest; A7, B7 and B8 are raised to the 1.0 minimum. C3 to D5 missed the 2019 lime and had 2023 beans at about 0.87 of average.
   - The work **agrees**
7. Best ground (B1 to B5, C1, C2) yields 1.13 to 1.16 of average and has P drawn down to 18 to 28 ppm, so it gets the heaviest 11-52-0: B1 130, B2 185, B3 225, B4 195, B5 160, C1 165, C2 215 lb/ac.
   - The work **agrees**
8. Sandy corner (A7, A8, B7, B8): low K (66 to 84 ppm) and droughty in 2025 (about 0.7 of average). K build-up still applies, to the 100 ppm level for CEC under 5: 0-0-62 at 135, 145, 110, 120 lb/ac.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
