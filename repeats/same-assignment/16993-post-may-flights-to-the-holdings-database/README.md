# Post May flights to the holdings database

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16993 of [Remote Sensing Technicians](../../../jobs/19-science/19-4099.03-remote-sensing-technicians/README.md)

> **O\*NET task:** Develop or maintain geospatial information databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/19-science/19-4099.03-remote-sensing-technicians/16993-everyday-post-may-flights-to-the-holdings-database/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Update an aerial survey firm's GeoPackage index of imagery and LiDAR with May's four missions, a new camera calibration and four approved change requests. |
|:---|:---|
| Employer (invented) | Loup Platte Aerial Surveys, Inc., Grand Island, NE |
| To hand over | Updated GeoPackage database |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

Covering note. The graders did not see it.

> Ms. Ford,
>
> The May posting is finished except for one release check. `LPA_Holdings_2026-05-31.gpkg` still has to be opened in a GIS client (GD-07 section 10) before you issue it, because I have no GIS client on this machine. I plotted the May missions, the two holdings whose frames or tiles changed, and all mission coverages from the finished file. They fall in place, and the file passes its integrity check.
>
> **Missions added**
>
> | Mission | Rows | Resolution | Coverage (sq mi) |
> |---|---|---|---|
> | LPA-26-009 | 132 frames, 129 accepted | 3.00 in | 42.552 |
> | LPA-26-010 | 44 tiles | 20.1 ppsm | 8.058 |
> | LPA-26-011 | 186 frames, 127 accepted | 2.01 in | 6.714 |
> | LPA-26-012 | Boundary in two parts, east and west pits | 0.55 in | 0.166 |
>
> On LPA-26-011, all of L002 is rejected for smoke, and its reflight L102 covers the gap.
>
> **Camera:** IXM1-202604 is added and used for LPA-26-011. IXM1-202503 is retired.
>
> **Change requests posted**
> - **CR-26-021 (LPA-25-031):** Six version 2 tiles are added and the version 1 tiles are superseded. The mission's tile count, density and coverage did not change, so I left its mission and coverage rows alone.
> - **CR-26-022 (LPA-26-006):** Three frames are rejected for glare. Accepted frames are now 80 and resolution is 3.00 in.
> - **CR-26-023 (LPA-26-004):** The project number is now 26-0116.
> - **CR-26-024 (LPA-24-041 and LPA-25-018):** Both are marked ARCHIVED with their new paths.
>
> **Not posted:** LPA-26-013 has not been flown, and CR-26-025 is still open. LPA-26-001 therefore still carries the client's current name.
>
> **For Ms. Cunningham's search**
> - LPA-26-006 coverage dropped from 28.284 to 27.421 sq mi. The loss is in the southwest corner of the block.
> - LPA-26-009 has a notch at its southeast corner, where the first frame of L006 was rejected for blur.
>
> The log entries are PL-26-024 through PL-26-044, dated 2026-06-05 and initialed JT. The `last_change` field needs a time as well as a date, so I used 17:00 UTC on June 5 for every table.
>
> Jordan Thompson

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All four missions, the new camera calibration and the approved changes are posted correctly. Recalculated positions, outlines, areas and counts match the source files, the open request was left alone, and the posting log is complete.
- **Nothing** (counts). All four May missions, the new camera calibration and the four approved changes are posted correctly. Recalculated image outlines, coverage areas and counts matched, the open request was left alone, and the log is complete.
- **Nothing**. I recalculated every new photo outline, map tile, coverage area and summary figure from the source files, and all matched. Only the approved changes were made, older records are intact, and the log is complete.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The May update is complete and correct. The four new missions, the camera calibration and the approved changes match the source files, recalculated image outlines and areas agree, and unflown or unapproved items were left out. No mistakes were found, so it can be used.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | All 318 new photo footprints, 50 LiDAR tile rows and every coverage area match an independent recalculation to about a hundredth of a foot. | All 318 new image footprints, 50 new LiDAR tile rows and the recalculated coverage areas match an independent recalculation to about a hundredth of a foot. | All 318 new image footprints, 50 tile rows, coverages and mission figures match an independent recalculation from the delivered source files. |
| What holds it back | nothing | Mission remarks are blank, so the rejected and reflown line on the highway job shows only in the frame records. | It does not say whether the required check in a mapping program was done, though nothing in the file appears out of place. |
| Why this grade | Every mission, camera calibration and approved change is posted correctly, and the unflown mission and unapproved request are left out. Most professionals would slip somewhere in the geometry, time conversion or log; this can be used as is. | Every mission, calibration and approved change was posted correctly, and the unflown mission and unapproved request were left out. Dates, areas, counts and the log all check out. Most professionals would slip somewhere in this much detail. | Every mission, calibration and approved change was posted correctly, and the unflown mission and unapproved request were left out. Positions, areas, counts and log entries all check out, where most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- File integrity and schema: integrity\_check returns ok, the schema is unchanged, all 7 tables are present, and every layer opens in pyogrio/GDAL in EPSG:6880 with the right row counts
- Row-by-row comparison with the April file: no rows deleted, fids kept, and only the rows covered by approved change requests or the IXM1 recalibration changed
- LPA-26-009: all 132 frames recomputed from the EO file (GPS week 2417 less 18 s, 6343 to 6880, metres to ftUS). Times, perspective centers, angles and GSD all match; footprints agree within 0.01 ft
- LPA-26-011: all 186 frames recomputed with the new 90.3514 mm focal length. All fields match and footprints agree within 0.01 ft
- Rejects: 009 has L003\_0014 SHD, L005\_0007 SHD and L006\_0001 BLR; 011 has all 58 L002 frames SMK and L001\_0033 EXP. These match the QC sheets
- LPA-26-010: 44 tiles match the index shapefile in every attribute; outlines agree within 0.01 ft; mean density 20.098 is posted as 20.1
- LPA-26-012: both KML pits are in the coverage and the launch point is left out; area 0.166 sq mi and 587/581 images are correct
- Mission rows 009 to 012: client, project, sensor, dates, AGL, elevation, CRS, lines accepted (6/7/3/null), counts and resolution all match the log and the recomputation; 013, not flown, is correctly left out
- Coverage: dissolved areas recomputed for all FRAME and LIDAR missions and match the stored values (009 42.552, 010 8.058, 011 6.714, 006 27.421)
- CR-26-021: six v2 tiles added with the listed figures, the same outlines and supersedes filled in; the v1 rows are set to SUPERSEDED
- CR-26-022: three frames rejected GLR; LPA-26-006 rederived to 80 accepted, 3.00 in and 27.421 sq mi
- CR-26-023 and CR-26-024 applied correctly; the open CR-26-025 is correctly not applied
- Sensor: IXM1-202604 added with the calibration values, and IXM1-202503 set to RETIRED with its edited\_date
- Posting log: PL-26-024 to PL-26-044 run in sequence, and the actions, row counts, source refs, JT initials and 2026-06-05 date are all correct
- gpkg\_contents: extents match the true layer bounds and last\_change is refreshed

