# Produce the June reservoir algae bloom bulletin

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Scientists and Technologists](../README.md) › everyday assignment for O\*NET task 19773

> **O\*NET task:** Apply remote sensing data or techniques, such as surface water modeling or dust cloud detection, to address environmental issues.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn five satellite passes and lab samples into a two-page algae bloom bulletin and map file for a rural water district's drinking water reservoir. |
|:---|:---|
| Employer (invented) | Kickapoo Creek Laboratories, Inc., Peoria, IL |
| To hand over | Two-page PDF bulletin and chlorophyll-a GeoTIFF |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Selam Li, Kickapoo Creek Laboratories (sli@kickapoocreeklabs.com)  
> **From:** Ingrid Rivera, Walnut Fork Water District  
> **Date:** Thursday, June 18, 2026, 10:24 AM  
> **Subject:** Next bloom bulletin, and a couple of extra things
>
> Hi Selam,
>
> Happy almost summer! Time for the next bulletin. It goes in Monday night's board packet, and Chidi wants it before he takes the boat out at 7 that morning.
>
> Soo-ah tells me Tuesday's pass (the 16th) came out nearly clear and is in the season file with the earlier ones. Kavita got Tuesday's bottles through the lab too (thank you, Kavita!!), so the results export is complete. The zones, points and monitoring plan are in the same folder.
>
> So, the usual two-page PDF laid out the way the plan has it, with the season redone on the updated curve. What people here are asking:
>
> - Tuan wants to know if the bloom has reached the intake pool, and how close the thick stuff is to the tower. Nobody could tell from the June 6 picture with all that cloud.
> - Cheyenne has the Open Water Mile at the beach on Saturday the 27th, around 140 swimmers. She'd like to know what the cove looks like and what she should be doing between now and then.
> - We haven't pulled any toxin samples yet this year and Chidi will do three on Monday. Could you pick the three spots and put them in the bulletin with lat/long in decimal degrees, so he can punch them into the boat GPS? Somewhere he can actually float, please. He says the top end of the upper arm is all stumps past WF-1.
>
> Oh, and Tuan would like Tuesday's chlorophyll map as a GeoTIFF (real µg/L values, not the colors) to pull up on the plant's GIS next to the intake drawings.
>
> So that's the PDF and the GeoTIFF. The board is mostly farmers and one retired dentist, so plain words are good. Sorry this is all over the place, it's been a week!
>
> Thanks so much,  
> Ingrid
>
> Ingrid Rivera  
> Watershed Coordinator, Walnut Fork Water District  
> 309-555-0142

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WalnutFork\_S2\_L2A\_20m\_2026.nc](inputs/WalnutFork_S2_L2A_20m_2026.nc) · machine code (G-code), 2.0 MB
- [WalnutFork\_chla\_results\_2026.xlsx](inputs/WalnutFork_chla_results_2026.xlsx) · Excel workbook, 10 KB
- [WalnutFork\_monitoring\_plan\_2026.pdf](inputs/WalnutFork_monitoring_plan_2026.pdf) · PDF, 74 KB
- [WalnutFork\_points.geojson](inputs/WalnutFork_points.geojson) · map data, 2 KB
- [WalnutFork\_zones.geojson](inputs/WalnutFork_zones.geojson) · map data, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WalnutFork\_bloom\_bulletin\_2026-06-22.pdf](output/WalnutFork_bloom_bulletin_2026-06-22.pdf) · PDF, 483 KB
- [WalnutFork\_chla\_ugL\_2026-06-16.tif](output/WalnutFork_chla_ugL_2026-06-16.tif) · picture, 151 KB

WalnutFork\_chla\_ugL\_2026-06-16.tif:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WalnutFork_chla_ugL_2026-06-16.tif, page 1" width="300"></a>

