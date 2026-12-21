# Prepare farm auction tract and soils maps

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21715

> **O\*NET task:** Produce data layers, maps, tables, or reports, using spatial analysis procedures or Geographic Information Systems (GIS) technology, equipment, or systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Make the tract map, soils maps, acreage tables and GIS soils layer for the sale brochure of a three-tract farm going to auction. |
|:---|:---|
| Employer (invented) | Elkhorn Valley Farm & Land Company, Omaha, NE |
| To hand over | Four-sheet map PDF, Excel tables workbook and GeoPackage soils layer |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bernice McCoy <bmccoy@elkhornvalleyfarmland.com>  
> **To:** Emma Yazzie <eyazzie@elkhornvalleyfarmland.com>  
> **Cc:** Hector Lane; Crystal Richards  
> **Date:** Monday, April 20, 2026, 8:17 AM  
> **Subject:** Brochure maps for the Fuller sale, 26-041
>
> Good morning Emma,
>
> I hope you got out to enjoy that sunshine over the weekend! Thank you again for the Harms maps. The family told Hector how much they liked them.
>
> Next up is the Nancy Fuller Trust farm, three tracts northwest of Craig in Burt County, selling June 11. Could you put together our usual brochure map package? We need:
>
> 1. **Maps (PDF):** one file with four sheets, the tract map first and then a soils map with its table for each tract
> 2. **Tables (Excel):** the acreage summary and the soils table for each tract, so Crystal can set them in the layout and Hector can quote from them
> 3. **Soils layer (GeoPackage):** for the sale library
>
> I've packed the data into Fuller_26-041.gpkg: Mason Lawrence's tract lines and the farmstead he surveyed out, the FSA fields, the Burt County soils, and roads, streams and section lines. The layers came from different places, so they aren't all in the same coordinate system. The soil names, capability classes and NCCPI are in NE021_mapunits.csv. Hector's listing sheet has the legals, surveyed acres and sale details.
>
> Please follow the brochure map standard for acres, rounding, sheet contents and file names. It's attached along with the logo. Date the maps April 22, 2026.
>
> Crystal sends the brochure to the printer Friday, so it would be wonderful to have everything by noon Wednesday. The map sheets go in just as you send them, so they should be ready to print.
>
> Thanks so much, Emma. I always know these are in good hands with you.
>
> Bernice
>
> Bernice McCoy  
> GIS and Mapping Manager  
> Elkhorn Valley Farm & Land Company, Omaha
>
> Attachments: Fuller_26-041.gpkg, NE021_mapunits.csv, Listing_Sheet_26-041.docx, Brochure_Map_Standard.pdf, EVFL_logo.png

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Brochure\_Map\_Standard.pdf](inputs/Brochure_Map_Standard.pdf) · PDF, 152 KB
- [EVFL\_logo.png](inputs/EVFL_logo.png) · picture, 90 KB
- [Fuller\_26-041.gpkg](inputs/Fuller_26-041.gpkg) · map data, 124 KB
- [Listing\_Sheet\_26-041.docx](inputs/Listing_Sheet_26-041.docx) · Word document, 125 KB
- [NE021\_mapunits.csv](inputs/NE021_mapunits.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Fuller\_26-041\_maps.pdf](output/Fuller_26-041_maps.pdf) · PDF, 587 KB
- [Fuller\_26-041\_soils.gpkg](output/Fuller_26-041_soils.gpkg) · map data, 76 KB
- [Fuller\_26-041\_tables.xlsx](output/Fuller_26-041_tables.xlsx) · Excel workbook, 11 KB

