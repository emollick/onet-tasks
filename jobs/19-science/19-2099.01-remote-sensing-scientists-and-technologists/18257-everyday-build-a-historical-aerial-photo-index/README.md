# Build a historical aerial photo index database

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Scientists and Technologists](../README.md) › everyday assignment for O\*NET task 18257

> **O\*NET task:** Develop or build databases for remote sensing or related geospatial project information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a GeoPackage linking eight rolls of historical aerial photos, their scans and seven creekside sites, with footprints, site coverage and stereo pairs, plus a data dictionary. |
|:---|:---|
| Employer (invented) | Vandam Aerial Research LLC, New York, NY |
| To hand over | GeoPackage database and Word data dictionary |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marilyn Payne <mpayne@ferrislottenv.com>  
> **To:** Bruce Yoshida <byoshida@vandamaerial.com>  
> **Cc:** Duane Simpson <dsimpson@ferrislottenv.com>  
> **Date:** Wednesday, December 9, 2026, 8:52 AM  
> **Subject:** Westchester Creek: photo index database, need by Wed 12/16
>
> Bruce,
>
> The scans arrived fine. Now I need the index database that goes with them, covering all eight rolls, 1941 to 1996, and our seven sites. Right now we have a folder of TIFFs, a film log and a scan log, and nobody here can tell which frames show which site.
>
> Please send:
>
> 1. The database, as one GeoPackage (.gpkg)
> 2. A data dictionary for it (Word)
>
> Duane wrote up what it has to hold and how the calculated fields should work. Follow his sheet. How you lay out the tables is up to you, as long as it's properly relational and opens in ArcGIS Pro without any fixing on our end.
>
> Fatima Mendoza will be the main user. For any site she needs to see every frame that covers it, the best single frame from each roll, and where she has stereo. She starts reading photos January 4, and Duane wants time to load it before the holidays.
>
> Everything is attached. The two logs are the ones you sent with the November 20 delivery, unchanged. You don't need the TIFFs for this, the logs have it all.
>
> Bill it to the open PO, 26-0417-03.
>
> Marilyn
>
> Marilyn Payne  
> Project Manager  
> Ferris & Lott Environmental  
> Long Island City, NY
>
> Attachments:
> - FL_photo_index_requirements.docx
> - westchester_creek_sites.geojson
> - VAR_2026-118_film_log.xlsx
> - VAR_2026-118_scan_log.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FL\_photo\_index\_requirements.docx](inputs/FL_photo_index_requirements.docx) · Word document, 38 KB
- [VAR\_2026-118\_film\_log.xlsx](inputs/VAR_2026-118_film_log.xlsx) · Excel workbook, 21 KB
- [VAR\_2026-118\_scan\_log.csv](inputs/VAR_2026-118_scan_log.csv) · CSV table, 13 KB
- [westchester\_creek\_sites.geojson](inputs/westchester_creek_sites.geojson) · map data, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FL-26-0417\_data\_dictionary.docx](output/FL-26-0417_data_dictionary.docx) · Word document, 146 KB
- [FL-26-0417\_photo\_index.gpkg](output/FL-26-0417_photo_index.gpkg) · map data, 316 KB

