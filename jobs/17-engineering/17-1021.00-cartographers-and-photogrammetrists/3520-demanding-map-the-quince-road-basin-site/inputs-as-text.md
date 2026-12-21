# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2511-0417\_UAS\_processing\_report.pdf

[Open the file](inputs/2511-0417_UAS_processing_report.pdf) · PDF, 85 KB

```
--- page 1 of 2 ---
2511-0417 UAS Processing Report, Rev 1
Page 1
Anacua Constructors  |  Geospatial Services, UAS Group
UAS Photogrammetry Processing Report
Job
Site
Flight date
Report
Prepared by
2511-0417
Quince Road Regional Detention Basin
11/18/2025
Rev 1, 12/15/2025
L. Hamilton
1. Acquisition
Item
Value
Aircraft / camera
DJI M350 RTK / Zenmuse P1, 35 mm, 45 MP, mechanical shutter
Mission
Nadir double grid plus one oblique pass, 200 ft AGL
Nominal GSD
0.025 ft
Overlap
80% forward, 75% side
Images
642 captured, 642 aligned
Takeoff / landing
11:52 / 12:41 CST, 11/18/2025
Conditions
Clear, 71 F, wind SE 9 mph. Canal running full, pond calm.
Pilot
L. Hamilton, Part 107
2. Control
Nine paneled ground control points, G1 to G9, set and observed 11/17/2025 by RTK. Base on CP-102, held at N
16,634,214.000, E 1,083,236.000, elev 94.42 from the 11/12/2025 control sheet. 180-epoch observations, two per
panel, averaged. NAD83(2011) Texas South, NAVD88 (GEOID18), US survey feet.
Check observation on CP-103: N 16,634,912.020, E 1,083,261.980, elev 96.29.
All nine panels were used as control in the bundle adjustment. Image residuals after adjustment, feet:
GCP
Northing
Easting
Elev
dN
dE
dZ
G1
16,634,069.63
1,082,069.91
95.86
+0.05
-0.06
+0.02
G2
16,634,130.06
1,082,373.82
95.46
-0.02
-0.03
+0.04
G3
16,634,040.00
1,083,019.98
95.17
-0.01
-0.01
-0.05
G4
16,634,150.27
1,083,276.26
94.56
-0.03
+0.03
-0.00
G5
16,634,470.03
1,082,400.45
95.47
-0.00
+0.01
-0.01
G6
16,634,499.71
1,082,859.43
95.29
+0.03
+0.03
-0.02
G7
16,634,884.59
1,082,075.39
97.08
-0.00
-0.01
-0.03
G8
16,634,878.16
1,082,860.00
96.52
-0.01
-0.02
+0.03
G9
16,634,469.96
1,083,262.14
94.97
-0.01
+0.01
+0.02
RMSE
0.02
0.03
0.03
3. Products
Orthophoto. 2511-0417_ortho_2025-11-18.jpg, resampled to 0.50 ft pixel, JPEG with world file (pixel-center
convention). Orthorectified on the ground surface, so roofs, trees and poles lean or shift slightly.
Ground points. 2511-0417_uas_ground_10ft.csv. Dense cloud (about 41 million points) run through automatic ground
classification, cell size 60 ft, maximum angle 12 deg, maximum distance 1.5 ft, then gridded to 10 ft by lowest-quartile
mean. Buildings and tree crowns dropped out as voids. No manual classification edit was made.

--- page 2 of 2 ---
2511-0417 UAS Processing Report, Rev 1
Page 2
4. Vertical check
Surface compared with the field crew's topographic shots from 12/10/2025 at open, unvegetated locations south and
east of the ditch. Surface elevation minus shot elevation, feet:
Shots compared
Mean
Std. dev.
RMSE (z)
Largest
38
+0.00
0.08
0.08
0.17
The surface shows no vertical bias against the ground survey and needs no vertical adjustment. RMSE is inside the
one-third contour interval limit for 0.5 ft contours (0.17 ft).
5. Conclusion
The ground surface is suitable for 0.5 ft contour mapping of the 30-acre site at 1 in = 50 ft.
Revision 1 adds Section 4. Products are unchanged from Revision 0 (11/24/2025).
```

