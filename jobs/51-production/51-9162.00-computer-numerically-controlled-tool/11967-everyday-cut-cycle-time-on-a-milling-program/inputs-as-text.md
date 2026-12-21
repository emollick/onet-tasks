# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 40-2217\_OP20\_setup\_RevC.xlsx

[Open the file](inputs/40-2217_OP20_setup_RevC.xlsx) · Excel workbook, 9 KB

**Sheet: Setup**

| AGASSIZ ROPEWAY SUPPLY, INC.   CNC SETUP SHEET |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Part |   | 40-2217 Bearing Retainer, 12 in Sheave |   |   | Program |   | O02217 Rev C |   |   |
| Operation |   | Op 20, mill complete |   |   | Machine |   | VF4-2 (Haas VF-4) |   |   |
| Drawing |   | 40-2217 Rev B |   |   | Setup sheet |   | Rev C, 06/19/2024, A. Larson |   |   |
| Material |   | 6061-T651 |   |   | Fixture |   | F-0388, 4 stations in X, 11.500 pitch |   |   |
| Blank |   | 8.000 OD x 2.000 bore, turned (Op 10). 1.030 +/-.005 thick per ECN 25-118, 02/2025. Was 1.150. |   |   | Parts per load |   | 4 |   |   |
| WORK OFFSETS |   |   |   |   |   |   |   |   |   |
| Offset | Where | X shift | X0 Y0: indicate 2.000 bore. Z0: finished top face, 1.000 above nest. |   |   |   |   |   |   |
| G54 | Station 1 (left) | 0 | ID expanding clamp in the 2.000 bore. Top of clamp at Z-.650. Nothing on the fixture stands above the parts. |   |   |   |   |   |   |
| G55 | Station 2 | 11.5 | Nest relieved to Z-1.350 under the bolt holes and jack screw holes. |   |   |   |   |   |   |
| G56 | Station 3 | 23 |   |   |   |   |   |   |   |
| G57 | Station 4 (right) | 34.5 |   |   |   |   |   |   |   |
| TOOLS |   |   |   |   |   |   |   |   |   |
| T | Tool | Crib no. | Holder | Stickout | H | D | RPM | Feed (ipm) | Min per load |
| 1 | 3.00 face mill, 5 insert<br>Face top | FM-300-05 | CT40 shell mill | 3.10 | 1 |   | 2300 | 55 | 12.3 |
| 2 | 1/2 x 90 spot drill<br>Spot all 14 holes | SD-050-90 | ER20 | 1.60 | 2 |   | 3000 | 10 | 3 |
| 3 | 13/32 drill, HSS<br>8X bolt hole thru | DH-4062 | ER32 | 3.00 | 3 |   | 2400 | 16 | 6 |
| 4 | 1/2 3FL end mill<br>Rough seal bore, rough pockets, 8X counterbore (3 calls per part) | EM-050-3A | ER32 | 1.50 | 4 |   | 7500 | 60 | 29 |
| 5 | No. 7 drill, HSS<br>4X 1/4-20 tap drill | DH-2010 | ER20 | 2.10 | 5 |   | 3600 | 14 | 3.1 |
| 6 | 5/16 drill, HSS<br>2X 3/8-16 tap drill | DH-3125 | ER20 | 2.60 | 6 |   | 2800 | 16 | 2.2 |
| 7 | 3/8 3FL end mill<br>Finish seal bore (F18, locked) and pockets | EM-037-3F | ER20 | 1.25 | 7 | 7 | 7500 | 45 | 14.2 |
| 8 | 1/4-20 tap<br>4X tap | TP-2520-SF | Rigid tap ER20 | 2.00 | 8 |   | 500 | 25 | 2 |
| 9 | 3/8-16 tap<br>2X tap thru | TP-3716-SP | Rigid tap ER20 | 2.40 | 9 |   | 400 | 25 | 1.8 |
| 10 | 1/2 x 90 chamfer mill<br>Break edges .020 | CM-050-90 | ER20 | 1.50 | 10 |   | 6000 | 45 | 8.5 |
| Machine time per load, est. per PS-104 sec. 7 (min) |   |   |   |   |   |   |   |   | 82.1 |
| STOPS AND NOTES |   |   |   |   |   |   |   |   |   |
| 1. M00 before T8 on each part (4 per load). Blow chips out of the tap holes. |   |   |   |   |   |   |   |   |   |
| 2. M01 after every tool. Optional stop on for first piece, off after. |   |   |   |   |   |   |   |   |   |
| 3. D07 is wear only. Start at 0.000 and adjust to hold the 3.000 seal bore. |   |   |   |   |   |   |   |   |   |
| 4. First piece: check seal bore diameter, seal bore depth, flatness of top face, go/no-go on all 6 threads. |   |   |   |   |   |   |   |   |   |
| 5. Tools T1 to T10 are standing tools in VF4-2. Other jobs use the same pockets and offsets. |   |   |   |   |   |   |   |   |   |
| REVISIONS |   |   |   |   |   |   |   |   |   |
| Rev | Change | Date | By |   |   |   |   |   |   |
| A | New, 1-up on VF2-1 | 03/14/2017 | B. Holmes |   |   |   |   |   |   |
| B | Seal bore finish per drawing Rev B | 10/02/2019 | B. Holmes |   |   |   |   |   |   |
| C | Moved to VF4-2, 4-up on F-0388. Blank note added 02/2025 | 06/19/2024 | A. Larson |   |   |   |   |   |   |

## 40-2217\_RevB.pdf

[Open the file](inputs/40-2217_RevB.pdf) · PDF, 39 KB

