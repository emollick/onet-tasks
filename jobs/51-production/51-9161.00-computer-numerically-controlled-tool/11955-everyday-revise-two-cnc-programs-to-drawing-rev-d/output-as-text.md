# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 4417\_Setup\_Sheets\_RevD.xlsx

[Open the file](output/4417_Setup_Sheets_RevD.xlsx) · Excel workbook, 14 KB

**Sheet: O2417 Star**

| Bellwood Engineered Plastics, Inc.   CNC SETUP SHEET |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Part |   | 4417-01 Infeed star wheel |   |   | Program |   | O2417\_RevD.nc |   |   |
| Part rev |   | D |   |   | Program rev |   | D |   |   |
| Customer |   | Chickahominy Beverage Packers, Inc. |   |   | Machine |   | M6, Haas VF-4SS |   |   |
| Material |   | Acetal copolymer sheet, blue, planed |   |   | Fixture |   | FX-112, tapped 12X 5/16-18 every 30° on 4.500 BC |   |   |
| Blank |   | 15.00 x 15.00 x 1.000 |   |   | Spoilboard |   | 1/2 MDF, 15 x 15 |   |   |
| Work offset |   | G54. X0 Y0 center of star, Z0 top of blank |   |   | Cycle time |   | FIRST RUN |   |   |
| Prepared by |   | J. Rojas |   |   | Sheet date |   | 01/13/2026 |   |   |
| SETUP STEPS |   |   |   |   |   |   |   |   |   |
| 1 | Clean FX-112. Lay down spoilboard with clearance holes open at the hub screw positions, 6X at 0, 60, 120, 180, 240 and 300°. The Rev C board is open at 4X only. |   |   |   |   |   |   |   |   |
| 2 | Blank against both locating pins. Strap clamp at each of the four corners, no more than 1.00 onto the blank. |   |   |   |   |   |   |   |   |
| 3 | Pick up G54 X Y from the center bushing in FX-112. Set Z0 on top of each blank. |   |   |   |   |   |   |   |   |
| 4 | Run to M00. Hub bolt holes, dowel hole, hub bore, lightening holes and engraving are complete at this point. |   |   |   |   |   |   |   |   |
| 5 | At M00 blow out the counterbores. Install 6X 5/16-18 x 1.50 SHCS through the hub bolt holes into FX-112, 40 in-lb (.600 thread engagement, .469 minimum). Leave the corner clamps on, they hold the corner drops. |   |   |   |   |   |   |   |   |
| 6 | Cycle start. Outside diameter, pockets, chamfer. Small drops at the blank edges come free, keep air on and door closed. |   |   |   |   |   |   |   |   |
| 7 | Remove screws, then clamps. Deburr bottom edges .010 max. |   |   |   |   |   |   |   |   |
| TOOLS, IN ORDER OF USE |   |   |   |   |   |   |   |   |   |
| N block | T | Description | Flute length | Stick-out | H | D register = value | S | F | Use |
| N1 | 1 | 3/8 90° spot drill, carbide | 0.75 | 1.5 | 1 | n/a | 4000 | 20 | Spot 6X hub bolt holes and dowel hole |
| N2 | 2 | 11/32 drill, HSS 118°, polished | 2.9 | 3.4 | 2 | n/a | 3000 | 18 | Drill 6X Ø.344 thru |
| N5 | 5 | 9/16 flat bottom counterbore | 1.5 | 2.5 | 5 | n/a | 1800 | 8 | C'bore 6X Ø.562 x .600 deep |
| N11 | 11 | 23/64 drill, HSS 118° | 3 | 3.5 | 11 | n/a | 3000 | 18 | Drill dowel hole thru, ahead of reamer |
| N12 | 12 | .3765 chucking reamer, HSS | 1.75 | 3.6 | 12 | n/a | 800 | 10 | Ream dowel hole Ø.376 thru |
| N17 | 17 | 1/2 2 flute end mill, carbide, upcut, long | 1.5 | 1.9 | 17 | D17 = 0.500; D67 = 0.530 | 7500 | 60 | Hub bore, lightening holes. Outside diameter and pockets after M00 |
| N8 | 8 | 60° engraver, .010 tip | 0.25 | 1.2 | 8 | n/a | 10000 | 40 | Engrave 2 lines |
| N9 | 9 | 1/2 90° chamfer mill, pointed | 0.25 | 1.5 | 9 | D9 = 0.140 | 8000 | 80 | Chamfer top edge .030 |
| FIRST PIECE INSPECTION |   |   |   |   |   |   |   |   |   |
| No. | Characteristic |   |   |   | Limits |   |   | Method |   |
| 1 | Hub bore diameter (A) |   |   |   | 3.250 to 3.252 |   |   | Bore gage |   |
| 2 | Pocket radius, 12X |   |   |   | 1.4625 to 1.4725 |   |   | Pocket gage / CMM |   |
| 3 | Outside diameter |   |   |   | 14.240 to 14.260 |   |   | 24 in. caliper |   |
| 4 | Thickness |   |   |   | .985 to 1.015 |   |   | Micrometer |   |
| 5 | Hub bolt holes (B), 6X on 4.500 BC |   |   |   | .339 to .349 |   |   | Pin gage |   |
| 6 | Counterbore depth, 6X |   |   |   | .595 to .605 |   |   | Depth micrometer |   |
| 7 | Lightening holes (D), 6X on 9.750 BC |   |   |   | 1.740 to 1.760 |   |   | Caliper |   |
| 8 | Engraving |   |   |   | 4417-01 REV D / 2.875 BTL |   |   | Visual |   |
| 9 | Dowel hole diameter (C) |   |   |   | .376 to .377 |   |   | Pin gage |   |
| 10 | Dowel hole (C) location, at 30° from pocket no. 1 |   |   |   | BC 4.495 to 4.505; 29°45' to 30°15' |   |   | CMM |   |
| 11 | Hub bolt hole (B) location, 6X from 0° |   |   |   | BC 4.495 to 4.505; 60° ±0°15' apart |   |   | CMM |   |
| 12 | Lightening hole (D) location, 6X from 0° |   |   |   | BC 9.745 to 9.755; 60° ±0°15' apart |   |   | CMM |   |
| 13 | Pocket tangent points P1 and P2, nominal |   |   |   | P1 X6.9833 Y±1.4139; P2 X6.9219 Y±1.2801 |   |   | CMM, for reference |   |
| SHEET HISTORY |   |   |   |   |   |   |   |   |   |
| D | 01/13/2026 | J. Rojas | ECN 0583. 2.875 bottle, 1.000 blank, 6X hub screws. Added dowel hole, T11 and T12. T17 replaces T3, the 1.030 cut is past T3's 1.00 flute. Limits to drawing Rev D. |   |   |   |   |   |   |
| C | 08/22/2023 | C. Dixon | ECN 0417. Pocket radius limits. |   |   |   |   |   |   |
| B | 03/09/2021 | C. Dixon | Lightening holes added. |   |   |   |   |   |   |
| A | 10/02/2019 | C. Dixon | First issue. |   |   |   |   |   |   |

