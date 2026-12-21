# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## O04127.nc

[Open the file](inputs/O04127.nc) · machine code (G-code), 6 KB

```
%
O04127 (SW-8-211-U STAR WHEEL 2-UP)
(SHOREHAM CHANGE PARTS  MINNEAPOLIS)
(REV A  03-09-26  KH  RELEASED FOR FIRST PIECE)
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
G43 H01 Z1. M83
Z.1
G81 G99 Z-.12 R.1 F20.
M97 P1000
G80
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
G43 H02 Z1. M83
Z.1
G73 G99 Z-.85 Q.25 R.1 F15.
M97 P1100
G80
G00 G55 X1.8403 Y1.0625
G73 G99 Z-.85 Q.25 R.1 F15.
M97 P1100
G80
G00 Z1. M84
G53 G00 Z0. M05
M01

N3 (2X .257 LOCATING HOLES)
T3 M06
G00 G90 G54 X2.125 Y0. S2700 M03
G43 H03 Z1. M83
Z.1
G73 G99 Z-.84 Q.25 R.1 F15.
M97 P1200
G80
G00 G55 X2.125 Y0.
G73 G99 Z-.84 Q.25 R.1 F15.
M97 P1200
G80
G00 Z1. M84
G53 G00 Z0. M05
M01

N5 (INSIDES BOTH WHEELS, THEN PROFILES)
T5 M06
G00 G90 G54 X0. Y0. S8000 M03
G43 H05 Z1. M83
M97 P5000 (WHEEL 1 INSIDE)
G00 G55 X0. Y0.
M97 P5000 (WHEEL 2 INSIDE)
G00 G54 X1.9265 Y5.6964
M97 P6000 (WHEEL 1 PROFILE)
G00 G55 X1.9265 Y5.6964
M97 P6000 (WHEEL 2 PROFILE)
G00 Z1. M84
G53 G00 Z0. M05
M01

N6 (CHAMFER .030 TOP EDGE PROFILE AND HUB BORE)
T6 M06
G00 G90 G54 X1.9265 Y5.6964 S8000 M03
G43 H06 Z1. M83
M97 P6500 (WHEEL 1 PROFILE)
G00 G55 X1.9265 Y5.6964
M97 P6500 (WHEEL 2 PROFILE)
M97 P6700 (WHEEL 2 BORE)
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
G01 Z.02 F20.
X.25 F60.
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
G03 I-.25 Z-.77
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
G41 D05 G01 X.75 Y-.75 F40.
G03 X1.5 Y0. I0. J.75
G03 I-1.5
G03 X.75 Y.75 I-.75 J0.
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
G01 Z.02 F20.
G91 X.25 F60.
G90
G03 I-.25 Z-.2
G03 I-.25 Z-.4
G03 I-.25 Z-.6
G03 I-.25 Z-.77
G03 I-.25
G91 G01 X.25
G90 G03 I-.5
G91 G01 X-.5
G90 G00 Z.1
M99

N5300 (COUNTERBORE .688 DIA X .300 DP - START AT CENTER)
G01 Z.02 F20.
G91 X.094 F40.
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
G01 Z-.26 F20.
G41 D05 G01 X1.7926 Y5.373 F60.
G03 X2.0091 Y4.8504 I.3696 J-.1531
M97 P7000
G03 X2.5317 Y5.0668 I.1531 J.3696
G40 G01 X2.6657 Y5.3902
G00 Z.1
G00 X1.9265 Y5.6964
Z.1
G01 Z-.52 F20.
G41 D05 G01 X1.7926 Y5.373 F60.
G03 X2.0091 Y4.8504 I.3696 J-.1531
M97 P7000
G03 X2.5317 Y5.0668 I.1531 J.3696
G40 G01 X2.6657 Y5.3902
G00 Z.1
G00 X1.9265 Y5.6964
Z.1
G01 Z-.77 F20.
G41 D05 G01 X1.7926 Y5.373 F60.
G03 X2.0091 Y4.8504 I.3696 J-.1531
M97 P7000
G03 X2.5317 Y5.0668 I.1531 J.3696
G40 G01 X2.6657 Y5.3902
G00 Z.1
M99

N6500 (T6 CHAMFER PROFILE)
G00 X1.9265 Y5.6964
Z.1
G01 Z-.1 F20.
G41 D06 G01 X1.7926 Y5.373 F50.
G03 X2.0091 Y4.8504 I.3696 J-.1531
M97 P7000
G03 X2.5317 Y5.0668 I.1531 J.3696
G40 G01 X2.6657 Y5.3902
G00 Z.1
M99

N6700 (T6 CHAMFER HUB BORE)
G00 X0. Y0.
Z.1
G01 Z-.1 F20.
G41 D06 G01 X.75 Y-.75 F50.
G03 X1.5 Y0. I0. J.75
G03 I-1.5
G03 X.75 Y.75 I-.75 J0.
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
%
```

