# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GPG\_25-1187\_report\_and\_proposal.pdf

[Open the file](inputs/GPG_25-1187_report_and_proposal.pdf) · PDF, 146 KB

```
--- page 1 of 4 ---
GPG 25-1187  Judson 1971 film reprocessing
1
Gulf Plains Geomatics, LLC
Photogrammetry, lidar and historical image services  |  Pensacola, Florida
Reprocessing of 1971 Aerial Film, Judson Ash Basin
Technical report, GPG job 25-1187
Prepared for Tri-River Power Cooperative, Dothan, Alabama
December 19, 2025. Project manager: Russell Bryant, CP
1. Summary
GPG scanned six frames of the February 11, 1971 film and processed them with a current
structure-from-motion and dense matching workflow. The result is a 25 ft grid of 1971 ground over
3,600 by 3,000 ft in NAD 83(2011) Alabama East and NAVD 88 (GEOID18), U.S. survey feet. Vertical
RMSE at the eleven control points is 0.38 ft. The 1971 Kelsh map was compiled to National Map
Accuracy Standards, which allow half a contour, or 2.5 ft. On that basis GPG recommends the
reprocessed surface as the base of record for pre-construction ground.
2. Film and scanning
Source: second-generation diapositives from can 71-118, frames 118-1 to 118-6, two lines of three,
nominal scale 1 in = 1,000 ft, 60 percent forward overlap. All exposures are vertical. Scanned at 2,400
dpi on an Epson 12000XL flatbed, 8-bit grey. Film borders and data strips were cropped from every
frame before import so the masks would not slow the matching. Ground sample distance is about 0.42
ft.
3. Orientation
Frames were loaded as a single frame camera of unknown calibration. Focal length, principal point,
three radial terms and two tangential terms were solved in the adjustment with all control points active.
Parameter
Start
Solved
Remark
Focal length
152.0 mm (nominal 6 in)
158.94 mm
Correlation with camera
height 0.98
Principal point x, y
0, 0
+1.83, -2.41 mm
From frame centre as
cropped
K1
0
-3.17e-02
Normalized; correlation with
focal length 0.94
K2, K3
0
+8.8e-03, -1.2e-03
P1, P2
0
+4.1e-04, -2.6e-04
Tie points
38,412
Mean reprojection error 0.71
pixel
Mean flying height above
ground
6,248 ft
4. Control
Eleven photo-identifiable points (road junctions, culvert ends, isolated trees, cemetery corners) were
surveyed by RTK in September 2025 by GPG with access from outside the dikes. All eleven were used

--- page 2 of 4 ---
GPG 25-1187  Judson 1971 film reprocessing
2
as control. Residuals after adjustment are below, in feet.
Point
Northing
Easting
Elev
dE
dN
dZ
P1
254,129.47
883,245.43
134.08
-0.18
-1.08
+0.03
P2
254,993.29
883,217.05
136.09
+0.10
-0.14
-0.58
P3
255,787.33
883,313.77
132.50
-0.16
+0.21
-0.04
P4
256,296.39
883,904.16
131.23
-0.11
-0.28
-0.28
P5
256,229.55
884,649.38
126.23
+0.24
+0.74
+0.13
P6
256,380.67
885,115.65
121.03
+0.19
-0.96
-0.32
P7
255,923.47
886,437.23
121.32
-0.16
+0.22
+0.55
P8
255,173.25
886,479.51
114.44
-0.23
+0.15
-0.10
P9
254,145.94
886,416.37
111.86
+0.14
-0.22
+0.79
P10
253,661.71
885,117.85
119.36
-0.23
+0.14
-0.30
P11
253,753.94
884,150.06
132.62
-0.65
-0.01
+0.12
RMSE
0.26
0.51
0.38
5. Surface and classes
The dense cloud was ground filtered and gridded at 25 ft. Grid nodes carry a class. G nodes have
matched ground within 25 ft. I nodes fall under tree crowns in 1971 and were interpolated from ground
found in canopy gaps and along the wood line. Class I is 30 percent of the grid.

--- page 3 of 4 ---
GPG 25-1187  Judson 1971 film reprocessing
3
6. Delivery
GPG_Judson_1971_ground_25ft.csv, fields E, N, Z, CLASS. 17,545 nodes. Orthophoto mosaic
delivered separately on drive.

--- page 4 of 4 ---
GPG 25-1187  Judson 1971 film reprocessing
4
Proposal 26-0034: same service at two further sites
January 27, 2026. To Steven Wood, Tri-River Power Cooperative. Valid 90 days.
GPG proposes to reprocess historical film at Plant Barlow and at Plant Tennille by the workflow
described in report 25-1187, with control placed outside the dikes as at Judson, and to deliver a 25 ft
pre-construction ground grid for each basin.
Site
Source
Frames
Fee
Barlow Ash Basin
1968 contact prints, can 68-041
11
$46,500
Tennille Cells 2-3
1977 film, can 77-206
9
$46,500
Total
$93,000
Fee includes scanning, control, orientation, grid, orthophoto and report. Work starts within three weeks
of notice to proceed and delivery is ten weeks after that. Either site can be ordered alone at the price
shown. Changes to the workflow or to control are priced on request.
Russell Bryant, CP
Gulf Plains Geomatics, LLC
```

## GPG\_Judson\_1971\_ground\_25ft.csv

[Open the file](inputs/GPG_Judson_1971_ground_25ft.csv) · CSV table, 411 KB