```
A
A
8X Ø.406 THRU
C'BORE Ø.625 ↧ .390 ±.010
EQ SP ON Ø7.000 B.C.
2X 3/8-16 UNC-2B THRU
180° APART ON Ø7.000 B.C.
4X 1/4-20 UNC-2B ↧ .50 MIN
DRILL ↧ .75 MAX
EQ SP ON Ø3.600 B.C.
6X POCKET ↧ .625 ±.010, EQ SP 60°
24X R.250
6X R2.950
6X R2.100
6X 43.0°
22.5°
45°
TOP VIEW  (OP 20 SIDE)   DO NOT SCALE
Ø3.000 ±.0015
(Ø8.000)  TURNED, OP 10
(Ø2.000)  TURNED, OP 10
1.000
±.005
.500 ±.005
√63
√63   ⏥ .003
SECTION A-A
NOTES
1. MATERIAL: 6061-T651 PER ASTM B209.
2. BREAK ALL TOP FACE EDGES .020 ±.010 X 45°, HOLES AND POCKETS INCLUDED.
3. FINISH 125 EXCEPT AS SHOWN. SEAL BORE AND TOP FACE 63.
4. HOLE PATTERNS POSITION Ø.010 TO THE Ø2.000 BORE.
5. NO TOOL MARKS STANDING PROUD ON POCKET FLOORS. STEP .003 MAX.
6. SEAL BORE TAKES CR DOUBLE-LIP SEAL. NO SPIRAL TOOL LEAD.
AGASSIZ ROPEWAY SUPPLY, INC.
FLAGSTAFF, ARIZONA
TITLE
BEARING RETAINER, 12 IN SHEAVE
DRAWN
B. HOLMES  02/21/2017
CHECKED
J. DELGADO  09/24/2019
DWG NO.
40-2217
REV
B
SIZE
B
TOLERANCES UNLESS NOTED
.XX ±.01    .XXX ±.005    ANGLES ±0.5°
REV B
SEAL BORE TOL WAS ±.003  09/24/2019
SHEET
1 OF 1
```

## Luz\_Morrison\_40-2217\_floor\_notes.eml

[Open the file](inputs/Luz_Morrison_40-2217_floor_notes.eml) · email, 1 KB

```
From: Luz Morrison <lmorrison@agassizropeway.com>
To: Harold Nichols <hnichols@agassizropeway.com>
Cc: Wei Campbell <wcampbell@agassizropeway.com>
Date: Mon, 17 Aug 2026 23:12:40 -0700
Subject: 40-2217 on VF4-2, what I see when it runs

Harold,

You asked what eats the time on the retainers. From the July run:

- The face mill goes round twice cutting nothing. It only touches on the
  last level. Been that way since the blanks started coming over at 1.030.
- The 1/2 end mill comes out three times on every part, then the whole
  list starts over on the next station. The changer never stops.
- The three drills have been coolant-thru carbide since March. Program
  still pecks them like the old HSS, on flood.
- Lots of up and down to Z1 between pockets and holes. Nothing on that
  fixture sticks up above the parts, so it doesn't need to.
- It goes home in X and Y on every tool. I only need the table forward
  at the end, to unload.

Two things I want to keep. I need the stop to blow chips before tapping,
the 1/4-20s are blind and they pack. One stop for all four parts is fine.
And leave the tool numbers alone. T1 to T10 live in that machine and
second shift runs the 40-2231 and the hanger plates off the same pockets.

Finish on the pockets and the top has been good. No broken tools in July.
Inserts and end mills all looked fresh at the end of the run.

Luz
Second shift lead, machining
```

## O02217\_C.nc

[Open the file](inputs/O02217_C.nc) · machine code (G-code), 27 KB

