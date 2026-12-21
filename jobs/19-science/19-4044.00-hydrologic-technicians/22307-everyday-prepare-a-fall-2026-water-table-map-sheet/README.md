# Prepare a fall 2026 water-table map sheet

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologic Technicians](../README.md) › everyday assignment for O\*NET task 22307

> **O\*NET task:** Write materials for research publications, such as maps, tables, and reports, to disseminate findings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a fall round of well and stream readings into a publication-ready water-table contour map sheet with explanatory text, plus the data-release tables behind it. |
|:---|:---|
| Employer (invented) | Ellicott Institution (museum and research organization), Washington, DC |
| To hand over | 17 x 11 inch map sheet (PDF) and data-release tables (Excel workbook) |
| Time a person needs from scratch | **17 hours** (three estimates: 16, 17, 18) |
| Left for a person after the AI | **35 minutes**, so 96.6% of a person's time is saved (three judges: nothing, nothing, 35 minutes; three more on the confirmed mistake: 30 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WR-2026-0418**  
> **Ellicott Institution Service Desk: Water Resources**  
> **Opened:** Wednesday, October 14, 2026  
> **Requested by:** Bernice Parker, Hydrologist (bparker@ellicottinstitution.org)  
> **Assigned to:** Dakota Williamson, Hydrologic Technician  
> **Needed by:** Friday, October 23, 2026  
> **Subject:** Fall 2026 water-table map sheet, Tidewater Data Series 58
>
> Hi Dakota,
>
> Billy and Kyle finished the fall round last week and their notes are lovely and clear, so we're ready for the map. In past years these levels went out as an appendix table. This year they get a proper sheet of their own, and I'm so glad it's you putting it together.
>
> Please make:
>
> 1. **The map sheet (PDF, 17 x 11).** Water-table altitude in the surficial aquifer at the Tidewater Research Station, October 2026, finished and ready for Donald Howell in Publications. It's Data Series 58, sheet 1, byline you and me. Use a 5-foot contour interval. Donald's guide covers what goes on the sheet.
> 2. **The data-release tables (one Excel workbook).** Table 1 for wells, Table 2 for the surface-water sites, set up as in the guide.
>
> In the text block, please include the range of water-table altitudes, which way the water is moving and where it goes, the average gradient from TRS-12A down to TRS-02, and how levels compare with last October. Give the median change for the wells we contoured. It was a dry year, and readers will want to see that connection. They are mostly visiting researchers and county planning staff.
>
> Attached:
>
> - Fall2026_WL_round_field.xlsx: readings as taken, not yet reduced
> - TRS_site_inventory.xlsx: coordinates, measuring points, last fall's levels
> - base_hydrography, base_culture and base_topo_10ft (.geojson, UTM 18N)
> - TDS_map_sheet_guide_rev4.pdf
> - TRS_site_description.docx: cleared wording you can borrow from
>
> Thank you so much. I know the contouring takes patience, and you have a good eye for it.
>
> Bernice

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Fall2026\_WL\_round\_field.xlsx](inputs/Fall2026_WL_round_field.xlsx) · Excel workbook, 11 KB
- [TDS\_map\_sheet\_guide\_rev4.pdf](inputs/TDS_map_sheet_guide_rev4.pdf) · PDF, 60 KB
- [TRS\_site\_description.docx](inputs/TRS_site_description.docx) · Word document, 37 KB
- [TRS\_site\_inventory.xlsx](inputs/TRS_site_inventory.xlsx) · Excel workbook, 14 KB
- [base\_culture.geojson](inputs/base_culture.geojson) · map data, 15 KB
- [base\_hydrography.geojson](inputs/base_hydrography.geojson) · map data, 24 KB
- [base\_topo\_10ft.geojson](inputs/base_topo_10ft.geojson) · map data, 35 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TDS58\_data\_release\_tables.xlsx](output/TDS58_data_release_tables.xlsx) · Excel workbook, 12 KB
- [TDS58\_sheet1\_water\_table\_Oct2026.pdf](output/TDS58_sheet1_water_table_Oct2026.pdf) · PDF, 152 KB