| E | N | Z | CLASS |
|---|---|---|---|
| 883000 | 253500 | 134.72 | G |
| 883025 | 253500 | 134.48 | G |
| 883050 | 253500 | 134.00 | G |
| 883075 | 253500 | 133.47 | G |
| 883100 | 253500 | 133.13 | G |
| 883125 | 253500 | 133.14 | G |
| 883150 | 253500 | 133.38 | G |
| 883175 | 253500 | 133.66 | G |
| 883200 | 253500 | 133.80 | G |
| 883225 | 253500 | 133.81 | G |
| 883250 | 253500 | 133.71 | G |
| 883275 | 253500 | 133.45 | G |
| 883300 | 253500 | 133.06 | G |
| 883325 | 253500 | 132.68 | G |
| 883350 | 253500 | 132.52 | G |
| 883375 | 253500 | 132.60 | G |
| 883400 | 253500 | 132.71 | G |
| 883425 | 253500 | 132.74 | G |
| 883450 | 253500 | 132.85 | G |
| 883475 | 253500 | 133.28 | G |
| 883500 | 253500 | 133.95 | G |
| 883525 | 253500 | 134.48 | G |
| 883550 | 253500 | 134.68 | G |
| 883575 | 253500 | 134.53 | G |
| 883600 | 253500 | 134.17 | G |
| 883625 | 253500 | 133.67 | G |
| 883650 | 253500 | 133.14 | G |
| 883675 | 253500 | 132.70 | G |
| 883700 | 253500 | 132.40 | G |
| 883725 | 253500 | 132.23 | G |
| 883750 | 253500 | 132.17 | G |
| 883775 | 253500 | 132.32 | G |
| 883800 | 253500 | 132.71 | G |
| 883825 | 253500 | 133.17 | G |
| 883850 | 253500 | 133.43 | G |
| 883875 | 253500 | 133.30 | G |
| 883900 | 253500 | 132.90 | G |
| 883925 | 253500 | 132.45 | G |
| 883950 | 253500 | 132.09 | G |
| 883975 | 253500 | 131.81 | G |
| 884000 | 253500 | 131.59 | G |
| 884025 | 253500 | 131.52 | G |
| 884050 | 253500 | 131.72 | G |
| 884075 | 253500 | 132.14 | G |
| 884100 | 253500 | 132.55 | G |
| 884125 | 253500 | 132.73 | G |
| 884150 | 253500 | 132.61 | G |
| 884175 | 253500 | 132.23 | G |
| 884200 | 253500 | 131.77 | G |
| 884225 | 253500 | 131.36 | G |
| 884250 | 253500 | 130.97 | G |
| 884275 | 253500 | 130.47 | G |
| 884300 | 253500 | 129.86 | G |
| 884325 | 253500 | 129.28 | G |
| 884350 | 253500 | 128.88 | G |
| 884375 | 253500 | 128.63 | G |
| 884400 | 253500 | 128.38 | G |
| 884425 | 253500 | 127.98 | G |
| 884450 | 253500 | 127.43 | G |

… (17,486 more rows in the original file)

## J-73-11\_final\_estimate\_1974.pdf

[Open the file](inputs/J-73-11_final_estimate_1974.pdf) · PDF, 305 KB

1 drawn or scanned page (305 KB).

## J-73-C-104\_borrow\_plan\_1973.pdf

[Open the file](inputs/J-73-C-104_borrow_plan_1973.pdf) · PDF, 464 KB

1 drawn or scanned page (464 KB).

## JUD-71-3\_digitized.dxf

[Open the file](inputs/JUD-71-3_digitized.dxf) · CAD drawing (DXF), 51 KB

```
Drawing with 194 objects on the layers 0, Defpoints, C-INDX, C-INTR, C-OBSC, WOODS, ROAD, ROAD-FARM, FENCE, DRAIN, CEMETERY, BLDG, SPOT, TICK, NOTES
Text in the drawing:
130.5
134.9
131.7
132.4
129.7
128.3
133.2
131.8
137.8
121.5
132.6
130.5
131.1
128.7
127.7
131.4
131.9
114.4
127.4
127.9
127.9
128.3
116.9
125.2
124.1
125.6
125.6
113.9
121.0
119.3
124.5
123.8
118.9
122.1
121.7
119.7
120.0
116.8
118.7
117.8
118.5
116.3
119.0
120.8
115.5
117.0
119.5
129.4
124.6
125.6
124.7
121.3
114.1
114.0
111.8
JUD-71-3  HEADS-UP DIGITIZED FROM 400 DPI SCAN - UNITS ARE SCAN INCHES, LOWER LEFT OF SCAN = 0,0   I. ESPINOZA 12/2025
```

## JUD-71-4\_digitized.dxf

[Open the file](inputs/JUD-71-4_digitized.dxf) · CAD drawing (DXF), 56 KB

```
Drawing with 225 objects on the layers 0, Defpoints, C-INDX, C-INTR, C-OBSC, WOODS, ROAD, ROAD-FARM, FENCE, DRAIN, CEMETERY, BLDG, SPOT, TICK, NOTES
Text in the drawing:
134.4
132.3
135.4
136.0
136.2
135.4
133.9
135.2
134.1
132.6
133.1
134.1
132.7
131.1
132.0
133.5
135.2
132.6
129.6
131.8
131.4
119.8
128.2
127.4
127.7
127.4
128.4
124.6
126.0
125.0
125.7
123.2
121.2
118.7
119.1
120.8
119.9
119.7
119.6
115.9
117.3
115.6
116.7
118.0
116.5
107.6
117.9
113.3
105.2
112.4
112.9
113.4
114.3
111.8
115.6
111.8
111.9
111.6
119.1
112.2
111.4
108.6
115.1
112.6
102.7
106.5
109.8
JUD-71-4  HEADS-UP DIGITIZED FROM 400 DPI SCAN - UNITS ARE SCAN INCHES, LOWER LEFT OF SCAN = 0,0   I. ESPINOZA 12/2025
```

