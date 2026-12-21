# Compile the quarry's water source inventory

[All jobs](../../../README.md) › [Management](../../README.md) › [Water Resource Specialists](../README.md) › everyday assignment for O\*NET task 15619

> **O\*NET task:** Compile water resource data, using geographic information systems (GIS) or global position systems (GPS) software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Merge well records, spring records, GPS points and a household canvass into one mapped inventory of water sources within a mile of a quarry. |
|:---|:---|
| Employer (invented) | Hixson-Dade Materials Company, Chattanooga, TN |
| To hand over | GIS layer file (GeoPackage), Excel inventory workbook and 11 by 17 PDF map |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Water Resource Specialist, Environmental Compliance  
> **From:** Vernon Medina  
> **Date:** Monday, November 9, 2026  
> **Re:** Handover of the Blackwell Ridge Quarry water source inventory
>
> I transfer to our Alabama district on Monday, November 16, and the water source inventory for Blackwell Ridge Quarry passes to you. The records have been pulled and the October canvass is complete. The compilation itself has not been started.
>
> Please compile the 2026 inventory of wells and springs within one mile of the permit boundary, following ENV-WR-07, Rev. 3. Latoya Sandoval will attach it to the groundwater monitoring plan update. She needs it by Friday, November 20.
>
> Please give her three files:
>
> 1. `BRQ_water_sources_2026.gpkg`, the GIS layers
> 2. `BRQ_water_sources_2026.xlsx`, the inventory table and record disposition
> 3. `BRQ_water_sources_2026_map.pdf`, the 11 by 17 map
>
> You will find the following in the project folder:
>
> - ENV-WR-07, our data standard, which sets out the matching rules, fields and map requirements
> - Base layers (GeoPackage): permit boundary, parcels, roads, streams and geologic units
> - The 50 ft elevation grid for the site
> - State water well records and the USGS site inventory, both retrieved October 2
> - The canvass log kept by Josiah Jimenez and Tamika Novak, and the export from their GNSS receivers
>
> The state and USGS pulls cover a wider area than you need, so a number of those records will fall outside the mile. The parcel layer carries the water district's October account list in the PUB_WATER field. Owner names were removed before the data came to us, and none should appear in what you issue.
>
> This is the first inventory for this site, so there are no earlier source numbers to carry forward. No further field visits are planned. Where a household could not be reached, the standard states how the property is to be entered.
>
> Thank you for taking this on.
>
> Vernon Medina  
> Water Resource Specialist  
> Hixson-Dade Materials Company, Chattanooga  
> v.medina@hixsondade.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BRQ\_DEM\_50ft\_NAVD88.asc](inputs/BRQ_DEM_50ft_NAVD88.asc) · ASC file, 1.0 MB
- [BRQ\_GNSS\_export\_2026-10.csv](inputs/BRQ_GNSS_export_2026-10.csv) · CSV table, 11 KB
- [BRQ\_base\_layers.gpkg](inputs/BRQ_base_layers.gpkg) · map data, 364 KB
- [BRQ\_canvass\_log\_2026-10.xlsx](inputs/BRQ_canvass_log_2026-10.xlsx) · Excel workbook, 14 KB
- [ENV-WR-07\_Water\_Source\_Inventory\_Rev3.docx](inputs/ENV-WR-07_Water_Source_Inventory_Rev3.docx) · Word document, 41 KB
- [TDEC\_water\_well\_records\_BRQ\_2026-10-02.csv](inputs/TDEC_water_well_records_BRQ_2026-10-02.csv) · CSV table, 9 KB
- [USGS\_NWIS\_site\_inventory\_BRQ\_2026-10-02.txt](inputs/USGS_NWIS_site_inventory_BRQ_2026-10-02.txt) · text, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BRQ\_water\_sources\_2026.gpkg](output/BRQ_water_sources_2026.gpkg) · map data, 72 KB
- [BRQ\_water\_sources\_2026.xlsx](output/BRQ_water_sources_2026.xlsx) · Excel workbook, 29 KB
- [BRQ\_water\_sources\_2026\_map.pdf](output/BRQ_water_sources_2026_map.pdf) · PDF, 460 KB

