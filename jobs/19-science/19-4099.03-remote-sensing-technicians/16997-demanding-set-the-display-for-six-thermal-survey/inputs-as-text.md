# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2025\_sheet\_block\_C.png

[Open the file](inputs/2025_sheet_block_C.png) · picture, 1.0 MB

Picture, 1430 x 1105 pixels (1,031 KB).

## DM-417\_thermal\_image\_display\_rev5.docx

[Open the file](inputs/DM-417_thermal_image_display_rev5.docx) · Word document, 39 KB

Document DM-417, revision 5. Effective 12 January 2026. Replaces revision 4 (March 2023).

#### 1. What this covers

How winter thermal survey images of the downtown steam system are put on paper and on the dispatch board. It does not cover flying the survey or calibrating the sensor. A set is all the blocks from one survey, however many nights it took to fly.

#### 2. Block files

Each block arrives as one TIFF with three layers, all on the same 0.5 m grid.

| **Layer** | **Contents**                                                                                                                                            |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1         | Apparent temperature in counts. Degrees C = counts x 0.04 - 273.15. Zero means no image.                                                                |
| 2         | Surface code: 1 asphalt, 2 concrete, 3 roof, 4 grass or soil, 5 steel plate (galvanized). Lids and castings carry the code of the pavement they sit in. |
| 3         | Steam corridor: 1 inside, 0 outside. The corridor is 6 m either side of a main, and 3 m either side of a service up to 29 m from the main.              |

#### 3. Excess temperature

Severity is judged on excess temperature, which is the pixel less its background. Background is the median of all imaged pixels of the same surface code, outside the corridor, in the same block. Work out asphalt and concrete separately.

Classes apply only to asphalt and concrete inside the corridor. Everything else is shown as plain thermal gray for orientation.

#### 4. Classes

| **Class** | **Excess (C)** | **What the crews do**          |
|-----------|----------------|--------------------------------|
| 1         | 4 to under 9   | Note only                      |
| 2         | 9 to under 18  | Monthly lid check              |
| 3         | 18 to under 30 | Open and repair within 14 days |
| 4         | 30 and over    | Crew there the same day        |

The same classes go on every sheet in the set. Someone holding any two sheets side by side has to be able to take the same class as the same severity.

The limits came out of the 2019 and 2021 surveys, checked against what crews found when they dug. Those nights were calm, with wind under 5 mph, dry pavement and at least four hours after sunset.

#### 5. Hot spots

A hot spot is a patch inside the corridor that reaches Class 1 or higher. Its peak is the mean of its hottest 2 x 2 pixels (1 square meter), and its class comes from that peak. If the peak is within 5 m of a structure on the watch list, the hot spot belongs to that structure. Main segments can run to 25 m either side of the listed point. Number any others N-01, N-02 and so on through the set.

On the image each pixel is painted by its own excess. The label carries the class of the hot spot.

#### 6. Sheets

- One page per block, US Letter landscape, north up, the whole block at 1 inch = 150 feet.

- Title, block letter, flight date, scale bar, north arrow and legend on every page.

- Every watch list structure in the block is labeled with its ID, whether or not it is hot. Hot spots also carry their class.

- Anything drawn on the image has to be explained in the legend.

- Sheets have to work on the mono laser printers in the trucks as well as on a screen.

#### 7. Dispatch board tiles

One PNG per block, 200 x 150 pixels, showing the whole block. The board takes 8-bit indexed PNG only, with 16 colors at most. Name each file with the block letter, for example tile_A.png. No lettering is needed, since the board adds its own.

#### 8. Settings workbook

One Excel workbook for the set with two tabs.

| **Tab**   | **One row for**                                           | **Columns**                                                                                                 |
|-----------|-----------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Settings  | Each block                                                | Asphalt and concrete background (C), gray display range, class limits used, and any other value set by hand |
| Hot spots | Each watch list structure and each new hot spot, by block | Block, ID, easting, northing, peak excess (C), class, remark                                                |

#### 9. Revisions

| **Rev** | **Date** | **Change**                                                                                            |
|---------|----------|-------------------------------------------------------------------------------------------------------|
| 3       | Nov 2021 | Class limits revised after the 2021 digs                                                              |
| 4       | Mar 2023 | Board tiles added                                                                                     |
| 5       | Jan 2026 | Scale fixed at 1 inch = 150 feet. Concrete background split from asphalt. Plate code added to layer 2 |

## FW\_thermal\_sheets\_what\_did\_we\_hate.eml

[Open the file](inputs/FW_thermal_sheets_what_did_we_hate.eml) · email, 3 KB