WalnutFork\_bloom\_bulletin\_2026-06-22.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="WalnutFork_bloom_bulletin_2026-06-22.pdf, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="WalnutFork_bloom_bulletin_2026-06-22.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Ingrid,
>
> The two-page bulletin and Tuan's GeoTIFF are ready. **Please don't wait for Monday on the beach.** The cove is at Action, our top level, so the caution sign should go up now.
>
> **Tuan, the intake**
> - The bloom has reached the north edge of the intake pool, but on Tuesday it had not reached the tower.
> - Advisory-level water starts about 290 yards north of the tower. The thick, Action-level water starts about 500 yards north.
> - Water at the tower read about 18 µg/L, which is Watch.
> - Cloud hid the pool on June 6, so I can't say how fast the edge is moving. I suggest a raw-water toxin sample at the plant on Monday, alongside Chidi's three.
>
> **Cheyenne, the swim**
> - The whole cove is at Advisory or Action, and it is worst at the beach end. It has risen on every pass, so I wouldn't count on it clearing by the 27th.
> - She should line up a backup date or place now and have the beach sampled Monday and again Wednesday. She can then decide Friday on the toxin results.
> - Please ask the toxin lab about rush turnaround today, because that plan depends on it.
>
> **Chidi, the three toxin spots**
>
> | Spot | Latitude | Longitude | Where |
> |---|---|---|---|
> | T1 | 40.91514 | -89.84358 | Upper arm, about 420 yards south-southeast of WF-1, so short of the stumps |
> | T2 | 40.90340 | -89.85186 | Swimming beach, inside the buoys |
> | T3 | 40.89730 | -89.84353 | South end of the main basin, the thickest water near the intake |
>
> I had no depth map, so he should trust his own eyes on stumps and shallows. A chlorophyll bottle at each spot would also help, since the satellite is due over on Sunday.
>
> **Good to know**
> - The map shows how much algae there is, not whether it is toxic. It will be six days old by the board meeting.
> - All the season's numbers now use the updated curve, so they may not match earlier bulletins.
> - Readings above about 70 µg/L are higher than any sample we've matched. Read them as "very high", not as exact numbers.
> - The 8 µg/L swimming limit for microcystins in the bulletin is EPA's recommendation, not from our plan. I quoted it from memory, so please check it against state or county rules before relying on it.
> - The GeoTIFF is in UTM zone 16N (EPSG:32616). Cloud, land and the 30 m strip along shore are set to -9999, meaning no data. I checked the values and map coordinates but had no GIS program here, so Tuan should check that it lines up with his intake drawings.
>
> Files are in output/:
> - WalnutFork_bloom_bulletin_2026-06-22.pdf
> - WalnutFork_chla_ugL_2026-06-16.tif

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers every question asked, and the map data, distances and boat coordinates check out. The one wrong acreage, 79 instead of about 90, sits in a technical note and changes no advice or decision.
- **Nothing** (counts). It answers every question asked, and the map file, distances, zone figures and boat coordinates hold up against the source data. One background acreage is slightly low (79, should be 90), but that changes no advice or decision.
- **Nothing**. I recalculated the map, zone figures, distances and boat coordinates, and they hold up. All the questions are answered plainly. The one wrong acreage, in a background note, changes nobody's decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "High readings" note says about 79 acres read above 70 µg/L, the highest water sample used to set the curve. The bulletin's own map data gives about 90 acres. The advice to treat those readings as "very high" still holds. *(fact or figure)*

The verdict: The bulletin and map file are sound: zone figures, intake distances, beach advice and boat coordinates all check out against the source data, in plain words. The one error is a background note giving 79 acres of very high readings instead of about 90.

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
| What it does best | It answers the intake question outright, with measured distances to the tower, and gives dated beach steps and three usable boat sampling spots. | It answers the intake, beach and sampling questions directly in plain words, backed by a correctly recalibrated map and season table. | It answers the intake, beach and sampling questions in plain words, with distances, dated steps and floatable GPS spots taken from a correctly recalibrated map. |
| What holds it back | Both pages are dense for a lay board, and one acreage figure (79, should be about 90) disagrees with its own map. | Page 2 is dense for board members, and the acreage above the calibration range is slightly understated (79 acres against about 90). | The acreage above the calibration limit is understated (79 against about 90), and page 1 is dense for a lay board. |
| Why this grade | Every question asked gets a direct, plain answer backed by sound mapping, and the plan's layout and methods are followed. The map file is ready to load. The only confirmed slip is a minor acreage figure that changes no advice. | Every question gets a clear, usable answer: distances to the tower, a dated beach plan, and three floatable GPS spots. The map file carries real values and location data. The only confirmed slip changes no decision. | Everyone who asked a question gets a clear, usable answer, the map file is properly built for the plant's GIS, and limits are stated honestly. The only confirmed error is a small acreage figure that changes no advice. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers all three questions, and the map file and sampling spots check out. The unmentioned beach bottle and the slightly low acreage figure change no warning, sampling spot or advice, since the cove is already at the top level.
- **Nothing** (counts). The map, intake distances, sampling coordinates and lake levels check out, and every question is answered. The omitted beach bottle result and slightly low acreage change nothing: the beach is already rated at the top level.
- **Nothing**. The map values, intake distances and boat coordinates checked out against the source data, and every question is answered plainly. The unmentioned beach bottle and slightly low acreage change no warning level or recommended action.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The beach section says water outside the swim buoys is about 45, a satellite estimate not labelled as one. The lab bottle taken there that same morning measured 50.4, just into the top "Action" level, and is never mentioned. *(missing)*
2. The data note says about 79 acres read above 70 µg/L, the highest water sample. The map itself shows about 90 acres above 70; 79 matches a cutoff of 72. *(fact or figure)*

