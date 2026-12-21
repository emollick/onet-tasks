# Compile the Harker Run trail guide map data

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21727

> **O\*NET task:** Collect, compile, or integrate Geographic Information Systems (GIS) data, such as remote sensing or cartographic data for inclusion in map manuscripts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine GPS tracks, county layers, lidar, an asset list and the 2023 map into one clean, registered data set for a printed park trail guide. |
|:---|:---|
| Employer (invented) | Queen City Regional Park District, Cincinnati, OH |
| To hand over | GeoPackage of map layers and a PDF check plot |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Queen City Regional Park District, Cincinnati**  
> **Service Desk work order GIS-26-0214**
>
> **Requested by:** Lori Richards, Planning  
> **Assigned to:** GIS Services  
> **Opened:** Tue 02/10/2026 11:52 AM  
> **Due:** Fri 02/13/2026, noon  
> **Subject:** Harker Run map data for the spring trail guide
>
> Hi, between meetings so this is quick.
>
> We're reprinting the Harker Run Preserve trail guide. Svetlana Reyes in Communications starts layout Tuesday and needs the 2026 compile from you first. Same frame and scale as the 2023 map, done to Andrea's GS-07 standard.
>
> What changed since 2023:
>
> - Trails: Omar's crew walked the new pieces in January. His GPX and his email explain which track is which.
> - The board renamed Quarry Trail to **Limekiln Trail** in December. Same trail, same blaze.
> - We closed on the Upper Run tract in November, county parcel 612-0150-0044-00. It's part of the preserve now, so the boundary has to take it in.
> - Amenities: use Lisa's asset export from Friday, plus the new items in Omar's email.
>
> Roads, streams and ponds should come fresh from the county extract, not from the old map. Contours come from the lidar.
>
> Please send back:
>
> 1. `HRP_2026_compile.gpkg`
> 2. `HRP_2026_checkplot.pdf`
>
> Svetlana can't fix linework on her end, so it needs to be clean when she gets it. She also pulls the trail mileages for the back panel straight from your trails layer, and the credit lines from your sources table.
>
> It goes to the printer March 6. Thanks!!
>
> Lori
>
> **Attachments:** HRP_2023_compile.gpkg, HRP_trailcrew_gps_2026-01.gpx, Watkins_email_2026-01-22_GPS_notes.eml, HamCoGIS_extract_DX-26-0187.zip, HRP_asset_export_2026-02-06.xlsx, HRP_lidar_dem.zip, GS-07_Trail_Guide_Map_Compilation.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GS-07\_Trail\_Guide\_Map\_Compilation.docx](inputs/GS-07_Trail_Guide_Map_Compilation.docx) · Word document, 40 KB
- [HRP\_2023\_compile.gpkg](inputs/HRP_2023_compile.gpkg) · map data, 68 KB
- [HRP\_asset\_export\_2026-02-06.xlsx](inputs/HRP_asset_export_2026-02-06.xlsx) · Excel workbook, 10 KB
- [HRP\_lidar\_dem.zip](inputs/HRP_lidar_dem.zip) · ZIP archive, 525 KB
- [HRP\_trailcrew\_gps\_2026-01.gpx](inputs/HRP_trailcrew_gps_2026-01.gpx) · GPX file, 74 KB
- [HamCoGIS\_extract\_DX-26-0187.zip](inputs/HamCoGIS_extract_DX-26-0187.zip) · ZIP archive, 51 KB
- [Watkins\_email\_2026-01-22\_GPS\_notes.eml](inputs/Watkins_email_2026-01-22_GPS_notes.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HRP\_2026\_checkplot.pdf](output/HRP_2026_checkplot.pdf) · PDF, 413 KB
- [HRP\_2026\_compile.gpkg](output/HRP_2026_compile.gpkg) · map data, 648 KB

