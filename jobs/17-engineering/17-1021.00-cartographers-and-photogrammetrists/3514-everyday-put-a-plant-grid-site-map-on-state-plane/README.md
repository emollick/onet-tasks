# Put a plant-grid site map on State Plane

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Cartographers and Photogrammetrists](../README.md) › everyday assignment for O\*NET task 3514

> **O\*NET task:** Identify, scale, and orient geodetic points, elevations, and other planimetric or topographic features, applying standard mathematical formulas.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Convert an old foundry's base map, wells, borings and test pits from a local plant grid to Indiana State Plane and NAVD88, then map and tabulate them. |
|:---|:---|
| Employer (invented) | Wayne Trace Environmental, Inc., Fort Wayne, IN |
| To hand over | State Plane DXF base map, 11x17 PDF figure, and Excel coordinate table with tie sheet |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 12) |
| Left for a person after the AI | **10 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rachel Reed, Wayne Trace Environmental  
> **To:** Logan Hunt  
> **Date:** Tuesday, August 18, 2026, 8:12 AM  
> **Subject:** FW: Dunmire site: well and boring coordinates
>
> Logan,
>
> Please put the Dunmire site on State Plane. The base map and the old well and boring locations are in the plant's own grid and datum. Edward Davis tied the plant monuments and bench marks to State Plane and NAVD88 this month.
>
> I need three files by end of day Thursday:
>
> 1. The base map in State Plane, with all wells, borings and test pits on it (DXF).
> 2. Figure 2, "Well and Boring Locations", 11x17 (PDF). It goes in the supplemental investigation report.
> 3. The coordinate table for every location on Russell's log, with the tie calculations on a second sheet (XLSX).
>
> - Everything is attached, including our mapping standard and sheet. Follow the standard.
> - Delia's base map is in inches. The plant grid is in feet.
> - The monument and bench mark values are in the tables on P-101.
> - Where Edward shot a well or boring directly, use his position and elevations instead of the log.
> - Title block: Project 26-041, Former Dunmire Casting Plant No. 1, 1720 Dunmire Street, Fort Wayne. Client is Edgerton Street Partners LLC. I will check it, so put RR.
>
> Deepa only gets the DXF and the table. I will send them on.
>
> Rachel
>
> ---
>
> **From:** Angela Hussain, Edgerton Street Partners <ahussain@edgertonstreetpartners.com>  
> **To:** Rachel Reed <rreed@waynetrace-env.com>  
> **Cc:** Deepa Howard <dhoward@cedarlinecivil.com>  
> **Date:** Monday, August 17, 2026, 4:40 PM  
> **Subject:** Dunmire site: well and boring coordinates
>
> Rachel,
>
> Deepa is starting the grading plan at Cedarline Civil. Her drawing is in Indiana State Plane East, US survey feet, NAVD88. She needs your site map and every well, boring and test pit in that system so she can drop them in and keep the wells out of the cut areas. Could we have them by Friday?
>
> Thank you,  
> Angela

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DC\_26-118\_points.csv](inputs/DC_26-118_points.csv) · CSV table, 1 KB
- [DC\_26-118\_survey\_report.pdf](inputs/DC_26-118_survey_report.pdf) · PDF, 7 KB
- [Dunmire\_base\_plant-grid.dxf](inputs/Dunmire_base_plant-grid.dxf) · CAD drawing (DXF), 59 KB
- [Dunmire\_location\_log.xlsx](inputs/Dunmire_location_log.xlsx) · Excel workbook, 10 KB
- [P-101\_RevC\_plot\_plan\_scan.pdf](inputs/P-101_RevC_plot_plan_scan.pdf) · PDF, 455 KB
- [WTE\_11x17\_sheet.dxf](inputs/WTE_11x17_sheet.dxf) · CAD drawing (DXF), 31 KB
- [WTE\_mapping\_standard.docx](inputs/WTE_mapping_standard.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-041\_base\_SPC.dxf](output/26-041_base_SPC.dxf) · CAD drawing (DXF), 94 KB
- [26-041\_coordinates.xlsx](output/26-041_coordinates.xlsx) · Excel workbook, 31 KB
- [26-041\_Fig2.pdf](output/26-041_Fig2.pdf) · PDF, 50 KB

26-041\_base\_SPC.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-041_base_SPC.dxf, page 1" width="420"></a>

