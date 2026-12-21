# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2417\_Setup\_Sheet.xlsx

[Open the file](inputs/2417_Setup_Sheet.xlsx) · Excel workbook, 8 KB

**Sheet: Setup**

| GILA BASIN PUMP &amp; MACHINE, INC. |   |
|---|---|
| SETUP SHEET - 2417 ADAPTER PLATE, MOTOR |   |
| Drawing | 2417 Rev C |
| Machine | Haas VF-2SS, 12,000 rpm, 20-pocket changer (Mach. 04) |
| Prepared | J. Peterson 09/11/2026 |
| Job / qty | WO 26-1188, 24 pcs |
| OP 10 - PROGRAM O02417 - SIDE A UP |   |
| Stock | 6061-T651 plate, saw cut, 1.50 x 6.25 x 8.25 |
| Workholding | 6 in. vise, hard step jaws, part gripped across the 6.25 width, .350 deep on parallels. No clamps above the jaws. |
| X0 Y0 | G54 - center of stock, indicated both ways (becomes C/L of bore) |
| Z0 | Finished top of pilot. Stock top at Z+.030. Top of jaws at Z-1.120. |
| Tools used | T1 thru T12 |
| Leaves | Part profiled to Z-1.030 with .470 of excess stock on the bottom, removed in Op 20 |
| OP 20 - PROGRAM O02418 - SIDE B UP |   |
| Workholding | Aluminum soft jaws on the finished 6.000 width. Flange face (Side A) sits on jaw step, pilot hangs clear between jaws. |
| Orientation | Part turned end for end about the Y axis from Op 10. The edge at Y- in Op 10 is still at Y- in Op 20. |
| X0 Y0 | G54 - C/L of 2.0000 bore, indicated; 8.000 edges square to X |
| Z0 | Finished Side B, 1.000 above top of pilot (.750 above jaw step). Stock top at Z+.470. Top of soft jaws at Z-.400. |
| Tools used | T1, T2, T3, T13, T5 |
| CONTROL SETTINGS ON THIS MACHINE |   |
| Setting 9 | Dimensioning: INCH |
| Setting 15 | H &amp; T code agreement: OFF |
| Setting 40 | Tool offset measure: DIAMETER |
| Setting 58 | Cutter compensation: FANUC |
| Setting 162 | Default to float: OFF (a value with no decimal point is read in .0001 in.) |

**Sheet: Tools and Offsets**

| GILA BASIN PUMP &amp; MACHINE, INC. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| TOOL LIST AND OFFSETS AS SET 10/15/2026 (R. RICHARDS) |   |   |   |   |   |   |   |
| Note |   | H = length from gauge line, preset and checked at the machine. D = cutter diameter. All wear offsets are zero. |   |   |   |   |   |
| Tool | Description | Used in | H no. | H length | D no. | D value (dia) | Remarks |
| 1 | 3.00 face mill, 45 deg, 5 insert | Op 10, 20 | 1 | 4.3125 |   |   |   |
| 2 | 5/8 3-flute carbide end mill, 1.25 LOC | Op 10, 20 | 2 | 5.118 | 2 | 0.625 | Rougher |
| 3 | 1/2 3-flute carbide end mill, 1.25 LOC | Op 10, 20 | 3 | 5.0465 | 3 | 0.5 | Finisher |
| 4 | Boring head, carbide bar | Op 10 | 4 | 6.231 |   |   | Set to bore 2.0005 |
| 5 | 1/2 x 90 deg carbide spot drill | Op 10, 20 | 5 | 5.442 |   |   |   |
| 6 | 5/16 (.3125) carbide drill | Op 10 | 6 | 6.3875 |   |   | Tap drill, 3/8-16 |
| 7 | 3/8-16 UNC spiral flute tap, H3 | Op 10 | 7 | 5.924 |   |   | Rigid tap. Spare in drawer, replaced 10/15 |
| 8 | No. 7 (.2010) carbide drill | Op 10 | 8 | 5.7715 |   |   | Tap drill, 1/4-20 |
| 9 | 1/4-20 UNC spiral flute tap, H3 | Op 10 | 9 | 5.398 |   |   | Rigid tap |
| 10 | 13/32 (.4062) drill, 135 deg | Op 10 | 10 | 6.8255 |   |   | Corner holes |
| 11 | 15/64 (.2344) drill | Op 10 | 11 | 5.735 |   |   | Dowel holes |
| 12 | .2500 chucking reamer, carbide | Op 10 | 12 | 6.1125 |   |   | Reams .2501-.2503 |
| 13 | 5/8 (.6250) counterbore, flat bottom | Op 20 | 13 | 5.276 |   |   |   |