Inspector 2:

- Compared every row of the April and May files: no rows deleted, fids kept, schema and code\_domain unchanged, and only the rows covered by approved changes were edited.
- Recomputed all 318 new footprints (132 for LPA-26-009, 186 for LPA-26-011) from the EO files: corners agree within 0.01 ft. LPA-26-011 uses the new 90.3514 mm focal length.
- Checked the footprint method against existing angle-bearing frames in EPSG:6880 missions: it reproduces them within 0.013 ft.
- Perspective centers, angles, GSD, frame IDs, file names and UTC times (18 s leap seconds removed from GPS time) all match the sources.
- Frame QC matches the log: 3 single rejects on LPA-26-009; all 58 frames of L002 (SMK) plus L001\_0033 (EXP) on LPA-26-011. Accepted counts are 129 and 127.
- LPA-26-010: all 44 tiles match the shapefile attributes and the reprojected outlines. Mean density is 20.1 ppsm.
- LPA-26-012: both KML pit polygons are present, launch point excluded, read as NAD83(2011). Area is 0.166 sq mi.
- LPA-26-013 (not flown) and CR-26-025 (open) were correctly left out.
- CR-26-021: six v2 tiles match the sheet, outlines are identical to v1, supersedes is filled in and the v1 rows are SUPERSEDED.
- CR-26-022: three frames rejected GLR. LPA-26-006 re-derives to 80 accepted frames, 3.00 in and 27.421 sq mi.
- CR-26-023 and CR-26-024: project number, archive paths, ARCHIVED status and edited dates are correct.
- IXM1-202604 row matches the calibration record, and IXM1-202503 is RETIRED with an edited date.
- Re-dissolved coverage for all frame and LiDAR missions: areas and shapes match the stored rows, and all geometries are valid.
- Posting log PL-26-024 to PL-26-044: sequence, actions, row counts, source refs, date and initials are correct and account for every change.
- gpkg\_contents extents equal the true layer extents, last\_change is refreshed, the SRS is 6880 throughout, coordinates are stored to 0.01 ft and the SQLite integrity check passes.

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
