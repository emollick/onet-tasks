# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Casing\_Register.xlsx

[Open the file](inputs/Casing_Register.xlsx) · Excel workbook, 7 KB

**Sheet: Casings**

| Pacific Continental Railway - Geotechnical Services, Spokane |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inclinometer casing register - Kootenai Subdivision |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Updated 2026-01-30  D. Carter   \|   depths from top of casing unless noted; azimuths true |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Casing | Set | Site | Milepost | Location | Installed | Ground elev (ft) | Stickup (ft) | Bottom reading (ft) | A0 azimuth (deg) | Top of rock (ft below ground) | Anchor zone from (ft) | Baseline date | Status | Remarks |
| SCB-1 | 1 | Sand Creek Bluff | 1398.6 | River shoulder, 14 ft R of CL | 2024-09-05 | 1842.6 | 2.2 | 94 | 206 | 73.5 | 80 | 2024-09-17 | Active |   |
| SCB-2 | 1 | Sand Creek Bluff | 1398.6 | Mid-slope bench, 70 ft R of CL | 2024-09-09 | 1831.9 | 2.8 | 112 | 201 | 91 | 96 | 2024-09-17 | Active |   |
| SCB-3 | 1 | Sand Creek Bluff | 1398.6 | Upslope ditch, 38 ft L of CL | 2024-09-11 | 1849.3 | 2 | 72 | 198 | 55 | 60 | 2024-09-18 | Active | Control hole above the scarp |
| RC-1 | 1 | Ruby Cut | 1366.1 | Toe of fill, 22 ft R of CL | 2024-09-26 | 1796.4 | 2.1 | 60 | 148 | 43 | 48 | 2024-10-09 | Superseded | Set closed after the 2025-05-14 survey |
| RC-1 | 2 | Ruby Cut | 1366.1 | Toe of fill, 22 ft R of CL | 2024-09-26 | 1796.4 | 4.1 | 62 | 148 | 43 | 50 | 2025-06-12 | Active | Casing extended 2.0 ft 2025-06-11 to clear snowplow berm; re-initialized |
| RC-2 | 1 | Ruby Cut | 1366.1 | Mid-fill, 40 ft R of CL | 2024-09-27 | 1801.7 | 2.4 | 66 | 150 | 49.5 | 54 | 2024-10-09 | Abandoned | Struck by brushcutter 2025-05, casing grouted. Data archived, not exported |

**Sheet: Probes**

| Serial | Type | Units | Instrument constant | Last calibrated | Note |
|---|---|---|---|---|---|
| DP-40731 | Biaxial, 2 ft wheelbase | English | 20000 | 2025-09-04 | Primary |
| DP-38206 | Biaxial, 2 ft wheelbase | English | 20000 | 2025-02-18 | Spare; used Aug 2025 |

## GS-114\_Inclinometer\_Data\_Reduction.docx

[Open the file](inputs/GS-114_Inclinometer_Data_Reduction.docx) · Word document, 39 KB

Rev. 3, 2026-01-12. Prepared by H. Harper. Approved by N. Watkins.  
Applies to all biaxial probe casings on the Kootenai Subdivision.

#### 1. Readings and sign convention

Readings are taken every 2 ft from the bottom up, A0/A180 then B0/B180, in English probe units (instrument constant 20,000). Depths are from top of casing (TOC). Depth below ground (BGS) is TOC depth less the stickup in the casing register.

A reading at depth d stands for the 2 ft of casing from d − 2 to d. A positive change is movement toward the A0 or B0 groove. B0 is 90° clockwise from A0, looking down. The A0 azimuth is in the register.

Where the operator re-shoots a depth, the export carries both lines and the second has an R in the FLAG column. Use the R line.

#### 2. Sets and baselines

Every survey is compared with the baseline of its own set. A set starts on the baseline date in the register and ends when the next set for that casing starts. Sets are not added together.

If sediment stops the probe short, reduce the survey from the deepest depth it shares with the baseline and note it.

#### 3. Reduction

For each depth, with R the A or B reading:

> *half difference = (R0 − R180) / 2*
>
> *change = half difference (survey) − half difference (baseline)*
>
> *incremental displacement (in) = change × 24 / 20,000*

Cumulative displacement is the running sum of the increments from the bottom up. Plot it at the reading depth, which is how the charts back to 2024 were drawn.

**Bias shift.** Average the change over the anchor zone (readings at and below the “Anchor zone from” depth in the register). If that mean is more than 5 units either way on an axis, subtract it from the change at every depth on that axis for that survey. If it is 5 or less, leave the data alone. All displacements, zones and rates use the corrected data. Report the mean and any correction made.

#### 4. Checksums

Checksum is R0 + R180. For each survey and axis report the mean and the standard deviation (n − 1), and list the depths that stand off the survey mean by more than the limit below. Checksums are reported so that we can judge the survey. They do not remove data.

| **Axis** | **Survey flagged if standard deviation exceeds** | **Depth listed if it is off the mean by more than** |
|----------|--------------------------------------------------|-----------------------------------------------------|
| A        | 10 units                                         | 20 units                                            |
| B        | 20 units                                         | 30 units                                            |

#### 5. Movement zones and rates

Work from the latest survey of the active set. A movement zone is two or more consecutive readings where the resultant of the A and B incremental displacements is 0.05 in or more. Ignore readings less than 10 ft below ground, which move with frost and traffic.

Zone limits run from the top of the shallowest 2 ft interval to the bottom of the deepest. Give them in ft BGS and as elevations.

Zone displacement is the vector sum of the increments across the zone. Keep the same zone limits for every earlier survey in the set, so that the history is for one piece of ground. The rate is the size of the vector change in zone displacement between the last two surveys, divided by the days between them, times 365.

#### 6. Response levels

Each active casing takes the level of its fastest zone. A casing with no zone is Routine.

| **Level** | **Zone rate (in/yr)** | **Response**                                                               |
|-----------|-----------------------|----------------------------------------------------------------------------|
| Routine   | Under 0.25            | Keep the normal reading schedule                                           |
| Watch     | 0.25 to under 1.0     | Read monthly, notify Roadmaster                                            |
| Action    | 1.0 and over          | Read every two weeks, Geotechnical site visit, notify Division Engineering |

#### 7. What goes out

**Workbook (.xlsx)**

- Summary: one line per active casing with baseline and latest survey dates, TOC cumulative displacement on A, B and resultant, and response level. For each zone: limits (BGS and elevation), displacement, azimuth and rate.

- Survey QA: one line per survey, all sets, with probe, number of depths, checksum results, anchor-zone means, correction applied, and notes.

- Displacements: incremental and cumulative A and B by depth for every survey, all sets.

- Zone history: zone displacement by survey date.

**Charts (.pdf)**, one letter-size page per active casing. Show cumulative A, cumulative B and incremental A against depth BGS for every survey in the active set, and zone displacement against date. Depth increases downward. Mark top of rock and the movement zones. Title with casing, site, milepost, baseline date, latest survey and response level.

## RC-1\_export\_20260206.csv

[Open the file](inputs/RC-1_export_20260206.csv) · CSV table, 8 KB