Fuller\_26-041\_maps.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Fuller_26-041_maps.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Fuller_26-041_maps.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="Fuller_26-041_maps.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="Fuller_26-041_maps.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> Good morning Bernice,
>
> The Fuller package is ready: the four map sheets, the tables workbook and the soils layer. There's one question for Hector below, ideally before Friday.
>
> | | Surveyed acres | Cropland acres | of which CRP | Non-cropland acres | Avg. NCCPI |
> |---|---|---|---|---|---|
> | Tract 1 | 160.30 | 149.4 | 10.8 | 10.9 | 71.8 |
> | Tract 2 | 80.18 | 73.4 | 6.5 | 6.8 | 71.2 |
> | Tract 3 | 74.07 | 61.6 | 0.0 | 12.5 | 68.2 |
> | **Whole farm** | **314.55** | **284.4** | **17.2** | **30.1** | **70.9** |
>
> **For Hector**
> - **Should the field-line wording cover Tract 1 too?** The listing sheet says Field 3 crosses the line between Tracts 2 and 3. The FSA lines also put about 12.6 acres of it in Tract 1, with 64.3 in Tract 2 and 11.4 in Tract 3. About 2.7 acres of Field 2 falls in Tract 2. Buyers of Tracts 1 and 2 will have a field line to set as well, so page 2 may need a change. The maps already show this correctly.
> - **Our cropland is lower than FSA's.** FSA lists 286.12 acres and we show 284.4. About 1.2 acres of the difference is the strip of Field 4 inside the farmstead survey line. The rest is FSA edges just outside the tract lines and the State Plane measurement.
>
> **For Crystal**
> - Place the sheets at 100%, or the written scales won't hold. They are 1 inch = 600 feet on the tract map and 1 inch = 500 feet on the soils maps.
> - The PDF is in RGB color, so check whether the printer wants CMYK.
> - The workbook cells hold unrounded figures formatted to show as printed. Some columns miss their totals by 0.1 or 0.2, which the standard says to leave.
>
> **For you**
> - Soil 7867 covers only 0.02 acre of Tract 2, so it is left off that table and the map labels. It is still in the total, the average and the GIS layer.
> - A few soil slivers were too small for a symbol and are identified by color only.
> - I turned the maps so true north is straight up.
> - I checked the GeoPackage's structure, shapes and acres, but I haven't opened it in GIS software.
>
> Files are in output/:
> - Fuller_26-041_maps.pdf
> - Fuller_26-041_tables.xlsx
> - Fuller_26-041_soils.gpkg

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All three files are complete and the figures agree across them. One unlabeled soil patch is still identified by the color key, and a tiny stray line misleads nobody. Neither would change what a buyer, agent or printer does.
- **Nothing** (counts). All four map sheets, the tables and the soils layer are complete, consistent and follow the company standard. One missing soil label and a tiny stray line mislead nobody, because the color key identifies the soil and acres are unaffected.
- **Nothing**. All three files are complete, the acreages agree with each other, and the maps are clean enough to print. One unlabeled soil patch is still identified by its color, and a tiny stray line misleads nobody.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the Tract 3 soils map, the yellow soil area of about 3 acres in the northeast corner has no symbol. The company standard calls for one wherever it fits, so it should read 6628. The color key still identifies it. *(missing)*
2. On the Tract 3 soils map, a short stray line hangs below the 6813 soil area into the gray pasture beside County Road 19 and bounds nothing. It should have been cleaned off before print; the acres are unaffected. *(layout or craft)*

The verdict: The maps, tables and soils layer follow the company standard, and every acreage and soil rating checks out against the source data. Only two small drafting slips remain, both on the Tract 3 soils map: one unlabeled soil area and one stray line.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every acreage and soil figure follows the company standard and agrees across the maps, the workbook and the soils layer. | Every acre and soil rating follows the company standard, and the maps, workbook and data layer all agree with one another. | Every cropland, CRP and soil acreage matches an independent remeasurement, and the maps, tables and data layer all agree with each other. |
| What holds it back | The Tract 3 soils map has one sizeable soil area without its symbol and a short stray line beside County Road 19. | The Tract 3 soils map goes to print with one sizeable soil area unlabeled and a short stray line beside County Road 19. | The Tract 3 soils map leaves one sizeable yellow soil area unlabeled and has a small stray line beside County Road 19. |
| Why this grade | All three files are complete, correct and ready to use. It handled the mixed coordinate systems, the excluded farmstead and the rounding rules properly. Only two tiny drawing slips remain on one map, and neither would mislead a buyer. | All three files are complete, correct and ready to use. The tricky parts, such as mixed coordinate systems, the farmstead cut-out and rounding, were handled properly. Only two small drawing slips on one map remain. | All three files follow the company standard and the acreages are right, including the tricky farmstead cutout and split fields. The sheets look clean and printable. Only two small drawing slips on one map remain. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The maps, tables and data layer follow the company standard and are ready to print. One soil patch on the Tract 3 map lacks its number, but its color matches the table beside it, so no buyer is misled.
- **Nothing** (counts). I re-measured the cropland and soil acres and they match. The sheets are complete and print-ready. One yellow soil block lacks its number, but its color, the table and neighboring labels identify it, so no buyer is misled.
- **Nothing**. The maps, tables and soils layer agree with each other and follow the company standard. One yellow soil area on the Tract 3 map lacks its number, but the color key beside it identifies it and no figure is affected.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the Tract 3 soils map, the 3-acre yellow block between the farmstead and County Road 19 has no soil symbol. It should read 6628, and the message says only slivers went unlabeled. The color key still identifies it. *(layout or craft)*