## DWG\_2417\_RevC.pdf

[Open the file](inputs/DWG_2417_RevC.pdf) · PDF, 17 KB

```
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
8.000
1
6.750
6.500
6.000 ±.001
16
6.000
2
4.750
2.250
VIEW A  (SIDE A)
14
11
4X R.500
3
6X 3/8-16 UNC-2B THRU
EQ SP ON Ø5.000 B.C.
8
9
Ø3.998 +.000/-.002
PILOT
5
2X Ø.2500 +.0005/-.0000
REAM THRU
15
4X 1/4-20 UNC-2B, .50 DEEP
(DRILL .65 MAX DEEP)
10
4X Ø.406 +.006/-.002 THRU
12
30°
A
A
VIEW B  (SIDE B, PART TURNED ABOUT VERTICAL C/L)
1.000 ±.010
21
.500 DRAIN SLOT, .250 DEEP
19
20
Ø2.750 +.005/-.000 SEAL C'BORE
.375 ±.005 DEEP
17
18
4X C'BORE Ø.625, .380 ±.010 DEEP
FOR 3/8 SHCS, THIS SIDE
13
1.000
4
.250 ±.003
6
Ø2.0000 +.0015/-.0000 THRU
7
SECTION A-A
(SCALE ENLARGED; SLOT, TAPPED AND CORNER HOLES OMITTED)
SIDE A
SIDE B
NOTES:
1. MATERIAL: 6061-T651 ALUMINUM PLATE PER AMS-QQ-A-250/11.
2. X0 Y0 ORIGIN IS C/L OF Ø2.0000 BORE. PLATE IS SYMMETRICAL ABOUT BOTH C/L EXCEPT DRAIN SLOT.
3. 3/8-16, 1/4-20 AND CORNER HOLE LOCATIONS ±.005 IN X AND Y FROM ORIGIN.
4. CHAMFER TAPPED AND DOWEL HOLES 90°, .010-.030 BEYOND MAJOR DIA. BREAK ALL EDGES .015 MAX.
5. MACHINED SURFACES 63 Ra OR BETTER; BORE, PILOT AND SEAL C'BORE 32 Ra.
6. NUMBERED BALLOONS ARE INSPECTION CHARACTERISTICS.
UNLESS OTHERWISE SPECIFIED: DIMENSIONS IN INCHES
.XXX ±.010   .XXXX ±.0010
ANGLES ±0.5°
THIRD ANGLE PROJECTION   DO NOT SCALE
GILA BASIN PUMP & MACHINE, INC.
PHOENIX, ARIZONA
TITLE
ADAPTER PLATE, MOTOR - BOOSTER SKID
DRAWN   N. HOFFMAN      02/18/26
CHECKED   T. McCOY      02/20/26
SCALE  NONE       SHEET  1 OF 1
DWG NO.
2417
SIZE
B
REV
C
REV C  09/04/26  N. HOFFMAN
ADDED DRAIN SLOT; C'BORE WAS 2.625
```

## FAI-26-0319\_2417\_piece1.xlsx

[Open the file](inputs/FAI-26-0319_2417_piece1.xlsx) · Excel workbook, 8 KB

**Sheet: FAI**

