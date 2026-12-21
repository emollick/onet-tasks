# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## O04127\_B.nc

[Open the file](output/O04127_B.nc) · machine code (G-code), 10 KB

```
%
O04127 (SW-8-211-U STAR WHEEL 2-UP)
(SHOREHAM CHANGE PARTS  MINNEAPOLIS)
(REV A  03-09-26  KH  RELEASED FOR FIRST PIECE)
(REV B  03-13-26  LM  FIXES FROM FIRST PIECE RUN 03-12-26)
(B1  T2 T3 DRILLS G73 TO G83 FULL RETRACT. STRINGS WOUND ON THE DRILL)
(B2  T2 Z-.85 TO Z-.89, T3 Z-.84 TO Z-.883. LIP LEFT AT HOLE BOTTOMS.)
(B2  FULL DIA NOW .020 PAST THICKEST BLANK. BLANKS .768 TO .785)
(B3  T5 HUB, WINDOWS, LAST PROFILE PASS Z-.77 TO Z-.805. SKIN LEFT)
(B4  T5 S8000 TO S5600, F20 F40 F60 TO F26 F52 F78. CHIPS MELTED,)
(B4  RAN CLEAN AT 70/130 OVERRIDE. KNOBS GO BACK TO 100)
(B5  T6 S8000 TO S5600, F20 F50 TO F26 F65. SAME RPM AND THIN CHIP)
(B5  AS T5 HAD, T6 NOT RUN YET)
(B6  Z2. FIRST APPROACH AND EVERY G54-G55 MOVE, ALL TOOLS. T5 HIT C5)
(B6  CROSSING AT Z.1, T6 HAD THE SAME MOVE)
(B7  4 TABS PER WHEEL ON T5 LAST PROFILE PASS, NEW SUB N7100.)
(B7  WHEEL LET GO AND GOUGED PKT 3. TABS ON LANDS ONLY, PKT 1-2 3-4)
(B7  5-6 7-8, .300 WIDE, TAB TOP Z-.711, .057 TO .074 THICK)
(B8  HUB FINISH PATH 3.000 TO 3.0068 DIA. BORES RESTED AT 2.9943,)
(B8  AIM 3.001. D05 NOT CHANGED, POCKETS ARE GOOD)
(B9  T6 HUB CHAMFER PATH FOLLOWS B8 BORE, KEEPS .030)
(HAAS VF-4  USE SETUP SHEET O04127 SAME REV)
(BLANK 12.0 X 23.5 X 3/4 NATURAL UHMW SHEET)
(G54 = CENTER WHEEL 1   G55 = CENTER WHEEL 2   11.500 APART IN X)
(Z0 = TOP OF BLANK)
(PKT 1 AT 3 O-CLOCK, COUNT CCW)
(T1  3/8 SPOT DRILL 90 DEG)
(T2  9/32 DRILL 118 DEG)
(T3  F DRILL .257 118 DEG)
(T5  1/2 2-FL UPCUT END MILL)
(T6  1/2 CHAMFER MILL 90 DEG)
G00 G17 G20 G40 G49 G80 G90
G53 G00 Z0.

N1 (SPOT 6 BOLT + 2 LOCATING)
T1 M06
G00 G90 G54 X1.8403 Y1.0625 S3000 M03
G43 H01 Z2. M83 (B6)
Z.1
G81 G99 Z-.12 R.1 F20.
M97 P1000
G80
G00 Z2. (B6)
G00 G55 X1.8403 Y1.0625
G81 G99 Z-.12 R.1 F20.
M97 P1000
G80
G00 Z1. M84
G53 G00 Z0. M05
M01

N2 (6X .281 BOLT HOLES)
T2 M06
G00 G90 G54 X1.8403 Y1.0625 S2500 M03
G43 H02 Z2. M83 (B6)
Z.1
G83 G99 Z-.89 Q.25 R.1 F15. (B1 B2)
M97 P1100
G80
G00 Z2. (B6)
G00 G55 X1.8403 Y1.0625
G83 G99 Z-.89 Q.25 R.1 F15. (B1 B2)
M97 P1100
G80
G00 Z1. M84
G53 G00 Z0. M05
M01

N3 (2X .257 LOCATING HOLES)
T3 M06
G00 G90 G54 X2.125 Y0. S2700 M03
G43 H03 Z2. M83 (B6)
Z.1
G83 G99 Z-.883 Q.25 R.1 F15. (B1 B2)
M97 P1200
G80
G00 Z2. (B6)
G00 G55 X2.125 Y0.
G83 G99 Z-.883 Q.25 R.1 F15. (B1 B2)
M97 P1200
G80
G00 Z1. M84
G53 G00 Z0. M05
M01

N5 (INSIDES BOTH WHEELS, THEN PROFILES)
T5 M06
G00 G90 G54 X0. Y0. S5600 M03 (B4)
G43 H05 Z2. M83 (B6)
M97 P5000 (WHEEL 1 INSIDE)
G00 Z2. (B6)
G00 G55 X0. Y0.
M97 P5000 (WHEEL 2 INSIDE)
G00 Z2. (B6)
G00 G54 X1.9265 Y5.6964
M97 P6000 (WHEEL 1 PROFILE)
G00 Z2. (B6)
G00 G55 X1.9265 Y5.6964
M97 P6000 (WHEEL 2 PROFILE)
G00 Z1. M84
G53 G00 Z0. M05
M01

N6 (CHAMFER .030 TOP EDGE PROFILE AND HUB BORE)
T6 M06
G00 G90 G54 X1.9265 Y5.6964 S5600 M03 (B5)
G43 H06 Z2. M83 (B6)
M97 P6500 (WHEEL 1 PROFILE)
G00 Z2. (B6)
G00 G55 X1.9265 Y5.6964
M97 P6500 (WHEEL 2 PROFILE)
M97 P6700 (WHEEL 2 BORE)
G00 Z2. (B6)
G00 G54 X0. Y0.
M97 P6700 (WHEEL 1 BORE)
G00 Z1. M84
G53 G00 Z0. M05

G53 G00 X-25. Y0. (TABLE TO DOOR)
M30

N1000 (BOLT + LOCATING POSITIONS AFTER 1ST HOLE)
X0. Y2.125
X-1.8403 Y1.0625
X-2.125 Y0.
X-1.8403 Y-1.0625
X0. Y-2.125
X1.8403 Y-1.0625
X2.125 Y0.
M99

N1100 (BOLT POSITIONS AFTER 1ST HOLE)
X0. Y2.125
X-1.8403 Y1.0625
X-1.8403 Y-1.0625
X0. Y-2.125
X1.8403 Y-1.0625
M99

N1200 (LOCATING POSITION AFTER 1ST HOLE)
X-2.125 Y0.
M99

N5000 (T5 INSIDE OF ONE WHEEL)
(HUB BORE ROUGH, 2 LEVELS)
G00 X0. Y0.
Z.1
G01 Z.02 F26. (B4)
X.25 F78. (B4)
G03 I-.25 Z-.195
G03 I-.25 Z-.39
G03 I-.25
G01 X.6
G03 I-.6
G01 X.95
G03 I-.95
G01 X1.22
G03 I-1.22
G01 X1.1
X0.
G01 X.25
G03 I-.25 Z-.58
G03 I-.25 Z-.805 (B3)
G03 I-.25
G01 X.6
G03 I-.6
G01 X.95
G03 I-.95
G01 X1.22
G03 I-1.22
G01 X1.1
X0.
(HUB BORE FINISH)
G41 D05 G01 X.7534 Y-.75 F52. (B4 B8)
G03 X1.5034 Y0. I0. J.75 (B8)
G03 I-1.5034 (B8)
G03 X.7534 Y.75 I-.75 J0. (B8)
G40 G01 X0. Y0.
G00 Z.1
(8 WINDOWS)
G00 X3.1412 Y1.3011
M97 P5200
G00 X1.3011 Y3.1412
M97 P5200
G00 X-1.3011 Y3.1412
M97 P5200
G00 X-3.1412 Y1.3011
M97 P5200
G00 X-3.1412 Y-1.3011
M97 P5200
G00 X-1.3011 Y-3.1412
M97 P5200
G00 X1.3011 Y-3.1412
M97 P5200
G00 X3.1412 Y-1.3011
M97 P5200
(6 COUNTERBORES)
G00 X1.8403 Y1.0625
M97 P5300
G00 X0. Y2.125
M97 P5300
G00 X-1.8403 Y1.0625
M97 P5300
G00 X-1.8403 Y-1.0625
M97 P5300
G00 X0. Y-2.125
M97 P5300
G00 X1.8403 Y-1.0625
M97 P5300
M99

N5200 (WINDOW 1.500 DIA THRU - START AT CENTER)
G01 Z.02 F26. (B4)
G91 X.25 F78. (B4)
G90
G03 I-.25 Z-.2
G03 I-.25 Z-.4
G03 I-.25 Z-.6
G03 I-.25 Z-.805 (B3)
G03 I-.25
G91 G01 X.25
G90 G03 I-.5
G91 G01 X-.5
G90 G00 Z.1
M99

N5300 (COUNTERBORE .688 DIA X .300 DP - START AT CENTER)
G01 Z.02 F26. (B4)
G91 X.094 F52. (B4)
G90
G03 I-.094 Z-.1
G03 I-.094 Z-.2
G03 I-.094 Z-.3
G03 I-.094
G91 G01 X-.094
G90 G00 Z.1
M99

N6000 (T5 PROFILE OF ONE WHEEL, 3 PASSES)
G00 X1.9265 Y5.6964
Z.1
G01 Z-.26 F26. (B4)
G41 D05 G01 X1.7926 Y5.373 F78. (B4)
G03 X2.0091 Y4.8504 I.3696 J-.1531
M97 P7000
G03 X2.5317 Y5.0668 I.1531 J.3696
G40 G01 X2.6657 Y5.3902
G00 Z.1
G00 X1.9265 Y5.6964
Z.1
G01 Z-.52 F26. (B4)
G41 D05 G01 X1.7926 Y5.373 F78. (B4)
G03 X2.0091 Y4.8504 I.3696 J-.1531
M97 P7000
G03 X2.5317 Y5.0668 I.1531 J.3696
G40 G01 X2.6657 Y5.3902
G00 Z.1
G00 X1.9265 Y5.6964
Z.1
G01 Z-.805 F26. (B3 B4)
G41 D05 G01 X1.7926 Y5.373 F78. (B4)
G03 X2.0091 Y4.8504 I.3696 J-.1531
M97 P7100 (B7)
G03 X2.5317 Y5.0668 I.1531 J.3696
G40 G01 X2.6657 Y5.3902
G00 Z.1
M99

N6500 (T6 CHAMFER PROFILE)
G00 X1.9265 Y5.6964
Z.1
G01 Z-.1 F26. (B5)
G41 D06 G01 X1.7926 Y5.373 F65. (B5)
G03 X2.0091 Y4.8504 I.3696 J-.1531
M97 P7000
G03 X2.5317 Y5.0668 I.1531 J.3696
G40 G01 X2.6657 Y5.3902
G00 Z.1
M99

N6700 (T6 CHAMFER HUB BORE)
G00 X0. Y0.
Z.1
G01 Z-.1 F26. (B5)
G41 D06 G01 X.7534 Y-.75 F65. (B5 B9)
G03 X1.5034 Y0. I0. J.75 (B9)
G03 I-1.5034 (B9)
G03 X.7534 Y.75 I-.75 J0. (B9)
G40 G01 X0. Y0.
G00 Z.1
M99

N7000 (STAR CONTOUR, CW FROM 67.5 DEG LAND)
(CALLED BY N6000 T5 AND N6500 T6 - COMP ON BEFORE CALL)
G02 X2.6168 Y4.5514 I-2.0091 J-4.8504 (TO PKT 2)
G02 X2.6699 Y4.3951 I-.0623 J-.1084
G03 X4.3951 Y2.6699 I1.2192 J-.506
G02 X4.5514 Y2.6168 I.0479 J-.1155
G02 X5.0686 Y1.368 I-4.5514 J-2.6168 (TO PKT 1)
G02 X4.9957 Y1.2199 I-.1207 J-.0326
G03 X4.9957 Y-1.2199 I.5043 J-1.2199
G02 X5.0686 Y-1.368 I-.0478 J-.1155
G02 X4.5514 Y-2.6168 I-5.0686 J1.368 (TO PKT 8)
G02 X4.3951 Y-2.6699 I-.1084 J.0623
G03 X2.6699 Y-4.3951 I-.506 J-1.2192
G02 X2.6168 Y-4.5514 I-.1155 J-.0479
G02 X1.368 Y-5.0686 I-2.6168 J4.5514 (TO PKT 7)
G02 X1.2199 Y-4.9957 I-.0326 J.1207
G03 X-1.2199 Y-4.9957 I-1.2199 J-.5043
G02 X-1.368 Y-5.0686 I-.1155 J.0478
G02 X-2.6168 Y-4.5514 I1.368 J5.0686 (TO PKT 6)
G02 X-2.6699 Y-4.3951 I.0623 J.1084
G03 X-4.3951 Y-2.6699 I-1.2192 J.506
G02 X-4.5514 Y-2.6168 I-.0479 J.1155
G02 X-5.0686 Y-1.368 I4.5514 J2.6168 (TO PKT 5)
G02 X-4.9957 Y-1.2199 I.1207 J.0326
G03 X-4.9957 Y1.2199 I-.5043 J1.2199
G02 X-5.0686 Y1.368 I.0478 J.1155
G02 X-4.5514 Y2.6168 I5.0686 J-1.368 (TO PKT 4)
G02 X-4.3951 Y2.6699 I.1084 J-.0623
G03 X-2.6699 Y4.3951 I.506 J1.2192
G02 X-2.6168 Y4.5514 I.1155 J.0479
G02 X-1.368 Y5.0686 I2.6168 J-4.5514 (TO PKT 3)
G02 X-1.2199 Y4.9957 I.0326 J-.1207
G03 X1.2199 Y4.9957 I1.2199 J.5043
G02 X1.368 Y5.0686 I.1155 J-.0478
G02 X2.0091 Y4.8504 I-1.368 J-5.0686
M99
N7100 (B7 STAR CONTOUR WITH 4 TABS, T5 LAST PASS ONLY, COMP ON BEFORE CALL)
(B7 SAME PATH AS N7000. TABS MID-LAND 22.5 112.5 202.5 292.5 DEG)
G02 X2.6168 Y4.5514 I-2.0091 J-4.8504 (B7 TO PKT 2)
G02 X2.6699 Y4.3951 I-.0623 J-.1084 (B7)
G03 X4.3951 Y2.6699 I1.2192 J-.506 (B7)
G02 X4.5514 Y2.6168 I.0479 J-.1155 (B7)
G02 X4.6914 Y2.3565 I-4.5514 J-2.6168 (B7 TO TAB 1)
G01 Z-.711 (B7 UP)
G02 X4.9836 Y1.651 I-4.6914 J-2.3565 (B7 OVER TAB 1)
G01 Z-.805 F26. (B7 DOWN)
G02 X5.0686 Y1.368 I-4.9836 J-1.651 F78. (B7 TO PKT 1)
G02 X4.9957 Y1.2199 I-.1207 J-.0326 (B7)
G03 X4.9957 Y-1.2199 I.5043 J-1.2199 (B7)
G02 X5.0686 Y-1.368 I-.0478 J-.1155 (B7)
G02 X4.5514 Y-2.6168 I-5.0686 J1.368 (B7 TO PKT 8)
G02 X4.3951 Y-2.6699 I-.1084 J.0623 (B7)
G03 X2.6699 Y-4.3951 I-.506 J-1.2192 (B7)
G02 X2.6168 Y-4.5514 I-.1155 J-.0479 (B7)
G02 X2.3565 Y-4.6914 I-2.6168 J4.5514 (B7 TO TAB 2)
G01 Z-.711 (B7 UP)
G02 X1.651 Y-4.9836 I-2.3565 J4.6914 (B7 OVER TAB 2)
G01 Z-.805 F26. (B7 DOWN)
G02 X1.368 Y-5.0686 I-1.651 J4.9836 F78. (B7 TO PKT 7)
G02 X1.2199 Y-4.9957 I-.0326 J.1207 (B7)
G03 X-1.2199 Y-4.9957 I-1.2199 J-.5043 (B7)
G02 X-1.368 Y-5.0686 I-.1155 J.0478 (B7)
G02 X-2.6168 Y-4.5514 I1.368 J5.0686 (B7 TO PKT 6)
G02 X-2.6699 Y-4.3951 I.0623 J.1084 (B7)
G03 X-4.3951 Y-2.6699 I-1.2192 J.506 (B7)
G02 X-4.5514 Y-2.6168 I-.0479 J.1155 (B7)
G02 X-4.6914 Y-2.3565 I4.5514 J2.6168 (B7 TO TAB 3)
G01 Z-.711 (B7 UP)
G02 X-4.9836 Y-1.651 I4.6914 J2.3565 (B7 OVER TAB 3)
G01 Z-.805 F26. (B7 DOWN)
G02 X-5.0686 Y-1.368 I4.9836 J1.651 F78. (B7 TO PKT 5)
G02 X-4.9957 Y-1.2199 I.1207 J.0326 (B7)
G03 X-4.9957 Y1.2199 I-.5043 J1.2199 (B7)
G02 X-5.0686 Y1.368 I.0478 J.1155 (B7)
G02 X-4.5514 Y2.6168 I5.0686 J-1.368 (B7 TO PKT 4)
G02 X-4.3951 Y2.6699 I.1084 J-.0623 (B7)
G03 X-2.6699 Y4.3951 I.506 J1.2192 (B7)
G02 X-2.6168 Y4.5514 I.1155 J.0479 (B7)
G02 X-2.3565 Y4.6914 I2.6168 J-4.5514 (B7 TO TAB 4)
G01 Z-.711 (B7 UP)
G02 X-1.651 Y4.9836 I2.3565 J-4.6914 (B7 OVER TAB 4)
G01 Z-.805 F26. (B7 DOWN)
G02 X-1.368 Y5.0686 I1.651 J-4.9836 F78. (B7 TO PKT 3)
G02 X-1.2199 Y4.9957 I.0326 J-.1207 (B7)
G03 X1.2199 Y4.9957 I1.2199 J.5043 (B7)
G02 X1.368 Y5.0686 I.1155 J-.0478 (B7)
G02 X2.0091 Y4.8504 I-1.368 J-5.0686 (B7)
M99 (B7)
%
```