## JUD-71\_sheets\_3\_and\_4\_scan.pdf

[Open the file](inputs/JUD-71_sheets_3_and_4_scan.pdf) · PDF, 1.2 MB

2 drawn or scanned pages (1,192 KB).

## Judson\_2025\_limits.dxf

[Open the file](inputs/Judson_2025_limits.dxf) · CAD drawing (DXF), 20 KB

```
Drawing with 4 objects on the layers 0, Defpoints, V-ASH-LIMT, V-DIKE-CRST-IN, V-DIKE-CRST-OUT, V-WATR-EDGE
Text in the drawing:
```

## Judson\_boring\_summary.xlsx

[Open the file](inputs/Judson_boring_summary.xlsx) · Excel workbook, 9 KB

**Sheet: Boring summary**

| Plant Judson Ash Basin - boring and sounding summary (compiled M. Allen, Geotechnical Records, 1/22/2026) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Coordinates NAD 83 Alabama East, US survey ft. Depths below ground surface at time of drilling. 1998 ground elevations as logged. |   |   |   |   |   |   |   |   |   |   |
| ID | Type | Year | Northing | Easting | Ground elev (ft) | Elev datum | Depth to bottom of ash (ft) | Depth to native, dike borings (ft) | How contact was picked | Material at and below contact |
| B-98-01 | SPT | 1998 | 254560 | 883950 | 129 | MSL (plant BM) | 14 |   | split spoon, contact from driller + recovery | hard light gray and red CLAY (CL-CH), smooth contact |
| B-98-02 | SPT | 1998 | 254590 | 884500 | 129.4 | MSL (plant BM) | 14 |   | split spoon, contact from driller + recovery | hard light gray and red CLAY (CL-CH), smooth contact |
| B-98-03 | SPT | 1998 | 255335 | 884680 | 128.7 | MSL (plant BM) | 5 |   | split spoon, contact from driller + recovery | dark brown sandy loam w/ fine roots, 0.5 ft, over red sandy CLAY (SC-CL) |
| B-98-04 | SPT | 1998 | 254690 | 885060 | 126.8 | MSL (plant BM) | 9.5 |   | split spoon, contact from driller + recovery | gray-brown topsoil w/ roots, then tan clayey SAND (SC) |
| B-98-05 | SPT | 1998 | 254459 | 885490 | 127 | MSL (plant BM) | 11 |   | split spoon, contact from driller + recovery | black organic SILT w/ roots and wood fragments (OL), then gray CLAY |
| B-98-06 | SPT | 1998 | 255100 | 885350 | 127.7 | MSL (plant BM) | 13 |   | split spoon, contact from driller + recovery | black organic silt, stump wood in shoe, gray clayey SAND below |
| B-98-07 | SPT | 1998 | 255485 | 884950 | 128.8 | MSL (plant BM) | 7 |   | split spoon, contact from driller + recovery | brown silty SAND, root mat, grading to red sandy CLAY |
| JAB-22-01 | Sonic | 2022 | 254629 | 884200 | 134.83 | NAVD 88 | 19.7 |   | continuous core | hard light gray and red CLAY (CL-CH), smooth contact |
| JAB-22-02 | SPT | 2022 | 254641 | 884740 | 134.81 | NAVD 88 | 19.5 |   | split spoon, contact from driller + recovery | hard light gray and red CLAY (CL-CH), smooth contact |
| JAB-22-03 | SPT | 2022 | 254830 | 884250 | 135.02 | NAVD 88 | 20 |   | split spoon, contact from driller + recovery | very stiff red and gray mottled sandy CLAY (CL) |
| JAB-22-04 | Sonic | 2022 | 254405 | 884120 | 135.31 | NAVD 88 | 20.4 |   | continuous core | very stiff mottled CLAY (CL), sharp contact |
| JAB-22-05 | SPT | 2022 | 254390 | 884585 | 134.84 | NAVD 88 | 20 |   | split spoon, contact from driller + recovery | very stiff red and gray mottled sandy CLAY (CL) |
| JAB-22-06 | SPT | 2022 | 254268 | 884400 | 135.1 | NAVD 88 | 7 |   | split spoon, contact from driller + recovery | gray-brown topsoil w/ roots, then tan clayey SAND (SC) |
| JAB-22-07 | SPT | 2022 | 254565 | 884985 | 134.36 | NAVD 88 | 15 |   | split spoon, contact from driller + recovery | brown silty SAND, root mat, grading to red sandy CLAY |
| JAB-22-08 | Sonic | 2022 | 255350 | 884290 | 134.76 | NAVD 88 | 7.6 |   | continuous core | brown silty SAND, root mat, grading to red sandy CLAY |
| JAB-22-09 | Sonic | 2022 | 255510 | 884440 | 134.42 | NAVD 88 | 7.6 |   | continuous core | gray-brown topsoil w/ roots, then tan clayey SAND (SC) |
| JAB-22-10 | SPT | 2022 | 255560 | 884789 | 134.63 | NAVD 88 | 13 |   | split spoon, contact from driller + recovery | dark brown sandy loam w/ fine roots, 0.5 ft, over red sandy CLAY (SC-CL) |
| JAB-22-11 | SPT | 2022 | 255415 | 884600 | 134.35 | NAVD 88 | 9.5 |   | split spoon, contact from driller + recovery | gray-brown topsoil w/ roots, then tan clayey SAND (SC) |
| JAB-22-12 | SPT | 2022 | 254996 | 884500 | 135.21 | NAVD 88 | 18.5 |   | split spoon, contact from driller + recovery | gray-brown topsoil w/ roots, then tan clayey SAND (SC) |
| JAB-22-13 | SPT | 2022 | 254940 | 883700 | 136.68 | NAVD 88 | 6.5 |   | split spoon, contact from driller + recovery | dark brown sandy loam w/ fine roots, 0.5 ft, over red sandy CLAY (SC-CL) |
| JAB-22-14 | SPT | 2022 | 255450 | 883730 | 136.22 | NAVD 88 | 4 |   | split spoon, contact from driller + recovery | gray-brown topsoil w/ roots, then tan clayey SAND (SC) |
| JAB-22-15 | Sonic | 2022 | 255380 | 884990 | 134.21 | NAVD 88 | 14 |   | continuous core | gray-brown topsoil w/ roots, then tan clayey SAND (SC) |
| JAB-22-16 | SPT | 2022 | 255745 | 884450 | 134.79 | NAVD 88 | 8 |   | split spoon, contact from driller + recovery | dark brown sandy loam w/ fine roots, 0.5 ft, over red sandy CLAY (SC-CL) |
| JAB-22-17 | Sonic | 2022 | 255090 | 885620 | 132.76 | NAVD 88 | 17.8 |   | continuous core | black organic SILT w/ roots and wood fragments (OL), then gray CLAY |
| JAB-22-18 | SPT | 2022 | 254730 | 885560 | 133.47 | NAVD 88 | 17.5 |   | split spoon, contact from driller + recovery | black organic SILT w/ roots and wood fragments (OL), then gray CLAY |
| JAB-22-19 | SPT | 2022 | 254650 | 885360 | 133.55 | NAVD 88 | 17.5 |   | split spoon, contact from driller + recovery | black organic silt, stump wood in shoe, gray clayey SAND below |
| JAB-22-20 | SPT | 2022 | 255770 | 885340 | 134.29 | NAVD 88 | 13 |   | split spoon, contact from driller + recovery | black organic silt, stump wood in shoe, gray clayey SAND below |
| JAB-22-21 | Sonic | 2022 | 255100 | 885060 | 134.42 | NAVD 88 | 23.1 |   | continuous core | dark gray silty SAND, leaf litter and roots at top |
| JAB-22-22 | SPT | 2022 | 255300 | 885680 | 132.88 | NAVD 88 | 17 |   | split spoon, contact from driller + recovery | black organic silt, stump wood in shoe, gray clayey SAND below |
| JAB-22-23 | SPT | 2022 | 254980 | 885742 | 132.71 | NAVD 88 | 5 |   | split spoon, contact from driller + recovery | compacted red sandy CLAY fill, 98 blows/ft, native not reached |
| JAB-22-24 | SPT | 2022 | 254212 | 884700 | 134.74 | NAVD 88 | 3 |   | split spoon, contact from driller + recovery | compacted red sandy CLAY fill, 98 blows/ft, native not reached |
| JDB-22-01 | SPT | 2022 | 254180 | 884300 | 137.51 | NAVD 88 |   | 9.5 | split spoon, contact from driller + recovery | compacted red sandy clay FILL to contact; stiff mottled CLAY below |
| JDB-22-02 | SPT | 2022 | 254181 | 885360 | 137.69 | NAVD 88 |   | 23 | split spoon, contact from driller + recovery | compacted red sandy clay FILL to contact; stiff mottled CLAY below |
| JDB-22-03 | SPT | 2022 | 254800 | 885776 | 137.71 | NAVD 88 |   | 27.5 | split spoon, contact from driller + recovery | compacted red sandy clay FILL to contact; stiff mottled CLAY below |
| JDB-22-04 | SPT | 2022 | 255771 | 885610 | 137.35 | NAVD 88 |   | 19 | split spoon, contact from driller + recovery | compacted red sandy clay FILL to contact; stiff mottled CLAY below |
| JDB-22-05 | SPT | 2022 | 255839 | 884700 | 137.24 | NAVD 88 |   | 15 | split spoon, contact from driller + recovery | compacted red sandy clay FILL to contact; stiff mottled CLAY below |
| JDB-22-06 | SPT | 2022 | 255200 | 883537 | 137.45 | NAVD 88 |   | 13 | split spoon, contact from driller + recovery | compacted red sandy clay FILL to contact; stiff mottled CLAY below |
| JMW-22-01 | SPT | 2022 | 255800 | 883330 | 132.34 | NAVD 88 |   |   | split spoon, contact from driller + recovery | no ash; topsoil 0.6 ft, then red sandy CLAY |
| JMW-22-02 | SPT | 2022 | 253830 | 884200 | 131.21 | NAVD 88 |   |   | split spoon, contact from driller + recovery | no ash; topsoil 0.6 ft, then red sandy CLAY |
| JMW-22-03 | SPT | 2022 | 256150 | 885099 | 122.3 | NAVD 88 |   |   | split spoon, contact from driller + recovery | no ash; topsoil 0.6 ft, then red sandy CLAY |
| CPT-24-01 | CPT | 2024 | 254825 | 884060 | 135.63 | NAVD 88 | 20.1 |   | cone trace | (no sample) tip resistance and sleeve friction rise at contact |
| CPT-24-02 | CPT | 2024 | 254810 | 884600 | 135.42 | NAVD 88 | 20.6 |   | cone trace | (no sample) tip resistance and sleeve friction rise at contact |
| CPT-24-03 | CPT | 2024 | 254475 | 884350 | 135.3 | NAVD 88 | 20.5 |   | cone trace | (no sample) tip resistance and sleeve friction rise at contact |
| CPT-24-04 | CPT | 2024 | 254981 | 884760 | 134.32 | NAVD 88 | 21.3 |   | cone trace | (no sample) tip resistance and sleeve friction rise at contact |
| CPT-24-05 | CPT | 2024 | 255620 | 884110 | 135.05 | NAVD 88 | 7.2 |   | cone trace | (no sample) tip resistance and sleeve friction rise at contact |
| CPT-24-06 | CPT | 2024 | 254400 | 885090 | 134.28 | NAVD 88 | 16.8 |   | cone trace | (no sample) tip resistance and sleeve friction rise at contact |
| CPT-24-07 | CPT | 2024 | 255730 | 885110 | 134.19 | NAVD 88 | 13.7 |   | cone trace | (no sample) tip resistance and sleeve friction rise at contact |
| CPT-24-08 | CPT | 2024 | 254900 | 885449 | 133.64 | NAVD 88 | 20.4 |   | cone trace | (no sample) tip resistance and sleeve friction rise at contact |
| CPT-24-09 | CPT | 2024 | 255160 | 885250 | 134.18 | NAVD 88 | 21 |   | cone trace | (no sample) tip resistance and sleeve friction rise at contact |

