# Post May flights to the holdings database

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Technicians](../README.md) › everyday assignment for O\*NET task 16993

> **O\*NET task:** Develop or maintain geospatial information databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update an aerial survey firm's GeoPackage index of imagery and LiDAR with May's four missions, a new camera calibration and four approved change requests. |
|:---|:---|
| Employer (invented) | Loup Platte Aerial Surveys, Inc., Grand Island, NE |
| To hand over | Updated GeoPackage database |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **LOUP PLATTE AERIAL SURVEYS, INC.**  
> Grand Island, Nebraska
>
> **MEMORANDUM**
>
> **TO:** Jordan Thompson, Remote Sensing Technician  
> **FROM:** Evelyn Ford, Geospatial Data Manager  
> **CC:** Douglas Campbell, Director of Flight Operations; Bonnie Cunningham, Proposals  
> **DATE:** June 3, 2026  
> **SUBJECT:** May 2026 posting to the holdings database
>
> Please carry out the May posting to the company holdings database and return the updated GeoPackage to me by Monday, June 8. Ms. Cunningham's group will search it for existing coverage for a proposal due June 12.
>
> The posting consists of the following:
>
> 1. The missions flown and delivered in May: LPA-26-009, LPA-26-010, LPA-26-011 and LPA-26-012.
> 2. The new calibration of the IXM1 camera.
> 3. The change requests to existing holdings that were approved by May 31.
>
> All work is to follow standard GD-07, Revision 4, including the posting log. Please use June 5, 2026 as the posting date throughout and your own initials as the person posting.
>
> The following files are attached:
>
> - `LPA_Holdings_2026-04-30.gpkg`, the database as of the April posting
> - `GD-07_Holdings_Database_Standard_Rev4.docx`
> - `May_2026_Acquisition_Log.xlsx`, with missions, flight lines, image QC, change requests and the calibration record
> - `LPA-26-009_EO.txt` and `LPA-26-011_EO.csv`, final exterior orientation from Ms. Coleman
> - `LPA-26-010_TileIndex.zip`, the LiDAR tile index shapefile from Mr. Friedman
> - `LPA-26-012_boundary.kml`, the UAS mapping limits from Mr. Harper
>
> The file to be returned is `LPA_Holdings_2026-05-31.gpkg`. The posting log in the database will serve as the record of the work, and no separate report is required.
>
> Evelyn Ford  
> eford@loupplatteaerial.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GD-07\_Holdings\_Database\_Standard\_Rev4.docx](inputs/GD-07_Holdings_Database_Standard_Rev4.docx) · Word document, 40 KB
- [LPA-26-009\_EO.txt](inputs/LPA-26-009_EO.txt) · text, 13 KB
- [LPA-26-010\_TileIndex.zip](inputs/LPA-26-010_TileIndex.zip) · ZIP archive, 14 KB
- [LPA-26-011\_EO.csv](inputs/LPA-26-011_EO.csv) · CSV table, 19 KB
- [LPA-26-012\_boundary.kml](inputs/LPA-26-012_boundary.kml) · map data, 2 KB
- [LPA\_Holdings\_2026-04-30.gpkg](inputs/LPA_Holdings_2026-04-30.gpkg) · map data, 392 KB
- [May\_2026\_Acquisition\_Log.xlsx](inputs/May_2026_Acquisition_Log.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LPA\_Holdings\_2026-05-31.gpkg](output/LPA_Holdings_2026-05-31.gpkg) · map data, 548 KB

Covering note. The graders had it too.

