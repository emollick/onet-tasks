# Update the Peck Hollow year-end stand map

[All jobs](../../../README.md) › [Science](../../README.md) › [Forest and Conservation Technicians](../README.md) › everyday assignment for O\*NET task 21061

> **O\*NET task:** Map forest tract data using digital mapping systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a 512-acre Massachusetts forest tract's digital stand layer up to date from GPS tracks and cruise plots, then produce the printed stand map and acreage change sheet. |
|:---|:---|
| Employer (invented) | Fort Hill Timberland Management, LLC, Boston, MA |
| To hand over | Updated GeoPackage, 11x17 stand map PDF, and one-tab Excel acreage change sheet |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER INV-2026-0418**  
> **Queue:** Inventory & Mapping  
> **Opened:** Fri 12/11/2026, 11:52 AM  
> **Requested by:** Melissa Johnston, Inventory & Mapping  
> **Tract:** MA-014 Peck Hollow, Colrain MA  
> **Needed by:** Wed 12/16, noon  
> **Subject:** Peck Hollow year-end stand map
>
> Between calls, so short. Peck Hollow is the last tract without a YE2026 stand map. Please bring the stand layer up to date with what happened out there this year and make the new map.
>
> This year's changes are two closed harvest jobs, a new spur and landing, a beaver pond, and a re-cruise of stand 2. Jose walked all of it. His email tells you which track is which. Richard's closeout log has the jobs. Follow MS-07 for line work, stand numbers, type codes and the sheet layout.
>
> I need three files back:
>
> 1. **PeckHollow_YE2026.gpkg**: last year's GeoPackage carried forward with this year's edits, all layers
> 2. **PeckHollow_StandMap_YE2026.pdf**: the 11x17 stand map
> 3. **PeckHollow_AcreChange_YE2026.xlsx**: the one-tab acreage change sheet
>
> The map goes to Vikram Owens for the appraiser's year-end package, and he'll print it, so it has to read on paper. The acre sheet goes to Fatima Ortiz for depletion. The acres have to be the same in all three.
>
> Date the map 12/16/2026, prepared by Inventory & Mapping. I'm in budget meetings through Tuesday, so just attach everything here when it's done.
>
> Thx, MJ
>
> **Attachments**
> - PeckHollow_YE2025.gpkg
> - PeckHollow_GPS_Fall2026.gpx
> - PeckHollow_Plots_2026.csv
> - Harvest_Closeout_Log_2026.xlsx
> - Tesfaye_field_notes_PeckHollow.eml
> - MS-07_Stand_Mapping_Standard_r3.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Harvest\_Closeout\_Log\_2026.xlsx](inputs/Harvest_Closeout_Log_2026.xlsx) · Excel workbook, 7 KB
- [MS-07\_Stand\_Mapping\_Standard\_r3.pdf](inputs/MS-07_Stand_Mapping_Standard_r3.pdf) · PDF, 8 KB
- [PeckHollow\_GPS\_Fall2026.gpx](inputs/PeckHollow_GPS_Fall2026.gpx) · GPX file, 76 KB
- [PeckHollow\_Plots\_2026.csv](inputs/PeckHollow_Plots_2026.csv) · CSV table, 8 KB
- [PeckHollow\_YE2025.gpkg](inputs/PeckHollow_YE2025.gpkg) · map data, 376 KB
- [Tesfaye\_field\_notes\_PeckHollow.eml](inputs/Tesfaye_field_notes_PeckHollow.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PeckHollow\_AcreChange\_YE2026.xlsx](output/PeckHollow_AcreChange_YE2026.xlsx) · Excel workbook, 10 KB
- [PeckHollow\_StandMap\_YE2026.pdf](output/PeckHollow_StandMap_YE2026.pdf) · PDF, 377 KB
- [PeckHollow\_YE2026.gpkg](output/PeckHollow_YE2026.gpkg) · map data, 400 KB

