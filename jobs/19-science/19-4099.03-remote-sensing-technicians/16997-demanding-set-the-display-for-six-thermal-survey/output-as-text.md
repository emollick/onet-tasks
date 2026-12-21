# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026\_thermal\_settings.xlsx

[Open the file](output/2026_thermal_settings.xlsx) · Excel workbook, 16 KB

**Sheet: Settings**

| 2026 thermal survey, settings by block |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Temperatures and excess in degrees C. DM-417 rev 5. Class limits here are the DM-417 limits times the wind factor, so a measured peak on the Hot spots tab can be checked straight against its block. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | Flown | Asphalt background (C) | Concrete background (C) | Gray display low (C) | Gray display high (C) | Class 1 from (C) | Class 2 from (C) | Class 3 from (C) | Class 4 from (C) | Wind (mph) | Wind factor (set by hand) | Sensor preset | Sensor ceiling (C) | Highest excess the sensor can show, asphalt (C) | Other values set by hand |
| A | 3 March 2026, 11:08 to 11:28 PM | -1.39 | 0.37 | -10.4 | 2.6 | 4 | 9 | 18 | 30 | 2 to 3 | 1 | H | 90 | 91.39 | None |
| B | night of 3 to 4 March 2026, 11:41 PM to 12:01 AM | -1.55 | 0.05 | -10.5 | 2.5 | 4 | 9 | 18 | 30 | 2 to 3 | 1 | L | 24 | 25.55 | Spots at the sensor ceiling are shown as 3+ (EJ-412, VV-218). |
| C | 4 March 2026, 12:14 to 12:34 AM | -1.79 | -0.03 | -10.8 | 2.2 | 4 | 9 | 18 | 30 | 3 to 4 | 1 | L | 24 | 25.79 | MS-2014 at the sensor ceiling, shown as 3+. MH-1179 and MH-1205 also at the ceiling here; class taken from Block D. Warm patch at 332165.5 E, 4688502.5 N (about 2 x 4 m, 14 C excess) left gray and not numbered: hot front, cooler back, gone on the next flight, so a parked vehicle. |
| D | 5 March 2026, 11:12 to 11:34 PM | -5.19 | -4.03 | -14.2 | -1.2 | 2.48 | 5.58 | 11.16 | 18.6 | 14 to 15, gusts 22 | 0.62 | H | 90 | 95.19 | Wind factor worked out from the C/D tie strip (see below). |
| E | night of 5 to 6 March 2026, 11:47 PM to 12:20 AM | -5.03 | -3.79 | -14 | -1 | 2.48 | 5.58 | 11.16 | 18.6 | 14 to 15, gusts 23 | 0.62 | L | 24 | 29.03 | Wind factor carried over from Block D, same night and same wind. |
| F | 6 March 2026, 12:34 to 12:56 AM | -5.51 | -4.35 | -14.5 | -1.5 | 2.48 | 5.58 | 11.16 | 18.6 | 14 to 15, gusts 22 | 0.62 | H | 90 | 95.51 | Wind factor carried over from Block D, same night and same wind. |
| Where the wind factor comes from |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blocks C and D both cover the same 80 m strip. C was flown in 3 to 4 mph wind, D the next night in 14 to 15 mph. The same lids read about 38 percent less excess on the windy night. DM-417 limits were set on calm nights (under 5 mph), so for D, E and F the limits above are the calm limits times the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Where used | Peak excess in C (C) | Peak excess in D (C) | D / C |   |   |   |   |   |   |   |   |   |   |   |
| MH-1189 | Used in fit | 6.91 | 4.29 | 0.6208 |   |   |   |   |   |   |   |   |   |   |   |
| MH-1216 | Used in fit | 23.56 | 14.61 | 0.6201 |   |   |   |   |   |   |   |   |   |   |   |
| MH-1232 | Used in fit | 15.05 | 9.54 | 0.6339 |   |   |   |   |   |   |   |   |   |   |   |
| MH-1235 | Used in fit | 11.18 | 7.04 | 0.6297 |   |   |   |   |   |   |   |   |   |   |   |
| MH-1258 | Used in fit | 12.43 | 7.63 | 0.6138 |   |   |   |   |   |   |   |   |   |   |   |
| MS-2015 | Used in fit | 21.62 | 13.49 | 0.624 |   |   |   |   |   |   |   |   |   |   |   |
| MS-2016 | Used in fit | 6.57 | 4.2 | 0.6393 |   |   |   |   |   |   |   |   |   |   |   |
| MH-1179 | Not used, sensor at ceiling in C | 25.76 | 16.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| MH-1205 | Not used, sensor at ceiling in C | 25.76 | 21.88 |   |   |   |   |   |   |   |   |   |   |   |   |
| Fit | Rounded to two places and used as the factor |   |   | 0.6238 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Hot spots**