FL-26-0417\_data\_dictionary.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FL-26-0417_data_dictionary.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FL-26-0417_data_dictionary.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Marilyn,
>
> The photo index database and its data dictionary are ready, built to Duane's sheet. The database holds all 8 rolls and cameras, 113 frames, 112 scans and the 7 sites.
>
> Fatima can work from three ready-made views:
> - **`frames_by_site`:** every frame that touches each site, oldest first, with the scan file to open.
> - **`best_frame`:** the best single frame per site per roll, 56 rows.
> - **`stereo_by_site`:** the stereo pairs per site per roll, 56 rows.
>
> **Please have Duane open it in ArcGIS Pro this week.** I don't have Pro here. The file passed a GeoPackage standards check and opens cleanly in GDAL, the library QGIS uses. I also recalculated every calculated field a second way, and the results matched. If a view misbehaves in Pro, tell me and I'll fix it.
>
> **What Fatima should know**
> - **WC-07, 1974:** no usable frame holds the whole site, so the best frame is empty and there is no stereo. Frame 0003 shows 75% of the site.
> - **WC-06, 1966:** Duane's rule gives zero stereo pairs because only one usable frame holds the whole site. Frames 0139, 0140 and 0141 together still cover all of it in stereo.
> - **WC-06, 1980:** the only stereo pair (219-220) holds the site by about 60 ft. The photo centers are only good to about 100 ft, so check that pair on the scans. The dictionary lists the other close calls.
> - **Best frames with flaws:** five of them have scratches, smoke or haze. The rule goes by distance to the site, not image quality. The film log remarks are in the view, so she can see where the problem falls.
>
> **What Duane should know**
> - **Stored values:** the calculated fields do not update if someone edits a frame, scan or site.
> - **Site polygons:** your GeoJSON doesn't name a datum, so I took it as NAD83. If it is WGS84, the sites shift by a few feet.
> - **1959 roll:** its camera has no calibration sheet, so scale and footprints use the nominal 8.25 in lens.
>
> Ten frames are marked not usable: five have cloud, two are torn or missing, and three are good but were not in the scan order. Scanning those three would add only one stereo pair (WC-07, 1987) and change no best frame.
>
> This goes on PO 26-0417-03.
>
> Files are in output/:
> - FL-26-0417_photo_index.gpkg
> - FL-26-0417_data_dictionary.docx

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

- **Nothing**. Recalculating every photo position, footprint, site match, best frame and stereo pair from the logs gave the same answers. The one wrong entry is an over-cautious note in the dictionary that changes no result.
- **Nothing** (counts). I recalculated every position, footprint, best photo and stereo pair from the logs, and all matched. The one slip is an unneeded caution about a single photo, which changes no result.
- **Nothing**. Recalculating from the logs gave the same positions, coverage, best photos and stereo pairs throughout. The one slip is an extra photo in a caution list, which changes no result and nothing anyone would do.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The dictionary's caution table says a 100 ft error in photo position could make frame VA66-04-0113 show all of site WC-07. The site overruns two edges of the photo, so it would take about 121 ft. The frame should not be listed. *(fact or figure)*

The verdict: The database is sound: every position, scale, coverage figure, best frame and stereo pair matched a fresh calculation from the logs, and the three requested views work. The only error is one frame wrongly listed in the dictionary's caution table, which changes no result.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Every position, footprint, coverage call, best frame and stereo pair matched an independent recalculation, despite mixed map datums, altitude units and rescanned files. | Every position, footprint, coverage call, best frame and stereo count matched an independent rebuild, despite mixed coordinate systems, altitude units and rescans. | Every mixed datum, altitude unit and rescan is handled correctly, so the site, best-frame and stereo views can be trusted and used straight away. |
| What holds it back | The table of borderline coverage calls wrongly lists one frame, and calculated values are stored, so later edits need a manual recalculation. | The caution table wrongly lists one frame as borderline, and footprints carry no roll, date or scale unless joined to another table. | One frame is wrongly listed in the caution table, and calculated results are stored, so later edits will not update them. |
| Why this grade | The database is correct throughout, its links hold, and the three ready-made views answer the user's questions directly. The dictionary explains every field and flags which results are borderline. The one slip is harmless. | The database follows every rule, its links hold, and the three requested tables are built in. The dictionary explains each calculation and warns which results are borderline. The one slip is in an extra table and changes nothing. | The database follows the client's sheet fully, with sound keys and correct results despite tricky source data. The dictionary explains each calculation and flags doubtful calls. The only confirmed slip is one harmless line in a caution table. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every position, footprint, coverage figure, best frame and stereo pair from the logs, and all matched. The one wrong entry, in a list of cautions, changes no result. Duane's planned loading will show whether it opens in ArcGIS Pro.
- **Nothing** (counts). I recalculated every frame, footprint, coverage figure, best frame and stereo pair from the logs, and all matched. The one wrongly listed close call is a cautionary note that changes no result.
- **Nothing**. I recalculated every photo position, footprint, site match, best frame and stereo pair from the original logs, and all agreed. The one wrongly listed close call sits in a cautionary note and changes no result.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The dictionary's list of close calls says a 100 ft position error could make 1966 frame 0113 show all of site WC-07. The site overhangs two sides, so it would take about 121 ft. The frame should not be listed. *(fact or figure)*