PeckHollow\_StandMap\_YE2026.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PeckHollow_StandMap_YE2026.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Melissa,
>
> I've finished the Peck Hollow year-end GeoPackage, 11x17 stand map and acre change sheet. The tract foots to 512.5 acres in all three, and every stand's type code and acres match across them.
>
> **What changed this year**
>
> | Stand | Type code | Acres | What happened |
> |---|---|---|---|
> | 2 | HK3A to HH3B | 31.8 | Live hemlock is down to 42% of BA on the re-cruise. Lines are unchanged. |
> | 3 | OH3A | 51.0 to 42.8 | The south part was cut in 26-01. |
> | 6 | OR3A | 26.5 to 9.8 | Two parts are left: 7.1 ac south of the cut and the 2.7 ac vernal pool reserve. |
> | 7 | HH3B | 22.8 to 20.5 | Part was flooded by the beaver pond. |
> | 8 | NF-M | 6.5 to 3.1 | The south half was flooded by the beaver pond. |
> | 11 | NH3A | 43.7 to 40.8 | Group G3 came out as stand 23. The other four groups are under 2.0 acres, so they stay in. |
> | 21 (new) | OR4C | 24.4 | 26-01 shelterwood, 52 BA left. |
> | 22 (new) | NF-L | 0.7 | 26-01 landing. |
> | 23 (new) | NH1 | 2.8 | 26-02 group G3. |
> | 24 (new) | NF-W | 5.6 | Beaver pond. |
>
> The GeoPackage also has the new spur (524 ft), the six cut units, the pond as its own wetland, and structures ST-11 to ST-15.
>
> **For Fatima**
> - **Cut acres:** use 24.4 for 26-01 and 7.6 for 26-02. Richard's log estimates were 24 and 7.5.
> - **Stand 3:** it measures 42.5 acres but is carried at 42.8, because MS-07 has the largest stand take the rounding. Its acres out therefore read 8.2, though 8.4 were cut. The sheet notes this.
>
> **For Vikram**
> - The scale is 1 in. = 500 ft, so he should print at 100% on 11x17, not "fit to page." I checked it in gray and it reads.
>
> **Judgment calls to check**
> - **Reserve edge:** its east side runs 8 to 13 m inside the tract line. I kept Jose's track there, since it is a separate line from the boundary. Holding it to the tract line would move under 0.1 acre from stand 21 to stand 6.
> - **Stands layer:** it is now multipolygon, so stand 6 can be one record with two parts. Field names are unchanged.
> - **Point locations:** I set the iron pin on the surveyed corner, about 1 m from the GPS point. The gate, culvert and dam are set on their road or brook lines, all within 1 m.
> - **Edit dates:** records I changed are dated 12/11/2026. The map is dated 12/16 as you asked.
>
> **Older hemlock data:** stands 7 and 14 still carry 2015 cruise data. Given the adelgid losses in stand 2, their hemlock types and BA may be out of date, so you may want to tell Vikram.
>
> Files are in output/:
> - PeckHollow_YE2026.gpkg
> - PeckHollow_StandMap_YE2026.pdf
> - PeckHollow_AcreChange_YE2026.xlsx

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

- **Nothing**. Acres agree across all three files, stands fit the tract without gaps, and type codes match the field plots. The swapped contour label in the legend misleads nobody, because elevations are printed on the thick lines.
- **Nothing** (counts). Acres agree across all three files, and the new lines and forest types match the field data. The one slip, a legend label listing contour spacings in reverse order, misleads nobody because elevations are printed on the map.
- **Nothing**. Acres agree across all three files, stands cover the tract without gaps, and codes match the field plots. The swapped contour label in the legend misleads nobody, because the main contours carry their elevations on the map.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The map legend shows the thick contour line above the thin one, but the label reads "20 / 100 ft". Thick lines are the 100-foot contours, so it should read "100 / 20 ft". The elevations printed on the map make this clear. *(layout or craft)*

The verdict: The map, data file and acreage sheet agree with each other, total 512.5 acres, and handle every 2026 change correctly under the company standard. The only flaw is a harmless legend slip: the two contour samples are in the opposite order to their label.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every stand split, type code and acre figure follows the mapping standard, and acres match at 512.5 across the map, database and spreadsheet. | Stand lines, type codes and acres follow the mapping standard exactly and agree across the map, the GeoPackage and the acreage sheet. | Acres match across the map, data file and change sheet, and every stand-numbering, reserve, pond and small-opening rule was applied correctly. |
| What holds it back | The legend's contour label lists 20 and 100 feet in the opposite order to the line samples. | The map legend lists the contour intervals in the wrong order beside the thick and thin line samples. | The map legend gives the contour label in the wrong order, and the legend box and a few small map labels are tight. |
| Why this grade | All three files are ready to send. The tricky rules on small openings, the uncut reserve, dead trees and rounding were handled correctly and explained. The only slip is a swapped legend label that misleads nobody. | All three files are ready to use. The tricky rules on reserves, small openings, dead trees and rounding were handled correctly, acres match everywhere, and the map reads in gray. The only flaw is a harmless legend label. | All three files are ready to send. Stands cover the tract without gaps, totals agree at 512.5 acres, and the tricky rules were handled correctly. Most professionals would slip on at least one; here only a legend label is off. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Acres and forest types match my recalculation and agree across all three files. The map reads on paper. Faint elevation lines in one dark stand, only when printed gray, would not change what the appraiser or accountant does.
- **Nothing** (counts). Acres agree across the map, data file and sheet, and the field changes follow the company standard. Faint elevation lines in one dark area, only when printed gray, would not affect the appraiser's or accountant's use.
- **Nothing**. Acres agree across all three files, and the stand types match the field plots. Faint height lines in one dark stand when printed gray would not change the appraisal or the depletion figures.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Printed in gray, the elevation contour lines disappear inside stand 14, the darkest area on the map. The mapping standard asks for a sheet that reads in gray, and the message says it does. Stand labels, boundaries and acres still read clearly. *(layout or craft)*

