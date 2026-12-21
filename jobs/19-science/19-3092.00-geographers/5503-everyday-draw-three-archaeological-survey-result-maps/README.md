# Draw three archaeological survey result maps

[All jobs](../../../README.md) › [Science](../../README.md) › [Geographers](../README.md) › everyday assignment for O\*NET task 5503

> **O\*NET task:** Create and modify maps, graphs, or diagrams, using geographical information software and related equipment, and principles of cartography, such as coordinate systems, longitude, latitude, elevation, topography, and map scales.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The archaeological sites in this assignment and their coordinates are invented.

| What was asked | Turn an archaeology crew's field data, a client drawing and a lidar grid into three report-ready maps and a file of the two site boundaries. |
|:---|:---|
| Employer (invented) | Stony Island Cultural Resource Group, Chicago, IL |
| To hand over | Three-page PDF of map figures and a GIS file of two site limits |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leticia Abebe <labebe@stonyislandcrg.com>  
> **To:** Yuki Fowler <yfowler@stonyislandcrg.com>  
> **Date:** Tuesday, July 14, 2026, 9:12 AM  
> **Subject:** Tillotson Road figures (26-014)
>
> Hi Yuki,
>
> Hope you had a good weekend. The Tillotson Road solar report is nearly written and what it's missing is the maps. Could you put together the three results figures?
>
> - Figure 5: survey coverage and results for the whole project area
> - Figure 6: site plan for TR-1, the lithic scatter on the knoll
> - Figure 7: site plan for TR-2, the old farmstead
>
> The state numbers came through yesterday. TR-1 is 11KE1187 and TR-2 is 11KE1188, so use those on the maps and keep the field numbers in the legends. The two isolated finds stay IF-1 and IF-2.
>
> Everything from the field is in the folder, plus Jeffrey's CAD file from Lakeplain Solar and the lidar grid. Ruben's field summary says what each file is and which coordinates it's in (it's a bit of a mix, sorry). Albert's figure standards cover scale, contours, symbols and how we draw site limits. Just follow those. Leave the panel layout and the rest of the proposed design off. They're already on Rev 3 anyway and the limits haven't moved.
>
> Please send back:
>
> 1. One PDF with the three figures, a page each, ready for Amy to drop into the report
> 2. The two site limits as a shapefile (zipped) or GeoJSON, with site number, field number and area in the attributes. I need those for the site forms, along with the center coordinates and areas you put on the plans.
>
> The report goes to the state reviewers and to Jeffrey, so make them look nice. End of day Thursday is fine.
>
> Thanks!  
> Leticia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SICRG\_figure\_standards.pdf](inputs/SICRG_figure_standards.pdf) · PDF, 51 KB
- [TR\_concept\_rev2.dxf](inputs/TR_concept_rev2.dxf) · CAD drawing (DXF), 128 KB
- [TR\_field\_summary.docx](inputs/TR_field_summary.docx) · Word document, 38 KB
- [TR\_gps\_points.csv](inputs/TR_gps_points.csv) · CSV table, 5 KB
- [TR\_lidar\_10ft.asc](inputs/TR_lidar_10ft.asc) · ASC file, 394 KB
- [TR\_shovel\_tests.xlsx](inputs/TR_shovel_tests.xlsx) · Excel workbook, 15 KB
- [TR\_survey\_units.geojson](inputs/TR_survey_units.geojson) · map data, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TR\_Figures\_5-7.pdf](output/TR_Figures_5-7.pdf) · PDF, 496 KB
- [TR\_site\_limits.zip](output/TR_site_limits.zip) · ZIP archive, 7 KB

TR\_Figures\_5-7.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TR_Figures_5-7.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TR_Figures_5-7.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="TR_Figures_5-7.pdf, page 3" width="300"></a>

Covering note. The graders had it too.

