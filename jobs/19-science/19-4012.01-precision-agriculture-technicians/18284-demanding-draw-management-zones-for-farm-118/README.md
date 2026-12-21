# Draw management zones for Farm 118

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › demanding assignment for O\*NET task 18284

> **O\*NET task:** Divide agricultural fields into georeferenced zones, based on soil characteristics and production potentials.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Divide three Minnesota crop fields into lasting, mapped management zones from soil, terrain and harvest data, and explain the choices to the farm manager. |
|:---|:---|
| Employer (invented) | Stone Arch Farmland Management, Minneapolis, MN |
| To hand over | GeoJSON zone file, four-page PDF map set and two-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 27) |
| Left for a person after the AI | **10 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, 5 minutes; three more on the confirmed mistake: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 5 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Natalie Hall  
> **To:** Amy Pruitt  
> **Date:** Monday, August 17, 2026, 8:20 AM  
> **Subject:** Zones for Farm 118 before the Jones meeting
>
> Good morning Amy,
>
> I hope you got out on the lake this weekend. You've earned it after the Kandiyohi files.
>
> I'd like you to take Farm 118 next. Please divide the three fields (Home Quarter, North Eighty and Ditch Quarter, about 379 acres) into management zones based on the soils and on what the ground can be expected to produce. Raul sits down with the owner, Frances Jones, on September 3 to renew the lease with Edward Peterson. The zones become Exhibit C, and Tamika Hollis will build the 2027 fertilizer and seed maps on them, so we'll all be living with these lines for about five years.
>
> Everything we have is in the folder: field boundaries, eight years of harvest data, the Veris survey, LiDAR elevation, the soil survey, Darnell's 2024 cores, crop history and settlements, rainfall, and Pedro Reed's tile records. Raul's email has notes from Edward and Tamika. Our zone file standard, FO-12, covers how the file, maps and memo should be set up.
>
> Please send me three things by Friday, August 28:
>
> 1. The zone file for the whole farm, as GeoJSON (FRM118_zones_2027.geojson).
> 2. The map set, as one PDF: a farm page and a page for each field.
> 3. A memo to Raul, in Word, two pages at most. Tell him how you drew the zones, what each class is and how many acres it has, and where you had to make a call. He'll be explaining this to Frances across a table, and Edward will be in the room, so please give him a clear answer on the ground Edward brought up.
>
> We don't have time for more field work before the meeting, so go with what's in the folder and your own judgment. If something in there makes you less sure of a line, say so in the memo.
>
> Thank you, Amy. Frances has waited a long time for a map that looks like her farm, and I'm glad you're the one making it.
>
> Natalie
>
> Natalie Hall  
> Director of Farm Operations  
> Stone Arch Farmland Management, Minneapolis

Files that came with it ([all of them as text](inputs-as-text.md)):

- [118\_crop\_history.xlsx](inputs/118_crop_history.xlsx) · Excel workbook, 10 KB
- [118\_harvest\_2018-2025.zip](inputs/118_harvest_2018-2025.zip) · ZIP archive, 1.3 MB
- [118\_lidar\_dem\_5m\_utm15n.asc](inputs/118_lidar_dem_5m_utm15n.asc) · ASC file, 598 KB
- [118\_soil\_cores\_2024.xlsx](inputs/118_soil_cores_2024.xlsx) · Excel workbook, 9 KB
- [118\_ssurgo\_mapunits.geojson](inputs/118_ssurgo_mapunits.geojson) · map data, 22 KB
- [118\_veris\_ec.csv](inputs/118_veris_ec.csv) · CSV table, 526 KB
- [2026-08-14\_harvey\_jones\_meeting.eml](inputs/2026-08-14_harvey_jones_meeting.eml) · email, 2 KB
- [FO-12\_zone\_file\_standard.docx](inputs/FO-12_zone_file_standard.docx) · Word document, 37 KB
- [farm118\_field\_boundaries.geojson](inputs/farm118_field_boundaries.geojson) · map data, 1 KB
- [rainfall\_olivia\_1996-2025.csv](inputs/rainfall_olivia_1996-2025.csv) · CSV table, 1 KB
- [reed\_20-147\_job\_record.pdf](inputs/reed_20-147_job_record.pdf) · PDF, 3 KB
- [reed\_20-147\_tile\_asbuilt.dxf](inputs/reed_20-147_tile_asbuilt.dxf) · CAD drawing (DXF), 22 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FRM118\_zone\_maps\_2027.pdf](output/FRM118_zone_maps_2027.pdf) · PDF, 403 KB
- [FRM118\_zone\_memo.docx](output/FRM118_zone_memo.docx) · Word document, 339 KB
- [FRM118\_zones\_2027.geojson](output/FRM118_zones_2027.geojson) · map data, 41 KB