The verdict: The map, data file and acreage sheet are accurate and agree at 512.5 acres, with every harvest, pond and stand change handled by the company standard. The only flaw is cosmetic: contour lines vanish in one dark stand when printed in gray.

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
| What it does best | Every stand's type and acres agree across the map, data file and acre sheet, and the mapping standard's tricky rules are applied correctly. | Applies the mapping standard's tricky rules correctly, and the acres and type codes agree across the map, database and acre sheet. | Every stand's acres and type code agree across the map, data file and change sheet, and the company mapping standard's tricky rules are applied correctly. |
| What holds it back | Contour lines vanish in the darkest stand when printed in gray, though the message says the map reads in gray. | Contour lines fade out in the darkest stand when printed in gray, though the message says the gray print was checked. | Printed in gray, the contour lines vanish inside dark stand 14, though the message says the gray print was checked and reads. |
| Why this grade | All three files are ready to use and agree at 512.5 acres. Stand splits, type codes and numbering follow the company standard, rounding is explained, and the message flags outdated hemlock data. Only a small gray-print flaw was found. | All three files are ready to use, with acres that agree and total correctly. It handles the uncut reserve, small openings and pond by the rules, and explains its judgment calls. The only flaw found is faint contours in gray. | All three files are ready to use, the acres agree everywhere, and the hard rules on reserves, small cuts, dead trees and rounding were followed. The only confirmed flaw is faint contours in one dark area. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Projected every GPX track to EPSG:26986 and recomputed acres. Unit A, reserve, landing, G1 to G5 and the pond all match the records (24.4, 2.7, 0.7, 0.7/1.1/2.8/1.3/1.7, 5.6).
- Checked stand topology: no gaps, overlaps or invalid polygons. Stands union to the tract at 512.47 ac, carried acres sum to 512.5, and stand 3 (the largest) takes the +0.3 rounding under MS-07 sec. 5.
- Checked the MS-07 2.1 hold-line rule. The 26-01 perimeter is held to the tract line and East Haul Road, the pond is held to the old swamp edge within 10 m, and new lines follow the GPS.
- Recomputed the plot summaries. Stand 2 is 86.7 BA, 42% hemlock, so HH3B. Stand 21 is 52 BA, 60% red oak, large sawtimber, so OR4C. G3 is 5 BA, so NH1. Dead trees are excluded and no-tally plots are counted.
- Checked stand numbering and records: 21 to 24 are in the right order, number 9 is not reused, and the required fields, notes, treatment years and edit dates are filled in.
- Checked the other layers. Spur R3 is 524 ft and tied to East Haul Road, wetlands W1 and W2 do not overlap, ST-11 to ST-15 match the waypoints, and untouched layers are identical to YE2025.
- Checked GeoPackage integrity, spatial indexes, feature counts and SRS IDs: all good.
- Recalculated the acreage workbook. Every row, both totals, the in/out balance (33.5 each) and the type block foot to 512.5 in both years.
- Compared type codes and acres for all 23 stands across the GeoPackage, map table and workbook: all agree.
- Measured the map PDF: 11x17 vector, true 1:6,000 scale, correct bar scale, MS-07 fill colors, and all required title block and sheet elements present.
- Viewed the map enlarged and in gray: labels, hatching, leader and tables are readable.
- Checked the statements in the message (acres, judgment calls, offsets, 2015 cruise dates) against the files: they hold.

Inspector 2:

- Projected all GPX tracks to EPSG:26986 and rebuilt their areas: the reserve (2.7 ac), landing (0.7), groups G1 to G5 (0.7, 1.1, 2.8, 1.3, 1.7) and spur (524 ft) all match the work.
- Job 26-01: the GPS cut line is held to the tract line on the east and to the haul road and stand line on the west. Net of landing and reserve it is 24.42 ac, with 8.42 from stand 3 and 16.00 from stand 6. This matches.
- Beaver pond: held to the old swamp edge where the track follows it. It measures 5.645 ac, with 2.26 from stand 7 and 3.39 from stand 8. The wetland polygons match stands 8 and 24 and do not overlap.
- Stands layer topology: it covers the tract exactly, with no gaps or overlaps. The tract boundary is unchanged, and only stands 3, 6, 7, 8 and 11 changed shape.
- Plot data recalculated. Stand 2: 87 BA live, 42% hemlock, HH3B. Stand 21: 52 BA with A-07 counted, 60% red oak, OR4C. Stand 23: 5 BA, NH1. All are correct.
- Stand numbering 21 to 24 follows MS-07 section 3: job order, landing after its cut stand, pond last, and retired number 9 not reused.
- Rounding: with stand 3 at its measured 42.5 the stands sum to 512.2. Carrying +0.3 on stand 3, the largest stand, follows MS-07 section 5 and is disclosed.
- GeoPackage records: fields, notes, dates, harvest units, road R3, wetlands and ST-11 to ST-15 were checked against the email, log and MS-07 section 6. All nine layers are present, feature counts are right and the file passes its integrity check.
- New structures sit within about 1 m of their GPS waypoints, on the road, brook or surveyed corner as the message says.
- Acre sheet: formulas and both blocks were recalculated. Acres out and acres in are both 33.5, and both years foot to 512.5. Stand codes and acres agree across the GeoPackage, map and sheet.
- Map PDF: one 11x17 vector page, and the tract measures exactly 1:6,000. The bar scale is correct, the stand fills use the MS-07 colors, and the title block and tables are complete.
- Map viewed at high zoom and in gray: labels, hatching, leader, roads, streams and contours can all be read, with no harmful overlaps.
- Reserve edge by the tract line: the track comes within 10 m for only about 39 m. Keeping the track is a defensible choice and is disclosed, and holding that stretch would move about 0.08 ac.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tract total does not change: 512.5 GIS acres in YE2025 and YE2026. There are 23 stands at YE2026, numbered 1-8 and 10-24, with 9 still retired. Stands have no gaps, overlaps or slivers, and the three files agree. Rounded stand acres come out about 0.3 short, and stand 3 (the largest) takes the difference.
   - The work **agrees**
2. Job 26-01 shelterwood becomes one new stand 21, about 24.4 ac (+/-0.4), type OR4C. It is the PERIM track held to the East Haul Road and the east tract line, less the 2.7 ac reserve and the 0.7 ac landing. About 8.4 ac comes from stand 3 and 16.0 ac from stand 6. Type is from plots A-01 to A-10: 52 live trees x BAF 10 / 10 plots = 52 sq ft BA (A-07, with no tally, counts), red oak 60%, 18 in. and up holds 28 of 52 trees.
   - The work **agrees**
3. The new landing is stand 22, NF-L, about 0.7 ac, from stand 6. The 2.7 ac vernal pool reserve stays in stand 6 as a second part. Stand 6 goes from 26.5 to about 9.8 ac (7.1 + 2.7) and stand 3 from 51.0 to about 42.5 ac before rounding, about 42.8 as reported. Both keep their types, OR3A and OH3A.
   - The work **agrees**
4. Job 26-02: only group G3 (about 2.8 ac) is over the 2.0 ac minimum. It becomes stand 23, type NH1: plot BA is 5 sq ft, so it is a regeneration stand with the closeout's expected regeneration. Stand 11 goes from 43.7 to about 40.8 ac and stays NH3A. G1 0.7, G2 1.1, G4 1.3 and G5 1.7 ac stay inside stand 11 and are recorded in harvest\_units only, so harvest\_units gains 6 records for 2026.
   - The work **agrees**
5. The beaver pond is stand 24, NF-W, about 5.6 ac (+/-0.3), held to the old swamp edge. About 3.4 ac comes from stand 8 (6.5 to 3.1 ac, NF-M) and 2.3 ac from stand 7 (22.8 to 20.5 ac). The wetlands layer gets an open water polygon and W1 is trimmed to about 3.1 ac.
   - The work **agrees**
6. Stand 2 is retyped from HK3A to HH3B with no line or acreage change (31.8 ac). From 9 plots, 78 live trees give 87 sq ft BA, hemlock is 33 of 78 (42%), and 12-16 in. holds the most BA (46 of 78). The 21 dead hemlock are left out.
   - The work **agrees**
7. Acres by type, YE2025 to YE2026: OR 63.5 to 71.2, HK 64.4 to 32.6, HH 22.8 to 52.3, OH 118.3 to 110.1, NH 93.5 to 93.4, NF-M 6.5 to 3.1, NF-W 0 to 5.6, NF-L 0 to 0.7. WP 35.6, WH 94.2 and SP 13.7 do not change. Allow a few tenths for line work.
   - The work **agrees**
8. Roads gains the gravel spur, about 510-525 ft, tied to the East Haul Road. Structures gains ST-11 to ST-15: the West Road gate, spur culvert, 26-01 landing, iron pin at the east jog, and beaver dam. The skid trail and job 26-03 (not started) are not mapped. The tract fits 11x17 at 1 in. = 500 ft or 660 ft, depending on table layout.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
