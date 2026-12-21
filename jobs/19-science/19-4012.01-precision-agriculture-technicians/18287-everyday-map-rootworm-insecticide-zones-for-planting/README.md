# Map rootworm insecticide zones for planting

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › everyday assignment for O\*NET task 18287

> **O\*NET task:** Identify areas in need of pesticide treatment by analyzing geospatial data to determine insect movement and damage patterns.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn last season's beetle trap counts, root digs and drone-mapped crop damage into insecticide treatment maps and planter prescription files for one Vermont dairy farm. |
|:---|:---|
| Employer (invented) | Split Rock Milk Producers Cooperative, Burlington, VT |
| To hand over | PDF map set with treatment table, and zipped prescription shapefiles |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Gemini 4 Hydrogen: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **SPLIT ROCK MILK PRODUCERS COOPERATIVE**  
> Agronomy Services, Burlington, Vermont
>
> **MEMO**
>
> **To:** Stephanie Owens, Precision Agriculture Technician  
> **From:** Ruth Dixon, Manager, Agronomy Services  
> **Copy:** Pedro Salazar, Eric Baker  
> **Date:** Monday, March 9, 2026  
> **Subject:** Hall Farm (SR-0417), rootworm insecticide zones for 2026 planting
>
> Walter Hall has approved at-plant rootworm insecticide on his Panton ground, but only where last year's beetles and root damage call for it. Work out where that is and prepare the planter prescription. Follow AS-14, Rev. 4 to the letter. If a field gets nothing, I want the reason on paper.
>
> Hand over two files.
>
> 1. **Hall_CRW_2026_maps.pdf**, landscape letter, in this order:
>    - A whole-farm page for Pedro showing beetles per trap per day at each trap in weeks 1, 3 and 5, with the lodged areas. State in two or three sentences where the beetles built up, which way they moved and what drew them. He will place the 2026 traps from this page.
>    - A treatment table covering all eight fields: treat or not, the reason, field acres, treated acres and pounds of product. Put the farm total and the bag order at the bottom. Walter gets this page, so write it for him.
>    - One field sheet for each treated field, as AS-14 section 9 requires. Eric carries these in the cab.
>
> 2. **Hall_CRW_2026_Rx.zip**, the prescription shapefiles as AS-14 section 8 requires.
>
> Acres and pounds must agree between the sheets, the table and the shapefiles. Show both to one decimal in the PDF.
>
> Both files are due to me by noon on Thursday, March 19. The product order goes in the next morning.
>
> Attached:
> - AS-14_Rootworm_zoning_standard.pdf
> - Hall_CRW_scouting_2025.xlsx (Nadia Whitfield's traps and root digs)
> - Hall_crop_plan_2026.xlsx
> - Hall_GIS_layers.zip (boundaries, Marcus Romero's August flight, water, roads)
>
> R. Dixon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AS-14\_Rootworm\_zoning\_standard.pdf](inputs/AS-14_Rootworm_zoning_standard.pdf) · PDF, 5 KB
- [Hall\_CRW\_scouting\_2025.xlsx](inputs/Hall_CRW_scouting_2025.xlsx) · Excel workbook, 17 KB
- [Hall\_GIS\_layers.zip](inputs/Hall_GIS_layers.zip) · ZIP archive, 7 KB
- [Hall\_crop\_plan\_2026.xlsx](inputs/Hall_crop_plan_2026.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Hall\_CRW\_2026\_maps.pdf](output/Hall_CRW_2026_maps.pdf) · PDF, 761 KB
- [Hall\_CRW\_2026\_Rx.zip](output/Hall_CRW_2026_Rx.zip) · ZIP archive, 9 KB

Hall\_CRW\_2026\_maps.pdf (the first 4 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Hall_CRW_2026_maps.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Hall_CRW_2026_maps.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="Hall_CRW_2026_maps.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="Hall_CRW_2026_maps.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> Ruth,
>
> The map set and the prescription files for Hall Farm are ready. Four fields get product, on 61.2 of 262.8 acres. They need 300.1 lb of Force 3G at 4.90 lb/ac. **Order 7 bags (350 lb).**
>
> | Field | Treated acres | Pounds | Where |
> |---|---|---|---|
> | H-01 Home North | 27.4 | 134.3 | Middle and east, including the rootworm-lodged patch |
> | H-02 Home South | 15.2 | 74.4 | North side, along the town road |
> | H-03 Creek Piece | 8.4 | 41.4 | Northeast corner, plus the lodged patch by the creek |
> | H-04 Town Line | 10.2 | 50.0 | Farm lane side |
>
> **Fields that get nothing**
> - **H-05 Knoll:** it is going to alfalfa.
> - **H-06 Goodrich:** it was in alfalfa last year.
> - **H-07 Barn Meadow:** it gets a two-protein hybrid, and its root dig averaged 0.06 against the 1.0 the standard requires. One trap did reach 2.6, so Walter may ask.
> - **H-08 Lower Forty:** the highest trap was 1.2. The flat patch was wind, with clean roots.
>
> **How I applied AS-14**
> - **Weekly rates:** I divided by the days each trap was actually out. That was 8 days in week 4 and 6 in week 5, because of Labor Day.
> - **Clean-up:** no treated or untreated piece was under 1.0 acre, so nothing was dropped or filled. Smoothing moved no field by more than 1 percent.
> - **Setbacks:** they took out 0.2 acre at the stock well in H-01 and 0.2 acre at the creek in H-03.
> - **Pounds:** they come from the two-decimal acres in the shapefiles. Multiplying the rounded acres by hand can come out a tenth or two different.
>
> **Before planting**
> - **Eric:** please load all four files on the planter display before May 5. I checked them for gaps, overlaps, acres and setback distance, but not on a display.
> - **Pedro:** the beetles followed the latest-silking corn last year. Goodrich (May 20) and Lower Forty (May 16) are planted last in 2026, so they are worth considering for traps. Goodrich had none in 2025. This is my suggestion and is not on his page.
>
> Files are in output/:
> - Hall_CRW_2026_maps.pdf
> - Hall_CRW_2026_Rx.zip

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

- **Nothing**. I recalculated the treatment zones, acres, pounds and bag order from the source files and they agree. The planter files meet the standard. The loosely worded date in one map legend changes no decision.
- **Nothing** (counts). I recalculated the treated areas, safety strips and bag order from the source data, and they agree with the maps, table and planter files. The loosely worded legend date changes no decision about treating, ordering or placing traps.
- **Nothing**. I recalculated the trap figures, treatment zones, acres, pounds and bag order, and all agree with the maps, table and planter files. The loosely worded date in one map legend changes nothing anyone will do.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The whole-farm map legend says "Lodged Aug 28, 2025", as if the corn fell that day. August 28 is when the drone mapped the patches; they were already down by August 5. It should say "mapped Aug 28". *(wording)*

The verdict: The right four fields are treated, and the acres, pounds, seven-bag order and planter files match each other and the cooperative's standard. The only slip is a map legend that gives the drone flight date as the day the corn fell.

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
| What it does best | Applies every rule of the standard correctly, with acres and pounds that agree across the field sheets, the farmer's table and the planter files. | Zones, acres, pounds and bag order follow the standard exactly and agree across the field sheets, the farmer's table and the planter files. | Acres and pounds agree across the planter files, Walter's table and the cab sheets, and every field decision follows the standard. |
| What holds it back | The whole-farm maps are small, carry no trap numbers, and the legend gives the drone flight date as the lodging date. | The whole-farm map is slightly loose: small crowded trap labels, and a legend that gives the drone flight date as the lodging date. | The whole-farm page uses small maps without trap numbers, leaves space unused, and labels the drone survey date as the lodging date. |
| Why this grade | The treated zones, setbacks, bag order and planter files follow the cooperative's standard and agree with each other. The farmer gets plain reasons for every field, and the cab sheets are easy to read. Only a trivial legend slip was found. | It treats the right ground, leaves out the right fields with plain reasons, and the planter files match the paperwork. The cab sheets are clear, and the only confirmed slip is a harmless date label. | The right ground is treated, the bag order is correct, the planter files are built as specified, and each page suits its reader. The only confirmed slip is a harmless date label. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the treated zones from the raw trap counts and they match closely. Acres, pounds and the seven-bag order agree across the map sheets, table and planter files, and the setbacks near water are respected.
- **Nothing** (counts). I reworked the trap values, treated areas, safety distances, pounds and bag order from the original records, and they match. The maps, table and planter files agree with each other and follow the cooperative's standard.
- **Nothing**. I rebuilt the treatment zones from the raw counts and they matched closely. Acres, pounds, setbacks and the bag order agree across maps, table and planter files. Every untreated field has a correct written reason.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The maps, treatment table and planter files pick the right four fields, and their acres, pounds and seven-bag order match a fresh calculation from the trap counts. Setbacks and file format follow the standard, and nothing was found wrong.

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
| What it does best | Zones, acres, pounds and setbacks follow the standard exactly and agree across the cab sheets, Walter's table and the planter files. | Follows every step of the zoning standard correctly, and acres and pounds agree across the field sheets, farmer's table and planter files. | It follows the zoning standard exactly, and acres and pounds agree across the planter files, Walter's table and Eric's cab sheets. |
| What holds it back | The whole-farm page uses small maps without trap numbers and leaves blank space, so Pedro must work harder to match sites. | The whole-farm page uses small maps with tiny, crowded trap values and no trap numbers, though Pedro must place traps from it. | The whole-farm page uses small maps with tiny labels and no trap numbers, leaving blank space Pedro could have used for placing traps. |
| Why this grade | An independent recalculation closely matched the treated acres. The planter files have no real gaps or overlaps, the bag order is right, every untreated field has a plain reason, and the cab sheets are easy to read. | The right four fields are treated, every exclusion is explained, and the bag order is correct. Cab sheets are clear and the planter files meet the standard. Most professionals would slip somewhere in these steps. | The right four fields are treated, every untreated field has a plain reason, the bag order is correct and the planter files are ready to load. Most professionals would slip somewhere on these detailed rules. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Field eligibility for all eight fields, checked against the rotation, the hybrids and AS-14 section 1: H-01 to H-04 and H-08 are open, and H-05, H-06 and H-07 are excluded for the reasons stated. H-08 has no trap at 2.0 and no qualifying lodging. Correct.
- Trap values for all 54 trap sites recalculated as (WCR+NCR) / actual days out, taking the highest week and skipping lost traps: every value on the four field sheets and quoted in the table matches.
- Page 1 beetles per day at every trap in weeks 1, 3 and 5, and the narrative ranges: match the counts. Planting and silk dates match the crop plan. Field averages were only spot-checked.
- Root dig averages (1.35, 0.06, 0.80, 0.06, 0.03) and which lodged area each dig falls in: correct. The rootworm and wind labels are right.
- Rebuilt the IDW surface (power 2, 5 m cells, each field's own traps), the 30 ft lodging buffer and the setbacks in UTM 18N: I get 27.31, 15.18, 8.52 and 10.23 ac against 27.40, 15.19, 8.44 and 10.21 submitted. All are within the 2 percent smoothing limit, and the zone outlines overlay closely.
- Setbacks: treated ground is exactly 100 ft from well W-1 in H-01 and 100 ft from the stream in H-03. About 0.2 ac is removed in each, as stated.
- Shapefiles: WGS84, with the correct file names, column names, types and widths. Polygons are valid and cover each field to within 5 mm with no interior gaps or overlaps. ACRES matches the measured UTM area.
- Rate: 4.5 oz per 1,000 ft at 30 in rows is 4.90 lb/ac. Pounds of 134.3, 74.4, 41.4 and 50.0 total 300.1. Adding 5 percent gives 315.1 lb, which is 7 bags. Correct.
- Acres and pounds agree between the shapefiles, table, field sheets and message. Farm totals of 262.8 and 61.2 ac add up.
- Field sheets: all AS-14 section 9 items are present, target dates and weekdays are correct, and the scale bar measures 1 in = 250 ft. The pages are landscape letter, in the order asked, and readable.

Inspector 2:

- Recomputed every trap rate (WCR + NCR, divided by days out, lost weeks skipped) and each highest single week: all trap values on the four field sheets match.
- Checked all week 1, 3 and 5 values and the field averages on page 1 against the counts at high zoom: all match. The lost trap 03-6 is marked correctly.
- Averaged the root digs and tested their positions: 1.35 (H-01), 0.80 (H-03), 0.06 (H-02), 0.06 (H-07), 0.03 (H-08). The rootworm and wind calls are right.
- Checked eligibility for all eight fields against the rotation and 2026 hybrid traits: H-05, H-06, H-07 and H-08 are correctly excluded, with correct reasons.
- Rebuilt the IDW surfaces (power 2, 5 m cells, each field alone), lodging plus 30 ft, and setbacks. I got 27.3, 15.2, 8.5 and 10.2 ac against 27.4, 15.2, 8.4 and 10.2 submitted, within the 2 percent smoothing limit.
- Measured setbacks in UTM 18N: no treated ground lies inside 100 ft of the stream or wells. The 0.2 ac removed in H-01 and 0.2 ac in H-03 are confirmed.
- Opened the shapefiles: WGS84, correct columns and types, correct file names, valid geometry, no gaps or overlaps, full field coverage. The ACRES values match the measured areas.
- Checked rate and order: 4.5 oz per 1,000 ft in 30-inch rows is 4.90 lb/ac. The total is 300.1 lb, plus 5 percent is 315.1 lb, which makes 7 bags.
- Cross-checked acres and pounds between the sheets, table, shapefiles and message: they agree, and the totals add up.
- Checked planting dates and weekdays, silk dates, page size, page order, scale bars, the 1 inch = 250 ft scale and the AS-14 section 9 items: all correct.
- Looked at all six page images for unreadable, overlapping or missing parts: none that affect use.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Hydrogen (Google): nothing**. Zones, setbacks, planter files, field sheets, and product totals all match the standards and field data. Labeling the lodging legend with the drone flight date instead of saying mapped is a minor slip that affects no decisions.

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Trap values, treatment calls, zone areas, setbacks, acres, pounds, bag order and the four prescription shapefiles all check out against AS-14 and the source data, and the PDF contains every page asked for. It can be used as it stands.
- **Muse Ember (Meta): nothing**. Checks against AS-14, scouting, crop plan and GIS layers all agree: eligibility, trap values with actual exposure days, IDW zones, lodging buffers, 100-ft setbacks, field coverage and acres/pounds (61.2 ac, 300.1 lb, 7 bags) in PDF and shapefiles are consistent and usable as handed in.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Treated fields are H-01, H-02, H-03 and H-04. Not treated: H-05 (going to alfalfa in 2026, though traps reached 3.3), H-06 (alfalfa in 2025, so no eggs), H-07 (two-protein Bt rootworm hybrid, dig average 0.06, though one trap reached 2.6), H-08 (highest trap value 1.2, and its lodging is wind damage).
   - The work **agrees**
2. Trap value is the highest single week of (WCR+NCR)/days out, with exposures of 7, 7, 7, 8 and 6 days and four lost counts skipped. Examples: 01-6 = 4.29 (week 2), 02-3 = 4.38 (week 4), 03-1 = 3.62 (week 4), 04-7 = 3.50 (week 5), 04-4 = 3.33 (week 5).
   - The work **agrees**
3. Final treated acres by IDW power 2, 5 m cells, 2.0 threshold, after lodging, clean-up and setbacks: H-01 27.3 of 41.8; H-02 15.2 of 36.3; H-03 8.5 of 29.4; H-04 10.2 of 38.1; farm total about 61.2 acres. Allow about 2 percent per field for smoothing.
   - The work **agrees**
4. Rootworm lodging is LD-01 in H-01 (dig average 1.35) and LD-02 in H-03 (dig average 0.80). LD-03 in H-08 (0.03) and LD-04 in H-02 (0.06) are wind and do not change zones. LD-02 plus 30 ft adds about 2.4 acres on the creek side of H-03, as a piece separate from the trap zone, after the setback.
   - The work **agrees**
5. Setbacks of 100 ft cut about 0.2 acre from H-01 around well W-1 on its east edge and about 0.16 acre from H-03 along the stream. The stream setback also runs inside H-04 but does not reach its treated zone.
   - The work **agrees**
6. Rate: 4.5 oz per 1,000 ft x 17,424 ft of row per acre at 30 in = 78.4 oz = 4.90 lb/ac. Pounds: H-01 about 134, H-02 about 74, H-03 about 42, H-04 about 50; total about 300 lb.
   - The work **agrees**
7. Order: about 300 lb plus 5 percent = about 315 lb, which rounds up to 7 bags of 50 lb (350 lb).
   - The work **agrees**
8. Movement: beetles built up first in early-planted, early-silking H-01 and H-05 (field means 2.3 and 1.8 in week 2), then rose in H-02 and H-03 (peak week 4) and last along the east, lane side of H-04 (peak week 5, 2.8 to 3.5 at the three lane-side traps). The shift is west and southwest toward later-silking corn (H-01 silk July 17, H-04 silk August 13). H-04 was in hay until 2025, so its beetles came from outside.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