```
%
O02217 (40-2217 BRG RETAINER OP20 4-UP)
(PART 40-2217 BEARING RETAINER, 12 IN SHEAVE  DWG REV B)
(OP 20 MILL COMPLETE FROM TURNED BLANK)
(MACHINE VF4-2  FIXTURE F-0388 4 STATIONS)
(MATL 6061-T651)
(X0 Y0 CL BORE   Z0 FINISHED TOP FACE)
(REV A  03-14-2017  B HOLMES  NEW, 1-UP ON VF2-1)
(REV B  10-02-2019  B HOLMES  SEAL BORE FINISH PER DWG REV B)
(REV C  06-19-2024  A LARSON  MOVED TO VF4-2, 4-UP ON F-0388)
( - TOOLS - )
(T1  3.0 FACE MILL 5 INS)
(T2  1/2 90 DEG SPOT DRILL)
(T3  13/32 DRILL)
(T4  1/2 3FL EM ROUGH)
(T5  NO 7 DRILL)
(T6  5/16 DRILL)
(T7  3/8 3FL EM FINISH)
(T8  1/4-20 TAP)
(T9  3/8-16 TAP)
(T10 1/2 90 DEG CHAMFER MILL)
G00 G17 G20 G40 G49 G80 G90
(STATION 1)
G54
M97 P1000
(STATION 2)
G55
M97 P1000
(STATION 3)
G56
M97 P1000
(STATION 4)
G57
M97 P1000
G00 G17 G40 G49 G80 G90
G91 G28 Z0.
G28 X0. Y0.
G90
M30
(ONE PART COMPLETE)
N1000
N1010 (T1 3.0 FACE MILL - FACE TOP)
T1 M06
G00 G17 G40 G49 G80 G90
G00 X-5.75 Y3. S2300 M03
G04 P2.
G43 H01 Z1. M08
G00 Z.25
G01 Z.1 F30.
X5.75 F55.
Y1.
X-5.75
Y-1.
X5.75
Y-3.
X-5.75
G00 Z1.
G00 X-5.75 Y3.
G00 Z.25
G01 Z.05 F30.
X5.75 F55.
Y1.
X-5.75
Y-1.
X5.75
Y-3.
X-5.75
G00 Z1.
G00 X-5.75 Y3.
G00 Z.25
G01 Z0. F30.
X5.75 F55.
Y1.
X-5.75
Y-1.
X5.75
Y-3.
X-5.75
G00 Z1.
M09
M05
G91 G28 Z0.
G28 X0. Y0.
G90
M01
N1020 (T2 1/2 SPOT DRILL - SPOT ALL HOLES)
T2 M06
G00 G17 G40 G49 G80 G90
G00 X3.5 Y0. S3000 M03
G04 P2.
G43 H02 Z1. M08
G98 G82 Z-.15 R.1 P.5 F10.
X2.4749 Y2.4749
X0. Y3.5
X-2.4749 Y2.4749
X-3.5 Y0.
X-2.4749 Y-2.4749
X0. Y-3.5
X2.4749 Y-2.4749
G80
G00 X3.2336 Y1.3394
G98 G82 Z-.2 R.1 P.5 F10.
X-3.2336 Y-1.3394
G80
G00 X1.2728 Y1.2728
G98 G82 Z-.14 R.1 P.5 F10.
X-1.2728 Y1.2728
X-1.2728 Y-1.2728
X1.2728 Y-1.2728
G80
M09
M05
G91 G28 Z0.
G28 X0. Y0.
G90
M01
N1030 (T3 13/32 DRILL - 8X BOLT HOLES THRU)
T3 M06
G00 G17 G40 G49 G80 G90
G00 X3.5 Y0. S2400 M03
G04 P2.
G43 H03 Z1. M08
G98 G83 Z-1.16 R.1 Q.15 F16.
X2.4749 Y2.4749
X0. Y3.5
X-2.4749 Y2.4749
X-3.5 Y0.
X-2.4749 Y-2.4749
X0. Y-3.5
X2.4749 Y-2.4749
G80
M09
M05
G91 G28 Z0.
G28 X0. Y0.
G90
M01
N1040 (T4 1/2 EM - ROUGH SEAL BORE)
T4 M06
G00 G17 G40 G49 G80 G90
G00 X1. Y0. S7500 M03
G04 P2.
G43 H04 Z1. M08
G00 X1. Y0.
G00 Z.1
G01 Z-.1225 F15.
X1.24 F20.
G03 X1.24 Y0. I-1.24 J0. F50.
G01 X1. Y0.
G00 Z1.
G00 X1. Y0.
G00 Z.1
G01 Z-.245 F15.
X1.24 F20.
G03 X1.24 Y0. I-1.24 J0. F50.
G01 X1. Y0.
G00 Z1.
G00 X1. Y0.
G00 Z.1
G01 Z-.3675 F15.
X1.24 F20.
G03 X1.24 Y0. I-1.24 J0. F50.
G01 X1. Y0.
G00 Z1.
G00 X1. Y0.
G00 Z.1
G01 Z-.49 F15.
X1.24 F20.
G03 X1.24 Y0. I-1.24 J0. F50.
G01 X1. Y0.
G00 Z1.
M09
M05
G91 G28 Z0.
G28 X0. Y0.
G90
M01
N1050 (T5 NO 7 DRILL - 4X 1/4-20)
T5 M06
G00 G17 G40 G49 G80 G90
G00 X1.2728 Y1.2728 S3600 M03
G04 P2.
G43 H05 Z1. M08
G98 G83 Z-.72 R.1 Q.1 F14.
X-1.2728 Y1.2728
X-1.2728 Y-1.2728
X1.2728 Y-1.2728
G80
M09
M05
G91 G28 Z0.
G28 X0. Y0.
G90
M01
N1060 (T6 5/16 DRILL - 2X 3/8-16 THRU)
T6 M06
G00 G17 G40 G49 G80 G90
G00 X3.2336 Y1.3394 S2800 M03
G04 P2.
G43 H06 Z1. M08
G98 G83 Z-1.13 R.1 Q.12 F16.
X-3.2336 Y-1.3394
G80
M09
M05
G91 G28 Z0.
G28 X0. Y0.
G90
M01
N1070 (T4 1/2 EM - ROUGH 6X LIGHTENING POCKETS)
T4 M06
G00 G17 G40 G49 G80 G90
G00 X2.4348 Y-.6689 S7500 M03
G04 P2.
G43 H04 Z1. M08
(POCKET 1)
G00 X2.4348 Y-.6689
G00 Z.1
G01 Z.01 F20.
G03 X2.4348 Y.6689 I-2.4348 J.6689 Z-.123 F35.
G02 X2.4348 Y-.6689 I-2.4348 J-.6689 F60.
G01 X2.525 Y0.
G01 X2.69 Y0.
G03 X2.5864 Y.7394 I-2.69 J0.
G01 X2.2777 Y.6178
G02 X2.2777 Y-.6178 I-2.2777 J-.6178
G01 X2.5864 Y-.7394
G03 X2.69 Y0. I-2.5864 J.7394
G01 X2.525 Y0.
G00 Z1.
G00 X2.4348 Y-.6689
G00 Z.1
G01 Z-.123 F20.
G03 X2.4348 Y.6689 I-2.4348 J.6689 Z-.246 F35.
G02 X2.4348 Y-.6689 I-2.4348 J-.6689 F60.
G01 X2.525 Y0.
G01 X2.69 Y0.
G03 X2.5864 Y.7394 I-2.69 J0.
G01 X2.2777 Y.6178
G02 X2.2777 Y-.6178 I-2.2777 J-.6178
G01 X2.5864 Y-.7394
G03 X2.69 Y0. I-2.5864 J.7394
G01 X2.525 Y0.
G00 Z1.
G00 X2.4348 Y-.6689
G00 Z.1
G01 Z-.246 F20.
G03 X2.4348 Y.6689 I-2.4348 J.6689 Z-.369 F35.
G02 X2.4348 Y-.6689 I-2.4348 J-.6689 F60.
G01 X2.525 Y0.
G01 X2.69 Y0.
G03 X2.5864 Y.7394 I-2.69 J0.
G01 X2.2777 Y.6178
G02 X2.2777 Y-.6178 I-2.2777 J-.6178
G01 X2.5864 Y-.7394
G03 X2.69 Y0. I-2.5864 J.7394
G01 X2.525 Y0.
G00 Z1.
G00 X2.4348 Y-.6689
G00 Z.1
G01 Z-.369 F20.
G03 X2.4348 Y.6689 I-2.4348 J.6689 Z-.492 F35.
G02 X2.4348 Y-.6689 I-2.4348 J-.6689 F60.
G01 X2.525 Y0.
G01 X2.69 Y0.
G03 X2.5864 Y.7394 I-2.69 J0.
G01 X2.2777 Y.6178
G02 X2.2777 Y-.6178 I-2.2777 J-.6178
G01 X2.5864 Y-.7394
G03 X2.69 Y0. I-2.5864 J.7394
G01 X2.525 Y0.
G00 Z1.
G00 X2.4348 Y-.6689
G00 Z.1
G01 Z-.492 F20.
G03 X2.4348 Y.6689 I-2.4348 J.6689 Z-.615 F35.
G02 X2.4348 Y-.6689 I-2.4348 J-.6689 F60.
G01 X2.525 Y0.
G01 X2.69 Y0.
G03 X2.5864 Y.7394 I-2.69 J0.
G01 X2.2777 Y.6178
G02 X2.2777 Y-.6178 I-2.2777 J-.6178
G01 X2.5864 Y-.7394
G03 X2.69 Y0. I-2.5864 J.7394
G01 X2.525 Y0.
G00 Z1.
(POCKET 2)
G00 X1.7967 Y1.7741
G00 Z.1
G01 Z.01 F20.
G03 X.6381 Y2.443 I-1.7967 J-1.7741 Z-.123 F35.
G02 X1.7967 Y1.7741 I-.6381 J-2.443 F60.
G01 X1.2625 Y2.1867
G01 X1.345 Y2.3296
G03 X.6529 Y2.6096 I-1.345 J-2.3296
G01 X.6039 Y2.2814
G02 X1.6739 Y1.6637 I-.6039 J-2.2814
G01 X1.9335 Y1.8702
G03 X1.345 Y2.3296 I-1.9335 J-1.8702
G01 X1.2625 Y2.1867
G00 Z1.
G00 X1.7967 Y1.7741
G00 Z.1
G01 Z-.123 F20.
G03 X.6381 Y2.443 I-1.7967 J-1.7741 Z-.246 F35.
G02 X1.7967 Y1.7741 I-.6381 J-2.443 F60.
G01 X1.2625 Y2.1867
G01 X1.345 Y2.3296
G03 X.6529 Y2.6096 I-1.345 J-2.3296
G01 X.6039 Y2.2814
G02 X1.6739 Y1.6637 I-.6039 J-2.2814
G01 X1.9335 Y1.8702
G03 X1.345 Y2.3296 I-1.9335 J-1.8702
G01 X1.2625 Y2.1867
G00 Z1.
G00 X1.7967 Y1.7741
G00 Z.1
G01 Z-.246 F20.
G03 X.6381 Y2.443 I-1.7967 J-1.7741 Z-.369 F35.
G02 X1.7967 Y1.7741 I-.6381 J-2.443 F60.
G01 X1.2625 Y2.1867
G01 X1.345 Y2.3296
G03 X.6529 Y2.6096 I-1.345 J-2.3296
G01 X.6039 Y2.2814
G02 X1.6739 Y1.6637 I-.6039 J-2.2814
G01 X1.9335 Y1.8702
G03 X1.345 Y2.3296 I-1.9335 J-1.8702
G01 X1.2625 Y2.1867
G00 Z1.
G00 X1.7967 Y1.7741
G00 Z.1
G01 Z-.369 F20.
G03 X.6381 Y2.443 I-1.7967 J-1.7741 Z-.492 F35.
G02 X1.7967 Y1.7741 I-.6381 J-2.443 F60.
G01 X1.2625 Y2.1867
G01 X1.345 Y2.3296
G03 X.6529 Y2.6096 I-1.345 J-2.3296
G01 X.6039 Y2.2814
G02 X1.6739 Y1.6637 I-.6039 J-2.2814
G01 X1.9335 Y1.8702
G03 X1.345 Y2.3296 I-1.9335 J-1.8702
G01 X1.2625 Y2.1867
G00 Z1.
G00 X1.7967 Y1.7741
G00 Z.1
G01 Z-.492 F20.
G03 X.6381 Y2.443 I-1.7967 J-1.7741 Z-.615 F35.
G02 X1.7967 Y1.7741 I-.6381 J-2.443 F60.
G01 X1.2625 Y2.1867
G01 X1.345 Y2.3296
G03 X.6529 Y2.6096 I-1.345 J-2.3296
G01 X.6039 Y2.2814
G02 X1.6739 Y1.6637 I-.6039 J-2.2814
G01 X1.9335 Y1.8702
G03 X1.345 Y2.3296 I-1.9335 J-1.8702
G01 X1.2625 Y2.1867
G00 Z1.
(POCKET 3)
G00 X-.6381 Y2.443
G00 Z.1
G01 Z.01 F20.
G03 X-1.7967 Y1.7741 I.6381 J-2.443 Z-.123 F35.
G02 X-.6381 Y2.443 I1.7967 J-1.7741 F60.
G01 X-1.2625 Y2.1867
G01 X-1.345 Y2.3296
G03 X-1.9335 Y1.8702 I1.345 J-2.3296
G01 X-1.6739 Y1.6637
G02 X-.6039 Y2.2814 I1.6739 J-1.6637
G01 X-.6529 Y2.6096
G03 X-1.345 Y2.3296 I.6529 J-2.6096
G01 X-1.2625 Y2.1867
G00 Z1.
G00 X-.6381 Y2.443
G00 Z.1
G01 Z-.123 F20.
G03 X-1.7967 Y1.7741 I.6381 J-2.443 Z-.246 F35.
G02 X-.6381 Y2.443 I1.7967 J-1.7741 F60.
G01 X-1.2625 Y2.1867
G01 X-1.345 Y2.3296
G03 X-1.9335 Y1.8702 I1.345 J-2.3296
G01 X-1.6739 Y1.6637
G02 X-.6039 Y2.2814 I1.6739 J-1.6637
G01 X-.6529 Y2.6096
G03 X-1.345 Y2.3296 I.6529 J-2.6096
G01 X-1.2625 Y2.1867
G00 Z1.
G00 X-.6381 Y2.443
G00 Z.1
G01 Z-.246 F20.
G03 X-1.7967 Y1.7741 I.6381 J-2.443 Z-.369 F35.
G02 X-.6381 Y2.443 I1.7967 J-1.7741 F60.
G01 X-1.2625 Y2.1867
G01 X-1.345 Y2.3296
G03 X-1.9335 Y1.8702 I1.345 J-2.3296
G01 X-1.6739 Y1.6637
G02 X-.6039 Y2.2814 I1.6739 J-1.6637
G01 X-.6529 Y2.6096
G03 X-1.345 Y2.3296 I.6529 J-2.6096
G01 X-1.2625 Y2.1867
G00 Z1.
G00 X-.6381 Y2.443
G00 Z.1
G01 Z-.369 F20.
G03 X-1.7967 Y1.7741 I.6381 J-2.443 Z-.492 F35.
G02 X-.6381 Y2.443 I1.7967 J-1.7741 F60.
G01 X-1.2625 Y2.1867
G01 X-1.345 Y2.3296
G03 X-1.9335 Y1.8702 I1.345 J-2.3296
G01 X-1.6739 Y1.6637
G02 X-.6039 Y2.2814 I1.6739 J-1.6637
G01 X-.6529 Y2.6096
G03 X-1.345 Y2.3296 I.6529 J-2.6096
G01 X-1.2625 Y2.1867
G00 Z1.
G00 X-.6381 Y2.443
G00 Z.1
G01 Z-.492 F20.
G03 X-1.7967 Y1.7741 I.6381 J-2.443 Z-.615 F35.
G02 X-.6381 Y2.443 I1.7967 J-1.7741 F60.
G01 X-1.2625 Y2.1867
G01 X-1.345 Y2.3296
G03 X-1.9335 Y1.8702 I1.345 J-2.3296
G01 X-1.6739 Y1.6637
G02 X-.6039 Y2.2814 I1.6739 J-1.6637
G01 X-.6529 Y2.6096
G03 X-1.345 Y2.3296 I.6529 J-2.6096
G01 X-1.2625 Y2.1867
G00 Z1.
(POCKET 4)
G00 X-2.4348 Y.6689
G00 Z.1
G01 Z.01 F20.
G03 X-2.4348 Y-.6689 I2.4348 J-.6689 Z-.123 F35.
G02 X-2.4348 Y.6689 I2.4348 J.6689 F60.
G01 X-2.525 Y0.
G01 X-2.69 Y0.
G03 X-2.5864 Y-.7394 I2.69 J0.
G01 X-2.2777 Y-.6178
G02 X-2.2777 Y.6178 I2.2777 J.6178
G01 X-2.5864 Y.7394
G03 X-2.69 Y0. I2.5864 J-.7394
G01 X-2.525 Y0.
G00 Z1.
G00 X-2.4348 Y.6689
G00 Z.1
G01 Z-.123 F20.
G03 X-2.4348 Y-.6689 I2.4348 J-.6689 Z-.246 F35.
G02 X-2.4348 Y.6689 I2.4348 J.6689 F60.
G01 X-2.525 Y0.
G01 X-2.69 Y0.
G03 X-2.5864 Y-.7394 I2.69 J0.
G01 X-2.2777 Y-.6178
G02 X-2.2777 Y.6178 I2.2777 J.6178
G01 X-2.5864 Y.7394
G03 X-2.69 Y0. I2.5864 J-.7394
G01 X-2.525 Y0.
G00 Z1.
G00 X-2.4348 Y.6689
G00 Z.1
G01 Z-.246 F20.
G03 X-2.4348 Y-.6689 I2.4348 J-.6689 Z-.369 F35.
G02 X-2.4348 Y.6689 I2.4348 J.6689 F60.
G01 X-2.525 Y0.
G01 X-2.69 Y0.
G03 X-2.5864 Y-.7394 I2.69 J0.
G01 X-2.2777 Y-.6178
G02 X-2.2777 Y.6178 I2.2777 J.6178
G01 X-2.5864 Y.7394
G03 X-2.69 Y0. I2.5864 J-.7394
G01 X-2.525 Y0.
G00 Z1.
G00 X-2.4348 Y.6689
G00 Z.1
G01 Z-.369 F20.
G03 X-2.4348 Y-.6689 I2.4348 J-.6689 Z-.492 F35.
G02 X-2.4348 Y.6689 I2.4348 J.6689 F60.
G01 X-2.525 Y0.
G01 X-2.69 Y0.
G03 X-2.5864 Y-.7394 I2.69 J0.
G01 X-2.2777 Y-.6178
G02 X-2.2777 Y.6178 I2.2777 J.6178
G01 X-2.5864 Y.7394
G03 X-2.69 Y0. I2.5864 J-.7394
G01 X-2.525 Y0.
G00 Z1.
G00 X-2.4348 Y.6689
G00 Z.1
G01 Z-.492 F20.
G03 X-2.4348 Y-.6689 I2.4348 J-.6689 Z-.615 F35.
G02 X-2.4348 Y.6689 I2.4348 J.6689 F60.
G01 X-2.525 Y0.
G01 X-2.69 Y0.
G03 X-2.5864 Y-.7394 I2.69 J0.
G01 X-2.2777 Y-.6178
G02 X-2.2777 Y.6178 I2.2777 J.6178
G01 X-2.5864 Y.7394
G03 X-2.69 Y0. I2.5864 J-.7394
G01 X-2.525 Y0.
G00 Z1.
(POCKET 5)
G00 X-1.7967 Y-1.7741
G00 Z.1
G01 Z.01 F20.
G03 X-.6381 Y-2.443 I1.7967 J1.7741 Z-.123 F35.
G02 X-1.7967 Y-1.7741 I.6381 J2.443 F60.
G01 X-1.2625 Y-2.1867
G01 X-1.345 Y-2.3296
G03 X-.6529 Y-2.6096 I1.345 J2.3296
G01 X-.6039 Y-2.2814
G02 X-1.6739 Y-1.6637 I.6039 J2.2814
G01 X-1.9335 Y-1.8702
G03 X-1.345 Y-2.3296 I1.9335 J1.8702
G01 X-1.2625 Y-2.1867
G00 Z1.
G00 X-1.7967 Y-1.7741
G00 Z.1
G01 Z-.123 F20.
G03 X-.6381 Y-2.443 I1.7967 J1.7741 Z-.246 F35.
G02 X-1.7967 Y-1.7741 I.6381 J2.443 F60.
G01 X-1.2625 Y-2.1867
G01 X-1.345 Y-2.3296
G03 X-.6529 Y-2.6096 I1.345 J2.3296
G01 X-.6039 Y-2.2814
G02 X-1.6739 Y-1.6637 I.6039 J2.2814
G01 X-1.9335 Y-1.8702
G03 X-1.345 Y-2.3296 I1.9335 J1.8702
G01 X-1.2625 Y-2.1867
G00 Z1.
G00 X-1.7967 Y-1.7741
G00 Z.1
G01 Z-.246 F20.
G03 X-.6381 Y-2.443 I1.7967 J1.7741 Z-.369 F35.
G02 X-1.7967 Y-1.7741 I.6381 J2.443 F60.
G01 X-1.2625 Y-2.1867
G01 X-1.345 Y-2.3296
G03 X-.6529 Y-2.6096 I1.345 J2.3296
G01 X-.6039 Y-2.2814
G02 X-1.6739 Y-1.6637 I.6039 J2.2814
G01 X-1.9335 Y-1.8702
G03 X-1.345 Y-2.3296 I1.9335 J1.8702
G01 X-1.2625 Y-2.1867
G00 Z1.
G00 X-1.7967 Y-1.7741
G00 Z.1
G01 Z-.369 F20.
G03 X-.6381 Y-2.443 I1.7967 J1.7741 Z-.492 F35.
G02 X-1.7967 Y-1.7741 I.6381 J2.443 F60.
G01 X-1.2625 Y-2.1867
G01 X-1.345 Y-2.3296
G03 X-.6529 Y-2.6096 I1.345 J2.3296
G01 X-.6039 Y-2.2814
G02 X-1.6739 Y-1.6637 I.6039 J2.2814
G01 X-1.9335 Y-1.8702
G03 X-1.345 Y-2.3296 I1.9335 J1.8702
G01 X-1.2625 Y-2.1867
G00 Z1.
G00 X-1.7967 Y-1.7741
G00 Z.1
G01 Z-.492 F20.

… (the rest is in the original file)
```