The verdict: A clear, accurate bulletin and map: the zone figures, intake distances and sampling spots all check out, and the beach advice is sound. Two small slips remain: an understated \"very high\" area and an unmentioned lab result near the beach.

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
| What it does best | It answers the intake, swim and toxin-spot questions directly, with distances, dated steps and floatable coordinates, all built on a correctly refit curve. | It answers the intake, beach and toxin-sampling questions directly, with checked distances, dated steps and boat-ready coordinates, all in plain words. | It answers the intake, swim and toxin-spot questions directly in plain words, with correct season figures, distances and usable GPS coordinates. |
| What holds it back | The beach section gives an unlabelled satellite estimate of 45 outside the buoys and omits that morning's lab bottle of 50.4. | The beach section gives a satellite estimate of 45 outside the buoys and omits that morning's lab bottle, which read 50.4. | It gives a satellite estimate of 45 outside the buoys without mentioning that morning's lab bottle of 50.4, which is Action level. |
| Why this grade | Every question is answered in plain words, the monitoring plan is followed, and no mistake that matters was found. The small slips change no decision. Most professionals would give less practical advice and be less open about limits. | It follows the monitoring plan, gets the bloom map and figures right, and gives each person a usable answer. The two confirmed slips would not change any decision. Most professionals would deliver less practical advice. | Everything asked for is there, follows the plan and checks out. The advice is practical, dated and honest about limits. The two small slips would not change what anyone does on the water or at the beach. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refit the calibration from the lab export and season file: 26 matchups, chl-a = 12.958 + 90.795 NDCI + 108.515 NDCI², R² 0.982, RMSE 2.23. Matches the bulletin.
- Recomputed the zone table for all 25 zone-dates (clear %, median, 90th percentile, acres at 25 and 50). All match, including 'not reported' for the Intake Pool on June 6.
- Compared the GeoTIFF with my own map: 7,339 valid pixels in the same places, largest difference under 0.00001 µg/L. EPSG:32616, grid origin and -9999 nodata are correct.
- Measured intake distances: nearest Advisory pixel 291 yd, nearest Action pixel 502 yd, about 18 µg/L at the tower. Matches.
- Checked T1, T2 and T3: coordinates, distances, bearings, bank offsets and readings (3x3 means 121, 91 and 84) all agree. T1 is 422 yd SSE of WF-1.
- Checked the growth figures: Action acres outside the pool went from 44.3 to 227.1, and the south-end median from about 23 to 54. Both hold.
- Checked dates: pass time 11:58 CDT, next passes June 21 and 26, weekdays, and sample age at the swim. All correct.
- Counted June 16 acres above 70 µg/L: 89.8, not the 79 stated.
- Compared the beach cove text with the June 16 bottle at WF-4: the bottle read 50.4, while the bulletin gives only 45.
- Looked at both pages and an enlarged map and chart: legend, scale bar, north arrow, zones and labels are present and readable.

Inspector 2:

- Refit the calibration from the netCDF and lab export: 26 matchups, chl-a = 12.96 + 90.79 NDCI + 108.51 NDCI², R² 0.982, RMSE 2.23. Matches the bulletin, as do the excluded samples (1 under cloud, 5 not near a pass).
- Recomputed all 25 zone/date rows (clear %, median, 90th percentile, acres at 25 and 50). All match to within 0.1, and the status levels are right.
- Compared the GeoTIFF with my own map: values agree to 0.000004 µg/L, with 2 edge pixels masked differently. EPSG:32616, the georeferencing and nodata -9999 all read correctly in rasterio.
- Measured intake distances: nearest water at 25 µg/L or more is 291 yd from the tower, nearest at 50 or more is 502 yd. Water around the tower averages about 18. All match.
- Checked T1, T2 and T3: coordinates, zones, distances, bearings, bank offsets and chl-a values (about 121, 91 and 84) all match. T1 is south of WF-1, clear of the stumps.
- Checked the change since June 6: Action acres went from 44.3 to 227.2 outside the intake pool, and the south end of the main basin from about 23 to 54. Both match.
- Checked the beach: every cove pixel is above 25, the swim area reads about 77, and the cove rose on every pass. The scum-line and east-wind remarks match the lab export.
- Checked dates: the pass time of 11:58 AM CDT, weekdays, next passes on June 21 and 26, and the five-day sample age are all correct.
- Recomputed the area above the highest matched sample (70 µg/L): 89.8 acres, not 79.
- Looked at both page images: all plan elements are present and readable, and the map scale and 500-yard arrow are consistent with the coordinates.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Calibration: chl-a = about 108.5 NDCI^2 + 90.8 NDCI + 13.0 ug/L, n = 26, R2 = 0.98, RMSE about 2.2 ug/L. 27 site samples fall within a day of a pass (May 5 and May 29 trips do not). WF-6 on June 5 drops out because the June 6 pass is clouded there. Duplicates are averaged, blanks are left out, and NDCI is a 3x3 mean on reflectance = (DN-1000)/10000.
   - The work **agrees**
2. June 16 zone figures, median / 90th percentile in ug/L and status: Upper Walnut Arm 75 / 99 Action; Hickory Arm 31 / 42 Advisory (77% clear); Main Basin 43 / 59 Action; Beach Cove 49 / 74 Action; Intake Pool 17 / 31 Advisory.
   - The work **agrees**
3. June 16 acres at or above 25 and 50 ug/L (reportable area in brackets): Upper Walnut Arm 114 and 114 (114); Hickory Arm 63 and 0 (92); Main Basin 337 and 85 (338); Beach Cove 60 and 29 (60); Intake Pool 25 and 1 (144). Lake total about 598 and 228 of 726 clear acres.
   - The work **agrees**
4. Intake: the bloom has entered the north end of the Intake Pool (about 17% of the pool is at or above 25 ug/L). Water at the tower is still about 18 to 19 ug/L (Watch range). The nearest water at or above 25 is about 270 m (870 ft) north of the tower, and the nearest at or above 50 is about 460 to 480 m (1,500 ft).
   - The work **agrees**
5. Beach: the heaviest algae in the cove is piled at the west end on the swimming beach, about 79 ug/L at the swim area against about 50 at WF-4. Cove status went Low, Watch, Watch, Advisory, Action over the five passes. Chl-a does not show toxin, so a microcystin sample at the beach on June 22, with a recheck before June 27, should drive the swim decision. The next R026 passes fall on June 21 and June 26.
   - The work **agrees**
6. Season trend: Upper Walnut Arm median rose 11, 17, 28, 48, 75 ug/L on Apr 27, May 12, May 22, June 6 and June 16. Main Basin rose 6, 10, 17, 27, 43. Statuses on May 22 were Advisory in the Upper Walnut and Hickory arms and Watch elsewhere. On June 6 only the Upper Walnut Arm was at Action (90th percentile 57).
   - The work **agrees**
7. June 6 Intake Pool is 'not reported': only about 3% of its reportable area was clear of cloud and shadow, below the 50% minimum.
   - The work **agrees**
8. Toxin sample spots (judgment, WGS84): one at or just off the swim area, near 40.903, -89.851; one at the leading edge between the tower and the north end of the Intake Pool, or at the tower, near 40.892 to 40.896, -89.84; one in the densest reachable water of the Upper Walnut Arm at or south of WF-1, for example near 40.915, -89.844. All must be in open water and none upstream of WF-1 (40.91805 N).
   - The work **differs, and the work is right**: T3 sits just north of the pool in thick water; a separate raw-water sample covers the tower. Defensible choice.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
