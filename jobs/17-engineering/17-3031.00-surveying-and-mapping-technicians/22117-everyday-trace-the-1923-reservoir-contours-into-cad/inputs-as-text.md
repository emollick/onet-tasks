# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PVWC\_19-144\_bound\_recovery.pdf

[Open the file](inputs/PVWC_19-144_bound_recovery.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
PVWC Field Survey – Job 19-144 – Tamarack Hollow stone bound recovery
Page 1
PEQUONNOCK VALLEY WATER COMPANY
Field Survey, Bridgeport, Connecticut
Stone Bound Recovery – Tamarack Hollow Reservoir, Easton
Job
19-144
Field dates
June 11–13, 2019
Party chief
J. Fontenot
Report date
June 20, 2019
Record sheet
TH-7 (1923–24), Vault 0417-G
Field book
FB 612, pp. 14–27
1. Purpose
Recover the stone bounds set in 1923 on the taking line shown on Sheet TH-7 and put them on the State Plane grid
and NAVD88, so that record mapping can be used with current work. This is a recovery for mapping control. It is not a
boundary survey.
2. Datum and method
Horizontal: Connecticut State Plane (Zone 0600), NAD 83(2011), epoch 2010.00. Vertical: NAVD 88, GEOID12B.
Units: U.S. survey feet. Network RTK (ACORN), two 180-epoch occupations per bound at least three hours apart.
Repeat occupations agreed within 0.06 ft horizontal and 0.09 ft vertical. Combined grid/ground factor at the site is
0.999983.
3. Bounds recovered and located
Bound
Northing
Easting
NAVD 88
top of bound
Company Datum
top, Sheet TH-7
Difference
Condition
M-41
663994.48
848964.96
321.60
326.04
−4.44
Good, 0.4 ft above ground
M-42
664496.96
849699.87
308.23
312.64
−4.41
Good
M-44
664842.01
850253.45
329.41
333.78
−4.37
Good, chipped NE corner
M-45
664589.63
850393.84
314.95
319.37
−4.42
Good, in wall line
M-47
664915.84
851550.98
327.25
331.68
−4.43
Good, flush
M-49
663996.40
851048.42
319.27
323.66
−4.39
Good
M-51
663473.82
849673.50
330.68
335.16
−4.48
Good, 0.5 ft above ground
M-52
663311.22
849140.46
325.20
329.62
−4.42
Good, moss covered
Coordinates are the mean of both occupations, at the drill hole in the top of each bound. The same values are in
TH_bounds_2019.csv.
4. Vertical shift
Mean of the eight differences is −4.42 ft. Adopted for Tamarack Hollow record sheets:
NAVD 88 elevation = Company Datum elevation − 4.42 ft
5. Bounds not located
Bound
Status
Remarks
M-43
Not found
Probed 15 ft radius at the record tie. Ground disturbed by old logging road. No evidence of stone.
M-46
Destroyed
In the cut of the relocated town road. Field book note of 1987 says stone removed by contractor.
M-48
Disturbed
Stone found lying on its side about 6 ft from the wall. Not located, do not use for control.
M-50
Not visited
Access blocked by blowdown on all three days.
The four bounds above have 1924 Company grid positions on Sheet TH-7 only.

--- page 2 of 2 ---
PVWC Field Survey – Job 19-144 – Tamarack Hollow stone bound recovery
Page 2
6. Notes for users of Sheet TH-7
Company grid north and State Plane grid north are not the same. The sheet is ink on linen and has been folded;
check the scan against the grid ticks as well as the bounds before relying on it.
Prepared by: Joseph Fontenot, Party Chief
Reviewed by: Carol Valdez, L.S., Field Survey
```

## PVWC\_TH-7\_1923\_scan.jpg

[Open the file](inputs/PVWC_TH-7_1923_scan.jpg) · picture, 1.6 MB

Picture, 6600 x 4200 pixels (1,618 KB).

## TH\_bounds\_2019.csv

[Open the file](inputs/TH_bounds_2019.csv) · CSV table, 1 KB

| Point | Northing | Easting | Elev\_NAVD88 | Desc |
|---|---|---|---|---|
| M-41 | 663994.48 | 848964.96 | 321.60 | SB FND |
| M-42 | 664496.96 | 849699.87 | 308.23 | SB FND |
| M-44 | 664842.01 | 850253.45 | 329.41 | SB FND |
| M-45 | 664589.63 | 850393.84 | 314.95 | SB FND |
| M-47 | 664915.84 | 851550.98 | 327.25 | SB FND |
| M-49 | 663996.40 | 851048.42 | 319.27 | SB FND |
| M-51 | 663473.82 | 849673.50 | 330.68 | SB FND |
| M-52 | 663311.22 | 849140.46 | 325.20 | SB FND |

## TRE\_26-118\_CAD\_requirements.docx

[Open the file](inputs/TRE_26-118_CAD_requirements.docx) · Word document, 39 KB

#### CAD requirements: record topography from Sheet TH-7

Project TRE 26-118, Tamarack Hollow Dam Spillway and Sediment Study, Easton, CT  
Owner: Pequonnock Valley Water Company

##### 1. Drawing setup

- DXF, AutoCAD 2013 format or later. Units U.S. survey feet. Model space at full size in Connecticut State Plane coordinates, NAD 83(2011). Do not move or rotate to a local origin.

- Vertical datum NAVD 88. Contours, flow line and spot elevations carry their NAVD 88 value as the Z of the object. Everything else is at Z = 0.

- Printed elevation labels keep the Company Datum figure from the sheet, so a contour labeled 300 sits at Z = 295.58.

##### 2. Tracing

- Trace every contour on the sheet, out to where it ends. Do not interpolate extra contours or extend any past the survey limit.

- One continuous 2D polyline per contour. Carry it through label gaps and under buildings, roads, lettering and fold marks. No splines. Close the ones that close.

- Traced lines stay within 1/40 inch of the inked line at sheet scale (2.5 ft on the ground). Vertices about every 5 to 25 ft, closer at tight bends.

- Contours do not cross or touch.

##### 3. Layers

| **Layer**    | **Color** | **Linetype** | **Contents**                                                                   |
|--------------|-----------|--------------|--------------------------------------------------------------------------------|
| V-TOPO-MAJR  | 34        | Continuous   | Heavy contours (every 25 ft on the sheet)                                      |
| V-TOPO-MINR  | 32        | Continuous   | Other contours                                                                 |
| V-TOPO-DEPR  | 32        | Continuous   | Hachure ticks on depression contours. The contour itself stays on MAJR or MINR |
| V-TOPO-FLOW  | 5         | DASHDOT      | Reservoir flow line                                                            |
| V-TOPO-SPOT  | 7         | Continuous   | Spot elevations, one POINT each                                                |
| V-TOPO-TEXT  | 34        | Continuous   | Contour, flow line and spot elevation labels                                   |
| V-WATR-CNTR  | 150       | Continuous   | Brook and branch, centerline                                                   |
| V-WETL-LIMT  | 140       | DASHED       | Limit of swamp, closed                                                         |
| V-ROAD-EDGE  | 8         | Continuous   | Both edges of road, and bridge                                                 |
| V-ROAD-PATH  | 8         | DASHED       | Cart path                                                                      |
| V-SITE-WALL  | 252       | Continuous   | Stone walls, single line                                                       |
| V-BLDG-OTLN  | 7         | Continuous   | Building outlines, closed                                                      |
| V-DAMS-CNTR  | 1         | CENTER       | Centerline of proposed dam                                                     |
| V-PROP-TAKE  | 6         | PHANTOM      | Taking line, closed, vertex at each bound                                      |
| V-CTRL-RECV  | 3         | Continuous   | Stone bounds located in 2019, with number                                      |
| V-CTRL-RECD  | 2         | Continuous   | Stone bounds known from the sheet only, with number                            |
| V-ANNO-TEXT  | 7         | Continuous   | Names of brook, branch, road, swamp, buildings                                 |
| V-ANNO-SHEET | 7         | Continuous   | Border, title block, legend, notes, grid ticks                                 |

Leave off the tract owners’ names, the bearings and distances, the Company grid ticks and the tables and notes on the old sheet.

##### 4. Sheet

- One paper space layout, 36 x 24 in. landscape, map at 1 in. = 100 ft. The PDF is a plot of that layout at full size.

- State Plane grid ticks every 500 ft with coordinate labels, north arrow for State Plane grid north, graphic scale, legend.

- Title: PRE-IMPOUNDMENT TOPOGRAPHY, TAMARACK HOLLOW RESERVOIR, EASTON, CONNECTICUT. Drawing no. 26-118-HT1. Prepared by PVWC Mapping and Land Records for Talcott Reeve Engineers. Date, drawn by, checked by (leave blank for your checker).

- Source and datum note on the face of the sheet: what it was traced from, survey date, horizontal and vertical datums, the shift applied, and that it is compiled from record and not from a new field survey.