## 2511-0417\_control\_sheet.pdf

[Open the file](inputs/2511-0417_control_sheet.pdf) · PDF, 4 KB

```
2511-0417 Control Data Sheet, issued 11/12/2025
Page 1
Anacua Constructors  |  Geospatial Services
Project Control Data Sheet
Job
Project
Date issued
Prepared by
2511-0417
Quince Road Regional Detention Basin, Hidalgo County, TX
11/12/2025
H. Huang
Coordinate basis
Texas Coordinate System of 1983, South Zone (4205), NAD83(2011) epoch 2010.00. US survey feet. Grid coordinates;
combined scale factor at site 0.999962. All job files, field and office, are on grid. No surface scaling on this job.
Vertical: NAVD88, US survey feet. Bench mark elevations below are from the Hidalgo Palms Drainage District 2022
level network adjustment.
Project control points
Point
Northing (ft)
Easting (ft)
Elev (ft)
Description
CP-101
16,634,548.000
1,082,062.000
95.47
5/8" IR w/ cap, 29 ft E of edge of pavement, W field line
CP-102
16,634,214.000
1,083,236.000
94.42
5/8" IR w/ cap, turnrow S of drain ditch, SE field corner
CP-103
16,634,912.000
1,083,262.000
95.89
5/8" IR w/ cap, S toe of Lateral 14, NE corner of tract
CP-104
16,634,046.000
1,082,058.000
95.88
5/8" IR w/ cap, SW field corner, 25 ft E of shoulder
Positions and elevations: OPUS-S, one session per point, 2.1 to 2.6 hr, observed 11/06 and 11/07/2025, GEOID18.
Level loop through the project control to be run when the crew is back on site.
District bench marks
Mark
Northing (scaled)
Easting (scaled)
Elev (ft)
Description
HP-17
16,634,968
1,082,024
101.214
Brass disk in concrete siphon headwall, Lateral 14 at N.
Quince Rd
HP-18
16,634,972
1,083,296
100.362
Brass disk in gate structure, Lateral 14 at east tract line
OPUS session summary
Point
Start (CST)
Duration
Obs used
Fixed amb.
Overall RMS
p-p N / E / Up (m)
CP-101
11/06 08:41
2 h 34 m
94%
88%
0.014 m
0.007 / 0.005 / 0.016
CP-104
11/06 11:38
2 h 20 m
92%
86%
0.015 m
0.008 / 0.009 / 0.021
CP-103
11/07 08:15
2 h 26 m
91%
84%
0.015 m
0.006 / 0.010 / 0.024
CP-102
11/07 11:02
2 h 07 m
78%
71%
0.021 m
0.011 / 0.014 / 0.058
Stakes: lath and pink flagging at all CPs. Texas 811 ticket 2531104417 closed 11/05/2025; gas line markers (PLM)
along ditch are operator markers only.
```

## 2511-0417\_field\_book\_HH-58.pdf

[Open the file](inputs/2511-0417_field_book_HH-58.pdf) · PDF, 27 KB