> Hi Leticia,
>
> The three figures for 26-014 are in one PDF, a page each, for Amy to drop in. The two site limits are in a zipped shapefile, in NAD 83 UTM Zone 16N, with site number, field number, area and center in the attributes.
>
> **For the site forms**
>
> | Site | Field no. | Center, UTM 16N (NAD 83) | Area |
> |---|---|---|---|
> | 11KE1187 | TR-1 | 390861 mE, 4594585 mN | 3,381 m² (0.84 ac) |
> | 11KE1188 | TR-2 | 391069 mE, 4594654 mN | 2,064 m² (0.51 ac) |
>
> **The figures**
> - **Scales:** Figure 5 is 1:3,000, Figure 6 is 1:1,000 and Figure 7 is 1:500. These are the largest on Albert's list that fit with the required margins. They only hold if the pages go in at 100%, so please ask Amy not to resize them.
> - **TR-1 limits:** One flake (TR1-046) lies about 15 m east of the rest. It's logged to TR-1, so I included it, and it creates the point on the east side of the limits.
> - **Shovel tests:** The log has 140 tests: 12 positive, 123 negative and 5 staked but not dug. The 12 positives are the 11 at TR-2 plus T4-07, which is IF-1, so T4-07 shows as a solid circle inside the star.
> - **Acreage:** The rounded unit acreages in the Figure 5 legend (28.9, 7.0, 1.0 and 0.4) add to 37.3, not 37.2. The unrounded total is 37.2, and a note in the legend says so.
>
> I checked that the different coordinate systems line up. Rover elevations match the lidar within 0.15 ft, and the foundation corners fall on the depression in the lidar.
>
> **Before the report goes out**
> - **Base drawing:** The source lines on Figures 5 and 7 cite Jeffrey's Rev 2 drawing, since that's the file I had. I relied on your word that the limits are the same in Rev 3.
> - **Lidar source:** The files don't say who flew the lidar or when, so the source line just says "bare-earth lidar, 10 ft grid." If you have the source and year, send them and I'll add them.
> - **Confidentiality:** All three figures show site locations and carry the confidential line. Please confirm that Jeffrey's copy should include them.
>
> Files are in output/:
> - TR_Figures_5-7.pdf
> - TR_site_limits.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The three maps are complete and clear, and the site areas and centers match the field data when recalculated. Two unlabeled height lines at the map's edge, outside the project, change nothing for anyone using it.
- **Nothing** (counts). The maps and boundary file match the field records: site areas, centers, test counts and acreages all check out. Two unlabeled height lines at the map's edge, outside the project, would not mislead anyone.
- **Nothing**. The site boundaries, areas, centers and test counts match the field records, and the maps are clear and complete. Two unlabeled height lines at the map's edge, outside the project, would not mislead anyone.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On Figure 5, two heavy contour lines outside the project limits carry no elevation: one in the northwest corner (630 ft) and one south of Tillotson Road in the southeast (610 ft). The firm's figure standards require a label on each. *(missing)*