26-041\_Fig2.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-041_Fig2.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Rachel,
>
> The State Plane base map, Figure 2 and the coordinate table are ready. All 45 locations on Russell's log are in both the table and the DXF. The tie fits well, and Edward's check points agree with it.
>
> **Plant grid to State Plane**
> - **PM-4 is dropped.** With all six monuments in the fit it was off by 0.33 ft, over our 0.10 ft limit. Edward found the post leaning and the concrete cracked.
> - **Final fit:** it uses PM-1, 2, 3, 5 and 6, and the largest residual is 0.02 ft. The scale is 0.999934, and plant north is 31.29° west of grid north.
> - **Check points:** MW-3, MW-7, MW-10 and the two building corners miss by 0.06 ft or less. The limit is 0.20 ft.
>
> **Elevations**
> - **1994 elevations:** plant datum plus 660.12 ft gives NAVD88. The three bench marks agree within 0.02 ft.
> - **2003 elevations:** the log calls these NGVD29, but the driller got them from the plant bench marks using note 3 on P-101. I reversed that step and applied the same bench mark shift, which lowers them by 0.50 ft. MW-10 then matches Edward's elevations within 0.01 ft.
>
> **Figure 2** is at 1 inch = 100 ft. The site and street frontage are about 980 x 877 ft, and the map window at 1 inch = 60 ft covers only 768 x 612 ft.
>
> **When you send the files to Deepa**
> - **Units:** she should insert the DXF at 0,0 at scale 1. If her software converts between international and US survey feet, the map moves about 4 ft. MW-1 should land at N 2117054.32, E 487291.76. A note in the drawing says this.
> - **PM-4:** she should not use it for control. It is drawn at its plant grid position, and the actual monument is 0.42 ft away.
> - **Plant grid layer:** it is in the DXF but turned off.
> - **Input sheets:** the workbook has two extra sheets that feed the formulas. The log sheet is marked not for design because it still has the old plant coordinates.
>
> **Please check**
> - **Title block:** I put LH for drawn, RR for checked, and August 2026 for the date. Change the date if you want a specific day.
> - **Base map labels:** I set the building and feature names level and moved some so they read clearly. The line work is only moved to State Plane, and the figure shows the fence dash-dot, as on P-101.
> - **DXF in CAD:** I checked the file with DXF software but did not have AutoCAD or Civil 3D. Please open it once in CAD before it goes out.
>
> Files are in output/:
> - 26-041_base_SPC.dxf
> - 26-041_Fig2.pdf
> - 26-041_coordinates.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | 5 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Positions and heights agree with the surveyor's checks, all locations are present, and the three files match. The map's unit label is imprecise, but a clear note on it warns of this and gives a check point.
- **Nothing** (the middle answer). Positions, elevations and base map match the survey and the old records, and the figure follows the company standard. The one flaw, a units setting in the CAD file, is covered by a clear warning and check point.
- **Nothing**. Every location, elevation and map line checks out against the survey and old records. The figure follows the standard. The CAD unit setting is imperfect, but a note on the map warns the engineer and gives a check coordinate.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Change the CAD map's units setting from feet to US survey feet without rescaling anything, save it, then test-insert it into a survey-feet drawing and check well MW-1's coordinates.
- **5 minutes** (counts). Change the CAD map's unit setting from feet to US survey feet without rescaling anything, save it, and test-insert it into a survey-feet drawing to confirm nothing moves.
- **6 minutes**. Change the CAD map's unit setting, and its symbols' settings, from feet to US survey feet without rescaling, then re-save and test-insert it to confirm MW-1 stays put.

**Confirmed mistakes**

Mistakes that matter:

1. The CAD map's unit setting says ordinary feet, but its coordinates are US survey feet. Inserted into a drawing set to survey feet, it could shift about 4 ft automatically. A note on the map warns of this, but the setting should match. *(does not work)*