## O04127\_run\_log\_03-12-26.docx

[Open the file](inputs/O04127_run_log_03-12-26.docx) · Word document, 37 KB

#### Run log O04127 Rev A first piece

Job 26-0311 SW-8-211-U star wheel VF-4 Thu 03-12-26 Billy Wong

| **Time**  | **Tool** | **What happened**                                                                                                                                                                                                                                                                                            |
|-----------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:40p     | Setup    | Blank \#1 loaded per setup sheet. Mics .782 all around. Tightened air gun nozzle, it was loose.                                                                                                                                                                                                              |
| 5:52p     | T1       | Spot drill fine, both wheels.                                                                                                                                                                                                                                                                                |
| 5:58p     | T2       | Long strings off every hole. G73 only breaks the chip, it never pulls it out. By the third hole it was wound up to the holder and dragging across the sheet. Stopped twice per wheel to cut it off.                                                                                                          |
| 6:15p     | T3       | Same strings as T2, only two holes a wheel so I babied it through.                                                                                                                                                                                                                                           |
| 6:22p     | T5       | Started hub on wheel 1 at 100%. Chips melting and welding to the cutter in the first helix. Cleaned it off, spindle to 70%, feed to 130%, started N5 over from the top. Good clean chips and a good wall. Left it at 70 / 130 for all of T5 on both wheels, plunges and finish cuts too.                     |
| 7:05p     | T5       | Insides done on both wheels. Hub and windows left a skin on the bottom, about .012. Bolt holes and locating holes both have a lip where the drill didn't clear full size.                                                                                                                                    |
| 7:20p     | T5       | Wheel 1 profile done. Same skin at the bottom. Size looked good.                                                                                                                                                                                                                                             |
| 7:31p     | T5       | CRASH. Rapid from wheel 1 profile to wheel 2 profile went across at Z.1 and hit the strap on C5. Broke the cutter, nicked the strap, blank did not move. New cutter mics .4990, same as the old one, D05 is right. Touched off, jogged over the clamp and picked up at wheel 2 profile. Ran fine, same skin. |
| 8:10p     | T5       | Tried to clear the skin on wheel 1. Dropped G54 Z by .035 and ran the last profile pass again. It cut through, but near the end of the pass the wheel let go, turned into the cutter and gouged pocket 3. Scrap. Put G54 Z back where it was.                                                                |
| 8:35p     | \-       | Did not try that on wheel 2. Cut the skin out with a knife and trimmed it by hand. Stopped for the night. T6 never ran.                                                                                                                                                                                      |
| Fri 7:15a | \-       | Measured both, see inspection sheet. Hub is tight on both wheels. It was cut to size with the same cutter and D05 as the pockets and the pockets are good, so it's the UHMW closing in, not the cutter.                                                                                                      |

##### Blanks left for the job

| **Blank** | **Thickest** | **Thinnest** |
|-----------|--------------|--------------|
| \#2       | .781         | .778         |
| \#3       | .785         | .782         |
| \#4       | .771         | .768         |
| \#5       | .776         | .773         |

Mic'd six spots each. Spoilboard is fresh, full .500.

## O04127\_setup\_sheet\_RevA.xlsx

[Open the file](inputs/O04127_setup_sheet_RevA.xlsx) · Excel workbook, 56 KB

**Sheet: Setup**

