# Integrate roof survey with client and city data

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 18258 of [Remote Sensing Scientists and Technologists](../../../jobs/19-science/19-2099.01-remote-sensing-scientists-and-technologists/README.md)

> **O\*NET task:** Integrate other geospatial data sources into projects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/19-science/19-2099.01-remote-sensing-scientists-and-technologists/18258-everyday-integrate-roof-survey-with-client-and-city/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Combine aerial infrared roof-moisture findings with a client's roof plan, survey control, core cuts, roof records and city footprints into a GIS data set, schedule and map. |
|:---|:---|
| Employer (invented) | Hellgate Aerial Infrared, Inc., New York, NY |
| To hand over | GeoPackage, roof schedule workbook (Excel) and one 11 x 17 map sheet (PDF) |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

- [BWT\_26-014\_Integrated\_Roof.gpkg](output/BWT_26-014_Integrated_Roof.gpkg) · map data, 216 KB
- [BWT\_26-014\_Map\_Sheet.pdf](output/BWT_26-014_Map_Sheet.pdf) · PDF, 1.6 MB
- [BWT\_26-014\_Roof\_Schedule.xlsx](output/BWT_26-014_Roof_Schedule.xlsx) · Excel workbook, 18 KB

BWT\_26-014\_Map\_Sheet.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BWT_26-014_Map_Sheet.pdf, page 1" width="420"></a>

Covering note. The graders did not see it.

> Janice,
>
> The GeoPackage, roof schedule workbook and map sheet for Job 26-014 are ready for your review. Three of the 22 surveyed sections are 25 percent wet or more:
>
> | Section | Wet % | Basis |
> |---|---|---|
> | C-3 | 38.7 | All confirmed by cores |
> | A-2 | 29.0 | All confirmed by cores |
> | G-2 | 27.8 | 24.2% confirmed by cores; IR-34 (800 sf, not cored) takes it over 25% |
>
> They have a red border and label on the map and a Y in the new schedule column. The site as a whole is 10.9% wet.
>
> **Points to settle before Friday**
> 1. **G-2:** I recommend coring IR-34 before the board acts. The note and the map both say the result depends on it.
> 2. **C-3:** The register and core PR-12 both report deck rust. The note advises a structural check before anyone works on that roof. You may want to call Ms. Johnston about this rather than rely on the note.
> 3. **B-1, B-2 and B-3:** The warranty ends June 30, 2026, and IR-06 and IR-08 are confirmed wet. The notes tell her to notify the warrantor before then.
> 4. **E-4:** The mosaic shows a bright bar across the west edge of the roof that Bryan did not outline. It looks like a trailer. I did not count it, and the note says so. Please ask Bryan to confirm.
>
> **Where the cores disagree with the infrared**
> - **Rejected:** IR-11 (B-4) and IR-18 (D-1) were dry when cored. B-4 would have read 28.9% with IR-11 counted; it now reads 4.6%.
> - **E-2:** Core PR-20 was wet where we had no anomaly. The 3.1% is a minimum, and I estimated no area for the rest.
>
> **Choices I made under GS-04**
> - **Drawing fit:** The RMSE is 0.029 ft on four control points. CP-3 was destroyed, so I did not use it.
> - **Sections:** D-3 and D-4 are one section, D-3/4, as in the register. F-2 (demolished) and the guard house (out of scope) are left out. Section areas match the register within 0.1%.
> - **Slivers:** I dropped two, 3.5 sf of IR-17 and 3.3 sf of IR-14. Bryan's outlines are otherwise only split at section lines.
> - **25% column:** It is in the workbook only, because GS-04 fixes the GeoPackage fields.
> - **Building G:** City records put it on a different tax lot from the other buildings. The notes ask her to confirm the lot before any permit filing.
>
> I left "Checked by" blank on the map title block and dated the sheet March 2026.
>
> Files are in output/:
> - BWT_26-014_Integrated_Roof.gpkg
> - BWT_26-014_Roof_Schedule.xlsx
> - BWT_26-014_Map_Sheet.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The figures follow the company standard, the three sections over the board's line are clear, and the notes give the right warnings. Two slightly misplaced map labels in B-4 would not change any decision.
- **Nothing** (counts). The figures, the three flagged roofs and the warnings agree across all three files and follow the company standard. Two small map labels sit slightly off in one section, but colors, symbols and notes still make the meaning clear.
- **Nothing**. The areas, core matches and flagged sections check out, and the notes warn the client where figures are uncertain. Two crowded labels in one section are untidy, but colours, the other labels and the notes make the meaning clear.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the map, in section B-4, the label for wet area IR-12 sits beside the rejected dry area IR-11 instead of its own blue outline. The label for core PR-08 is also set well away from its marker. Each should sit next to what it names. *(layout or craft)*