The verdict: The three maps and the site-limits file are accurate and follow the firm's standards: site areas, centers, test counts and acreages all match the field data. The only flaw is two unlabeled heavy contour lines at the edges of Figure 5.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | Files in three coordinate systems line up correctly, and the site limits, centers and areas match an independent recalculation from the field data. | Files in three coordinate systems line up correctly, and site limits, areas and centers follow the firm's rule and match the shapefile exactly. | It lines up files in three coordinate systems correctly and draws both site limits, areas and centers exactly by the firm's rule. |
| What holds it back | Two heavy contour lines outside the project limits on Figure 5 lack elevation labels, and the pasture strip is crowded with small symbols and labels. | Two heavy contour lines outside the project limits on Figure 5 lack the elevation labels the firm's standards require. | Figure 5 leaves two heavy contours outside the project limits unlabeled, and its shovel test strip is crowded with small rotated labels. |
| Why this grade | All three maps and the boundary file can be used as delivered. Positions, counts, areas and scales are right and the firm's drawing rules are followed almost completely. Only two minor contour labels are missing. | All three maps can go straight into the report: correct scales, symbols, counts, site numbers and confidentiality lines, with the client's design left off. The site areas recompute exactly. Only two minor contour labels are missing. | All three maps and the site boundary file are ready to use. Test counts and site 11KE1187's area and center match the field data, and the house standards are followed closely. Only two unlabeled contour lines were missed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The sites, finds, test counts, areas and center points are right and the maps are clear. The slips are two unnumbered contour lines, wrong tick marks along the road outside the project, and one flake miscounted in the message.
- **Nothing** (counts). Site boundaries, areas, centers, test counts and scales are right and ready for the report and forms. The flaws are small contour details outside the project boundary and a one-flake slip in the message; neither affects any finding.
- **Nothing**. All three maps, both site boundaries, the center points and the areas are right and follow the firm's rules. The slips are small background height-line details outside the project area and a miscounted flake in the message.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Figure 5 marks the low ground along Tillotson Road, at the west edge, as a closed depression. The lidar shows an open road cut that never closes, so the 616 ft line should be a plain contour. *(fact or figure)*
2. On Figure 5 the heavy contour crossing the northwest corner has no elevation number. The firm's standards require one on every heavy contour; it should read 630. The short heavy line south of the road at the southeast corner (610) is also unnumbered. *(missing)*
3. The message says one flake (TR1-046) lies east of the rest at TR-1. The field record shows two flakes at that one spot. The map totals, site limits and area are already correct. *(fact or figure)*

The verdict: The three maps and the site-limits file are accurate and ready to use: site areas, centers, test counts, acreages and scales all match the field data. Only small slips remain, in contour marking on Figure 5 and one flake count in the message.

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
| What it does best | It lines up data from three coordinate systems correctly and draws site limits, centers, areas and test counts that can go straight onto the forms. | Brings mixed coordinate systems together correctly and draws both site limits, centers and areas by the firm's rules, ready for the site forms. | It lines up four mixed coordinate systems correctly and delivers three standards-compliant maps with site limits, centers and areas ready for the state forms. |
| What holds it back | Figure 5 has small contour faults: a road cut ticked as a closed depression and two heavy contours without elevation numbers. | Figure 5 has small contour slips: a road cut ticked as a closed depression and two heavy contours without elevation numbers. | Figure 5 has small contour slips: a road cut ticked as a closed depression and two heavy contours without elevation numbers. |
| Why this grade | All three maps and the site boundary file are correct, follow the firm's standards closely and are ready to use. The remaining faults are minor contour details that affect no finding, boundary or area. | All three maps and the boundary file are correct, follow the house standards closely and can go into the report now. The few contour labeling slips sit at the map edges and affect no finding. | All three maps and the site boundary file are correct, follow the firm's drawing rules and can go into the report now. The few contour labelling slips do not affect any site, count or area. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Site limits rebuilt as convex hull plus 5 m buffer: TR-1 3,381 m² (0.84 ac), center 390861/4594585; TR-2 2,064 m² (0.51 ac), center 391069/4594654. The plans, message and shapefile all match.
- Shapefile opened: both polygons match my rebuilt limits with zero difference. The projection is NAD 83 UTM 16N, and site number, field number, area and center are in the attributes.
- Shovel test log recounted: 140 staked, 12 positive, 123 negative, 5 not dug. Figure 5 legend and message match.
- All 140 tests on Figure 5 and the 43 on Figure 7 (11 positive, 31 negative, 1 not dug) compared with the log: positions and symbols are right.
- Figure 6 finds checked against the rover file: 31 flake locations (37 pieces), 4 cores, 4 tools, 1 point and 6 fire-cracked rock locations (25 pieces). All are plotted in the right place.
- Unit acreages recalculated: 28.87, 6.96, 1.02 and 0.37, total 37.22 ac. The legend and rounding note are right.
- Page scale measured: 1:3,000, 1:1,000 and 1:500 are true at 100%. Each is the largest listed scale that fits with the required margin.
- Contours rebuilt from the lidar: intervals, index lines, knoll top, foundation depression and road-cut depression agree with the figures.
- Rover elevations against lidar: largest difference 0.15 ft, as the message says.
- Standards check: fonts embedded, smallest text 6 pt, content inside the 1 inch margins. Captions, confidential line, source lines, grid ticks, north arrow and first/last transect labels are present, and the proposed design is left off.