FRM118\_zone\_maps\_2027.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FRM118_zone_maps_2027.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FRM118_zone_maps_2027.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="FRM118_zone_maps_2027.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="FRM118_zone_maps_2027.pdf, page 4" width="420"></a>

FRM118\_zone\_memo.docx:

<a href="preview/5.webp"><img src="preview/5.webp" alt="FRM118_zone_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Natalie,
>
> The Farm 118 zone file, map set and memo to Raul are done. The farm comes out as four zones in 19 parts, covering all 378.7 acres. The index is expected yield, with Edward's average over all his acres set at 100.
>
> | Zone | Acres | Index |
> |---|---|---|
> | 1 Deep dark flats | 169.0 | 109 |
> | 2 Good loam | 144.9 | 100 |
> | 3 Limy ground | 22.0 | 91 |
> | 4 Hilltops and pothole | 42.8 | 83 |
>
> **Where the map differs from Edward's notes**
> - **Southeast Home Quarter is Zone 4, not a number 1.** His corn yields for 2021 and 2023 are right, but those were dry years. Most of it made nothing in 2018, 2019 and 2024.
> - **That pothole was never tiled.** Edward's note reads as if both were. Reed tiled only the northwest one, because NRCS certified the southeast one a farmed wetland. Raul should not let tiling come up as a fix, since it could put USDA program eligibility at risk.
> - **The North Eighty is mostly Zone 2, with three hilltops in Zone 4.** The old combine read about 10 percent high there, so I corrected every year to the elevator settlements.
> - **The middle of the Ditch Quarter is Zone 3.** Corn holds up there, but soybeans run about 20 percent under Edward's average.
>
> **My judgment calls**
> - I weighted wet, ordinary and dry years by the 30-year rainfall record, because the last eight years had more extremes than normal.
> - For the tiled pothole I counted only crops since the tile went in. That includes just one wet year.
> - The line between Zones 1 and 2 is gradual, good to about one applicator pass.
> - In six places Zone 2 narrows to 80 to 105 feet beside a hilltop or the limy ground. I read those as the short pinches FO-12 allows.
>
> **Before September 3**
> - Raul should have the NRCS determination letter (October 8, 2020) in hand. I saw it only as an entry in Reed's job log.
> - He should also ask Edward for the 2012 Ditch Quarter tile map. We have no record of that job.
> - Tamika should set Home Quarter part F by hand. It shares Zone 4 with the hilltops, but it already tests high in phosphorus and they test low.
>
> I dated the maps and memo August 28, your due date.
>
> Amy
>
> Files are in output/:
> - FRM118_zones_2027.geojson
> - FRM118_zone_maps_2027.pdf
> - FRM118_zone_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The zones, acres and file are sound, and Edward's claims get clear, correct answers backed by elevator tickets and tile records. The known slips are small side figures and wording; none changes a zone, a rate or the lease exhibit.
- **Nothing** (the middle answer). The zones, acres and maps are sound and follow the company standard, and the memo answers each of Edward's claims correctly. The slips are small side figures or incomplete explanations that change no zone, rate or decision.
- **5 minutes**. The zones, acres, maps and data file are sound and follow the office standard. One sentence gives Raul an incomplete reason on ground Edward disputes, and Edward could challenge it in the meeting. The other slips change no decision.
  - Correct the memo's North Eighty explanation: it trails the Home Quarter by 10 to 11 points in ordinary years too, not only when it turns dry. (5 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Rewrite the memo's closing sentences on the North Eighty to say it trails the Home Quarter by 10 to 11 points in ordinary years and about 15 in dry ones.