The verdict: The coordinates, elevations, tie calculations and figure are correct and consistent, with all 45 locations in place. The one fault is the CAD file's unit setting, which could shift the map about 4 ft on insertion, though a note on the drawing warns of it.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It converts every location correctly, dropping the disturbed monument and undoing the 2003 elevation conversion, with live calculations and independent checks shown. | It drops the damaged monument, untangles the two old elevation systems, and proves the result against five surveyed check points within 0.06 ft. | Every location is moved correctly to State Plane and NAVD88, with the disturbed monument dropped and the tie shown in live formulas with checks. |
| What holds it back | The CAD file's unit setting says ordinary feet, not survey feet, so an automatic conversion on insert could shift the map about 4 ft. | The CAD file's unit setting says ordinary feet, so automatic scaling in a survey-feet drawing could shift the map about 4 ft. | The CAD file's unit setting is ordinary feet, not US survey feet, so it could shift about 4 ft when inserted in Deepa's drawing. |
| Why this grade | All 45 locations are right and match between table and CAD map, and the old-grid traps were caught and explained. The figure follows the standard. The one real flaw, a unit setting, is warned about on the map. | All 45 locations are in the right place and match between map and table, and the traps in the old records were caught. One CAD unit setting is wrong, but a note on the map warns about it. | It avoids the traps in the old records: a damaged monument, two old height systems and uneven column spacing. Map, figure and table agree. The wrong unit setting is a real risk, but a note on the map warns of it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 45 locations are correctly converted, and the survey checks agree. The map, figure and table follow the standard. The file's foot setting is imprecise, but the drawing warns about it and gives a check coordinate.
- **Nothing** (the middle answer). All 45 locations and the base map land correctly and agree with the surveyor's checks. The drawing's generic "feet" setting is common, and both the drawing and message warn about conversion and give a check coordinate.
- **Nothing**. All 45 locations are correctly converted and match across the files, and the survey check points agree. The drawing's units label is slightly off, but the drawing and message both warn about it and give a check coordinate.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Change the CAD file's units setting from feet to US survey feet, save without rescaling, confirm well MW-1's coordinates are unchanged, and update the drawing note and cover message.
- **10 minutes** (counts). Change the CAD file's units setting from international feet to US survey feet, adjust the drawing note to match, then re-save and test that MW-1 lands correctly.
- **10 minutes**. Change the CAD file's units setting to US survey feet without rescaling anything, re-save, confirm well MW-1 still lands on its stated coordinates, and adjust the units note to match.

### Confirmed mistakes

Mistakes that matter:

1. The CAD file's units setting says plain (international) feet, but its coordinates are US survey feet. Automatic unit scaling could shift the map about 4 ft in the engineer's drawing. The notes warn about conversion but never say the file's own setting is wrong. *(does not work)*

The verdict: The coordinates, elevations, tie calculations and figure are accurate and follow the standard, with all 45 locations placed correctly. The one fault is the CAD file's units setting, which says plain feet instead of US survey feet and could shift the map about 4 ft.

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
| What it does best | It drops the disturbed monument, corrects the mislabeled 2003 elevations, and proves both against the surveyor's independent check points with live formulas. | It drops the damaged monument, correctly undoes the driller's 2003 elevation conversion, and proves the result against the surveyor's independent check points. | It drops the damaged monument, corrects the mislabelled 2003 elevations, and proves the result against the surveyor's independent check points. |
| What holds it back | The CAD file's unit setting says international feet, so automatic scaling could shift the map about 4 ft, and the notes never say so outright. | The CAD file's units setting says international feet, so automatic scaling could shift the map about 4 ft, and the notes never say so. | The CAD file's units setting says international feet, so automatic scaling could shift the map about 4 ft, and the notes never say so. |
| Why this grade | All 45 locations are in the table and match the CAD file, and the hidden traps in the old data were caught. The wrong unit tag is a real risk, but a note and a test coordinate guard against it. | All 45 locations are correctly placed and match between table and drawing, and the hidden elevation and monument traps were caught. The wrong units tag is a common slip, and the insertion warning and check coordinate soften it. | All 45 locations are placed correctly, and the traps in the old records were caught and explained. The wrong units setting is a real slip, but clear insertion instructions and a check coordinate limit the risk. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the four-parameter least-squares fit on PM-1, 2, 3, 5 and 6: scale 0.999934, rotation 31.2866°, largest residual 0.022 ft. All match the Tie sheet, the figure note and the message.
- Checked the six-monument fit: PM-4 is off by 0.331 ft, over the 0.10 ft limit and the largest of the six, so dropping it follows the standard.
- Recalculated the vertical shift: bench mark differences are 660.13, 660.11 and 660.12, mean 660.12. The 2003 elevation shift of -0.50 ft follows from P-101 note 3 and checks against MW-10.
- Recalculated all 45 table rows (northing, easting, ground, TOC, screen top and bottom, depth, year) from the log, the P-101 column lines and the survey CSV. No differences beyond rounding.
- Parsed the six foundry column ties (SB-15 to SB-20), including the 25 ft bays from line 13 to 16. All correct.
- Checked the surveyor's check points: misses are 0.037 to 0.058 ft, as stated, and were kept out of the fit.
- Traced the workbook formulas on the Coordinates and Tie sheets: they are live, refer to the right cells and have no errors.
- Transformed every base map line, arc, circle and block insert from plant inches to State Plane and compared with the DXF: all match, and the base layer names are kept.
- Checked the DXF location blocks: 45 symbols, one per location, each with its ID, on the sheet's layers, at scale 100 and at the table coordinate. The PLANT-GRID layer is off. The file audit shows no errors.
- Checked the DXF units: the header is set to feet, and both the drawing note and the message warn about the international / US survey foot conversion. The stated shift of about 4 ft is right.
- Checked the figure scale: the fence, road and storm lines span about 980 x 877 ft, and the map window at 1 inch = 60 ft covers 768 x 612 ft, so 1 inch = 100 ft is the correct choice. Page size, bar scale, ticks and plant north angle measure correctly.
- Viewed the figure at high zoom: location labels are readable and clear of symbols and each other, TOC values match the table, MW-5 has its ID only, and the smallest text is about 0.062 inch.
- Checked the title block, legend and notes against the brief and the standard: complete and correct.