| GILA BASIN PUMP &amp; MACHINE, INC. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| FIRST ARTICLE INSPECTION REPORT |   |   |   |   |   |   |   |   |
| Report no. |   | FAI-26-0319 |   |   |   |   |   |   |
| Part / rev |   | 2417 Rev C  Adapter Plate, Motor |   |   |   |   |   |   |
| Work order |   | WO 26-1188, piece 1 of 24 |   |   |   |   |   |   |
| Programs |   | O02417 Rev A (stopped at T7); O02418 Rev A (not run) |   |   |   |   |   |   |
| Inspected by |   | L. Howard |   |   |   |   |   |   |
| Date |   | 2026-10-15 |   |   |   |   |   |   |
| Disposition |   | REJECT - piece 1 held for setup use. Not complete. |   |   |   |   |   |   |
| Char. no. | Characteristic | Requirement | Min | Max | Measured | Acc / Rej | Method | Remarks |
| 1 | Overall length | 8.000 ±.010 | 7.99 | 8.01 | 8.001 | ACC | Caliper | Taken at Y+1.0. Finish profile incomplete. |
| 2 | Overall width | 6.000 ±.010 | 5.99 | 6.01 | - | - |   | Y- side not finish cut (alarm) |
| 3 | Corner radius, 4X | R.500 ±.010 | 0.49 | 0.51 | 0.5 | ACC | Radius gage | 2 corners finish cut (Y+ side) only |
| 4 | Overall thickness | 1.000 ±.010 | 0.99 | 1.01 | - | - |   | Not yet machined (Op 20) |
| 5 | Pilot diameter | Ø3.998 +.000/-.002 | 3.996 | 3.998 | 4.0297 | REJ | Micrometer | Rougher marks on full OD. Step approx .02 high at base of pilot. |
| 6 | Pilot height | 0.250 ±.003 | 0.247 | 0.253 | 0.2601 | REJ | Depth mic | 4 places, .2598 to .2603, taken outboard of the step |
| 7 | Bore | Ø2.0000 +.0015/-.0000 | 2 | 2.0015 | 2.0006 | ACC | Bore gage |   |
| 8 | 3/8-16 UNC-2B, 6X | GO / NO-GO |   |   | See remarks | REJ | Thread gage | Holes 1, 2, 3 accept. Hole 4 tap broken. Holes 5, 6 not tapped. |
| 9 | 3/8-16 hole location, 6X | ±.005 in X and Y |   |   | See Hole Locations | REJ | CMM | Hole 4 out of tolerance |
| 10 | 1/4-20 UNC-2B, 4X | GO / NO-GO; .50 deep |   |   | - | - |   | Spotted only |
| 11 | 1/4-20 hole location, 4X | ±.005 in X and Y |   |   | - | - |   | Spotted only |
| 12 | Corner hole diameter, 4X | Ø.406 +.006/-.002 | 0.404 | 0.412 | - | - |   | Spotted only |
| 13 | Corner counterbore, 4X | Ø.625 x .380 ±.010 deep | 0.37 | 0.39 | - | - |   | Not yet machined (Op 20) |
| 14 | Corner hole location, 4X | ±.005 in X and Y |   |   | - | - |   | Spotted only |
| 15 | Dowel hole diameter, 2X | Ø.2500 +.0005/-.0000 | 0.25 | 0.2505 | - | - |   | Spotted only |
| 16 | Dowel hole spacing | 6.000 ±.001 | 5.999 | 6.001 | - | - |   | Spotted only |
| 17 | Seal counterbore diameter | Ø2.750 +.005/-.000 | 2.75 | 2.755 | - | - |   | Not yet machined (Op 20) |
| 18 | Seal counterbore depth | .375 ±.005 | 0.37 | 0.38 | - | - |   | Not yet machined (Op 20) |
| 19 | Drain slot width | .500 ±.010 | 0.49 | 0.51 | - | - |   | Not yet machined (Op 20) |
| 20 | Drain slot depth | .250 ±.010 | 0.24 | 0.26 | - | - |   | Not yet machined (Op 20) |
| 21 | Drain slot location | 1.000 ±.010 | 0.99 | 1.01 | - | - |   | Not yet machined (Op 20) |

**Sheet: Hole Locations**

| GILA BASIN PUMP &amp; MACHINE, INC. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| CHARACTERISTIC 9 - 3/8-16 HOLE LOCATIONS (DRILLED HOLE, CMM) |   |   |   |   |   |   |   |
| Origin |   | C/L of 2.0000 bore; X along the 8.000 dimension; viewed from Side A |   |   |   |   |   |
| Note |   | Holes numbered in program order. Hole 4 measured on the drilled wall below the broken tap start. |   |   |   |   |   |
| Hole | X nominal | Y nominal | X measured | Y measured | X dev. | Y dev. | Acc / Rej |
| 1 | 2.1651 | 1.25 | 2.1654 | 1.2497 | 0.0003 | -0.0003 | ACC |
| 2 | 0 | 2.5 | 0.0003 | 2.5004 | 0.0003 | 0.0004 | ACC |
| 3 | -2.1651 | 1.25 | -2.1648 | 1.2502 | 0.0003 | 0.0002 | ACC |
| 4 | -2.1651 | -1.25 | -2.1655 | -1.2054 | -0.0004 | 0.0446 | REJ |
| 5 | 0 | -2.5 | -0.0002 | -2.4996 | -0.0002 | 0.0004 | ACC |
| 6 | 2.1651 | -1.25 | 2.165 | -1.2503 | -0.0001 | -0.0003 | ACC |