| SHOREHAM CHANGE PARTS  -  SETUP SHEET |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Program | O04127 |   |   |   |   | Sheet / program rev | A |   |   |
| Part | SW-8-211-U  Star wheel, 8 pocket, 211 can |   |   |   |   | Rev date / by | 03-09-26  KH |   |   |
| Drawing | SW-8-211-U Rev A |   |   |   |   | Job / customer | 26-0311  Stinson Street Brewing Co., Line 2 infeed |   |   |
| Machine | Haas VF-4 (S8100 max) |   |   |   |   | Order qty | 8 wheels, ship 03-20-26 |   |   |
| Material | 3/4 natural UHMW sheet, 12.0 x 23.5, 2 wheels per blank |   |   |   |   | Parts per cycle | 2 |   |   |
| WORK OFFSETS |   |   |   |   |   |   |   |   |   |
| G54 | X0 Y0 center of wheel 1 (left). Z0 top of blank. |   |   |   |   |   |   |   |   |
| G55 | X0 Y0 center of wheel 2. G54 X + 11.500, same Y, same Z. |   |   |   |   |   |   |   |   |
| WORKHOLDING |   |   |   |   |   |   |   |   |   |
| Base | .500 HDPE spoilboard on aluminum fixture plate. Blank flat on spoilboard, long side in X. |   |   |   |   |   |   |   |   |
| Clamps | 6 strap clamps. C1 to C4 at corners, C5 center rear, C6 center front. Straps reach 1.25 in from the edge at C5/C6, 1.0 at corners. Strap top .50 above blank, stud tops 1.40 above blank. |   |   |   |   |   |   |   |   |
| Clearance | Z1.0 on approach, Z.1 between features and between wheels. |   |   |   |   |   |   |   |   |
| Blanks | 3/4 nominal. Mic each blank. |   |   |   |   |   |   |   |   |
| TOOLS |   |   |   |   |   |   |   |   |   |
| T / H | Tool | D | Stick | RPM | Plunge | Cut feed (IPM) | Deepest Z | Cycle | Used for |
| 1 | 3/8 spot drill 90 deg, carbide | - | 1.25 | 3000 | 20 | - | -0.12 | G81 | Spot 6 bolt + 2 locating, both wheels |
| 2 | 9/32 drill, 118 deg | - | 2 | 2500 | 15 | - | -0.85 | G73 Q.25 | 6X .281 thru |
| 3 | F drill (.257), 118 deg | - | 2 | 2700 | 15 | - | -0.84 | G73 Q.25 | 2X .257 thru |
| 5 | 1/2 2-fl upcut end mill, carbide, 1-1/4 LOC | D05 | 1.5 | 8000 | 20 | 60 rough, windows, profile<br>40 hub finish, c'bores | -0.77 | - | Hub bore, 8 windows, 6 c'bores (-.300), profile 3 passes (-.26, -.52, -.77) |
| 6 | 1/2 chamfer mill 90 deg, pointed | D06 | 1.25 | 8000 | 20 | 50 | -0.1 | - | .030 chamfer top edge, profile and hub bore |
| Offsets | D05 = measured cutter diameter, wear 0. D06 = .1400, wear 0. T4 pocket: leave what is in it, not used on this job. |   |   |   |   |   |   |   |   |
| Air | Auto air gun (M83 / M84) on all tools. No coolant. |   |   |   |   |   |   |   |   |
| RUN STEPS |   |   |   |   |   |   |   |   |   |
| 1 | Vacuum spoilboard. Check for chips under the blank at all 6 clamps. |   |   |   |   |   |   |   |   |
| 2 | Load blank, snug C5 and C6 first, then corners. |   |   |   |   |   |   |   |   |
| 3 | Touch off Z0 on top of blank. Check with indicator at wheel 2. |   |   |   |   |   |   |   |   |
| 4 | Run program. M01 after each tool, look at cutter and clear chips. |   |   |   |   |   |   |   |   |
| 5 | After M30, vacuum, unclamp, lift wheels out. |   |   |   |   |   |   |   |   |
| 6 | Deburr window and bottom edges by hand, .015 max. Wipe down. |   |   |   |   |   |   |   |   |
| 7 | Let wheels rest an hour, then inspect to drawing. 100% on hub bore. |   |   |   |   |   |   |   |   |
| REVISIONS |   |   |   |   |   |   |   |   |   |
| A | 03-09-26  KH  Released for first piece. |   |   |   |   |   |   |   |   |

