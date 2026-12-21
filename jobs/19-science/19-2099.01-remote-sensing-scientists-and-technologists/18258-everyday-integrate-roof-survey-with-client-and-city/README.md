# Integrate roof survey with client and city data

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Scientists and Technologists](../README.md) › everyday assignment for O\*NET task 18258

> **O\*NET task:** Integrate other geospatial data sources into projects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine aerial infrared roof-moisture findings with a client's roof plan, survey control, core cuts, roof records and city footprints into a GIS data set, schedule and map. |
|:---|:---|
| Employer (invented) | Hellgate Aerial Infrared, Inc., New York, NY |
| To hand over | GeoPackage, roof schedule workbook (Excel) and one 11 x 17 map sheet (PDF) |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janice Petrov, Director of Geospatial Services <jpetrov@hellgateinfrared.com>  
> **To:** Rachel Vasquez, Remote Sensing Analyst <rvasquez@hellgateinfrared.com>  
> **Cc:** Bryan Mills <bmills@hellgateinfrared.com>  
> **Date:** Monday, March 23, 2026, 9:12 AM  
> **Subject:** Job 26-014, Bruckner Wholesale Terminal: integrated roof data set
>
> Rachel,
>
> The outside data for the Bruckner Wholesale Terminal job has now arrived. Please integrate it with our infrared interpretation from the March 10 flight and prepare the client package.
>
> The attached files are:
>
> - Bryan's anomaly polygons and the thermal mosaic
> - the client's 2019 roof key plan (DXF, on their site grid)
> - the surveyor's control sheet
> - the client's roof asset register
> - Padilla Roofing's core log of March 17 and 18
> - the City building footprint extract
> - GS-04, our standard for these data sets
>
> Please prepare the following in accordance with GS-04:
>
> 1. The integrated GeoPackage (.gpkg)
> 2. The roof schedule workbook (.xlsx)
> 3. One 11 x 17 map sheet (.pdf)
>
> The package will go to Graciela Johnston, Director of Facilities at the cooperative. Her board considers any roof section that is 25 percent wet or more for replacement in the next capital budget. Please add a column to the schedule that identifies those sections, and make them easy to find on the map. She will also read the notes column closely, so please record there anything about a section that she should know before she acts on the figures.
>
> Bryan's polygons are final. Please do not redraw them. Where a core disagrees with his interpretation, the status field is the place to show it.
>
> I would be grateful to have the three files by noon on Thursday, March 26, so that I may review them before they are sent on Friday.
>
> Thank you,
>
> Janice Petrov  
> Director of Geospatial Services  
> Hellgate Aerial Infrared, Inc.  
> New York, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BWT\_IR\_anomalies\_20260310.geojson](inputs/BWT_IR_anomalies_20260310.geojson) · map data, 35 KB
- [BWT\_R-100\_RoofKeyPlan\_2019.dxf](inputs/BWT_R-100_RoofKeyPlan_2019.dxf) · CAD drawing (DXF), 73 KB
- [BWT\_RoofAssetRegister\_2026-02.xlsx](inputs/BWT_RoofAssetRegister_2026-02.xlsx) · Excel workbook, 8 KB
- [BWT\_thermal\_mosaic\_20260310\_30cm.tif](inputs/BWT_thermal_mosaic_20260310_30cm.tif) · picture, 292 KB
- [GS-04\_Integrated\_Roof\_Moisture\_Data\_Set\_Rev3.docx](inputs/GS-04_Integrated_Roof_Moisture_Data_Set_Rev3.docx) · Word document, 39 KB
- [NYC\_BuildingFootprints\_extract\_20260316.geojson](inputs/NYC_BuildingFootprints_extract_20260316.geojson) · map data, 11 KB
- [PadillaRoofing\_CoreLog\_26-014.xlsx](inputs/PadillaRoofing_CoreLog_26-014.xlsx) · Excel workbook, 8 KB
- [WA-2026-0388\_ControlSheet.pdf](inputs/WA-2026-0388_ControlSheet.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BWT\_26-014\_Integrated\_Roof\_Data\_Set.gpkg](output/BWT_26-014_Integrated_Roof_Data_Set.gpkg) · map data, 216 KB
- [BWT\_26-014\_Roof\_Moisture\_Map.pdf](output/BWT_26-014_Roof_Moisture_Map.pdf) · PDF, 1.4 MB
- [BWT\_26-014\_Roof\_Schedule.xlsx](output/BWT_26-014_Roof_Schedule.xlsx) · Excel workbook, 16 KB

