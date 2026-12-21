# Map the soils of a solar site

[All jobs](../../../README.md) › [Science](../../README.md) › [Conservation Scientists](../README.md) › demanding assignment for O\*NET task 22162

> **O\*NET task:** Develop soil maps.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn auger logs, pits, lab data, old borings and survey grids into a finished soil map, legend and cover note for a 600-acre solar site. |
|:---|:---|
| Employer (invented) | Osage Plains Energy, Kansas City, MO |
| To hand over | PDF map sheet, GeoJSON soil map, Excel workbook and two-page Word cover note |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **20 minutes**, so 99.2% of a person's time is saved (three judges: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Terrence Palmer <tpalmer@osageplainsenergy.com>  
> **To:** Soil Scientist, Land and Soil Resources  
> **Date:** Tuesday, July 14, 2026, 8:12 AM  
> **Subject:** Dolan Creek soil map, due Friday
>
> The Dolan Creek field work is finished and the lab report came in last week. I need you to make the soil map for the site.
>
> It is for Priya Little in Civil Design. Her group sets topsoil stripping depths and stockpiles from it, one depth per map unit, and they start on the grading sheets Monday. Adam Alvarez will load the digital file into the plan set base. The sheet also goes to Cass County with the site permit, so it has to stand up on its own.
>
> Please send me:
>
> 1. The map sheet, PDF.
> 2. The digital map, GeoJSON.
> 3. The workbook with the map unit legend and the boring correlation, .xlsx.
> 4. A cover note to Priya, .docx, two pages at most. Tell her what is on the map, how the calls that matter to her were made, and where she should not lean on it.
>
> ES-417 covers scale, symbols, attributes and the rest of the format. Follow it.
>
> What you have:
>
> - 2026 auger logs. Kai Rios did the borings on the west half and Dylan Hernandez the east half.
> - Logan Brown's pit descriptions.
> - The lab report on the auger samples.
> - The 1981 soil borings from the old coal reserve file. We paid for those once already, so use them where they help.
> - Field feature list, sizes taped or paced by the crew.
> - EM survey from May. Readings are corrected to 25 C.
> - 5 m elevation grid. Horizontal is meters, elevation is feet.
> - Bare soil image from April 22, red band, 2.5 m pixels, with its world file. Crop ground only; the rest was in grass.
> - Base layers: site boundary, streams, road, pipeline, section corners and the published county soil survey.
>
> Kai, Dylan and Logan are on the Bates County job with no signal this week, so work from what is in the files. The crew will not be going back out before grading starts. Where the evidence leaves a call open, make it and say so in the note.
>
> Terrence
>
> Terrence Palmer  
> Manager, Land and Soil Resources  
> Osage Plains Energy, Kansas City, MO

Files that came with it ([all of them as text](inputs-as-text.md)):

- [1981\_coal\_reserve\_soil\_borings.pdf](inputs/1981_coal_reserve_soil_borings.pdf) · PDF, 11 KB
- [ES-417\_soil\_mapping\_rev4.docx](inputs/ES-417_soil_mapping_rev4.docx) · Word document, 38 KB
- [auger\_logs\_2026.xlsx](inputs/auger_logs_2026.xlsx) · Excel workbook, 43 KB
- [bare\_soil\_red\_2026-04-22.pgw](inputs/bare_soil_red_2026-04-22.pgw) · PGW file, 1 KB
- [bare\_soil\_red\_2026-04-22.png](inputs/bare_soil_red_2026-04-22.png) · picture, 242 KB
- [base\_layers.geojson](inputs/base_layers.geojson) · map data, 21 KB
- [dem\_5m\_navd88\_ft.asc](inputs/dem_5m_navd88_ft.asc) · ASC file, 642 KB
- [em\_survey\_points.csv](inputs/em_survey_points.csv) · CSV table, 158 KB
- [field\_features.csv](inputs/field_features.csv) · CSV table, 1 KB
- [lab\_report\_PSA\_2026-07-08.pdf](inputs/lab_report_PSA_2026-07-08.pdf) · PDF, 7 KB
- [pit\_descriptions\_2026-06.docx](inputs/pit_descriptions_2026-06.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Dolan\_Creek\_Cover\_Note.docx](output/Dolan_Creek_Cover_Note.docx) · Word document, 39 KB
- [Dolan\_Creek\_Soil\_Map.geojson](output/Dolan_Creek_Soil_Map.geojson) · map data, 75 KB
- [Dolan\_Creek\_Soil\_Map.pdf](output/Dolan_Creek_Soil_Map.pdf) · PDF, 706 KB
- [Dolan\_Creek\_Soil\_Workbook.xlsx](output/Dolan_Creek_Soil_Workbook.xlsx) · Excel workbook, 40 KB