| 2026 thermal survey, watch list structures and new hot spots by block |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Peak excess is as measured. The last column puts every block on the calm-night scale the DM-417 limits (4, 9, 18, 30) belong to. Class 0 = under 4 C. NR = no reading, not cleared. + = at least this class. Easting and northing: NAD83 / UTM 17N, watch list position, or the peak for N numbers. |   |   |   |   |   |   |   |
| Block | ID | Easting (m) | Northing (m) | Peak excess (C) | Class | Remark | Calm-night excess (C) |
| A | EJ-407 | 331351 | 4,688,641.80 | 12.26 | 2 |   | 12.26 |
| A | EJ-410 | 331201 | 4,688,600.40 |   | NR | In the strip with no image (line A3 short on the west edge). Check by hand or refly. Watch list: Sump pump out of service. |   |
| A | MH-1120 | 331306 | 4,688,499.90 |   | NR | Steel plate over lid, metal hides the heat. Pavement at plate edge just under Class 1. Check by hand. Watch list: Plated 19 Feb, WO 26-0311. |   |
| A | MH-1136 | 331514 | 4,688,492.60 | 34.39 | 4 | Watch list: Customer trap, 6 in. service. | 34.39 |
| A | MS-2012 | 331280 | 4,688,741.30 | 14.52 | 2 | Watch list: Lid replaced Oct 2025. | 14.52 |
| A | ST-612 | 331524 | 4,688,527.20 | 21.85 | 3 | Watch list: Cell of two, east lid. | 21.85 |
| A | VV-214 | 331356 | 4,688,553.30 | 2.32 | 0 |   | 2.32 |
| A | VV-217 | 331454 | 4,688,522.80 | 6.46 | 1 |   | 6.46 |
| A | N-01 | 331324 | 4,688,554.50 | 11.28 | 2 | Not on watch list. Halyard St, just south of Cistern St. About 6 x 8 m. | 11.28 |
| B | EJ-412 | 331908 | 4,688,725.50 | 25.52 | 3+ | Sensor at its ceiling, true peak is higher. At least Class 3, treat as Class 4 until checked. | 25.52 |
| B | EJ-413 | 331750 | 4,688,552.70 | 20.35 | 3 | Watch list: Repacked Dec 2025. | 20.35 |
| B | EJ-415 | 331726 | 4,688,474.90 | 21.62 | 3 |   | 21.62 |
| B | MH-1150 | 331891 | 4,688,664.50 | 6.06 | 1 |   | 6.06 |
| B | MH-1157 | 331761 | 4,688,587.50 | 14.69 | 2 |   | 14.69 |
| B | MH-1160 | 331956 | 4,688,523.70 | 7.17 | 1 |   | 7.17 |
| B | MH-1163 | 331943 | 4,688,484.60 | 12.23 | 2 |   | 12.23 |
| B | VV-218 | 331790 | 4,688,682.70 | 25.52 | 3+ | Sensor at its ceiling, true peak is higher. At least Class 3, treat as Class 4 until checked. | 25.52 |
| B | VV-219 | 331774 | 4,688,633.90 | 1.89 | 0 |   | 1.89 |
| B | N-02 | 331876 | 4688740 | 23.33 | 3 | Not on watch list. Wharton Ave, between Grand Wharf Blvd and Abbey St. About 2 x 2 m. | 23.33 |
| C | MH-1172 | 332296 | 4,688,574.20 | 22.03 | 3 | Watch list: Ladder out, do not enter. | 22.03 |
| C | MH-1179 | 332282 | 4,688,527.40 | 25.76 | 3 | Sensor at its ceiling here. Class is from the Block D reading, 26.6 C calm-night. | 25.76 |
| C | MH-1189 | 332170 | 4,688,521.10 | 6.91 | 1 | Watch list: Frost heave at curb side. | 6.91 |
| C | MH-1192 | 332344 | 4,688,517.20 |   | NR | Steel plate over lid, metal hides the heat. Pavement at plate edge just under Class 1. Check by hand. Watch list: Plated 27 Feb, WO 26-0358. |   |
| C | MH-1205 | 332362 | 4,688,510.40 | 25.76 | 4 | Sensor at its ceiling here. Class is from the Block D reading, 35.3 C calm-night. | 25.76 |
| C | MH-1216 | 332061 | 4,688,510.70 | 23.56 | 3 |   | 23.56 |
| C | MH-1232 | 332276 | 4,688,505.70 | 15.05 | 2 |   | 15.05 |
| C | MH-1235 | 332158 | 4,688,482.80 | 11.18 | 2 |   | 11.18 |
| C | MH-1258 | 332268 | 4,688,480.10 | 12.43 | 2 |   | 12.43 |
| C | MS-2014 | 332328 | 4,688,601.60 | 25.76 | 3+ | Sensor at its ceiling, true peak is higher. At least Class 3, treat as Class 4 until checked. | 25.76 |
| C | MS-2015 | 332323 | 4688523 | 21.62 | 3 |   | 21.62 |
| C | MS-2016 | 332053 | 4,688,484.20 | 6.57 | 1 |   | 6.57 |
| C | ST-613 | 332118 | 4,688,700.10 | 12.7 | 2 | Watch list: Vented lid. | 12.7 |
| C | VV-221 | 332146 | 4688657 | 6.11 | 1 |   | 6.11 |
| C | VV-226 | 332193 | 4,688,562.50 | 2.24 | 0 |   | 2.24 |
| D | MH-1179 | 332282 | 4,688,527.40 | 16.5 | 3 |   | 26.6129 |
| D | MH-1189 | 332170 | 4,688,521.10 | 4.29 | 1 | Watch list: Frost heave at curb side. | 6.9194 |
| D | MH-1192 | 332344 | 4,688,517.20 |   | NR | Steel plate over lid, metal hides the heat. Pavement at plate edge just under Class 1. Check by hand. Watch list: Plated 27 Feb, WO 26-0358. |   |
| D | MH-1205 | 332362 | 4,688,510.40 | 21.88 | 4 |   | 35.2903 |
| D | MH-1216 | 332061 | 4,688,510.70 | 14.61 | 3 |   | 23.5645 |
| D | MH-1232 | 332276 | 4,688,505.70 | 9.54 | 2 |   | 15.3871 |
| D | MH-1235 | 332158 | 4,688,482.80 | 7.04 | 2 |   | 11.3548 |
| D | MH-1258 | 332268 | 4,688,480.10 | 7.63 | 2 |   | 12.3065 |
| D | MH-1276 | 332351 | 4688375 | 13.68 | 3 | Watch list: Insulated lid, 2024. Insulated lid reads cooler than what is under it. | 22.0645 |
| D | MH-1280 | 332241 | 4,688,359.80 | 4.21 | 1 |   | 6.7903 |
| D | MS-2015 | 332323 | 4688523 | 13.49 | 3 |   | 21.7581 |
| D | MS-2016 | 332053 | 4,688,484.20 | 4.2 | 1 |   | 6.7742 |
| D | MS-2018 | 332248 | 4688416 | 7.64 | 2 |   | 12.3226 |
| D | ST-615 | 332025 | 4688256 | 1.52 | 0 |   | 2.4516 |
| D | VV-231 | 332271 | 4,688,350.80 | 21.41 | 4 |   | 34.5323 |
| E | EJ-416 | 332338 | 4,688,160.40 | 29 | 4 | Sensor at its ceiling, true peak is higher. Class 4 either way. | 46.7742 |
| E | EJ-417 | 332194 | 4,688,018.10 | 4.29 | 1 |   | 6.9194 |
| E | MH-1282 | 332283 | 4,688,154.50 | 6.72 | 2 |   | 10.8387 |
| E | MH-1284 | 332044 | 4,688,104.60 | 29 | 4 | Sensor at its ceiling, true peak is higher. Class 4 either way. | 46.7742 |
| E | MS-2019 | 332313 | 4687981 | 13.51 | 3 |   | 21.7903 |
| E | ST-616 | 332177 | 4,688,183.10 | 1.64 | 0 |   | 2.6452 |
| E | VV-232 | 332295 | 4,688,192.70 | 8.92 | 2 |   | 14.3871 |
| E | VV-236 | 332245 | 4,688,024.80 |   | NR | Steel plate over lid, metal hides the heat. This plate reads 14 C warmer than the plates in D and F the same night, so either it is dirty enough to read true or it is very hot underneath. Check this one first. Watch list: Plated 12 Feb, WO 26-0277. |   |