| RDM EXPORT | 4.1 |   |   |   |   |
|---|---|---|---|---|---|
| SITE | RUBY CUT MP 1366.1 |   |   |   |   |
| CASING | RC-1 |   |   |   |   |
| UNITS | ENGLISH |   |   |   |   |
| INTERVAL\_FT | 2.0 |   |   |   |   |
| INSTR\_CONST | 20000 |   |   |   |   |
| EXPORTED | 2026-02-06 08:18 |   |   |   |   |
| NUM\_SURVEYS | 9 |   |   |   |   |
| SURVEY | 1 |   |   |   |   |
| DATE | 2024-10-09 |   |   |   |   |
| TIME | 10:10 |   |   |   |   |
| OPERATOR | B CHAVEZ |   |   |   |   |
| PROBE | DP-40731 |   |   |   |   |
| REMARKS | INITIAL SET |   |   |   |   |
| DEPTH\_FT | A0 | A180 | B0 | B180 | FLAG |
| 60.0 | -143 | 160 | 147 | -136 |   |
| 58.0 | -144 | 154 | 149 | -147 |   |
| 56.0 | -123 | 141 | 149 | -134 |   |
| 54.0 | -151 | 158 | 153 | -141 |   |
| 52.0 | -157 | 158 | 149 | -154 |   |
| 50.0 | -145 | 150 | 149 | -150 |   |
| 48.0 | -137 | 140 | 162 | -155 |   |
| 46.0 | -138 | 152 | 133 | -131 |   |
| 44.0 | -125 | 135 | 147 | -148 |   |
| 42.0 | -99 | 109 | 138 | -130 |   |
| 40.0 | -112 | 121 | 118 | -110 |   |
| 38.0 | -103 | 114 | 119 | -107 |   |
| 36.0 | -72 | 81 | 121 | -120 |   |
| 34.0 | -73 | 81 | 85 | -87 |   |
| 32.0 | -24 | 35 | 95 | -92 |   |
| 30.0 | -4 | 14 | 88 | -90 |   |
| 28.0 | 33 | -18 | 98 | -84 |   |
| 26.0 | 82 | -75 | 64 | -56 |   |
| 24.0 | 123 | -113 | 66 | -61 |   |
| 22.0 | 147 | -140 | 43 | -40 |   |
| 20.0 | 184 | -175 | 60 | -54 |   |
| 18.0 | 196 | -182 | 63 | -57 |   |
| 16.0 | 220 | -210 | 59 | -54 |   |
| 14.0 | 233 | -230 | 74 | -66 |   |
| 12.0 | 235 | -221 | 64 | -59 |   |
| 10.0 | 216 | -210 | 88 | -63 |   |
| 8.0 | 218 | -204 | 75 | -67 |   |
| 6.0 | 207 | -203 | 64 | -59 |   |
| 4.0 | 175 | -170 | 78 | -71 |   |
| 2.0 | 174 | -166 | 53 | -48 |   |
| END |   |   |   |   |   |
| SURVEY | 2 |   |   |   |   |
| DATE | 2024-12-11 |   |   |   |   |
| TIME | 10:48 |   |   |   |   |
| OPERATOR | B CHAVEZ |   |   |   |   |
| PROBE | DP-40731 |   |   |   |   |
| REMARKS |   |   |   |   |   |
| DEPTH\_FT | A0 | A180 | B0 | B180 | FLAG |
| 60.0 | -148 | 152 | 146 | -141 |   |
| 58.0 | -144 | 152 | 152 | -148 |   |
| 56.0 | -130 | 138 | 140 | -142 |   |
| 54.0 | -151 | 156 | 147 | -151 |   |
| 52.0 | -154 | 159 | 150 | -142 |   |
| 50.0 | -146 | 148 | 159 | -139 |   |
| 48.0 | -134 | 146 | 152 | -160 |   |

… (305 more rows in the original file)

## SCB-1\_2025-10-14\_hand\_reduction.xlsx

[Open the file](inputs/SCB-1_2025-10-14_hand_reduction.xlsx) · Excel workbook, 15 KB

**Sheet: SCB-1 2025-10-14**

