# Compile land sales and county land values

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Appraisers and Assessors of Real Estate](../README.md) › everyday assignment for O\*NET task 21570

> **O\*NET task:** Obtain county land values and sales information about nearby properties to aid in establishment of property values.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a workbook of county land values for eleven parcels crossed by a new sewer line, plus nearby vacant land sales with unit prices and reasons for rejected deeds. |
|:---|:---|
| Employer (invented) | Flood City Right-of-Way, LLC, Johnstown, PA |
| To hand over | Excel workbook with three tabs |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Graciela Webb <gwebb@floodcityrow.com>  
> **To:** Marcus Burns <mburns@floodcityrow.com>  
> **Date:** Monday, February 9, 2026, 8:52 AM  
> **Subject:** Coldbrook Road sewer, land sales and county land values
>
> Morning Marcus,
>
> The Coldbrook Road sewer job is finally moving. Dennis Tucker at the Authority sent the final list, 11 parcels, and I start the easement valuations Friday. Before that I need the land data in one Excel workbook I can work from and keep in the file. Thursday noon would be great.
>
> Three tabs, please:
>
> 1. **Affected parcels.** All 11 in Dennis's order: size, zoning, the county's land assessment, which schedule rate it came from, what it works out to as market value at today's common level factor, and that per acre and per square foot.
>
> 2. **Land sales.** Arm's-length sales of vacant land, deeds dated February 1, 2023 or later, within 3 miles of the midpoint of the sewer line (straight line is fine, the midpoint is on Dennis's second tab). Teardowns count if the buyer was really after the lot. Group them the way Dennis does, lots, acreage and commercial, and number them L-1, A-1, C-1 and so on, newest first. I want the usual sale facts plus distance, utilities, topography and who confirmed it. Unit prices: per lot and per square foot for lots, per acre for acreage, per square foot for commercial. Low, median and high for each group.
>
>    Oh, and next to each sale show the county's land figure brought to market with the factor in force on the deed date, and how it compares to the price. I like to know how far off they are.
>
> 3. **Not used.** Every other vacant land deed in the county run, one line each, with the reason.
>
> Monique Flores at the county ran the extracts last week and her guide explains the codes. Earl's call notes are attached too.
>
> No need to pick values for our parcels, I'll do that part. Donuts in the kitchen if Earl hasn't found them.
>
> Thanks!  
> Graciela  
> Certified General Appraiser, Flood City Right-of-Way, LLC, Johnstown, PA
>
> Attached: coldbrook_affected_parcels.xlsx, coldbrook_key_map.pdf, county_parcel_extract.csv, county_sales_extract.xlsx, county_data_guide.pdf, land_sale_calls_Salazar.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [coldbrook\_affected\_parcels.xlsx](inputs/coldbrook_affected_parcels.xlsx) · Excel workbook, 7 KB
- [coldbrook\_key\_map.pdf](inputs/coldbrook_key_map.pdf) · PDF, 29 KB
- [county\_data\_guide.pdf](inputs/county_data_guide.pdf) · PDF, 6 KB
- [county\_parcel\_extract.csv](inputs/county_parcel_extract.csv) · CSV table, 26 KB
- [county\_sales\_extract.xlsx](inputs/county_sales_extract.xlsx) · Excel workbook, 18 KB
- [land\_sale\_calls\_Salazar.docx](inputs/land_sale_calls_Salazar.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Coldbrook\_land\_data.xlsx](output/Coldbrook_land_data.xlsx) · Excel workbook, 28 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Graciela,
>
> The Coldbrook Road land workbook is ready, with the three tabs you asked for. It has all 11 parcels in Dennis's order, 18 land sales and 23 vacant land deeds not used. At the current factor of 5.21, I recomputed all 11 county land assessments from the schedule and they agree.
>
> | Group | Sales | Low | Median | High | County figure as % of price (median, range) |
> |---|---|---|---|---|---|
> | Lots, per lot | 7 | \$27,000 | \$35,500 | \$41,000 | 90% (82–95%) |
> | Lots, per SF | 7 | \$0.86 | \$1.70 | \$1.82 | same |
> | Acreage, per acre | 6 | \$4,187 | \$6,887 | \$9,882 | 75% (63–94%) |
> | Commercial, per SF | 5 | \$3.98 | \$6.37 | \$7.28 | 76% (73–79%) |
>
> The county figure came in below the price on every sale used. Acreage prices per acre generally fall as tracts get larger, so the median won't suit every parcel.
>
> **Judgment calls**
> - **Teardowns:** L-3 (258 Oakridge) and C-2 (2024 Scalp) include the demolition the buyer priced before closing: \$11,500 and \$41,500. The deed prices are shown too.
> - **1241 and 1148 Elton:** This was one deed and one \$142,000 price, so it is one sale, A-3.
> - **Clean and Green:** For Yoder (No. 10) and sale A-4, I used the full schedule assessment, not the use value on the tax bill.
> - **Left out on Earl's calls:** The county had no flag on either of these. 703 Hostetler was a family sale, and 594 Luther included a pole building worth about half the price.
>
> **Before you value**
> - **Penrod (No. 2):** The county prices it on the secondary commercial schedule (C20), but all five commercial sales are on the higher C10 schedule. The only C20 land sale in the run, 4070 Scalp, is 4.4 miles out and unconfirmed. It sold at \$1.68 per SF, against the county's \$3.65 for Penrod.
> - **Grace Valley Church (No. 8) and Yoder (No. 10):** Their first acre is priced as a house site, which raises the county's per-acre figure.
> - **Gaps in the calls:** L-5 was confirmed by the buyer only. Earl's notes don't describe the slope on A-4, so please ask him.
> - **Coverage:** Monique's run covers "selected parcels" in four municipalities, with deeds through January 30, 2026. Other sales within 3 miles could be missing, so ask her how the parcels were picked.
>
> The Land sales tab prints on 11x17, the other two on legal.
>
> Files are in output/:
> - Coldbrook_land_data.xlsx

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