## Program\_rules\_2026.pdf

[Open the file](inputs/Program_rules_2026.pdf) · PDF, 3 KB

```
SHOREHAM CHANGE PARTS
Program rules, VF-4 and router    K. Hollis    January 2026    Post at the machine
1
Saving
Never save over a released program. Same O-number, next rev letter, new file:
O01234_B.nc. Add a rev line to the header with date, initials and a numbered list
of the edits and why (B1, B2, B3...). Leave the old rev lines in.
2
Marking
Put the edit number in a comment on every line you change or add. Don't
reformat or renumber lines you didn't change.
3
Datum and offsets
A fix doesn't move the datum, tool numbers or offset numbers. If one feature is off
size and another feature on the same tool is good, correct that feature's own
path. Don't shift the shared D.
4
Clearance
Any move from one work offset to another is at Z2.0 or higher. First approach
after a tool change is Z2.0 too. Inside one part Z.1 is fine if no clamp is in the
way.
5
Through cuts
Mic every blank. Full diameter goes .020 past the thickest blank on the job. End
mills no more than .060 into the spoilboard under the thinnest blank, drill points
no more than .150.
6
Drilling UHMW and
HDPE
G83, full retract every peck, peck no more than one drill diameter. No G73.
7
Tabs
Anything that would come loose stays held until M30. 4 tabs per part, evenly
spaced, on the last pass only. Each tab at least .250 wide after the cutter has
gone by, and .050 to .080 thick on every blank in the job. Not on a working
surface. Tabs get cut with a chisel and trimmed flush on the router table.
8
Overrides
If an override is what made it run, the program gets those numbers and the knob
goes back to 100%.
9
Bores in UHMW
Sized to the middle of the tolerance, as measured after the part has rested.
10
Release
Backplot the whole program before it goes to the machine. The setup sheet
carries the same rev letter as the program and agrees with it. One never goes out
without the other.
```

## SW-8-211-U\_RevA\_drawing.pdf

[Open the file](inputs/SW-8-211-U_RevA_drawing.pdf) · PDF, 11 KB

```
Ø10.500 ±.010
OVER LANDS
Ø11.000 B.C.
CAN CENTERS (REF)
8X Ø2.640 +.010/-.000
CAN POCKET, EQ SP
SEE NOTE 4
16X R.125
Ø3.000 +.002/-.000 THRU
HUB BORE
8X Ø1.500 ±.015 THRU
EQ SP ON Ø6.800 B.C.
2X Ø.257 +.004/-.002 THRU
(F DRILL) ON 4.250 B.C.
6X Ø.281 +.006/-.003 THRU
C'BORE Ø.688 ±.010 X .300 ±.010 DP
EQ SP ON Ø4.250 ±.005 B.C.
22.5°
30°
1
2
3
4
5
6
7
8
TOP VIEW   SCALE .50   (POCKET NO. SHOWN FOR REFERENCE)
3/4 SHEET
AS SUPPLIED
.030 ±.010 X 45°, TOP EDGE ONLY, HUB BORE AND ENTIRE PROFILE
SECTION ON X AXIS   SCALE .60   (CHAMFER NOT DRAWN)
NOTES
1.  MATERIAL: NATURAL UHMW-PE SHEET, 3/4 NOMINAL. DO NOT FACE.
2.  ALL SIZES APPLY AFTER PART HAS RESTED 1 HOUR AT ROOM TEMP.
3.  BREAK WINDOW AND BOTTOM EDGES BY HAND, .015 MAX.
4.  CAN POCKETS ARE WORKING SURFACES. NO STEPS, TAB MARKS OR
     TRIM MARKS ANYWHERE ON A POCKET OR ITS R.125 CORNERS.
5.  LANDS MAY SHOW TRIM MARKS UP TO .010 HIGH.
6.  UPPER AND LOWER WHEELS ARE THE SAME PART.
SHOREHAM CHANGE PARTS
MINNEAPOLIS, MN     STAR WHEELS  -  GUIDES  -  TIMING SCREWS
TITLE
STAR WHEEL, 8 POCKET, 211 CAN, UPPER / LOWER
PART NO.
SW-8-211-U
CUSTOMER
STINSON STREET BREWING CO.
DRAWN
K. HOLLIS
DATE
03-06-26
CUST. APPROVED
C. REYES
REV
A
UNLESS NOTED: .XXX ±.010   ANGLES ±0.25°   INCHES
MACHINE: LINE 2 INFEED      SHEET 1 OF 1
```