```
--- page 1 of 6 ---
ANACUA CONSTRUCTORS  FIELD BOOK HH-58
PG 41
Quince Rd Basin topo  Day 1
Tue 12/9/25
HH / J. Kealoha
58 F, clear, wind SE 10-15. R12i base + rover, TSC7.
Base on CP-101 (sheet coords). Rover HR 2.0 m fixed.
7:55 set up. Chk CP-104 = pt 100. good
Grid per control sheet, US ft.
Quince Rd EP / crown first, strings 1-3
Culvert: 36" RCP under road. HW tops shot E + W, inverts
 pulled by tape, see p. 45
Lateral 14: TOB both banks + toes, pts 149-204.
 Canal full. Did not go in the lining.
Ditch N bank: TOB string 8, pts 208-234
Barn cors at slab, FF at S door. Pad edge = string 9.
 Caliche pile + loader working on E half of pad,
 stayed clear of it. No shots on/near pile.
N field open ground, GS 268-330. Disked, firm.
Low spot out in the middle of N field, took extra shots.
 Damp in bottom, no water standing.
TEST PIT 1 = backhoe pit, open, taped off
Chk CP-104 again = pt 340. good
Done 2:00. Files dumped to job folder.
Tomorrow: S side, cane, NE grass, tail pond

--- page 2 of 6 ---
ANACUA CONSTRUCTORS  FIELD BOOK HH-58
PG 42
Day 2  S side / E side
Wed 12/10/25
HH / JK
61 F, overcast. Same rover, HR 2.0 m.
Radio drops out past the cane from 101, so base moved
to CP-102 today (sheet coords + elev).
Chk CP-103 = pt 400, hz 0.03 fine
Ditch S bank TOB string 14, pts 401-427, going W.
 Trucks have been crossing S bank W of the cane.
South field GS, then up the rows thru cane.
 Cane 8-9 ft, not cut. 45 shots in it (GS CANE), between
 pts 435 and 527. Slow.
NE: guinea grass waist to chest high, some brush.
 39 shots in it (GS GRASS). Rod point down on dirt ea. time.
Open strip N of ditch east end also today.
Tail pond: TOB 15 + water edge 16, pts 619-648,
 1:20-1:35 pm. Did not sound it. Green, can't see bottom.
E HW top of culvert again = pt 649
Chk CP-103 = pt 650
Done 1:50.

--- page 3 of 6 ---
ANACUA CONSTRUCTORS  FIELD BOOK HH-58
PG 43
Level loop  101-104
Thu 12/11/25
HH rod / JK inst
Sta
BS
HI
FS
Elev
dist
HP-17
2.71
101.214
BM disk
TP 1
5.02
4.08
158
TP 2
6.89
4.40
148
CP-101
5.03
4.35
153
TP 3
4.62
4.60
103
HW E CULV
4.40
6.08
109
TP 4
6.48
3.53
94
TP 5
2.93
4.55
107
CP-104
4.25
6.05
109
TP 6
6.65
5.93
207
TP 7
6.33
5.37
204
TP 8
5.67
3.67
202
TP 9
3.47
4.50
216
TP 10
5.00
6.33
218
DNA03, fiberglass rod, turns on plate. 64 F, hazy.
HW E CULV = top of E headwall, N end, chiseled X
cont. next pg

--- page 4 of 6 ---
ANACUA CONSTRUCTORS  FIELD BOOK HH-58
PG 44
Level loop  101-104  cont.
Thu 12/11/25
HH rod / JK inst
Sta
BS
HI
FS
Elev
dist
CP-102
6.64
6.72
206
TP 11
6.62
5.75
184
TP 12
5.15
3.78
191
TP 13
3.28
6.36
183
CP-103
5.68
8.94
184
HP-18
4.46
2.53
79
TP 14
5.79
3.62
227
TP 15
3.92
3.87
228
TP 16
4.27
5.92
233
TP 17
5.42
3.47
230
TP 18
3.17
8.40
218
HP-17
4.39
227
HP-18 = BM disk, gate structure
Out + back thru 101, 104, 102, 103. Closed on HP-17.
Not reduced, office to work up.
District marks both look good, no damage.

--- page 5 of 6 ---
ANACUA CONSTRUCTORS  FIELD BOOK HH-58
PG 45
Culvert + ditch details
12/9/25
HH
36" RCP, N. Quince Rd. Tape down from top of headwall
to flow line:
   E end (outlet to ditch)   8.10
   W end (inlet)                 8.22
HW E shot 134/135, HW W shot 136/137
Pipe abt 1/3 full, clear, no silt. Riprap thin at outlet.
top HW
8.10
FL
E headwall, looking W
TOB 14
TOB 8
W.S.
FL 19
EW 21
EW 17
TOE 20
TOE 18
typ. section, looking W (upstream)
(string nos. added 1/6/26)

--- page 6 of 6 ---
ANACUA CONSTRUCTORS  FIELD BOOK HH-58
PG 46
Day 3  ditch bottom, pad, checks
Tue 1/6/26
HH / JK
55 F, clear, calm. Base on CP-101. HR 2.0 m at start.
Chk CP-103 = pt 700. good
Ditch sections every 50 ft from culvert going E.
 EW / TOE / FL / TOE / EW, zigzag. Pts 701-835
Water running abt a foot and a half.
9:28 started at HW
10:45 bottom gone soft, JK had the rod raised to 2.5 m
 to keep the head out of the bank brush.
11:08 at E line. Ditch keeps going E, same section.
11:50 rod back down to 2.0 m.
 Pad is clear now so gridded E half of it, 836-851.
1:10 check shots all around site, CK, 24 ea.,
 pts 852-875. 2 min obs each.
Chk CP-103 = pt 876. good
Cane still standing. Grass same.
Pond abt same level as Dec, did not reshoot.
Done 2:30
```