**Sheet: O2418 Guide**

| Bellwood Engineered Plastics, Inc.   CNC SETUP SHEET |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Part |   | 4417-02 Outer guide |   |   | Program |   | O2418\_RevD.nc |   |   |
| Part rev |   | D |   |   | Program rev |   | D |   |   |
| Customer |   | Chickahominy Beverage Packers, Inc. |   |   | Machine |   | M6, Haas VF-4SS |   |   |
| Material |   | Acetal copolymer sheet, blue, planed |   |   | Fixture |   | FX-118, tapped 3X 3/8-16 on R10.100 at 0 and ±30° |   |   |
| Blank |   | 16.75 x 6.00 x 1.000 |   |   | Spoilboard |   | 1/2 MDF, 17 x 6 |   |   |
| Work offset |   | G54. X0 centerline of guide, Y0 star axis (5.800 below front edge of blank), Z0 top of blank |   |   | Cycle time |   | FIRST RUN |   |   |
| Prepared by |   | J. Rojas |   |   | Sheet date |   | 01/13/2026 |   |   |
| SETUP STEPS |   |   |   |   |   |   |   |   |   |
| 1 | Clean FX-118. Lay down spoilboard with clearance holes open at the three screw positions. |   |   |   |   |   |   |   |   |
| 2 | Blank against front rail and left pin. Strap clamp at each of the four corners, no more than .75 onto the blank. |   |   |   |   |   |   |   |   |
| 3 | Pick up G54 X from the center slot and Y from the front rail of FX-118. Set Z0 on top of each blank. |   |   |   |   |   |   |   |   |
| 4 | Run to M00. Bracket holes, slots and engraving are complete at this point. |   |   |   |   |   |   |   |   |
| 5 | At M00 blow out the slots. Install 3X 3/8-16 x 2.25 SHCS with .065 washers through the slots into FX-118, 60 in-lb (.685 thread engagement, .563 minimum; the 2.00 screws used at Rev C are too short). Leave the corner clamps on. |   |   |   |   |   |   |   |   |
| 6 | Cycle start. Profile, chamfer. |   |   |   |   |   |   |   |   |
| 7 | Remove screws, then clamps. Deburr bottom edges .010 max. |   |   |   |   |   |   |   |   |
| TOOLS, IN ORDER OF USE |   |   |   |   |   |   |   |   |   |
| N block | T | Description | Flute length | Stick-out | H | D register = value | S | F | Use |
| N1 | 1 | 3/8 90° spot drill, carbide | 0.75 | 1.5 | 1 | n/a | 4000 | 20 | Spot 2X bracket holes |
| N7 | 7 | No. 7 drill, HSS 118° | 2.4 | 2.8 | 7 | n/a | 3500 | 15 | Drill 2X Ø.201 x .750 deep, full diameter |
| N10 | 10 | 1/4-20 spiral flute bottoming tap | 1 | 2.4 | 10 | n/a | 500 | 25 | Tap 2X 1/4-20 UNC-2B x .600 deep, rigid |
| N6 | 6 | 3/8 2 flute end mill, carbide | 1.125 | 1.6 | 6 | D6 = 0.375 | 8000 | 60 | Slots 3X .406 x 1.000 |
| N8 | 8 | 60° engraver, .010 tip | 0.25 | 1.2 | 8 | n/a | 10000 | 40 | Engrave 2 lines |
| N17 | 17 | 1/2 2 flute end mill, carbide, upcut, long | 1.5 | 1.9 | 17 | D17 = 0.500; D67 = 0.530 | 7500 | 60 | Profile, rough and finish |
| N9 | 9 | 1/2 90° chamfer mill, pointed | 0.25 | 1.5 | 9 | D9 = 0.140 | 8000 | 80 | Chamfer top edge .030 |
| FIRST PIECE INSPECTION |   |   |   |   |   |   |   |   |   |
| No. | Characteristic |   |   |   | Limits |   |   | Method |   |
| 1 | Guide face radius |   |   |   | 9.132 to 9.142 |   |   | CMM |   |
| 2 | Outside radius |   |   |   | 10.990 to 11.010 |   |   | CMM |   |
| 3 | Thickness |   |   |   | .985 to 1.015 |   |   | Micrometer |   |
| 4 | Slot width, 3X |   |   |   | .401 to .411 |   |   | Pin gage |   |
| 5 | Slot length, 3X |   |   |   | .995 to 1.005 |   |   | Caliper |   |
| 6 | Engraving |   |   |   | 4417-02 REV D / 2.875 BTL |   |   | Visual |   |
| 7 | Bracket hole thread, 2X |   |   |   | 1/4-20 UNC-2B |   |   | GO / NO-GO plug gage |   |
| 8 | Bracket hole full thread depth, 2X |   |   |   | .600 nominal, .595 minimum |   |   | GO plug gage, turns counted |   |
| 9 | Bracket hole tap drill diameter, 2X |   |   |   | .196 to .206 |   |   | Pin gage |   |
| 10 | Bracket hole tap drill depth, full diameter, 2X |   |   |   | .745 to .755 |   |   | Depth micrometer |   |
| 11 | Bracket hole location, X from centerline |   |   |   | 1.995 to 2.005; 3.495 to 3.505 |   |   | CMM |   |
| 12 | Bracket hole location, Y above star axis, 2X |   |   |   | 9.895 to 9.905 |   |   | CMM |   |
| 13 | Lead-in points P3 and P4, both ends, nominal |   |   |   | P3 X±6.8052 Y6.8052; P4 X±6.1169 Y6.7873 |   |   | CMM, for reference |   |
| SHEET HISTORY |   |   |   |   |   |   |   |   |   |
| D | 01/13/2026 | J. Rojas | ECN 0583. 2.875 bottle, 1.000 blank, screws 2.00 to 2.25 long. Added bracket holes, T1, T7 and T10. T17 replaces T3, the 1.030 cut is past T3's 1.00 flute. Limits to drawing Rev D. |   |   |   |   |   |   |
| C | 08/22/2023 | C. Dixon | ECN 0417. Guide radius limits. |   |   |   |   |   |   |
| B | 03/09/2021 | C. Dixon | Slots opened from .344 to .406. Screws were 5/16-18. |   |   |   |   |   |   |
| A | 10/02/2019 | C. Dixon | First issue. |   |   |   |   |   |   |

