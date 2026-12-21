# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2417\_RevB\_Verification\_Record.pdf

[Open the file](output/2417_RevB_Verification_Record.pdf) · PDF, 783 KB

```
--- page 1 of 6 ---
Verification Record, P/N 2417 Rev C, O02417 and O02418 Program Rev B, WO 26-1188
Page 1
VERIFICATION RECORD: O02417 AND O02418, PROGRAM REV B
P/N 2417 Adapter Plate, Motor, Dwg Rev C  |  WO 26-1188  |  Ref. FAI-26-0319  |  Haas VF-2SS, Mach. 04  |  Copper State Toolpath, LLC
Result. Eleven blocks were corrected: nine in O02417 and two in O02418. In the backplot of the Rev B programs, all 21 drawing characteristics are within limits and every
rapid move clears the part and the jaws. One, the 1/4-20 thread depth, also depends on the lead of the tap in T9 (Section 4, item 2). This is a calculated result. No machine
has been run on Rev B, so piece 2 is still a prove-out piece; Section 5 lists what to check as it runs.
1. Corrections
No.
Program
Block
As it was (Rev A)
As it is now (Rev B)
Reason
Found
1
O02417
N1160
N1160 G01 Z-.26 F60.
N1160 G01 Z-.25 F60.
Floor was programmed .010 too deep. Pilot height is .250 (char.
6). Piece 1 measured .2601.
Shop
2
O02417
N1340
N1340 G41 D02 X-2.4985 F50.
N1340 G41 D03 X-2.4985 F50.
Wrong offset. D02 is the 5/8 rougher, so the 1/2 finisher ran .0625
per side away from the pilot and cut nothing. This also left the
step at the base. D03 gives Ø3.997 (char. 5).
Shop
3
O02417
N1490
N1490 G02 X3.5 Y-3. I-.05 J0.
N1490 G02 X3.5 Y-3. I-.5 J0.
Decimal slip in I. Arc start and end radii did not agree, which
caused Alarm 304. Corner is R.500, center X3.5 Y-2.5 (chars. 2,
3).
Shop
4
O02417
N1600
N1600 G00 G90 G54 X0. Y0. S1200
N1600 G00 G90 G54 X0. Y0. S1200
M03
No spindle start. M06 stops the spindle and nothing restarted it
before the boring head fed in.
Shop
5
O02417
N2070
N2070 X-2.1651 Y-1.205
N2070 X-2.1651 Y-1.25
Digits transposed. Hole 4 was drilled .045 off in Y, which broke
the tap. Spot drill and tap were already at Y-1.25 (char. 9).
Shop
6
O02417
N2340
N2340 G98 G83 Z-.95 R-.15 Q.2
F25.
N2340 G98 G83 Z-.9 R-.15 Q.2
F25.
Drill went .700 below the flange. Drawing allows .65 max. Z-.9
puts the drill point at .650 (char. 10).
New
7
O02417
N2470
N2470 G98 G84 Z-.85 R-.05
F27.78
N2470 G98 G84 Z-.85 R-.05 F25.
Feed did not match the tap. 500 rpm / 20 TPI = 25.0 in/min;
F27.78 is 18 TPI. Would have torn the threads or broken the tap
(char. 10).
New
8
O02417
N2580
N2580 G43 H09 Z1. M08
N2580 G43 H10 Z1. M08
Wrong length offset. H09 is 1.4275 shorter than H10, so T10
would have rapided into the flange on this block.
New
9
O02417
N2840
N2840 G99 G85 Z-1.08 R-.15 F9.
N2840 G98 G85 Z-1.08 R-.15 F9.
G99 left the reamer at Z-.15 after the first hole. The rapid to X3.
(N2850) would have run it into the pilot, .150 below its top. G98
returns to Z.5.
New
10
O02418
N630
N630 X1. Y-.4
N630 X-1. Y-.4
Slot was on the wrong side. With Side B up the slot is at X-1.000
(View B). The X+1. position is as seen from Side A (char. 21).
New
11
O02418
N750
N750 X-3375
N750 X-3.375
Decimal point missing. With Setting 162 OFF the control reads
X-.3375. Two counterbores would have been cut beside the bore
and both X- corners left without one (char. 13).
New
"Shop" = reported in the prove-out log or FAI. "New" = found in our check of the portion not yet run. The header line of each program, which has no block number, was changed from
(PROGRAM REV A) to (PROGRAM REV B). Every other line is identical to Rev A.

--- page 2 of 6 ---
Verification Record, P/N 2417 Rev C, O02417 and O02418 Program Rev B, WO 26-1188
Page 2
2. Predicted result for the 21 drawing characteristics
Results are nominal, for the tool sizes and offsets on the 10/15/2026 setup sheet with zero wear. They do not include runout, deflection or tool wear. For items marked *, the size comes from
the tool or its setting, not from the program; gage these on piece 2.
No.
Characteristic
Requirement
Min
Max
Rev B result
OK
Blocks and basis
1
Overall length
8.000 ±.010
7.990
8.010
8.0000
Yes
O02417 N1440, N1480
2
Overall width
6.000 ±.010
5.990
6.010
6.0000
Yes
O02417 N1460, N1500
3
Corner radius, 4X
R.500 ±.010
.490
.510
0.5000, all 4
Yes
O02417 N1450, N1470, N1490, N1510
4
Overall thickness
1.000 ±.010
.990
1.010
1.0000
Yes
O02418 N300-N350. Depends on Z0 set per setup sheet
5
Pilot diameter
Ø3.998 +.000/-.002
3.996
3.998
3.9970
Yes
O02417 N1340-N1380
6
Pilot height
.250 ±.003
.247
.253
0.2500
Yes
O02417 N1160-N1320
7
Bore
Ø2.0000 +.0015/-.0000
2.0000
2.0015
2.0005*
Yes
O02417 N1630. Head setting; piece 1 was 2.0006. Through
8
3/8-16 UNC-2B, 6X
GO / NO-GO, thru
-
-
16 TPI, thru*
Yes
O02417 N2040-N2090, N2190-N2240. F37.5 / S600 = 1/16
pitch. Drilled and tapped through at all 6
9
3/8-16 location, 6X
±.005 in X and Y
-.005
+.005
.0000 dev.
Yes
O02417 N2010-N2090. Coordinates in table below
10
1/4-20 UNC-2B, 4X
GO / NO-GO, .50 deep; drill
.65 max
.50 thd
.65 drill
20 TPI; tap .600, drill
.650*
Sec. 4
O02417 N2340, N2470. Depths are below flange, to tool point.
F25. / S500 = 1/20 pitch. See Section 4, item 2
11
1/4-20 location, 4X
±.005 in X and Y
-.005
+.005
.0000 dev.
Yes
O02417 N2310-N2370, N2440-N2500
12
Corner hole dia., 4X
Ø.406 +.006/-.002
.404
.412
.4062*
Yes
O02417 N2600-N2630. Drill size. Through at all 4
13
Corner counterbore, 4X
Ø.625 x .380 ±.010 deep
.370
.390
Ø.6250* x 0.3800, all 4
Yes
O02418 N740-N770. Depth .370-.390; dia. limits .615-.635 by
title block. On hole centers at all 4
14
Corner hole location, 4X
±.005 in X and Y
-.005
+.005
.0000 dev.
Yes
O02417 N2570-N2630
15
Dowel hole dia., 2X
Ø.2500 +.0005/-.0000
.2500
.2505
.2501-.2503*
Yes
O02417 N2840, N2850. Reamer size. Through at both
16
Dowel hole spacing
6.000 ±.001
5.999
6.001
6.0000
Yes
O02417 N2810, N2850
17
Seal c'bore diameter
Ø2.750 +.005/-.000
2.750
2.755
2.7526
Yes
O02418 N570-N590
18
Seal c'bore depth
.375 ±.005
.370
.380
0.3750
Yes
O02418 N560
19
Drain slot width
.500 ±.010
.490
.510
0.5000*
Yes
O02418 N650. One pass, width is the T3 diameter
20
Drain slot depth
.250 ±.010
.240
.260
0.2500
Yes
O02418 N640
21
Drain slot location
1.000 ±.010
.990
1.010
1.0000, X- side
Yes
O02418 N630. Opens through Y- edge, as in View B

--- page 3 of 6 ---
Verification Record, P/N 2417 Rev C, O02417 and O02418 Program Rev B, WO 26-1188
Page 3
Hole centers produced, in program order (X, Y from bore C/L)
Holes
Centers, Side A up (counterbores Side B up)
3/8-16 (T5, T6, T7 agree)
(2.1651, 1.2500)   (0, 2.5000)   (-2.1651, 1.2500)   (-2.1651, -1.2500)   (0, -2.5000)   (2.1651, -1.2500)
1/4-20 (T5, T8, T9 agree)
(3.2500, 1.1250)   (-3.2500, 1.1250)   (-3.2500, -1.1250)   (3.2500, -1.1250)
Corner (T5, T10 agree)
(3.3750, 2.3750)   (-3.3750, 2.3750)   (-3.3750, -2.3750)   (3.3750, -2.3750)
Dowel (T5, T11, T12 agree)
(-3.0000, 0)   (3.0000, 0)
Counterbore, Op 20 (T13)
(3.3750, 2.3750)   (-3.3750, 2.3750)   (-3.3750, -2.3750)   (3.3750, -2.3750)
3. Rapid moves
All rapid moves clear the part and the jaws. 197 rapid moves in O02417 and 75 in O02418 were checked against the stock as it stood at that moment and against the jaws.
The count includes moves inside canned cycles; each peck cycle is counted as one move in and one out. The control may move X and Y at different times on a diagonal rapid,
so the whole rectangle between start and end was checked.
Op
Tool
Closest rapid to the part
Clearance to part
Closest over jaws
Op 10
T1
Z0, beside stock (N80, N100)
.375 to side of stock
1.120 (N80)
T2
Z.5 across pilot (N380, N790); beside part at X-5. (N510, N640,
N770)
.500 above pilot; .677 to side of part
1.220 (N190)
T3
Z.5 across flange to X-5. (N1400)
.750 above flange
1.220 (N1150)
T4
Approach to R.1 (N1630)
.100 above pilot
Not over jaws
T5, T6, T8, T10, T11, T12
Approach to R-.15; traverse at Z.5
.100 above flange; .500 above pilot
Not over jaws
T7, T9
Approach to R-.05; traverse at Z.5
.200 above flange; .500 above pilot
Not over jaws
Op 20
T1
Beside stock at each facing level (N80-N340)
.375 to side of stock
.400 (N320)
T2
Approach to Z.1 over open bore (N430)
.100 above Side B
Not over jaws
T3
Z.1 from bore to slot start (N630)
.100 above Side B
Not over jaws
T13, T5
Approach to R.1; traverse at Z.5
.100 above Side B
Not over jaws
Feed moves also clear the jaws. The closest are the outside profile at Z-1.03 in Op 10 (.090 above the jaws, T2 and T3) and the slot run-out at Y-3.4 in Op 20 (.150 above the soft jaws).
Tool holders, stick-out and insert bodies were not on the setup sheet and are not in this check. A 45° face mill is wider than 3.00 above the insert tips; a 3.5 body still clears the stock by .125 at
X±6. Tool changes and G28 moves are at full Z retract.

--- page 4 of 6 ---
Verification Record, P/N 2417 Rev C, O02417 and O02418 Program Rev B, WO 26-1188
Page 4
4. Items left unchanged, for your attention
1.  Dowel hole chamfer, Side A (O02417 N1930). Your decision. Z-.38 cuts a Ø.260 chamfer. Read on diameter, Note 4 asks for .260 to .280, so this is at the minimum with
no margin. Read per side, it is short. The same holes on Side B are cut to Ø.270. We left it because it meets the note at nominal. To match Side B, change N1930 to G98
G81 Z-.385 R-.15 F20.
2.  1/4-20 holes: little room between tap and drill. The tap point stops at .600 and the drill point at .650. Assuming a 135° drill point, full drill diameter ends near .608. A full
.50 of thread needs a tap lead of two threads (.100) or less. The setup sheet does not give the drill point or the tap lead; please check both before T8 and T9 run. If the lead
is longer, use a shorter-lead tap. The hole cannot go deeper within the .65 limit.
3.  T3 offset D03 now controls three sizes: pilot, outside profile and seal counterbore. Reducing D03 makes the pilot and profile smaller and the seal counterbore larger. The
pilot has only .001 either way.
4.  Edge breaks. Apart from the hole chamfers, neither program breaks edges (Note 4, .015 max). Deburr by hand.
5. Piece 2: points to check as it runs
Use a new blank, single block and 25% rapid for the first cut of each tool, as on piece 1. The program numbers have not changed, so delete Rev A from the control first and
confirm that the header reads (PROGRAM REV B).
Op
Tool
Block
Check
Op 10
T3
N1150-N1390
Tool makes chips on the full pilot OD. Stop after N1390 and measure: pilot 3.996-3.998, height .247-.253, no step at the base.
T3
N1490
Runs through without Alarm 304 and finishes all four sides. Width 5.990-6.010.
T4
N1600
Spindle is turning at 1200 rpm before the head comes down.
T6
N2070
Drill enters the spot at hole 4 (X-2.1651 Y-1.25).
T8
N2340
After the first hole, depth to the drill point is .650 max below the flange.
T9
N2470
After the first hole, GO gage runs .50 deep and NO-GO stops.
T10
N2580
H10 is active (6.8255). At Z1. the drill point is 1.000 above the pilot face. Confirm before cycle start on N2590.
T12
N2840, N2850
Reamer returns to Z.5 before it crosses the pilot to X3.
Op 20
T3
N630
Tool goes to X-1., left of the bore. Slot runs out the Y- edge.
T13
N750
Second counterbore is at the Y+, X- corner (X-3.375), over the existing hole.

--- page 5 of 6 ---
Verification Record, P/N 2417 Rev C, O02417 and O02418 Program Rev B, WO 26-1188
Page 5
6. Backplot, O02417 Rev B, Op 10 (Side A up)
Tool paths. Corrected blocks are labeled. Cutter center is shown with offsets applied.
Surface as cut, colored by Z. Black line is the drawing outline.
7. Backplot, O02418 Rev B, Op 20 (Side B up)
Tool paths. Corrected blocks are labeled. Cutter center is shown with offsets applied.
Surface as cut, colored by Z. Black line is the drawing outline.

--- page 6 of 6 ---
Verification Record, P/N 2417 Rev C, O02417 and O02418 Program Rev B, WO 26-1188
Page 6
8. How the check was made
Both finished Rev B files were read block by block by a computer backplot that cuts a model of the 1.50 x 6.25 x 8.25 blank, then turns it over for Op 20. It used the setup sheet
H and D values, zero points and jaw heights, and Settings 15, 40, 58 and 162 as listed. The cut surfaces were measured for Section 2 and compared with the drawing over the
whole part: no gouges and no stock left on either side, away from edges and holes. Drill points were taken as 135° (stated for T10 only).
The backplot also confirmed that each tool calls its own H and D number, the spindle is running for every feed move, tap feeds match pitch, every arc closes, and no other
dimension is missing a decimal point.
Check of the method. The same backplot was run on Rev A through T7. It reproduced what your shop found on piece 1:
Item
Backplot of Rev A
Piece 1 (log and FAI-26-0319)
Pilot diameter
4.0300
4.0297
Pilot height
.2600
.2601
Step at base of pilot
.020 high
approx. .02 high
Hole 4 position
X-2.1651 Y-1.2050
X-2.1655 Y-1.2054
Bore
2.0005
2.0006
Stock left on Y- side
.015
.015
Arc alarm
Stops at N1490
Alarm 304 at N1490
Boring head
Feeds at N1630 with spindle stopped
Came down with spindle stopped
Files covered by this record
File
Program
Size
SHA-256
O2417.NC
Rev B
6,813 bytes, 337 lines
715729ad577dff3d8699fd710e918e91dc052428d917b37928e231aae4aac2b3
O2418.NC
Rev B
2,520 bytes, 129 lines
d50b8b3437d1ed6c1573a071e6728c2c7419a78b576da6e1857ce536ba2c0498
Prepared by:
Date:
Received by (Gila Basin):
Date:
```

## O2417.NC

[Open the file](output/O2417.NC) · machine code (G-code), 7 KB

```
%
O02417 (2417 ADAPTER PLATE OP10 SIDE A)
(PART NO 2417  DWG REV C)
(PROGRAM REV B)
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
N1160 G01 Z-.25 F60.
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
N1340 G41 D03 X-2.4985 F50.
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
N1490 G02 X3.5 Y-3. I-.5 J0.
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
N1600 G00 G90 G54 X0. Y0. S1200 M03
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
N2070 X-2.1651 Y-1.25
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
N2340 G98 G83 Z-.9 R-.15 Q.2 F25.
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
N2470 G98 G84 Z-.85 R-.05 F25.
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
N2580 G43 H10 Z1. M08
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
N2840 G98 G85 Z-1.08 R-.15 F9.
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

[Open the file](output/O2418.NC) · machine code (G-code), 2 KB

```
%
O02418 (2417 ADAPTER PLATE OP20 SIDE B)
(PART NO 2417  DWG REV C)
(PROGRAM REV B)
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
N630 X-1. Y-.4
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
N750 X-3.375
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