## Judson\_check\_points\_Nov2025.csv

[Open the file](inputs/Judson_check_points_Nov2025.csv) · CSV table, 5 KB

| PNT | N | E | ELEV | CODE | DESC | METHOD | DATE |
|---|---|---|---|---|---|---|---|
| 5001 | 253929.46 | 883454.81 | 134.15 | NG | cedar chapel cemetery, natural grnd | RTK | 11/04/2025 |
| 5002 | 256484.11 | 883874.04 | 132.53 | NG | pasture, natural grnd | RTK | 11/04/2025 |
| 5003 | 254057.76 | 884744.09 | 119.10 | DT | perimeter ditch flowline | RTK | 11/04/2025 |
| 5004 | 255976.59 | 884863.73 | 123.04 | NG | old field, natural grnd | RTK | 11/04/2025 |
| 5005 | 256134.57 | 885213.31 | 122.88 | FG | scale house apron, conc | RTK | 11/04/2025 |
| 5006 | 256243.06 | 883063.14 | 132.92 | NG | planted pine, natural grnd | TS | 11/04/2025 |
| 5007 | 253851.12 | 883365.37 | 134.09 | NG | cedar chapel cemetery, natural grnd | RTK | 11/04/2025 |
| 5008 | 253568.19 | 885706.94 | 111.25 | NG | cutover, stumps in place, natural grnd | RTK | 11/04/2025 |
| 5009 | 256299.22 | 885097.30 | 121.98 | NG | pasture, natural grnd | RTK | 11/04/2025 |
| 5010 | 254034.85 | 885307.72 | 116.40 | NG | cutover, stumps in place, natural grnd | RTK | 11/04/2025 |
| 5011 | 253687.81 | 885801.95 | 109.94 | NG | cutover, stumps in place, natural grnd | RTK | 11/04/2025 |
| 5012 | 256057.35 | 883975.90 | 134.53 | FG | laydown yard, crushed stone | RTK | 11/04/2025 |
| 5013 | 255104.66 | 883327.98 | 135.01 | FG | CL haul road | RTK | 11/04/2025 |
| 5014 | 254228.15 | 883028.88 | 134.61 | NG | pasture, natural grnd | RTK | 11/04/2025 |
| 5015 | 255059.85 | 883152.99 | 135.70 | RD | CL Co Rd 22, asphalt, paved 1986 | RTK | 11/04/2025 |
| 5016 | 253957.47 | 884720.87 | 122.95 | NG | pasture, natural grnd | RTK | 11/04/2025 |
| 5017 | 256391.30 | 884087.02 | 130.18 | NG | planted pine, approx 25 yr, natural grnd | TS | 11/05/2025 |
| 5018 | 256484.43 | 883082.92 | 135.76 | NG | field edge, natural grnd | RTK | 11/05/2025 |
| 5019 | 253713.73 | 883772.38 | 133.78 | NG | field edge, natural grnd | RTK | 11/05/2025 |
| 5020 | 254985.47 | 883381.03 | 134.96 | NG | hay field, natural grnd | RTK | 11/05/2025 |
| 5021 | 256068.06 | 883053.98 | 131.73 | NG | planted pine, approx 25 yr, natural grnd | TS | 11/05/2025 |
| 5022 | 256000.17 | 883154.16 | 132.76 | RD | CL Co Rd 22, asphalt, paved 1986 | RTK | 11/05/2025 |
| 5023 | 254093.75 | 885599.28 | 113.70 | NG | hardwood bottom, natural grnd | TS | 11/05/2025 |
| 5024 | 256210.54 | 884665.19 | 126.11 | NG | hay field, natural grnd | RTK | 11/05/2025 |
| 5025 | 254179.50 | 883479.15 | 134.72 | NG | old field, natural grnd | RTK | 11/05/2025 |
| 5026 | 253673.94 | 885617.46 | 112.77 | NG | open, cut over 2019, natural grnd | RTK | 11/05/2025 |
| 5027 | 256210.42 | 884942.74 | 123.21 | NG | old field, natural grnd | RTK | 11/05/2025 |
| 5028 | 253915.51 | 883744.01 | 132.86 | NG | hay field, natural grnd | RTK | 11/05/2025 |
| 5029 | 256462.91 | 884914.42 | 123.87 | NG | hay field, natural grnd | RTK | 11/05/2025 |
| 5030 | 253565.79 | 884085.68 | 132.88 | NG | old field, natural grnd | RTK | 11/05/2025 |
| 5031 | 256081.66 | 884304.14 | 129.69 | FG | CL haul road | RTK | 11/05/2025 |
| 5032 | 254804.31 | 886209.51 | 110.34 | NG | hardwood bottom, natural grnd | TS | 11/05/2025 |
| 5033 | 256332.52 | 884889.66 | 123.78 | NG | planted pine, natural grnd | TS | 11/06/2025 |
| 5034 | 256262.79 | 885671.99 | 114.83 | NG | swamp edge, natural grnd, firm | TS | 11/06/2025 |
| 5035 | 254403.84 | 886190.19 | 110.73 | NG | mixed pine/hardwood, natural grnd | TS | 11/06/2025 |
| 5036 | 253839.14 | 885436.62 | 116.55 | NG | swamp edge, natural grnd, firm | TS | 11/06/2025 |
| 5037 | 255429.50 | 886539.41 | 118.88 | NG | bottom pasture E of creek, sandy | RTK | 11/06/2025 |
| 5038 | 256104.36 | 884106.48 | 129.95 | NG | hay field, natural grnd | RTK | 11/06/2025 |
| 5039 | 253759.84 | 883156.50 | 133.95 | RD | CL Co Rd 22, asphalt, paved 1986 | RTK | 11/06/2025 |
| 5040 | 255557.61 | 886414.66 | 119.17 | NG | bottom pasture E of creek | RTK | 11/06/2025 |
| 5041 | 254573.45 | 883404.82 | 139.53 | FG | substation pad, gravel | RTK | 11/06/2025 |
| 5042 | 254748.24 | 883417.10 | 139.43 | FG | substation pad, toe of gravel | RTK | 11/06/2025 |
| 5043 | 256084.61 | 883753.78 | 131.67 | NG | field edge, natural grnd | RTK | 11/06/2025 |
| 5044 | 256000.82 | 883704.57 | 134.00 | FG | laydown yard, crushed stone | RTK | 11/06/2025 |
| 5045 | 256219.10 | 884808.50 | 124.13 | NG | pasture, natural grnd | RTK | 11/06/2025 |
| 5046 | 256184.12 | 885410.74 | 116.68 | NG | swamp edge, natural grnd, firm | TS | 11/06/2025 |
| 5047 | 253857.59 | 885833.55 | 109.63 | NG | hardwood bottom, natural grnd | TS | 11/06/2025 |
| 5048 | 256174.01 | 884456.16 | 126.82 | NG | planted pine, approx 25 yr, natural grnd | TS | 11/06/2025 |
| 5049 | 253583.55 | 885492.58 | 115.52 | NG | hardwood bottom, natural grnd | TS | 11/12/2025 |
| 5050 | 256403.19 | 884453.50 | 127.19 | NG | pasture, natural grnd | RTK | 11/12/2025 |
| 5051 | 256048.37 | 885657.05 | 114.87 | NG | hardwood bottom, natural grnd | TS | 11/12/2025 |
| 5052 | 253597.99 | 885156.01 | 119.17 | NG | hay field, natural grnd | RTK | 11/12/2025 |
| 5053 | 253958.59 | 885479.06 | 115.50 | NG | open, cut over 2019, natural grnd | RTK | 11/12/2025 |
| 5054 | 256345.38 | 884756.72 | 125.35 | NG | planted pine, approx 25 yr, natural grnd | TS | 11/12/2025 |
| 5055 | 254052.65 | 884255.93 | 125.93 | DT | perimeter ditch flowline | RTK | 11/12/2025 |
| 5056 | 255452.33 | 886199.72 | 118.50 | NG | swamp edge, natural grnd, firm | TS | 11/12/2025 |
| 5057 | 254083.46 | 886177.37 | 108.59 | NG | cutover, stumps in place, natural grnd | RTK | 11/12/2025 |
| 5058 | 253614.88 | 883918.27 | 133.83 | NG | pasture, natural grnd | RTK | 11/12/2025 |
| 5059 | 256345.73 | 883759.20 | 132.96 | NG | pasture, natural grnd | RTK | 11/12/2025 |