The verdict: The database is complete and follows the client's rules: every scale, footprint, site coverage, best frame and stereo pair matched an independent recalculation. The only error is one photo wrongly included in the dictionary's list of borderline calls, which changes no result.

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
| What it does best | Every footprint, coverage figure, best frame and stereo pair checks out against the logs, despite mixed datums, units, altitude references and rescans. | It handles mixed datums, altitude units, rescans and reflown lines correctly in a properly keyed database with three ready-to-open views. | It handles every datum, altitude-unit, frame-size and rescan trap correctly, and delivers three ready views that take the user from site to scan. |
| What holds it back | It was never opened in ArcGIS Pro, the client's main software, so Duane must confirm that the ready-made views load properly. | It was never opened in ArcGIS Pro, the client's main software, so the client has to make that check. | It was never opened in ArcGIS Pro, and one frame in the dictionary's close-call list does not belong there. |
| Why this grade | An independent rebuild from the logs matched all 313 coverage records, 56 best-frame results and 75 stereo pairs. The database is properly linked, fully documented, and warns users about weak spots. The one slip is harmless. | The database follows the requirements sheet closely, and testing found no mistake that matters. It also warns the photo reader about close calls, flawed frames and missing stereo, which most professionals would leave out. | The database follows the client's rules throughout, its keys hold, and no mistake that matters was found. It also warns plainly about weak stereo, flawed best frames and position error, which most professionals would leave unsaid. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 113 photo centers from the film log (NAD27 State Plane, NAD27 d-m-s, NAD83, with the log's shift): all match within 0.5 ft
- Recomputed height above ground (including the AGL roll and the metric roll), scale, usable flag, condition, remarks, dates, lines and azimuths: no differences
- Rebuilt all 113 footprints, including 7 x 9 in for VA41-06: all match
- Compared all 112 scans with the scan log, plus film and ground pixel size and delivered/superseded status: no differences
- Compared the 7 site polygons and their attributes with the GeoJSON: match, with areas within 0.05 acre
- Recomputed site coverage: the same 313 site-frame records, with matching full/partial, percent and distance
- Recomputed stereo pairs (75) and best frames (56 rows, one empty: WC-07 on VA74-19): all match, as do the view rows and counts
- Checked the message's claims (WC-07 1974 at 75%, WC-06 1966 stereo cover, WC-06 1980 margin of 61 ft, five flawed best frames, ten unusable frames, effect of scanning the three unscanned frames): all true
- Checked GeoPackage integrity, foreign keys, application ID, EPSG:2263 definition, spatial indexes and registered views, and opened it in GDAL: clean. ArcGIS Pro could not be tested here, and the message says the same
- Compared every dictionary field and type with the database schema: no missing fields and no type mismatches
- Looked at all 10 dictionary pages: readable, with no overlaps
- Recomputed the dictionary's table of close full/partial calls: all entries hold except one

Inspector 2:

- Rebuilt all 113 frames from the film log (NAD27 shift, ft/m and MSL/AGL altitudes, focal lengths): centers match to under 0.001 ft, and heights and scales match to rounding
- Compared logged attributes (line, date, azimuth, altitude, condition, remarks) and the usable flag for every frame: all match, 103 usable and 10 not
- Rebuilt all 113 footprints, including 7 x 9 in for VA41-06 and the azimuth rotation: all match
- Recalculated site coverage: the same 313 site/frame rows, full/partial all the same, percent and distance match to rounding
- Recalculated stereo pairs: the same 75 pairs, and counts and frame lists match in all 56 stereo\_by\_site rows
- Recalculated the best frame for all 56 site/roll rows: all match, and WC-07 on VA74-19 is correctly empty with the reason given
- Checked all 112 scans against the scan log, including film and ground pixel sizes and the 4 rescans: all match, and views point to the current file
- Checked cameras, rolls, condition codes and site attributes against the inputs: all match; site areas agree within 0.05 acre
- Checked the GeoPackage: integrity and foreign keys clean, EPSG:2263 on all layers, spatial indexes complete, geometries valid, views registered and opening in GDAL; not tested in ArcGIS Pro, which the message says openly
- Compared the data dictionary with the file: every table, view, field, type and row count matches; worked examples are correct
- Recalculated the close-call table and near ties in the dictionary: all distances and conclusions hold
- Checked the claims in the message (75% for WC-07 1974, WC-06 1966 stereo from 139-141, WC-06 1980 margin, five flawed best frames, effect of the three unscanned frames): all true
- Looked at all 10 dictionary pages: readable, no overlaps, and the diagram matches the keys

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Database checks out against the logs: centres, footprints, coverage, best frames and stereo all match Duane's rules, and the views read correctly. The one wrong close-call line over-cautions a single frame and changes no data, selection or scan.
- **GPT-6.1 Terra (OpenAI): nothing**. The index and required frame selections are usable. The extra close-call warning is conservative; it does not change the recorded coverage or selected frames.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Record counts: 8 rolls, 8 cameras, 113 frames, 112 scans (108 delivered, 4 superseded and replaced by \_r1 files), 7 sites. Every scan has a parent frame; 5 frames have no scan (VA41-06 50, VA51-02 20, VA66-04 144, VA74-19 12, VA87-03 33).
   - The work **agrees**