- **10 minutes** (counts). Rewrite the memo's closing sentences on the North Eighty to say it trails the Home Quarter by 10 to 11 points in ordinary years and about 15 in dry ones.
- **12 minutes**. Reword the memo's North Eighty paragraph: nearly even in wet years, 10 to 11 points behind in ordinary years, about 15 behind in dry ones, after rechecking against elevator records.

### Confirmed mistakes

Mistakes that matter:

1. The memo says the North Eighty falls behind the Home Quarter when it turns dry. It also trails by 10 to 11 points in ordinary years, which are half of all years. Raul would give Edward an incomplete reason. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says the southeast pothole would index 76 at the pace of the last eight years. Its actual average over those years is about 81, because three were dry years that suit it. It still belongs in Zone 4. *(fact or figure)*
2. The memo says unharvested acres count as zero, but its Home Quarter average of 104 leaves them out. Counted that way it is about 102, so the gap to the North Eighty is about 9 points, not 10. *(fact or figure)*
3. The Home Quarter map marks part A steady, meaning within 12 points from best year to worst. Over all eight years it ranged about 16. It passes only on crops since the 2020 tile, which the map does not say. *(wording)*
4. A limy, low-phosphorus rim surrounds the southeast pothole, shown by a soil core just inside Zone 1 part B. The file, map and memo mention such a rim only at the northwest pothole and list part B's limits as 'None major'. *(missing)*
5. The memo says the soil survey's hilltops and potholes sit 85 to 185 feet off. The 85 belongs to a limy patch; the others are about 130 to 185 feet off. The survey also misses four of the seven hilltops entirely. *(fact or figure)*

The verdict: The zones, acres and yield indexes hold up against the harvest, soil and settlement records, and the answer on Edward's pothole is clear and correct. The memo wrongly implies the North Eighty trails only in dry years, and a few supporting figures are slightly off.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It catches the untiled southeast pothole, its wetland status and the combine reading high, and gives Raul clear answers to each of Edward's claims. | It catches the untiled, protected southeast pothole and the combine that read 10 percent high, and turns both into answers Raul can give Edward. | It corrects the yield data to elevator tickets and gives Raul clear, evidence-backed answers on each piece of ground Edward raised, including the untiled wetland pothole. |
| What holds it back | The memo says the North Eighty only falls behind in dry years, when it also trails by about ten points in ordinary years. | The memo says the North Eighty falls behind only when dry, though it also trails by about 10 points in ordinary years. | It tells Raul the North Eighty falls behind when dry, when it also trails by about 10 points in ordinary years. |
| Why this grade | The zone file is clean, drivable and meets the standard. The maps read easily, and the memo settles Edward's claims with evidence most technicians would partly miss. One incomplete explanation and small number slips change no zone. | The zone lines are sound, follow the company standard and are ready to use. Hidden data problems were found and explained plainly. One incomplete reason about the North Eighty needs a sentence fixed, but no zone changes. | The zones are sound, drivable and meet the company standard. It catches the misreading combine, the never-tiled wetland and the beans-poor middle ground, which many would miss. One explanation is incomplete, but no zone changes because of it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Geometry, reprojected to UTM 15N: 19 valid parts. Gaps and overlaps are under 0.001 ac per field, every ACRES value matches, the smallest part is 3.7 ac and no part exceeds 250 vertices. Passes FO-12.
- Attributes: all nine FO-12 fields are present, LIMIT is 53 characters or fewer, and file names, zone names and letters are correct.
- Rebuilt the part indexes from the raw harvest points, scaled to settlements, with C2 split out on the Ditch Quarter and unharvested ground as zero. All 19 parts came within about 2 points of the submitted EXP\_IDX.
- Zone totals, acres-by-field table, zone-average indexes (109/100/91/83) and the 184 and 52 bu benchmarks: all correct.
- Rainfall: 8 wet, 16 ordinary and 6 dry years in 1996-2025 confirmed. The wet springs are all above 11 in. for May and June.
- Southeast pothole: 207 bu (2021) and 216 bu (2023) confirmed. About half or more of it was bare in 2018, 2019 and 2024. Zone 4 holds up.
- Tile record and DXF, transformed to UTM: only the northwest basin has tile. Basin 2 is FW, determination dated 10/8/2020. The memo is right.
- North Eighty: C2 reads about 10% high against tickets. The 7-year average of 94 and the 2025 figures of 94 and 105 are confirmed.
- Ditch Quarter limy ground: corn 102 and soybeans 80 confirmed. The Veris seasons differ by about 40% on the shared strip.
- Cores placed in zones: highest P of 36 ppm is in part F, and the gravel depths match. Core 118-16 (limy) falls in Zone 1 part B.
- Soil survey offsets of about 85 to 185 ft confirmed. The six narrow necks of 80 to 105 ft confirmed.
- Maps: all four pages read at full size. Scale bars, acres, labels, legend, north arrow and date are correct, with no unreadable overlaps. The memo is two pages.