```
From: Bonnie Valdez <bvaldez@straitcityenergy.com>
To: Madison Spencer <mspencer@straitcityenergy.com>
Cc: Billy Payne <bpayne@straitcityenergy.com>, Wanda Boyd <wboyd@straitcityenergy.com>, Christopher Larson <clarson@straitcityenergy.com>
Date: Fri, 06 Mar 2026 16:48:12 -0500
Subject: FW: RE: thermal sheets, what did we hate last year

Madison, everybody's two cents, in one place. Read from the bottom.

Bonnie


-----Original Message-----
From: Christopher Larson
Sent: Friday, March 6, 2026 2:20 PM
To: Bonnie Valdez; Billy Payne; Wanda Boyd
Subject: RE: thermal sheets, what did we hate last year

I'm the odd one out, I liked them. I had Block C up on the wall at the city
right-of-way coordination meeting and nobody asked me a single question about
what a steam leak was. Big color sells it. If I get a vote: red for anything
we're going to open the street for. I'm bringing this year's to the same
meeting on Thursday the 12th, on a projector.

Chris Larson
Right-of-Way and Public Works Liaison


-----Original Message-----
From: Wanda Boyd
Sent: Friday, March 6, 2026 11:37 AM
To: Bonnie Valdez; Billy Payne; Christopher Larson
Subject: RE: thermal sheets, what did we hate last year

The sheets never reach us. We have the six tiles up on the board and my people
open 3 and 4 calls straight off those. From a chair. The board blows each one
up to about the size of a dinner plate. Last year we had a lid on Abbey that
was on Billy's sheet and not on our tile, and it sat for nine days before
anyone noticed, so I would like that not to happen.

Wanda
Dispatch


-----Original Message-----
From: Billy Payne
Sent: Friday, March 6, 2026 7:02 AM
To: Bonnie Valdez
Cc: Wanda Boyd; Christopher Larson
Subject: RE: thermal sheets, what did we hate last year

two things

1. red and green are the same color to me. always have been. half of last
years sheet was mud
2. we print them in the truck and the truck printer is black and white. comes
out all one gray. I ended up calling Kelly to ask which ones were which

also the hottest looking thing on block C was somebodys kitchen fan on a roof.
other than that I like having the numbers on there

Billy


-----Original Message-----
From: Bonnie Valdez
Sent: Thursday, March 5, 2026 4:15 PM
To: Billy Payne; Wanda Boyd; Christopher Larson
Subject: thermal sheets, what did we hate last year

Madison is doing the thermal sheets this year now that Kelly has moved over to
GIS. Stephanie flies the last blocks tonight. Anything you want different, tell
me by tomorrow.

Bonnie
```

## block\_A\_thermal.tif

[Open the file](inputs/block_A_thermal.tif) · picture, 441 KB

Picture, 800 x 600 pixels (441 KB).

## block\_B\_thermal.tif

[Open the file](inputs/block_B_thermal.tif) · picture, 462 KB

Picture, 800 x 600 pixels (462 KB).

## block\_C\_thermal.tif

[Open the file](inputs/block_C_thermal.tif) · picture, 487 KB

Picture, 800 x 600 pixels (487 KB).

## block\_D\_thermal.tif

[Open the file](inputs/block_D_thermal.tif) · picture, 474 KB

Picture, 800 x 600 pixels (474 KB).

## block\_E\_thermal.tif

[Open the file](inputs/block_E_thermal.tif) · picture, 472 KB

Picture, 800 x 600 pixels (472 KB).

## block\_F\_thermal.tif

[Open the file](inputs/block_F_thermal.tif) · picture, 474 KB

Picture, 800 x 600 pixels (474 KB).

## flight\_log\_2026-03.xlsx

[Open the file](inputs/flight_log_2026-03.xlsx) · Excel workbook, 9 KB

**Sheet: Lines**