… (4 more rows in the original file)

## Judson\_control\_and\_records.xlsx

[Open the file](inputs/Judson_control_and_records.xlsx) · Excel workbook, 11 KB

**Sheet: Grid ticks**

| JUD-71 grid ticks as measured on the 400 dpi scans |   |   |   |   |
|---|---|---|---|---|
| Scan X/Y in inches from lower left of scan, same frame as the digitized DXF files. Grid values as lettered on the sheets. Measured I. Espinoza 12/09/2025. |   |   |   |   |
| Sheet | Grid E (lettered) | Grid N (lettered) | Scan X (in) | Scan Y (in) |
| 3 | 727000 | 255000 | 3 | 3.025 |
| 3 | 727500 | 255000 | 5.497 | 3.023 |
| 3 | 728000 | 255000 | 8.004 | 3.017 |
| 3 | 728500 | 255000 | 10.503 | 3.016 |
| 3 | 729000 | 255000 | 13 | 3.006 |
| 3 | 729500 | 255000 | 15.507 | 2.994 |
| 3 | 730000 | 255000 | 18.003 | 2.997 |
| 3 | 727000 | 255500 | 3 | 5.526 |
| 3 | 727500 | 255500 | 5.502 | 5.525 |
| 3 | 728000 | 255500 | 8.011 | 5.523 |
| 3 | 728500 | 255500 | 10.505 | 5.517 |
| 3 | 729000 | 255500 | 13.008 | 5.506 |
| 3 | 729500 | 255500 | 15.514 | 5.499 |
| 3 | 730000 | 255500 | 18.01 | 5.497 |
| 3 | 727000 | 256000 | 3.004 | 8.022 |
| 3 | 727500 | 256000 | 5.513 | 8.023 |
| 3 | 728000 | 256000 | 8.012 | 8.013 |
| 3 | 728500 | 256000 | 10.514 | 8.007 |
| 3 | 729000 | 256000 | 13.017 | 8.005 |
| 3 | 729500 | 256000 | 15.515 | 8.005 |
| 3 | 730000 | 256000 | 18.014 | 8.001 |
| 4 | 727000 | 253500 | 2.94 | 3.595 |
| 4 | 727500 | 253500 | 5.464 | 3.616 |
| 4 | 728000 | 253500 | 7.989 | 3.629 |
| 4 | 728500 | 253500 | 10.52 | 3.639 |
| 4 | 729000 | 253500 | 13.031 | 3.661 |
| 4 | 729500 | 253500 | 15.561 | 3.679 |
| 4 | 730000 | 253500 | 18.084 | 3.689 |
| 4 | 727000 | 254000 | 2.931 | 6.097 |
| 4 | 727500 | 254000 | 5.456 | 6.118 |
| 4 | 728000 | 254000 | 7.971 | 6.128 |
| 4 | 728500 | 254000 | 10.497 | 6.146 |
| 4 | 729000 | 254000 | 13.02 | 6.167 |
| 4 | 729500 | 254000 | 15.544 | 6.179 |
| 4 | 730000 | 254000 | 18.065 | 6.197 |
| 4 | 727000 | 254500 | 2.917 | 8.613 |
| 4 | 727500 | 254500 | 5.435 | 8.622 |
| 4 | 728000 | 254500 | 7.953 | 8.638 |
| 4 | 728500 | 254500 | 10.481 | 8.651 |
| 4 | 729000 | 254500 | 12.998 | 8.666 |
| 4 | 729500 | 254500 | 15.518 | 8.683 |
| 4 | 730000 | 254500 | 18.042 | 8.697 |
| 4 | 727000 | 255000 | 2.901 | 11.114 |
| 4 | 727500 | 255000 | 5.421 | 11.128 |
| 4 | 728000 | 255000 | 7.939 | 11.147 |
| 4 | 728500 | 255000 | 10.459 | 11.161 |
| 4 | 729000 | 255000 | 12.985 | 11.173 |
| 4 | 729500 | 255000 | 15.506 | 11.186 |
| 4 | 730000 | 255000 | 18.032 | 11.208 |