## O2417\_RevD.nc

[Open the file](output/O2417_RevD.nc) · machine code (G-code), 5 KB

```
%
O02417 (4417-01 INFEED STAR WHEEL)
(CUSTOMER  CHICKAHOMINY BEVERAGE PACKERS)
(PART  4417-01  REV D   PROGRAM REV D)
(MATERIAL  ACETAL COPOLYMER BLUE  1.000 SHEET)
(BLANK  15.00 X 15.00 X 1.000)
(MACHINE  M6 HAAS VF-4SS   FIXTURE FX-112)
(G54  X0 Y0 CENTER OF STAR   Z0 TOP OF BLANK)
(POCKET NO. 1 ON +X AXIS)
(REV D  01-13-26  JR  ECN 0583  2.875 BOTTLE - POCKET RADIUS 1.340 TO 1.4675)
(  THICKNESS .750 TO 1.000 - HUB BORE 3.000 TO 3.250 - HUB HOLES 4X TO 6X)
(  CBORE .350 TO .600 DEEP - ADDED .376 DOWEL HOLE)
(  LIGHTENING HOLES 10.000 TO 9.750 BC - ENGRAVING - T17 REPLACES T3)
(REV C  08-22-23  CD  ECN 0417  POCKET RADIUS 1.355 TO 1.340)
(REV B  03-09-21  CD  ADDED LIGHTENING HOLES)
(REV A  10-02-19  CD  FIRST RELEASE)
(TOOLS)
(T1  3/8 90 DEG SPOT DRILL)
(T2  11/32 DRILL)
(T5  9/16 FLAT BOTTOM CBORE)
(T11  23/64 DRILL) (D)
(T12  .3765 REAMER) (D)
(T17  1/2 2FL LONG ENDMILL 1.50 LOC) (D)
(T8  60 DEG ENGRAVER)
(T9  1/2 90 DEG CHAMFER MILL)

N1 (SPOT HUB BOLT HOLES AND DOWEL HOLE)
T1 M06 (3/8 90 DEG SPOT DRILL)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X0 Y0 S4000 M03
G43 H01 Z1. M83
G81 G98 Z-.1 R.1 F20. L0
G70 I2.25 J0. L6 (D)
X1.9486 Y1.125 (D)
G80
G00 Z1. M84
M05
G53 G00 Z0
M01

N2 (DRILL HUB BOLT HOLES THRU)
T2 M06 (11/32 DRILL)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X0 Y0 S3000 M03
G43 H02 Z1. M83
G83 G98 Z-1.1331 R.1 Q.25 F18. L0 (D)
G70 I2.25 J0. L6 (D)
G80
G00 Z1. M84
M05
G53 G00 Z0
M01

N5 (COUNTERBORE HUB BOLT HOLES)
T5 M06 (9/16 FLAT BOTTOM CBORE)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X0 Y0 S1800 M03
G43 H05 Z1. M83
G82 G98 Z-.6 R.1 P300 F8. L0 (D)
G70 I2.25 J0. L6 (D)
G80
G00 Z1. M84
M05
G53 G00 Z0
M01

N11 (DRILL DOWEL HOLE THRU)
T11 M06 (23/64 DRILL)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X1.9486 Y1.125 S3000 M03 (D)
G43 H11 Z1. M83
G83 G98 Z-1.1378 R.1 Q.25 F18. (D)
G80
G00 Z1. M84
M05
G53 G00 Z0
M01

N12 (REAM DOWEL HOLE THRU)
T12 M06 (.3765 REAMER)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X1.9486 Y1.125 S800 M03 (D)
G43 H12 Z1. M83
G85 G98 Z-1.1 R.1 F10. (D)
G80
G00 Z1. M84
M05
G53 G00 Z0
M01

N17 (HUB BORE AND LIGHTENING HOLES)
T17 M06 (1/2 2FL LONG ENDMILL 1.50 LOC)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X0 Y0 S7500 M03
G43 H17 Z1. M83
G00 Z.1
G01 Z-.3433 F15. (D)
G13 I.4 K1.6255 Q.4 D67 F60. (D)
G01 Z-.6867 F15. (D)
G13 I.4 K1.6255 Q.4 D67 F60. (D)
G01 Z-1.03 F15. (D)
G13 I.4 K1.6255 Q.4 D67 F60. (D)
G13 I1.6255 D17 F60. (FINISH BORE) (D)
G00 Z.5
(LIGHTENING HOLES 6X)
G00 X4.875 Y0. (D)
M97 P3000
G00 X2.4375 Y4.2219 (D)
M97 P3000
G00 X-2.4375 Y4.2219 (D)
M97 P3000
G00 X-4.875 Y0. (D)
M97 P3000
G00 X-2.4375 Y-4.2219 (D)
M97 P3000
G00 X2.4375 Y-4.2219 (D)
M97 P3000
G00 Z1. M84
M05
G53 G00 Z0
M01

N8 (ENGRAVE IDENTIFICATION)
T8 M06 (60 DEG ENGRAVER)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X-1.1 Y5.45 S10000 M03
G43 H08 Z1. M83
(D)
G47 P0 X-1.1 Y5.45 I0. J.1875 R.1 Z-.015 F40. E15. (4417-01 REV D)
(D)
G47 P0 X-.75 Y5.15 I0. J.1875 R.1 Z-.015 F40. E15. (2.875 BTL)
G00 Z1. M84
M05
G53 G00 Z0
G53 G00 Y0
M00 (INSTALL 6X 5/16-18 X 1.50 SHCS IN HUB - LEAVE CORNER CLAMPS ON)

N17 (OUTSIDE DIAMETER AND POCKETS)
T17 M06 (1/2 2FL LONG ENDMILL 1.50 LOC)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X8.25 Y.5 S7500 M03
G43 H17 Z1. M83
G00 Z.1
(OUTSIDE DIAMETER - ROUGH THEN FINISH)
G01 Z-.3433 F15. (D)
M97 P4000 D67 F60. (D)
G01 Z-.6867 F15. (D)
M97 P4000 D67 F60. (D)
G01 Z-1.03 F15. (D)
M97 P4000 D67 F60. (D)
M97 P4000 D17 F60. (D)
G00 Z.5
(POCKETS 12X - ROUGH AND FINISH)
G68 X0 Y0 R0.
M97 P5000
G68 X0 Y0 R30.
M97 P5000
G68 X0 Y0 R60.
M97 P5000
G68 X0 Y0 R90.
M97 P5000
G68 X0 Y0 R120.
M97 P5000
G68 X0 Y0 R150.
M97 P5000
G68 X0 Y0 R180.
M97 P5000
G68 X0 Y0 R210.
M97 P5000
G68 X0 Y0 R240.
M97 P5000
G68 X0 Y0 R270.
M97 P5000
G68 X0 Y0 R300.
M97 P5000
G68 X0 Y0 R330.
M97 P5000
G69
G00 Z1. M84
M05
G53 G00 Z0
M01

N9 (CHAMFER .030 TOP EDGE)
T9 M06 (1/2 90 DEG CHAMFER MILL)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X8.25 Y.5 S8000 M03
G43 H09 Z1. M83
(POCKETS AND OUTSIDE DIAMETER 12X)
G68 X0 Y0 R0.
M97 P5500
G68 X0 Y0 R30.
M97 P5500
G68 X0 Y0 R60.
M97 P5500
G68 X0 Y0 R90.
M97 P5500
G68 X0 Y0 R120.
M97 P5500
G68 X0 Y0 R150.
M97 P5500
G68 X0 Y0 R180.
M97 P5500
G68 X0 Y0 R210.
M97 P5500
G68 X0 Y0 R240.
M97 P5500
G68 X0 Y0 R270.
M97 P5500
G68 X0 Y0 R300.
M97 P5500
G68 X0 Y0 R330.
M97 P5500
G69
G00 Z1. M84
M05
G53 G00 Z0
G53 G00 Y0
M30

N3000 (LIGHTENING HOLE 1.750 DIA)
G00 Z.1
G01 Z-.3433 F15. (D)
G13 I.4 K.875 Q.4 D17 F60. (D)
G01 Z-.6867 F15. (D)
G13 I.4 K.875 Q.4 D17 F60. (D)
G01 Z-1.03 F15. (D)
G13 I.4 K.875 Q.4 D17 F60. (D)
G00 Z.5
M99

N4000 (OUTSIDE DIAMETER 14.250)
G01 G41 X7.625 Y.5
G03 X7.125 Y0 R.5
G02 I-7.125 J0
G03 X7.625 Y-.5 R.5
G01 G40 X8.25
G00 Y.5
M99

N5000 (ONE POCKET - ROUGH AND FINISH)
G00 X7.6395 Y0
G00 Z.1
G01 Z-.3433 F15. (D)
G13 I.4 K1.4675 Q.4 D67 F60. (D)
G01 Z-.6867 F15. (D)
G13 I.4 K1.4675 Q.4 D67 F60. (D)
G01 Z-1.03 F15. (D)
G13 I.4 K1.4675 Q.4 D67 F60. (D)
G00 Z.5
G00 X7.1711 Y2.6979
G00 Z.1
G01 Z-1.03 F15. (D)
M97 P6000 D17 F60. (D)
G00 Z.5
M99

N5500 (ONE POCKET - CHAMFER)
G00 X7.1711 Y2.6979
G00 Z.1
G01 Z-.1 F30.
M97 P6000 D9 F80.
G00 Z.5
M99

N6000 (POCKET PROFILE AT 0 DEG)
G01 G41 X6.6881 Y2.5685
G01 X6.8822 Y1.8441
G02 X6.9833 Y1.4139 R7.125 (D)
G02 X6.9219 Y1.2801 R.125 (D)
G03 X6.9219 Y-1.2801 R1.4675 (D)
G02 X6.9833 Y-1.4139 R.125 (D)
G02 X6.8822 Y-1.8441 R7.125
G01 X6.6881 Y-2.5685
G01 G40 X7.1711 Y-2.6979
M99
%
```