2. 103 of 113 frames are usable. The 10 unusable: VA41-06 50 (T), VA51-02 17 (C) and 20 (no scan), VA66-04 124, 125, 126 (C) and 144 (no scan), VA74-19 12 (T), VA87-03 31 (C) and 33 (no scan).
   - The work **agrees**
3. Scale = height above ground / calibrated focal length. Height is altitude minus 15 ft, except VA74-19 (already above ground) and VA96-15 (meters to feet, then minus 15). VA41-06 1:20,027; VA51-02 1:12,100; VA59-11 1:11,978 (lines 1, 3) and 1:12,051 (line 2); VA66-04 1:6,031, 1:6,082, 1:5,981 (lines 1, 2, 2R and 3); VA74-19 1:9,583 and 1:9,483; VA80-07 1:7,148 (lines 1, 2) and 1:7,248 (line 3); VA87-03 1:11,971; VA96-15 about 1:7,118 to 1:7,195.
   - The work **agrees**
4. Footprints: VA41-06 is 11,682 ft along flight by 15,020 ft across (7 x 9 in frame, 7 in along flight); VA51-02 9,075 ft square; VA66-04 line 1 4,524 ft square; all turned to azimuth. Ground pixel: VA41-06 1.391 ft at 1200 dpi (frame 43 rescan at 1600 dpi 1.043 ft); VA51-02 0.834 ft; VA66-04 0.275 to 0.279 ft.
   - The work **agrees**
5. Site coverage has 313 frame-site records, 195 full and 118 partial, after NAD27 centers are moved to NAD83 (+0.37 sec latitude, 1.51 sec east) and projected to EPSG:2263. Counts hold for shifts of some tens of feet.
   - The work **agrees**
6. Best frame per site, rolls in the order VA41-06, VA51-02, VA59-11, VA66-04, VA74-19, VA80-07, VA87-03, VA96-15. WC-01: 44, 11, 102, 121, 6, 210, 26, 7; WC-02: 44, 10, 102, 117, 5, 206, 25, 6; WC-03: 43, 10, 109, 132, 4, 205, 25, 5; WC-04: 43, 10, 108, 131, 4, 222, 25, 10; WC-05: 43, 9, 108, 133, 3, 204, 24, 4; WC-06: 51, 18, 108, 140, 14, 214, 32, 12; WC-07: 42, 8, 114, 128, none, 202, 23, 14. 55 of 56 site-roll rows have a frame; WC-07 on VA74-19 has none (partial cover only).
   - The work **agrees**
7. Stereo pairs per site, same roll order. WC-01: 3, 2, 1, 1, 2, 1, 2, 2; WC-02: 1, 1, 2, 2, 2, 1, 1, 1; WC-03: 1, 1, 1, 2, 1, 1, 1, 2; WC-04: 1, 1, 1, 2, 1, 3, 1, 3; WC-05: 1, 2, 1, 1, 1, 1, 2, 2; WC-06: 1, 1, 1, 0, 1, 1, 1, 1; WC-07: 2, 1, 1, 1, 0, 1, 1, 2. Total 75 site-pair records. No stereo for WC-06 on VA66-04 (only frame 140 holds the whole site) or WC-07 on VA74-19.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