## PS-104\_mill\_program\_standard.pdf

[Open the file](inputs/PS-104_mill_program_standard.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
PS-104 Issue 5   Printed copies are for reference
Page 1
PS-104 Mill programs: format and revision
Agassiz Ropeway Supply, Inc., Manufacturing Engineering. Issue 5, 01/12/2026. Owner: H. Nichols. Applies to
VF2-1, VF4-1 and VF4-2.
1. File and header
• One file per operation. File name is the O-number, an underscore and the revision letter: O02217_C.nc. The
O-number stays the same across revisions.
• The setup sheet carries the same revision letter as the program. File name: part, op, setup, rev.
• Header comments give part number and drawing rev, operation, machine, fixture, material, the zero points,
the tool list and one line per revision with date, name and what changed. Keep the old revision lines.
• Put NOT PROVED on the new revision line. The shift lead takes it off after first piece.
2. Structure
• Every tool section starts with its own N number and a comment, and has to run on its own from that line. That
means tool call, safe line, work offset, spindle, H offset and coolant in each one. Second shift restarts at a tool
all the time.
• Comments say which feature is being cut.
• Local subprograms (M97 and M99) are fine. No M98 to other files.
• G52, G68, G12 and G13 are fine. No macro variables in released programs.
• Longhand or subprogram is the programmer's choice, as long as the operator can find the feature.
Safe line and tool end used here:
G00 G17 G40 G49 G80 G90
...
M09            (M89 for TSC)
G53 G00 Z0.
M01
3. Clearance
• Rapid down to no closer than .100 above the highest material under the tool at that moment.
• Between features on one part, stay at .100 or higher. If a clamp or pin stands above the part, go over it by
.250.
• Between stations on a multi-part fixture, Z1.000 minimum.
• Tools cutting below the parts stay .100 off the fixture. Tools working in the bore stay .050 off the clamp.
4. Stops
• M01 after every tool. M00 only where the operator has something to do, with a comment saying what.
• Finish with the table forward for unloading (Y home) and M30.
5. Speeds and feeds
• Production values come from the approved cutting data sheet for that machine. Going over a listed value or
limit needs a crib trial first.
• TSC is M88 on, M89 off. Drills listed for TSC run on TSC.
6. Revising a program that is in production
• The finished part does not change. Every feature keeps its drawing size, depth and finish.
• A block that quality has locked for a capability study is copied as it stands: path, speed, feed and wear offset.
• Standing tools keep their T, H and D numbers.
• The old revision stays on the server until the new one is proved.

--- page 2 of 2 ---
PS-104 Issue 5   Printed copies are for reference
Page 2
7. Estimating machine time
So that our numbers can be compared, estimate from the program this way. It comes within about 5 percent of
the machine log.
Cutting moves
Path length divided by programmed feed. No allowance for acceleration.
Rapid moves
800 ipm average
Tool change
8 seconds. Covers Z home, the change, spindle start and the approach to Z1.
TSC on
3 seconds each M88
Dwell
As programmed
Rigid tap
In and out at programmed feed, plus 0.5 second per hole
Not counted
M00 stops, load and unload. These are logged on their own.
```

## VF4-2\_approved\_cutting\_data\_6061.xlsx

[Open the file](inputs/VF4-2_approved_cutting_data_6061.xlsx) · Excel workbook, 7 KB

**Sheet: VF4-2 6061**

| AGASSIZ ROPEWAY SUPPLY - TOOL CRIB |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Approved cutting data, VF4-2, 6061-T651. Standing tools T1-T10. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Issue 7, 06/22/2026, D. Murphy. Values are approved for production as listed. Going above them needs a crib trial first. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T | Description | Crib no. | Dia | Flutes | Material / coating | Holder | Stickout | SFM | Chip load (in/tooth, drills in/rev) | Approved RPM | Approved feed (ipm) | Coolant | Limits and notes |
| 1 | Face mill, 3.00, 90 deg | FM-300-05 | 3 | 5 | Carbide inserts, polished alum grade | CT40 shell mill 1.00 | 3.10 | 2500 | 0.006 | 3180 | 95 | Flood M08 | Width of cut 2.60 max. Depth .010 to .150. Holds 63 finish and .003 flat in one pass. |
| 2 | Spot drill, 1/2 x 90 deg | SD-050-90 | 0.5 | 2 | Carbide, TiN | ER20 | 1.60 | 785 | 0.006 | 6000 | 36 | Flood M08 | No dwell needed in aluminum. |
| 3 | Drill, 13/32 (.4062), 140 deg point | DC-4062-5X | 0.4062 | 2 | Solid carbide, coolant-thru. Replaced HSS DH-4062 03/09/2026 | ER32 sealed | 3.00 | 500 | 0.01 | 4700 | 47 | TSC M88 | Straight G81 to 5 x dia at these values with TSC on. Self-centering, no spot needed on a milled face. Not for use with flood only. |
| 4 | End mill, 1/2 3FL, square | EM-050-3A | 0.5 | 3 | Carbide, ZrN, 45 deg helix | ER32 | 1.50 | 1200 | 0.004 | 9170 | 110 | Flood M08 | Full slot: .350 deep max. Side cut .200 wide or less: .650 deep max. Ramp 10 deg max at 55 ipm. Plunge 40 ipm. In counterbores and other bores under 1.00 dia hold 45 ipm at tool center. |
| 5 | Drill, No. 7 (.201), 140 deg point | DC-2010-5X | 0.201 | 2 | Solid carbide, coolant-thru. Replaced HSS DH-2010 03/09/2026 | ER20 sealed | 2.10 | 400 | 0.006 | 7600 | 45.6 | TSC M88 | Same as T3. |
| 6 | Drill, 5/16 (.3125), 140 deg point | DC-3125-5X | 0.3125 | 2 | Solid carbide, coolant-thru. Replaced HSS DH-3125 03/09/2026 | ER20 sealed | 2.60 | 500 | 0.008 | 6110 | 48.9 | TSC M88 | Same as T3. |
| 7 | End mill, 3/8 3FL, square | EM-037-3F | 0.375 | 3 | Carbide, ZrN, finisher | ER20 | 1.25 | 1050 | 0.0025 | 10700 | 80 | Flood M08 | Wall finish: .650 deep max with .015 or less on the wall. Floor clean-up to .015 deep at same feed. Plunge 40 ipm. 40-2217 seal bore runs at its own proven values, not these. |
| 8 | Tap, 1/4-20 H3, spiral flute | TP-2520-SF | 0.25 | 3 | HSS-E, TiCN | Rigid tap ER20 | 2.00 | 65 |   | 1000 | 50 | Flood M08 | Rigid tap. Blind holes. |
| 9 | Tap, 3/8-16 H3, spiral point | TP-3716-SP | 0.375 | 3 | HSS-E, TiCN | Rigid tap ER20 | 2.40 | 80 |   | 800 | 50 | Flood M08 | Rigid tap. Through holes only. |
| 10 | Chamfer mill, 1/2 x 90 deg, .125 tip flat | CM-050-90 | 0.5 | 4 | Carbide, uncoated | ER20 | 1.50 | 1180 | 0.002 | 9000 | 72 | Flood M08 | Edge breaks to .030 in one pass. Plunge 40 ipm in air. Not center cutting. |
| Machine: Haas VF-4, asset VF4-2. 12,000 rpm spindle, CT40, 30+1 side-mount changer, 300 psi TSC. Travels X50 Y20 Z25. Balance: all holders above G2.5 at 12,000. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| VF2-1 (7,500 rpm, no TSC) has its own sheet. Do not use these values there. |   |   |   |   |   |   |   |   |   |   |   |   |   |

## VF4-2\_cycle\_log\_O02217\_2026-07-14.csv

[Open the file](inputs/VF4-2_cycle_log_O02217_2026-07-14.csv) · CSV table, 11 KB

| load | work\_order | station | seq | tool | section | start | elapsed\_s |
|---|---|---|---|---|---|---|---|
| 1 | WO 26-0713 |   | LOAD |   | UNLOAD / CLEAN / LOAD 4 BLANKS | 2026-07-14 15:22:10 | 575 |
| 1 | WO 26-0713 | 1 (G54) | 1 | T1 | FACE TOP | 2026-07-14 15:31:45 | 189.0 |
| 1 | WO 26-0713 | 1 (G54) | 2 | T2 | SPOT ALL HOLES | 2026-07-14 15:34:54 | 47.7 |
| 1 | WO 26-0713 | 1 (G54) | 3 | T3 | 8X BOLT HOLES THRU | 2026-07-14 15:35:41 | 92.7 |
| 1 | WO 26-0713 | 1 (G54) | 4 | T4 | ROUGH SEAL BORE | 2026-07-14 15:37:14 | 62.2 |
| 1 | WO 26-0713 | 1 (G54) | 5 | T5 | 4X 1/4-20 DRILL | 2026-07-14 15:38:16 | 47.7 |
| 1 | WO 26-0713 | 1 (G54) | 6 | T6 | 2X 3/8-16 DRILL | 2026-07-14 15:39:04 | 35.4 |
| 1 | WO 26-0713 | 1 (G54) | 7 | T4 | ROUGH LIGHTENING POCKETS | 2026-07-14 15:39:39 | 300.1 |
| 1 | WO 26-0713 | 1 (G54) | 8 | T7 | FINISH SEAL BORE AND POCKETS | 2026-07-14 15:44:39 | 218.0 |
| 1 | WO 26-0713 | 1 (G54) | 9 | T4 | 8X CBORE | 2026-07-14 15:48:17 | 82.4 |
| 1 | WO 26-0713 | 1 (G54) | M00 |   | OPERATOR STOP - BLOW CHIPS | 2026-07-14 15:49:40 | 68 |
| 1 | WO 26-0713 | 1 (G54) | 10 | T8 | TAP 4X 1/4-20 | 2026-07-14 15:50:48 | 31.8 |
| 1 | WO 26-0713 | 1 (G54) | 11 | T9 | TAP 2X 3/8-16 | 2026-07-14 15:51:20 | 28.0 |
| 1 | WO 26-0713 | 1 (G54) | 12 | T10 | BREAK EDGES | 2026-07-14 15:51:48 | 130.0 |
| 1 | WO 26-0713 | 2 (G55) | 1 | T1 | FACE TOP | 2026-07-14 15:53:58 | 188.9 |
| 1 | WO 26-0713 | 2 (G55) | 2 | T2 | SPOT ALL HOLES | 2026-07-14 15:57:06 | 47.3 |
| 1 | WO 26-0713 | 2 (G55) | 3 | T3 | 8X BOLT HOLES THRU | 2026-07-14 15:57:54 | 91.7 |
| 1 | WO 26-0713 | 2 (G55) | 4 | T4 | ROUGH SEAL BORE | 2026-07-14 15:59:25 | 63.9 |
| 1 | WO 26-0713 | 2 (G55) | 5 | T5 | 4X 1/4-20 DRILL | 2026-07-14 16:00:29 | 47.9 |
| 1 | WO 26-0713 | 2 (G55) | 6 | T6 | 2X 3/8-16 DRILL | 2026-07-14 16:01:17 | 35.9 |
| 1 | WO 26-0713 | 2 (G55) | 7 | T4 | ROUGH LIGHTENING POCKETS | 2026-07-14 16:01:53 | 301.9 |
| 1 | WO 26-0713 | 2 (G55) | 8 | T7 | FINISH SEAL BORE AND POCKETS | 2026-07-14 16:06:55 | 217.0 |
| 1 | WO 26-0713 | 2 (G55) | 9 | T4 | 8X CBORE | 2026-07-14 16:10:32 | 82.9 |
| 1 | WO 26-0713 | 2 (G55) | M00 |   | OPERATOR STOP - BLOW CHIPS | 2026-07-14 16:11:55 | 109 |
| 1 | WO 26-0713 | 2 (G55) | 10 | T8 | TAP 4X 1/4-20 | 2026-07-14 16:13:44 | 32.0 |
| 1 | WO 26-0713 | 2 (G55) | 11 | T9 | TAP 2X 3/8-16 | 2026-07-14 16:14:16 | 28.1 |
| 1 | WO 26-0713 | 2 (G55) | 12 | T10 | BREAK EDGES | 2026-07-14 16:14:44 | 131.6 |
| 1 | WO 26-0713 | 3 (G56) | 1 | T1 | FACE TOP | 2026-07-14 16:16:56 | 188.4 |
| 1 | WO 26-0713 | 3 (G56) | 2 | T2 | SPOT ALL HOLES | 2026-07-14 16:20:04 | 47.7 |
| 1 | WO 26-0713 | 3 (G56) | 3 | T3 | 8X BOLT HOLES THRU | 2026-07-14 16:20:52 | 92.1 |
| 1 | WO 26-0713 | 3 (G56) | 4 | T4 | ROUGH SEAL BORE | 2026-07-14 16:22:24 | 62.6 |
| 1 | WO 26-0713 | 3 (G56) | 5 | T5 | 4X 1/4-20 DRILL | 2026-07-14 16:23:26 | 47.2 |
| 1 | WO 26-0713 | 3 (G56) | 6 | T6 | 2X 3/8-16 DRILL | 2026-07-14 16:24:14 | 35.1 |
| 1 | WO 26-0713 | 3 (G56) | 7 | T4 | ROUGH LIGHTENING POCKETS | 2026-07-14 16:24:49 | 298.9 |
| 1 | WO 26-0713 | 3 (G56) | 8 | T7 | FINISH SEAL BORE AND POCKETS | 2026-07-14 16:29:48 | 219.7 |
| 1 | WO 26-0713 | 3 (G56) | 9 | T4 | 8X CBORE | 2026-07-14 16:33:27 | 83.4 |
| 1 | WO 26-0713 | 3 (G56) | M00 |   | OPERATOR STOP - BLOW CHIPS | 2026-07-14 16:34:51 | 92 |
| 1 | WO 26-0713 | 3 (G56) | 10 | T8 | TAP 4X 1/4-20 | 2026-07-14 16:36:23 | 31.9 |
| 1 | WO 26-0713 | 3 (G56) | 11 | T9 | TAP 2X 3/8-16 | 2026-07-14 16:36:55 | 27.7 |
| 1 | WO 26-0713 | 3 (G56) | 12 | T10 | BREAK EDGES | 2026-07-14 16:37:22 | 131.4 |
| 1 | WO 26-0713 | 4 (G57) | 1 | T1 | FACE TOP | 2026-07-14 16:39:34 | 191.9 |
| 1 | WO 26-0713 | 4 (G57) | 2 | T2 | SPOT ALL HOLES | 2026-07-14 16:42:46 | 47.2 |
| 1 | WO 26-0713 | 4 (G57) | 3 | T3 | 8X BOLT HOLES THRU | 2026-07-14 16:43:33 | 91.9 |
| 1 | WO 26-0713 | 4 (G57) | 4 | T4 | ROUGH SEAL BORE | 2026-07-14 16:45:05 | 64.1 |
| 1 | WO 26-0713 | 4 (G57) | 5 | T5 | 4X 1/4-20 DRILL | 2026-07-14 16:46:09 | 47.4 |
| 1 | WO 26-0713 | 4 (G57) | 6 | T6 | 2X 3/8-16 DRILL | 2026-07-14 16:46:56 | 34.5 |
| 1 | WO 26-0713 | 4 (G57) | 7 | T4 | ROUGH LIGHTENING POCKETS | 2026-07-14 16:47:31 | 300.9 |
| 1 | WO 26-0713 | 4 (G57) | 8 | T7 | FINISH SEAL BORE AND POCKETS | 2026-07-14 16:52:32 | 218.5 |
| 1 | WO 26-0713 | 4 (G57) | 9 | T4 | 8X CBORE | 2026-07-14 16:56:10 | 83.3 |
| 1 | WO 26-0713 | 4 (G57) | M00 |   | OPERATOR STOP - BLOW CHIPS | 2026-07-14 16:57:33 | 52 |
| 1 | WO 26-0713 | 4 (G57) | 10 | T8 | TAP 4X 1/4-20 | 2026-07-14 16:58:25 | 31.6 |
| 1 | WO 26-0713 | 4 (G57) | 11 | T9 | TAP 2X 3/8-16 | 2026-07-14 16:58:57 | 28.1 |
| 1 | WO 26-0713 | 4 (G57) | 12 | T10 | BREAK EDGES | 2026-07-14 16:59:25 | 132.6 |
| 2 | WO 26-0713 |   | LOAD |   | UNLOAD / CLEAN / LOAD 4 BLANKS | 2026-07-14 17:01:38 | 610 |
| 2 | WO 26-0713 | 1 (G54) | 1 | T1 | FACE TOP | 2026-07-14 17:11:48 | 188.6 |
| 2 | WO 26-0713 | 1 (G54) | 2 | T2 | SPOT ALL HOLES | 2026-07-14 17:14:56 | 48.2 |
| 2 | WO 26-0713 | 1 (G54) | 3 | T3 | 8X BOLT HOLES THRU | 2026-07-14 17:15:45 | 91.2 |
| 2 | WO 26-0713 | 1 (G54) | 4 | T4 | ROUGH SEAL BORE | 2026-07-14 17:17:16 | 62.8 |
| 2 | WO 26-0713 | 1 (G54) | 5 | T5 | 4X 1/4-20 DRILL | 2026-07-14 17:18:19 | 47.9 |

… (100 more rows in the original file)