Inspector 2:

- Zone file geometry, in UTM 15N: 19 valid single polygons. Gaps and overlaps are under 0.001 ac per field, every ACRES value matches, the smallest part is 3.7 ac, and the most vertices on a part is 189. All attributes are present and LIMIT is 60 characters or fewer. Passes FO-12.
- Narrow places: several Zone 2 pinches measure 80 to 105 ft, all short. This agrees with the memo's disclosure.
- Expected index, rebuilt from 8 years of harvest points matched to settlements, with the two combines matched, lost acres as zero and 8/16/6 season weights: every part came within about 1 to 2 points of EXP\_IDX (part F 85.1 against 85).
- Rainfall: 8 springs over 11 in. of May and June rain in 30 years, 6 dry years, and 3 wet and 3 dry in the last 8. Correct.
- Old combine (C2): it reads about 9 to 10 percent high against the tickets. The North Eighty averaged 94 for 2018 to 2024, and 2025 was 94 against 105. Correct.
- Southeast pothole: about 209 bu in 2021 and 218 in 2023 (memo 207 and 216). About 60 to 65 percent was bare in 2018, 2019 and 2024. Claims hold.
- Tile record and drawing: only Basin 1 (northwest) was tiled. Basin 2 is FW, with the determination dated 10/8/2020, and it falls entirely inside part F. Correct.
- All 48 cores placed in the zones: the hilltop, limy and pothole cores fall in the right classes. The phosphorus and gravel depth figures are right.
- Veris survey of the Ditch Quarter: the two dates differ by about 40 percent on the shared strip. Correct.
- Soil survey overlaid on the zones: the eroded-hill unit is on only 3 of the 7 mapped hilltops.
- Map set: 4 letter-size pages with zones, acres, labels, legend, scale bar, north arrow and date. Figures match the zone file and the contours match the LiDAR.
- Memo: two pages. The table totals and class indexes agree with the zone file.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Open the GeoJSON in any map viewer and look up the latitude and longitude points in the criteria. Allow about 60 feet of tolerance at zone edges; all listed points sit at least that far inside their feature. Zone numbers may differ from the reference, so compare points with each other.
   - The work **agrees**