| SCB-1 hand reduction |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline 2024-09-17, survey 2025-10-14, probe DP-40731. H. Harper 2025-10-21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Interval (in) |   | 24 | Constant |   | 20000 | Stickup (ft) |   | 2.2 |   | Anchor zone mean change (80 ft down) |   |   |   |   |   |
|   |   | Baseline |   |   |   | Survey |   |   |   | Checksum |   | Half diff, baseline |   | Half diff, survey |   |
| Depth TOC (ft) | Depth BGS (ft) | A0 | A180 | B0 | B180 | A0 | A180 | B0 | B180 | A | B | A | B | A | B |
| 94 | 91.8 | -46 | 56 | -92 | 116 | -45 | 56 | -95 | 99 | 11 | 4 | -51 | -104 | -50.5 | -97 |
| 92 | 89.8 | -69 | 81 | -102 | 117 | -72 | 79 | -103 | 112 | 7 | 9 | -75 | -109.5 | -75.5 | -107.5 |
| 90 | 87.8 | -85 | 95 | -90 | 93 | -88 | 95 | -95 | 111 | 7 | 16 | -90 | -91.5 | -91.5 | -103 |
| 88 | 85.8 | -103 | 113 | -74 | 77 | -101 | 108 | -76 | 74 | 7 | -2 | -108 | -75.5 | -104.5 | -75 |
| 86 | 83.8 | -106 | 122 | -69 | 76 | -113 | 121 | -78 | 79 | 8 | 1 | -114 | -72.5 | -117 | -78.5 |
| 84 | 81.8 | -144 | 160 | -63 | 70 | -151 | 159 | -68 | 71 | 8 | 3 | -152 | -66.5 | -155 | -69.5 |
| 82 | 79.8 | -147 | 161 | -41 | 43 | -150 | 156 | -51 | 50 | 6 | -1 | -154 | -42 | -153 | -50.5 |
| 80 | 77.8 | -159 | 175 | -27 | 32 | -168 | 170 | -25 | 38 | 2 | 13 | -167 | -29.5 | -169 | -31.5 |
| 78 | 75.8 | -194 | 198 | -14 | 23 | -194 | 200 | -6 | 11 | 6 | 5 | -196 | -18.5 | -197 | -8.5 |
| 76 | 73.8 | -189 | 198 | 9 | -4 | -191 | 195 | 1 | -1 | 4 | 0 | -193.5 | 6.5 | -193 | 1 |
| 74 | 71.8 | -186 | 198 | 11 | -1 | -191 | 197 | -1 | 2 | 6 | 1 | -192 | 6 | -194 | -1.5 |
| 72 | 69.8 | -190 | 199 | 21 | -21 | -196 | 199 | 26 | -18 | 3 | 8 | -194.5 | 21 | -197.5 | 22 |
| 70 | 67.8 | -164 | 179 | 34 | -29 | -164 | 172 | 41 | -34 | 8 | 7 | -171.5 | 31.5 | -168 | 37.5 |
| 68 | 65.8 | -167 | 173 | 47 | -45 | -169 | 173 | 41 | -37 | 4 | 4 | -170 | 46 | -171 | 39 |
| 66 | 63.8 | -163 | 167 | 42 | -42 | -163 | 162 | 57 | -43 | -1 | 14 | -165 | 42 | -162.5 | 50 |
| 64 | 61.8 | -161 | 166 | 61 | -61 | -164 | 168 | 60 | -60 | 4 | 0 | -163.5 | 61 | -166 | 60 |
| 62 | 59.8 | -142 | 152 | 82 | -74 | -148 | 148 | 82 | -75 | 0 | 7 | -147 | 78 | -148 | 78.5 |
| 60 | 57.8 | -119 | 131 | 80 | -67 | -119 | 117 | 75 | -71 | -2 | 4 | -125 | 73.5 | -118 | 73 |
| 58 | 55.8 | -114 | 119 | 71 | -71 | 112 | -105 | 119 | -113 | 7 | 6 | -116.5 | 71 | 108.5 | 116 |
| 56 | 53.8 | -113 | 117 | 69 | -66 | 288 | -283 | 140 | -134 | 5 | 6 | -115 | 67.5 | 285.5 | 137 |
| 54 | 51.8 | -90 | 97 | 98 | -91 | 122 | -111 | 140 | -131 | 11 | 9 | -93.5 | 94.5 | 116.5 | 135.5 |
| 52 | 49.8 | -85 | 94 | 87 | -89 | -77 | 84 | 99 | -93 | 7 | 6 | -89.5 | 88 | -80.5 | 96 |
| 50 | 47.8 | -89 | 95 | 84 | -80 | -88 | 98 | 92 | -78 | 10 | 14 | -92 | 82 | -93 | 85 |
| 48 | 45.8 | -75 | 84 | 78 | -63 | -76 | 85 | 72 | -61 | 9 | 11 | -79.5 | 70.5 | -80.5 | 66.5 |
| 46 | 43.8 | -55 | 66 | 79 | -75 | -60 | 64 | 78 | -77 | 4 | 1 | -60.5 | 77 | -62 | 77.5 |
| 44 | 41.8 | -60 | 70 | 74 | -60 | -64 | 68 | 66 | -69 | 4 | -3 | -65 | 67 | -66 | 67.5 |
| 42 | 39.8 | -71 | 87 | 89 | -81 | -75 | 86 | 88 | -73 | 11 | 15 | -79 | 85 | -80.5 | 80.5 |
| 40 | 37.8 | -67 | 75 | 72 | -70 | -73 | 78 | 74 | -70 | 5 | 4 | -71 | 71 | -75.5 | 72 |
| 38 | 35.8 | -57 | 69 | 50 | -49 | -63 | 70 | 56 | -47 | 7 | 9 | -63 | 49.5 | -66.5 | 51.5 |
| 36 | 33.8 | -61 | 69 | 63 | -64 | -64 | 70 | 73 | -61 | 6 | 12 | -65 | 63.5 | -67 | 67 |
| 34 | 31.8 | -66 | 78 | 43 | -44 | -67 | 83 | 44 | -39 | 16 | 5 | -72 | 43.5 | -75 | 41.5 |
| 32 | 29.8 | -55 | 60 | 41 | -48 | -49 | 61 | 39 | -35 | 12 | 4 | -57.5 | 44.5 | -55 | 37 |
| 30 | 27.8 | -42 | 46 | 42 | -38 | -36 | 44 | 41 | -31 | 8 | 10 | -44 | 40 | -40 | 36 |
| 28 | 25.8 | -51 | 61 | 26 | -29 | -56 | 63 | 29 | -28 | 7 | 1 | -56 | 27.5 | -59.5 | 28.5 |
| 26 | 23.8 | -42 | 51 | 10 | -9 | -41 | 50 | 11 | 2 | 9 | 13 | -46.5 | 9.5 | -45.5 | 4.5 |
| 24 | 21.8 | -18 | 30 | 26 | -21 | -26 | 32 | 23 | -20 | 6 | 3 | -24 | 23.5 | -29 | 21.5 |
| 22 | 19.8 | -24 | 34 | 13 | -5 | -25 | 32 | 16 | -11 | 7 | 5 | -29 | 9 | -28.5 | 13.5 |
| 20 | 17.8 | -17 | 32 | 7 | -4 | -24 | 32 | 4 | 9 | 8 | 13 | -24.5 | 5.5 | -28 | -2.5 |
| 18 | 15.8 | -6 | 17 | -10 | 12 | -5 | 14 | -7 | 15 | 9 | 8 | -11.5 | -11 | -9.5 | -11 |
| 16 | 13.8 | -8 | 16 | -2 | 13 | -13 | 14 | -4 | 10 | 1 | 6 | -12 | -7.5 | -13.5 | -7 |
| 14 | 11.8 | -16 | 25 | 3 | 4 | -16 | 24 | -1 | 6 | 8 | 5 | -20.5 | -0.5 | -20 | -3.5 |
| 12 | 9.8 | -15 | 21 | -16 | 28 | -13 | 20 | -22 | 29 | 7 | 7 | -18 | -22 | -16.5 | -25.5 |
| 10 | 7.8 | -6 | 17 | -12 | 10 | -7 | 15 | -8 | 10 | 8 | 2 | -11.5 | -11 | -11 | -9 |
| 8 | 5.8 | -22 | 26 | -11 | 15 | -21 | 28 | -7 | 17 | 7 | 10 | -24 | -13 | -24.5 | -12 |
| 6 | 3.8 | -12 | 20 | 5 | 8 | -15 | 19 | 4 | 6 | 4 | 10 | -16 | -1.5 | -17 | -1 |
| 4 | 1.8 | -48 | 64 | -6 | 9 | -55 | 65 | -3 | 6 | 10 | 3 | -56 | -7.5 | -60 | -4.5 |
| 2 | -0.2 | -34 | 49 | 19 | -15 | -36 | 46 | 24 | -12 | 10 | 12 | -41.5 | 17 | -41 | 18 |

