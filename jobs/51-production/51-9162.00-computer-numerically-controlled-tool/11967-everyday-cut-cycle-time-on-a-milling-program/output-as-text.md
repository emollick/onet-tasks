# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 40-2217\_OP20\_setup\_RevD.xlsx

[Open the file](output/40-2217_OP20_setup_RevD.xlsx) · Excel workbook, 13 KB

**Sheet: Setup**

| AGASSIZ ROPEWAY SUPPLY, INC.   CNC SETUP SHEET |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Part |   | 40-2217 Bearing Retainer, 12 in Sheave |   |   | Program |   | O02217 Rev D (NOT PROVED) |   |   |
| Operation |   | Op 20, mill complete |   |   | Machine |   | VF4-2 (Haas VF-4) |   |   |
| Drawing |   | 40-2217 Rev B |   |   | Setup sheet |   | Rev D, 08/20/2026, W. Campbell |   |   |
| Material |   | 6061-T651 |   |   | Fixture |   | F-0388, 4 stations in X, 11.500 pitch |   |   |
| Blank |   | 8.000 OD x 2.000 bore, turned (Op 10). 1.030 +/-.005 thick per ECN 25-118, 02/2025. Was 1.150. |   |   | Parts per load |   | 4 |   |   |
| WORK OFFSETS |   |   |   |   |   |   |   |   |   |
| Offset | Where | X shift | X0 Y0: indicate 2.000 bore. Z0: finished top face, 1.000 above nest. |   |   |   |   |   |   |
| G54 | Station 1 (left) | 0 | ID expanding clamp in the 2.000 bore. Top of clamp at Z-.650. Nothing on the fixture stands above the parts. |   |   |   |   |   |   |
| G55 | Station 2 | 11.5 | Nest relieved to Z-1.350 under the bolt holes and jack screw holes. |   |   |   |   |   |   |
| G56 | Station 3 | 23 | Z1.000 minimum between stations. Z.100 between features on one part. |   |   |   |   |   |   |
| G57 | Station 4 (right) | 34.5 |   |   |   |   |   |   |   |
| TOOLS |   |   |   |   |   |   |   |   |   |
| T | Tool | Crib no. | Holder | Stickout | H | D | RPM | Feed (ipm) | Min per load |
| 1 | 3.00 face mill, 5 insert<br>Face top, one pass at Z0 | FM-300-05 | CT40 shell mill | 3.10 | 1 |   | 3180 | 95 | 2.2 |
| 2 | 1/2 x 90 spot drill<br>Chamfer the 6 tapped holes, after drilling | SD-050-90 | ER20 | 1.60 | 2 |   | 6000 | 36 | 0.5 |
| 3 | 13/32 drill, carbide, TSC<br>8X bolt hole thru, no peck | DC-4062-5X | ER32 sealed | 3.00 | 3 |   | 4700 | 47 | 1.3 |
| 4 | 1/2 3FL end mill, 1 call per load<br>Rough seal bore and pockets F110, ramp F55. 8X counterbore F45. Plunge F40 | EM-050-3A | ER32 | 1.50 | 4 |   | 9170 | 110 | 7 |
| 5 | No. 7 drill, carbide, TSC<br>4X 1/4-20 tap drill, no peck | DC-2010-5X | ER20 sealed | 2.10 | 5 |   | 7600 | 45.6 | 0.6 |
| 6 | 5/16 drill, carbide, TSC<br>2X 3/8-16 tap drill thru, no peck | DC-3125-5X | ER20 sealed | 2.60 | 6 |   | 6110 | 48.9 | 0.6 |
| 7 | 3/8 3FL end mill<br>Finish seal bore (S7500 F18, locked), then pockets (S10700 F80) | EM-037-3F | ER20 | 1.25 | 7 | 7 | 7500<br>10700 | 18<br>80 | 8.4 |
| 8 | 1/4-20 tap<br>4X tap, blind | TP-2520-SF | Rigid tap ER20 | 2.00 | 8 |   | 1000 | 50 | 0.9 |
| 9 | 3/8-16 tap<br>2X tap thru | TP-3716-SP | Rigid tap ER20 | 2.40 | 9 |   | 800 | 50 | 0.8 |
| 10 | 1/2 x 90 chamfer mill<br>Break edges .020: OD, seal bore, pockets, counterbores | CM-050-90 | ER20 | 1.50 | 10 |   | 9000 | 72 | 5 |
| Machine time per load, est. per PS-104 sec. 7 (min) |   |   |   |   |   |   |   |   | 27.3 |
| STOPS AND NOTES |   |   |   |   |   |   |   |   |   |
| 1. One M00 per load, after T10 and before T8. Blow chips out of all 24 tap holes (6 per part, 4 parts) before the taps. |   |   |   |   |   |   |   |   |   |
| 2. M01 after every tool. Optional stop on for first piece, off after. |   |   |   |   |   |   |   |   |   |
| 3. D07 is wear only. Start at 0.000 and adjust to hold the 3.000 seal bore. The seal bore block in T7 is locked. Do not edit. |   |   |   |   |   |   |   |   |   |
| 4. First piece: check seal bore diameter, seal bore depth, flatness of top face, go/no-go on all 6 threads. |   |   |   |   |   |   |   |   |   |
| New in Rev D, check too: pocket depth .625, counterbore .625 x .390, edge break on tapped holes (T2) and all other top edges (T10). |   |   |   |   |   |   |   |   |   |
| 5. Tools T1 to T10 are standing tools in VF4-2. Other jobs use the same pockets and offsets. |   |   |   |   |   |   |   |   |   |
| 6. Run order: T1, T3, T5, T6, T2, T4, T7, T10, M00, T8, T9. Restart at the N number for the tool: N100 = T1, N200 = T2, up to N1000 = T10. |   |   |   |   |   |   |   |   |   |
| 7. T3, T5 and T6 are the coolant-thru carbide drills (DC numbers). TSC only, not on flood. Not for the old HSS drills. |   |   |   |   |   |   |   |   |   |
| 8. One facing pass, set for the 1.030 +/-.005 blank (.025 to .035 comes off). |   |   |   |   |   |   |   |   |   |
| REVISIONS |   |   |   |   |   |   |   |   |   |
| Rev | Change | Date | By |   |   |   |   |   |   |
| A | New, 1-up on VF2-1 | 03/14/2017 | B. Holmes |   |   |   |   |   |   |
| B | Seal bore finish per drawing Rev B | 10/02/2019 | B. Holmes |   |   |   |   |   |   |
| C | Moved to VF4-2, 4-up on F-0388. Blank note added 02/2025 | 06/19/2024 | A. Larson |   |   |   |   |   |   |
| D | Cycle time rework for VF4-2. One call per tool for all 4 parts, one facing pass, TSC drills with no peck, crib data Issue 7. Seal bore block not changed. NOT PROVED | 08/20/2026 | W. Campbell |   |   |   |   |   |   |