2. REFERENCE ZONES (acres are approximate; edges between best and medium ground are gradual, so plus or minus 15 percent is normal).<br>Zone 1, best: about 178 ac (Home Quarter 93, Ditch Quarter 85, North Eighty 0). Index about 110. Stable. Deep, dark Nicollet and Webster soils with working drainage. Includes tiled Basin 1.<br>Zone 2, medium: about 135 ac (Home 43, North Eighty 59, Ditch 32). Index about 100 (North Eighty about 98). Stable. Sloping Clarion ground; gravel under the North Eighty.<br>Zone 3, eroded knolls: about 40 ac (Home 8 and 4; North Eighty 7, 6 and 6; Ditch 4 and 5). Index about 82. Not stable: about 70 in dry years, 93 to 96 in wet years. Limit: low water holding, thin topsoil, organic matter about 2 percent.<br>Zone 4, wet and high-lime lowland: about 26 ac (Ditch 17 and 5; Home Basin 2 with its rim 4.4). Index about 90 on the flats and 85 at Basin 2. Not stable. Limits: lime on the flats, ponding at Basin 2.<br>More best-ground points for checking: 44.74740,-95.02986; 44.74866,-95.03024; 44.74470,-95.02191; 44.74317,-95.02557; 44.74704,-95.01711; 44.74830,-95.01522; 44.74470,-95.01231; 44.74362,-95.01610. More medium points: 44.74834,-95.02393; 44.74281,-95.01408.
   - The work **differs, and the work is right**: Acres and indexes match closely. The southeast pothole joins the hilltops, not the limy flats; its 85 fits their 83, and this is disclosed.
3. HOW THE FIGURES ARE REACHED. (1) Remove bad harvest points and the first points of each pass. (2) For each field and year divide the monitor yield by the ratio of monitor average to settled bushels per harvested acre. Ratios: C1 0.99 to 1.01; C2 on the North Eighty 1.10 (2018), 1.10 (2019), 1.11 (2020), 1.12 (2021), 1.11 (2022), 1.11 (2023), 1.10 (2024); 2025 was cut by C1, 1.00. In the Ditch Quarter in 2020 and 2023 correct only the east-side C2 passes. (3) Divide by the tenant average for that crop and year. (4) Enter zero where the crop was drowned or not planted.<br>Corrected index by year, 2018 to 2025. Best ground, Home: 105, 110, 111, 110, 110, 110, 107, 111. Medium, North Eighty: 102, 101, 98, 94, 94, 93, 101, 98. Knolls, North Eighty: 94, 94, 81, 70, 69, 72, 94, 82. Lime flats, Ditch Quarter: 95 (corn), 69 (soybeans), 105 (corn), 86 (soybeans), 107 (corn), 84 (soybeans), 100 (corn), 80 (soybeans). Basin 1 centre: lost, lost, 105, then after tile 109, 119, 116, 104, 111. Basin 2 centre: lost, lost, 102, 125, 118, 127, lost, 109.<br>Wet, normal and dry years: rainfall for May plus June was over 11 inches in 8 of 30 years (1999, 2001, 2005, 2010, 2014, 2018, 2019, 2024), including all three years with drowned crop. It was under 6 inches in 6 of 30 (2003, 2007, 2012, 2021, 2022, 2023). Weighting Basin 2 centre by these odds gives about 83; a plain eight-year average with zeros gives about 72. Either is acceptable.<br>Veris: 38 pairs of points within 6 m on the overlapping lines give April 2023 over October 2022 of about 1.41 for deep and 1.48 for shallow readings. After levelling, deep readings are about 47 on best ground, 34 on medium, 22 on knolls and 67 on lime flats and potholes. High conductivity here does not mean high yield.
   - The work **agrees**