## O2417.NC

[Open the file](inputs/O2417.NC) · machine code (G-code), 7 KB

```
%
O02417 (2417 ADAPTER PLATE OP10 SIDE A)
(PART NO 2417  DWG REV C)
(PROGRAM REV A)
(MACHINE - HAAS VF-2SS)
(CONVERTED FROM FADAL 4020 PROG 2417 - J PETERSON 08/27/26)
(EDITED FOR DWG REV C - J PETERSON 09/11/26)
(MATL 6061-T651 PLATE 1.50 X 6.25 X 8.25)
(X0 Y0 = C/L BORE   Z0 = TOP OF PILOT, FINISHED)
(STOCK TOP IS Z+.030   TOP OF JAWS Z-1.120)
N10 G00 G17 G20 G40 G49 G80 G90 G94

(T1 - 3.00 FACE MILL 45 DEG)
N20 T1 M06
N30 G00 G90 G54 X-6. Y2.1 S4000 M03
N40 G43 H01 Z1. M08
N50 G00 Z.1
N60 G01 Z0. F80.
N70 X6.
N80 G00 Y0.
N90 G01 X-6.
N100 G00 Y-2.1
N110 G01 X6.
N120 G00 Z1. M09
N130 G91 G28 Z0. M05
N140 G90
N150 M01

(T2 - 5/8 3FL CARB END MILL - ROUGH)
N160 T2 M06
N170 G00 G90 G54 X-3.8 Y-3.8 S6000 M03
N180 G43 H02 Z1. M08
(ROUGH FLANGE FLOOR AROUND PILOT, .015 WALL .010 FLOOR)
N190 G00 Z.1
N200 G01 Z-.24 F60.
N210 Y2.8 F90.
N220 X3.8
N230 Y-2.8
N240 X-3.4
N250 Y2.4
N260 X3.4
N270 Y-2.4
N280 X-3.
N290 X-3.5275 Y0.
N300 G02 I3.5275 J0.
N310 G01 X-3.1275
N320 G02 I3.1275 J0.
N330 G01 X-2.7275
N340 G02 I2.7275 J0.
N350 G01 X-2.3275
N360 G02 I2.3275 J0.
N370 G00 Z.5
(ROUGH OUTSIDE PROFILE, LEAVE .015)
N380 X-5. Y0.
N390 G01 Z-.345 F60.
N400 X-4.3275 F90.
N410 Y2.5
N420 G02 X-3.5 Y3.3275 I.8275 J0.
N430 G01 X3.5
N440 G02 X4.3275 Y2.5 I0. J-.8275
N450 G01 Y-2.5
N460 G02 X3.5 Y-3.3275 I-.8275 J0.
N470 G01 X-3.5
N480 G02 X-4.3275 Y-2.5 I0. J.8275
N490 G01 Y.1
N500 X-5.
N510 G00 Y0.
N520 G01 Z-.69 F60.
N530 X-4.3275 F90.
N540 Y2.5
N550 G02 X-3.5 Y3.3275 I.8275 J0.
N560 G01 X3.5
N570 G02 X4.3275 Y2.5 I0. J-.8275
N580 G01 Y-2.5
N590 G02 X3.5 Y-3.3275 I-.8275 J0.
N600 G01 X-3.5
N610 G02 X-4.3275 Y-2.5 I0. J.8275
N620 G01 Y.1
N630 X-5.
N640 G00 Y0.
N650 G01 Z-1.03 F60.
N660 X-4.3275 F90.
N670 Y2.5
N680 G02 X-3.5 Y3.3275 I.8275 J0.
N690 G01 X3.5
N700 G02 X4.3275 Y2.5 I0. J-.8275
N710 G01 Y-2.5
N720 G02 X3.5 Y-3.3275 I-.8275 J0.
N730 G01 X-3.5
N740 G02 X-4.3275 Y-2.5 I0. J.8275
N750 G01 Y.1
N760 X-5.
N770 G00 Y0.
N780 G00 Z.5
(ROUGH BORE TO 1.970)
N790 X.28 Y0.
N800 G01 Z.02 F40.
N810 G03 I-.28 J0. Z-.12 F45.
N820 G03 I-.28 J0. Z-.24
N830 G03 I-.28 J0. Z-.353
N840 I-.28 J0.
N850 G01 X.48
N860 G03 I-.48 J0.
N870 G01 X.6725
N880 G03 I-.6725 J0.
N890 G01 X.28
N900 G03 I-.28 J0. Z-.47
N910 G03 I-.28 J0. Z-.59
N920 G03 I-.28 J0. Z-.706
N930 I-.28 J0.
N940 G01 X.48
N950 G03 I-.48 J0.
N960 G01 X.6725
N970 G03 I-.6725 J0.
N980 G01 X.28
N990 G03 I-.28 J0. Z-.823
N1000 G03 I-.28 J0. Z-.94
N1010 G03 I-.28 J0. Z-1.06
N1020 I-.28 J0.
N1030 G01 X.48
N1040 G03 I-.48 J0.
N1050 G01 X.6725
N1060 G03 I-.6725 J0.
N1070 G01 X.28
N1080 G00 Z1. M09
N1090 G91 G28 Z0. M05
N1100 G90
N1110 M01

(T3 - 1/2 3FL CARB END MILL - FINISH)
N1120 T3 M06
N1130 G00 G90 G54 X-3.85 Y-3.7 S7000 M03
N1140 G43 H03 Z1. M08
(FINISH FLANGE FLOOR)
N1150 G00 Z.1
N1160 G01 Z-.26 F60.
N1170 Y2.85 F70.
N1180 X3.85
N1190 Y-2.85
N1200 X-3.45
N1210 Y2.45
N1220 X3.45
N1230 Y-2.45
N1240 X-3.
N1250 X-3.65 Y0.
N1260 G02 I3.65 J0.
N1270 G01 X-3.25
N1280 G02 I3.25 J0.
N1290 G01 X-2.85
N1300 G02 I2.85 J0.
N1310 G01 X-2.45
N1320 G02 I2.45 J0.
(FINISH PILOT DIA 3.997 MEAN)
N1330 G01 X-3.2 Y-.5
N1340 G41 D02 X-2.4985 F50.
N1350 G03 X-1.9985 Y0. I0. J.5
N1360 G02 I1.9985 J0.
N1370 G03 X-2.4985 Y.5 I-.5 J0.
N1380 G40 G01 X-3.2
N1390 G00 Z.5
(FINISH OUTSIDE PROFILE 8.000 X 6.000)
N1400 X-5. Y-.5
N1410 G01 Z-1.03 F60.
N1420 G41 D03 X-4.5 F50.
N1430 G03 X-4. Y0. I0. J.5
N1440 G01 Y2.5
N1450 G02 X-3.5 Y3. I.5 J0.
N1460 G01 X3.5
N1470 G02 X4. Y2.5 I0. J-.5
N1480 G01 Y-2.5
N1490 G02 X3.5 Y-3. I-.05 J0.
N1500 G01 X-3.5
N1510 G02 X-4. Y-2.5 I0. J.5
N1520 G01 Y0.
N1530 G03 X-4.5 Y.5 I-.5 J0.
N1540 G40 G01 X-5.
N1550 G00 Z1. M09
N1560 G91 G28 Z0. M05
N1570 G90
N1580 M01

(T4 - BORING HEAD 2.0005)
N1590 T4 M06
N1600 G00 G90 G54 X0. Y0. S1200
N1610 G43 H04 Z1. M08
N1620 G00 Z.5
N1630 G98 G85 Z-1.05 R.1 F5.
N1640 G80
N1650 G00 Z1. M09
N1660 G91 G28 Z0. M05
N1670 G90
N1680 M01

(T5 - 1/2 X 90 DEG SPOT DRILL)
N1690 T5 M06
N1700 G00 G90 G54 X2.1651 Y1.25 S4000 M03
N1710 G43 H05 Z1. M08
N1720 G00 Z.5
(3/8-16 HOLES)
N1730 G98 G81 Z-.45 R-.15 F20.
N1740 X0. Y2.5
N1750 X-2.1651 Y1.25
N1760 Y-1.25
N1770 X0. Y-2.5
N1780 X2.1651 Y-1.25
N1790 G80
(1/4-20 HOLES)
N1800 G00 X3.25 Y1.125
N1810 G98 G81 Z-.385 R-.15 F20.
N1820 X-3.25
N1830 Y-1.125
N1840 X3.25
N1850 G80
(CORNER HOLES)
N1860 G00 X3.375 Y2.375
N1870 G98 G81 Z-.46 R-.15 F20.
N1880 X-3.375
N1890 Y-2.375
N1900 X3.375
N1910 G80
(DOWEL HOLES)
N1920 G00 X-3. Y0.
N1930 G98 G81 Z-.38 R-.15 F20.
N1940 X3.
N1950 G80
N1960 G00 Z1. M09
N1970 G91 G28 Z0. M05
N1980 G90
N1990 M01

(T6 - 5/16 DRILL - 3/8-16 TAP DRILL)
N2000 T6 M06
N2010 G00 G90 G54 X2.1651 Y1.25 S3600 M03
N2020 G43 H06 Z1. M08
N2030 G00 Z.5
N2040 G98 G83 Z-1.3 R-.15 Q.3 F25.
N2050 X0. Y2.5
N2060 X-2.1651 Y1.25
N2070 X-2.1651 Y-1.205
N2080 X0. Y-2.5
N2090 X2.1651 Y-1.25
N2100 G80
N2110 G00 Z1. M09
N2120 G91 G28 Z0. M05
N2130 G90
N2140 M01

(T7 - 3/8-16 SPIRAL FLUTE TAP - RIGID)
N2150 T7 M06
N2160 G00 G90 G54 X2.1651 Y1.25 S600 M03
N2170 G43 H07 Z1. M08
N2180 G00 Z.5
N2190 G98 G84 Z-1.15 R-.05 F37.5
N2200 X0. Y2.5
N2210 X-2.1651 Y1.25
N2220 Y-1.25
N2230 X0. Y-2.5
N2240 X2.1651 Y-1.25
N2250 G80
N2260 G00 Z1. M09
N2270 G91 G28 Z0. M05
N2280 G90
N2290 M01

(T8 - NO 7 DRILL - 1/4-20 TAP DRILL)
N2300 T8 M06
N2310 G00 G90 G54 X3.25 Y1.125 S4500 M03
N2320 G43 H08 Z1. M08
N2330 G00 Z.5
N2340 G98 G83 Z-.95 R-.15 Q.2 F25.
N2350 X-3.25
N2360 Y-1.125
N2370 X3.25
N2380 G80
N2390 G00 Z1. M09
N2400 G91 G28 Z0. M05
N2410 G90
N2420 M01

(T9 - 1/4-20 SPIRAL FLUTE TAP - RIGID)
N2430 T9 M06
N2440 G00 G90 G54 X3.25 Y1.125 S500 M03
N2450 G43 H09 Z1. M08
N2460 G00 Z.5
N2470 G98 G84 Z-.85 R-.05 F27.78
N2480 X-3.25
N2490 Y-1.125
N2500 X3.25
N2510 G80
N2520 G00 Z1. M09
N2530 G91 G28 Z0. M05
N2540 G90
N2550 M01

(T10 - 13/32 DRILL - CORNER HOLES)
N2560 T10 M06
N2570 G00 G90 G54 X3.375 Y2.375 S2800 M03
N2580 G43 H09 Z1. M08
N2590 G00 Z.5
N2600 G98 G83 Z-1.15 R-.15 Q.35 F22.
N2610 X-3.375
N2620 Y-2.375
N2630 X3.375
N2640 G80
N2650 G00 Z1. M09
N2660 G91 G28 Z0. M05
N2670 G90
N2680 M01

(T11 - 15/64 DRILL - DOWEL HOLES)
N2690 T11 M06
N2700 G00 G90 G54 X-3. Y0. S4000 M03
N2710 G43 H11 Z1. M08
N2720 G00 Z.5
N2730 G98 G83 Z-1.25 R-.15 Q.2 F20.
N2740 X3.
N2750 G80
N2760 G00 Z1. M09
N2770 G91 G28 Z0. M05
N2780 G90
N2790 M01

(T12 - .2500 REAMER - DOWEL HOLES)
N2800 T12 M06
N2810 G00 G90 G54 X-3. Y0. S900 M03
N2820 G43 H12 Z1. M08
N2830 G00 Z.5
N2840 G99 G85 Z-1.08 R-.15 F9.
N2850 X3.
N2860 G80
N2870 G00 Z1. M09
N2880 G91 G28 Z0. M05
N2890 G90
N2900 G28 G91 Y0.
N2910 G90
N2920 M30
%
```