## 2511-0417\_limits\_and\_basin.dxf

[Open the file](inputs/2511-0417_limits_and_basin.dxf) · CAD drawing (DXF), 56 KB

```
Drawing with 16 objects on the layers 0, Defpoints, V-LIMT, V-CTRL, C-BASN-PROP
Text in the drawing:
MAPPING LIMIT
PROPOSED BASIN, TOP OF SLOPE (30% CONCEPT)
CP-101
CP-102
CP-103
CP-104
HP-17
HP-18
```

## 2511-0417\_ortho\_2025-11-18.jgw

[Open the file](inputs/2511-0417_ortho_2025-11-18.jgw) · JGW file, 1 KB

```
0.500000
0.000000
0.000000
-0.500000
1082000.250000
16634999.750000
```

## 2511-0417\_ortho\_2025-11-18.jpg

[Open the file](inputs/2511-0417_ortho_2025-11-18.jpg) · picture, 975 KB

Picture, 2600 x 2000 pixels (975 KB).

## 2511-0417\_topo\_raw.csv

[Open the file](inputs/2511-0417_topo_raw.csv) · CSV table, 53 KB

| PT | NORTHING | EASTING | ELEV | DESC | HR\_FT | HPREC | VPREC | LOCAL\_TIME |
|---|---|---|---|---|---|---|---|---|
| 100 | 16634045.589 | 1082058.225 | 95.915 | CHK CP-104 | 6.562 | 0.030 | 0.036 | 2025-12-09 08:12:00 |
| 101 | 16634000.000 | 1082010.509 | 97.353 | EP1 ST | 6.562 | 0.033 | 0.039 | 2025-12-09 08:12:18 |
| 102 | 16634100.000 | 1082010.970 | 97.403 | EP1 | 6.562 | 0.035 | 0.034 | 2025-12-09 08:12:34 |
| 103 | 16634200.000 | 1082011.235 | 97.407 | EP1 | 6.562 | 0.012 | 0.058 | 2025-12-09 08:12:48 |
| 104 | 16634300.000 | 1082011.109 | 97.450 | EP1 | 6.562 | 0.032 | 0.049 | 2025-12-09 08:13:16 |
| 105 | 16634400.000 | 1082010.928 | 97.385 | EP1 | 6.562 | 0.030 | 0.047 | 2025-12-09 08:13:40 |
| 106 | 16634500.000 | 1082010.874 | 97.301 | EP1 | 6.562 | 0.018 | 0.049 | 2025-12-09 08:14:13 |
| 107 | 16634600.000 | 1082010.498 | 97.383 | EP1 | 6.562 | 0.013 | 0.059 | 2025-12-09 08:14:46 |
| 108 | 16634700.000 | 1082011.220 | 97.422 | EP1 | 6.562 | 0.032 | 0.048 | 2025-12-09 08:15:06 |
| 109 | 16634800.000 | 1082010.894 | 97.338 | EP1 | 6.562 | 0.031 | 0.063 | 2025-12-09 08:15:41 |
| 110 | 16634900.000 | 1082010.849 | 97.370 | EP1 | 6.562 | 0.023 | 0.053 | 2025-12-09 08:15:58 |
| 111 | 16635000.000 | 1082010.741 | 97.372 | EP1 END | 6.562 | 0.027 | 0.045 | 2025-12-09 08:16:18 |
| 112 | 16635000.000 | 1082022.000 | 97.591 | RCL2 ST | 6.562 | 0.028 | 0.045 | 2025-12-09 08:16:39 |
| 113 | 16634900.000 | 1082022.000 | 97.614 | RCL2 | 6.562 | 0.034 | 0.034 | 2025-12-09 08:17:14 |
| 114 | 16634800.000 | 1082022.000 | 97.588 | RCL2 | 6.562 | 0.029 | 0.048 | 2025-12-09 08:17:37 |
| 115 | 16634700.000 | 1082022.000 | 97.617 | RCL2 | 6.562 | 0.033 | 0.054 | 2025-12-09 08:18:11 |
| 116 | 16634600.000 | 1082022.000 | 97.644 | RCL2 | 6.562 | 0.031 | 0.054 | 2025-12-09 08:18:39 |
| 117 | 16634500.000 | 1082022.000 | 97.585 | RCL2 | 6.562 | 0.023 | 0.041 | 2025-12-09 08:19:13 |
| 118 | 16634400.000 | 1082022.000 | 97.629 | RCL2 | 6.562 | 0.034 | 0.043 | 2025-12-09 08:19:39 |
| 119 | 16634300.000 | 1082022.000 | 97.621 | RCL2 | 6.562 | 0.027 | 0.035 | 2025-12-09 08:19:59 |
| 120 | 16634200.000 | 1082022.000 | 97.556 | RCL2 | 6.562 | 0.024 | 0.038 | 2025-12-09 08:20:33 |
| 121 | 16634100.000 | 1082022.000 | 97.618 | RCL2 | 6.562 | 0.020 | 0.043 | 2025-12-09 08:21:07 |
| 122 | 16634000.000 | 1082022.000 | 97.574 | RCL2 END | 6.562 | 0.034 | 0.038 | 2025-12-09 08:21:40 |
| 123 | 16634000.000 | 1082032.947 | 97.406 | EP3 ST | 6.562 | 0.022 | 0.036 | 2025-12-09 08:22:12 |
| 124 | 16634100.000 | 1082033.022 | 97.407 | EP3 | 6.562 | 0.022 | 0.045 | 2025-12-09 08:22:28 |
| 125 | 16634200.000 | 1082033.031 | 97.314 | EP3 | 6.562 | 0.034 | 0.057 | 2025-12-09 08:23:03 |
| 126 | 16634300.000 | 1082032.915 | 97.310 | EP3 | 6.562 | 0.024 | 0.045 | 2025-12-09 08:23:28 |
| 127 | 16634400.000 | 1082032.990 | 97.383 | EP3 | 6.562 | 0.024 | 0.070 | 2025-12-09 08:23:51 |
| 128 | 16634500.000 | 1082033.010 | 97.422 | EP3 | 6.562 | 0.027 | 0.047 | 2025-12-09 08:24:06 |
| 129 | 16634600.000 | 1082033.164 | 97.334 | EP3 | 6.562 | 0.029 | 0.040 | 2025-12-09 08:24:33 |
| 130 | 16634700.000 | 1082033.195 | 97.323 | EP3 | 6.562 | 0.017 | 0.027 | 2025-12-09 08:24:47 |
| 131 | 16634800.000 | 1082032.886 | 97.351 | EP3 | 6.562 | 0.026 | 0.056 | 2025-12-09 08:25:20 |
| 132 | 16634900.000 | 1082032.950 | 97.360 | EP3 | 6.562 | 0.030 | 0.028 | 2025-12-09 08:25:35 |
| 133 | 16635000.000 | 1082033.168 | 97.380 | EP3 END | 6.562 | 0.032 | 0.062 | 2025-12-09 08:26:11 |
| 134 | 16634338.000 | 1082044.000 | 95.389 | HW TOP | 6.562 | 0.021 | 0.052 | 2025-12-09 09:08:07 |
| 135 | 16634322.000 | 1082044.000 | 95.417 | HW TOP | 6.562 | 0.030 | 0.043 | 2025-12-09 09:08:25 |
| 136 | 16634339.000 | 1082002.000 | 95.628 | HW TOP | 6.562 | 0.015 | 0.040 | 2025-12-09 09:08:45 |
| 137 | 16634323.000 | 1082002.000 | 95.611 | HW TOP | 6.562 | 0.040 | 0.042 | 2025-12-09 09:09:22 |
| 138 | 16634095.192 | 1082049.298 | 96.552 | PP | 6.562 | 0.035 | 0.050 | 2025-12-09 09:09:53 |
| 139 | 16634299.944 | 1082048.802 | 96.396 | PP | 6.562 | 0.035 | 0.047 | 2025-12-09 09:10:20 |
| 140 | 16634505.171 | 1082048.831 | 96.515 | PP | 6.562 | 0.031 | 0.052 | 2025-12-09 09:10:36 |
| 141 | 16634715.077 | 1082048.879 | 96.747 | PP | 6.562 | 0.022 | 0.062 | 2025-12-09 09:11:03 |
| 142 | 16634902.339 | 1082049.400 | 97.019 | PP | 6.562 | 0.030 | 0.030 | 2025-12-09 09:11:22 |
| 143 | 16634905.067 | 1082249.729 | 96.561 | PP | 6.562 | 0.034 | 0.052 | 2025-12-09 09:11:41 |
| 144 | 16634903.117 | 1082454.800 | 96.074 | PP | 6.562 | 0.026 | 0.046 | 2025-12-09 09:12:03 |
| 145 | 16634901.651 | 1082659.935 | 96.083 | PP | 6.562 | 0.025 | 0.042 | 2025-12-09 09:12:24 |
| 146 | 16634901.836 | 1082865.094 | 96.168 | PP | 6.562 | 0.041 | 0.028 | 2025-12-09 09:12:45 |
| 147 | 16634902.032 | 1083070.511 | 96.066 | PP | 6.562 | 0.026 | 0.043 | 2025-12-09 09:13:18 |
| 148 | 16634902.758 | 1083274.778 | 95.782 | PP | 6.562 | 0.029 | 0.047 | 2025-12-09 09:13:42 |
| 149 | 16634936.008 | 1082070.000 | 100.116 | TOB4 ST | 6.562 | 0.028 | 0.038 | 2025-12-09 09:31:27 |
| 150 | 16634936.380 | 1082150.000 | 100.124 | TOB4 | 6.562 | 0.029 | 0.034 | 2025-12-09 09:32:03 |
| 151 | 16634936.206 | 1082250.000 | 100.130 | TOB4 | 6.562 | 0.031 | 0.062 | 2025-12-09 09:32:24 |
| 152 | 16634936.246 | 1082350.000 | 100.060 | TOB4 | 6.562 | 0.029 | 0.037 | 2025-12-09 09:32:39 |
| 153 | 16634936.844 | 1082450.000 | 100.037 | TOB4 | 6.562 | 0.042 | 0.057 | 2025-12-09 09:32:53 |
| 154 | 16634936.295 | 1082550.000 | 99.990 | TOB4 | 6.562 | 0.027 | 0.039 | 2025-12-09 09:33:17 |
| 155 | 16634935.376 | 1082650.000 | 100.016 | TOB4 | 6.562 | 0.028 | 0.058 | 2025-12-09 09:33:31 |
| 156 | 16634935.800 | 1082750.000 | 99.920 | TOB4 | 6.562 | 0.032 | 0.044 | 2025-12-09 09:34:04 |
| 157 | 16634935.768 | 1082850.000 | 99.993 | TOB4 | 6.562 | 0.033 | 0.057 | 2025-12-09 09:34:40 |
| 158 | 16634936.234 | 1082950.000 | 99.938 | TOB4 | 6.562 | 0.022 | 0.069 | 2025-12-09 09:35:01 |