**Sheet: Horizontal control**

| Monuments recovered by B. Webb crew, 10/28 - 11/04/2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| Old values: 1970 control survey book 22, Alabama State Plane East, NAD 27. New values: static GNSS, OPUS Projects, NAD 83(2011) epoch 2010.00, Alabama East. All U.S. survey feet. |   |   |   |   |   |
| Station | NAD27 E | NAD27 N | NAD83(2011) E | NAD83(2011) N | Remarks |
| JUDSON 2 | 726403 | 256015 | 882580 | 256110 | Bronze disk in conc. post, 1970, used as panel point for 1971 mapping |
| CEDAR CH | 727233 | 253800 | 883410 | 253895 | Bronze disk, cemetery, 1970 panel point |
| TRI 14 | 728803 | 252766 | 884980 | 252860 | Rod &amp; cap, 1970 panel point, recovered 2 in. below grade |
| RIVER 3 | 730713 | 255345 | 886890 | 255440 | Conc. post, disk stamped 1970, panel point |
| CR22 AZ | 726963 | 257556 | 883140 | 257650 | Bronze disk, azimuth mark |

**Sheet: Vertical control**

| Bench marks with both old and new elevations |   |   |   |
|---|---|---|---|
| Old values from 1970 level book 9 (1929 general adjustment). New values from digital levels run 11/2025 from two NGS first-order marks, NAVD 88. |   |   |   |
| Bench mark | 1929 adj. elev (ft) | NAVD 88 elev (ft) | Remarks |
| BM PLT-1 | 142.618 | 142.202 | Main powerhouse, SE col. base |
| BM PLT-2 | 139.274 | 138.843 | Switchyard control house |
| BM CR22-7 | 136.905 | 136.494 | Culvert headwall, Co. Rd. 22 |
| CEDAR CH | 131.442 | 131.016 | Disk |
| TRI 14 | 127.86 | 127.452 | Rod &amp; cap |