- **Nothing**. All three tabs are complete and match the county records, the call notes and the request. The right sales were picked, both teardowns were caught, and every excluded deed has a sound reason.
- **Nothing** (counts). All three tabs are complete. Parcel, sale and unused-deed figures match the county files, both teardowns were caught, unsuitable sales were excluded with reasons, and the formulas work. She can start her valuations from it.
- **Nothing**. All three requested tabs are complete. Parcels, sales, distances and county factors match the source files, the two teardowns and the hidden family sale were handled correctly, and every excluded deed has a sound reason.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook delivers all three requested tabs, and its figures match the county records and call notes. It handles the teardowns, the two-tract deed, the farm tax break and the uncoded family sale correctly. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | Every sale is correctly screened and priced, including both teardowns, the two-parcel deed and the uncoded family sale, using live, traceable formulas. | It picks the right 18 sales, including two teardowns with demolition added, and uses the correct county factor and assessment for each. | It catches every trap in the county data, from teardown costs to the two-parcel deed and the uncoded family sale, using live formulas throughout. |
| What holds it back | The Land sales tab is very wide, so it prints small across two pages, and one sale's slope is left as not in the notes. | The Land sales tab is very wide, with 31 columns and small print, so reading across one sale takes effort. | The land sales tab is very wide, so it prints small across two sheets and takes some scrolling to read. |
| Why this grade | The figures I compared with the county files match, and the traps in the data are handled and explained. The appraiser could start valuing from it on Friday without rework, which most professionals' first versions would not allow. | All three tabs are complete, with live formulas and no significant errors found. It avoids traps many would miss, such as a two-parcel deed, an uncoded family sale, a hidden building and tax-reduced farmland, and reconciles every deed. | All three tabs are complete and no mistake that matters was found. The right sales are in, the bad ones are out with clear reasons, and gaps in the call notes are stated. Most professionals would slip somewhere here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All three tabs are complete. Parcels, sales, prices, dates, county figures and rejected deeds match the county files and call notes. Teardowns and the two-parcel deed are handled sensibly, and the few source gaps are openly flagged.
- **Nothing** (counts). All three tabs are there and match the county files and call notes. The sales were chosen correctly, including the two teardowns and the hidden family sale. The message clearly flags the few open questions.
- **Nothing**. All three tabs are complete and match the county records and call notes. The right sales were kept, the teardowns and two-parcel deed were handled properly, and gaps are stated openly. She can start valuing from it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook delivers all three tabs as asked, with the right sales chosen, correct market-value factors and prices that match the county records and call notes. It also flags the judgment calls and gaps clearly, and checking turned up no mistakes.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | It sorts every deed correctly, catching both teardowns, the two-parcel deed, the hidden family sale and the pole-building sale, with live formulas throughout. | It catches every trap in the records: teardown demolition costs, the two-parcel deed, the hidden family sale and the use-value assessments. | It catches every trap in the county data, including teardowns, a two-parcel deed, an uncoded family sale and use-value assessments, with live formulas throughout. |
| What holds it back | The Land sales tab is very wide, with small print split across two large sheets, so it is slow to read on paper. | The Land sales tab is very wide, with 31 columns, so its small print and split pages are harder to read. | The Land sales tab is very wide with small print, so the confirmation details sit on a separate page from the prices. |
| Why this grade | All three tabs are complete and the figures match the county files. The traps in the records were handled properly, and the message warns about the few things to settle before valuing. Most professionals would miss something here. | All three tabs are complete, correct and built on live formulas. Sales were screened properly, exclusions are explained, and the message warns about the weak spots an appraiser needs to know before valuing. | All three tabs are complete and no error that matters was found. Tricky sales are handled correctly and explained, and the message warns about weak evidence for particular parcels. Most appraisers would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Affected parcels: all 11 are in Dennis's order, and tax parcel, acres, zoning, rate code, influence and land assessment match the county parcel extract.
- County schedule: I recomputed every parcel in the extract, including site acres, tiers and influence adjustments. All 11 affected parcels agree after \$10 rounding, and the farm and church site acres are handled correctly.
- Market value at factor 5.21, per acre and per SF: recalculated and correct. The schedule assessment, not the \$8,240 use value, is used for Yoder.
- Sewer midpoint: interpolating station 28+52 between MH-3 and MH-4 gives X 1,669,155, Y 345,111, which matches.
- Distances: recomputed for all 18 sales and 23 unused deeds, and all are correct. No sale used is beyond 3 miles.
- Sale selection: rebuilt from the county run plus Earl's calls. The same 18 sales result, including both teardowns. 703 Hostetler, 594 Luther and 932 Elton are rightly left out.
- Other possible teardowns: I checked the improved sales for low prices and for changes in building assessment. None was missed.
- Sale facts: instrument, deed and recording dates, price, parties, parcel, zoning, acres and assessment at sale match the county extract for all 18.
- Two-parcel deed 2024-0010083: counted once at \$142,000, with acres (22.60) and assessments (\$25,600) added correctly.
- Factor by deed date: correct on every sale, including A-6 (deed June 23, 2023, recorded in July) at 4.46 and L-2 (deed June 12, 2025) at 5.03.
- A-5 uses the \$5,520 vacant assessment at the sale date, not today's \$13,220. Correct.
- Unit prices, low/median/high and county-to-price ratios: recalculated, and they match both the workbook and the message table.
- Utilities, topography, terms, confirming party and call dates: compared with Earl's notes and found accurate.
- Not used tab: all 23 remaining vacant deeds are listed with correct facts and a valid reason. The count of 39 deeds on 40 lines, 16 used and 23 not used, is right.
- Message claims on Penrod/C20, 4070 Scalp at \$1.68 per SF, data coverage and paper sizes: checked and true.
- Page images and print setup: text is readable, nothing is cut off, and there are no formula errors or hidden sheets.