… (11 more rows in the original file)

## 2026\_thermal\_sheets\_A-F.pdf

[Open the file](output/2026_thermal_sheets_A-F.pdf) · PDF, 9.1 MB

```
--- page 1 of 6 ---
2026 THERMAL SURVEY
BLOCK A
Strait City District Energy   |   Distribution Maintenance   |   Flown 3 March 2026, 11:08 to 11:28 PM   |   M. Spencer
EJ-407 2
EJ-410 NR
MH-1120 NR
MH-1136 4
MS-2012 2
ST-612 3
VV-214
VV-217 1
N-01 2
LEGEND
Class, by degrees C hotter
than normal pavement
4
30 and over
Crew there same day
3
18 to under 30
Open and repair within
14 days
2
9 to under 18
Monthly lid check
1
4 to under 9
Note only
3+
At least 3. Sensor
topped out. Treat as 4
until checked
2+
At least 2. Plate hides
the center
NR No reading (crossed
circle). Steel plate or no
image. Not cleared
The tag is the class of the
whole spot, set by its hottest
square meter. Colors inside a
spot show each half-meter
pixel.
Watch list structure. No
number: under 4 C, no
class
New hot spot, not on the
watch list
−10.4 C
2.6 C
Plain thermal gray, darker is
colder. Roofs, lots and anything
off the steam lines. Not classed
No image. Line A3 came
up short
1 inch = 150 ft at 100%
0
75
150 ft
N
Class 4, crew same day: MH-1136 Marlow St (Cistern St / Beaumont Pl)
Class 3, within 14 days: ST-612 Marlow St (Ellery St / Cistern St)
Check by hand, plated or no image: EJ-410 Cistern St (Cooper Yard / Tannery St); MH-1120 Halyard St (Cistern St / Beaumont Pl)

--- page 2 of 6 ---
2026 THERMAL SURVEY
BLOCK B
Strait City District Energy   |   Distribution Maintenance   |   Flown night of 3 to 4 March 2026, 11:41 PM to 12:01 AM   |   M. Spencer
EJ-412 3+
EJ-413 3
EJ-415 3
MH-1150 1
MH-1157 2
MH-1160 1
MH-1163 2
VV-218 3+
VV-219
N-02 3
LEGEND
Class, by degrees C hotter
than normal pavement
4
30 and over
Crew there same day
3
18 to under 30
Open and repair within
14 days
2
9 to under 18
Monthly lid check
1
4 to under 9
Note only
3+
At least 3. Sensor
topped out. Treat as 4
until checked
2+
At least 2. Plate hides
the center
NR No reading (crossed
circle). Steel plate or no
image. Not cleared
The tag is the class of the
whole spot, set by its hottest
square meter. Colors inside a
spot show each half-meter
pixel.
Watch list structure. No
number: under 4 C, no
class
New hot spot, not on the
watch list
−10.5 C
2.5 C
Plain thermal gray, darker is
colder. Roofs, lots and anything
off the steam lines. Not classed
1 inch = 150 ft at 100%
0
75
150 ft
N
Class 3+, treat as 4: EJ-412 Abbey St (Wharton Ave / Plank St); VV-218 Grand Wharf Blvd (Plank St / Rampart Ave)
Class 3, within 14 days: EJ-413 Grand Wharf Blvd (Rampart Ave / Ellery St); EJ-415 Grand Wharf Blvd (Ellery St / Cistern St); N-02 Wharton Ave (Grand Wharf Blvd / Abbey St)

--- page 3 of 6 ---
2026 THERMAL SURVEY
BLOCK C
Strait City District Energy   |   Distribution Maintenance   |   Flown 4 March 2026, 12:14 to 12:34 AM   |   M. Spencer
MH-1172 3
MH-1179 3
MH-1189 1
MH-1192 NR
MH-1205 4
MH-1216 3
MH-1232 2
MH-1235 2
MH-1258 2
MS-2014 3+
MS-2015 3
MS-2016 1
ST-613 2
VV-221 1
VV-226
LEGEND
Class, by degrees C hotter
than normal pavement
4
30 and over
Crew there same day
3
18 to under 30
Open and repair within
14 days
2
9 to under 18
Monthly lid check
1
4 to under 9
Note only
3+
At least 3. Sensor
topped out. Treat as 4
until checked
2+
At least 2. Plate hides
the center
NR No reading (crossed
circle). Steel plate or no
image. Not cleared
The tag is the class of the
whole spot, set by its hottest
square meter. Colors inside a
spot show each half-meter
pixel.
Watch list structure. No
number: under 4 C, no
class
New hot spot, not on the
watch list
−10.8 C
2.2 C
Plain thermal gray, darker is
colder. Roofs, lots and anything
off the steam lines. Not classed
MH-1205 and MH-1179 topped
out the sensor here. Their class
comes from Block D, which
read them in full
1 inch = 150 ft at 100%
0
75
150 ft
N
Class 4, crew same day: MH-1205 Plank St (Orchard Row / Pilot St)
Class 3+, treat as 4: MS-2014 Wharton Ave (Orchard Row / Pilot St)
Class 3, within 14 days: MH-1172 Orchard Row (Wharton Ave / Plank St) ladder out, do not enter; MH-1179 Orchard Row (Plank St / Rampart Ave); MH-1216 Larned Pl (Plank St / Rampart Ave); MS-2015
Plank St (Orchard Row / Pilot St)
Check by hand, plated or no image: MH-1192 Plank St (Orchard Row / Pilot St)

--- page 4 of 6 ---
2026 THERMAL SURVEY
BLOCK D
Strait City District Energy   |   Distribution Maintenance   |   Flown 5 March 2026, 11:12 to 11:34 PM   |   M. Spencer
MH-1179 3
MH-1189 1
MH-1192 NR
MH-1205 4
MH-1216 3
MH-1232 2
MH-1235 2
MH-1258 2
MH-1276 3
MH-1280 1
MS-2015 3
MS-2016 1
MS-2018 2
ST-615
VV-231 4
LEGEND
Class, by degrees C hotter
than normal pavement
4
30 and over
Crew there same day
3
18 to under 30
Open and repair within
14 days
2
9 to under 18
Monthly lid check
1
4 to under 9
Note only
3+
At least 3. Sensor
topped out. Treat as 4
until checked
2+
At least 2. Plate hides
the center
NR No reading (crossed
circle). Steel plate or no
image. Not cleared
The tag is the class of the
whole spot, set by its hottest
square meter. Colors inside a
spot show each half-meter
pixel.
Watch list structure. No
number: under 4 C, no
class
New hot spot, not on the
watch list
−14.2 C
−1.2 C
Plain thermal gray, darker is
colder. Roofs, lots and anything
off the steam lines. Not classed
Windy night, 15 mph. Excess
divided by 0.62 so classes
match the calm-night sheets A
to C
1 inch = 150 ft at 100%
0
75
150 ft
N
Class 4, crew same day: MH-1205 Plank St (Orchard Row / Pilot St); VV-231 Ellery St (Orchard Row / Pilot St)
Class 3, within 14 days: MH-1179 Orchard Row (Plank St / Rampart Ave); MH-1216 Larned Pl (Plank St / Rampart Ave); MH-1276 Pilot St (Rampart Ave / Ellery St); MS-2015 Plank St (Orchard Row / Pilot St)
Check by hand, plated or no image: MH-1192 Plank St (Orchard Row / Pilot St)

--- page 5 of 6 ---
2026 THERMAL SURVEY
BLOCK E
Strait City District Energy   |   Distribution Maintenance   |   Flown night of 5 to 6 March 2026, 11:47 PM to 12:20 AM   |   M. Spencer
EJ-416 4
EJ-417 1
MH-1282 2
MH-1284 4
MS-2019 3
ST-616
VV-232 2
VV-236 NR
N-03 4
N-04 2
LEGEND
Class, by degrees C hotter
than normal pavement
4
30 and over
Crew there same day
3
18 to under 30
Open and repair within
14 days
2
9 to under 18
Monthly lid check
1
4 to under 9
Note only
3+
At least 3. Sensor
topped out. Treat as 4
until checked
2+
At least 2. Plate hides
the center
NR No reading (crossed
circle). Steel plate or no
image. Not cleared
The tag is the class of the
whole spot, set by its hottest
square meter. Colors inside a
spot show each half-meter
pixel.
Watch list structure. No
number: under 4 C, no
class
New hot spot, not on the
watch list
−14 C
−1 C
Plain thermal gray, darker is
colder. Roofs, lots and anything
off the steam lines. Not classed
Windy night, 15 mph. Excess
divided by 0.62 so classes
match the calm-night sheets A
to C
1 inch = 150 ft at 100%
0
75
150 ft
N
Class 4, crew same day: EJ-416 Beaumont Pl (Pilot St / Stave St); MH-1284 Copperline St (Mercer Row / Fort Gratiot Ave); N-03 Copperline St, south of Fort Gratiot Ave
Class 3, within 14 days: MS-2019 Fort Gratiot Ave (Pilot St / Stave St)
Check by hand, plated or no image: VV-236 Pilot St (Mercer Row / Fort Gratiot Ave) plate reads warm, check it first

--- page 6 of 6 ---
2026 THERMAL SURVEY
BLOCK F
Strait City District Energy   |   Distribution Maintenance   |   Flown 6 March 2026, 12:34 to 12:56 AM   |   M. Spencer
EJ-418 2
EJ-419 4
MH-1285 1
MH-1286 3
MH-1293
ST-617 4
ST-619 1
VV-239 2+
N-05 3
LEGEND
Class, by degrees C hotter
than normal pavement
4
30 and over
Crew there same day
3
18 to under 30
Open and repair within
14 days
2
9 to under 18
Monthly lid check
1
4 to under 9
Note only
3+
At least 3. Sensor
topped out. Treat as 4
until checked
2+
At least 2. Plate hides
the center
NR No reading (crossed
circle). Steel plate or no
image. Not cleared
The tag is the class of the
whole spot, set by its hottest
square meter. Colors inside a
spot show each half-meter
pixel.
Watch list structure. No
number: under 4 C, no
class
New hot spot, not on the
watch list
−14.5 C
−1.5 C
Plain thermal gray, darker is
colder. Roofs, lots and anything
off the steam lines. Not classed
Windy night, 15 mph. Excess
divided by 0.62 so classes
match the calm-night sheets A
to C
1 inch = 150 ft at 100%
0
75
150 ft
N
Class 4, crew same day: EJ-419 Ropewalk St (Orchard Row / Pilot St); ST-617 Stave St (Fort Gratiot Ave / Chandler St)
Class 3, within 14 days: MH-1286 Stave St (Ropewalk St / Dockside Ave); N-05 Orchard Row, south of Ropewalk St
Check by hand, plated or no image: VV-239 Saltern St (Orchard Row / Pilot St)
```