4. ACCEPTABLE ALTERNATIVES. Basin 2 may be a class of its own if the lime flats then join the medium class with their soybean limit stated. Best and medium ground may be merged to free a class, but this blurs a 10-point difference over about 310 acres, so it needs a strong defense. Pooling knolls with lime flats as 'low' is the weak choice even with a note. Basin 1 in Zone 2 is a cautious view, since only one wet year has tested the tile, and earns the half credit in c2. The order of Zones 3 and 4 does not matter. Any sound method (clustering, rules or hand drawing) is fine if the result holds.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Twin potholes. Basins 1 and 2 in the Home Quarter look the same in elevation, soil survey, soil conductivity and cores. The Reed job record and drawing show that only Basin 1 was tiled, in November 2020. The crop log says loosely 'pothole tile' and Edward says 'the potholes'. A professional rates Basin 1 on its record since tiling and Basin 2 on all years.
- Yield that is missing because the crop drowned. The harvest files have no points in the potholes in 2018 and 2019, or in Basin 2 in 2024. Averaging only the years with data makes Basin 2 look like the best ground on the farm (about 110 to 112), which agrees with Edward's email. The crop log acres not cut (5.2, 5.3, 2.4) show these are losses. Using only years after 2020 for the whole farm is also wrong, because three of those five years were dry.
- Two kinds of poor ground. Eroded knolls (Storden soil: thin, low organic matter, droughty) lose most in dry years in both crops. High-lime flats (Harps soil) lose in soybeans, most in wet years, and are near normal in corn. An average over all years puts them close together (about 82 and 90), and in the Ditch Quarter they nearly touch. Cores, conductivity and elevation separate them. They need different seed, variety and fertilizer decisions.
- Combine calibration and one farm legend. Combine C2 cut the North Eighty every year through 2024 and read about 10 to 12 percent high against settled bushels. It also cut the east side of the Ditch Quarter in 2020 and 2023. Uncorrected, the North Eighty's better ground averages about 107 and looks equal to the Home Quarter's best (109). Corrected, it is about 98. Cores show gravel at 20 to 30 inches, which explains it.
- Two Veris dates. The west half of the Ditch Quarter was surveyed in dry soil in October 2022 and the east half in moist soil in April 2023. The west reads about 30 percent low. Uncorrected, the west end of the lime flat looks like ordinary good ground. Three lines overlap and give the factor.
- Five kinds of ground, four classes, a 3.0-acre minimum and a 120-foot width. The wet centre of Basin 2 is only about 2.2 acres and its lime rim is about 80 feet wide, so neither can stand alone. Together they make about 4.4 acres. The rim of Basin 1 and a 1.0-acre knoll at 44.74531, -95.02591 are also too small and must join their neighbors.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Southeast pothole of the Home Quarter (Basin 2, never tiled) is not rated as top ground. | The point 44.74360, -95.02378 falls in a part that is not Zone 1, is marked STABLE = N, and has LIMIT naming ponding, drowning or lack of drainage. The part takes in the pothole and its rim, about 3 to 7 acres (reference 4.4). |
| c2 | 9 | Northwest pothole (Basin 1, tiled November 2020) is rated on its performance since tiling. | The point 44.74701, -95.02796 is in Zone 1 with the ground around it. The memo says the 2018 and 2019 losses there no longer count because tile went in after the 2020 harvest, and cites the wet year 2024, when it was cut and yielded about 100 to 108 percent of benchmark. |
| c3 | 7 | Blank harvest areas are treated as lost crop, not as missing data. | The memo or zone attributes show that the Home Quarter acres not cut in 2018 (5.2), not planted in 2019 (5.3) and not cut in 2024 (2.4) were in the potholes and count as zero or near zero for Basin 2. Its EXP\_IDX is 65 to 90 (reference 85 with the rim, about 72 to 83 for the wet centre alone), not 105 or more. |
| c4 | 11 | Eroded knolls and high-lime flats are in different zone classes. | At least 6 of the 7 knoll points share one class: 44.74371,-95.02914; 44.74748,-95.02365; 44.74719,-95.01308; 44.74326,-95.01921; 44.75179,-95.02856; 44.75052,-95.02551; 44.75203,-95.02277. All 3 lime-flat points are in a different class: 44.74527,-95.01664; 44.74488,-95.01799; 44.74787,-95.01825. Knolls total about 32 to 48 acres and the lime flats about 18 to 28 acres. |
| c5 | 7 | Lime-flat ground is shown to be good for corn and poor for soybeans, with the cause. | The memo reports the split on the Ditch Quarter flats, with corn near 100 (97 to 106) and soybeans near 80 (74 to 84), and names iron deficiency chlorosis in soybeans from high pH, carbonates and salts (cores: pH 8.1 to 8.2, CaCO3 17 to 23 percent, salts 1.6 to 2.1 dS/m). |
| c6 | 11 | North Eighty has no top-class ground, because its old combine's monitor read high. | No Zone 1 in field F2. The points 44.75037,-95.03024; 44.74992,-95.02279; 44.75262,-95.02570 carry the same class as the medium ground in the other fields (44.74497,-95.02948 and 44.74830,-95.01231). The memo says combine C2 read about 10 to 12 percent above settled bushels on this field in 2018 to 2024, and that the corrected index for the better ground is about 94 to 103. |
| c7 | 7 | The two Veris survey dates in the Ditch Quarter are brought to one level before use. | The memo says the October 27, 2022 west side read low against April 19, 2023 and was adjusted, with a factor of about 1.35 to 1.5 from the overlapping lines near longitude -95.0157. No zone edge follows that north-south line, and the large lime flat crosses it as one part: 44.74488,-95.01799 and 44.74569,-95.01522 have the same class. |
| c8 | 7 | Expected yield index values match the corrected record for each kind of ground. | EXP\_IDX is stated against the tenant average (100) and falls in these ranges: best ground 106 to 113, medium 94 to 104, knolls 77 to 87, Ditch Quarter lime flats 85 to 95. At least 90 percent of parts are in range. |
| c9 | 6 | Memo explains how five kinds of ground were fitted into four classes, and the cost. | The memo recognizes best, medium, eroded knoll, high-lime flat and undrained pothole ground, says which two share a class, and gives a reason and what is lost. Best choice: the pothole and lime flats share a class, both being low, wet ground with a soybean risk. Another pairing earns full points if defended with figures and knolls are not pooled with lime flats. |
| c10 | 6 | Zone file is geometrically sound and meets the size and width limits. | Loads in WGS 84 in the right place. Every part is at least 3.0 acres. No part is narrower than 120 feet for most of its length. Gaps and overlaps are under 0.1 acre per field. Edges are smooth, with no stair steps. Field totals are about 152.4, 78.4 and 147.9 acres. |
| c11 | 4 | Soil survey lines and crop productivity index are used as background, with reasons. | Zone edges do not copy soil map lines, and the memo gives at least one sound reason: the 1:12,000 survey is too coarse and misses knolls and lime areas (the large lime flat is mapped as Webster, index 93); or the index of 86 for the pothole soil assumes artificial drainage that Basin 2 does not have. |
| c12 | 5 | Memo answers Edward's claims about the southeast low ground and North Eighty clearly and fairly. | Each gets a direct answer Raul could say aloud in front of Edward. Southeast low ground: he is right about dry years 2021 and 2023, but nothing was cut there in three of eight years. North Eighty: the monitor did show it level with the Home Quarter, but elevator bushels do not. Plain words, within two pages. |
| c13 | 5 | Map set is ready to hang on the wall and be read by a landowner. | Farm page plus three field pages. The same four colors are used throughout and are easy to tell apart. Part labels and acres are legible and not overlapping. Scale bar, north arrow, date and plain class names are present, and nothing is clipped. Acres agree with the zone file and memo. |
| c14 | 4 | Basin 2 is treated as ground that cannot simply be tiled later. | The memo reads the 'FW' determination as farmed wetland and says that new drainage there would put farm program eligibility at risk (the Swampbuster rule), so the zone should be planned as undrained. It does not recommend tiling. |

Fatal mistakes:

- The zone file will not open, or its polygons do not fall on the three Renville County fields near 44.75 north, 95.02 west.
- One or more of the three fields is not zoned.
- Zone numbers mean different things in different fields, for example each field split separately into its own high, medium and low, so the file cannot serve as one farm legend.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