## O2418.NC

[Open the file](inputs/O2418.NC) · machine code (G-code), 2 KB

```
%
O02418 (2417 ADAPTER PLATE OP20 SIDE B)
(PART NO 2417  DWG REV C)
(PROGRAM REV A)
(MACHINE - HAAS VF-2SS)
(CONVERTED FROM FADAL 4020 PROG 2418 - J PETERSON 08/27/26)
(EDITED FOR DWG REV C - J PETERSON 09/11/26)
(PART TURNED END FOR END ABOUT Y AXIS, SIDE B UP)
(X0 Y0 = C/L BORE   Z0 = SIDE B, FINISHED)
(STOCK TOP IS Z+.470   TOP OF SOFT JAWS Z-.400)
N10 G00 G17 G20 G40 G49 G80 G90 G94

(T1 - 3.00 FACE MILL 45 DEG)
N20 T1 M06
N30 G00 G90 G54 X-6. Y2.1 S4000 M03
N40 G43 H01 Z1. M08
N50 G00 Z.6
N60 G01 Z.32 F80.
N70 X6.
N80 G00 Y0.
N90 G01 X-6.
N100 G00 Y-2.1
N110 G01 X6.
N120 G00 Z.6
N130 G00 Y2.1
N140 G01 Z.17 F80.
N150 X-6.
N160 G00 Y0.
N170 G01 X6.
N180 G00 Y-2.1
N190 G01 X-6.
N200 G00 Z.6
N210 G00 Y2.1
N220 G01 Z.02 F80.
N230 X6.
N240 G00 Y0.
N250 G01 X-6.
N260 G00 Y-2.1
N270 G01 X6.
N280 G00 Z.6
N290 G00 Y2.1
N300 G01 Z0. F80.
N310 X-6.
N320 G00 Y0.
N330 G01 X6.
N340 G00 Y-2.1
N350 G01 X-6.
N360 G00 Z1. M09
N370 G91 G28 Z0. M05
N380 G90
N390 M01

(T2 - 5/8 3FL CARB END MILL - ROUGH)
N400 T2 M06
N410 G00 G90 G54 X0. Y0. S6000 M03
N420 G43 H02 Z1. M08
(ROUGH SEAL COUNTERBORE, LEAVE .015 WALL .015 FLOOR)
N430 G00 Z.1
N440 G01 Z-.36 F60.
N450 X1.0475 F60.
N460 G03 I-1.0475 J0.
N470 G01 X0.
N480 G00 Z1. M09
N490 G91 G28 Z0. M05
N500 G90
N510 M01

(T3 - 1/2 3FL CARB END MILL - FINISH)
N520 T3 M06
N530 G00 G90 G54 X0. Y-.5 S7000 M03
N540 G43 H03 Z1. M08
(FINISH SEAL COUNTERBORE DIA 2.7525)
N550 G00 Z.1
N560 G01 Z-.375 F60.
N570 G41 D03 X.8763 F50.
N580 G03 X1.3763 Y0. I0. J.5
N590 I-1.3763 J0.
N600 X.8763 Y.5 I-.5 J0.
N610 G40 G01 X0.
N620 G00 Z.1
(DRAIN SLOT .500 WIDE)
N630 X1. Y-.4
N640 G01 Z-.25 F60.
N650 Y-3.4 F35.
N660 G00 Z1. M09
N670 G91 G28 Z0. M05
N680 G90
N690 M01

(T13 - 5/8 COUNTERBORE, FLAT BOTTOM)
N700 T13 M06
N710 G00 G90 G54 X3.375 Y2.375 S1500 M03
N720 G43 H13 Z1. M08
N730 G00 Z.5
N740 G98 G82 Z-.38 R.1 P300 F6.
N750 X-3375
N760 Y-2.375
N770 X3.375
N780 G80
N790 G00 Z1. M09
N800 G91 G28 Z0. M05
N810 G90
N820 M01

(T5 - 1/2 X 90 DEG SPOT DRILL - CHAMFER)
N830 T5 M06
N840 G00 G90 G54 X2.1651 Y1.25 S4000 M03
N850 G43 H05 Z1. M08
N860 G00 Z.5
(3/8-16 HOLES)
N870 G98 G81 Z-.2 R.1 F20.
N880 X0. Y2.5
N890 X-2.1651 Y1.25
N900 Y-1.25
N910 X0. Y-2.5
N920 X2.1651 Y-1.25
N930 G80
(DOWEL HOLES)
N940 G00 X-3. Y0.
N950 G98 G81 Z-.135 R.1 F20.
N960 X3.
N970 G80
N980 G00 Z1. M09
N990 G91 G28 Z0. M05
N1000 G90
N1010 G28 G91 Y0.
N1020 G90
N1030 M30
%
```