BRQ\_water\_sources\_2026\_map.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BRQ_water_sources_2026_map.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Vernon,
>
> The 2026 inventory for Blackwell Ridge Quarry is done, and the three files are ready for Latoya. It lists 76 sources within one mile of the permit boundary: 71 wells and 5 springs. No owner or occupant names appear in any of them.
>
> | Status | Wells | Springs |
> |---|---|---|
> | Active | 41 | 3 |
> | Inactive | 4 | 1 |
> | Plugged | 3 | – |
> | Unverified | 15 | 1 |
> | Presumed | 8 | – |
>
> All 72 state records, 10 USGS sites and 84 canvass lines are accounted for on the "Record disposition" sheet. I checked the GeoPackage against the workbook and the permit boundary, but I had no GIS program here. Please open it once in yours before it goes out.
>
> **Points Latoya should know**
> - **Wells that could be inside the line but are left out.** The standard places these outside, but the location error is larger than the margin:
>   - Three have state records: 3701 Bell Mill, 4487 Bell Mill and 7159 Sugar Hollow. Their parcels cross the line but the centroids fall outside.
>   - State record 65000241 (RT 2 BOX 131) plots at 5,798 ft, with a 1,000 ft tolerance.
>   - 4519 Bell Mill, 6992 Sugar Hollow and 7819 Sugar Hollow had no contact and have no well on record. Their centroids are also outside, so no presumed well was entered.
> - **Two old state records have rural-route addresses** that match no parcel. I carried them at the driller's map plot as BRQ-W-03 and BRQ-W-30. BRQ-W-30 may be the same well as BRQ-W-37, the presumed well at 7434 Sugar Hollow.
> - **Older water levels.** Canvass readings cover 39 wells. Another 20 rely on state or USGS levels dated 1962 to 2017, three of them for wells since plugged. I would not contour these with the October readings. Where the well was not located, the remarks give the range of ground elevation.
> - **Homes on district water were mostly not visited.** There are 26 such improved parcels inside the mile. Six canvassed properties with district accounts turned out to have a well, five of them still unplugged, so there may be others.
>
> **My choices**
> - The plugged wells keep their last recorded water level, with a remark.
> - Where a point was shot twice, GNSS_PT shows only the one used.
> - The map is dated November 2026. Please tell me if it should carry a different issue date.
>
> Files are in /work/output:
> - BRQ_water_sources_2026.gpkg
> - BRQ_water_sources_2026.xlsx
> - BRQ_water_sources_2026_map.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All three files are complete, agree with each other and follow the company standard. Rechecked locations, distances and elevations held up. The two known faults are wording in notes and change no well, number or map symbol.
- **Nothing** (counts). All three files are complete and agree with each other; depths, water levels and yields match the source records. The two known faults are wording in explanatory notes and change no well, location or count.
- **Nothing**. Locations, distances, elevations, depths and water levels agree with the source files, and all three files follow the company standard. The two known faults are wording in explanatory notes; they change no inventory entry.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The record disposition says state record 79001111 (4299 Bell Mill Rd) matched the canvassed well on depth. It is 145 ft against about 300 ft. It belongs there because it is the original hole, deepened in 1999. The inventory entry itself is right. *(reasoning or advice)*
2. Remarks for wells placed at a parcel's center give the ground range "within the tolerance" but count only ground inside the parcel, without saying so. For BRQ-W-15 the full 400 ft circle spans 821 to 860 ft, not 828 to 855. *(wording)*