… (610 more rows in the original file)

## 2511-0417\_uas\_ground\_10ft.csv

[Open the file](inputs/2511-0417_uas_ground_10ft.csv) · CSV table, 340 KB

| EASTING | NORTHING | ELEV |
|---|---|---|
| 1082000.0 | 16634000.0 | 97.43 |
| 1082010.0 | 16634000.0 | 97.65 |
| 1082020.0 | 16634000.0 | 97.93 |
| 1082030.0 | 16634000.0 | 97.83 |
| 1082040.0 | 16634000.0 | 97.48 |
| 1082050.0 | 16634000.0 | 96.92 |
| 1082060.0 | 16634000.0 | 96.33 |
| 1082070.0 | 16634000.0 | 96.22 |
| 1082080.0 | 16634000.0 | 96.42 |
| 1082090.0 | 16634000.0 | 96.20 |
| 1082100.0 | 16634000.0 | 96.34 |
| 1082110.0 | 16634000.0 | 96.31 |
| 1082120.0 | 16634000.0 | 96.32 |
| 1082130.0 | 16634000.0 | 96.29 |
| 1082140.0 | 16634000.0 | 96.31 |
| 1082150.0 | 16634000.0 | 96.32 |
| 1082160.0 | 16634000.0 | 96.24 |
| 1082170.0 | 16634000.0 | 96.25 |
| 1082180.0 | 16634000.0 | 96.13 |
| 1082190.0 | 16634000.0 | 96.27 |
| 1082200.0 | 16634000.0 | 96.20 |
| 1082210.0 | 16634000.0 | 96.01 |
| 1082220.0 | 16634000.0 | 96.20 |
| 1082230.0 | 16634000.0 | 96.20 |
| 1082240.0 | 16634000.0 | 96.02 |
| 1082250.0 | 16634000.0 | 96.09 |
| 1082260.0 | 16634000.0 | 96.11 |
| 1082270.0 | 16634000.0 | 96.02 |
| 1082280.0 | 16634000.0 | 96.06 |
| 1082290.0 | 16634000.0 | 96.00 |
| 1082300.0 | 16634000.0 | 96.01 |
| 1082310.0 | 16634000.0 | 95.94 |
| 1082320.0 | 16634000.0 | 96.11 |
| 1082330.0 | 16634000.0 | 95.98 |
| 1082340.0 | 16634000.0 | 95.89 |
| 1082350.0 | 16634000.0 | 96.01 |
| 1082360.0 | 16634000.0 | 95.95 |
| 1082370.0 | 16634000.0 | 95.94 |
| 1082380.0 | 16634000.0 | 96.10 |
| 1082390.0 | 16634000.0 | 95.95 |
| 1082400.0 | 16634000.0 | 95.87 |
| 1082410.0 | 16634000.0 | 95.90 |
| 1082420.0 | 16634000.0 | 95.86 |
| 1082430.0 | 16634000.0 | 95.88 |
| 1082440.0 | 16634000.0 | 95.88 |
| 1082450.0 | 16634000.0 | 95.78 |
| 1082460.0 | 16634000.0 | 95.76 |
| 1082470.0 | 16634000.0 | 95.81 |
| 1082480.0 | 16634000.0 | 95.83 |
| 1082490.0 | 16634000.0 | 95.62 |
| 1082500.0 | 16634000.0 | 95.72 |
| 1082510.0 | 16634000.0 | 95.77 |
| 1082520.0 | 16634000.0 | 95.73 |
| 1082530.0 | 16634000.0 | 95.59 |
| 1082540.0 | 16634000.0 | 95.78 |
| 1082550.0 | 16634000.0 | 95.67 |
| 1082560.0 | 16634000.0 | 95.62 |
| 1082570.0 | 16634000.0 | 95.73 |
| 1082580.0 | 16634000.0 | 95.60 |