| Thermal survey flight log, March 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cessna T206H, Willow Run (KYIP). Pilot on charter. Sensor operator S. Murphy. Times EST. Weather is KDET at the hour nearest the line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Date | Start | End | Hdg (deg) | Alt AGL (ft) | Ground speed (kt) | Preset | Air temp (F) | Dew pt (F) | Wind from (deg) | Wind (mph) | Gust (mph) | Sky | Pavement | Frames |
| A1 | 2026-03-03 | 23:08 | 23:10 | 270 | 2423 | 99 | H | 24 | 15 | 210 | 3 |   | Clear | Dry | 161 |
| A2 | 2026-03-03 | 23:17 | 23:20 | 90 | 2385 | 101 | H | 24 | 15 | 210 | 3 |   | Clear | Dry | 153 |
| A3 | 2026-03-03 | 23:26 | 23:28 | 270 | 2390 | 102 | H | 24 | 15 | 200 | 2 |   | Clear | Dry | 159 |
| B1 | 2026-03-03 | 23:41 | 23:43 | 90 | 2399 | 103 | L | 23 | 14 | 200 | 2 |   | Clear | Dry | 152 |
| B2 | 2026-03-03 | 23:50 | 23:53 | 270 | 2406 | 102 | L | 23 | 14 | 200 | 2 |   | Clear | Dry | 158 |
| B3 | 2026-03-03 | 23:59 | 00:01 | 90 | 2415 | 97 | L | 23 | 14 | 190 | 3 |   | Clear | Dry | 152 |
| C1 | 2026-03-04 | 00:14 | 00:16 | 270 | 2431 | 104 | L | 23 | 14 | 190 | 3 |   | Clear | Dry | 155 |
| C2 | 2026-03-04 | 00:23 | 00:26 | 90 | 2439 | 100 | L | 22 | 14 | 200 | 3 |   | Clear | Dry | 151 |
| C3 | 2026-03-04 | 00:32 | 00:34 | 270 | 2406 | 102 | L | 22 | 14 | 200 | 4 |   | Clear | Dry | 155 |
| D1 | 2026-03-05 | 23:12 | 23:14 | 90 | 2392 | 103 | H | 19 | 9 | 290 | 15 | 22 | Clear | Dry | 148 |
| D2 | 2026-03-05 | 23:22 | 23:25 | 270 | 2410 | 96 | H | 19 | 9 | 290 | 15 | 21 | Clear | Dry | 158 |
| D3 | 2026-03-05 | 23:32 | 23:34 | 90 | 2409 | 103 | H | 19 | 8 | 300 | 14 | 22 | Clear | Dry | 162 |
| E1 | 2026-03-05 | 23:47 | 23:49 | 270 | 2435 | 102 | L | 18 | 8 | 300 | 14 | 21 | Clear | Dry | 154 |
| E2 | 2026-03-05 | 23:57 | 00:00 | 90 | 2418 | 96 | L | 18 | 8 | 300 | 15 | 23 | Clear | Dry | 151 |
| E2R | 2026-03-06 | 00:08 | 00:10 | 270 | 2390 | 100 | L | 18 | 8 | 300 | 15 | 23 | Clear | Dry | 161 |
| E3 | 2026-03-06 | 00:18 | 00:20 | 90 | 2419 | 97 | L | 18 | 8 | 290 | 15 | 22 | Clear | Dry | 157 |
| F1 | 2026-03-06 | 00:34 | 00:37 | 270 | 2393 | 104 | H | 18 | 8 | 290 | 14 | 20 | Clear | Dry | 161 |
| F2 | 2026-03-06 | 00:44 | 00:46 | 90 | 2412 | 105 | H | 17 | 8 | 290 | 14 | 21 | Clear | Dry | 157 |
| F3 | 2026-03-06 | 00:54 | 00:56 | 270 | 2403 | 101 | H | 17 | 8 | 300 | 15 | 22 | Clear | Dry | 148 |

… (more columns in the original file)

**Sheet: Blocks**

| Delivered blocks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Block | File | Lines used | Upper left easting | Upper left northing | Columns | Rows | Pixel (m) |
| A | block\_A\_thermal.tif | A1, A2, A3 | 331180 | 4688760 | 800 | 600 | 0.5 |
| B | block\_B\_thermal.tif | B1, B2, B3 | 331580 | 4688760 | 800 | 600 | 0.5 |
| C | block\_C\_thermal.tif | C1, C2, C3 | 331980 | 4688760 | 800 | 600 | 0.5 |
| D | block\_D\_thermal.tif | D1, D2, D3 | 331980 | 4688540 | 800 | 600 | 0.5 |
| E | block\_E\_thermal.tif | E1, E2R, E3 | 331980 | 4688240 | 800 | 600 | 0.5 |
| F | block\_F\_thermal.tif | F1, F2, F3 | 331980 | 4687940 | 800 | 600 | 0.5 |
| NAD83 / UTM 17N. Counts are calibrated apparent temperature with emissivity set to 1.00, already registered to the 2024 base. Nothing else has been done to them. |   |   |   |   |   |   |   |

**Sheet: Sensor**