… (more columns in the original file)

## SCB-1\_export\_20260206.csv

[Open the file](inputs/SCB-1_export_20260206.csv) · CSV table, 11 KB

| RDM EXPORT | 4.1 |   |   |   |   |
|---|---|---|---|---|---|
| SITE | SAND CREEK BLUFF MP 1398.6 |   |   |   |   |
| CASING | SCB-1 |   |   |   |   |
| UNITS | ENGLISH |   |   |   |   |
| INTERVAL\_FT | 2.0 |   |   |   |   |
| INSTR\_CONST | 20000 |   |   |   |   |
| EXPORTED | 2026-02-06 08:12 |   |   |   |   |
| NUM\_SURVEYS | 10 |   |   |   |   |
| SURVEY | 1 |   |   |   |   |
| DATE | 2024-09-17 |   |   |   |   |
| TIME | 10:42 |   |   |   |   |
| OPERATOR | B CHAVEZ |   |   |   |   |
| PROBE | DP-40731 |   |   |   |   |
| REMARKS | INITIAL SET |   |   |   |   |
| DEPTH\_FT | A0 | A180 | B0 | B180 | FLAG |
| 94.0 | -46 | 56 | -92 | 116 |   |
| 92.0 | -69 | 81 | -102 | 117 |   |
| 90.0 | -85 | 95 | -90 | 93 |   |
| 88.0 | -103 | 113 | -74 | 77 |   |
| 86.0 | -106 | 122 | -69 | 76 |   |
| 84.0 | -144 | 160 | -63 | 70 |   |
| 82.0 | -147 | 161 | -41 | 43 |   |
| 80.0 | -159 | 175 | -27 | 32 |   |
| 78.0 | -194 | 198 | -14 | 23 |   |
| 76.0 | -189 | 198 | 9 | -4 |   |
| 74.0 | -186 | 198 | 11 | -1 |   |
| 72.0 | -190 | 199 | 21 | -21 |   |
| 70.0 | -164 | 179 | 34 | -29 |   |
| 68.0 | -167 | 173 | 47 | -45 |   |
| 66.0 | -163 | 167 | 42 | -42 |   |
| 64.0 | -161 | 166 | 61 | -61 |   |
| 62.0 | -142 | 152 | 82 | -74 |   |
| 60.0 | -119 | 131 | 80 | -67 |   |
| 58.0 | -114 | 119 | 71 | -71 |   |
| 56.0 | -113 | 117 | 69 | -66 |   |
| 54.0 | -90 | 97 | 98 | -91 |   |
| 52.0 | -85 | 94 | 87 | -89 |   |
| 50.0 | -89 | 95 | 84 | -80 |   |
| 48.0 | -75 | 84 | 78 | -63 |   |
| 46.0 | -55 | 66 | 79 | -75 |   |
| 44.0 | -60 | 70 | 74 | -60 |   |
| 42.0 | -71 | 87 | 89 | -81 |   |
| 40.0 | -67 | 75 | 72 | -70 |   |
| 38.0 | -57 | 69 | 50 | -49 |   |
| 36.0 | -61 | 69 | 63 | -64 |   |
| 34.0 | -66 | 78 | 43 | -44 |   |
| 32.0 | -55 | 60 | 41 | -48 |   |
| 30.0 | -42 | 46 | 42 | -38 |   |
| 28.0 | -51 | 61 | 26 | -29 |   |
| 26.0 | -42 | 51 | 10 | -9 |   |
| 24.0 | -18 | 30 | 26 | -21 |   |
| 22.0 | -24 | 34 | 13 | -5 |   |
| 20.0 | -17 | 32 | 7 | -4 |   |
| 18.0 | -6 | 17 | -10 | 12 |   |
| 16.0 | -8 | 16 | -2 | 13 |   |
| 14.0 | -16 | 25 | 3 | 4 |   |
| 12.0 | -15 | 21 | -16 | 28 |   |
| 10.0 | -6 | 17 | -12 | 10 |   |
| 8.0 | -22 | 26 | -11 | 15 |   |
| 6.0 | -12 | 20 | 5 | 8 |   |

