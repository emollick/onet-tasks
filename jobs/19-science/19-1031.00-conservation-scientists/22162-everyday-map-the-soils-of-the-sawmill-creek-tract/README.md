# Map the soils of the Sawmill Creek tract

[All jobs](../../../README.md) › [Science](../../README.md) › [Conservation Scientists](../README.md) › everyday assignment for O\*NET task 22162

> **O\*NET task:** Develop soil maps.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Draw a finished soil map of a 239-acre tract from auger descriptions, field notes and elevation data, with acreages, GIS polygons and a soil name for each hole. |
|:---|:---|
| Employer (invented) | Grand & Verdigris River Authority, Tulsa, OK |
| To hand over | Soil map sheet (PDF), GIS polygon layer and completed site workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jacqueline Lopez <jlopez@gvriverauthority.org>  
> **To:** Nancy Jacobs <njacobs@gvriverauthority.org>  
> **Date:** Tuesday, July 14, 2026, 8:52 AM  
> **Subject:** FW: soil map for Sawmill Creek
>
> Hi Nancy,
>
> This one's yours if you've got room. See John's note below. Alex and Angela finished the auger work at the end of June and everything's attached: their site workbook, the typed-up field notes, the base drawing, the lidar DEM (with its .prj) and Helen's current legend. The county survey is too coarse to help at this scale, so draw it fresh from the field data.
>
> What I need back:
>
> 1. The finished soil map, one 11x17 PDF at our usual 1:4,800, set up the way Helen's legend lays out.
> 2. The soil polygons for Ingrid in GIS. Shapefile, GeoPackage or GeoJSON, whatever's easiest, just keep it in State Plane feet.
> 3. The site workbook with the last two columns on the Sites tab filled in. The crew described the holes but left the naming to you.
>
> Put yourself down as compiler. Friday the 24th is plenty soon. No write-up needed, John just wants the map.
>
> Thanks!  
> Jacqueline
>
> ---------- Forwarded message ----------  
> **From:** John Reynolds <jreynolds@gvriverauthority.org>  
> **To:** Jacqueline Lopez <jlopez@gvriverauthority.org>  
> **Date:** Monday, July 13, 2026, 4:17 PM  
> **Subject:** soil map for Sawmill Creek
>
> Hey Jacqueline,
>
> We closed on the Sawmill Creek tract this spring (NE/4 and N/2 SE/4 of Section 14, T22N R15E, Rogers County, 240 acres more or less) and I'm putting the hay and grazing lease packet together. Can your folks get me a soil map of it? One page, something I can drop in the packet and keep in the tract file, with the acres of each soil on it. Ingrid would like the shapes too so they're in the lands database.
>
> No big rush, end of next week is fine.
>
> John Reynolds  
> Land Management, Grand & Verdigris River Authority, Tulsa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [gvra\_soil\_legend\_rev4.docx](inputs/gvra_soil_legend_rev4.docx) · Word document, 38 KB
- [sawmill\_creek\_auger\_sites.xlsx](inputs/sawmill_creek_auger_sites.xlsx) · Excel workbook, 25 KB
- [sawmill\_creek\_base.dxf](inputs/sawmill_creek_base.dxf) · CAD drawing (DXF), 106 KB
- [sawmill\_creek\_dem\_20ft.asc](inputs/sawmill_creek_dem_20ft.asc) · ASC file, 238 KB
- [sawmill\_creek\_dem\_20ft.prj](inputs/sawmill_creek_dem_20ft.prj) · PRJ file, 1 KB
- [sawmill\_creek\_field\_notes.docx](inputs/sawmill_creek_field_notes.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [sawmill\_creek\_auger\_sites.xlsx](output/sawmill_creek_auger_sites.xlsx) · Excel workbook, 25 KB
- [sawmill\_creek\_soil\_map.pdf](output/sawmill_creek_soil_map.pdf) · PDF, 236 KB
- [sawmill\_creek\_soils\_shp/sawmill\_creek\_soils.cpg](output/sawmill_creek_soils_shp/sawmill_creek_soils.cpg) · CPG file, 1 KB
- [sawmill\_creek\_soils\_shp/sawmill\_creek\_soils.dbf](output/sawmill_creek_soils_shp/sawmill_creek_soils.dbf) · DBF file, 1 KB
- [sawmill\_creek\_soils\_shp/sawmill\_creek\_soils.prj](output/sawmill_creek_soils_shp/sawmill_creek_soils.prj) · PRJ file, 1 KB
- [sawmill\_creek\_soils\_shp/sawmill\_creek\_soils.shp](output/sawmill_creek_soils_shp/sawmill_creek_soils.shp) · SHP file, 50 KB
- [sawmill\_creek\_soils\_shp/sawmill\_creek\_soils.shx](output/sawmill_creek_soils_shp/sawmill_creek_soils.shx) · SHX file, 1 KB

sawmill\_creek\_soil\_map.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="sawmill_creek_soil_map.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Jacqueline,
>
> The Sawmill Creek soil map, Ingrid's polygons and the filled-in site workbook are done.
>
> The soils add up to 239.3 acres, measured inside the boundary in the base drawing. John's note says 240 more or less.
>
> | Symbol | Map unit | Acres |
> |---|---|---|
> | BaB | Bates loam, 1 to 3 percent | 17.1 |
> | CoD | Coweta-Bates complex, 5 to 12 percent | 15.0 |
> | DnB | Dennis silt loam, 1 to 3 percent | 61.4 |
> | DnC | Dennis silt loam, 3 to 5 percent | 20.6 |
> | DnC2 | Dennis silt loam, 3 to 5 percent, eroded | 11.3 |
> | OsA | Osage silty clay, occasionally flooded | 17.8 |
> | PaA | Parsons silt loam, 0 to 1 percent | 31.4 |
> | VeA | Verdigris silt loam, occasionally flooded | 61.9 |
> | W | Water (the pond) | 2.8 |
>
> These are the calls I made:
>
> - **Flooding:** The hay tenant's five floods in 22 years works out to about 23 in 100. That is occasional under Helen's legend, so the silt loam bottom is VeA, not VfA. It rests on one person's memory.
> - **Two holes don't match their map unit:** SC-11 is Bates inside DnB, and SC-44 is Taloka inside PaA. The crew's probing showed both spots are well under 2 acres. The workbook gives the soil found in the hole and the unit it sits in, and the map notes both.
> - **Steep ground:** It is one Coweta-Bates complex because the crew found no pattern they could follow. A narrow strip along the north line and the northwest corner, where the slope eases below 5 percent, was too small to separate, so it stays in CoD.
> - **Eroded Dennis:** It stops at the fence, as the field notes say.
> - **Soil lines:** They follow the crew's paced breaks on each transect. Between transects I placed them from the lidar slope, so they are less certain there.
>
> Please check the compile date. The sheet says "July 2026", so tell me if you want a specific day.
>
> Print the PDF at actual size, not "fit to page", or the 1:4,800 scale won't hold. Ingrid needs all five files in the shapefile folder kept together. They are in NAD83 State Plane Oklahoma North, US survey feet.
>
> Files are in output/:
> - sawmill_creek_soil_map.pdf
> - sawmill_creek_soils_shp/
> - sawmill_creek_auger_sites.xlsx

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

- **Nothing**. The map, the shapes and the filled-in workbook agree with each other and with the crew's field notes. Acres add up to the tract total, and the sheet carries everything the office's own rules ask for.
- **Nothing** (counts). The map, the shapes and the workbook agree with each other and with the crew's notes. Soil names fit the hole descriptions, the acres add up, and the sheet carries everything the office's rules ask for.
- **Nothing**. The soil lines match the crew's measured breaks, the acres add up to the whole tract, every hole is named sensibly, and the map sheet carries everything the office legend asks for. The database shapes match the map.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The map, the GIS shapes and the completed workbook agree with each other and with the field crew's data. Soil names, boundaries and acres hold up, the shapes cover the tract exactly, and the sheet carries everything the legend asks for. No mistakes found.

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
| What it does best | Soil lines match nearly every break distance the field crew recorded, and the map, GIS polygons, acres and workbook all agree with one another. | Soil lines match the crew's measured distances closely, and the map, acreage table, polygons and workbook all agree with one another. | Soil lines follow the crew's measured breaks almost to the foot, and map, acreage table, GIS polygons and workbook all agree. |
| What holds it back | A few hillside lines sit 20 to 45 feet off the crew's paced distances, and the compile date gives only the month. | A few hillside lines in the northwest sit 20 to 45 feet off the crew's paced distances, with no comment. | One soil line near SC-26 sits about 45 feet short of the crew's noted break, and the compile date gives only the month. |
| Why this grade | All three items are complete and ready to use. The map is at true scale, follows the office's rules, handles the tricky spots correctly, and its acreages check out against the polygons. Most professionals would leave more to fix. | All three items are ready to use. Every auger hole falls in the right soil area, small odd spots are handled by the house rules, acres add up, and the one-page map is clean and complete. | All three items are ready to use. The polygons fill the tract exactly, the tricky soil calls are right, small odd spots are handled by the office rules, and the one-page map is clean and complete. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The soil lines match every distance the crew paced, the acres add up to the surveyed boundary, the map follows the office's own rules, and the database shapes and workbook agree with it. It can go into the packet.
- **Nothing** (counts). The map follows the crew's measurements and the office legend. The shapes fill the tract exactly without overlaps, the acres agree everywhere, and all 56 holes are sensibly named. It can go in the lease packet now.
- **Nothing**. The map prints at the right scale and carries everything the office legend asks for. Soil names match the hole descriptions, lines match the crew's measured breaks, and the acres and digital shapes agree with the tract boundary.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The soil map, GIS shapes and completed workbook agree with each other and with the crew's field notes. Soil lines fall where the crew measured them, acres add to the surveyed 239.3, and the sheet is true to scale. No mistakes were found.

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
| What it does best | Soil lines match the crew's paced breaks within a few feet, and the map, polygons, acres and workbook all agree. | Soil lines closely match the crew's paced distances, and the map, polygons, acreages and workbook all agree with one another. | Soil lines follow the crew's paced breaks closely, and the map, GIS polygons and workbook all agree with each other. |
| What holds it back | The compile date gives only the month, and a narrow gentler strip on the north edge stays inside the steep unit. | A few soil lines drift 20 to 45 feet from the paced breaks, and the compile date gives only the month. | The compile date is left as "July 2026", and the less certain lines between transects are mentioned only in the message, not on the map. |
| Why this grade | All three items are complete and ready to use. The soil boundaries follow the field measurements closely, the tricky naming calls are right, and the acres add up. Most professionals would leave more small slips. | All three items are complete and usable now. The map follows the office's rules, every auger hole falls in the right soil area, the acres add up, and the tricky naming and flooding calls are right and briefly explained. | All three items are complete and ready to use. Boundaries match the field measurements, acres add up, polygons have no gaps, and the tricky soil naming and flooding calls are right and briefly explained. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Polygon layer: 9 valid polygons cover the base-drawing boundary (239.25 ac) with no gaps, overlaps or overhang. ACRES values match the geometry. The .prj is identical to the one supplied.
- Legend table and message acres: all match the polygon areas, sum to 239.3, and the percents sum to 100.0. Map unit names match legend Rev 4 word for word.
- All transect breaks in the field notes: every paced distance was compared with where the polygons cross the transect line, and all agree within about 2 ft.
- Off-transect notes: the PaA north and south limits, the OsA pinch-outs at each end, and DnC2 stopping at the fence are all drawn as the notes describe.
- Lidar slope by map unit: median slope falls in the named class for every soil unit. Out-of-class patches are small, or are the creek banks and dam face. CoD ground under 5 percent totals about 1.5 ac, so the message's 'too small to separate' holds.
- Soil series for all 56 holes: checked against the horizon data and legend descriptions, and all are correct, including Bates at SC-11 and Taloka at SC-44. Every Map unit entry matches the polygon the hole falls in.
- Site workbook: no cell was changed from the input apart from the two columns that were to be filled in.
- Flooding: 5 floods in 22 years is about 23 in 100, which is occasional under the legend, so VeA and OsA are right.
- PDF: 11x17, grid ticks and scale bar measure exactly 1:4,800. Auger sites, spot symbols, pond, dam, fence and creek are in the right places. All tract-sheet items in the legend document are present and readable.

Inspector 2:

- Soil series and map unit for all 56 holes, re-derived from the Horizons tab and legend Rev 4: all match, including SC-11 (Bates in DnB) and SC-44 (Taloka in PaA).
- Workbook compared cell by cell with the input: only columns M and N on the Sites tab changed, and both are fully filled.
- Every auger hole tested against the shapefile: each falls inside the polygon named in the workbook.
- 34 paced breaks from the field notes plotted along the transects: each one falls on the matching soil line to within 1 ft.
- PaA north and south limits, the OsA south end, DnC2 stopping at the fence, and the 80 ft OsA strip on Transect 2: all agree with the notes.
- Polygon topology: no gaps, overlaps or area outside the boundary; 9 valid polygons, all over 2 acres; W matches the base pond line exactly.
- Acres and percents recomputed from the polygons: all match the map, the shapefile and the message (total 239.25 acres, shown as 239.3).
- Slope classes checked against the lidar DEM: the units agree; the CoD ground under 5 percent is two patches of about 0.3 to 0.4 acre, as the message says.
- Flood frequency: 5 in 22 years is about 23 in 100, which is occasional, so VeA and OsA are correct.
- PDF is 11x17; the scale bar and map scale measure 1 in = 400 ft (1:4,800).
- Spot symbols, dam, fence, creek, road and 10-ft contours match the workbook and DXF positions, and all are in the sheet legend.
- Tract sheet checked against legend section 5: every required element is present and readable, with no harmful overlaps.
- Shapefile has MUSYM, MUNAME and ACRES fields with legend names as written; the .prj is identical to the supplied State Plane Oklahoma North file.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tract area is 239.3 acres (239.25) from the boundary polygon in the DXF in State Plane feet. The delineations must add to this; the deed's 240 is nominal.
   - The work **agrees**
2. Nine map units occur, one delineation each in the reference solution: BaB, CoD, DnB, DnC, DnC2, OsA, PaA, VeA and W. BaC, ErC, KaE, OkA, PaB, TaA and VfA from the authority-wide legend do not occur.
   - The work **agrees**
3. Approximate acres (percent of tract), from the reference lines that follow the crew's boundary distances and the DEM slope breaks: BaB 17.2 (7.2%); CoD 13.9 (5.8%); DnB 61.2 (25.6%); DnC 21.7 (9.1%); DnC2 11.5 (4.8%); OsA 17.5 (7.3%); PaA 31.1 (13.0%); VeA 61.9 (25.9%); W 2.8 (1.2%). Hand-drawn lines should land within about 10 to 15 percent on the large units and 20 percent on the small ones. The pond is fixed by the DXF at 2.8 acres, so it is over the 2-acre minimum and mapped as W.
   - The work **agrees**
4. Soil series by site, from the horizon descriptions and legend section 2. Bates (loam, clay loam subsoil, sandstone at 20 to 40 in): 07, 08, 09, 11, 14, 15, 21, 55. Coweta (sandstone at 10 to 20 in): 01, 02, 16, 54. Dennis (no rock in 60 in, mottled clayey subsoil, no pale layer): 03, 04, 10, 17, 18, 22, 23, 26, 27, 28, 32, 33, 39, 40, 45, 46, 51, 52, 56, 57. Parsons (pale layer, abrupt clay at 12 to 14 in): 31, 37, 38, 43, 49, 50. Taloka (clay at 23 in): 44. Osage (silty clay throughout, slickensides): 19, 24, 29, 35, 41, 47. Verdigris (dark silt loam 24 in or more, no clay increase): 05, 06, 12, 13, 20, 25, 30, 36, 42, 48, 53.
   - The work **agrees**
5. Map unit by site: BaB: 07, 08, 14, 15; CoD: 01, 02, 09, 16, 21, 54, 55; DnB: 04, 11, 18, 23, 27, 28, 32, 33, 39, 45, 51; DnC: 03, 10, 17, 22, 26, 56; DnC2: 40, 46, 52, 57; OsA: 19, 24, 29, 35, 41, 47; PaA: 31, 37, 38, 43, 44, 49, 50; VeA: 05, 06, 12, 13, 20, 25, 30, 36, 42, 48, 53. There is no SC-34, so there are 56 sites.
   - The work **agrees**
6. The steep sandstone ground is one complex, CoD, not separate Bates and Coweta units: its 7 holes split 4 Coweta and 3 Bates with no mappable pattern, at 5.5 to 10.5 percent slope.
   - The work **agrees**
7. SC-11 (Bates within DnB) and SC-44 (Taloka within PaA) are single-hole inclusions. The notes show each is far under 2 acres, so neither gets its own delineation; the Map unit column shows DnB and PaA.
   - The work **agrees**
8. Phases: the tenant's 5 floods in 22 years is about 23 in 100, which is occasional, so VeA and OsA rather than VfA. SC-40, 46, 52 and 57 have 4 to 6 in of mixed silty clay loam surface on 3.5 to 4.5 percent slopes south of the fence, which is DnC2; its north end is at the fence.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