BWT\_26-014\_Roof\_Moisture\_Map.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BWT_26-014_Roof_Moisture_Map.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Janice,
>
> The GeoPackage, roof schedule and map sheet for Job 26-014 are ready for your review. Three of the 22 sections are 25 percent wet or more:
>
> | Section | Percent wet | Basis |
> |---|---|---|
> | C-3 | 38.7 | All confirmed by cores |
> | A-2 | 29.0 | All confirmed by cores |
> | G-2 | 27.8 | Includes IR-34 (800 sf), which is not cored; 24.2 without it |
>
> Across the site, 32,436 of 298,243 sf is wet (10.9 percent).
>
> **Points to settle before Friday**
> - **G-2 depends on IR-34.** I marked it YES because GS-04 counts uncored areas as wet. If a core there came back dry, the section would fall below the board's line. I recommend one before the board decides.
> - **C-3 has a possible safety problem.** Padilla found the deck rusted, and the client's register also reports deck rust. The note advises a structural check before crews or materials go on that roof. You may want to call Ms. Johnston about this.
> - **The warranty on B-1, B-2 and B-3 ends June 30, 2026.** All three have wet area confirmed, so the notes tell her to notify the manufacturer before then.
>
> **Where the cores disagree with the infrared**
> - **B-4:** both cores in IR-11 were dry, so it is Rejected. Counting it would have put B-4 at 28.9 percent.
> - **D-1:** IR-18 is Rejected for the same reason, on one dry core.
> - **E-2:** a control core was wet where Bryan has no outline. The note warns that 3.1 percent does not mean the roof is dry.
> - **E-1:** this is the closest section below the line, at 20.6 percent. Its wet core was 1.7 ft outside Bryan's outline, so the wet area may be larger than drawn.
>
> **How the data went together**
> - **Drawing fit:** the RMSE is 0.029 ft on four control points. CP-3 was destroyed and was not used.
> - **Areas:** every section is within 0.05 percent of the client's register.
> - **Sections:** I followed the register, so D-3/4 is one section and F-2 (demolished) and the guard house are left out.
> - **Bryan's polygons:** his outlines are not redrawn. IR-03 and IR-08 are split at section lines, and two slivers under 4 sf each were dropped.
>
> **Choices to check**
> - The 25 percent column is only in the workbook, because GS-04 fixes the GeoPackage fields.
> - Wet areas are summed from parts rounded to the square foot.
> - The map is at 1" = 100' and must be printed at actual size. It is dated "March 2026" and names no preparer or checker.
>
> Files are in output/:
> - BWT_26-014_Integrated_Roof_Data_Set.gpkg
> - BWT_26-014_Roof_Schedule.xlsx
> - BWT_26-014_Roof_Moisture_Map.pdf
>
> Rachel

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

- **Nothing**. All three files are complete, agree with each other and follow the firm's standard. The missing tarp remark comes from the client's own records, and roof A-2 is already flagged for replacement with rising leaks.
- **Nothing** (counts). All three files are complete, consistent and follow the company standard. The missing tarp remark on roof A-2 changes nothing: that roof is already flagged for replacement, fully confirmed wet, and the client holds the record.
- **Nothing**. Wet areas, core results and section assignments match the source files when recalculated, and the three replacement candidates are right. The missing tarp remark on A-2 changes nothing: that roof is already flagged, fully confirmed wet, with rising leaks.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The notes for roof A-2, one of the three replacement candidates, leave out the client register's remark that it was tarped over stall 14 in January 2026. That sign of a recent leak belonged there, though the client's own records already show it. *(missing)*