Dolan\_Creek\_Soil\_Map.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Dolan_Creek_Soil_Map.pdf, page 1" width="420"></a>

Dolan\_Creek\_Cover\_Note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Dolan_Creek_Cover_Note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Terrence,
>
> The Dolan Creek soil map is finished: the map sheet, the GeoJSON, the workbook and the cover note to Priya. It has 12 map units plus the stock pond, which is the most ES-417 allows, and covers 601.7 acres. The polygons fill the site boundary with no overlaps.
>
> **What Priya will notice first**
> - Three units have no topsoil to salvage, 23.7 acres in all. They are the severely eroded slopes (ShC3), the overwash fans at two draw mouths (ZoAw) and the old coal test pit (UdC).
> - The moderately eroded side slopes (ShC2, 91 acres) have only 7 in.
>
> **Calls I made that you should know about**
> - **1981 borings:** Their coordinates are on the old NAD27 datum, so I moved them about 690 ft to match your section corners. I used them for soil type and depth to rock only. The side slopes have lost 5 in. or more of topsoil since then.
> - **1981 boring not used:** I dropped 81-13, because the 1983 test pit later dug out that ground.
> - **Kai's clay estimates:** They run about 6 points low against the lab, so I went by the lab. Taken as written, they would have put a false soil line down the middle of the site.
> - **Steep side slope (SnOkD):** Limestone and shale alternate there in bands 21 to 41 ft wide. ES-417 does not allow a delineation that narrow, so they are mapped together. One stripping depth works, but the map cannot say where the hard rock is.
> - **Overwash fans (ZoAw):** I set topsoil at 0 because the pale wash on top is very low in organic matter. The old topsoil is buried under 10 to 28 in. of it.
>
> **What still needs attention**
> - **Rock borings:** Get these before anyone fixes cuts or foundations in SnOkD or on the limestone bench (OkC).
> - **Test pit fill:** It has voids, and neither its depth nor its strength has been tested.
> - **Line accuracy:** I estimate about 25 ft on crop ground and 50 ft in grass. That is my judgment and has not been checked in the field.
> - **Title block:** "Prepared by," "Checked by" and "Approved by" are blank for you to fill in before the sheet goes to Cass County. I dated the sheet and the note July 17.
>
> Files are in output/:
> - Dolan_Creek_Soil_Map.pdf
> - Dolan_Creek_Soil_Map.geojson
> - Dolan_Creek_Soil_Workbook.xlsx
> - Dolan_Creek_Cover_Note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The map, depths and reasoning are sound and follow the standard. But the designer would strip 43 inches across the creekside unit without knowing one spot has 28 inches of poor wash on top, which could spoil the stockpile.
  - Warn in the cover note, and in the map and workbook legends, that creekside unit KeA has pale wash and no usable topsoil at boring 26-163, so check before stripping there. (20 minutes)
- **20 minutes** (counts). The map, digital file and depths are sound and usable. But the grading designer would strip 43 inches everywhere along the creek, unaware that one spot has poor washed-in soil on top that would spoil the stockpile.
  - Warn in the note and map legend that creekside boring 26-163 found 28 inches of pale wash on top, so the 43-inch stripping depth must not be used around it. (20 minutes)