| Sensor: cooled LWIR, 640 x 512, 25 mm |   |   |   |   |   |
|---|---|---|---|---|---|
| Preset | Integration time (us) | Calibrated range low (C) | Calibrated range high (C) | NETD (mK) | Used for |
| L | 310 | -40 | 24 | 18 | Fine detail, cold scenes |
| H | 120 | -20 | 90 | 31 | General |
| X | 45 | 20 | 250 | 60 | Not used this survey |
| Blackbody checks |   |   |   |   |   |
| Night | Preset | Blackbody set (C) | Sensor read (C) | Time |   |
| 3 Mar | H | 5 | 5.1 | 22:31 |   |
| 3 Mar | H | 40 | 39.9 | 22:36 |   |
| 3 Mar | L | 5 | 5 | 22:42 |   |
| 5 Mar | H | 5 | 4.9 | 22:40 |   |
| 5 Mar | H | 40 | 40.2 | 22:44 |   |
| 5 Mar | L | 5 | 5 | 22:49 |   |

## thermal\_watch\_list\_2026.xlsx

[Open the file](inputs/thermal_watch_list_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Structures**

| Steam structures on the 2026 thermal watch list |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Coordinates NAD83 / UTM zone 17N, meters. GPS at lid or segment center, good to about 1 m. Export from asset records 4 March 2026, E. Willis |   |   |   |   |   |   |   |   |
| Structure ID | Type | Street | Between | Easting | Northing | Block(s) | 2025 class | Remarks |
| EJ-407 | Expansion joint | Halyard St | Rampart Ave / Ellery St | 331351 | 4,688,641.80 | A | 2 |   |
| EJ-410 | Expansion joint | Cistern St | Cooper Yard / Tannery St | 331201 | 4,688,600.40 | A | 1 | Sump pump out of service |
| EJ-412 | Expansion joint | Abbey St | Wharton Ave / Plank St | 331908 | 4,688,725.50 | B | 3 |   |
| EJ-413 | Expansion joint | Grand Wharf Blvd | Rampart Ave / Ellery St | 331750 | 4,688,552.70 | B | 2 | Repacked Dec 2025 |
| EJ-415 | Expansion joint | Grand Wharf Blvd | Ellery St / Cistern St | 331726 | 4,688,474.90 | B | 2 |   |
| EJ-416 | Expansion joint | Beaumont Pl | Pilot St / Stave St | 332338 | 4,688,160.40 | E | 3 |   |
| EJ-417 | Expansion joint | Fort Gratiot Ave | Orchard Row / Pilot St | 332194 | 4,688,018.10 | E | 1 |   |
| EJ-418 | Expansion joint | Ropewalk St | Copperline St / Orchard Row | 332020 | 4,687,896.40 | F | 2 |   |
| EJ-419 | Expansion joint | Ropewalk St | Orchard Row / Pilot St | 332149 | 4,687,856.90 | F | 3 |   |
| MH-1120 | Manhole | Halyard St | Cistern St / Beaumont Pl | 331306 | 4,688,499.90 | A | 2 | Plated 19 Feb, WO 26-0311 |
| MH-1136 | Manhole | Marlow St | Cistern St / Beaumont Pl | 331514 | 4,688,492.60 | A | 3 | Customer trap, 6 in. service |
| MH-1150 | Manhole | Abbey St | Wharton Ave / Plank St | 331891 | 4,688,664.50 | B | 1 |   |
| MH-1157 | Manhole | Grand Wharf Blvd | Rampart Ave / Ellery St | 331761 | 4,688,587.50 | B | 2 |   |
| MH-1160 | Manhole | Sexton St | Rampart Ave / Ellery St | 331956 | 4,688,523.70 | B | 1 |   |
| MH-1163 | Manhole | Sexton St | Rampart Ave / Ellery St | 331943 | 4,688,484.60 | B | 1 |   |
| MH-1172 | Manhole | Orchard Row | Wharton Ave / Plank St | 332296 | 4,688,574.20 | C | 2 | Ladder out, do not enter |
| MH-1179 | Manhole | Orchard Row | Plank St / Rampart Ave | 332282 | 4,688,527.40 | C, D | 3 |   |
| MH-1189 | Manhole | Copperline St | Plank St / Rampart Ave | 332170 | 4,688,521.10 | C, D | 1 | Frost heave at curb side |
| MH-1192 | Manhole | Plank St | Orchard Row / Pilot St | 332344 | 4,688,517.20 | C, D | 2 | Plated 27 Feb, WO 26-0358 |
| MH-1205 | Manhole | Plank St | Orchard Row / Pilot St | 332362 | 4,688,510.40 | C, D | 3 |   |
| MH-1216 | Manhole | Larned Pl | Plank St / Rampart Ave | 332061 | 4,688,510.70 | C, D | 2 |   |
| MH-1232 | Manhole | Orchard Row | Plank St / Rampart Ave | 332276 | 4,688,505.70 | C, D | 2 |   |
| MH-1235 | Manhole | Copperline St | Plank St / Rampart Ave | 332158 | 4,688,482.80 | C, D | 2 |   |
| MH-1258 | Manhole | Orchard Row | Plank St / Rampart Ave | 332268 | 4,688,480.10 | C, D | 2 |   |
| MH-1276 | Manhole | Pilot St | Rampart Ave / Ellery St | 332351 | 4688375 | D | 3 | Insulated lid, 2024 |
| MH-1280 | Manhole | Ellery St | Orchard Row / Pilot St | 332241 | 4,688,359.80 | D | 1 |   |
| MH-1282 | Manhole | Pilot St | Beaumont Pl / Mercer Row | 332283 | 4,688,154.50 | E | 2 |   |
| MH-1284 | Manhole | Copperline St | Mercer Row / Fort Gratiot Ave | 332044 | 4,688,104.60 | E | 3 |   |
| MH-1285 | Manhole | Pilot St | Ropewalk St / Dockside Ave | 332176 | 4,687,802.50 | F | not listed |   |
| MH-1286 | Manhole | Stave St | Ropewalk St / Dockside Ave | 332273 | 4,687,797.30 | F | 3 |   |
| MH-1293 | Manhole | Saltern St | Pilot St / Stave St | 332178 | 4,687,662.40 | F | 0 |   |
| MS-2012 | Main segment | Rampart Ave | Tannery St / Halyard St | 331280 | 4,688,741.30 | A | 1 | Lid replaced Oct 2025 |
| MS-2014 | Main segment | Wharton Ave | Orchard Row / Pilot St | 332328 | 4,688,601.60 | C | 3 |   |
| MS-2015 | Main segment | Plank St | Orchard Row / Pilot St | 332323 | 4688523 | C, D | 3 |   |
| MS-2016 | Main segment | Larned Pl | Rampart Ave / Ellery St | 332053 | 4,688,484.20 | C, D | 1 |   |
| MS-2018 | Main segment | Orchard Row | Rampart Ave / Ellery St | 332248 | 4688416 | D | not listed |   |
| MS-2019 | Main segment | Fort Gratiot Ave | Pilot St / Stave St | 332313 | 4687981 | E | 3 |   |
| ST-612 | Service tee | Marlow St | Ellery St / Cistern St | 331524 | 4,688,527.20 | A | 3 | Cell of two, east lid |
| ST-613 | Service tee | Larned Pl | Duquette St / Wharton Ave | 332118 | 4,688,700.10 | C | 2 | Vented lid |
| ST-615 | Service tee | Beaumont Pl | Larned Pl / Copperline St | 332025 | 4688256 | D | not listed |   |
| ST-616 | Service tee | Orchard Row | Beaumont Pl / Mercer Row | 332177 | 4,688,183.10 | E | 0 |   |
| ST-617 | Service tee | Stave St | Fort Gratiot Ave / Chandler St | 332310 | 4,687,914.80 | F | 3 |   |
| ST-619 | Service tee | Pilot St | Chandler St / Ropewalk St | 332190 | 4,687,848.80 | F | 1 |   |
| VV-214 | Valve vault | Cistern St | Halyard St / Foundry Ave | 331356 | 4,688,553.30 | A | 0 |   |
| VV-217 | Valve vault | Cistern St | Foundry Ave / Marlow St | 331454 | 4,688,522.80 | A | 1 |   |
| VV-218 | Valve vault | Grand Wharf Blvd | Plank St / Rampart Ave | 331790 | 4,688,682.70 | B | 3 |   |
| VV-219 | Valve vault | Grand Wharf Blvd | Plank St / Rampart Ave | 331774 | 4,688,633.90 | B | 0 |   |
| VV-221 | Valve vault | Wharton Ave | Larned Pl / Copperline St | 332146 | 4688657 | C | 1 |   |
| VV-226 | Valve vault | Plank St | Copperline St / Orchard Row | 332193 | 4,688,562.50 | C | 0 |   |
| VV-231 | Valve vault | Ellery St | Orchard Row / Pilot St | 332271 | 4,688,350.80 | D | 3 |   |
| VV-232 | Valve vault | Pilot St | Cistern St / Beaumont Pl | 332295 | 4,688,192.70 | E | 2 |   |
| VV-236 | Valve vault | Pilot St | Mercer Row / Fort Gratiot Ave | 332245 | 4,688,024.80 | E | 2 | Plated 12 Feb, WO 26-0277 |
| VV-239 | Valve vault | Saltern St | Orchard Row / Pilot St | 332097 | 4,687,686.80 | F | 2 | Plated 2 Mar, WO 26-0364 |