## O2418\_RevD.nc

[Open the file](output/O2418_RevD.nc) · machine code (G-code), 3 KB

```
%
O02418 (4417-02 OUTER GUIDE)
(CUSTOMER  CHICKAHOMINY BEVERAGE PACKERS)
(PART  4417-02  REV D   PROGRAM REV D)
(MATERIAL  ACETAL COPOLYMER BLUE  1.000 SHEET)
(BLANK  16.75 X 6.00 X 1.000)
(MACHINE  M6 HAAS VF-4SS   FIXTURE FX-118)
(G54  X0 CENTERLINE OF GUIDE  Y0 STAR AXIS  Z0 TOP OF BLANK)
(STAR AXIS IS 5.800 BELOW FRONT EDGE OF BLANK)
(REV D  01-13-26  JR  ECN 0583  2.875 BOTTLE - GUIDE RADIUS 9.010 TO 9.137)
(  THICKNESS .750 TO 1.000 - ADDED 2X 1/4-20 TAPPED HOLES - ENGRAVING)
(  SCREWS 2.00 TO 2.25 LONG - T17 REPLACES T3)
(REV C  08-22-23  CD  ECN 0417  GUIDE RADIUS 9.018 TO 9.010)
(REV B  03-09-21  CD  SLOTS WERE .344 WIDE)
(REV A  10-02-19  CD  FIRST RELEASE)
(TOOLS)
(T1  3/8 90 DEG SPOT DRILL) (D)
(T7  NO. 7 DRILL) (D)
(T10  1/4-20 BOTTOMING TAP) (D)
(T6  3/8 2FL ENDMILL 1.125 LOC)
(T8  60 DEG ENGRAVER)
(T17  1/2 2FL LONG ENDMILL 1.50 LOC) (D)
(T9  1/2 90 DEG CHAMFER MILL)

N1 (SPOT BRACKET HOLES 2X)
T1 M06 (3/8 90 DEG SPOT DRILL)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X2. Y9.9 S4000 M03 (D)
G43 H01 Z1. M83
G81 G98 Z-.1 R.1 F20. (D)
X3.5 (D)
G80
G00 Z1. M84
M05
G53 G00 Z0
M01

N7 (DRILL BRACKET HOLES 2X .750 DEEP FULL DIA)
T7 M06 (NO. 7 DRILL)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X2. Y9.9 S3500 M03 (D)
G43 H07 Z1. M83
G83 G98 Z-.8103 R.1 Q.25 F15. (D)
X3.5 (D)
G80
G00 Z1. M84
M05
G53 G00 Z0
M01

N10 (TAP BRACKET HOLES 2X 1/4-20 X .600 DEEP)
T10 M06 (1/4-20 BOTTOMING TAP)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X2. Y9.9 S500 M03 (D)
G43 H10 Z1. M83
G84 G98 Z-.65 R.1 F25. (D)
X3.5 (D)
G80
G00 Z1. M84
M05
G53 G00 Z0
M01

N6 (MOUNTING SLOTS 3X)
T6 M06 (3/8 2FL ENDMILL 1.125 LOC)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X0 Y10.1 S8000 M03
G43 H06 Z1. M83
G68 X0 Y0 R30.
M97 P3000
G68 X0 Y0 R0.
M97 P3000
G68 X0 Y0 R-30.
M97 P3000
G69
G00 Z1. M84
M05
G53 G00 Z0
M01

N8 (ENGRAVE IDENTIFICATION)
T8 M06 (60 DEG ENGRAVER)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X-3.6 Y9.85 S10000 M03
G43 H08 Z1. M83
(D)
G47 P0 X-3.6 Y9.85 I0. J.1875 R.1 Z-.015 F40. E15. (4417-02 REV D)
(D)
G47 P0 X-3.6 Y9.55 I0. J.1875 R.1 Z-.015 F40. E15. (2.875 BTL)
G00 Z1. M84
M05
G53 G00 Z0
G53 G00 Y0
M00 (INSTALL 3X 3/8-16 X 2.25 SHCS AND WASHERS IN SLOTS)

N17 (PROFILE)
T17 M06 (1/2 2FL LONG ENDMILL 1.50 LOC)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X-.5 Y12.1 S7500 M03
G43 H17 Z1. M83
G00 Z.1
G01 Z-.3433 F15. (D)
M97 P4000 D67 F60. (D)
G01 Z-.6867 F15. (D)
M97 P4000 D67 F60. (D)
G01 Z-1.03 F15. (D)
M97 P4000 D67 F60. (D)
(FINISH)
M97 P4000 D17 F60. (D)
G00 Z1. M84
M05
G53 G00 Z0
M01

N9 (CHAMFER .030 TOP EDGE)
T9 M06 (1/2 90 DEG CHAMFER MILL)
G00 G17 G40 G49 G80 G90 G98 G69
G00 G54 X-.5 Y12.1 S8000 M03
G43 H09 Z1. M83
G00 Z.1
G01 Z-.1 F30.
M97 P4000 D9 F80.
G00 Z1. M84
M05
G53 G00 Z0
G53 G00 Y0
M30

N3000 (ONE SLOT .406 X 1.000)
G00 X0 Y10.1
G00 Z.1
G01 Z-.2575 F12. (D)
M97 P3500
G01 Z-.515 F12. (D)
M97 P3500
G01 Z-.7725 F12. (D)
M97 P3500
G01 Z-1.03 F12. (D)
M97 P3500 (D)
G00 Z.5
M99

N3500 (SLOT PROFILE)
G01 G41 D6 X.203 Y10.1 F60.
G01 Y10.397
G03 X-.203 R.203
G01 Y9.803
G03 X.203 R.203
G01 Y10.1
G01 G40 X0
M99

N4000 (GUIDE PROFILE)
G01 G41 X-.5 Y11.5
G03 X0 Y11. R.5
G02 X7.5952 Y7.957 R11.
G02 X7.5993 Y7.5993 R.25
G01 X6.8052 Y6.8052 (D)
G02 X6.1169 Y6.7873 R.5 (D)
G03 X-6.1169 Y6.7873 R9.137 (D)
G02 X-6.8052 Y6.8052 R.5 (D)
G01 X-7.5993 Y7.5993
G02 X-7.5952 Y7.957 R.25
G02 X0 Y11. R11.
G03 X.5 Y11.5 R.5
G01 G40 Y12.1
G00 X-.5
M99
%
```