The verdict: The maps, tables and soils layer are accurate and agree with each other, and every acreage and soil rating checks out against the source data. The only fault is one good-sized soil area on the Tract 3 map left without its symbol.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Acres, soils and averages follow the company standard exactly and agree across the maps, the workbook and the GIS layer. | Acreages follow the house standard exactly and agree across maps, workbook and GIS layer, with a useful field-line catch for the listing agent. | Acres, soil tables and averages follow the house standard exactly and agree across the maps, workbook and GIS layer. |
| What holds it back | One three-acre soil block on the Tract 3 map has no symbol, and the message says only slivers were left unlabeled. | One 3-acre soil area on the Tract 3 map lacks its symbol, and the message wrongly says only slivers went unlabeled. | A clearly visible 3-acre soil area on the Tract 3 map has no symbol, and the message says only slivers were unlabeled. |
| Why this grade | All three files are complete, correct and ready to print. The message also catches that a field crosses into Tract 1, which the listing sheet missed. The only slip is one missing map label, which the color key covers. | All three files are complete, correct and close to print-ready. The message flags a real gap in the listing sheet and explains the cropland difference. The only slip is one missing map label, which the color key covers. | All three files are right, consistent and nearly ready to print. The message also catches a field-line problem in the listing sheet and explains the gap with government acres. One missing map label is a small, easily fixed slip. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reprojected the FSA fields (26914) and soils (4326) to EPSG 26852, clipped them to the tracts and recalculated. Cropland is 149.43 / 73.42 / 61.58 ac and CRP is 10.78 / 6.46 / 0 ac; all match the maps, workbook and message.
- Recalculated acres, percentages and weighted NCCPI for every soil in each tract (71.82, 71.21, 68.22; whole farm 70.88). All match the sheets and workbook.
- Checked soil names, classes and NCCPI against NE021\_mapunits.csv. All are correct, and rows run largest acreage first.
- Checked surveyed acres, legals, auction date, time and place, sale name and map date against the listing sheet and brief. All are correct.
- Read the GeoPackage: EPSG 26852, required fields and types, 29 tract/soil/CRP records, valid shapes. ACRES matches the measured geometry and the integrity check passes.
- Traced the workbook formulas and number formats. Links, sums and the weighted average are right, and figures display to the required rounding.
- Measured the PDF: letter landscape, half-inch margins, fonts embedded, vector linework. The scale bars and tract widths agree with 1 inch = 600 feet and 1 inch = 500 feet.
- Viewed all four sheets at high zoom. All required sheet elements are present and soil colors are consistent across sheets. One sizeable soil block on Sheet 4 has no symbol.
- Checked the message's field-split figures: Field 3 is 12.6 / 64.3 / 11.4 ac, Field 2 has 2.7 ac in Tract 2, and the Field 4 strip is 1.2 ac. All are correct.
- Confirmed that soil 7867 in Tract 2 is 0.022 ac. Leaving it off the printed table and labels while keeping it in the total and the layer follows the standard.

Inspector 2:

- Reprojected FSA fields (EPSG 26914) and soils (EPSG 4326) to EPSG 26852, clipped them to the tracts and measured: cropland 149.43 / 73.42 / 61.58 acres and CRP 10.78 / 6.46 / 0. All match the submission.
- Recomputed every soil's acres, percent, class and NCCPI, and the averages 71.8 / 71.2 / 68.2 / 70.9: all match on the map sheets and in the workbook.
- Checked workbook formulas, number formats, sort order and the omission of soil 7867 (0.02 acre) from the Tract 2 table: correct under the standard.
- Checked the GeoPackage: 29 records, valid multipolygons, EPSG 26852, required fields present, and ACRES and attributes agree with my overlay. No errors.
- Checked message figures (Field 3 split 12.6 / 64.3 / 11.4, Field 2 2.7 acres in Tract 2, Field 4 strip 1.2 acres, FSA 286.12): all correct.
- Measured the PDF: letter landscape, half-inch margins, 1 in = 600 ft and 1 in = 500 ft hold, scale bars are right, and the rotation to true north (2.38 degrees) is right.
- Checked legals, surveyed acres, auction date, map date, source note, logo, sheet numbers and file names against the listing sheet and standard: correct.
- Compared symbol labels on the soils maps with the size of each soil area: one large area on sheet 4 has no symbol.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tract 1: 160.30 surveyed, 149.4 cropland, of which 10.8 CRP, 10.9 non-cropland acres. Cropland is FSA class 2 fields clipped to the tract and measured in EPSG 26852; non-cropland is surveyed less cropland.
   - The work **agrees**
2. Tract 2: 80.18 surveyed, 73.4 cropland, of which 6.5 CRP, 6.8 non-cropland acres, by the same method.
   - The work **agrees**
3. Tract 3: 74.07 surveyed, 61.6 cropland, no CRP, 12.5 non-cropland acres, by the same method.
   - The work **agrees**
4. Whole farm: 314.55 surveyed, 284.4 cropland, of which 17.2 CRP, 30.1 non-cropland acres. Cropland is about 1.7 acres under FSA's 286.12, mostly because the farmstead exception takes a strip of Field 4.
   - The work **agrees**
5. Acre-weighted NCCPI on cropland: Tract 1 71.8, Tract 2 71.2, Tract 3 68.2, whole farm 70.9 (nccpi3all x 100, unrounded acres).
   - The work **agrees**
6. Tract 1 soils in acres: 6811 29.6, 7234 24.8, 6778 23.0, 6767 21.0, 6813 18.0, 6628 15.1, 7050 13.5, 6603 4.2, 7867 0.4.
   - The work **agrees**
7. Tract 2 soils in acres: 6813 25.3, 6778 11.3, 7234 10.0, 7050 9.7, 6767 8.6, 6603 5.6, 6811 2.5, 6628 0.4. Unit 7867 is 0.02 acre, so it is left off the printed table but kept in the total and the layer.
   - The work **agrees**
8. Tract 3 soils in acres: 6811 19.6, 6628 13.6, 6813 11.8, 6778 8.5, 6767 7.5, 6603 0.5, 7234 0.1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