**Sheet: Vault index**

| Survey &amp; Mapping vault index, extract for the three ash basin sites |   |   |   |   |
|---|---|---|---|---|
| Site | Record no. | Description | Condition / medium | Status |
| Judson | JUD-71-1 to -6 | Topographic map, 1 in = 200 ft, 5 ft contours, Kelsh compilation, Feb 1971 photography | Mylar orig. sheets 1-3; diazo prints only for sheets 4-6 | Scanned 12/2025 (sheets 3 and 4 cover the basin) |
| Judson | Film can 71-118 | 9x9 aerial film, 1 in = 1000 ft, 2/11/1971, six frames over basin | Second-generation diapositives | Loaned to Gulf Plains Geomatics 9/2025 |
| Judson | J-73-C-100 series | Ash basin construction drawings, 1973 | Linen / diazo | C-104 scanned |
| Barlow | BAR-68-1 to -4 | Topographic map, 1 in = 200 ft, 5 ft contours, Kelsh compilation, Jan 1968 photography | Mylar originals, all four sheets | Not scanned |
| Barlow | Film can 68-041 | 9x9 paper contact prints, 1 in = 1000 ft, 1/1968, eleven prints | Prints trimmed to image, fiducials gone. Negatives not located | No camera certificate in file |
| Barlow | Borings | 14 borings through ash, 2021 | Logs on file | None in the west half of the basin |
| Tennille Cells 2-3 | Film can 77-206 | 9x9 original negatives, 1 in = 500 ft, 3/1977, nine frames | Original negatives, eight fiducials visible | USGS camera calibration report dated 11/1976 in can |
| Tennille Cells 2-3 | (none) | No compiled site topography found. USGS 7.5-min quad only, 10 ft contours | - | Cells built 1979 |
| Tennille Cells 2-3 | Borings | 31 borings through ash, 2020 and 2023 | Logs on file | Grid pattern over both cells |