Inspector 2:

- Refitted the plant grid with my own least squares code. With all six monuments PM-4 misses by 0.331 ft. With PM-4 dropped the scale is 0.999934, the rotation is 31.2866° and the largest residual is 0.022 ft. The workbook, figure and message all match.
- Recalculated all 45 locations, including SB-15 to SB-20 from the column ties with the 20 ft and 25 ft bays. Every northing and easting matches to the rounding shown.
- Recalculated ground, TOC and screen elevations. The bench mark shift is 660.12 ft, and the 2003 elevations drop by 0.50 ft through P-101 note 3. All match, and the surveyed values are used where Davis shot the well or boring.
- Checked the five check points. The misses are 0.037 to 0.058 ft, as stated and inside the 0.20 ft limit.
- Traced the workbook formulas. They are live and point to the right rows, and the input sheets match the log and the point file.
- Compared every base map line, arc and circle in the DXF with the inch-unit original after the transform. All are within about 0.01 ft, and the layer names are kept.
- Checked the DXF blocks. There are 45, one per location, at the table coordinates, at scale 100, on the right layers, with IDs filled in. The PLANT-GRID layer is off.
- Read the DXF header. The units code is 2 (feet), not 21 (US survey feet).
- Measured Figure 2. It is 11x17, true 1 inch = 100 ft, with ticks every 200 ft and the plant north arrow at the right angle. The smallest text is about 0.063 inch. The 1 inch = 60 ft scale does not fit the site.
- Read Figure 2 at high zoom. All IDs and TOC values match the table, no labels cover symbols or each other, and the legend, notes and title block are complete.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PM-4 is dropped from the fit. With all six monuments its residual is 0.33 ft against the 0.10 ft limit, and the survey report says the post is leaning. Against the final five-point fit it misses by 0.42 ft.
   - The work **agrees**
2. The final four-parameter fit on PM-1, 2, 3, 5 and 6 gives scale 0.999934 and rotation 31.2866 degrees counterclockwise (31 deg 17 min 12 sec), so plant north is at grid azimuth 328.713 degrees (N 31 deg 17 min W). All five residuals are 0.022 ft or less. Plant N 1000, E 1000 falls at about N 2,116,980.64, E 487,412.35. For the DXF, which is in inches, the scale is 0.999934/12 = 0.0833278.
   - The work **agrees**
3. The vertical shift is NAVD88 = plant datum + 660.12 ft, the mean of 660.13, 660.11 and 660.12 at PBM-A, B and C. The 2003 elevations are NGVD29, where plant 100.00 = 760.62, so their shift is 660.12 - 660.62 = -0.50 ft.
   - The work **agrees**
4. Converted wells: MW-1 is N 2,117,054.32, E 487,291.76, ground 759.80, TOC 762.21, screen 748.30 to 738.30. MW-9 (2003, NGVD29) is N 2,117,389.24, E 487,617.23, ground 760.33, TOC 762.77, screen 745.83 to 735.83.
   - The work **agrees**
5. Column ties resolve to plant coordinates first. SB-20 at C/15, 10.0 PS, 6.0 PW is plant N 1040.0, E 1284.0 because lines 13 to 16 are 25 ft apart, and converts to N 2,117,162.3, E 487,634.3, ground 760.62. SB-15 is plant N 1031.0, E 1035.5 and converts to N 2,117,025.6, E 487,426.6.
   - The work **agrees**
6. MW-3, MW-7 and MW-10 and all 2026 points use the surveyor's shots directly, with the TOC shot as the well position. MW-10 is N 2,117,508.61 (2,117,508.605 in the file), E 487,730.20, ground 762.33, TOC 764.94, screen 745.33 to 735.33.
   - The work **agrees**
7. The check points miss the fit by 0.04 to 0.06 ft horizontally (MW-3 0.045, MW-7 0.038, MW-10 0.059, Machine Shop corner 0.040, Office corner 0.037) and TOC elevations by 0.01 ft or less, all inside the 0.20 ft limit.
   - The work **agrees**
8. The table has 45 locations: 15 wells (MW-5 abandoned), 26 borings and 4 test pits. The figure plots at 1 inch = 100 ft, because the site with its street frontage is about 980 by 877 ft with grid north up, which fits the 12.8 by 10.2 inch window at 100 but not at 60.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