## Prove-Out\_Log\_2417\_101526.docx

[Open the file](inputs/Prove-Out_Log_2417_101526.docx) · Word document, 37 KB

**GILA BASIN PUMP & MACHINE, INC.**

**PROGRAM PROVE-OUT LOG**

| **Part**     | 2417 Rev C Adapter Plate, Motor | **Work order** | WO 26-1188                                      |
|--------------|---------------------------------|----------------|-------------------------------------------------|
| **Program**  | O02417 Rev A (Op 10)            | **Machine**    | Haas VF-2SS, Mach. 04                           |
| **Operator** | Raul Richards                   | **Date**       | Thu 10/15/2026                                  |
| **Piece**    | 1 of 24                         | **Mode**       | Single block, 25% rapid, first cut of each tool |

| **Time** | **Tool / block** | **What happened**                                                                                                                                                                                                                                       |
|----------|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:40     | \-               | Set up per sheet. All 13 tools loaded and preset. Offsets in control checked against setup sheet, OK. G54 and Z0 set on piece 1.                                                                                                                        |
| 8:35     | T1               | Faced. OK.                                                                                                                                                                                                                                              |
| 8:44     | T2               | Roughed flange, outside and bore. OK. Good chips, no chatter.                                                                                                                                                                                           |
| 9:12     | T3 N1150-N1390   | Finished flange floor. Finish pass around the pilot did not clean up. Tool went around but made no chips on the pilot OD, rougher marks still there. Small step left at the bottom of the pilot.                                                        |
| 9:20     | T3 N1490         | ALARM 304 INVALID I, J, OR K IN G02 OR G03. Machine stopped. It had finished the Y+ side and down the X+ side. Y- side and the bottom half of X- side still have .015 on. Did not change the program. Reset and went on to T4 so we could see the rest. |
| 9:41     | T4 N1630         | Restarted at N1590. Boring head came down into position with the spindle not turning. Feed hold before it touched. Started spindle CW from the keypad, confirmed 1200 rpm, let it go. Bore finished OK, nice finish.                                    |
| 9:55     | T5               | Spot drilled all 16 holes. Locations look right against the print. OK.                                                                                                                                                                                  |
| 10:08    | T6               | Drilled 6 holes for 3/8-16. No alarm.                                                                                                                                                                                                                   |
| 10:17    | T7 N2220         | Tapped holes 1, 2 and 3, GO gage goes, NO-GO stops. Tap went into hole 4, pushed over to one side and broke about 2 threads in. E-stop. Retracted Z by hand.                                                                                            |
| 10:30    | \-               | Stopped the job. Piece 1 to Lisa for inspection. Broken tap replaced, new one preset, H07 same length as before.                                                                                                                                        |
|          | T8 - T12         | NOT RUN.                                                                                                                                                                                                                                                |
|          | Op 20 O02418     | NOT RUN. Soft jaws are cut and T13 is loaded.                                                                                                                                                                                                           |

Tools, offsets and vise left on the machine as is. Piece 2 blank is sawn and ready.

R. Richards 10/15/26