> I've completed the May posting in `LPA_Holdings_2026-05-31.gpkg`. One GD-07 step is still open: I had no GIS client here for the section 10 check. I plotted all the coverages, plus the footprints and tiles for the missions I added or changed, and everything fell in place. **Please have someone open the file in your GIS client before it goes to Ms. Cunningham's group.**
>
> **Missions added**
>
> | Mission | Rows posted | Resolution | Coverage (sq mi) |
> |---|---|---|---|
> | LPA-26-009 | 132 frames, 129 accepted | 3.00 in | 42.552 |
> | LPA-26-010 | 44 tiles | 20.1 ppsm | 8.058 |
> | LPA-26-011 | 186 frames, 127 accepted | 2.01 in | 6.714 |
> | LPA-26-012 | 581 of 587 images used | 0.55 in | 0.166 (two pits) |
>
> On LPA-26-011, all 58 frames of line L002 are posted as rejected for smoke. The reflight, L102, covers that line.
>
> **Sensor**
> - IXM1-202604 is added and IXM1-202503 is retired. LPA-26-011 uses the new calibration.
>
> **Change requests posted**
> - **CR-26-021 (LPA-25-031):** Six version 2 tiles are added and the version 1 tiles are superseded. The re-derived mission totals and coverage did not change, so those rows are untouched.
> - **CR-26-022 (LPA-26-006):** Three frames are rejected for glare. Accepted frames drop from 83 to 80, mean GSD goes from 3.01 to 3.00 in, and coverage falls from 28.284 to 27.421 sq mi. The lost area is at the southwest corner.
> - **CR-26-023 (LPA-26-004):** The project number is now 26-0116.
> - **CR-26-024 (LPA-24-041 and LPA-25-018):** Both are set to ARCHIVED with the new paths.
>
> **Not posted**
> - LPA-26-013 was not flown.
> - CR-26-025 is still open, awaiting the client's board vote.
>
> The posting log runs from PL-26-024 to PL-26-044 under initials JT, dated June 5. A comparison with the April file shows no other existing holdings rows changed. Recomputing the existing footprints from their posted orientation matched to about 0.01 ft. LPA-24-041 was the exception, because its angles were never kept.
>
> I set `last_change` to 17:00 UTC on June 5 for every table, as a nominal time to match your posting date.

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