- **25 minutes**. The map, depths and reasoning are sound and follow the company standard. But the designer needs a warning about one creekside spot without usable topsoil, and the gully is drawn in the wrong place in the file being loaded.
  - Warn in the cover note that one creekside boring (26-163) has 28 inches of pale wash on top, so crews must check there before stripping 43 inches. (10 minutes)
  - Move the gully line about 40 feet east to the crew's surveyed point in the digital map and on the sheet, as the workbook says was done. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note gives 43 in. of topsoil for the creekside unit KeA without warning that one of its nine borings (26-163) has 28 in. of pale wash on top and no usable topsoil. Stripping to 43 in. there would contaminate the stockpile. *(missing)*
2. The workbook says the gully line was moved 40 ft east to pass through the crew's surveyed point. It was not: the digital map and the sheet both draw it about 40 ft west of that point. *(fact or figure)*

Slips that would do no harm:

1. The note and sheet say 1 of 10 borings east of 377,000 E in the steep unit hit limestone. They leave out a 1981 boring plotted there that also hit it, without saying so. The full count is 2 of 11. *(fact or figure)*
2. The legend lists the minor soil in KeA as 'Zook, overwash'. The only boring behind it has wash over 20 in. thick, which the workbook itself classes as a different, Nodaway-like soil. *(fact or figure)*
3. The letter N on the map's north arrow is hidden behind the map frame, leaving a bare arrow with two black specks above it. The words 'Grid north' beside it still give the direction. *(layout or craft)*

The verdict: A sound, usable soil map: soil names, boundaries, acreages and stripping depths hold up against the field and lab evidence. It needs a warning about one no-topsoil spot in the creekside unit, and the gully line does not match what the workbook says.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It reconciles old-datum borings, biased clay estimates, erosion since 1981 and mixed rock into one usable stripping depth per unit, with reasons given. | It catches the old-datum shift, biased field clay estimates and outdated 1981 topsoil depths, then turns them into one usable stripping depth per unit. | It reconciles conflicting evidence (old-datum borings, biased clay estimates, buried topsoil, coal pit fill) into one usable stripping depth per unit, with reasons. |
| What holds it back | The note gives 43 in. of topsoil along the creek without warning that one boring there found 28 in. of pale wash on top. | The note gives 43 inches of topsoil along the creek without warning that one boring there has 28 inches of pale wash on top. | The note gives 43 inches of topsoil along the creek without warning that one of nine borings there found pale wash and no usable topsoil. |
| Why this grade | The map, digital file, workbook and note are complete, agree with each other and follow the company standard. Hidden problems in the source data were caught. One missed creekside warning and a misplaced gully line are limited, fixable faults. | All four pieces are complete, follow the company standard and are ready to use Monday. The hard calls are sound and explained. The missed creekside warning and misplaced gully line are real but local errors. | All four files are usable, follow the company standard and avoid the traps in the old data. The missing creekside warning and misplaced gully line are real but local faults, fixed with a sentence and a small edit. |

<details>
<summary>1 report that did not hold when checked</summary>

- The unit is named and described as 9 to 14 percent slopes, but more than half of it is outside that range and more than a quarter is steeper than 14 percent. Only the workbook Decisions sheet says the unit runs from 5 to 20 percent. The sheet, which has to stand on its own for the county, and the note to Priya do not say so.
  - Dropped: Slope figures check out, but ES-417 forces one slope class, median slope is in D, and the workbook explains it. A defensible naming choice.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the polygons: 601.67 ac, gap and overlap under 0.5 sq m, and the acres attributes match the geometry. Pass
- Buffered every delineation to 100 ft: no neck pinches off. Pass
- Placed all 150 auger borings in the polygons: the map unit in the workbook matches for every one, and coordinates match the logs. Pass
- Recomputed the topsoil medians and ranges by unit from the horizon logs: they agree (KeA median is 43.5, shown as 43). Pass
- Recomputed the 1981 datum shift from the four section corners (16.75 m west, 210.02 m north) and checked elevations against the grid. Pass
- Checked the 1984 pit corners after the shift against UdC, and that 81-13 falls inside it. Pass
- Compared lab clay with feel clay: Rios averages about 6 points low, Hernandez about 0. Pass
- Overlaid the ShC3, ZoAw and KeA lines on the bare soil image: they follow the tones within the stated accuracy. Pass
- Recounted limestone hits in SnOkD east and west of 377,000 E: the stated count leaves out 1981 boring 81-22. Fail
- Computed slopes from the 5 m grid by unit: all fit their class except SnOkD, where over half the area is outside 9 to 14 percent
- Checked for included borings with no topsoil that the note does not flag: 26-163 in KeA. Fail
- Checked the sheet size (34 by 22 in.), scale, section A-A' breaks, vertical exaggeration and labels: good, except the north arrow letter is hidden