The verdict: The roof areas, wet percentages, core results and warranty dates all check out, and the three roofs over the 25 percent line are correctly flagged with clear cautions. The only gap is a small one: A-2's notes omit a tarp placed in January 2026.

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
| What it does best | The notes tell the client what could change her decision, such as G-2 passing 25 percent only if an untested area is counted. | The notes tell the client exactly where figures could mislead her, such as G-2 passing 25 percent only if an untested area counts as wet. | The notes tell the director what each figure hides, such as G-2 passing 25 percent only if an untested area is counted. |
| What holds it back | The notes for A-2, a replacement candidate, omit the register's remark that it was tarped in January 2026. | The notes for replacement candidate A-2 omit the register's remark that it was tarped over stall 14 in January 2026. | The A-2 note omits the January 2026 tarp over stall 14, a recent leak sign on a replacement candidate. |
| Why this grade | All three files follow the company standard, and close testing found no mistake that matters. The three roofs at or over 25 percent stand out on the map, and the notes give clear, practical warnings. Only one minor remark is missing. | All three files follow the company standard, the figures hold up, and the three sections over the line stand out. Its warnings about untested, misleading or unsafe roofs go beyond what most professionals would write. Only one minor remark is missing. | All three files follow the company standard, and testing found no error that matters. The three sections for replacement stand out at once, and the notes warn clearly about uncertain figures, expiring warranties and a rusted deck. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All three files are complete and agree with each other. My checks of areas, core positions and building numbers matched the source files. The three sections over the board's line are clear, with honest warnings about doubtful ones.
- **Nothing** (counts). All three files follow the company standard and agree with one another and the source records. The sections at 25 percent or more are clearly marked, and the notes warn the client about untested areas, deck rust and expiring warranties.
- **Nothing**. All three files are complete and agree with each other and the source records. The three roofs over the board's line are clearly marked, and the notes explain the doubtful results, safety concern and warranty deadlines.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The roof areas, wet percentages, core results and warranty dates all match the source files. The three sections over the 25 percent line are easy to find, and the notes explain the weak points plainly. No mistakes were found.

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
| What it does best | The section notes tell the client exactly where the figures could mislead her, such as G-2 passing only because of an untested area. | It flags the three sections over the board's line and shows plainly that G-2 gets there only by counting an untested area. | It names the three sections over the board's line and shows plainly that G-2 qualifies only if an untested area is counted as wet. |
| What holds it back | Small, crowded labels on the map and a very wide schedule with tiny print make both harder to read on paper. | The map's small anomaly and core labels crowd or overlap inside the outlines, and the schedule prints very small. | Map labels crowd over the small anomalies and cores, and the long notes print very small on the schedule sheet. |
| Why this grade | All three files follow the company standard and no mistake that matters was found. The three roofs over the board's line are easy to spot, and the notes flag safety, warranty and untested areas better than most would. | All three files follow the company standard and no mistake that matters was found. The notes warn the client about rusted deck, expiring warranties and hidden moisture, which many professionals would leave thin or miss. | All three files follow the company standard, the figures agree with each other, and the traps in the source data were handled correctly. The notes warn the client about safety, warranty deadlines and uncertain results before she spends money. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the four-parameter fit on CP-1, 2, 4 and 5: rotation -15.7980 degrees, scale 0.999954, RMSE 0.029 ft. Shifts and residuals match the Sources sheet.
- Rebuilt all 22 sections from the DXF, net of penthouses, with D-3 and D-4 merged and F-2 and GH-1 left out. Areas match the GeoPackage within about 1 sf and the register within 0.05 percent.
- Reprojected all 37 anomalies and overlaid them on the sections. Part areas, the IR-03 and IR-08 splits, and the dropped slivers (3.5 sf and 3.3 sf) all match.
- Projected all 29 cores. Section, anomaly and result all match, including PR-19 at 1.7 ft from IR-23 and PR-20 at 55 ft from IR-25.
- Checked status against GS-04: IR-11 and IR-18 are Rejected, 10 of 30 suspect wet areas are Unverified, and damp is counted as wet. All correct.
- Recalculated wet areas and percents: C-3 38.7, A-2 29.0, G-2 27.8 (24.2 confirmed only), E-1 20.6, site 10.9. All match.
- Compared the workbook with the GeoPackage field by field, and the register fields with the register (year, system, insulation, warranty, leak totals). No differences.
- Checked BIN, BBL, height, ground elevation and year built against the City footprints. They match, including E-4's own BIN and Building G's separate lot.
- Checked the 42 drains by position and section. All correct, with RD-36 on demolished F-2 properly left out.
- Checked the GeoPackage layers, field names, geometry types, validity and EPSG:2263 against GS-04. They conform.
- Compared the fitted outlines with the City footprints. The offset is about 1 ft to the southeast and under 2 ft at most, as stated.
- Viewed the map at 250 dpi. Page size, 1 inch = 100 ft scale bar, labels, core symbols, statuses, the 25 percent highlighting and the required map elements are all present, legible and consistent with the data.
- Read the section notes and the message against the core log, register and control sheet. I found no false statement.

Inspector 2:

- Refitted the 2019 drawing to CP-1, CP-2, CP-4 and CP-5: scale 0.999954, rotation -15.7980 deg, RMSE 0.029 ft. Residuals match those stated.
- Rebuilt all 22 sections (D-3/4 merged, penthouses removed, F-2 and GH-1 left out). Geometry matches the GeoPackage exactly and all areas match the register within 0.05 percent.
- Reprojected and split the 37 anomalies myself: 39 parts, with identical shapes, areas, letters and statuses. The two dropped slivers are 3.5 and 3.3 sf, as stated.
- Projected the 29 cores and applied the 3 ft rule: section, anomaly, result, moisture and remarks all match. PR-19 is 1.7 ft outside IR-23; PR-20 is 55 ft from IR-25.
- Recalculated confirmed, unverified, total wet and percent wet for every section: all match. C-3 is 38.7, A-2 is 29.0, G-2 is 27.8 (24.2 without IR-34), and the site is 10.9 percent.
- Compared year, system, insulation, warranty end and 3-year leak totals with the register, and BIN, BBL and roof height with the City footprints: no differences.
- Compared every GeoPackage roof\_sections field with the workbook, including notes: identical. Layers and fields follow GS-04 section 4.
- Checked drain positions and section assignments for all 42 drains: correct, with RD-36 rightly left out along with F-2.
- Traced the workbook formulas and totals: correct. The 25 percent test uses the unrounded ratio.
- Checked the section notes, the Sources sheet and the cover message against the core log, register, control sheet and drawing: the facts and arithmetic hold.
- Viewed the map at 300 dpi and measured it: scale is 1 inch = 100 ft, labels and symbols are legible and correct, flagged sections stand out, and all GS-04 map items are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Site-grid fit: least-squares similarity on CP-1, CP-2, CP-4, CP-5 (CP-3 destroyed) gives rotation about 15.80 degrees clockwise, scale about 0.99995, RMSE about 0.03 ft (site grid 5000,5000 = E 1,016,482.36, N 233,905.59), well under the 0.25 ft limit.
   - The work **agrees**
2. 22 current roof sections, 298,242 sq ft net in EPSG:2263. F-2 (demolished Nov 2021) and GH-1 (out of scope) are left out, D-3 and D-4 on the 2019 plan are dissolved into D-3/4 (18,094 sq ft), and four penthouses are cut out. Every section agrees with the client's register within 0.1 percent.
   - The work **agrees**
3. Parent anomaly status, 37 in all: 18 Confirmed, 10 Unverified (IR-04, 09, 10, 13, 14, 19, 24, 25, 31, 34), 2 Rejected (IR-11 on B-4 by cores PR-08 and PR-09; IR-18 on D-1 by PR-17), 7 Not moisture (IR-05, 07, 20, 22, 27, 36, 37). PR-19 belongs to IR-23 because it is 1.7 ft from its edge.
   - The work **agrees**
4. Sections at 25 percent wet or more: A-2 (3,345 sq ft, 29.0%), C-3 (4,125 sq ft, 38.7%) and G-2 (6,199 sq ft, 27.8%). Next highest is E-1 at 20.6%. B-4 is 4.6% (600 sq ft) after the 3,149 sq ft rejected anomaly is excluded; it would be 28.9% with it.
   - The work **agrees**
5. Site wet area is about 32,434 sq ft, 10.9% of net roof area: about 28,134 confirmed and 4,299 unverified.
   - The work **agrees**
6. IR-03 splits across A-2/A-3 (695 and 584 sq ft) and IR-08 across B-2/B-3 (1,696 and 724 sq ft). IR-21 stays whole in D-3/4 (2,480 sq ft, 13.7%). The 3.5 sq ft sliver of IR-17 in C-2 and the 3.3 sq ft of IR-14 off the roof edge are dropped.
   - The work **agrees**
7. Warranty active on the March 10, 2026 flight date: A-3, A-4, B-1, B-2, B-3, D-1, D-2, D-3/4, E-4, G-3. B-1 to B-3 expire June 30, 2026 with wet area on all three (5.6%, 13.2%, 9.7%), and G-1 expired November 30, 2025; these belong in the notes.
   - The work **agrees**
8. Core PR-20 on E-2 is wet with no anomaly nearby (about 55 ft away), so it is recorded in the E-2 notes with no area added. E-2 stays at 3.1%. Building E carries two BINs: 2124615 for E-1 to E-3 and 2127093 for E-4. Building G is on BBL 2027910040; the rest are on 2027910005.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [18258-everyday](../../../../grader-tests/18258-everyday/README.md).

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/18258-integrate-roof-survey-with-client-and-city/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/18258-tie-lidar-tree-detections-to-line-spans/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