Inspector 2:

- Site limits rebuilt from the rover finds, features and positive shovel tests (convex hull plus 5 m): TR-1 is 3,380.9 m2 (0.84 ac), center 390861/4594585. TR-2 is 2,063.6 m2 (0.51 ac), center 391069/4594654. The plans, message and shapefile all match.
- Shapefile opened: two polygons, correct NAD 83 UTM 16N .prj, and site number, field number, area and center all correct. Geometry differs from my rebuild by less than 0.01 m2.
- Shovel test log recounted: 140 tests, 12 positive, 123 negative, 5 not dug. The Figure 5 counts and the first and last transect labels are right.
- Positions measured from the PDF vectors: every dug test on Figures 5 and 7 plots in the right place with the right positive or negative symbol.
- All 46 finds and the datum on Figure 6 sit at their rover coordinates with the correct type symbol. The legend counts (31 flakes/37 pieces, 4 cores, 4 tools, 1 point, 6 FCR/25 pieces) are right.
- Unit acreages recalculated from the GeoJSON: 28.87, 6.96, 1.02 and 0.37, total 37.2. The legend and message are right.
- Scales tested against the required margins: 1:3,000, 1:1,000 and 1:500 are each the largest listed scale that fits. Tick spacing and both bar scales measure correctly.
- Contours compared with the lidar grid: elevations and intervals are right on all three figures. Two small drawing points on Figure 5 are reported below.
- Rover elevations against lidar: largest difference 0.15 ft, as the message claims.
- Page standards: letter size, inside 1 inch margins, vector, fonts embedded, smallest text 6.0 pt. Captions, confidential line, source line and grid north are present, and the proposed design is left off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Figure scales: Figure 5 at 1:3,000 (project limits about 397 x 393 m plus 30 m each side is 457 m, too wide for 6.5 in at 1:2,500); Figure 6 (TR-1) at 1:1,000 (about 91 x 59 m plus 10 m margins, too wide at 1:500); Figure 7 (TR-2) at 1:500 (about 41 x 56 m plus margins).
   - The work **agrees**
2. Shovel test counts for the Figure 5 legend: 140 staked (123 grid, 17 radial); 12 positive, 123 negative, 5 not excavated. Eleven positives belong to TR-2 and one (T4-07) is IF-1.
   - The work **agrees**
3. Survey unit acreages: A pedestrian 28.9, B shovel tested 7.0, C wetland not surveyed 1.0, D disturbed not surveyed 0.4; project area 37.2 acres (units sum to 37.3 from rounding).
   - The work **agrees**
4. 11KE1187 (TR-1): convex hull of 46 surface finds pushed out 5 m gives about 3,381 sq m, 0.84 acre; center about E 390861, N 4594585, UTM 16N NAD 83. The datum and IF-2 are not part of the hull.
   - The work **agrees**
5. 11KE1188 (TR-2): hull of 11 positive tests, 4 foundation corners and the well, pushed out 5 m, gives about 2,064 sq m, 0.51 acre; center about E 391069, N 4594654. No negative test falls inside the limits.
   - The work **agrees**
6. Isolated finds, as stars without limits: IF-1 at T4-07 in the pasture (about E 391085, N 4594528) and IF-2 at E 390956.6, N 4594708.0 in the north part of the crop field.
   - The work **agrees**
7. Terrain check: ground inside the project limits runs from about 604 ft near the creek side to about 633 ft on the knoll under TR-1, so 2 ft contours run 606 to 632 with index lines at 610, 620 and 630; TR-1 lies at about 629 to 633 ft and TR-2 at about 611 to 620 ft.
   - The work **agrees**
8. Transect end labels on Figure 5: T1-01/T1-26, T2-01/T2-26, T3-01/T3-26, T4-01/T4-22, T5-01/T5-18, T6-01/T6-05. Proposed design (C- layers) is left off all figures.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