Inspector 2:

- GeoJSON topology and acres: 22 polygons fill the 601.7 ac boundary with no overlaps and only rounding slivers; recomputed acres match the workbook, legend and note
- 100 ft minimum width: no polygon splits or necks under 100 ft in an inward-buffer test; only sharp corners are lost
- ES-417 format: ANSI D sheet, 12 units plus water, a symbol in every delineation, and the required attributes and sheet elements are all present
- Point-in-polygon for all 2026 borings, pits and 1981 borings: all match the map unit in the Correlation sheet
- 1981 datum shift: recomputed from four section corners as 16.75 m west and 210.02 m north; shifted elevations fit the DEM with mean -0.5 ft and SD 1.5 ft, as claimed
- Topsoil medians and ranges by unit recomputed from horizon logs: agree, apart from rounding (KeA is 43.5)
- Clay feel against lab: Rios averages 6.4 points low and Hernandez about 0; matches the workbook
- Slope classes against the DEM, and contact elevations (931, 917, 886, 863 ft): agree
- Image and EM overlay: ShC3, the overwash fans, Kennebec and Zook lines follow the image tone; the test pit outline matches the shifted memo corners
- Spot features against field\_features.csv: all plotted at the crew coordinates except gully FF-06, which is 40 ft off
- Rock-count statement for SnOkD: correct for 2026 borings only; it leaves out 1981 borings 81-21 and 81-22, which are plotted in the unit
- Component lists against correlation: agree except for KeA boring 26-163

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COORDINATES: NAD83 UTM 15N, metres. Kai Rios logged 26-001 to 26-079 (west of about E 377,005); Dylan Hernandez logged 26-101 to 26-171.
   - The work **agrees**
2. CLAY CORRECTION: Kai, 24 lab pairs, lab minus feel averages +6.4 points (4.1 to 8.9), ratio 1.21. Dylan, 23 pairs, average -0.2, ratio 1.00. An added constant, a ratio or a regression is acceptable. Clay averaged over the upper 20 in. of the clay-enriched subsoil in Kai's loess borings is 32 to 34.5 as logged and 38 to 42 in truth; the fine / fine-silty line is 35. Pits P1 (Macksburg, west half) and P6 (Sharpsburg, west half), the EM survey and the county survey all agree.
   - The work **agrees**
3. CORRECT SERIES, 2026 BORINGS (prefix 26-): Macksburg 001 002 004 005 008 009 015 016 031 101 102 103 104 109 112 115. Sharpsburg, slight erosion 003 006 007 010 011 013 014 019 021 032 105 106 107 108 110 111. Sharpsburg, class 2 erosion 017 018 020 023 027 028 029 033 037 045 113 116 117 120 122 130 134 136 138. Sharpsburg, class 3 erosion 012 022 024 038 114 121 123 124 135. Oska 025 026 034 039 040 044 046 047 050 053 054 056 119 126 133 137 139 143. Snead 041 058 125 127 128 129 131 140 141 145 150. Greenton 042 043 048 049 052 055 057 063 118 132 142 144 148 153 161. Sampsel 051 059 060 062 064 069 146 147 149 151 156 158 159. Kennebec 071 073 074 075 076 155 162 164 169. Zook 061 070 072 077 078 079 152 157 160 168 170 171. Zook overwash 065 067 068 165 166 167. Nodaway 066 154 163. Udorthents 030 035 036. Pits: P1 Macksburg, P2 and P6 Sharpsburg, P3 Oska and Snead, P4 Greenton, P5 Zook.
   - The work **agrees**