## Cover\_note.pdf

[Open the file](output/Cover_note.pdf) · PDF, 48 KB

```
To: Bonnie Valdez, Billy Payne, Wanda Boyd     From: Madison Spencer     Re: 2026 thermal sheets, March flights
Eleven spots need a crew now. Please don't wait for Thursday's print.
ID
Class
Where
Sheet
C over
Note
1
EJ-416
4
Beaumont Pl (Pilot St / Stave St)
E
over 46
Sensor topped out, really higher
2
MH-1284
4
Copperline St (Mercer Row / Fort Gratiot Ave)
E
over 46
Sensor topped out, really higher
3
EJ-419
4
Ropewalk St (Orchard Row / Pilot St)
F
39
4
MH-1205
4
Plank St (Orchard Row / Pilot St)
D
35
Also on sheet C, same job
5
ST-617
4
Stave St (Fort Gratiot Ave / Chandler St)
F
35
6
VV-231
4
Ellery St (Orchard Row / Pilot St)
D
35
7
MH-1136
4
Marlow St (Cistern St / Beaumont Pl)
A
34
Customer trap, 6 in. service
8
N-03
4
Copperline St, south of Fort Gratiot Ave
E
33
Not on the watch list
9
MS-2014
3+
Wharton Ave (Orchard Row / Pilot St)
C
over 25
Could be a 4, sensor topped out
10
EJ-412
3+
Abbey St (Wharton Ave / Plank St)
B
over 25
Could be a 4, sensor topped out
11
VV-218
3+
Grand Wharf Blvd (Plank St / Rampart Ave)
B
over 25
Could be a 4, sensor topped out
"C over" is degrees C hotter than normal pavement, on the calm-night scale.
Class 3, open within 14 days (12): ST-612, EJ-413, EJ-415, N-02, MH-1172, MH-1216, MS-2015, MH-1179, MH-1276,
MS-2019, MH-1286, N-05. Counted from the flights, the first run out on March 17 (sheets A and B). MH-1172: ladder is
out, do not enter. EJ-413 was repacked in December and has gone from a 2 to a 3.
Not cleared, check by hand (5): VV-236 first. Its steel plate reads 14 C warmer than other plates that night. MH-1120
and MH-1192 are plated and can't be read. VV-239 is plated, with Class 2 pavement around it. EJ-410 is in the strip the
plane missed.
What you need to know
Sheets D, E and F were flown in 15 mph wind, so I corrected them. Wind cools pavement. Seven spots on the strip
that C and D share read 38 percent lower on the windy night, so I divided the D, E and F readings by 0.62. Without that, all
seven Class 4s from that night would read as Class 3. DM-417 has no wind rule. Rosemary should confirm it, but I would
not hold crews for that.
B, C and E were flown on the sensor's low range, which stops at 24 C. On B and C, three spots show as 3+: at least
Class 3, maybe 4. Next year I would ask Stephanie for the high range on every block.
Five hot spots are not on the watch list: N-01 to N-05. Each is in the workbook with its location, for Emma to match to a
structure. I left one warm patch on Copperline (sheet C) unmarked. It was gone the next night and looks like a parked
vehicle.
Using them
Billy: print at 100 percent or "actual size", black and white is fine. Hotter is darker, there is no green, and every hot spot
carries its class number. Roofs and kitchen fans stay gray. Structures on the C/D strip are on both sheets with the same
class.
Wanda: every hot spot on a sheet is on its tile, same class. Marks are drawn oversize so they show from a chair. Tile key:
4
same day
3+
treat as 4
3
14 days
2
monthly check
1
note only
No reading
not cleared
Chris (city meeting): red means Class 3, and Class 4 is a very dark red, so red is still what we open the street for. The
rainbow is gone because it did not work for Billy or the truck printers. It is the same PDF for everyone.
```

## tile\_A.png

[Open the file](output/tile_A.png) · picture, 6 KB

Picture, 200 x 150 pixels (6 KB).

## tile\_B.png

[Open the file](output/tile_B.png) · picture, 5 KB

Picture, 200 x 150 pixels (5 KB).

## tile\_C.png

[Open the file](output/tile_C.png) · picture, 6 KB

Picture, 200 x 150 pixels (6 KB).

## tile\_D.png

[Open the file](output/tile_D.png) · picture, 5 KB

Picture, 200 x 150 pixels (5 KB).

## tile\_E.png

[Open the file](output/tile_E.png) · picture, 5 KB

Picture, 200 x 150 pixels (5 KB).

## tile\_F.png

[Open the file](output/tile_F.png) · picture, 5 KB

Picture, 200 x 150 pixels (5 KB).