Inspector 2:

- Affected parcels: owner, location, acres, zoning, rate code, influence and assessment for all 11 match the county extract, in Dennis's order.
- Reran the land schedule for all 11 parcels and the rest of the extract, including tiers, the site acre and influence percentages. All agree to the nearest \$10.
- Market value at 5.21, per acre and per SF, recalculated for all 11. All correct.
- Sewer midpoint checked against the manhole coordinates. Station 28+52 at 1669155 / 345111 is right.
- Rebuilt the sale screen on deed date, distance, validity code and Earl's calls. Got the same 18 sales: 7 lots, 6 acreage, 5 commercial.
- Checked every sale's parcel, instrument, dates, parties, price, acres, zoning and assessment at sale against the extracts. No mismatches; A-3 correctly combines two parcels.
- Factor by deed date checked for every sale, including those near July 1. All correct.
- Unit prices, county-to-price comparisons, distances, and low, median and high recalculated. All correct and match the message.
- Utilities, topography, terms, confirming party and dates compared with Earl's call notes. All match, and gaps are disclosed.
- Teardowns L-3 and C-2: demolition of \$11,500 and \$41,500 added correctly, with the deed prices also shown.
- Not used tab: 39 vacant deeds on 40 lines, 16 used and 23 listed. None missing, and the reasons are supported.
- Message claims checked: Penrod C20 rate, 4070 Scalp at \$1.68 per SF and 4.4 miles, Clean and Green treatment, 703 Hostetler and 594 Luther exclusions. All hold.
- Page images and print setup: legible, nothing cut off, paper sizes as stated.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Affected parcels, LAND\_AV x 5.21 (factor for July 2025 to June 2026): No.1 \$294,469; 2 \$123,894; 3 \$29,958; 4 \$32,615; 5 \$28,811; 6 \$36,366; 7 \$46,369; 8 \$74,659; 9 \$78,358; 10 \$223,092; 11 \$50,016. Total assessed land \$195,510, indicated \$1,018,607.
   - The work **agrees**