The verdict: The roof areas, wet percentages, core results and warranty flags all check out against the source files, and the notes give the client clear, useful warnings. The only flaw found is two poorly placed labels in one section of the map.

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
| What it does best | The notes tell the client what the percentages hide, such as G-2 crossing 25 percent only because of an area nobody has cored. | The notes tell the client what could change a decision, such as G-2 crossing 25 percent only because of an area nobody has cored. | Section notes tell the client what could change a decision, such as G-2 passing 25 percent only because of an uncored area. |
| What holds it back | Crowded map labels in section B-4 put the IR-12 and PR-08 tags beside the wrong features. | Crowded labels in section B-4 put the IR-12 tag beside the wrong outline, so a reader must look twice there. | Map labels crowd in section B-4, where the IR-12 label sits beside the rejected area instead of its own outline. |
| Why this grade | All three files follow the company standard, and testing found no mistake that matters. The right three roofs are flagged, and the notes warn about rusted decking, expiring warranties and hidden moisture. Only two map labels are misplaced. | All three files follow the company standard, and testing found no mistake that matters. The three board-line sections stand out, and the notes flag warranty deadlines, a rusted deck and weak evidence. Only two map labels are misplaced. | All three files follow the company standard, the figures agree across them, and the three sections over the board's line are correct. The notes give unusually useful warnings. Only a couple of map labels need moving. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted R-100 to CP-1, 2, 4 and 5 by least squares: rotation 15.798 deg, scale 0.999954, RMSE 0.029 ft. Parameters and residuals match the Sources sheet.
- Rebuilt all 22 net section areas from the DXF, with D-3 and D-4 merged and penthouses removed: all match, and all are within 0.05% of the register.
- Re-ran the anomaly overlay: 39 parts. IR-03 and IR-08 are split, and the 3.5 sf (IR-17) and 3.3 sf (IR-14) slivers are dropped. Areas and geometry match.
- Reassigned all 29 cores with the 3 ft rule: PR-19 is 1.7 ft from IR-23 and PR-20 has no anomaly. Section, anomaly link and status all match.
- Recalculated confirmed, unverified and total wet area and wet percent for every section. They match (within 1 sf of rounding on G-2). A-2, C-3 and G-2 are the only sections at 25% or more.
- Checked BIN, BBL and roof height by greatest overlap with the City footprints: all 22 sections correct, including the separate BIN for E-4 and lot 40 for Building G.
- Checked year, system, insulation, warranty end, active flag and three-year leak totals against the register: all correct.
- Compared the workbook with the roof\_sections layer field by field, notes included: identical. Formulas and site totals are correct.
- Checked the GeoPackage: five layers, EPSG:2263, the GS-04 field names, valid geometry, 42 drains in the right sections, 8 footprints.
- Checked the notes against the core log, register and thermal mosaic, including the G-2 24.2% confirmed figure, the B-4 28.9% figure and the bright bar on E-4: all supported.
- Checked the map sheet: 11 x 17 landscape, true 1 in = 100 ft, all GS-04 elements present, and labels, symbols and percentages match the data.
- Checked the claimed fit to the City footprints: corners agree within about 2.1 ft, as stated.

Inspector 2:

- Refitted the site grid to CP-1, CP-2, CP-4 and CP-5: rotation 15.798 deg, scale 0.999954, RMSE 0.029 ft. The parameters and residuals match the Sources sheet.
- Rebuilt all 22 sections from the DXF, with D-3 and D-4 merged, F-2 dropped and penthouses removed. Geometry and areas match the GeoPackage, and all are within 0.1% of the register.
- Reprojected and split the 37 anomalies into 39 parts. Part IDs, areas and statuses all match. The two dropped slivers (3.5 sf and 3.3 sf) are confirmed.
- Re-assigned the 29 cores by the 3 ft rule. PR-19 is 1.7 ft outside IR-23, PR-20 has no anomaly, and the totals are 19 wet or damp and 10 dry. All match.
- Recalculated confirmed, unverified and total wet area and wet percent for every section. All match. Sections at 25% or more are A-2 (29.0), C-3 (38.7) and G-2 (27.8, or 24.2 by cores alone).
- Checked year, system, insulation, warranty dates and flags, and 3-year leak totals against the register. All match.
- Checked BIN, BBL and roof height by majority footprint overlap, including E-4 on its own BIN and Building G on lot 40. All match.
- Checked the 42 drains by section and position. All match, and RD-36 is correctly left out with F-2.
- Compared workbook and GeoPackage values, formulas, site total and required layers and fields. They agree and are complete.
- Checked the factual claims in the notes against the core log, register and anomaly comments. No false statement found.
- Measured the map scale: 1 in = 100 ft is true on the sheet and the scale bar is right. All GS-04 map elements are present.
- Looked at map label placement at high zoom. One small labelling slip found in B-4.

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