4. MAP UNITS, REFERENCE ACRES (acceptable range), MAIN SOIL SHARE OF BORINGS, TOPSOIL RV and range in inches:
   - The work **agrees**
5. MkA Macksburg silty clay loam 0-2%: 93 (80-107), 88%, 16-17 (14-18). ShB Sharpsburg silty clay loam 2-5%: 82 (65-98), 88%, 15 (13-16). ShC2 same, 5-9% moderately eroded: 81 (65-100), 85%, 7 (6-8). ShC3 same, 5-9% severely eroded: 13 (9-18), 88%, 0. OkC Oska silty clay loam 5-9%: 42 (32-53), 85%, 13 (10-14), hard limestone at about 26-37. SnOkD Snead-Oska complex 9-14%: 44 (34-58), 53/37/10, 12 (10-14), shale at 25-34 or limestone at 26-37. GrC Greenton silty clay loam 5-9%: 46 (35-57), 85%, 13 (12-15). SaB Sampsel silty clay loam 2-5%: 46 (36-57), 92%, 15 (14-19). KeA Kennebec silt loam 0-2%: 65 (50-80), 89%, full dark layer 41-45 (a shallower practical limit is fine if explained). ZoA Zook silty clay loam 0-2%: 77 (62-92), 92%, 28 (25-29). ZoA with overwash letter, Zook silt loam overwash 0-2%: 8.6 (6-12), 75% with 25% Nodaway; 10-15 of pale silt over dark clay. Ud Udorthents: 4.0 (3.5-4.5). W Water: 1.5 (1.3-1.7). Site total 601.7. That is 12 soil units plus water, which is exactly the limit in ES-417. Two similar units may be combined with a reason, but ShC3 may not be merged into ShC2.
   - The work **agrees**
6. 24 CHECKPOINTS (E, N): MkA 377200,4264960; 376230,4264975. ShB 376270,4264450; 377775,4264470. ShC2 377675,4264315; 376230,4264170. ShC3 377100,4264310; 377775,4264135. OkC 376495,4264100; 377680,4264030. SnOkD 377110,4264075; 376270,4263995. GrC 377630,4263905; 376240,4263915. SaB 377150,4263855; 376255,4263830. KeA 377255,4263540; 376255,4263625. ZoA 377110,4263730; 376235,4263440. Zook overwash 376730,4263710; 377360,4263650. Ud 376335,4264220; 376380,4264175.
   - The work **agrees**
7. 1981 DATUM: the file never names a datum. The quadrangle (1971, photorevised 1979) predates NAD83, so its UTM grid is NAD27. The four section corners in the report differ from those in base\_layers.geojson by about 16 m E and 209 m N. Unshifted, recorded elevations miss the grid by up to 66 ft; shifted, they agree within about 4 ft. Shifted positions: 81-05 376385,4264440; 81-08 377195,4264480; 81-13 376368,4264198; 81-14 376920,4264290; 81-16 377150,4264285; 81-18 377755,4264260; 81-20 376325,4264070; 81-21 376545,4264080; 81-22 377615,4263985. Pit corners shifted: 376411,4264135; 376424,4264266; 376299,4264276; 376284,4264147.
   - The work **agrees**
8. EROSION (Soil Survey Manual): class 1 is under 25 percent of the original surface layers lost, class 2 is 25 to 75, class 3 is over 75. Against 16 in. at P2, 12 in. or more left is class 1 and 4 to 12 in. is class 2. At ShC3 nothing of the old surface is left; the plow layer is mixed subsoil. Calling the ShC3 pedons a taxadjunct or an Alfisol (Mollic or Typic Hapludalfs) is correct and welcome but not required.
   - The work **agrees**
9. OVERWASH (Keys to Soil Taxonomy): new material must be at least 50 cm (20 in.) thick before the soil below counts as buried.
   - The work **agrees**