2. No. 10 (Yoder, 38.60 ac, Clean and Green) uses the fair-market land assessment of \$42,820, giving \$223,092 or about \$5,780 per acre. The \$8,240 Clean and Green figure is a use value and is not brought to market with the factor.
   - The work **agrees**
3. 18 sales (19 parcels) qualify: 7 lots, 6 acreage, 5 commercial. Newest first: L 2025-0010748, 2025-0006318, 2025-0003265, 2024-0011636, 2024-0007658, 2024-0004489, 2023-0009760; A 2025-0008908, 2025-0004029, 2024-0010083, 2024-0005172, 2023-0011269, 2023-0006676; C 2025-0009366, 2025-0001085, 2024-0007906, 2023-0013060, 2023-0005195.
   - The work **agrees**
4. Two teardowns carry the buyer's demolition cost in the price: L-3 at 258 Oakridge Dr is \$24,000 + \$11,500 = \$35,500; C-2 at 2024 Scalp Ave is \$228,000 + \$41,500 = \$269,500, or \$7.28 per SF. Both are coded improved at sale and are found through the call notes.
   - The work **agrees**
5. A-3 (2024-0010083) is one deed for two tracts: \$142,000 once over 14.10 + 8.50 = 22.60 acres, or \$6,283 per acre. County land is \$25,600 x 5.03 = \$128,768, 91% of price.
   - The work **agrees**
6. Unit prices, low / median / high. Lots: \$27,000 / \$35,500 / \$41,000 per lot and \$0.86 / \$1.70 / \$1.82 per SF. Acreage: \$4,187 / \$6,887 / \$9,882 per acre. Commercial: \$3.98 / \$6.37 / \$7.28 per SF.
   - The work **agrees**
7. County land at the deed-date factor runs below price on all 18 sales. Median county-to-price ratio: lots 90% (82% to 95%), acreage 75% (63% to 94%), commercial 76% (73% to 79%); all sales 81%. Teardown ratios use the price including demolition.
   - The work **agrees**
8. Not used: 23 vacant land deeds. 3 dated before February 2023; 4 beyond 3 miles (4.4 to 5.4 mi, Adams Twp); 3 family; 1 related companies; 3 sheriff or tax claim; 2 government; 1 partial interest; 2 correction deeds; 2 adjoining owner; plus two coded 0 that the calls disqualify: 2024-0008970 (buyer's wife is seller's niece) and 2025-0005830 (pole building about half the price).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