HRP\_2026\_checkplot.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HRP_2026_checkplot.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Lori,
>
> The 2026 Harker Run compile and check plot are ready for Svetlana, on the same frame and 1:7,200 scale as 2023 and laid out to GS-07. I had no GIS desktop software here, so I checked the GeoPackage by reading it back with scripts. Please have someone open it once in ArcGIS or QGIS before layout starts.
>
> **Trail mileages, from the trails layer**
>
> | Trail | Blaze | Miles | Change since 2023 |
> |---|---|---|---|
> | Harker Run Trail | Blue | 2.1 | January reroute replaces the washed-out piece |
> | Overlook Trail | Red | 0.4 | Extended to the new deck |
> | Limekiln Trail | Orange | 0.4 | Was Quarry Trail |
> | Sycamore Loop | Yellow | 0.8 | None |
> | Buckeye Connector | White | 1.0 | None |
> | Lake Loop | Green | 0.9 | Surface now listed as Gravel, which covers most of its length |
> | Pawpaw Trail | Purple | 0.6 | New |
>
> - **Removed:** Old Mill Spur is off the map, along with its kiosk and two footbridges.
> - **Boundary:** The preserve is now one polygon with the Upper Run tract included, 638.1 acres (it was 585.8).
>
> **For the back panel**
> - **Sycamore Loop:** The 0.8 miles covers only the yellow-blazed trail. Walking the full circle also uses a stretch of Harker Run Trail, for about 1.0 mile.
> - **Seasonal water:** The Lake Lot restroom and drinking fountain are on the map, but their water is off November to March. The layers have no field for that.
>
> **Linework I corrected**
> - **Vogelsang Rd, southeast corner:** The county line ran about 240 ft out and back on itself, which would have printed as a stub. I removed it and bridged the gap, staying within about 25 ft of the county's line. Someone who knows that corner should look at it on the plot, and the county should be told.
> - **2023 trails:** I removed a tiny loop in Harker Run Trail and a small hook at the south end of Limekiln. Neither changes a rounded mileage.
>
> **Still open**
> - **Lisa:** The new overlook deck, Pawpaw footbridge and Pawpaw kiosk are on the map from Omar's GPS. Their asset IDs are blank until she registers them.
> - **Streams and ponds:** These come from the new county extract, but the county's own mapping dates from March 2023.
>
> The credit lines are in the notes column of the sources table, worded as the county and state supplied them. The plot is dated February 2026. Print it at 100 percent, or it won't lie over the proof.
>
> Files are in output/:
> - HRP_2026_compile.gpkg
> - HRP_2026_checkplot.pdf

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

- **Nothing**. Trails, mileages, boundary, facilities and credits match the source files and the house standard. The pond contour overlap is about a hundredth of an inch in print, and the misquoted road tolerance is only a background note.
- **Nothing** (counts). Trails, mileages, boundary, amenities and credits match the request and the source files. The contour overlap at the pond is about a hair's width in print, and the wrong repair distance is a background note that changes nothing.
- **Nothing**. The trails join up, and mileages, names, boundary and amenities follow the request. The contour touching the pond is about a hair's width in print, and the wrong repair distance is a background note that changes nothing printed.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The 860 ft contour line weaves in and out of the small unnamed pond in the north of the preserve, though the water sits at about 850 ft. It should stay on the bank. The overlap is at most 7 ft, about 0.01 inch on paper. *(layout or craft)*
2. The sources table says the repaired stretch of Vogelsang Rd stays within about 25 ft of the county's line. It actually strays up to 36 ft, so the stated figure is wrong, though the repair itself is sensible and openly noted. *(fact or figure)*

The verdict: The map data is ready for layout: trails, mileages, boundary, amenities, roads and streams all match the source files and the standard. Only two small slips remain: a contour line that strays over a pond edge and an understated tolerance in one road note.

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
| What it does best | It finds and repairs hidden faults in the source data, such as loops, overshoots, GPS jumps and a boundary sliver, and records each fix. | Trail lines join exactly, closed and removed items are gone, and faults hidden in the old and county data were found, fixed and recorded. | Every layer follows the district standard, with trails that join exactly, correct mileages, and faults in the old and county lines found and fixed. |
| What holds it back | The sources table understates how far the repaired Vogelsang Rd strays from the county line, and one contour slightly clips a pond. | The sources table understates how far the repaired stretch of Vogelsang Rd strays from the county line: up to 36 ft, not about 25. | The sources table understates how far the repaired stretch of Vogelsang Rd strays from the county line: 36 ft, not about 25. |
| Why this grade | Every layer follows the district's standard, the mileages match the lines, and closed or removed items are gone. The designer can use it without fixes. The two known slips would not show in print. | The designer can use it as it stands. Mileages, names, boundary and amenities follow the standard, and hidden data faults were caught that many professionals would miss. The two known slips would not show in print. | The designer can use it as delivered. Closed trails and removed items are gone, new ones are placed correctly, and mileages, acreage and credits are ready. The two known slips would not show in print. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Trails, mileages, boundary, amenities and county layers match the sources and the house standard, and the lines join cleanly. The road-repair misstatement and pond contour overlap are too small to matter in print.
- **Nothing** (counts). Trails, mileages, boundary, amenities and credits match the source files and the house standard, and the lines join cleanly. The road repair's misstated distance and the contour touching a pond are too small to matter in print.
- **Nothing**. The map file opens cleanly, and trails, mileages, boundary, amenities and credits match the sources and the standard. The road note's 10-foot understatement and a contour slightly overlapping a pond are practically invisible in print and change nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message and the sources table say the repaired stretch of Vogelsang Rd stays within about 25 ft of the county's line. It actually strays about 35 ft, roughly 0.06 inch on the printed map. *(fact or figure)*
2. The 860 ft contour weaves along the shore of the pond near the north edge and runs up to 7 ft inside the water, which sits at about 850 ft. It should stay on the bank, though the overlap is barely visible in print. *(layout or craft)*