… (12,833 more rows in the original file)

## GS-04\_mapping\_drafting\_standard\_r3.docx

[Open the file](inputs/GS-04_mapping_drafting_standard_r3.docx) · Word document, 38 KB

#### GS-04 Mapping and Drafting Standard

Anacua Constructors, Geospatial Services. Revision 3, March 4, 2025. Applies to existing-conditions maps and profiles issued to Design.

##### 1. Sheets

- Sheet size 36 x 24 in (ARCH D), landscape. Border 0.5 in. Title block on the right edge, 4 to 5 in wide.

- Title block carries job number, project, client, sheet title, sheet number (V-101, V-102), scale, contour interval, date, drawn by, and revision. Leave the checked-by field blank until it has been checked. Client for job 2511-0417: Hidalgo Palms Drainage District.

- Topographic maps: 1 in = 50 ft unless Design asks otherwise. Grid ticks every 200 ft with coordinates. North arrow, bar scale, legend and general notes on every map sheet.

- Profiles: horizontal 1 in = 50 ft, vertical 1 in = 5 ft. Grid 50 ft by 1 ft. Elevations to 0.01 ft at each surveyed station.

- Plotted text not smaller than 0.08 in. Index contour labels 0.10 in, read uphill or left to right.

##### 2. Contours

Every fifth contour is an index contour, heavier and labeled. Contours in the DXF are polylines at true elevation. Design builds its surface from the DXF and the point file, so breaklines go in as 3D polylines.