## SW-8-211-U\_first\_piece\_inspection.xlsx

[Open the file](inputs/SW-8-211-U_first_piece_inspection.xlsx) · Excel workbook, 7 KB

**Sheet: First piece**

| SHOREHAM CHANGE PARTS  -  FIRST PIECE INSPECTION |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Part SW-8-211-U  Rev A      Program O04127 Rev A      Job 26-0311 |   |   |   |   |   |   |   |
| Blank #1, run 03-12-26, VF-4      Measured 03-13-26 7:15 AM by B. Wong, parts sat overnight, 69 F |   |   |   |   |   |   |   |
| No. | Characteristic | Drawing | Wheel 1 | Wheel 2 | Gage | Result | Remark |
| 1 | Hub bore, X direction | 3.000 +.002/-.000 | 2.994 | 2.9945 | Bore gage | NG | Undersize, both wheels |
| 2 | Hub bore, Y direction | 3.000 +.002/-.000 | 2.9945 | 2.994 | Bore gage | NG |   |
| 3 | Outside dia over lands | 10.500 +/-.010 | 10.502 | 10.501 | 12 in caliper | OK |   |
| 4 | Pocket 1 dia | 2.640 +.010/-.000 | 2.643 | 2.642 | Plug and feelers | OK |   |
| 5 | Pocket 2 dia | 2.640 +.010/-.000 | 2.642 | 2.643 | Plug and feelers | OK |   |
| 6 | Pocket 3 dia | 2.640 +.010/-.000 | gouged | 2.643 | Plug and feelers | NG | Wheel 1 gouged .15 deep, scrap |
| 7 | Pocket 4 dia | 2.640 +.010/-.000 | 2.643 | 2.642 | Plug and feelers | OK |   |
| 8 | Pocket 5 dia | 2.640 +.010/-.000 | 2.644 | 2.644 | Plug and feelers | OK |   |
| 9 | Pocket 6 dia | 2.640 +.010/-.000 | 2.643 | 2.643 | Plug and feelers | OK |   |
| 10 | Pocket 7 dia | 2.640 +.010/-.000 | 2.642 | 2.643 | Plug and feelers | OK |   |
| 11 | Pocket 8 dia | 2.640 +.010/-.000 | 2.643 | 2.642 | Plug and feelers | OK |   |
| 12 | Bolt holes, 6X dia | .281 +.006/-.003 | 0.28 | 0.28 | Pins | OK | Lip at bottom, both wheels |
| 13 | Locating holes, 2X dia | .257 +.004/-.002 | 0.2565 | 0.2565 | Pins | OK | Lip at bottom, both wheels |
| 14 | Bolt circle | 4.250 +/-.005 | 4.251 | 4.25 | Caliper, pins | OK |   |
| 15 | C'bore dia, 6X | .688 +/-.010 | 0.686 | 0.686 | Caliper | OK |   |
| 16 | C'bore depth, 6X | .300 +/-.010 | 0.301 | 0.302 | Depth mic | OK |   |
| 17 | Windows, 8X dia | 1.500 +/-.015 | 1.498 | 1.497 | Caliper | OK | Skin knifed out |
| 18 | Top edge chamfer, profile and hub | .030 +/-.010 x 45 | not cut | not cut |   | - | T6 not run |
| 19 | Thickness | 3/4 sheet, as supplied | 0.782 | 0.782 | Mic | Ref |   |
| Disposition: wheel 1 scrap. Wheel 2 keep as setup piece, do not ship.   K. Hollis 03-13-26 |   |   |   |   |   |   |   |