## O04127\_setup\_sheet\_RevB.xlsx

[Open the file](output/O04127_setup_sheet_RevB.xlsx) · Excel workbook, 399 KB

**Sheet: Setup**

| SHOREHAM CHANGE PARTS  -  SETUP SHEET |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Yellow = changed from Rev A |   |   |   |   |   |   |   |   |   |
| Program | O04127 |   |   |   |   | Sheet / program rev | B |   |   |
| Part | SW-8-211-U  Star wheel, 8 pocket, 211 can |   |   |   |   | Rev date / by | 03-13-26  LM |   |   |
| Drawing | SW-8-211-U Rev A |   |   |   |   | Job / customer | 26-0311  Stinson Street Brewing Co., Line 2 infeed |   |   |
| Machine | Haas VF-4 (S8100 max) |   |   |   |   | Order qty | 8 wheels, ship 03-20-26 |   |   |
| Material | 3/4 natural UHMW sheet, 12.0 x 23.5, 2 wheels per blank |   |   |   |   | Parts per cycle | 2 |   |   |
| WORK OFFSETS |   |   |   |   |   |   |   |   |   |
| G54 | X0 Y0 center of wheel 1 (left). Z0 top of blank. |   |   |   |   |   |   |   |   |
| G55 | X0 Y0 center of wheel 2. G54 X + 11.500, same Y, same Z. |   |   |   |   |   |   |   |   |
| WORKHOLDING |   |   |   |   |   |   |   |   |   |
| Base | .500 HDPE spoilboard on aluminum fixture plate. Blank flat on spoilboard, long side in X. T5 cuts up to .037 into the spoilboard, drill points up to .122. |   |   |   |   |   |   |   |   |
| Clamps | 6 strap clamps. C1 to C4 at corners, C5 center rear, C6 center front. Straps reach 1.25 in from the edge at C5/C6, 1.0 at corners. Strap top .50 above blank, stud tops 1.40 above blank. |   |   |   |   |   |   |   |   |
| Clearance | Z2.0 on first approach and on every move between wheels. Z.1 between features on one wheel. |   |   |   |   |   |   |   |   |
| Blanks | 3/4 nominal. The 4 left are mic'd: #2 .781/.778, #3 .785/.782, #4 .771/.768, #5 .776/.773. Depths and tabs are set for .768 to .785. Don't run a blank outside that. |   |   |   |   |   |   |   |   |
| Tabs | 4 per wheel, on the lands between pockets 1-2, 3-4, 5-6 and 7-8, counting CCW from PKT 1 (orange in the picture). .300 wide, .057 to .074 thick. They hold the wheels until after M30. |   |   |   |   |   |   |   |   |
| TOOLS |   |   |   |   |   |   |   |   |   |
| T / H | Tool | D | Stick | RPM | Plunge | Cut feed (IPM) | Deepest Z | Cycle | Used for |
| 1 | 3/8 spot drill 90 deg, carbide | - | 1.25 | 3000 | 20 | - | -0.12 | G81 | Spot 6 bolt + 2 locating, both wheels |
| 2 | 9/32 drill, 118 deg | - | 2 | 2500 | 15 | - | -0.89 | G83 Q.25 | 6X .281 thru |
| 3 | F drill (.257), 118 deg | - | 2 | 2700 | 15 | - | -0.883 | G83 Q.25 | 2X .257 thru |
| 5 | 1/2 2-fl upcut end mill, carbide, 1-1/4 LOC | D05 | 1.5 | 5600 | 26 | 78 rough, windows, profile<br>52 hub finish, c'bores | -0.805 | - | Hub bore, 8 windows, 6 c'bores (-.300), profile 3 passes (-.26, -.52, -.805). Last pass lifts to -.711 over the tabs. |
| 6 | 1/2 chamfer mill 90 deg, pointed | D06 | 1.25 | 5600 | 26 | 65 | -0.1 | - | .030 chamfer top edge, profile and hub bore |
| Offsets | D05 = measured cutter diameter, wear 0 (cutter in T5 now mics .4990). D06 = .1400, wear 0. Don't use D05 to size the hub, that is in the program now. T4 pocket: leave what is in it, not used on this job. |   |   |   |   |   |   |   |   |
| Air | Auto air gun (M83 / M84) on all tools. No coolant. |   |   |   |   |   |   |   |   |
| RUN STEPS |   |   |   |   |   |   |   |   |   |
| 1 | Vacuum spoilboard, grooves too, before every blank. Check for chips under the blank at all 6 clamps. |   |   |   |   |   |   |   |   |
| 2 | Load O04127\_B.nc. Header must read REV B. Rev A has the same O-number, don't run it. |   |   |   |   |   |   |   |   |
| 3 | Load blank, snug C5 and C6 first, then corners. Run blank #2 first. |   |   |   |   |   |   |   |   |
| 4 | Touch off Z0 on top of EVERY blank, they are not the same thickness. G54 and G55 get the same Z. Check with indicator at wheel 2. |   |   |   |   |   |   |   |   |
| 5 | Spindle, feed and rapid knobs at 100%. The 70 / 130 you ran on the first piece is in the program now. No Z or D changes to clear a cut. |   |   |   |   |   |   |   |   |
| 6 | Run program. M01 after each tool, look at cutter and clear chips. Leave the clamps and wheels alone until M30. |   |   |   |   |   |   |   |   |
| 7 | After M30, vacuum, unclamp, lift the whole sheet out with the wheels still tabbed in it. |   |   |   |   |   |   |   |   |
| 8 | On the bench, cut the tabs with a chisel, then trim flush on the router table. Trim marks on lands only, .010 high max. Stay off the pockets and their R.125 corners. |   |   |   |   |   |   |   |   |
| 9 | Deburr window and bottom edges by hand, .015 max. Wipe down. |   |   |   |   |   |   |   |   |
| 10 | Let wheels rest an hour, then inspect to drawing. 100% on hub bore, 3.000 to 3.002. |   |   |   |   |   |   |   |   |
| 11 | Blank #2 only: check both hub bores (after the hour) and the T6 chamfer (.030 +/-.010, first time T6 cuts) before you cut #3. Good, run #3, #4, #5. Not good, stop and get Karen. Don't adjust it at the machine. |   |   |   |   |   |   |   |   |
| REVISIONS |   |   |   |   |   |   |   |   |   |
| A | 03-09-26  KH  Released for first piece. |   |   |   |   |   |   |   |   |
| B | 03-13-26  LM  From first piece run. G83 and deeper drills, through cuts to -.805, T5 and T6 speeds and feeds, Z2.0 between wheels, tabs, hub bore path. Edits B1 to B9 are listed in the program header. |   |   |   |   |   |   |   |   |