The verdict: The map data is complete and follows the standard: trail mileages, boundary, amenities, roads, streams and contours all check out against the source files. Only two tiny slips remain: an understated road-repair tolerance and one contour line that strays into a pond's edge.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It delivers clean, standard-compliant map layers, catching hidden faults in the county road and old trail lines before they could reach print. | It follows the district's standard layer by layer and finds and fixes hidden line faults in both the county and 2023 data. | It catches the traps in the source files and delivers clean, connected linework that follows the standard layer by layer. |
| What holds it back | The repaired stretch of Vogelsang Rd strays about 35 ft from the county line, not the 25 ft stated, and still needs a local check. | The repaired corner of Vogelsang Rd strays about 35 ft from the county line, not the 25 ft stated, and still needs a local check. | The Vogelsang Rd repair was bridged by estimate and strays about 35 ft from the county line, not the 25 ft stated. |
| Why this grade | Every requested change is made correctly, the lines are clean, and mileages and credits are ready to use. The message flags what still needs a person. The two known slips are barely visible in print. | The designer can use these files straight away: trails, mileages, boundary, amenities and credits are right, and the plot is clear. Hidden flaws in the source data were fixed and disclosed. The two remaining slips barely show in print. | Both files are ready to use: trails join exactly, mileages and acreage match the drawn shapes, and closed or removed items are gone. Source faults were fixed and disclosed. The two remaining slips barely show in print. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Trails: I rebuilt them from the 2023 compile and the GPX. All 7 mileages, blaze, surface and use values and junction snaps are right. HR-03 and Old Mill Spur are out. The 3 stray fixes and the 9.5 minute stop are gone. TRK016 is not used.
- Boundary: it is a single valid polygon with no holes or slivers. I measured 638.13 ac, which matches the stated 638.1.
- Amenities: the 27 register items and 3 GPS items match the status and type filter. Positions are within 0.5 ft, and labels and empty asset IDs are right.
- Roads: names, classes, private-drive exclusion and frame clip match the county extract, except for the disclosed edit on Vogelsang Rd. The stated tolerance for that edit is wrong.
- Streams: all 36 expected reaches are present with the right name and flow. Lake connectors and unnamed reaches under 400 ft are left out.
- Waterbodies: the 4 ponds and lakes of 0.25 ac or more inside the frame are present with correct acres.
- Contours: checked against the DEM in feet, the mean error is about 0.35 ft. Interval, Index and Intermediate values and the short-ring rule are right. No lines dangle or cross. One line runs inside a pond.
- GeoPackage: integrity check is ok. The layers, fields and geometry types match GS-07 and the CRS is EPSG:3735.
- Check plot: the page is 17 x 11 in and the frame is exactly 14 x 9 in at 1:7,200. All required margin items are present, and the key counts match the data.
- Message: the mileages, removals, acreage and the 1.0 mile Sycamore circle all check out.

Inspector 2:

- GeoPackage opens in GDAL (pyogrio) and passes the SQLite integrity check; all nine GS-07 layers are present and nothing else, with the right fields, geometry types and EPSG:3735.
- Trail mileages re-measured from the finished lines: 2.09, 0.42, 0.41, 0.82, 1.02, 0.91 and 0.61 miles. All round to the figures in the table, message and plot.
- TRK012, TRK013 and TRK015 compared with the final lines: 3 stray fixes and the 9.5 minute stop are gone, TRK016 is unused, and the thinned line stays within about 3 ft of the good fixes apart from the snapped ends.
- Trail junctions: every end that should meet another trail shares an exact vertex with it, and there are no unintended crossings or self-crossings.
- 2023 trails: unchanged segments match the old compile, the HR-02 loop and QT-01 hook are gone, and HR-03 and Old Mill Spur are out. Codes are written out correctly, and Lake Loop's longer surface is Gravel.
- Boundary rebuilt from the 2023 outline and parcel 612-0150-0044-00: one polygon, no sliver, 638.13 acres. The stated corner shifts of 1.1 to 1.4 ft are correct.
- Amenities rebuilt from the register: the same 27 assets qualify by type and status, and positions match within 0.1 ft from both coordinate systems. The three GPS items and all labels are right.
- Roads compared with the county extract: names and classes are right, private drives are out, and all geometry is identical except Vogelsang Rd. There the disclosed stub removal is real and the bridge stays within about 22 ft.
- Streams rebuilt under the GS-07 rules: 36 reaches expected, 36 found, all geometry matches. Lake connectors and short unnamed reaches are left out.
- Waterbodies: the four lakes and ponds of 0.25 acre or more are present, and their acreages are right.
- Contours checked against the DEM in feet: worst error is about 3.5 ft, with almost no bias. There are no crossings, loose ends inside the frame or closed rings under 500 ft, and Index/Intermediate is correct.
- Check plot measured: 17 x 11 page, frame 14 in wide at 1 in = 600 ft, and both scale bars are correct. All trails and roads are named, amenity counts match the data, and every item GS-07 asks for is present and readable.
- Message and sources table claims checked: the Sycamore full circle of about 1.0 mile, removed items, seasonal water, source dates and county and state credit wording all agree with the inputs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Trails: 7 named trails, one feature each. Miles: Harker Run Trail 2.1 (about 2.09: 2023 segments without HR-03, plus cleaned TRK012 at 0.31), Overlook Trail 0.4 (about 0.42: OV-01 plus TRK013), Limekiln Trail 0.4 (renamed from Quarry Trail, 0.415), Sycamore Loop 0.8, Buckeye Connector 1.0, Lake Loop 0.9, Pawpaw Trail 0.6 (cleaned TRK015; raw track with the stop left in gives about 0.69). Old Mill Spur, HR-03 and TRK016 are left out.
   - The work **agrees**
2. Trail attributes: Pawpaw Trail is Purple, Moderate, Natural, Hiking (Watkins email). Lake Loop surface is Gravel, since LL-02 gravel (3,110 ft) is longer than LL-01 paved (1,700 ft). Buckeye Connector use is Hiking and biking.
   - The work **agrees**
3. GPS joins: the raw ends of TRK012, TRK013 and TRK015 stop about 8 to 11 ft short of the trails they join and must be carried onto them. TRK012 has 3 stray fixes about 95 to 150 ft off line, and TRK015 has a cluster of about 38 fixes from a stop.
   - The work **agrees**
4. Boundary: one polygon of about 638.2 acres (638.1 to 638.3), being the 2023 boundary of 585.8 acres plus parcel 612-0150-0044-00 at 52.4 acres, with no slivers along the join.
   - The work **agrees**
5. Amenities: 30 points, 27 from the asset register (In Service or Seasonal, listed types) and 3 from GPS waypoints WP033, WP034 and WP035. By type: Footbridge 11, Trailhead Kiosk 4, Parking 3, Restroom 3, Shelter 3, Drinking Water 2, Overlook 2, Nature Center 1, Playground 1. Older assets carry state plane feet instead of lat/lon and must still be placed.
   - The work **agrees**
6. Roads: 11 named roads inside the frame. Major: Stillwell Pike, Vogelsang Rd, Harker Ridge Rd. Local: Kestrel Ln, Fawnwood Dr, Roebel Ln, Old Mill Rd, Tamarack Dr. Park Drive: Harker Run Park Dr, Lake Shelter Rd, North Lot Dr. Brierly Ct lies outside the frame and the private drives are dropped.
   - The work **agrees**
7. Streams and water: named streams are Harker Run, Stillwell Branch, Lick Fork and Cabin Fork. 16 unnamed reaches under 400 ft that touch the frame and the artificial path connectors are dropped. 4 waterbodies stay: Stillwell Lake 1.1 acres and unnamed ponds of 0.6, 0.5 and 0.4 acres. Two ponds of about 0.1 acre are dropped and one of 0.69 acre lies outside the frame.
   - The work **agrees**
8. Contours: the DEM is in metres and UTM 16N, so it is converted to feet and to EPSG:3735. Ground inside the frame runs from about 581 to 895 ft, giving 20 ft contours from 600 to 880 ft, with Index lines at 600, 700 and 800.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