##### 3. Stationing

Ditches are stationed along the surveyed flow line from the upstream structure, 0+00 at the structure outlet, increasing downstream. Left and right are looking downstream.

##### 4. DXF layers

| Layer       | Content                                 | Color |
|-------------|-----------------------------------------|-------|
| V-TOPO-MAJR | Index contours                          | 34    |
| V-TOPO-MINR | Intermediate contours                   | 32    |
| V-TOPO-SPOT | Spot elevations                         | 7     |
| V-BRKL      | Breaklines, 3D                          | 6     |
| V-ROAD      | Pavement edge, crown, drives, caliche   | 8     |
| V-BLDG      | Buildings and structures                | 3     |
| V-DRAN      | Ditch lines, pipe, headwalls            | 5     |
| V-WATR      | Water edges                             | 4     |
| V-VEGE      | Tree line, crop and brush limits, trees | 84    |
| V-FENC      | Fences                                  | 9     |
| V-UTIL      | Poles, overhead lines, markers          | 1     |
| V-CTRL      | Control points and bench marks          | 2     |
| V-ANNO      | Text and labels                         | 7     |
| V-LIMT      | Mapping limit                           | 7     |

Add layers where the work needs them, same naming pattern. DXF format R2013 or later, US survey feet, grid coordinates, no block offsets or local origins.

##### 5. Field codes

| Code      | Meaning                                                |
|-----------|--------------------------------------------------------|
| EP / RCL  | Edge of pavement / road crown                          |
| TOB / TOE | Top of bank / toe of slope                             |
| FL        | Flow line                                              |
| EW        | Edge of water at the time of the shot                  |
| GS        | Ground shot. Suffix gives cover or surface where noted |
| CAL       | Edge of caliche surfacing                              |
| BLD / FF  | Building corner at slab / finished floor               |
| HW TOP    | Top of concrete headwall                               |
| PP / PLM  | Power pole / pipeline marker                           |
| FNC       | Fence                                                  |
| TR        | Tree, trunk diameter                                   |
| CK        | Accuracy check shot                                    |
| CHK       | Check on a control point                               |

A number directly after a code is a line string. ST starts the string and END ends it. Shots in a string connect in point-number order. Strings can be interleaved. ELEV in the raw file is the ground elevation as computed by the collector with the HR_FT value shown.

##### 6. Point files

Point files issued to Design are CSV with a header row: point number, northing, easting, elevation, description. Keep original point numbers.