**Sheet: 2025 surface notes**

| Judson\_top\_of\_ash\_Oct2025\_25ft.csv |   |
|---|---|
| Item | Note |
| Source L | UAS lidar, 10/14/2025, ground class, gridded at 25 ft. 41 hard-surface and bare-ash check shots: mean -0.02 ft, RMSE 0.11 ft |
| Source B | Single-beam hydrographic survey of the pond, 10/16/2025. Crossline RMSE 0.21 ft |
| Datum | NAD 83(2011) Alabama East, NAVD 88 (GEOID18), U.S. survey feet |
| Extent | Nodes inside the inner edge of dike crest |
| Limits | Judson\_2025\_limits.dxf: edge of ash at the surface, dike crest edges, pond, all located 10/2025 |

## Judson\_top\_of\_ash\_Oct2025\_25ft.csv

[Open the file](inputs/Judson_top_of_ash_Oct2025_25ft.csv) · CSV table, 129 KB

| E | N | Z | SRC |
|---|---|---|---|
| 884150 | 254200 | 137.61 | L |
| 884175 | 254200 | 136.95 | L |
| 884200 | 254200 | 136.22 | L |
| 884225 | 254200 | 135.64 | L |
| 884250 | 254200 | 135.09 | L |
| 884275 | 254200 | 135.12 | L |
| 884300 | 254200 | 135.05 | L |
| 884325 | 254200 | 135.14 | L |
| 884350 | 254200 | 134.96 | L |
| 884375 | 254200 | 134.88 | L |
| 884400 | 254200 | 134.90 | L |
| 884425 | 254200 | 134.81 | L |
| 884450 | 254200 | 134.88 | L |
| 884475 | 254200 | 134.98 | L |
| 884500 | 254200 | 135.14 | L |
| 884525 | 254200 | 135.39 | L |
| 884550 | 254200 | 135.53 | L |
| 884575 | 254200 | 135.73 | L |
| 884600 | 254200 | 135.96 | L |
| 884625 | 254200 | 136.25 | L |
| 884650 | 254200 | 136.38 | L |
| 884675 | 254200 | 136.59 | L |
| 884700 | 254200 | 136.84 | L |
| 884725 | 254200 | 136.96 | L |
| 884750 | 254200 | 137.22 | L |
| 884775 | 254200 | 137.41 | L |
| 884800 | 254200 | 137.56 | L |
| 884825 | 254200 | 137.33 | L |
| 884850 | 254200 | 137.28 | L |
| 884875 | 254200 | 136.99 | L |
| 884900 | 254200 | 136.85 | L |
| 884925 | 254200 | 136.67 | L |
| 884950 | 254200 | 136.51 | L |
| 884975 | 254200 | 136.29 | L |
| 885000 | 254200 | 136.08 | L |
| 885025 | 254200 | 136.00 | L |
| 885050 | 254200 | 135.73 | L |
| 885075 | 254200 | 135.54 | L |
| 885100 | 254200 | 135.35 | L |
| 885125 | 254200 | 135.25 | L |
| 885150 | 254200 | 135.04 | L |
| 885175 | 254200 | 134.80 | L |
| 885200 | 254200 | 134.66 | L |
| 885225 | 254200 | 134.41 | L |
| 885250 | 254200 | 134.24 | L |
| 885275 | 254200 | 134.13 | L |
| 885300 | 254200 | 133.93 | L |
| 885325 | 254200 | 133.83 | L |
| 885350 | 254200 | 133.65 | L |
| 885375 | 254200 | 135.54 | L |
| 885400 | 254200 | 137.28 | L |
| 883850 | 254225 | 135.76 | L |
| 883875 | 254225 | 135.09 | L |
| 883900 | 254225 | 135.28 | L |
| 883925 | 254225 | 135.23 | L |
| 883950 | 254225 | 135.11 | L |
| 883975 | 254225 | 135.23 | L |
| 884000 | 254225 | 135.29 | L |
| 884025 | 254225 | 135.17 | L |

… (5,444 more rows in the original file)