… (510 more rows in the original file)

## SCB-2\_export\_20260206.csv

[Open the file](inputs/SCB-2_export_20260206.csv) · CSV table, 13 KB

| RDM EXPORT | 4.1 |   |   |   |   |
|---|---|---|---|---|---|
| SITE | SAND CREEK BLUFF MP 1398.6 |   |   |   |   |
| CASING | SCB-2 |   |   |   |   |
| UNITS | ENGLISH |   |   |   |   |
| INTERVAL\_FT | 2.0 |   |   |   |   |
| INSTR\_CONST | 20000 |   |   |   |   |
| EXPORTED | 2026-02-06 08:14 |   |   |   |   |
| NUM\_SURVEYS | 10 |   |   |   |   |
| SURVEY | 1 |   |   |   |   |
| DATE | 2024-09-17 |   |   |   |   |
| TIME | 13:20 |   |   |   |   |
| OPERATOR | B CHAVEZ |   |   |   |   |
| PROBE | DP-40731 |   |   |   |   |
| REMARKS | INITIAL SET |   |   |   |   |
| DEPTH\_FT | A0 | A180 | B0 | B180 | FLAG |
| 112.0 | 162 | -159 | -48 | 64 |   |
| 110.0 | 174 | -166 | -34 | 32 |   |
| 108.0 | 160 | -156 | -32 | 37 |   |
| 106.0 | 157 | -144 | -42 | 47 |   |
| 104.0 | 177 | -169 | -24 | 39 |   |
| 102.0 | 140 | -135 | -17 | 10 |   |
| 100.0 | 131 | -116 | -31 | 29 |   |
| 98.0 | 146 | -144 | -33 | 36 |   |
| 96.0 | 131 | -125 | -30 | 44 |   |
| 94.0 | 107 | -105 | -40 | 50 |   |
| 92.0 | 122 | -115 | -44 | 59 |   |
| 90.0 | 105 | -98 | -43 | 48 |   |
| 88.0 | 89 | -80 | -37 | 48 |   |
| 86.0 | 76 | -70 | -30 | 46 |   |
| 84.0 | 53 | -46 | -39 | 44 |   |
| 82.0 | 40 | -37 | -46 | 55 |   |
| 80.0 | 14 | -10 | -37 | 45 |   |
| 78.0 | -21 | 30 | -18 | 33 |   |
| 76.0 | -40 | 51 | -42 | 36 |   |
| 74.0 | -72 | 78 | -39 | 43 |   |
| 72.0 | -98 | 114 | -15 | 22 |   |
| 70.0 | -148 | 158 | -23 | 24 |   |
| 68.0 | -168 | 172 | -19 | 13 |   |
| 66.0 | -188 | 198 | -15 | 18 |   |
| 64.0 | -210 | 218 | -14 | 29 |   |
| 62.0 | -243 | 247 | 3 | 7 |   |
| 60.0 | -265 | 275 | 9 | 8 |   |
| 58.0 | -263 | 270 | -2 | 14 |   |
| 56.0 | -259 | 260 | 10 | 7 |   |
| 54.0 | -296 | 300 | -5 | 4 |   |
| 52.0 | -255 | 261 | 10 | -7 |   |
| 50.0 | -252 | 257 | 9 | -9 |   |
| 48.0 | -258 | 268 | 1 | 18 |   |
| 46.0 | -221 | 229 | 12 | -4 |   |
| 44.0 | -239 | 241 | 7 | 2 |   |
| 42.0 | -217 | 223 | 8 | 5 |   |
| 40.0 | -186 | 196 | -1 | -3 |   |
| 38.0 | -149 | 154 | 6 | 2 |   |
| 36.0 | -149 | 164 | 10 | 5 |   |
| 34.0 | -136 | 141 | 6 | -1 |   |
| 32.0 | -111 | 117 | -2 | 6 |   |
| 30.0 | -81 | 93 | 16 | -13 |   |
| 28.0 | -94 | 99 | 6 | 3 |   |
| 26.0 | -70 | 76 | 24 | -22 |   |
| 24.0 | -68 | 77 | 50 | -43 |   |