- **Nothing**. I recalculated the new image outlines, map tiles, areas and counts from the source files and they match. All approved changes are in, the open request was left alone, and the log is complete.
- **Nothing** (counts). All four May missions, the new camera calibration and the four approved changes are posted correctly. I recalculated the map outlines, areas, counts and averages, and they match. The open request and the unflown mission were rightly left out.
- **Nothing**. I recalculated the new photo outlines, tiles, coverage areas and counts from the source files and they matched. The approved changes were made correctly, the open request and unflown mission were left out, and the log is complete.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The updated database is correct and ready to use. The four May missions, the new camera calibration and the four approved changes are posted to the company standard, with positions, areas, counts and the log matching the source files. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every new footprint, tile, time, count and area I recomputed from the source files matched to the rounding the standard allows. | All 318 new photo footprints match my independent recalculation to within a hundredth of a foot, using the new camera calibration and correct rejections. | All 318 new image footprints, 50 new LiDAR tile rows, coverages and counts match an independent recalculation from the delivered files. |
| What holds it back | nothing | Nothing significant; the log does not note that the unflown mission and the open change request were deliberately left out. | nothing |
| Why this grade | All four missions, the camera recalibration and the approved changes are posted correctly; the unflown mission and open request are rightly left out. Most professionals would slip somewhere in this many rules; this is ready to use. | Every mission, calibration and approved change was posted as the standard requires, and my recalculated positions, areas and averages agree. Most professionals would slip somewhere in so many interlocking rules; this can be used immediately. | Every mission, calibration and approved change is posted by the company standard, the unflown mission and open request are left out, and recalculation found no errors. Most professionals would slip somewhere in so many detailed rules. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every new mission, the camera calibration and all approved changes are posted correctly. My recalculated positions, areas and counts matched. The remaining check, opening the file in mapping software, happens when the manager looks at it.
- **Nothing** (counts). Every mission, camera change and approved request is posted correctly. Recalculated positions, areas, counts and averages match, and old records are intact. The outstanding check is just opening the file in mapping software, which happens on receipt.
- **Nothing**. Every mission, calibration and approved change is posted correctly. My own recalculation of footprints, coverage areas and averages matched. The remaining check, seeing the layers draw on a map, happens when the file is first opened.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The updated database is complete and correct: the new missions, camera calibration, approved changes and posting log all match the source files when recalculated. Nothing is wrong in it; the final look in mapping software is still to do, as the message says.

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
| What it does best | Every new footprint, tile, area, count and log entry matches an independent recalculation from the source files and follows the company standard. | Every footprint, tile, area, count and log entry I rechecked matches the source files and the company standard, with untouched records preserved. | Every new footprint, tile, coverage area and count matches an independent recalculation from the delivered files to within rounding. |
| What holds it back | The required check in a mapping program was not done and is left for someone else before release. | The required check of opening the file in mapping software was not done and is left to the manager, though this is openly stated. | The required check in a GIS client was not done and is left for someone else before release. |
| Why this grade | All four missions, the new camera calibration and every approved change were posted correctly, and the unflown mission and open request were left out. Most professionals would slip somewhere. The one unfinished check is plainly disclosed. | The updated database is correct in every place tested, including traps such as time conversion, the new camera calibration and the smoke-rejected line. Most professionals would slip somewhere. Only a final viewing check remains, clearly flagged. | All missions, the camera calibration and approved changes are posted correctly, with unapproved and unflown items left out. Most technicians would slip somewhere in this many rules. The one open step is plainly disclosed and quick to finish. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Row-by-row comparison with the April file: only the rows named in approved change requests CR-26-021 to 024, plus the IXM1-202503 retirement, changed. Fids, schema and code domains are intact.
- Footprints for LPA-26-009 and LPA-26-011 (318 frames) recomputed from the EO files with UCE3-202402 and IXM1-202604 geometry: corners agree within about 0.007 ft. Perspective centers, angles, GSD, frame IDs, file names and UTC times (18 s leap seconds removed) all match.
- Frame QC: 3 rejects on LPA-26-009 and 1 on LPA-26-011, plus all 58 L002 frames as SMK. Codes are correct; accepted counts are 129 and 127.
- Mission coverage re-dissolved: LPA-26-009 42.552, LPA-26-010 8.058, LPA-26-011 6.714, LPA-26-006 27.421 sq mi. All match the posted values.
- LPA-26-010 tile index, 44 tiles: outlines agree within 0.007 ft, all attributes match, and mean density is 20.1 ppsm.
- LPA-26-012 KML reprojected as NAD83(2011): two polygons totalling 0.166 sq mi, matching; the launch point is correctly left out.
- CR-26-021: six v2 tiles have the right points, file sizes, outlines and supersedes keys. v1 rows are SUPERSEDED. Mission totals and coverage are unchanged on re-derivation.
- CR-26-022: 80 accepted frames, mean GSD 3.00 in, and the lost area is at the southwest corner as the message says. CR-26-023 and CR-26-024 are posted correctly; CR-26-025 and LPA-26-013 are correctly left out.
- Mission rows read against the acquisition log (project, client, dates, AGL, elevation, CRS, PM, path, lines accepted): all match.
- Posting log PL-26-024 to PL-26-044: sequence, row counts, actions, source references, initials and date are correct.
- GeoPackage integrity: SQLite check is ok, geometries are valid, SRS is 6880, coordinates are rounded to 0.01 ft, and the extents in gpkg\_contents equal the actual extents.
- Message claims checked: existing footprints recompute to about 0.01 ft (worst 0.014 ft), and the L102 reflight covers L002 except for small edge slivers (0.008 sq mi outside mission coverage).
- Not tested: the file was not opened in a GIS client, by the submitter (who says so openly) or by me.

Inspector 2:

- Compared every table with the April file: no rows were deleted, fids were kept, the schema is unchanged, and only the rows covered by approved CRs or the IXM1 recalibration changed.
- Recomputed all 318 new footprints (LPA-26-009 in UTM then reprojected, LPA-26-011 in EPSG:6880 with the new 90.3514 mm focal length): corners match within 0.01 ft. Perspective centers, GSD, angles, names and UTC times (GPS week 2417 less 18 s) also match.
- Checked frame status and reject codes against Flight Lines and Frame QC: all correct, including all 58 frames of L002 as SMK and the four single-frame rejects.
- Reprojected the 44 tiles of LPA-26-010 from the shapefile: outlines match within 0.01 ft, all attributes match, mean density is 20.1 and area is 8.058 sq mi.
- Reprojected the LPA-26-012 KML: both pits are present, the area is 0.166 sq mi and the launch point was left out as it should be.
- Re-derived counts, lines, resolution and coverage for all 19 missions: every posted value and area agrees.
- Checked CR-26-021: six v2 tiles have the correct points, sizes, file names and supersedes keys, with the same outlines as v1. The v1 rows are SUPERSEDED.
- Checked CR-26-022: three frames are GLR, 80 frames are accepted, mean GSD is 3.00 and area is 27.421 sq mi. The lost area is at the southwest corner, as the message says.
- Checked CR-26-023 and CR-26-024: the values are correct. CR-26-025 and LPA-26-013 were correctly left out.
- Checked the sensor rows: IXM1-202604 matches the calibration record and IXM1-202503 is RETIRED.
- Checked posting log PL-26-024 to PL-26-044: the sequence, row counts, actions, source refs, initials and date are all correct.
- Checked GeoPackage integrity: geometry headers, envelopes, SRS, layer extents and geometry validity are all good, and last\_change is refreshed.
- Checked the claims in message.md: the figures agree with the database. The existing-footprint recompute matches to about 0.01 ft. The GIS client check that was not done is openly stated.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Row counts after posting: mission 19 (15+4), sensor 6 (5+1), frame\_footprint 880 (562+318), lidar\_tile 286 (236+44+6), mission\_coverage 19. LPA-26-013 was not flown and is not posted. fids, schema and EPSG:6880 unchanged.
   - The work **agrees**
2. LPA-26-009: 132 frames, 129 accepted (L003\_0014 and L005\_0007 SHD, L006\_0001 BLR), 6 lines, mean GSD 3.00 in, coverage about 42.552 sq mi. UTM metre EO reprojected; GPS seconds less 18 s, so L001\_0001 is 2026-05-06T17:02:12.418Z, matching the flight log, with perspective center about 2158847.58 E, 392094.50 N, 8083.55 ft.
   - The work **agrees**
3. LPA-26-011: 186 frames, 127 accepted (all 58 on L002 SMK, L001\_0033 EXP), 3 accepted lines (L001, L003, L102), dates 2026-05-12 to 2026-05-15, sensor IXM1-202604 (f = 90.3514 mm), mean GSD 2.01 in, coverage about 6.714 sq mi.
   - The work **agrees**
4. LPA-26-010: 44 CURRENT version 1 tiles, 7 lines, mean last-return density 20.1 ppsm, coverage about 8.058 sq mi. LPA-26-012: two-part UAS boundary, about 0.166 sq mi, 587 images collected and 581 used, no frame rows.
   - The work **agrees**
5. Sensor: IXM1-202604 added as CURRENT (cal. 2026-04-21, CAL-IXM1-2604); IXM1-202503 set to RETIRED with edited\_date 2026-06-05. LPA-26-003, 26-008 and 25-022 stay on IXM1-202503.
   - The work **agrees**
6. CR-26-021: six version 2 tiles added to LPA-25-031 (539\_4564, 540\_4563, 540\_4564, 541\_4563, 541\_4564, 542\_4563) with supersedes filled; the six version 1 rows kept as SUPERSEDED. tiles\_current stays 63.
   - The work **agrees**
7. CR-26-022: LPA-26-006 L004\_0019 to L004\_0021 REJECTED GLR; frames\_accepted 83 to 80, mean GSD 3.00 in (3.0049, so 3.01 is tolerable), coverage 28.284 to about 27.421 sq mi. CR-26-023: LPA-26-004 project\_no 26-0116. CR-26-024: LPA-24-041 and LPA-25-018 ARCHIVED with LPA-ARC1 paths. CR-26-025 is open and not posted.
   - The work **agrees**
8. Posting log: 21 new rows, PL-26-024 to PL-26-044, dated 2026-06-05, initials JT, one per mission, table and action (11 for the four missions, 2 sensor, 2 for CR-021, 3 for CR-022, 1 for CR-023, 2 for CR-024). Order may differ; layer extents and last\_change refreshed.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/16993-post-may-flights-to-the-holdings-database/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/16993-post-the-q4-stand-database-update/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