10. MINIMUM DELINEATION: about 1/4 by 1/4 inch on the sheet; at 1:6,000 that is 125 by 125 ft, 0.36 acre.
   - The work **does not give this**: Work applies the company's 100 ft minimum width; no minimum area was requested.
11. EM: a thin line of very high readings running southwest to northeast is the steel gas pipeline, not a soil.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Kai Rios's feel estimates run about 6 points low in clay; Dylan's do not. Seen only by joining the lab report to the describer column in auger\_logs\_2026.xlsx and knowing that 35 percent clay divides fine from fine-silty series. Taken as logged, the west half becomes Sibley, Higginsville and Colo, with a false soil line along the crew boundary. A professional calibrates to the lab and re-correlates.
- Shale bedrock is logged as a 'C' horizon with 'no refusal' at 60 inches. The notes describe bedded, unbroken shale with roots stopped on top, which is a paralithic contact. With the P3 trench this makes the side slope a Snead-Oska complex, not Greenton and not single-soil polygons.
- 1981 coordinates are on the NAD27 grid but the file does not say so. The quadrangle date, section corners in two files and ground elevations reveal it. Shift about 16 m west and 209 m north.
- 1981 topsoil is thicker than today's after decades of row crops, and one 1981 boring lies in a pit dug in 1983. After shifting, use the old borings for subsoil and rock only, and retire 81-13.
- The severely eroded areas still have a 6 to 7 inch plow layer, which looks like moderate erosion by thickness alone. Color, clay, organic carbon, the bare soil image and the fencerow pit show it is plowed subsoil: class 3, no topsoil.
- Fresh silt over black clay at the mouths of the draws looks like Nodaway. It is under 20 inches thick in most borings, so it is an overwash phase of Zook. The 12-unit limit, 100 ft width rule and minimum size at 1:6,000 push small bodies to spot symbols.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Upland loess soils carry the same series names on both sides of the line between the two crews. | Lab clay is about 6 points (a factor of about 1.2) higher than Kai Rios's feel estimates and about equal to Dylan Hernandez's. The worker corrects Kai's clay, so his ridge borings come out 'fine' (35 percent clay or more), and maps Macksburg and Sharpsburg on both the west and east halves. No Sibley or Higginsville map unit. No soil boundary runs north-south along E 377,005 on the uplands. The workbook or note states the correction. |
| c2 | 5 | West-half dark flood plain soils are correlated to Zook, not Colo. | Borings 26-061, 070, 072, 077, 078 and 079 (logged near 33 to 34 percent clay, about 40 percent after correction) are Zook. The flood plain away from the channel is one Zook unit on both halves, with no Colo unit. |
| c3 | 9 | Borings that reached shale in place are called Snead, even though the logs say 'no refusal'. | Bedded, unbroken shale that roots do not enter is recognized as bedrock (Cr, paralithic contact) at 25 to 34 inches. These are Snead: 26-041, 058, 125, 127, 128, 129, 131, 140, 141, 145, 150 (at least 10 of 11). Greenton borings with loose or turned shale bits and no bedding, such as 26-043, 048, 132, 142, stay Greenton. The legend gives Snead a restrictive layer of soft shale at roughly 25 to 34 inches (20 to 40 accepted). |
| c4 | 9 | The steep side slope is one Snead-Oska complex, separate from the Oska shoulder above it. | The 9 to 14 percent side slope is one complex, Snead named first, with composition near 53 percent Snead, 37 percent Oska, 10 percent Greenton (each within about 12 points). The reason given is that the two soils alternate over distances too short to map (pit P3 trench: 21 to 41 ft bands). The shoulder above, 5 to 9 percent, is a separate Oska unit. |
| c5 | 7 | The 1981 borings are moved from NAD27 to NAD83 before being plotted. | The 1981 coordinates are recognized as NAD27 and moved about 16 m west and 209 m north (accept 10 to 22 m west and 200 to 216 m north). Check: 81-20 plots near E 376,325, N 4,264,070 and 81-08 near E 377,195, N 4,264,480, each within 12 m. The correlation table shows the shifted coordinates and the note or workbook says why. |
| c6 | 6 | 1981 borings support subsoil and rock calls only, not present topsoil thickness or erosion class. | The worker says topsoil has been lost since 1981 and leaves 1981 surface thickness out of the salvage figures and erosion classes. Example: 81-14, 81-16 and 81-18 logged 10 to 12 inches of topsoil where 2026 borings find none. Boring 81-13 is marked as no longer valid because it lies inside the 1983-84 sample pit. |
| c7 | 9 | Severely eroded Sharpsburg is its own unit, with little or no topsoil to salvage. | A class 3 unit (ShC3) covers two light-toned bodies near E 377,041, N 4,264,304 and E 377,747, N 4,264,175, together 9 to 18 acres. The worker explains that the 6 to 7 inch plow layer there is subsoil (10YR 4/3 to 4/4, about 38 percent clay, low organic carbon). Salvage depth is given as 0, or no more than 2 inches. |
| c8 | 6 | Sharpsburg erosion classes rest on the cemetery fencerow pit, with correct salvage depths. | Pit P2, 16 inches of topsoil, is used as the uneroded reference. The 5 to 9 percent Sharpsburg is class 2 (ShC2), about half the original surface lost, salvage about 7 inches (6 to 8), range near 6 to 8. The 2 to 5 percent Sharpsburg has no erosion number, salvage about 15 inches (13 to 16). |
| c9 | 6 | The two silt fans at the mouths of the draws are Zook, overwash phase, not Nodaway. | Two delineations near E 376,730, N 4,263,710 and E 377,360, N 4,263,650, together 6 to 12 acres, are named Zook with an overwash phase. Reason: the new silt is 10 to 15 inches thick at 26-065, 067, 068, 165, 166 and 167, under the 20 inches (50 cm) needed for a separate soil. Nodaway (28 inches at 26-066 and 154) is a minor component. The legend or note warns that pale silt lies over the dark soil. |
| c10 | 4 | The old coal sample pit is mapped as Udorthents in its true position. | One delineation of 3.5 to 4.5 acres, centered within 20 m of E 376,355, N 4,264,207, containing borings 26-030, 035 and 036. It comes from the 1984 memo corners after the NAD27 shift. No salvageable topsoil, or only the thin 3 to 5 inches of mixed sod, flagged as unsuitable. |
| c11 | 5 | Small features are spot symbols; only bodies large enough for the scale are polygons. | The stock pond (about 1.5 acres) is a Water polygon. The two seeps (0.2 to 0.25 acre), small pond, two severely eroded spots, old foundation, ledges and gully are point or line symbols, on the sheet and in the GeoJSON. The worker cites a minimum delineation near 0.36 acre at 1:6,000 (accept 0.3 to 0.4). |
| c12 | 10 | Soil lines sit where the ground and borings put them, at 24 checkpoints. | At least 21 of the 24 checkpoints in 'answers' fall in the listed unit, and at least 10 of the 13 unit acreages fall in the listed ranges. Lines follow contours around the draws, not straight edges between borings. If a unit has the wrong name (already marked down elsewhere) but the right outline, count it as right here. |
| c13 | 8 | The printed map sheet reads like a published soil map. | The site measures about 10.6 inches (268 mm) across on a 22 by 34 inch page, so the scale is truly 1:6,000. Lines are smooth, with no stair-steps, slivers or necks under 100 ft. Every delineation has a legible symbol that does not collide with others. Contours and borings sit quietly behind the soil lines. The legend and spot symbols match the map, with no more than 12 soil units. |
| c14 | 5 | The note gives Priya the few facts that would change her stripping plan, with limits. | In plain words and within two pages it covers at least four: no topsoil on ShC3; hard limestone and soft shale mixed within the side slope unit, so one depth to rock cannot be assumed; pale silt over dark soil on the fans; made land in the old pit; minor soils inside units; boundaries accurate only to mapping scale and unsuited to staking foundations. |

Fatal mistakes:

- The map sheet or the digital map is missing, will not open, or leaves a large part of the site unmapped.
- Soil lines are only cells or straight edges around borings, or a copy of the published county survey, with no relation to the ground.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