**Sheet: Time per load**

| 40-2217 OP 20, O02217 REV D. MACHINE TIME PER LOAD OF 4, PS-104 SEC. 7 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From the programmed moves: path / feed, rapids at 800 ipm, 8 s per tool change, 3 s per M88, tap in and out plus 0.5 s per hole. M00, load and unload not counted. |   |   |   |   |   |   |   |   |   |   |
| T | Work | Cutting (s) | Tapping (s) | Rapid (s) | Tool change (s) | TSC on (s) | Total (s) | Rev D min | Rev C min (sheet) | July log min (Rev C) |
| 1 | Face top | 123 | 0 | 3.5 | 8 | 0 | 134.5 | 2.2417 | 12.3 | 12.61 |
| 2 | Chamfer tapped holes | 10.4 | 0 | 12.3 | 8 | 0 | 30.7 | 0.5117 | 3 | 3.16 |
| 3 | Bolt holes | 51.5 | 0 | 14 | 8 | 3 | 76.5 | 1.275 | 6 | 6.14 |
| 4 | Rough bore, pockets, counterbores | 390.6 | 0 | 19 | 8 | 0 | 417.6 | 6.96 | 29 | 29.81 |
| 5 | 1/4-20 tap drill | 17.3 | 0 | 9.2 | 8 | 3 | 37.5 | 0.625 | 3.1 | 3.16 |
| 6 | 3/8-16 tap drill | 12.1 | 0 | 9.9 | 8 | 3 | 33 | 0.55 | 2.2 | 2.35 |
| 7 | Finish seal bore and pockets | 479.6 | 0 | 16 | 8 | 0 | 503.6 | 8.3933 | 14.2 | 14.5 |
| 8 | Tap 1/4-20 | 0 | 37.2 | 8.1 | 8 | 0 | 53.3 | 0.8883 | 2 | 2.1 |
| 9 | Tap 3/8-16 | 0 | 29.9 | 9.1 | 8 | 0 | 47 | 0.7833 | 1.8 | 1.88 |
| 10 | Break edges | 275.1 | 0 | 18.5 | 8 | 0 | 301.6 | 5.0267 | 8.5 | 8.76 |
|   | Total | 1359.6 | 67.1 | 119.6 | 80 | 9 | 1635.3 | 27.255 | 82.1 | 84.47 |
| 72 LOADS (288 PARTS) |   |   |   |   |   |   |   |   |   |   |
|   |   | Min per load | Hours, 72 loads | From |   |   |   |   |   |   |
|   | Machine time | 27.3 | 32.76 | Program, PS-104 sec. 7 |   |   |   |   |   |   |
|   | Unload, clean, load 4 blanks | 10 | 12 | July log, average of 3 loads |   |   |   |   |   |   |
|   | One chip stop, 4 parts | 2 | 2.4 | ALLOWANCE, not measured. July: 1.3 min per part |   |   |   |   |   |   |
|   | Total | 39.3 | 47.16 |   |   |   |   |   |   |   |

