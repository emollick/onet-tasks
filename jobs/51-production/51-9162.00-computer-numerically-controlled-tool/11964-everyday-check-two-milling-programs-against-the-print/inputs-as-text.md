# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 3120-417\_RevC.pdf

[Open the file](inputs/3120-417_RevC.pdf) · PDF, 45 KB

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
A1
A2
A3
A4
B1
B2
D1
D2
C1
C2
C3
C4
C5
C6
POCKET .375 ±.005 DEEP
NEAR SIDE
4X R.312
E1
25°
.688
SLOT THRU
30°
3X R.500
Ø3.500 B.C.
15°
SEE SECTION A-A
FOR BORE SIZES
A
A
NEAR SIDE VIEW   SCALE 1:1
.125 DEEP, FAR SIDE
R.03 MAX
SECTION A-A   SCALE 1:1
A1
A2
A3
A4
B1
B2
FAR SIDE VIEW   SCALE 1:2
REV
DESCRIPTION
DATE
BY / APPR
A
RELEASED FOR QUOTE
09/22/25
BJ / SB
B
SLOT WAS .625 WIDE; HOLES D ADDED
11/06/25
BJ / SB
C
HOLE B2 X 10.250 WAS 10.000; BRG SEAT .690 WAS
.625; C'BORE .530 WAS .500  (ECN 2207)
01/08/26
BJ / SB
HOLE TABLE  (X, Y FROM LOWER LEFT CORNER, NEAR SIDE VIEW)
TAG
X
Y
DESCRIPTION
A1
.750
.750
Ø.531 THRU
C'BORE Ø.812 X .530 ±.010 DEEP, FAR SIDE
A2
.750
6.750
A3
7.000
6.750
A4
7.000
.750
B1
.750
5.250
Ø.5000 +.0005/-.0000 THRU, REAM
B2
10.250
.750
C1-C6
B.C.
B.C.
1/4-20 UNC-2B X .50 MIN FULL THD; TAP DRILL .69 DEEP
TO FULL DIA; CSK 90° TO Ø.28, NEAR SIDE
D1
10.250
4.375
1/2-13 UNC-2B X .62 MIN FULL THD; TAP DRILL .81 DEEP
TO FULL DIA; CSK 90° TO Ø.53, NEAR SIDE
D2
8.625
6.750
E1
6.500
4.500
CENTER, LOWER LEFT END OF SLOT
NOTES:
1.  MATERIAL: 304 STAINLESS STEEL PLATE, MILL CERT REQUIRED.
2.  FINISH THICKNESS FROM 1.375 PLATE; MACHINE BOTH FACES.
3.  MACHINED SURFACES 125 OR BETTER; BEARING SEAT 63.
4.  DEBURR AND BREAK ALL SHARP EDGES .010-.020 (BENCH).
5.  HOLES C EQUALLY SPACED; C1 AT 15° AS SHOWN.
6.  HOLES C AND D WITHIN Ø.014 OF TRUE POSITION.
7.  HOLES B LOCATE WITHIN ±.001 FROM BORE CENTER.
8.  SEAL RECESS CONCENTRIC WITH BEARING BORE WITHIN .005 TIR.
9.  ELECTROETCH PART NO. AND REV ON FAR SIDE (BENCH).
10. FOOD CONTACT AREA: NO CUTTING OIL RESIDUE. DEGREASE AND PASSIVATE.
WAPSIE VALLEY FOODS, INC.
PLANT ENGINEERING   CEDAR RAPIDS, IOWA
TITLE
PLATE, BEARING MOUNT
CARTONER INFEED DRIVE, LINE 4
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES  ±0°30'
THIRD ANGLE PROJECTION
DRAWN
B. JENKINS   09/22/25
APPROVED
S. BAKER   01/08/26
MATERIAL
304 SST
SCALE
1:1
SIZE
C
DRAWING NO.
3120-417
REV
C
SHEET
1 OF 1
2.500
3.750
7.250
2.750
11.000
3.750
7.500
1.250
2.000
2.250
Ø2.8348 +.0005/-.0000
Ø2.375
Ø3.250
.690 +.005/-.000
1.000
```

## O04417.nc

[Open the file](inputs/O04417.nc) · machine code (G-code), 6 KB

```
%
O04417 (BRG PLATE 3120-417 REV C OP 10)
(WAPSIE VALLEY FOODS  JOB 26-0112  304 SST)
(HAAS VF-3  G54 = LOWER LEFT CORNER FIN PART, Z0 = FIN TOP FACE)
(O ROBERTS 11-18-25  EDIT 01-12-26)
(T1  3.0 FACE MILL)
(T2  3/4 4FL CARB EM)
(T3  1/2 4FL CARB EM)
(T4  3/4 X 90 SPOT)
(T5  NO 7 DRILL)
(T6  1/4-20 BOTT TAP)
(T7  27/64 DRILL)
(T8  1/2-13 BOTT TAP)
(T9  31/64 DRILL)
(T10 .5000 REAMER)
(T11 17/32 DRILL)
(T12 BORING HEAD 2.8348)
N5 G00 G17 G20 G40 G49 G80 G90
N10 G53 Z0.
(T1 3.0 FACE MILL - FACE TOP)
N15 T1 M06
N20 G00 G90 G54 X-1.9 Y6.35 S510 M03
N25 G43 H01 Z1. M08
N30 G00 Z.1
N35 G01 Z0. F12.5
N40 X12.9
N45 G00 Y3.75
N50 G01 X-1.9
N55 G00 Y1.15
N60 G01 X12.9
N65 G00 Z1.
N70 G00 G53 Z0. M09
N75 M01
(T2 3/4 EM - PROFILE)
N80 T2 M06
N85 G00 G90 G54 X10.36 Y8.458 S1500 M03
N90 G43 H02 Z1. M08
(CLEAR WASTE AT ANGLED CORNER)
N95 G00 Z.1
N100 G01 Z-1.03 F50.
N105 X12.16 Y5.34 F18.
N110 G00 Z.1
(ROUGH PROFILE)
N115 X-1.25 Y3.75
N120 G01 Z-1.03 F50.
N125 G41 D22 X-.5 Y3.25 F18.
N130 M97 P9000
N135 G40 G01 X-1.25 Y3.75
(FINISH PROFILE)
N140 G41 D02 X-.5 Y3.25 F18.
N145 M97 P9000
N150 G40 G01 X-1.25 Y3.75
N155 G00 Z1.
(HELIX ROUGH 2.375 THRU BORE)
N160 G00 X4.1 Y3.75
N165 Z.1
N170 G01 Z.05 F18.
N175 M97 P9100 L11
N180 G90 G03 I-.35 J0. F18.
N185 G01 X3.75
N190 G00 Z.1
N195 X4.5475 Y3.75
N200 G01 Z.05 F18.
N205 M97 P9200 L11
N210 G90 G03 I-.7975 J0. F18.
N215 G01 X3.75
(FINISH 2.375 THRU BORE)
N220 G41 D02 X4.4375 Y3.25 F18.
N225 G03 X4.9375 Y3.75 R.5
N230 I-1.1875 J0.
N235 X4.4375 Y4.25 R.5
N240 G40 G01 X3.75 Y3.75
N245 G00 Z.1
(BRG SEAT - 2.815 DIA, LEAVE .010 PER SIDE FOR T12)
N250 G01 Z-.692 F50.
N255 G41 D02 X4.6575 Y3.25 F18.
N260 G03 X5.1575 Y3.75 R.5
N265 I-1.4075 J0.
N270 X4.6575 Y4.25 R.5
N275 G40 G01 X3.75 Y3.75
N280 G00 Z1.
N285 G00 G53 Z0. M09
N290 M01
(T3 1/2 EM - POCKET AND SLOT)
N295 T3 M06
N300 G00 G90 G54 X8.315 Y2.25 S2300 M03
N305 G43 H03 Z1. M08
(POCKET 2.750 X 2.000 - RAMP AND ROUGH)
N310 G00 Z.1
N315 G01 Z.005 F20.
N320 M97 P9300 L4
N325 G90 G01 X8.935 F20.
N330 G01 X9.335 Y1.915
N335 Y2.585
N340 X7.915
N345 Y1.915
N350 X9.335
N355 G01 X9.735 Y1.515
N360 Y2.985
N365 X7.515
N370 Y1.515
N375 X9.735
N380 G01 X8.625 Y2.25
(POCKET FINISH)
N385 G41 D03 X8.125 Y1.75 F20.
N390 G03 X8.625 Y1.25 R.5
N395 G01 X9.688
N400 G03 X10. Y1.562 R.312
N405 G01 Y2.938
N410 G03 X9.688 Y3.25 R.312
N415 G01 X7.562
N420 G03 X7.25 Y2.938 R.312
N425 G01 Y1.562
N430 G03 X7.562 Y1.25 R.312
N435 G01 X8.625
N440 G03 X9.125 Y1.75 R.5
N445 G40 G01 X8.625 Y2.25
N450 G00 Z1.
(SLOT .688 WIDE AT 25 DEG - RAMP ROUGH)
N455 G00 X6.5 Y4.5
N460 Z.1
N465 G01 Z.02 F20.
N470 M97 P9400 L7
N475 G90 G01 X8.7658 Y5.5565 F20.
N480 X6.5 Y4.5
(SLOT FINISH)
N485 G41 D03 X6.6454 Y4.1882 F20.
N490 X8.9112 Y5.2448
N495 G03 X8.6204 Y5.8683 I-.1454 J.3118
N500 G01 X6.3546 Y4.8118
N505 G03 X6.6454 Y4.1882 I.1454 J-.3118
N510 G01 X7.0985 Y4.3995
N515 G40 G01 X6.9532 Y4.7113
N520 G00 Z1.
N525 G00 G53 Z0. M09
N530 M01
(T4 3/4 X 90 DEG SPOT)
N535 T4 M06
N540 G00 G90 G54 X5.4404 Y4.2029 S300 M03
N545 G43 H04 Z1. M08
N550 G99 G81 Z-.14 R.1 F3.
N555 X4.2029 Y5.4404
N560 X2.5126 Y4.9874
N565 X2.0596 Y3.2971
N570 X3.2971 Y2.0596
N575 X4.9874 Y2.5126
N580 G80
N585 G00 X10.25 Y4.375
N590 G99 G81 Z-.265 R.1 F3.
N595 X8.625 Y6.75
N600 G80
N605 G00 X.75 Y5.25
N610 G99 G81 Z-.26 R.1 F3.
N615 X10.25 Y.75
N620 G80
N625 G00 X.75 Y.75
N630 G99 G81 Z-.275 R.1 F3.
N635 Y6.75
N640 X7.
N645 Y.75
N650 G80
N655 G00 G53 Z0. M09
N660 M01
(T5 NO 7 DRILL .201)
N665 T5 M06
N670 G00 G90 G54 X5.4404 Y4.2029 S1100 M03
N675 G43 H05 Z1. M08
N680 G99 G83 Z-.75 R.1 Q.1 F5.5
N685 X4.2029 Y5.4404
N690 X2.5126 Y4.9874
N695 X2.0596 Y3.2971
N700 X3.2971 Y2.0596
N705 X4.9784 Y2.5126
N710 G80
N715 G00 G53 Z0. M09
N720 M01
(T6 1/4-20 BOTT TAP)
N725 T6 M06
N730 G00 G90 G54 X5.4404 Y4.2029 S200 M03
N735 G43 H06 Z1. M08
N740 G99 G84 Z-.575 R.2 F10.
N745 X4.2029 Y5.4404
N750 X2.5126 Y4.9874
N755 X2.0596 Y3.2971
N760 X3.2971 Y2.0596
N765 X4.9874 Y2.5126
N770 G80
N775 G00 G53 Z0. M09
N780 M01
(T7 27/64 DRILL)
N785 T7 M06
N790 G00 G90 G54 X10.25 Y4.375 S540 M03
N795 G43 H07 Z1. M08
N800 G99 G83 Z-.81 R.1 Q.12 F4.3
N805 X8.625 Y6.75
N810 G80
N815 G00 G53 Z0. M09
N820 M01
(T8 1/2-13 BOTT TAP)
N825 T8 M06
N830 G00 G90 G54 X10.25 Y4.375 S120 M03
N835 G43 H08 Z1. M08
N840 G99 G84 Z-.735 R.2 F6.
N845 X8.625 Y6.75
N850 G80
N855 G00 G53 Z0. M09
N860 M01
(T9 31/64 DRILL)
N865 T9 M06
N870 G00 G90 G54 X.75 Y5.25 S470 M03
N875 G43 H09 Z1. M08
N880 G99 G83 Z-1.245 R.1 Q.15 F4.
N885 X10.25 Y.75
N890 G80
N895 G00 G53 Z0. M09
N900 M01
(T10 .5000 REAMER)
N905 T10 M06
N910 G00 G90 G54 X.75 Y5.25 S230 M03
N915 G43 H10 Z1. M08
N920 G99 G85 Z-1.08 R.1 F2.8
N925 X10. Y.75
N930 G80
N935 G00 G53 Z0. M09
N940 M01
(T11 17/32 DRILL)
N945 T11 M06
N950 G00 G90 G54 X.75 Y.75 S430 M03
N955 G43 H11 Z1. M08
N960 G99 G83 Z-1.19 R.1 Q.15 F3.9
N965 Y6.75
N970 X7.
N975 Y.75
N980 G80
N985 G00 G53 Z0. M09
N990 M01
(T12 BORING HEAD - 2.8348 BRG BORE)
N995 T12 M06
N1000 G00 G90 G54 X3.75 Y3.75 S340 M03
N1005 G43 H12 Z1. M08
N1010 G99 G86 Z-.69 R.1 F1.4
N1015 G80
N1020 G00 G53 Z0. M09
N1025 G53 Y0.
N1030 M30
(SUB - OUTSIDE PROFILE)
N9000 G03 X0. Y3.75 R.5
N9002 G01 Y7.
N9004 G02 X.5 Y7.5 R.5
N9006 G01 X9.875
N9008 X11. Y5.25
N9010 Y.5
N9012 G02 X10.5 Y0. R.5
N9014 G01 X.5
N9016 G02 X0. Y.5 R.5
N9018 G01 Y3.75
N9020 G03 X-.5 Y4.25 R.5
N9022 M99
(SUB - HELIX 1)
N9100 G91 G03 I-.35 J0. Z-.1 F12.
N9102 M99
(SUB - HELIX 2)
N9200 G91 G03 I-.7975 J0. Z-.1 F18.
N9202 M99
(SUB - POCKET RAMP)
N9300 G91 G01 X.62 Z-.0475 F12.
N9302 X-.62 Z-.0475
N9304 M99
(SUB - SLOT RAMP)
N9400 G91 G01 X2.2658 Y1.0565 Z-.075 F12.
N9402 X-2.2658 Y-1.0565 Z-.075
N9404 M99
%
```

## O04418.nc

[Open the file](inputs/O04418.nc) · machine code (G-code), 2 KB

```
%
O04418 (BRG PLATE 3120-417 REV B OP 20)
(WAPSIE VALLEY FOODS  JOB 26-0112  304 SST)
(HAAS VF-3  FAR SIDE UP, FLIPPED LEFT TO RIGHT)
(G55 = LOWER LEFT CORNER AS CLAMPED, Z0 = FIN FAR SIDE FACE)
(O ROBERTS 11-18-25  EDIT 01-12-26)
(T1  3.0 FACE MILL)
(T2  3/4 4FL CARB EM)
(T13 13/16 FLAT BOTTOM C'BORE)
N5 G00 G17 G20 G40 G49 G80 G90
N10 G53 Z0.
(T1 3.0 FACE MILL - FACE TO 1.000 THK)
N15 T1 M06
N20 G00 G90 G55 X-1.9 Y6.35 S510 M03
N25 G43 H01 Z1. M08
N30 G01 Z.255 F30.
N35 M97 P9500
N40 G00 Z.6
N45 X-1.9 Y6.35
N50 G01 Z.17 F30.
N55 M97 P9500
N60 G00 Z.6
N65 X-1.9 Y6.35
N70 G01 Z.085 F30.
N75 M97 P9500
N80 G00 Z.6
N85 X-1.9 Y6.35
N90 G01 Z0. F30.
N95 M97 P9500
N100 G00 Z1.
N105 G00 G53 Z0. M09
N110 M01
(T2 3/4 EM - SEAL RECESS 3.250 DIA)
N115 T2 M06
N120 G00 G90 G55 X7.25 Y3.75 S1500 M03
N125 G43 H02 Z1. M08
N130 G00 Z.1
N135 G01 Z-.125 F50.
N140 G41 D22 G01 X8.375 Y3.25 F18.
N145 G03 X8.875 Y3.75 R.5
N150 I-1.625 J0.
N155 X8.375 Y4.25 R.5
N160 G40 G01 X7.25 Y3.75
N165 G41 D02 G01 X8.375 Y3.25 F18.
N170 G03 X8.875 Y3.75 R.5
N175 I-1.625 J0.
N180 X8.375 Y4.25 R.5
N185 G40 G01 X7.25 Y3.75
N190 G00 Z1.
N195 G00 G53 Z0. M09
N200 M01
(T13 13/16 FLAT BOTTOM C'BORE)
N205 T13 M06
N210 G00 G90 G55 X10.25 Y.75 S240 M03
N215 G43 H12 Z1. M08
N220 G99 G82 Z-.53 R.1 P0.3 F2.
N225 Y6.75
N230 X4.
N235 Y.75
N240 G80
N245 G00 G53 Z0. M09
N250 G53 Y0.
N255 M30
(SUB - FACE ONE LEVEL)
N9500 G01 X12.9 F12.5
N9502 G00 Y3.75
N9504 G01 X-1.9
N9506 G00 Y1.15
N9508 G01 X12.9
N9510 M99
%
```

## Program\_Check\_PC-3.xlsx

[Open the file](inputs/Program_Check_PC-3.xlsx) · Excel workbook, 11 KB

**Sheet: 1 Dimensions**

| RED CEDAR CHANGE PARTS LLC |   |   |   |   |   |   |   |   | Form PC-3  7/23 |
|---|---|---|---|---|---|---|---|---|---|
| NC PROGRAM CHECK  -  1  DIMENSIONS |   |   |   |   |   |   |   |   |   |
| Job no. |   | 26-0112 |   |   | Customer |   | Wapsie Valley Foods |   |   |
| Drawing / rev |   |   |   |   | Programs |   |   |   |   |
| Programmer |   |   |   |   | Checked by / date |   |   |   |   |
| Disposition |   | \[  \] RELEASE     \[  \] HOLD, CORRECT, RE-CHECK |   |   | No. of corrections |   |   |   |   |
| One line per print dimension, hole location, depth and note that the program controls. Result: OK, NG, SET (set at machine) or BENCH. |   |   |   |   |   |   |   |   |   |
| Item | Feature | Print requirement | Tolerance | Op / tool | Program and block(s) | Program gives | Dev | Result | Remarks |

**Sheet: 2 Tools &amp; Structure**

| RED CEDAR CHANGE PARTS LLC |   |   |   |   |   |   |   | Form PC-3  7/23 |
|---|---|---|---|---|---|---|---|---|
| NC PROGRAM CHECK  -  2  TOOLS AND STRUCTURE |   |   |   |   |   |   |   |   |
| Program | T | Description | Work offset | H | D | S | F | Agrees w/ tool list? Remarks |
| Program | OK / NG | Structure item |   |   |   |   |   | Remarks |
| O04417 |   | Header: part no., rev, op |   |   |   |   |   |   |
| O04417 |   | Safe start line; home before every tool change |   |   |   |   |   |   |
| O04417 |   | Work offset and G90 called at every tool |   |   |   |   |   |   |
| O04417 |   | Comp side (G41 / G42), lead-in / lead-out, G40 after each |   |   |   |   |   |   |
| O04417 |   | G80 after every cycle |   |   |   |   |   |   |
| O04417 |   | G91 subs: repeat count, end depth, G90 restored |   |   |   |   |   |   |
| O04417 |   | Rapids clear of stock, jaws and parallels |   |   |   |   |   |   |
| O04417 |   | Thru features clear finished thickness, stay off parallels |   |   |   |   |   |   |
| O04417 |   | Far side coordinates mirrored correctly |   |   |   |   |   |   |
| O04417 |   | Program end; subs end M99 |   |   |   |   |   |   |
| O04418 |   | Header: part no., rev, op |   |   |   |   |   |   |
| O04418 |   | Safe start line; home before every tool change |   |   |   |   |   |   |
| O04418 |   | Work offset and G90 called at every tool |   |   |   |   |   |   |
| O04418 |   | Comp side (G41 / G42), lead-in / lead-out, G40 after each |   |   |   |   |   |   |
| O04418 |   | G80 after every cycle |   |   |   |   |   |   |
| O04418 |   | G91 subs: repeat count, end depth, G90 restored |   |   |   |   |   |   |
| O04418 |   | Rapids clear of stock, jaws and parallels |   |   |   |   |   |   |
| O04418 |   | Thru features clear finished thickness, stay off parallels |   |   |   |   |   |   |
| O04418 |   | Far side coordinates mirrored correctly |   |   |   |   |   |   |
| O04418 |   | Program end; subs end M99 |   |   |   |   |   |   |

**Sheet: 3 Corrections**

| RED CEDAR CHANGE PARTS LLC |   |   |   |   |   |   | Form PC-3  7/23 |
|---|---|---|---|---|---|---|---|
| NC PROGRAM CHECK  -  3  CORRECTIONS TO PROGRAMMER |   |   |   |   |   |   |   |
| No. | Program | Block | Reads now | Should read | Why (print ref / calc) | If run as is | Fixed / re-checked (initials) |

## Setup\_26-0112.pdf

[Open the file](inputs/Setup_26-0112.pdf) · PDF, 10 KB

```
--- page 1 of 2 ---
RED CEDAR CHANGE PARTS LLC
Cedar Rapids, Iowa
SETUP SHEET & TOOL LIST
Page 1 of 2
JOB
26-0112
CUSTOMER
Wapsie Valley Foods
DWG / REV
3120-417  C
QTY
4
MACHINE
Haas VF-3
PROGRAMS
O04417 (Op 10), O04418 (Op 20)
MATERIAL
304 plate, 1.375 x 7.75 x 11.25 sawn
PROG BY
O. Roberts  1/12/26
T
DESCRIPTION
MATL
H
D
D VALUE
(RADIUS)
RPM
FEED
IPM
MIN
STICKOUT
OP
USE
1
3.000 face mill, 5 insert
Carb
1
510
12.5
—
10, 20
Face top; face far side to 1.000
2
3/4 end mill, 4 fl, 1.50 LOC
Carb
2
2
22
.3750
.3900
1500
18
1.60
10, 20
Profile, bores, seal recess. D22 leaves
.015 for finish. First helix at F12
3
1/2 end mill, 4 fl, 1.25 LOC
Carb
3
3
.2500
2300
20
1.30
10
Pocket, slot. Ramps at F12
4
3/4 x 90° spot drill
Co
4
300
3
1.50
10
Spot / csk all holes
5
#7 (.201) drill, 118°
Co
5
1100
5.5
1.20
10
Tap drill, holes C
6
1/4-20 spiral flute bott tap, 1-1/2 thd chamfer
HSS-E
6
200
RPM/TPI
1.00
10
Holes C, rigid tap
7
27/64 (.4219) drill, 118°
Co
7
540
4.3
1.50
10
Tap drill, holes D
8
1/2-13 spiral flute bott tap, 1-1/2 thd chamfer
HSS-E
8
120
RPM/TPI
1.20
10
Holes D, rigid tap
9
31/64 (.4844) drill, 118°
Co
9
470
4.0
1.80
10
Ream drill, holes B
10
.5000 chucking reamer, .045 lead
HSS
10
230
2.8
1.60
10
Holes B
11
17/32 (.5313) drill, 118°
Co
11
430
3.9
1.80
10
Holes A
12
Boring head, set 2.8348 / 2.8353
Carb
12
340
1.4
1.50
10
Bearing seat finish. Set dia on first pc, bore gage
13
13/16 (.8125) flat bottom c'bore, 4 fl
Co
13
240
2.0
1.20
20
C'bore, holes A
OFFSETS
H number = T number, every tool. Finish D = T number. Rough D = T number + 20.
Cutter comp: path programmed on the finished edge, radius in the D register (Setting 40 = RADIUS).
Tool length touched off to Z0 of the work offset in use. Tool lengths vary, so the H number has to match the pocket.

--- page 2 of 2 ---
RED CEDAR CHANGE PARTS LLC
Cedar Rapids, Iowa
SETUP SHEET & TOOL LIST
Page 2 of 2
JOB
26-0112
CUSTOMER
Wapsie Valley Foods
DWG / REV
3120-417  C
QTY
4
MACHINE
Haas VF-3
PROGRAMS
O04417 (Op 10), O04418 (Op 20)
MATERIAL
304 plate, 1.375 x 7.75 x 11.25 sawn
PROG BY
O. Roberts  1/12/26
+X
+Y
G54 X0 Y0
OP 10   O04417   NEAR SIDE UP
G54 X0 Y0 = lower left corner of finished part (.125 in from sawn edges).
Z0 = finished top face, .040 below sawn top.
Hold: two 6" vises, step jaws, .200 grip. Jaw top at Z-1.135.
Blank bottom at Z-1.335 on parallels. Parallels clear of all thru holes, bore and slot.
Profile depth Z-1.030; remaining skin comes off in Op 20.
+X
+Y
G55 X0 Y0
OP 20   O04418   FAR SIDE UP
Flip left to right (about Y). Angled corner now upper LEFT.
G55 X0 Y0 = lower left corner as clamped. Near side X = 11.000 reads X0 here.
Z0 = finished far side face, 1.000 above parallels.
Hold: two 6" vises, soft jaws on finished 7.500 width, .450 grip.
Sawn face starts at Z+.335. Face off in 4 levels.
First piece: single block, 25% rapid, distance-to-go on. Full first-piece inspection before piece 2.
Shop rule: nothing goes to the machine until the NC Program Check form is signed. Programmer does not check own program.
```