The verdict: The inventory is complete and dependable: all 76 wells and springs, their locations, distances, water levels and statuses check out against the source files, and the map is clear. Only two small explanatory notes are inaccurate, and neither changes an inventory value.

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
| What it does best | It applies every matching, location and status rule in the company standard correctly, and accounts for every state record, USGS site and canvass line. | It applies the matching, location and status rules correctly to all 76 sources and gives a reason for every record kept or left out. | It applies every matching, location and status rule correctly across 76 sources and accounts for every state, USGS and canvass record with a reason. |
| What holds it back | A few explanatory notes are loosely worded, such as one well's stated depth match and the ground ranges given for parcel-center wells. | A few explanatory notes are loosely worded, such as one record's depth match and the ground-elevation ranges for wells placed at parcel centers. | A few notes are loosely worded, such as one disposition reason claiming a depth match that does not hold and unexplained ground-elevation ranges. |
| Why this grade | All three files are complete, agree with each other and follow the standard through its traps. The map is clean and readable. Uncertain wells are flagged honestly. The only slips are in side notes and change no inventory entry. | All three files follow the company standard, agree with each other and can be attached as they are. Close testing found only two harmless wording slips, where most professionals would miscount or misplace at least one well. | All three files follow the company standard and can be attached as they stand. The tricky records are handled correctly, borderline wells are flagged, and the map is clear. Most professionals would slip on at least one record. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Locations, distances, depths, water levels, counts and map agree with the source records and company standard. The two confirmed slips are small wording errors in notes already marked approximate; neither changes a listed source or result.
- **Nothing** (counts). All 76 sources, locations, distances, elevations and water levels checked out against the original records, and the three files follow the standard. The two confirmed slips sit in side remarks and change no listed value or decision.
- **Nothing**. Locations, distances, elevations and well matches held up when rechecked against the source files, and the three files agree. The two known slips sit in explanatory notes and change no well, location, level or count.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. For several wells placed at the parcel centre, remarks give the ground elevation range "within the tolerance" (400 ft) but count only ground inside the parcel. For BRQ-W-15 the true range is 821 to 860 ft, not 828 to 855. *(fact or figure)*
2. The record disposition sheet says the 1979 state record for 4299 Bell Mill Rd matched the canvassed well on depth within 10 percent. That record shows 145 ft against the owner's 300 ft; the link is the later deepening. The match itself is right. *(reasoning or advice)*

The verdict: The inventory is sound: all 76 wells and springs, their locations, distances, status and water levels check out against the source records, and the map is clear. Only two small wording slips in the notes need correcting, and neither changes a result.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It applies the data standard's matching and location rules correctly across 166 records and accounts for every one, with distances and reasons. | It applies the company's matching and location rules correctly across 166 records and traces each one to a numbered source or a stated reason for exclusion. | It applies the data standard correctly across 76 sources and traces every state, USGS and canvass record to a source or a reason. |
| What holds it back | A few remarks and match reasons are loosely worded, such as elevation ranges that count only ground inside the parcel. | Remarks on approximate wells understate the possible ground elevation range, because they count only ground inside the parcel. | Some parcel-centre remarks understate the true ground elevation range, and one disposition note gives the wrong reason for a correct match. |
| Why this grade | All three files are ready to use, with no error that matters in a job full of traps. The map is clear, and the message flags borderline wells, possible duplicates and old water levels that many professionals would leave unmentioned. | All three files follow the standard and can be used as they stand. Tricky duplicates, deepened wells and repeat survey points are handled correctly, and borderline wells are openly flagged. The only errors are two harmless wording slips. | All three files follow the company standard and can be attached as they are. The map is clean and readable, borderline wells and old water levels are flagged, and the only errors are small wording slips. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the location of all 76 sources from GNSS (including true-to-grid azimuth on the 2 offsets), USGS, state and parcel-centroid inputs: every X/Y, distance, parcel, address and geologic unit matches.
- Recomputed land surface from the DEM cell, static level (tape less measuring point height), water-level elevation, depth, yield and dates for every row: no differences.
- Checked the matching, deepening, replacement, closure, shared-well, repeat-occupation and presumed-well rules against ENV-WR-07: all applied correctly, and no eligible source or improved parcel was missed.
- Record disposition: all 72 state records, 10 USGS sites and 84 canvass lines are present, and their SRC\_IDs, distances and methods agree with the inventory.
- Numbering: wells and springs are each in nearest-first order.
- GeoPackage: opens in GDAL as EPSG:2274 with both required layers and fields; attributes are identical to the workbook; the one-mile line matches my own 5,280 ft buffer (3,872 acres).
- Map: 11 by 17 inches, scale measures 1 inch = 1,500 ft, all required elements are present, labels are readable, and the legend and accuracy counts match the table.
- Message figures (76 sources, status table, 39 canvass and 20 older levels, 26 unvisited district-water parcels, near-line exclusions): recounted and correct.
- Recomputed the ground-elevation ranges quoted in the remarks: the map-plot and USGS rows are right, but several parcel-centroid rows are narrower than the stated tolerance.

Inspector 2:

- Re-derived X/Y, distance to permit boundary, parcel, address, geologic unit and DEM elevation for all 76 sources: all agree, including the two offsets corrected from true to grid north.
- Recalculated static level, date, source, depth, yield and water-level elevation from the canvass, state and USGS files: all agree apart from half-tenth rounding.
- Checked matching, deepened, replaced, closed, shared, presumed and USGS 200 ft cases against ENV-WR-07 sections 3 to 6: all correct.
- Checked the parcel layer for improved parcels inside the mile with no account and no source: the only ones are explained by the canvass (shared wells, cistern, no source).
- Record disposition: all 72 state records, 10 USGS sites and 84 canvass lines are present, and the stated distances reproduce.
- GeoPackage: passes integrity check, EPSG:2274, both layers present, all attributes match the workbook, and the one-mile polygon matches a 5,280 ft buffer.
- Map: 11 by 17 inches portrait, 1 inch = 1,500 ft confirmed from the grid ticks, all 76 sources labelled and legible, and legend counts match the table.
- Message counts checked (status table, 39 canvass levels plus 20 older ones, 26 unvisited district-water homes, near-line wells): they reproduce.
- Recomputed the ground-elevation ranges quoted in REMARKS from the DEM: several ranges for parcel-centroid wells are narrower than the 400 ft tolerance gives.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total sources within 5,280 ft of the permit boundary: 76, made up of 71 wells (BRQ-W-01 to W-71) and 5 springs (BRQ-S-01 to S-05), after merging state, USGS, GNSS and canvass records under ENV-WR-07 Section 3 and measuring from the adopted location.
   - The work **agrees**
2. Status: 44 Active (41 wells, 3 springs), 5 Inactive (4 wells, 1 spring), 3 Plugged, 16 Unverified (15 wells, 1 spring), 8 Presumed. Plugged: 9236 Blackwell Valley (state closure), 2088 Tarver Ridge original well, 8872 Blackwell Valley.
   - The work **agrees**
3. Presumed wells (improved, no district account, no contact or refusal, no record): 2283, 2758, 2981 and 3006 Tarver Ridge; 9515 and 9739 Blackwell Valley; 7434 Sugar Hollow; 4383 Bell Mill. 6992 and 7819 Sugar Hollow and 4519 Bell Mill are not carried because their parcel centroids are beyond one mile.
   - The work **agrees**
4. Use: 54 Domestic, 6 Livestock, 2 Irrigation, 2 Public supply (church at 7590 and campground at 7666 Sugar Hollow), 1 Industrial (plant well), 10 Unused, 1 Unknown (2784 Tarver Ridge, seen from the road).
   - The work **agrees**
5. State records: 72 in the extract. 51 go to sources in the inventory, 15 are beyond one mile, 6 are not carried (4 monitoring, 1 geothermal, 1 dry hole). The 51 include two pairs merged to one well each: 4299 Bell Mill deepened (79001111;99003605, depth 300 ft) and 9236 Blackwell Valley closed (82001404;20162189). USGS: 10 sites, 6 carried (3 matched to GNSS points), 3 beyond one mile, 1 stream gage.
   - The work **agrees**
6. Wells where the driller's map plot gives the wrong side of the line: 3028 Tarver Ridge (5,243 ft) and 4324 Bell Mill (5,253 ft) are in by parcel centroid. 7159 Sugar Hollow (5,324 ft), 4487 and 3701 Bell Mill, and 3454 and 3351 Bell Mill are out.
   - The work **agrees**
7. Nearest sources: plant well BRQ-W-01 at 0 ft. Nearest off-site well and nearest active domestic well is BRQ-W-02 at 2371 Tarver Ridge, 1,120 ft (GNSS JJ-20, state 20043761), water-level elevation about 972.7 ft. Nearest spring is the USGS spring BRQ-S-01 at 2,962 ft, 0.11 cfs or about 49 gpm.
   - The work **agrees**
8. Offset shots carried to the wellhead: JJ-18 (2147 Tarver Ridge) about 1,706 ft and JJ-25 (2784 Tarver Ridge) about 3,103 ft from the boundary. Well water levels exist for 59 wells (39 canvass, 18 state, 2 USGS), elevations from 771.0 ft (8738 Blackwell Valley) to 988.0 ft (2939 Tarver Ridge).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