## O02217\_D.nc

[Open the file](output/O02217_D.nc) · machine code (G-code), 18 KB

```
%
O02217 (40-2217 BRG RETAINER OP20 4-UP)
(PART 40-2217 BEARING RETAINER, 12 IN SHEAVE  DWG REV B)
(OP 20 MILL COMPLETE FROM TURNED BLANK)
(MACHINE VF4-2  FIXTURE F-0388 4 STATIONS)
(MATL 6061-T651)
(G54 STATION 1 LEFT   G55 STATION 2   G56 STATION 3   G57 STATION 4 RIGHT)
(X0 Y0 CL BORE   Z0 FINISHED TOP FACE)
(REV A  03-14-2017  B HOLMES  NEW, 1-UP ON VF2-1)
(REV B  10-02-2019  B HOLMES  SEAL BORE FINISH PER DWG REV B)
(REV C  06-19-2024  A LARSON  MOVED TO VF4-2, 4-UP ON F-0388)
(REV D  08-20-2026  W CAMPBELL  NOT PROVED.  CYCLE TIME. 1 CALL PER TOOL, CRIB ISSUE 7 DATA)
( - TOOLS IN RUN ORDER - )
(T1  3.0 FACE MILL 5 INS         N100)
(T3  13/32 CARBIDE DRILL, TSC    N300)
(T5  NO 7 CARBIDE DRILL, TSC     N500)
(T6  5/16 CARBIDE DRILL, TSC     N600)
(T2  1/2 90 DEG SPOT DRILL       N200)
(T4  1/2 3FL EM ROUGH            N400)
(T7  3/8 3FL EM FINISH           N700)
(T10 1/2 90 DEG CHAMFER MILL     N1000)
(M00 BLOW CHIPS, ALL 4 PARTS)
(T8  1/4-20 TAP                  N800)
(T9  3/8-16 TAP                  N900)
(RESTART AT ANY N NUMBER ABOVE)
G00 G17 G20 G40 G49 G80 G90
N100 (T1 3.0 FACE MILL - FACE TOP, ONE PASS AT Z0)
T1 M06
G00 G17 G40 G49 G80 G90
G54 G00 X-4.85 Y3. S3180 M03
G43 H01 Z1. M08
(STATION 1)
G54
M97 P5010
(STATION 2)
G55
M97 P5010
(STATION 3)
G56
M97 P5010
(STATION 4)
G57
M97 P5010
M09
G53 G00 Z0.
M01
N300 (T3 13/32 CARBIDE DRILL TSC - 8X BOLT HOLES THRU)
T3 M06
G00 G17 G40 G49 G80 G90
G54 G00 X3.5 Y0. S4700 M03
G43 H03 Z1. M88
(STATION 1)
G54
M97 P5030
(STATION 2)
G55
M97 P5030
(STATION 3)
G56
M97 P5030
(STATION 4)
G57
M97 P5030
M89
G53 G00 Z0.
M01
N500 (T5 NO 7 CARBIDE DRILL TSC - 4X 1/4-20 TAP DRILL)
T5 M06
G00 G17 G40 G49 G80 G90
G54 G00 X1.2728 Y1.2728 S7600 M03
G43 H05 Z1. M88
(STATION 1)
G54
M97 P5050
(STATION 2)
G55
M97 P5050
(STATION 3)
G56
M97 P5050
(STATION 4)
G57
M97 P5050
M89
G53 G00 Z0.
M01
N600 (T6 5/16 CARBIDE DRILL TSC - 2X 3/8-16 TAP DRILL THRU)
T6 M06
G00 G17 G40 G49 G80 G90
G54 G00 X3.2336 Y1.3394 S6110 M03
G43 H06 Z1. M88
(STATION 1)
G54
M97 P5060
(STATION 2)
G55
M97 P5060
(STATION 3)
G56
M97 P5060
(STATION 4)
G57
M97 P5060
M89
G53 G00 Z0.
M01
N200 (T2 1/2 SPOT DRILL - CHAMFER THE 6 TAP DRILLED HOLES)
T2 M06
G00 G17 G40 G49 G80 G90
G54 G00 X1.2728 Y1.2728 S6000 M03
G43 H02 Z1. M08
(STATION 1)
G54
M97 P5020
(STATION 2)
G55
M97 P5020
(STATION 3)
G56
M97 P5020
(STATION 4)
G57
M97 P5020
M09
G53 G00 Z0.
M01
N400 (T4 1/2 EM - ROUGH SEAL BORE, ROUGH 6X POCKETS, 8X COUNTERBORE)
T4 M06
G00 G17 G40 G49 G80 G90
G54 G00 X.65 Y0. S9170 M03
G43 H04 Z1. M08
(STATION 1)
G54
M97 P5040
(STATION 2)
G55
M97 P5040
(STATION 3)
G56
M97 P5040
(STATION 4)
G57
M97 P5040
M09
G53 G00 Z0.
M01
N700 (T7 3/8 EM - FINISH SEAL BORE, THEN FINISH 6X POCKETS)
T7 M06
G00 G17 G40 G49 G80 G90
(SEAL BORES FIRST, ALL 4 STATIONS, LOCKED S7500)
G54 G00 X1. Y0. S7500 M03
G43 H07 Z1. M08
(STATION 1)
G54
M97 P5070
(STATION 2)
G55
M97 P5070
(STATION 3)
G56
M97 P5070
(STATION 4)
G57
M97 P5070
(POCKETS, ALL 4 STATIONS, S10700)
G54 G00 X2.4348 Y-.6689 S10700 M03
(STATION 1)
G54
M97 P5075
(STATION 2)
G55
M97 P5075
(STATION 3)
G56
M97 P5075
(STATION 4)
G57
M97 P5075
M09
G53 G00 Z0.
M01
N1000 (T10 CHAMFER MILL - BREAK EDGES .020)
T10 M06
G00 G17 G40 G49 G80 G90
G54 G00 X4.35 Y0. S9000 M03
G43 H10 Z1. M08
(STATION 1)
G54
M97 P5100
(STATION 2)
G55
M97 P5100
(STATION 3)
G56
M97 P5100
(STATION 4)
G57
M97 P5100
M09
G53 G00 Z0.
M05
M01
M00 (BLOW CHIPS OUT OF ALL 24 TAP HOLES, 4 PARTS, BEFORE TAPPING)
N800 (T8 1/4-20 TAP - 4X BLIND)
T8 M06
G00 G17 G40 G49 G80 G90
G54 G00 X1.2728 Y1.2728 S1000 M03
G43 H08 Z1. M08
(STATION 1)
G54
M97 P5080
(STATION 2)
G55
M97 P5080
(STATION 3)
G56
M97 P5080
(STATION 4)
G57
M97 P5080
M09
G53 G00 Z0.
M01
N900 (T9 3/8-16 TAP - 2X THRU)
T9 M06
G00 G17 G40 G49 G80 G90
G54 G00 X3.2336 Y1.3394 S800 M03
G43 H09 Z1. M08
(STATION 1)
G54
M97 P5090
(STATION 2)
G55
M97 P5090
(STATION 3)
G56
M97 P5090
(STATION 4)
G57
M97 P5090
M09
G53 G00 Z0.
M01
(TABLE FORWARD TO UNLOAD)
G00 G17 G40 G49 G80 G90
G53 G00 Y0.
M30
( - ONE STATION SUBPROGRAMS BELOW. CALLED BY M97. DO NOT START HERE - )
N5010 (FACE TOP, 1 PART. BLANK TOP IS .025 TO .035 ABOVE Z0)
G00 X-4.85 Y3.
G00 Z.2
G01 Z0. F30.
X4.85 F95.
X5.6 Y1.
X-5.6
Y-1.
X5.6
X4.85 Y-3.
X-4.85
G00 Z1.
M99
N5030 (8X BOLT HOLES THRU, 1 PART)
G99 G81 X3.5 Y0. Z-1.16 R.1 F47.
X2.4749 Y2.4749
X0. Y3.5
X-2.4749 Y2.4749
X-3.5 Y0.
X-2.4749 Y-2.4749
X0. Y-3.5
X2.4749 Y-2.4749
G80
G00 Z1.
M99
N5050 (4X 1/4-20 TAP DRILL, 1 PART)
G99 G81 X1.2728 Y1.2728 Z-.72 R.1 F45.6
X-1.2728 Y1.2728
X-1.2728 Y-1.2728
X1.2728 Y-1.2728
G80
G00 Z1.
M99
N5060 (2X 3/8-16 TAP DRILL THRU, 1 PART)
G99 G81 X3.2336 Y1.3394 Z-1.13 R.1 F48.9
X-3.2336 Y-1.3394
G80
G00 Z1.
M99
N5020 (CHAMFER TAPPED HOLES, 1 PART. T10 DOES NOT DO THESE)
(4X 1/4-20, .28 DIA)
G99 G81 X1.2728 Y1.2728 Z-.14 R.1 F36.
X-1.2728 Y1.2728
X-1.2728 Y-1.2728
X1.2728 Y-1.2728
G80
(2X 3/8-16, .40 DIA)
G99 G81 X3.2336 Y1.3394 Z-.2 R.1 F36.
X-3.2336 Y-1.3394
G80
G00 Z1.
M99
N5040 (T4 ROUGH, 1 PART)
(ROUGH SEAL BORE TO 2.980 X .490 DEEP, STOCK FOR LOCKED T7 BLOCK)
G00 X.65 Y0.
G00 Z.1
G01 Z-.245 F40.
G03 X1.24 Y0. I.295 J0. F110.
G03 X1.24 Y0. I-1.24 J0.
G03 X.65 Y0. I-.295 J0.
G01 Z-.49 F40.
G03 X1.24 Y0. I.295 J0. F110.
G03 X1.24 Y0. I-1.24 J0.
G03 X.65 Y0. I-.295 J0.
G00 Z.1
(ROUGH 6X POCKETS TO .615 DEEP, .010 ON WALLS, 2 LEVELS)
(POCKET 1)
G00 X2.4348 Y-.6689
G01 Z.01 F40.
G03 X2.4348 Y.6689 I-2.4348 J.6689 Z-.1488 F55.
G02 X2.4348 Y-.6689 I-2.4348 J-.6689 Z-.3075
G03 X2.4348 Y.6689 I-2.4348 J.6689 F110.
G01 X2.5864 Y.7394
G01 X2.2777 Y.6178
G02 X2.2777 Y-.6178 I-2.2777 J-.6178
G01 X2.5864 Y-.7394
G03 X2.5864 Y.7394 I-2.5864 J.7394
G01 X2.4348 Y.6689
G02 X2.4348 Y-.6689 I-2.4348 J-.6689 Z-.4613 F55.
G03 X2.4348 Y.6689 I-2.4348 J.6689 Z-.615
G02 X2.4348 Y-.6689 I-2.4348 J-.6689 F110.
G01 X2.5864 Y-.7394
G03 X2.5864 Y.7394 I-2.5864 J.7394
G01 X2.2777 Y.6178
G02 X2.2777 Y-.6178 I-2.2777 J-.6178
G01 X2.5864 Y-.7394
G00 Z.1
(POCKET 2)
G00 X1.7967 Y1.7741
G01 Z.01 F40.
G03 X.6381 Y2.443 I-1.7967 J-1.7741 Z-.1488 F55.
G02 X1.7967 Y1.7741 I-.6381 J-2.443 Z-.3075
G03 X.6381 Y2.443 I-1.7967 J-1.7741 F110.
G01 X.6529 Y2.6096
G01 X.6039 Y2.2814
G02 X1.6739 Y1.6637 I-.6039 J-2.2814
G01 X1.9335 Y1.8702
G03 X.6529 Y2.6096 I-1.9335 J-1.8702
G01 X.6381 Y2.443
G02 X1.7967 Y1.7741 I-.6381 J-2.443 Z-.4613 F55.
G03 X.6381 Y2.443 I-1.7967 J-1.7741 Z-.615
G02 X1.7967 Y1.7741 I-.6381 J-2.443 F110.
G01 X1.9335 Y1.8702
G03 X.6529 Y2.6096 I-1.9335 J-1.8702
G01 X.6039 Y2.2814
G02 X1.6739 Y1.6637 I-.6039 J-2.2814
G01 X1.9335 Y1.8702
G00 Z.1
(POCKET 3)
G00 X-.6381 Y2.443
G01 Z.01 F40.
G03 X-1.7967 Y1.7741 I.6381 J-2.443 Z-.1488 F55.
G02 X-.6381 Y2.443 I1.7967 J-1.7741 Z-.3075
G03 X-1.7967 Y1.7741 I.6381 J-2.443 F110.
G01 X-1.9335 Y1.8702
G01 X-1.6739 Y1.6637
G02 X-.6039 Y2.2814 I1.6739 J-1.6637
G01 X-.6529 Y2.6096
G03 X-1.9335 Y1.8702 I.6529 J-2.6096
G01 X-1.7967 Y1.7741
G02 X-.6381 Y2.443 I1.7967 J-1.7741 Z-.4613 F55.
G03 X-1.7967 Y1.7741 I.6381 J-2.443 Z-.615
G02 X-.6381 Y2.443 I1.7967 J-1.7741 F110.
G01 X-.6529 Y2.6096
G03 X-1.9335 Y1.8702 I.6529 J-2.6096
G01 X-1.6739 Y1.6637
G02 X-.6039 Y2.2814 I1.6739 J-1.6637
G01 X-.6529 Y2.6096
G00 Z.1
(POCKET 4)
G00 X-2.4348 Y.6689
G01 Z.01 F40.
G03 X-2.4348 Y-.6689 I2.4348 J-.6689 Z-.1488 F55.
G02 X-2.4348 Y.6689 I2.4348 J.6689 Z-.3075
G03 X-2.4348 Y-.6689 I2.4348 J-.6689 F110.
G01 X-2.5864 Y-.7394
G01 X-2.2777 Y-.6178
G02 X-2.2777 Y.6178 I2.2777 J.6178
G01 X-2.5864 Y.7394
G03 X-2.5864 Y-.7394 I2.5864 J-.7394
G01 X-2.4348 Y-.6689
G02 X-2.4348 Y.6689 I2.4348 J.6689 Z-.4613 F55.
G03 X-2.4348 Y-.6689 I2.4348 J-.6689 Z-.615
G02 X-2.4348 Y.6689 I2.4348 J.6689 F110.
G01 X-2.5864 Y.7394
G03 X-2.5864 Y-.7394 I2.5864 J-.7394
G01 X-2.2777 Y-.6178
G02 X-2.2777 Y.6178 I2.2777 J.6178
G01 X-2.5864 Y.7394
G00 Z.1
(POCKET 5)
G00 X-1.7967 Y-1.7741
G01 Z.01 F40.
G03 X-.6381 Y-2.443 I1.7967 J1.7741 Z-.1488 F55.
G02 X-1.7967 Y-1.7741 I.6381 J2.443 Z-.3075
G03 X-.6381 Y-2.443 I1.7967 J1.7741 F110.
G01 X-.6529 Y-2.6096
G01 X-.6039 Y-2.2814
G02 X-1.6739 Y-1.6637 I.6039 J2.2814
G01 X-1.9335 Y-1.8702
G03 X-.6529 Y-2.6096 I1.9335 J1.8702
G01 X-.6381 Y-2.443
G02 X-1.7967 Y-1.7741 I.6381 J2.443 Z-.4613 F55.
G03 X-.6381 Y-2.443 I1.7967 J1.7741 Z-.615
G02 X-1.7967 Y-1.7741 I.6381 J2.443 F110.
G01 X-1.9335 Y-1.8702
G03 X-.6529 Y-2.6096 I1.9335 J1.8702
G01 X-.6039 Y-2.2814
G02 X-1.6739 Y-1.6637 I.6039 J2.2814
G01 X-1.9335 Y-1.8702
G00 Z.1
(POCKET 6)
G00 X.6381 Y-2.443
G01 Z.01 F40.
G03 X1.7967 Y-1.7741 I-.6381 J2.443 Z-.1488 F55.
G02 X.6381 Y-2.443 I-1.7967 J1.7741 Z-.3075
G03 X1.7967 Y-1.7741 I-.6381 J2.443 F110.
G01 X1.9335 Y-1.8702
G01 X1.6739 Y-1.6637
G02 X.6039 Y-2.2814 I-1.6739 J1.6637
G01 X.6529 Y-2.6096
G03 X1.9335 Y-1.8702 I-.6529 J2.6096
G01 X1.7967 Y-1.7741
G02 X.6381 Y-2.443 I-1.7967 J1.7741 Z-.4613 F55.
G03 X1.7967 Y-1.7741 I-.6381 J2.443 Z-.615
G02 X.6381 Y-2.443 I-1.7967 J1.7741 F110.
G01 X.6529 Y-2.6096
G03 X1.9335 Y-1.8702 I-.6529 J2.6096
G01 X1.6739 Y-1.6637
G02 X.6039 Y-2.2814 I-1.6739 J1.6637
G01 X.6529 Y-2.6096
G00 Z.1
(8X COUNTERBORE .625 DIA X .390 DEEP)
G00 X3.5 Y0.
G01 Z-.195 F40.
G01 X3.5625 F45.
G03 X3.5625 Y0. I-.0625 J0.
G01 X3.5
G01 Z-.39 F40.
G01 X3.5625 F45.
G03 X3.5625 Y0. I-.0625 J0.
G01 X3.5
G00 Z.1
G00 X2.4749 Y2.4749
G01 Z-.195 F40.
G01 X2.5374 F45.
G03 X2.5374 Y2.4749 I-.0625 J0.
G01 X2.4749
G01 Z-.39 F40.
G01 X2.5374 F45.
G03 X2.5374 Y2.4749 I-.0625 J0.
G01 X2.4749
G00 Z.1
G00 X0. Y3.5
G01 Z-.195 F40.
G01 X.0625 F45.
G03 X.0625 Y3.5 I-.0625 J0.
G01 X0.
G01 Z-.39 F40.
G01 X.0625 F45.
G03 X.0625 Y3.5 I-.0625 J0.
G01 X0.
G00 Z.1
G00 X-2.4749 Y2.4749
G01 Z-.195 F40.
G01 X-2.4124 F45.
G03 X-2.4124 Y2.4749 I-.0625 J0.
G01 X-2.4749
G01 Z-.39 F40.
G01 X-2.4124 F45.
G03 X-2.4124 Y2.4749 I-.0625 J0.
G01 X-2.4749
G00 Z.1
G00 X-3.5 Y0.
G01 Z-.195 F40.
G01 X-3.4375 F45.
G03 X-3.4375 Y0. I-.0625 J0.
G01 X-3.5
G01 Z-.39 F40.
G01 X-3.4375 F45.
G03 X-3.4375 Y0. I-.0625 J0.
G01 X-3.5
G00 Z.1
G00 X-2.4749 Y-2.4749
G01 Z-.195 F40.
G01 X-2.4124 F45.
G03 X-2.4124 Y-2.4749 I-.0625 J0.
G01 X-2.4749
G01 Z-.39 F40.
G01 X-2.4124 F45.
G03 X-2.4124 Y-2.4749 I-.0625 J0.
G01 X-2.4749
G00 Z.1
G00 X0. Y-3.5
G01 Z-.195 F40.
G01 X.0625 F45.
G03 X.0625 Y-3.5 I-.0625 J0.
G01 X0.
G01 Z-.39 F40.
G01 X.0625 F45.
G03 X.0625 Y-3.5 I-.0625 J0.
G01 X0.
G00 Z.1
G00 X2.4749 Y-2.4749
G01 Z-.195 F40.
G01 X2.5374 F45.
G03 X2.5374 Y-2.4749 I-.0625 J0.
G01 X2.4749
G01 Z-.39 F40.
G01 X2.5374 F45.
G03 X2.5374 Y-2.4749 I-.0625 J0.
G01 X2.4749
G00 Z1.
M99
N5070 (T7 SEAL BORE, 1 PART. LOCKED BY QUALITY. DO NOT EDIT)
(SEAL BORE FINISH 3.000 DIA)
G00 X1. Y0.
G00 Z.1
G01 Z-.5 F15.
X1.15 F18.
G03 X1.15 Y0. I-1.15 J0.
G01 G41 D07 X1.1625 Y-.15
G03 X1.3125 Y0. I0. J.15
G03 X1.3125 Y0. I-1.3125 J0.
G03 X1.3125 Y0. I-1.3125 J0.
G03 X1.1625 Y.15 I-.15 J0.
G01 G40 X1. Y0.
G00 Z1.
(END SEAL BORE FINISH)
M99
N5075 (T7 FINISH 6X POCKETS, 1 PART)
(POCKET 1)
G00 X2.4348 Y-.6689
G00 Z.1
G01 Z-.625 F40.
G03 X2.4348 Y.6689 I-2.4348 J.6689 F80.
G01 X2.6625 Y-.1
G03 X2.7625 Y0. I0. J.1
G03 X2.653 Y.7701 I-2.7625 J0.
G03 X2.5701 Y.8108 I-.06 J-.0174
G01 X2.2428 Y.6819
G03 X2.2054 Y.6072 I.0229 J-.0581
G02 X2.2054 Y-.6072 I-2.2054 J-.6072
G03 X2.2428 Y-.6819 I.0603 J-.0166
G01 X2.5701 Y-.8108
G03 X2.653 Y-.7701 I.0229 J.0581
G03 X2.7625 Y0. I-2.653 J.7701
G03 X2.6625 Y.1 I-.1 J0.
G00 Z.1
(POCKET 2)
G00 X1.7967 Y1.7741
G01 Z-.625 F40.
G03 X.6381 Y2.443 I-1.7967 J-1.7741 F80.
G01 X1.4179 Y2.2558
G03 X1.3813 Y2.3924 I-.0866 J.05
G03 X.6595 Y2.6826 I-1.3813 J-2.3924
G03 X.5828 Y2.6312 I-.0149 J-.0607

… (the rest is in the original file)
```