TDS58\_sheet1\_water\_table\_Oct2026.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TDS58_sheet1_water_table_Oct2026.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Bernice,
>
> The map sheet and the data-release tables for Data Series 58 are finished. The contours are our joint interpretation, so please look them over before the sheet goes to Donald.
>
> **What the map shows**
> - **Range:** water-table altitude in the contoured wells runs from 3.7 ft (TRS-01) to 56.3 ft (TRS-27).
> - **Flow:** groundwater moves generally west from the upland and discharges to Sedge Run, Hollins Branch, Tanyard Branch and Heron Cove.
> - **Gradient, TRS-12A to TRS-02:** the water table drops 50.1 ft in 1.53 miles, or 33 ft per mile (0.0062).
> - **Change since October 2025:** the median is −1.18 ft, with declines in 22 of 23 wells. TRS-27 and TRS-28 are contoured but new this year, so they have no change value.
> - **Dry year:** water year 2026 had 36.9 inches of rain, 19 percent below the long-term mean. The text block makes that connection.
>
> **Wells and sites handled differently**
> - **TRS-22** was pumping, so its 41.6 ft is plotted with a "P" but not contoured. It sits well below the contours around it, and the sheet says the drawdown is not shown.
> - **TRS-20** was dry, so it is plotted as &lt;42.4 ft. The contours put the water table there at about 41 ft.
> - **TRS-09** was obstructed and is plotted as NM. Nearby contours are partly dashed.
> - **TRS-12B** is plotted but not contoured, because TRS-12A is the shallower well in that cluster.
> - **TRS-14** was reduced with the new measuring point, set after the casing was cut in March.
>
> **Please check these contour choices**  
> I started from a computed surface fitted to the wells and stream stages, then checked it against every control point, the streams and the topography.
> 1. **Station Pond:** I treated the pond (35.4 ft) as part of the water table, so the 35-ft contour bends west around it. If you think the pond is perched, that bend should come out.
> 2. **Upper Sedge Run:** the channel was dry at SW-04, so the 50-ft contour crosses there without following the stream, and is dashed.
> 3. **Stream stage between sites:** I estimated this from our measurements and the topographic crossings.
>
> **For next fall**
> - TRS-09 needs jetting.
> - TRS-20 is too shallow to reach the water table in a dry year.
> - TRS-22 needs a pump-off time arranged with the nursery.
>
> I assumed 2026 as the publication year in the byline and citation.
>
> Dakota
>
> Files are in output/:
> - TDS58_sheet1_water_table_Oct2026.pdf
> - TDS58_data_release_tables.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 1 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The depths, altitudes and year-on-year changes match the field readings. The contour lines agree with the wells and streams, and the sheet, text and tables follow the publisher's guide. It can go to Publications as it is.
- **Nothing** (counts). I recalculated the well levels from the field notes and they match. The map lines agree with every measured point, the text covers everything asked for, and the sheet and tables follow the publisher's guide.
- **Nothing**. Recalculated well and stream levels match the field notes, the contour lines fit the measured points and bend properly at streams, and the text gives every figure requested. The sheet and tables follow the publication guide.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The map and tables are ready to publish. Every water level matches the field readings, the contours fit the wells, streams and dry well, and the text correctly explains flow, gradient and the dry-year decline. No mistakes were found.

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
| What it does best | Contours honor every usable well and stream reading, bend properly upstream at the creeks, and rest on correctly reduced field measurements. | Contours fit every control point, bend correctly at the streams, and leave out the pumping, dry, deeper and confined wells as the guide requires. | Contours fit every usable well and stream reading, bend correctly upstream at the streams, and rest on correctly reduced field readings. |
| What holds it back | The cluster labels at TRS-12 crowd the road and contour near the map's east edge, a small drafting blemish. | A few small drafting blemishes, such as tight contour kinks at the streams and pond and crowded labels at the TRS-12 cluster. | A few labels crowd lines or symbols, notably the TRS-12 cluster over the road and boundary, and some flow arrows touch contours. |
| Why this grade | The tape corrections and special cases I checked were handled correctly, the contours make hydrologic sense, and the text answers each question asked. The sheet and tables follow the publisher's guide closely and look ready to send. | The readings I checked were corrected properly, including a well whose measuring point changed. The map respects its measurements and streams, the text answers every question asked, and both files follow the publication guide closely enough to send on. | The map and tables avoid the traps in the field notes, such as tape corrections, a cut casing, and pumping and dry wells. They follow the publication guide closely, answer every question asked, and look ready to publish. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Recalculated well levels, changes and gradient match the field notes, and the lines fit the measurements. The faint bends on one small stream and two names touching lines are minor and would mislead nobody.
- **Nothing** (the middle answer). The well figures match the field readings, the lines fit the measured points, and the sheet carries what the guide requires. The odd bend at the pond follows a real measurement and was flagged; the label overlaps are minor.
- **35 minutes**. The well measurements, tables and main findings are right, and the map fits the readings. But this sheet is for publication, and its text contradicts the lines drawn near Station Pond, where a name also covers a line.
  - Redraw the 30-foot water-level line where it crosses upper Tanyard Branch, or add a sentence saying the lines around Station Pond are an exception to the upstream-bend rule. (25 minutes)
  - Move the 'Station Pond' and 'Tanyard Branch' names off the blue water-level lines so the lines print unbroken, then export the sheet again. (10 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Redraw the 30-foot line to bend upstream at Tanyard Branch, add a sentence explaining why the 35-foot line bends the other way around Station Pond, then re-export the sheet.
- **35 minutes** (counts). Recheck levels around Station Pond, redraw the 30-foot line to bend upstream, correct the 35-foot line or explain its pond exception in the text, then re-export the sheet.
- **40 minutes**. Redraw the 30-foot line to bend upstream at Tanyard Branch, recheck it against nearby readings, add a sentence explaining the 35-foot line's bend at Station Pond, and re-export the sheet.

### Confirmed mistakes

Mistakes that matter:

1. The sheet says water-level lines bend upstream at streams because groundwater feeds them. On upper Tanyard Branch the 30-foot line crosses almost straight and the 35-foot line bends downstream around Station Pond. The line should be redrawn or the exception stated. *(reasoning or advice)*

Slips that would do no harm:

1. Stream and pond names are printed over the water-level lines and blank out parts of them: 'Station Pond' breaks the 35-foot line and 'Tanyard Branch' breaks the 15-foot line. The names should be moved so the blue lines stay whole. *(layout or craft)*

The verdict: The water levels, changes, gradient and tables are all correct, and the sheet is nearly ready to publish. One fix is needed first: the lines on upper Tanyard Branch contradict the sheet's own explanation. Two place names also cover contour lines.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every field reading is correctly reduced, special wells are handled by the guide, and the contours fit nearly all wells and stream sites. | Every field reading is correctly reduced, and the special wells are plotted and tabulated as the publication guide requires. | Field readings are correctly reduced and every awkward well is handled as the guide requires, with contours that honor the measured levels. |
| What holds it back | Contours around Station Pond and upper Tanyard Branch do not show the upstream bend that the sheet's own text says occurs at streams. | Around Station Pond and upper Tanyard Branch the contours do not bend upstream, contradicting the sheet's own statement about streams. | On upper Tanyard Branch the contours do not bend upstream as the sheet's text says, and the sheet does not explain the exception. |
| Why this grade | The numbers check out, the map follows the publisher's guide closely, and the cover note flags the doubtful pond contour for review. One small area needs redrawing or a sentence changed, which is normal at co-author review. | The numbers, tables and map sheet are right and nearly ready to publish. One small area of contours conflicts with the text, but the covering note flags the pond for review and the fix is quick. | The map and tables are nearly ready to publish, the figures I checked hold up, and the note flags the debatable pond contour for review. One small stream area and two overprinted names need a quick fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reduced all 32 active wells from the field readings (second reading, tape corrections, MP heights including the new TRS-14 and the flush-mount TRS-06): every depth, altitude and change in Table 1 matches
- Reduced all 11 surface-water sites (tape-down and staff gage): every altitude and change in Table 2 matches
- Recomputed the summary figures: median change -1.18 ft, 22 of 23 wells declined, range 3.74 to 56.34 ft, 25 wells and 10 surface-water sites used for contours; all agree
- Recomputed the TRS-12A to TRS-02 gradient: 50.13 ft over 2,462 m (1.53 mi) = 33 ft/mi, 0.0062; agrees
- Checked rainfall: 36.9 in against a 45.3 in mean is 19 percent below; agrees
- Checked status codes P, R, D and O against the guide in both the tables and the map: handled as required, with sealed TRS-19 left out
- Checked permit numbers, coordinates, land-surface altitudes, well depths and screens against the inventory: all match
- Extracted the contour vectors from the PDF and interpolated at each control point: every contoured well and stream site falls in the correct 5-ft interval, to within the accuracy of the method
- Checked dry well TRS-20: the contours give about 41 ft, which is consistent with &lt;42.4 ft
- Checked contour crossings of the streams against measured stages and topographic crossings: consistent, and no water-table contour lies above land surface
- Checked plotted symbol positions: all fall on the inventory coordinates to within about 4 m
- Checked flow arrows: all point downgradient
- Measured the sheet: 17 x 11 in, 1:12,000 frame scale, correct bar scales, minimum type 6 pt, fonts embedded, vector line work, text block under 400 words
- Checked required sheet elements (series line, title, byline, explanation, datums, base credit, citation, grid ticks, north arrow): all present
- Checked the note that grid north is 1 degree west of true north: correct for this location in zone 18
- Checked the statements in message.md against the files: no false claim found

Inspector 2:

- Recomputed depth, altitude and change for all 32 active wells from the field readings, tape corrections and MP heights (including the new TRS-14 MP and the negative TRS-06 MP): every Table 1 value matches.
- Recomputed all 11 surface-water altitudes and changes: Table 2 matches.
- Checked coordinates, land-surface altitudes, well depths and permit numbers against the inventory for all wells: no differences. Sealed TRS-19 is correctly left out.
- Recomputed the summary figures: median change -1.18 ft (23 wells), 22 declines, range 3.7 to 56.3 ft, 50.13 ft over 1.530 mi = 32.8 ft/mi (0.0062), rain 19 percent below mean. All are right.
- Checked status-code handling for P, R, D, O and confined wells against guide section 4: correct in the tables and on the map.
- Extracted the contour vectors from the PDF and placed them in UTM. All 25 contoured wells and the surface-water sites fall on the correct side of, or within a few meters of, the right contour. TRS-20 interpolates to about 41 ft, below its 42.4 ft limit.
- Compared water-table contours with the 10-ft topography: no crossing puts the water table above land surface.
- Compared the 12 flow arrows with the contour gradient: all agree within about 2 degrees.
- Measured the contour bend at each stream crossing. Sedge Run and Hollins Branch bend upstream. Tanyard Branch does not at the 30-ft and 35-ft contours.
- Checked sheet specifications: 17 x 11 in, 1:12,000 extent, both scale bars, embedded fonts, 6-pt minimum type, text block under 400 words, citation pattern, credits and datums. All pass.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Water-level altitude = land surface + MP height - (second tape reading + tape correction; hold minus cut for steel tape). Examples: TRS-12A 45.21 ft below land surface, 55.47 ft altitude; TRS-14 33.11 and 29.90 (new MP 1.85 ft); TRS-06 34.51 and 18.11 (MP -0.36 ft); TRS-02 17.72 and 5.34. LIDAR wells to 0.1 ft: TRS-07 9.1, TRS-11 12.8, TRS-21 32.0, TRS-24 44.8, TRS-26 45.1.
   - The work **agrees**
2. 25 of the 32 active wells are used for contours. Not used: TRS-12B (deeper in cluster, 54.89), TRS-12C and TRS-29 (Piney Point-Nanjemoy, -11.40 and -14.70), TRS-30 (Aquia, R, -71.90), TRS-22 (P, 41.62), TRS-20 (D, &lt;42.36), TRS-09 (O, no measurement). Sealed TRS-19 is left out.
   - The work **agrees**
3. Surface-water altitudes: SW-01 3.37, SW-02 14.60, SW-03 29.83, SW-04 dry, SW-05 4.32, SW-06 15.16, SW-07 26.18, SW-08 38.14, SW-09 20.57, SW-10 35.36, SW-11 0.62 ft (RP minus tape-down, or gage zero plus reading).
   - The work **agrees**
4. Water-table altitude in contoured wells ranges from 3.74 ft (TRS-01, near Heron Cove) to 56.34 ft (TRS-27, eastern upland), so 5-ft contours run from 5 to 55 ft (11 contours).
   - The work **agrees**
5. Flow is from the eastern upland generally west to Heron Cove, and toward Sedge Run, Hollins Branch and Tanyard Branch. Contours bend upstream (V) where they cross the perennial reaches, which are gaining; the water table is below the dry headwater channel at SW-04.
   - The work **agrees**
6. Average gradient TRS-12A to TRS-02: 50.13 ft over 8,077 ft (2,462 m) = about 33 ft per mile (0.0062).
   - The work **agrees**
7. Median change from October 2025 in contoured wells is -1.18 ft (23 wells; TRS-27 and TRS-28 have no 2025 value). Range -2.19 ft (TRS-24) to +0.06 ft (TRS-02), largest declines on the upland, little change near the cove.
   - The work **agrees**
8. Declines agree with water year 2026 rain of 36.9 in. against a 45.3 in. mean: 8.4 in. or about 19 percent below.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