… (600 more rows in the original file)

## SCB-3\_export\_20260206.csv

[Open the file](inputs/SCB-3_export_20260206.csv) · CSV table, 9 KB

| RDM EXPORT | 4.1 |   |   |   |   |
|---|---|---|---|---|---|
| SITE | SAND CREEK BLUFF MP 1398.6 |   |   |   |   |
| CASING | SCB-3 |   |   |   |   |
| UNITS | ENGLISH |   |   |   |   |
| INTERVAL\_FT | 2.0 |   |   |   |   |
| INSTR\_CONST | 20000 |   |   |   |   |
| EXPORTED | 2026-02-06 08:16 |   |   |   |   |
| NUM\_SURVEYS | 10 |   |   |   |   |
| SURVEY | 1 |   |   |   |   |
| DATE | 2024-09-18 |   |   |   |   |
| TIME | 09:12 |   |   |   |   |
| OPERATOR | B CHAVEZ |   |   |   |   |
| PROBE | DP-40731 |   |   |   |   |
| REMARKS | INITIAL SET |   |   |   |   |
| DEPTH\_FT | A0 | A180 | B0 | B180 | FLAG |
| 72.0 | 101 | -100 | 29 | -23 |   |
| 70.0 | 94 | -85 | 27 | -30 |   |
| 68.0 | 105 | -102 | 20 | -18 |   |
| 66.0 | 82 | -86 | 11 | -2 |   |
| 64.0 | 75 | -71 | 1 | 4 |   |
| 62.0 | 56 | -47 | 25 | -9 |   |
| 60.0 | 26 | -21 | 16 | -3 |   |
| 58.0 | 29 | -20 | 8 | 4 |   |
| 56.0 | -3 | 5 | -14 | 6 |   |
| 54.0 | -53 | 60 | 10 | -4 |   |
| 52.0 | -68 | 77 | 9 | -6 |   |
| 50.0 | -96 | 107 | 6 | 1 |   |
| 48.0 | -113 | 120 | 7 | -3 |   |
| 46.0 | -128 | 133 | 17 | -9 |   |
| 44.0 | -164 | 169 | 17 | -7 |   |
| 42.0 | -130 | 138 | 28 | -15 |   |
| 40.0 | -153 | 162 | 26 | -22 |   |
| 38.0 | -162 | 168 | 36 | -32 |   |
| 36.0 | -135 | 139 | 27 | -14 |   |
| 34.0 | -112 | 117 | 21 | -16 |   |
| 32.0 | -109 | 118 | 22 | -25 |   |
| 30.0 | -93 | 102 | 37 | -31 |   |
| 28.0 | -56 | 63 | 33 | -28 |   |
| 26.0 | -45 | 56 | 30 | -21 |   |
| 24.0 | -33 | 39 | 53 | -36 |   |
| 22.0 | -4 | 17 | 44 | -34 |   |
| 20.0 | -1 | 8 | 57 | -47 |   |
| 18.0 | -5 | 11 | 58 | -49 |   |
| 16.0 | 14 | -4 | 57 | -53 |   |
| 14.0 | 9 | -1 | 91 | -76 |   |
| 12.0 | -13 | 18 | 83 | -75 |   |
| 10.0 | 9 | 2 | 93 | -96 |   |
| 8.0 | -22 | 29 | 88 | -82 |   |
| 6.0 | -40 | 55 | 101 | -80 |   |
| 4.0 | -36 | 45 | 86 | -87 |   |
| 2.0 | -31 | 38 | 73 | -70 |   |
| END |   |   |   |   |   |
| SURVEY | 2 |   |   |   |   |
| DATE | 2024-11-20 |   |   |   |   |
| TIME | 09:40 |   |   |   |   |
| OPERATOR | B CHAVEZ |   |   |   |   |
| PROBE | DP-40731 |   |   |   |   |
| REMARKS |   |   |   |   |   |
| DEPTH\_FT | A0 | A180 | B0 | B180 | FLAG |
| 72.0 | 107 | -96 | 31 | -19 |   |

… (398 more rows in the original file)
