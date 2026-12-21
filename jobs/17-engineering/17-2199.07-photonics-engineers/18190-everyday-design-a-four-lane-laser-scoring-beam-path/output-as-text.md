# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0417-300\_A\_layout.dxf

[Open the file](output/26-0417-300_A_layout.dxf) · CAD drawing (DXF), 270 KB

```
Drawing with 962 objects on the layers 0, Defpoints, BORDER, MACHINE, ROLL, WEB, HOOD, SLOT, CENTER, HIDDEN, DIM, TEXT, OUTLINE, BEAM, IF-ANNOTATION, LSR-PART, LSR-HIDDEN, LSR-RAIL, LSR-TUBE, LSR-BEAM, LSR-DIM, LSR-TEXT, LSR-ITEM, LSR-TABLE, LSR-POL
Text in the drawing:
LACKAWANNA CONVERTING MACHINERY, INC.  SCRANTON, PA
SR-1400 S/N 1400-2291  LASER MODULE INTERFACE
DRAWN
C. WOOD
CHECKED
K. ANDERSON
DATE
01/22/2026
DRAWING NO.
1400-2291-100
REV
B
SCALE / SHEET
1:10   1 of 1
OPERATOR SIDE
DRIVE SIDE
BACKING ROLL DIA 150
ROLL HOOD, TOP Z 1278
CROSS TIE 100 x 100
WEB, TOP OF ROLL Z 1150
LASER SHELF
FRAME SLOT, BOTH SIDES
FRONT ELEVATION, LOOKING DOWNSTREAM
HOOD 180 OVERALL IN Y
FRAME SLOT 90 WIDE
WEB
TRAVEL
SIDE VIEW FROM DRIVE SIDE
PLAN
LASER SHELF
WEB 1340 MAX THIS ORDER
CROSS TIE ABOVE
WEB TRAVEL (+Y)
NOTES
1. DIMENSIONS IN MILLIMETERS. MODEL SPACE IS FULL SIZE; BORDER IS SCALED 10:1.
2. X ZERO IS MACHINE CENTERLINE, Y ZERO IS BACKING ROLL CENTERLINE, Z ZERO IS FLOOR.
3. LASER SHELF: TOP AT Z 820, RATED 250 KG, TAPPED M10 ON 50 GRID. KEEP LASER AND LASER OPTICS INSIDE THE SHELF OUTLINE.
4. NOTHING ABOVE THE SHELF UP TO Z 1900.
5. SCORE RAIL MOUNTS BETWEEN THE SIDE FRAMES. RAIL AND HEADS MAY OCCUPY Y -160 TO +90 ABOVE THE HOOD, UP TO Z 1640.
6. BEAM ENTERS THROUGH THE DRIVE SIDE FRAME SLOT, 90 x 180. BEAM AXIS AT RAIL MAY BE SET ANYWHERE FROM Z 1355 TO Z 1465.
7. HOOD IS FIXED. SCORE SLOT IN HOOD TOP IS 24 WIDE IN Y, FULL WEB WIDTH.
8. VIEW ORIGINS IN MODEL SPACE (X, Y): FRONT 1900, 620.  SIDE 5450, 620.  PLAN 1900, 4600.
REV
DATE
CHANGE
A
12/18/2025
FIRST ISSUE
B
01/22/2026
LASER SHELF EXTENDED TO Y -1600
H1
H2
H3
H4
LASER
RAIL
LASER SHELF (REF)
CROSS TIE (REF)
1
7
16
4
6
18
19
9
RAIL DRAWN DASHED SO THAT
THE HEADS BEHIND IT CAN BE SEEN
EXP. OUT
M2
LX-102-600
WATER,
RF
1
3
7
8
10
4
6
5
WEB
H1
H2
H3
H4
LASER SHELF (REF)
LX-102-600
WATER, RF
1
3
16
4
6
16
18
17
10
8
9
19
BEAM AXIS Z 1418.75
LENS PLANE Z 1308.75
HOOD TOP Z 1278
TOP OF ROLL Z 1150
8
10
15
11-14
DETAIL A, HEAD AND HOOD, FROM DRIVE SIDE, 1:5
LASER
IN
OUT
6
16
7
16
5
4
M2
M1
3
RISER, NOTE 9
DETAIL B, PERISCOPE FROM DRIVE SIDE, 1:5
LASER, BEAM +Y
M1
M2
TO WEB, -Z
FIRST SPLITTER, HEAD 4
TO HEADS 3, 2, 1
E
E
E
POLARIZATION AT THE SPLITTERS: S
LASER TO M1: TRAVEL +Y. E ALONG Z, VERTICAL, AS THE LASER
LEAVES IT STANDING ON ITS BASE.
M1 TURNS +Y TO +Z IN THE Y-Z PLANE. E IS IN THAT PLANE (P) AND
TURNS WITH THE BEAM, SO IT COMES OUT ALONG Y.
M2 TURNS +Z TO -X IN THE X-Z PLANE. E ALONG Y IS SQUARE TO
THAT PLANE (S) AND STAYS ALONG Y.
SPLITTERS TURN -X TO -Z IN THE X-Z PLANE. E ALONG Y IS S.
THE LASER MUST LIE PARALLEL TO Y ON ITS BASE. DO NOT TURN IT
ON ITS SIDE OR ADD A FOLD.
POLARIZATION, SCHEMATIC, NOT TO SCALE
HEADS AT PRODUCT A POSITIONS, NFP-2210
HEAD POSITIONS, X FROM MACHINE CENTERLINE, MM
PRODUCT
WEB SPEED
M/MIN
HEAD 1
HEAD 2
HEAD 3
HEAD 4
A  NFP-2210  (DRAWN)
300
-630
-300
+30
+360
B  NFP-3145
250
-555
-265
+25
+315
C  NFP-4080
180
-485
-230
+25
+280
SPLITTERS, CELL HEIGHT AND PATH LENGTH
HEAD
ITEM
OPTIC
CELL HEIGHT
OFFSET, MM
BEAM AT
HEAD, Z
PATH, MM
PRODUCT A
PATH, MM
PRODUCT B
PATH, MM
PRODUCT C
1
14
MR-38
+4.40
1423.15
1983.2
1908.2
1838.2
2
13
SP-38-50
+2.93
1421.68
1651.7
1616.7
1581.7
3
12
SP-38-33
+1.47
1420.22
1320.2
1325.2
1325.2
4
11
SP-38-25
0
1418.75
988.8
1033.8
1068.8
PATH IS EXPANDER OUTPUT LENS TO FOCUSING LENS. + OFFSET IS UP FROM THE HEAD 4 BEAM AXIS.
NOTES
1.
DIMENSIONS IN MM. MODEL SPACE FULL SIZE, BORDER 10:1. X ZERO IS MACHINE CENTERLINE,
+ TO DRIVE SIDE. Y ZERO IS BACKING ROLL CENTERLINE, + DOWNSTREAM. Z ZERO IS FLOOR.
2.
MACHINE GEOMETRY IS 1400-2291-100 REV B, NOT MOVED. ITS NOTES AND SOME LABELS ARE
ON FROZEN LAYER IF-ANNOTATION. DESIGN VALUES ARE FROM WORKBOOK 26-0417-CALC.
3.
LASER 10.2 µm, 600 W. BEAM 7.0 DIA AT WINDOW, 14.1 DIA AFTER THE 2.0X EXPANDER. SPOT AT
WEB 0.175 NOMINAL.
4.
SHUTTER IS DIRECTLY ON THE LASER FRONT, BEFORE M1. BEAM IS ENCLOSED FROM LASER
TO LENS.
5.
EACH SPLITTER LIFTS THE BEAM IT PASSES BY 1.47. RAISE EACH CELL BY THE OFFSET IN THE
TABLE SO THE BEAM FALLS ON THE LENS CENTER.
6.
LENS PLANE IS AT Z 1308.75 WITH THE SLIDE AT MID TRAVEL. FINAL FOCUS BY TEST, SLIDE ±8.
KEEP AT LEAST 10 FROM LENS CELL TO HOOD.
7.
MOVE ALL FOUR HEADS TOGETHER WITH THE SHUTTER CLOSED. TUBES BETWEEN HEADS
CANNOT CLOSE BELOW 110.
8.
CUT FIXED TUBES (ITEM 16) FROM ONE LENGTH: 90, 42, 198.75 AND 200 BETWEEN FACES. THE
TUBE THROUGH THE FRAME SLOT ENDS AT X 760.
9.
RISER 78 HIGH UNDER ITEM 6, SHELF TO POST FOOT. MADE PART, NOT IN LS-PL-07. TO BE
DETAILED.
10.
RAIL IS CENTERED ON THE MACHINE, 30 TO EACH SIDE FRAME. HEAD 4 TUBE (ITEM 18) RUNS
335 TO 415 OVER THE THREE PRODUCTS.
11.
ITEM 2 (CHILLER) STANDS ON THE FLOOR AND ITEM 20 (PURGE KIT) IS PIPED. NEITHER IS
DRAWN.
12.
GUARDING, FUME EXTRACTION AND CONTROLS ARE NOT PART OF THIS DRAWING.
PARTS LIST (COSTS AND STOCK IN 26-0417-CALC)
ITEM
PART NO.
DESCRIPTION
QTY
SPARE
1
LX-102-600
CO2 LASER, 10.2 µm, 600 W
1
-
2
CH-9
CHILLER, 9 kW (NOT DRAWN)
1
-
3
BS-1000
SAFETY SHUTTER AND DUMP
1
-
4
MB-50
CORNER MIRROR BLOCK, M1 AND M2
2
-
5
MR-50
FOLD MIRROR, 50.8 DIA
2
-
6
PP-480
PERISCOPE POST
1
-
7
BX-20
BEAM EXPANDER, 2.0X
1
-
8
RL-1500
SCORE RAIL, 1500 LONG
1
-
9
RB-2
RAIL END BRACKETS, SET OF 2
1
-
10
LSH-38
SCORE HEAD
4
-
11
SP-38-25
BEAMSPLITTER 25%, HEAD 4
1
1
12
SP-38-33
BEAMSPLITTER 33%, HEAD 3
1
1
13
SP-38-50
BEAMSPLITTER 50%, HEAD 2
1
1
14
MR-38
HEAD MIRROR, HEAD 1
1
1
15
FL-38-6.25
FOCUSING LENS, F 158.75
4
1
16
BT-F
BEAM TUBE, FIXED, CUT TO SUIT
1
-
17
BT-T1
TELESCOPING TUBE, 110 TO 210
3
-
18
BT-T2
TELESCOPING TUBE, 300 TO 560
1
-
19
BT-EC
END CAP
1
-
20
PK-4
PURGE KIT (NOT DRAWN)
1
-
REV
DATE
CHANGE
A
02/13/2026
FIRST ISSUE
LASER SCORE BEAM DELIVERY LAYOUT, JOB 26-0417, SR-1400 S/N 1400-2291
P. ESPOSITO
02/13/2026
26-0417-300
A
```

## 26-0417-300\_A\_layout.pdf

[Open the file](output/26-0417-300_A_layout.pdf) · PDF, 771 KB

1 drawn or scanned page (771 KB).

## 26-0417-CALC.xlsx

[Open the file](output/26-0417-CALC.xlsx) · Excel workbook, 74 KB

**Sheet: Summary**

| 26-0417-CALC Rev A   Laser score beam delivery, design workbook |   |   |   |   |
|---|---|---|---|---|
| Job 26-0417, Nescopeck Flexible Packaging, SR-1400 s/n 1400-2291. Layout drawing 26-0417-300 Rev A. Design guide LS-DG-210 Rev E. |   |   |   |   |
| Result |   |   |   |   |
| Item | Selected | Value | Unit | Basis |
| Laser | LX-102-600 | 0.745 | of rated | Worst product is A. 10.6 µm is ruled out by Product B: 2.5 times the energy and a melted lip in the trial. |
| Chiller | CH-9 | 9 | kW | Laser heat load 8.0 kW |
| Expander | BX-20 | 14.0562 | mm beam | On the periscope post, output face at Z 1180 |
| Lens | FL-38-6.25 | 0.1748 | mm spot | Mean of all heads and products. Lab spot 0.180. |
| Splitters, heads 4 / 3 / 2 / 1 | SP-38-25, SP-38-33, SP-38-50, MR-38 | 0.0083 | from mean | Largest difference in head share at nominal values |
| Rail | RL-1500 | 1418.75 | mm, Z | Beam axis at rail, above floor |
| Beam height at laser |   | 938 | mm, Z |   |
| Lens cell to hood |   | 18.75 | mm | Limit 10 |
| Parts, module only |   | 82184 | USD | Standard cost, module without spares |
| Parts, total with spares |   | 83749 | USD | Standard cost, LS-PL-07 Rev 14 |
| Checks passed |   | 49 | checks | Checks sheet |
| Checks failed |   | 0 | checks | Checks sheet |
| Setup in brief |   |   |   |   |
|   | Product A | Product B | Product C |   |
| Laser power, W | 447 | 417 | 422 |   |
| Percent of rated | 0.745 | 0.695 | 0.7033 |   |
| Line energy at web, J/m | 21 | 23.5 | 33 |   |
| PWM frequency, kHz | 65 | 55 | 40 |   |
| Assumptions and open points |   |   |   |   |
| 1. Riser under the periscope post. LS-OD-031 ends the PP-480 level with the underside of the lower mirror block. With this laser the block sits 78 mm above the shelf, so the post needs a 78 mm riser. It is not in LS-PL-07 and has to be detailed and made. |   |   |   |   |
| 2. Splitter tolerance. Shares are within ±1% at nominal values, but the ±1.5 point coating tolerance can push the spread past ±3%. Measure R at receiving and power at every head at commissioning. See Tolerance sheet. |   |   |   |   |
| 3. Beam quality. The guide sets the spot at the maximum M² of 1.2. If the laser comes in near 1.1 the spot falls out of the ±10% band on the small side. Measure the spot at commissioning. See Tolerance sheet. |   |   |   |   |
| 4. Line energies come from a straight-line fit of the lab depth data at 10.2 µm, rounded to 0.1 J/m. Void pass P29 is left out. |   |   |   |   |
| 5. Beam size at the expander is taken at its input face, multiplied by the magnification, with the waist at the output face. |   |   |   |   |
| 6. Shares are equal by splitter choice only. There is no separate power trim at a head, so the laser is set by the lowest head and the others run up to 1.3% higher. |   |   |   |   |
| 7. Weights of optics, post and shutter are not on LS-PL-07. The laser is under 120 kg against the 250 kg shelf rating. |   |   |   |   |
| 8. The chiller stands on the floor. Its position is not set by the interface drawing and is left to the machine layout. |   |   |   |   |
| 9. Guarding, fume extraction and controls are separate and not covered. |   |   |   |   |
| Sheets |   |   |   |   |
| Inputs | Data, sources, selected parts and layout choices. Change a yellow cell and everything follows. |   |   |   |
| Line energy | Lab data and fit |   |   |   |
| Geometry | Head positions, splitter offsets, path lengths, tubes |   |   |   |
| Beam and spot | Beam size, spot, aperture, irradiance |   |   |   |
| Power | Shares, laser power, power at each head, PWM |   |   |   |
| Selection | Parts considered and why |   |   |   |
| Tolerance | Coating and M² sensitivity |   |   |   |
| Checks | LS-DG-210 sections 4 to 7, interface and parts limits |   |   |   |
| Setup table | For the commissioning technician |   |   |   |
| Parts list | For purchasing |   |   |   |
| LS-PL-07 data | Standard parts data behind the lookups |   |   |   |

**Sheet: Inputs**

| Inputs and sources |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = typed input. Yellow = design choice. Black = formula or lookup. Axes per LS-DG-210 section 2: X across web (+ drive side), Y in web travel, Z above floor. mm unless stated. |   |   |   |   |   |
| 1. Products |   |   |   |   |   |
| Item | Unit | Product A | Product B | Product C | Source |
| Customer code |   | NFP-2210 | NFP-3145 | NFP-4080 | Data sheet LS-F-07, Feb 2, 2026, section 1 |
| Web width with trim | mm | 1340 | 1180 | 1040 | Data sheet LS-F-07, Feb 2, 2026, section 1 |
| Edge trim, each side | mm | 10 | 10 | 10 | Data sheet LS-F-07, Feb 2, 2026, section 1 |
| Lanes |   | 4 | 4 | 4 | Data sheet LS-F-07, Feb 2, 2026, section 1 |
| Slit width | mm | 330 | 290 | 255 | Data sheet LS-F-07, Feb 2, 2026, section 1 |
| Score position from operator-side edge of lane | mm | 30 | 25 | 25 | Data sheet LS-F-07, Feb 2, 2026, section 1 |
| Maximum web speed | m/min | 300 | 250 | 180 | Data sheet LS-F-07, Feb 2, 2026, section 1 |
| Target score depth | µm | 10 | 15 | 17 | Data sheet LS-F-07, Feb 2, 2026, section 1 |
| Depth tolerance | ± µm | 2 | 2 | 2 | Data sheet LS-F-07, Feb 2, 2026, section 1 |
| Check: lanes + trim = web width |   | OK | OK | OK | Formula |
| 2. Selected parts (drives every sheet) |   |   |   |   |   |
| Item | Unit | Value |   |   | Source |
| Laser |   | LX-102-600 |   |   | Design choice, see Selection and Checks |
| Chiller |   | CH-9 |   |   | Design choice, see Selection and Checks |
| Beam expander |   | BX-20 |   |   | Design choice, see Selection and Checks |
| Focusing lens |   | FL-38-6.25 |   |   | Design choice, see Selection and Checks |
| Head 4 splitter (first from laser) |   | SP-38-25 |   |   | Design choice, see Selection and Checks |
| Head 3 splitter |   | SP-38-33 |   |   | Design choice, see Selection and Checks |
| Head 2 splitter |   | SP-38-50 |   |   | Design choice, see Selection and Checks |
| Head 1 mirror (last head) |   | MR-38 |   |   | Design choice, see Selection and Checks |
| Fold mirrors M1, M2 |   | MR-50 |   |   | Design choice, see Selection and Checks |
| Rail |   | RL-1500 |   |   | Design choice, see Selection and Checks |
| 3. Optical data of selected parts |   |   |   |   |   |
| Item | Unit | Value |   |   | Source |
| Wavelength | µm | 10.2 |   |   | LS-PL-07 lookup |
| Rated power | W | 600 |   |   | LS-PL-07 lookup |
| M² (maximum) |   | 1.2 |   |   | LS-PL-07 lookup |
| Beam diameter at output window, nominal | mm | 7 |   |   | LS-PL-07 lookup |
| Beam diameter tolerance | ± mm | 0.3 |   |   | LS-PL-07 lookup |
| Data-sheet divergence, full angle | mrad | 2.2 |   |   | LS-PL-07 lookup |
| Maximum PWM frequency | kHz | 100 |   |   | LS-PL-07 lookup |
| Laser body length | mm | 1240 |   |   | LS-PL-07 lookup |
| Laser body width | mm | 270 |   |   | LS-PL-07 lookup |
| Laser body height | mm | 230 |   |   | LS-PL-07 lookup |
| Beam exit height above base | mm | 118 |   |   | LS-PL-07 lookup |
| Laser heat load | kW | 8 |   |   | LS-PL-07 lookup |
| Chiller capacity | kW | 9 |   |   | LS-PL-07 lookup |
| Expander magnification | x | 2 |   |   | LS-PL-07 lookup |
| Expander transmission | % | 97.5 |   |   | LS-PL-07 lookup |
| Expander output clear aperture | mm | 24 |   |   | LS-PL-07 lookup |
| Expander irradiance limit | W/cm² | 4000 |   |   | LS-PL-07 lookup |
| Lens focal length | mm | 158.75 |   |   | LS-PL-07 lookup |
| Lens transmission | % | 99 |   |   | LS-PL-07 lookup |
| Lens clear aperture | mm | 34.3 |   |   | LS-PL-07 lookup |
| Lens irradiance limit | W/cm² | 3000 |   |   | LS-PL-07 lookup |
| Head 4 splitter R | % | 24.8 |   |   | LS-PL-07 lookup |
| Head 4 splitter T | % | 74.9 |   |   | LS-PL-07 lookup |
| Head 3 splitter R | % | 33.2 |   |   | LS-PL-07 lookup |
| Head 3 splitter T | % | 66.5 |   |   | LS-PL-07 lookup |
| Head 2 splitter R | % | 50 |   |   | LS-PL-07 lookup |
| Head 2 splitter T | % | 49.6 |   |   | LS-PL-07 lookup |
| Head 1 mirror R | % | 99.5 |   |   | LS-PL-07 lookup |
| Splitter clear aperture, normal incidence | mm | 34.3 |   |   | LS-PL-07 lookup |
| Splitter thickness | mm | 3 |   |   | LS-PL-07 lookup |
| Splitter irradiance limit | W/cm² | 1000 |   |   | LS-PL-07 lookup |
| Head 1 mirror clear aperture | mm | 34.3 |   |   | LS-PL-07 lookup |

… (60 more rows in the original file)

**Sheet: Line energy**

| Line energy from lab trial LAB-26-011 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All powers and line energies are at the web, below the lens. Trial spot 0.180 mm. Straight-line fit of depth against line energy, solved for target depth. |   |   |   |   |   |   |   |   |   |   |   |
| Pass no. | Sample | Wavelength, µm | Speed, m/min | Power at web, W | Line energy, J/m | Depth, µm | Width, mm |   | Product A | Product B | Product C |
| P01 | A | 10.2 | 120 | 20 | 10 | 3.6 | 0.19 | 10.2 µm |   |   |   |
| P02 | A | 10.2 | 120 | 20 | 10 | 3.3 | 0.18 | Slope, µm per J/m | 0.5982 | 0.7488 | 0.607 |
| P03 | A | 10.2 | 120 | 26 | 13 | 5.1 | 0.19 | Intercept, µm | -2.5616 | -2.605 | -3.006 |
| P04 | A | 10.2 | 120 | 26 | 13 | 5.3 | 0.19 | R² | 0.9979 | 0.9992 | 0.9997 |
| P05 | A | 10.2 | 120 | 32 | 16 | 6.8 | 0.19 | Line energy for target depth, J/m | 21 | 23.5 | 33 |
| P06 | A | 10.2 | 120 | 32 | 16 | 7.1 | 0.19 | Width at that energy, mm | 0.2008 | 0.1998 | 0.2135 |
| P07 | A | 10.2 | 120 | 38 | 19 | 8.9 | 0.2 |   |   |   |   |
| P08 | A | 10.2 | 120 | 38 | 19 | 8.8 | 0.2 | 10.6 µm |   |   |   |
| P09 | A | 10.2 | 120 | 44 | 22 | 10.7 | 0.2 | Slope, µm per J/m | 0.59 | 0.2995 | 0.571 |
| P10 | A | 10.2 | 120 | 44 | 22 | 10.5 | 0.2 | Intercept, µm | -2.78 | -2.375 | -2.708 |
| P21 | A | 10.2 | 60 | 19 | 19 | 8.8 | 0.2 | R² | 0.9974 | 0.9996 | 0.9994 |
| P22 | A | 10.2 | 180 | 57 | 19 | 8.8 | 0.2 | Line energy for target depth, J/m | 21.7 | 58 | 34.5 |
| P23 | A | 10.2 | 240 | 76 | 19 | 8.8 | 0.2 | Width at that energy, mm | 0.1988 | 0.207 | 0.2171 |
| P11 | A | 10.6 | 120 | 20 | 10 | 3.2 | 0.19 |   |   |   |   |
| P12 | A | 10.6 | 120 | 20 | 10 | 3.1 | 0.19 | Power at web per head at maximum speed, W |   |   |   |
| P13 | A | 10.6 | 120 | 26 | 13 | 4.9 | 0.19 | 10.2 µm | 105 | 97.9167 | 99 |
| P14 | A | 10.6 | 120 | 26 | 13 | 4.8 | 0.19 | 10.6 µm | 108.5 | 241.667 | 103.5 |
| P15 | A | 10.6 | 120 | 32 | 16 | 6.7 | 0.19 |   |   |   |   |
| P16 | A | 10.6 | 120 | 32 | 16 | 6.6 | 0.2 | Product B needs about 2.5 times the energy at 10.6 µm |   |   |   |
| P17 | A | 10.6 | 120 | 38 | 19 | 8.2 | 0.19 | as at 10.2 µm, and the lab saw a raised, melted lip 15 to |   |   |   |
| P18 | A | 10.6 | 120 | 38 | 19 | 8.7 | 0.2 | 25 µm high along both edges at 10.6 µm. 10.2 µm cut |   |   |   |
| P19 | A | 10.6 | 120 | 44 | 22 | 10.3 | 0.2 | clean on all three. This sets the wavelength. |   |   |   |
| P20 | A | 10.6 | 120 | 44 | 22 | 10.1 | 0.2 |   |   |   |   |
| P24 | B | 10.2 | 120 | 24 | 12 | 6.5 | 0.2 |   |   |   |   |
| P25 | B | 10.2 | 120 | 24 | 12 | 6.3 | 0.19 |   |   |   |   |
| P26 | B | 10.2 | 120 | 32 | 16 | 9.1 | 0.19 |   |   |   |   |
| P27 | B | 10.2 | 120 | 32 | 16 | 9.5 | 0.19 |   |   |   |   |
| P28 | B | 10.2 | 120 | 40 | 20 | 12.5 | 0.21 |   |   |   |   |
| P30 | B | 10.2 | 120 | 40 | 20 | 12.4 | 0.2 |   |   |   |   |
| P31 | B | 10.2 | 120 | 48 | 24 | 15.4 | 0.2 |   |   |   |   |
| P32 | B | 10.2 | 120 | 48 | 24 | 15.3 | 0.2 |   |   |   |   |
| P33 | B | 10.2 | 120 | 56 | 28 | 18.3 | 0.2 |   |   |   |   |
| P34 | B | 10.2 | 120 | 56 | 28 | 18.4 | 0.2 |   |   |   |   |
| P35 | B | 10.6 | 120 | 60 | 30 | 6.6 | 0.19 |   |   |   |   |
| P36 | B | 10.6 | 120 | 60 | 30 | 6.6 | 0.19 |   |   |   |   |
| P37 | B | 10.6 | 120 | 80 | 40 | 9.6 | 0.2 |   |   |   |   |
| P38 | B | 10.6 | 120 | 80 | 40 | 9.7 | 0.2 |   |   |   |   |
| P39 | B | 10.6 | 120 | 100 | 50 | 12.7 | 0.2 |   |   |   |   |
| P40 | B | 10.6 | 120 | 100 | 50 | 12.5 | 0.21 |   |   |   |   |
| P41 | B | 10.6 | 120 | 120 | 60 | 15.4 | 0.21 |   |   |   |   |
| P42 | B | 10.6 | 120 | 120 | 60 | 15.6 | 0.21 |   |   |   |   |
| P43 | B | 10.6 | 120 | 140 | 70 | 18.7 | 0.21 |   |   |   |   |
| P44 | B | 10.6 | 120 | 140 | 70 | 18.6 | 0.21 |   |   |   |   |
| P45 | C | 10.2 | 120 | 36 | 18 | 7.8 | 0.19 |   |   |   |   |
| P46 | C | 10.2 | 120 | 36 | 18 | 7.9 | 0.2 |   |   |   |   |
| P47 | C | 10.2 | 120 | 46 | 23 | 11.1 | 0.2 |   |   |   |   |
| P48 | C | 10.2 | 120 | 46 | 23 | 11 | 0.21 |   |   |   |   |
| P49 | C | 10.2 | 120 | 56 | 28 | 14 | 0.21 |   |   |   |   |
| P50 | C | 10.2 | 120 | 56 | 28 | 13.9 | 0.21 |   |   |   |   |
| P51 | C | 10.2 | 120 | 66 | 33 | 17.1 | 0.21 |   |   |   |   |
| P52 | C | 10.2 | 120 | 66 | 33 | 17.1 | 0.21 |   |   |   |   |
| P53 | C | 10.2 | 120 | 76 | 38 | 20 | 0.22 |   |   |   |   |
| P54 | C | 10.2 | 120 | 76 | 38 | 20 | 0.22 |   |   |   |   |
| P55 | C | 10.6 | 120 | 36 | 18 | 7.8 | 0.19 |   |   |   |   |
| P56 | C | 10.6 | 120 | 36 | 18 | 7.5 | 0.2 |   |   |   |   |
| P57 | C | 10.6 | 120 | 46 | 23 | 10.4 | 0.2 |   |   |   |   |
| P58 | C | 10.6 | 120 | 46 | 23 | 10.3 | 0.2 |   |   |   |   |

… (7 more rows in the original file)

**Sheet: Geometry**

| Head positions, splitter offsets and path lengths |   |   |   |   |   |
|---|---|---|---|---|---|
| 1. Head positions, X from machine centerline |   |   |   |   |   |
|   | Head 1 | Head 2 | Head 3 | Head 4 | Method |
| Product A, X, mm | -630 | -300 | 30 | 360 | Half the total slit width to operator side, plus lanes, plus score position |
| Product B, X, mm | -555 | -265 | 25 | 315 | Half the total slit width to operator side, plus lanes, plus score position |
| Product C, X, mm | -485 | -230 | 25 | 280 | Half the total slit width to operator side, plus lanes, plus score position |
| 2. Space between heads and telescoping tubes, mm |   |   |   |   |   |
|   | Head 1 to 2 | Head 2 to 3 | Head 3 to 4 | Frame tube to head 4 | Method |
| Product A, face to face | 200 | 200 | 200 | 335 | Pitch less head width; tube end X less head 4 drive-side face |
| Product B, face to face | 160 | 160 | 160 | 380 | Pitch less head width; tube end X less head 4 drive-side face |
| Product C, face to face | 125 | 125 | 125 | 415 | Pitch less head width; tube end X less head 4 drive-side face |
| 3. Splitter displacement |   |   |   |   |   |
| Angle inside ZnSe, degrees | 17.1352 |   |   |   | Snell, 45° incidence |
| Displacement per splitter, mm | 1.4673 |   |   |   | t sin(45 - θ) / cos θ |
| Direction | Up (+Z) |   |   |   | The splitter sends its beam down, so the plate leans "/" in the front view. Going -X, the ray bends toward the plate normal, upward, and leaves parallel and higher. |
| 4. Cell height, beam height and path length, expander output lens to focusing lens, mm |   |   |   |   |   |
|   | Head 1 | Head 2 | Head 3 | Head 4 | Method |
| Optic in cell | MR-38 | SP-38-50 | SP-38-33 | SP-38-25 | Rising reflectivity from the laser end, mirror last |
| Splitters passed before this head | 3 | 2 | 1 | 0 | Beam enters from drive side, head 4 first |
| Cell height offset above nominal axis, mm | 4.4019 | 2.9346 | 1.4673 | 0 | Cell is raised to follow the beam; reflected beam then falls on the lens axis |
| Beam height at head, Z | 1423.15 | 1421.68 | 1420.22 | 1418.75 | Beam axis at rail + offset |
| Path length, Product A | 1983.15 | 1651.68 | 1320.22 | 988.75 | Expander to M2, M2 to head, head optic down to lens |
| Path length, Product B | 1908.15 | 1616.68 | 1325.22 | 1033.75 | Expander to M2, M2 to head, head optic down to lens |
| Path length, Product C | 1838.15 | 1581.68 | 1325.22 | 1068.75 | Expander to M2, M2 to head, head optic down to lens |
| 5. Fixed beam path, mm |   |   |   |   |   |
| Laser window to fold mirror M1 | 200 |   |   |   | M1 is at Y 0 |
| Laser window to expander input lens | 282 |   |   |   | Used for the beam size at the expander |
| Periscope rise, M1 to M2 | 480.75 |   |   |   | PP-480 range is 380 to 560 |
| Expander output lens to M2 | 238.75 |   |   |   |   |
| Fixed tube 1: shutter to M1 block | 90 |   |   |   | BT-F, cut to suit |
| Fixed tube 2: M1 block to expander | 42 |   |   |   | BT-F |
| Fixed tube 3: expander to M2 block | 198.75 |   |   |   | BT-F |
| Fixed tube 4: M2 block through frame slot | 200 |   |   |   | BT-F |
| Total fixed tube | 530.75 |   |   |   | One BT-F (1000) covers it |
| Laser rear face, Y | -1440 |   |   |   |   |
| Rear of water and RF space, Y | -1560 |   |   |   | Must stay on the shelf |
| Underside of M1 block and PP-480 above shelf | 78 |   |   |   | LS-OD-031 ends the post level with the underside of the lower block. A riser of this height is needed under the post. It is not in LS-PL-07 and is to be detailed. |

**Sheet: Beam and spot**

| Beam size and spot at every head and product |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Max M² from LS-PL-07, 1/e² diameters. Spot d = 4 M² λ f / (π D), D = beam diameter at the lens. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Beam at the expander |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Nominal | Min dia | Max dia |   |   |   |   |   |   |   |   |   |
| Dia at laser, mm |   | 7 | 6.7 | 7.3 |   |   |   |   |   |   |   |   |   |
| Divergence, mrad |   | 2.2264 | 2.326 | 2.1349 |   | θ = 4 M² λ / (π D), full angle. Data-sheet value is 2.2 mrad at 7.0 mm, so the two agree. |   |   |   |   |   |   |   |
| Dia at M1, mm |   | 7.0141 | 6.7161 | 7.3125 |   | D(z) = √(D² + (θ z)²), from the waist at the laser window. |   |   |   |   |   |   |   |
| Dia at exp. in, mm |   | 7.0281 | 6.732 | 7.3248 |   | Expander multiplies the diameter. Waist is set at its output lens (LS-DG-210 section 3). |   |   |   |   |   |   |   |
| Dia at exp. out, mm |   | 14.0562 | 13.4641 | 14.6496 |   |   |   |   |   |   |   |   |   |
| Divergence out, mrad |   | 1.1087 | 1.1575 | 1.0638 |   |   |   |   |   |   |   |   |   |
| Dia at M2, mm |   | 14.0587 | 13.4669 | 14.6518 |   |   |   |   |   |   |   |   |   |
| 2. Every head at every product position |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | Head | Path, mm | Beam at lens, nominal, mm | Spot, nominal, mm | Against lab spot | Beam at lens, min dia, mm | Spot, min dia, mm | Against lab spot | Beam at lens, max dia, mm | Spot, max dia, mm | Against lab spot | Growth at ±0.5 mm | Waist below focal plane, mm |
| A | 1 | 1983.15 | 14.2271 | 0.1739 | -0.0339 | 13.6583 | 0.1811 | 0.0063 | 14.8007 | 0.1672 | -0.0714 | 0.0382 | 0.2803 |
| A | 2 | 1651.68 | 14.175 | 0.1745 | -0.0304 | 13.5991 | 0.1819 | 0.0107 | 14.7546 | 0.1677 | -0.0684 | 0.0377 | 0.2309 |
| A | 3 | 1320.22 | 14.1322 | 0.1751 | -0.0274 | 13.5505 | 0.1826 | 0.0143 | 14.7167 | 0.1681 | -0.0661 | 0.0373 | 0.1806 |
| A | 4 | 988.75 | 14.0989 | 0.1755 | -0.0251 | 13.5126 | 0.1831 | 0.0172 | 14.6873 | 0.1684 | -0.0642 | 0.037 | 0.1296 |
| B | 1 | 1908.15 | 14.2145 | 0.174 | -0.0331 | 13.644 | 0.1813 | 0.0074 | 14.7895 | 0.1673 | -0.0707 | 0.038 | 0.2692 |
| B | 2 | 1616.68 | 14.17 | 0.1746 | -0.03 | 13.5935 | 0.182 | 0.0111 | 14.7502 | 0.1677 | -0.0682 | 0.0376 | 0.2256 |
| B | 3 | 1325.22 | 14.1328 | 0.1751 | -0.0275 | 13.5512 | 0.1826 | 0.0143 | 14.7172 | 0.1681 | -0.0661 | 0.0373 | 0.1814 |
| B | 4 | 1033.75 | 14.1028 | 0.1754 | -0.0254 | 13.5171 | 0.183 | 0.0168 | 14.6908 | 0.1684 | -0.0644 | 0.0371 | 0.1365 |
| C | 1 | 1838.15 | 14.2032 | 0.1742 | -0.0323 | 13.6311 | 0.1815 | 0.0083 | 14.7795 | 0.1674 | -0.07 | 0.0379 | 0.2588 |
| C | 2 | 1581.68 | 14.1652 | 0.1747 | -0.0297 | 13.588 | 0.1821 | 0.0115 | 14.7459 | 0.1678 | -0.0679 | 0.0376 | 0.2203 |
| C | 3 | 1325.22 | 14.1328 | 0.1751 | -0.0275 | 13.5512 | 0.1826 | 0.0143 | 14.7172 | 0.1681 | -0.0661 | 0.0373 | 0.1814 |
| C | 4 | 1068.75 | 14.1061 | 0.1754 | -0.0256 | 13.5208 | 0.183 | 0.0166 | 14.6936 | 0.1684 | -0.0646 | 0.0371 | 0.142 |
| Growth is worked for the smallest spot of the three, which has the shortest depth of focus. "Waist below focal plane" is the small focus shift because the beam has diverged slightly by the time it reaches the lens; take it out with the lens slide (Setup table). Spherical aberration of the meniscus … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Clear aperture and peak irradiance at full rated laser power |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Optic |   | Largest beam, mm | 1.5 x beam, mm | Clear aperture, mm | Projected at 45°, mm | Aperture result | Smallest beam, mm | Power on optic, W | Peak, W/cm² | Limit, W/cm² | Irradiance result |   |   |
| M1 fold mirror |   | 7.3125 | 10.9687 | 45.7 | 32.3099 | PASS | 6.7161 | 600 | 3387.3 | 5000 | PASS |   |   |
| Expander, input |   | 7.3248 | 10.9872 | 14 | 14 | PASS | 6.732 | 600 | 3371.31 | 4000 | PASS |   |   |
| Expander, output |   | 14.6496 | 21.9743 | 24 | 24 | PASS | 13.4641 | 600 | 842.828 | 4000 | PASS |   |   |
| M2 fold mirror |   | 14.6518 | 21.9777 | 45.7 | 32.3099 | PASS | 13.4669 | 600 | 842.473 | 5000 | PASS |   |   |
| Head 4 splitter |   | 14.8007 | 22.201 | 34.3 | 24.2501 | PASS | 13.4641 | 600 | 842.828 | 1000 | PASS |   |   |
| Head 3 splitter |   | 14.8007 | 22.201 | 34.3 | 24.2501 | PASS | 13.4641 | 449.4 | 631.278 | 1000 | PASS |   |   |
| Head 2 splitter |   | 14.8007 | 22.201 | 34.3 | 24.2501 | PASS | 13.4641 | 298.851 | 419.8 | 1000 | PASS |   |   |
| Head 1 mirror |   | 14.8007 | 22.201 | 34.3 | 24.2501 | PASS | 13.4641 | 148.23 | 208.221 | 5000 | PASS |   |   |
| Focusing lens |   | 14.8007 | 22.201 | 34.3 | 34.3 | PASS | 13.4641 | 149.425 | 209.9 | 3000 | PASS |   |   |
| Aperture uses the beam at the top of the diameter tolerance, irradiance the bottom, so both are worst case. Irradiance takes the full beam at normal incidence (no credit for the 45° footprint) and ignores losses upstream. Peak = 2P / (π w²) = 8P / (π D²). |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Power**

| Power shares, laser power and power at every head |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 1. Share of the beam reaching each head |   |   |   |   |   |   |
|   | Head 4 | Head 3 | Head 2 | Head 1 | Mean | Method |
| Optic | SP-38-25 | SP-38-33 | SP-38-50 | MR-38 |   | Order the beam meets them |
| R, % | 24.8 | 33.2 | 50 | 99.5 |   | LS-PL-07 nominal |
| T, % | 74.9 | 66.5 | 49.6 | none |   | LS-PL-07 nominal |
| Share at the splitter line, % | 24.8 | 24.8668 | 24.9043 | 24.5815 | 24.7881 | Transmissions before the head x its own R |
| Difference from mean | 0.0005 | 0.0032 | 0.0047 | -0.0083 |   | Limit ±3% |
| Lowest share, % | 24.5815 |   |   |   |   |   |
| 2. Losses common to all heads |   |   |   |   |   |   |
| M1 fold mirror, R % | 99.5 | Air and purge losses ignored (LS-DG-210 section 6). |   |   |   |   |
| Expander, T % | 97.5 | Shutter is open aperture, no loss. |   |   |   |   |
| M2 fold mirror, R % | 99.5 | Lab powers were measured at the web below the lens, so the lens loss is counted here. |   |   |   |   |
| Focusing lens, T % | 99 |   |   |   |   |   |
| Common transmission, % | 95.5622 |   |   |   |   |   |
| Laser to web, lowest head, % | 23.4906 |   |   |   |   |   |
| 3. Laser power |   |   |   |   |   |   |
|   | Product A | Product B | Product C |   |   |   |
| Line energy at web, J/m | 21 | 23.5 | 33 | Line energy sheet, at the laser wavelength |   |   |
| Maximum speed, m/s | 5 | 4.1667 | 3 |   |   |   |
| Power needed at web per head, W | 105 | 97.9167 | 99 | Line energy x speed |   |   |
| Laser power, W | 447 | 417 | 422 | So that the lowest head gets the full line energy; rounded up to 1 W |   |   |
| Percent of rated | 0.745 | 0.695 | 0.7033 | Limit 80% |   |   |
| Power following line speed, W per m/min | 1.49 | 1.668 | 2.3444 | Laser W for each m/min of web speed |   |   |
| Laser power at 30 m/min, W | 44.7 | 50.04 | 70.3333 | Laser is off below this speed (data sheet section 3) |   |   |
| 4. Power at every head at maximum speed |   |   |   |   |   |   |
|   | Head 1 | Head 2 | Head 3 | Head 4 |   | Method |
| Product A, power at web, W | 105.003 | 106.382 | 106.222 | 105.936 |   | Laser power x common transmission x share |
| line energy, J/m | 21.0006 | 21.2763 | 21.2443 | 21.1873 |   | Power / speed |
| expected depth, µm | 10.0001 | 10.1651 | 10.1459 | 10.1118 |   | From the lab fit |
| Product B, power at web, W | 97.9558 | 99.242 | 99.0928 | 98.8266 |   | Laser power x common transmission x share |
| line energy, J/m | 23.5094 | 23.8181 | 23.7823 | 23.7184 |   | Power / speed |
| expected depth, µm | 14.9977 | 15.2288 | 15.202 | 15.1541 |   | From the lab fit |
| Product C, power at web, W | 99.1304 | 100.432 | 100.281 | 100.011 |   | Laser power x common transmission x share |
| line energy, J/m | 33.0435 | 33.4773 | 33.427 | 33.3372 |   | Power / speed |
| expected depth, µm | 17.0514 | 17.3147 | 17.2842 | 17.2297 |   | From the lab fit |
| 5. PWM frequency |   |   |   |   |   |   |
|   | Product A | Product B | Product C |   |   |   |
| Smallest spot, all heads and tolerance, mm | 0.1672 | 0.1673 | 0.1674 |   |   |   |
| Lowest frequency for half-spot overlap, kHz | 59.8242 | 49.8159 | 35.8431 | Pulse pitch no more than half the spot |   |   |
| Frequency set, kHz | 65 | 55 | 40 | Next 5 kHz step with at least 5% in hand; keep it fixed as speed falls |   |   |
| Pulse pitch at maximum speed, mm | 0.0769 | 0.0758 | 0.075 |   |   |   |
| Overlap, part of smallest spot | 0.5398 | 0.5471 | 0.552 | At least 50% |   |   |

**Sheet: Selection**

| Selection of laser, expander, lens, rail and chiller |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Laser: power needed for each product, at the line energy for its wavelength |   |   |   |   |   |   |   |   |   |   |   |   |
| Laser | Wave-length, µm | Rated, W | Product A, W | Product B, W | Product C, W | Worst, % of rated | PWM OK | Length for body, rear space and shutter, mm | Fits ahead of M1 | Active | Result | Remark |
| LX-102-250 | 10.2 | 250 | 446.987 | 416.833 | 421.445 | 1.7879 | yes | 1080 | yes | yes | FAIL | Under half the power needed |
| LX-102-450 | 10.2 | 450 | 446.987 | 416.833 | 421.445 | 0.9933 | yes | 1310 | yes | yes | FAIL | Can only just reach Product A, nothing in hand |
| LX-102-600 | 10.2 | 600 | 446.987 | 416.833 | 421.445 | 0.745 | yes | 1430 | yes | yes | PASS | SELECTED |
| LX-106-400 | 10.6 | 400 | 461.887 | 1028.78 | 440.602 | 2.572 | yes | 1310 | yes | yes | FAIL | Product B out of reach at 10.6 µm |
| LX-106-600 | 10.6 | 600 | 461.887 | 1028.78 | 440.602 | 1.7146 | yes | 1430 | yes | yes | FAIL | Product B out of reach at 10.6 µm |
| LX-106-1000 | 10.6 | 1000 | 461.887 | 1028.78 | 440.602 | 1.0288 | yes | 1770 | no | yes | FAIL | Product B over rated power, melted lip, and too long for shelf |
| LX-106-300F | 10.6 | 300 | 461.887 | 1028.78 | 440.602 | 3.4293 | no | 2090 | no | no | FAIL | Obsolete, 5 kHz PWM |
| PWM column uses the fastest product at the selected spot. Only LX-102-600 passes. The length leaves out the tube to M1; the LX-106-1000 fails without it. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Expander and lens: every 38 mm lens with every expander, at the selected layout |   |   |   |   |   |   |   |   |   |   |   |   |
| Expander | Lens | f, mm | Cell bottom to hood, mm | Rail axis Z needed, mm | Spot, smallest nominal, mm | Spot, largest nominal, mm | Spot, smallest with tolerance | Spot, largest with tolerance | 1.5 x largest beam, mm | Splitter irradiance, W/cm² | Result | Why not |
| BX-15 | FL-38-2.5 | 63.5 | -76.5 | 1323.5 | 0.0907 | 0.0931 | 0.0875 | 0.0971 | 16.9632 | 1498.36 | FAIL | hood. rail height. spot. splitter irradiance. |
| BX-15 | FL-38-3.75 | 95.25 | -44.75 | 1355.25 | 0.136 | 0.1396 | 0.1311 | 0.1456 | 16.9793 | 1498.36 | FAIL | hood. spot. splitter irradiance. |
| BX-15 | FL-38-5.0 | 127 | -13 | 1387 | 0.1811 | 0.1861 | 0.1747 | 0.1939 | 16.9957 | 1498.36 | FAIL | hood. splitter irradiance. |
| BX-15 | FL-38-6.25 | 158.75 | 18.75 | 1418.75 | 0.2261 | 0.2325 | 0.2181 | 0.2423 | 17.0123 | 1498.36 | FAIL | spot. splitter irradiance. |
| BX-15 | FL-38-7.5 | 190.5 | 50.5 | 1450.5 | 0.271 | 0.2788 | 0.2615 | 0.2905 | 17.0292 | 1498.36 | FAIL | spot. splitter irradiance. |
| BX-20 | FL-38-2.5 | 63.5 | -76.5 | 1323.5 | 0.0696 | 0.0702 | 0.0669 | 0.0733 | 22.1799 | 842.828 | FAIL | hood. rail height. spot. |
| BX-20 | FL-38-3.75 | 95.25 | -44.75 | 1355.25 | 0.1044 | 0.1053 | 0.1004 | 0.1099 | 22.1868 | 842.828 | FAIL | hood. spot. |
| BX-20 | FL-38-5.0 | 127 | -13 | 1387 | 0.1392 | 0.1404 | 0.1338 | 0.1465 | 22.1939 | 842.828 | FAIL | hood. spot. |
| BX-20 | FL-38-6.25 | 158.75 | 18.75 | 1418.75 | 0.1739 | 0.1755 | 0.1672 | 0.1831 | 22.201 | 842.828 | PASS |   |
| BX-20 | FL-38-7.5 | 190.5 | 50.5 | 1450.5 | 0.2086 | 0.2105 | 0.2005 | 0.2197 | 22.2083 | 842.828 | FAIL | spot. |
| BX-25 | FL-38-2.5 | 63.5 | -76.5 | 1323.5 | 0.0561 | 0.0563 | 0.0538 | 0.0587 | 27.5735 | 539.41 | FAIL | hood. rail height. spot. splitter aperture. |
| BX-25 | FL-38-3.75 | 95.25 | -44.75 | 1355.25 | 0.0841 | 0.0844 | 0.0807 | 0.0881 | 27.577 | 539.41 | FAIL | hood. spot. splitter aperture. |
| BX-25 | FL-38-5.0 | 127 | -13 | 1387 | 0.1121 | 0.1125 | 0.1076 | 0.1174 | 27.5807 | 539.41 | FAIL | hood. spot. splitter aperture. |
| BX-25 | FL-38-6.25 | 158.75 | 18.75 | 1418.75 | 0.1401 | 0.1406 | 0.1345 | 0.1468 | 27.5844 | 539.41 | FAIL | spot. splitter aperture. |
| BX-25 | FL-38-7.5 | 190.5 | 50.5 | 1450.5 | 0.1681 | 0.1687 | 0.1614 | 0.1761 | 27.5881 | 539.41 | FAIL | spot. splitter aperture. |
| BX-30 | FL-38-2.5 | 63.5 | -76.5 | 1323.5 | 0.0468 | 0.0469 | 0.045 | 0.049 | 33.0227 | 374.59 | FAIL | hood. rail height. spot. splitter aperture. |
| BX-30 | FL-38-3.75 | 95.25 | -44.75 | 1355.25 | 0.0702 | 0.0704 | 0.0674 | 0.0735 | 33.0247 | 374.59 | FAIL | hood. spot. splitter aperture. |
| BX-30 | FL-38-5.0 | 127 | -13 | 1387 | 0.0937 | 0.0938 | 0.0899 | 0.0979 | 33.0268 | 374.59 | FAIL | hood. spot. splitter aperture. |
| BX-30 | FL-38-6.25 | 158.75 | 18.75 | 1418.75 | 0.1171 | 0.1173 | 0.1124 | 0.1224 | 33.029 | 374.59 | FAIL | spot. splitter aperture. |
| BX-30 | FL-38-7.5 | 190.5 | 50.5 | 1450.5 | 0.1405 | 0.1407 | 0.1348 | 0.1469 | 33.0311 | 374.59 | FAIL | spot. splitter aperture. |
| The smallest and largest path lengths of the selected layout are used, corrected for the change in lens height. BX-25 with FL-38-7.5 makes the spot nominally but the beam is too large for a 38.1 mm splitter at 45°, and the 50.8 mm splitters do not fit the LSH-38 head. LSH-28 heads and FL-28 lenses … |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Rail, chiller and telescoping tubes |   |   |   |   |   |   |   |   |   |   |   |   |
| Part | Size | Required |   | Result |   |   |   |   |   |   |   |   |
| RL-1200 | 1200 | End gap 20 to 50 |   | FAIL |   |   |   |   |   |   |   |   |
| RL-1500 | 1500 | End gap 20 to 50 |   | PASS |   |   |   |   |   |   |   |   |
| RL-1800 | 1800 | End gap 20 to 50 |   | FAIL |   |   |   |   |   |   |   |   |
| CH-5 | 5 | Laser heat load, kW |   | FAIL |   |   |   |   |   |   |   |   |
| CH-9 | 9 | Laser heat load, kW |   | PASS |   |   |   |   |   |   |   |   |
| CH-15 | 15 | Laser heat load, kW |   | PASS |   |   |   |   |   |   |   |   |
| CH-9 is the smallest chiller that covers the laser (8.0 kW). With the shutter closed the dump can add up to 0.6 kW, still inside 9 kW. CH-15 also passes but is larger than needed and not in stock. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tolerance**

| Sensitivity: splitter coating tolerance and beam quality |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Not a LS-DG-210 acceptance check (the guide checks shares at data-sheet nominals). Here to guide receiving inspection and commissioning. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Splitter R at the ends of the ±1.5 point coating tolerance (T moves the opposite way) |   |   |   |   |   |   |   |   |   |   |   |   |
| Case, head 4 / 3 / 2 | R head 4, % | R head 3, % | R head 2, % | Share 4, % | Share 3, % | Share 2, % | Share 1, % | Lowest against mean | Highest against mean | Laser for Product A by lowest-head rule, % of rated | Depth in highest head, Product B, µm | Depth in highest head, Product C, µm |
| + / + / + | 26.3 | 34.7 | 51.5 | 26.3 | 25.4698 | 24.5707 | 22.8338 | -0.079 | 0.0608 | 0.802 | 17.6617 | 20.0658 |
| + / + / - | 26.3 | 34.7 | 48.5 | 26.3 | 25.4698 | 23.1394 | 24.2579 | -0.0667 | 0.0608 | 0.7914 | 17.394 | 19.7611 |
| + / - / + | 26.3 | 31.7 | 51.5 | 26.3 | 23.2678 | 25.7047 | 23.8876 | -0.0614 | 0.0609 | 0.787 | 17.2836 | 19.6354 |
| + / - / - | 26.3 | 31.7 | 48.5 | 26.3 | 23.2678 | 24.2073 | 25.3775 | -0.0613 | 0.061 | 0.787 | 17.2836 | 19.6354 |
| - / + / + | 23.3 | 34.7 | 51.5 | 23.3 | 26.5108 | 25.5749 | 23.767 | -0.06 | 0.0695 | 0.786 | 17.4153 | 19.7853 |
| - / + / - | 23.3 | 34.7 | 48.5 | 23.3 | 26.5108 | 24.0851 | 25.2494 | -0.06 | 0.0696 | 0.786 | 17.4153 | 19.7853 |
| - / - / + | 23.3 | 31.7 | 51.5 | 23.3 | 24.2188 | 26.7553 | 24.864 | -0.0599 | 0.0795 | 0.786 | 17.6 | 19.9955 |
| - / - / - | 23.3 | 31.7 | 48.5 | 23.3 | 24.2188 | 25.1967 | 26.4147 | -0.0598 | 0.0659 | 0.786 | 17.3428 | 19.7027 |
| Worst |   |   |   |   |   |   |   | -0.079 | 0.0795 | 0.802 | 17.6617 | 20.0658 |
| At nominal values the heads are within ±1% of each other. If all coatings fell at the ends of tolerance together the spread would pass ±3%, laser power on Product A would just pass 80%, and the highest head would cut past the depth window on Products B (17 µm) and C (19 µm). Measure R of the … |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Spot if the laser beats its maximum M² (Product A, head 2, nominal diameter) |   |   |   |   |   |   |   |   |   |   |   |   |
| M² | Spot, mm | Against lab spot |   |   |   |   |   |   |   |   |   |   |
| 1.2 | 0.1745 | -0.0304 |   |   |   |   |   |   |   |   |   |   |
| 1.15 | 0.1674 | -0.0698 |   |   |   |   |   |   |   |   |   |   |
| 1.1 | 0.1603 | -0.1094 |   |   |   |   |   |   |   |   |   |   |
| 1.05 | 0.1532 | -0.1491 |   |   |   |   |   |   |   |   |   |   |
| 1 | 0.146 | -0.1889 |   |   |   |   |   |   |   |   |   |   |
| LS-DG-210 section 3 sets layout at the maximum M², and the design passes on that basis. A better laser focuses smaller, and near M² 1.1 the spot would leave the ±10% band around the lab spot. Measure the spot with a scanning slit at commissioning. If it is under 0.162 mm, re-check the line energies … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Checks against LS-DG-210 sections 4 to 7 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| No. | LS-DG-210 | Requirement | Limit | Design value | Margin | Result | Where |
| Spot |   |   |   |   |   |   |   |
| 1 | 4 | Spot below lab spot, all heads, products and both ends of diameter tolerance | 0.1 | 0.0714 | 0.0286 | PASS | Beam and spot |
| 2 | 4 | Spot above lab spot, same cases | 0.1 | 0.0172 | 0.0828 | PASS | Beam and spot |
| 3 | 4 | Largest less smallest spot, all heads and products, nominal, part of mean | 0.05 | 0.0091 | 0.0409 | PASS | Beam and spot |
| 4 | 4 | Spot growth at ±0.5 mm | 0.1 | 0.0382 | 0.0618 | PASS | Beam and spot |
| Optics |   |   |   |   |   |   |   |
| 5 | 5 | Clear aperture over 1.5 x beam, least margin on all optics, mm | 0 | 2.0257 | 2.0257 | PASS | Beam and spot part 3 |
| 6 | 5 | Head entry aperture: 34 dia less twice the largest beam offset, against 1.5 x beam, mm | 22.201 | 25.1963 | 2.9952 | PASS | Last splitters see the beam off the head axis |
| 7 | 5 | Peak irradiance, highest part of its limit at full rated power | 1 | 0.8428 | 0.1572 | PASS | Beam and spot part 3 |
| 8 | 5 | Peak irradiance on first splitter, W/cm² | 1000 | 842.828 | 157.172 | PASS | Beam and spot part 3 |
| 9 | 5 | Head shares within ±3% of mean, largest difference | 0.03 | 0.0083 | 0.0217 | PASS | Power part 1 |
| 10 | 5 | Splitters in order of rising reflectivity from laser, mirror last | rising | 24.8 / 33.2 / 50 / 99.5 |   | PASS | R %, heads 4, 3, 2, 1 |
| 11 | 5 | s-polarization at splitters | E along Y | E along Y |   | PASS | By layout: laser E is along Z. M1 turns +Y to +Z, which takes E from Z to Y. M2 turns +Z to -X with E square to the plane, so it stays along Y. Splitters turn -X to -Z in the X-Z plane, so E along Y is s. |
| 12 | 5 | Cell height offset within head adjustment, largest, mm | 6 | 4.4019 | 1.5981 | PASS | Geometry part 4 |
| Laser power |   |   |   |   |   |   |   |
| 13 | 6 | Line energy in the lowest head at maximum speed, least excess over requirement, J/m | 0 | 0.0006 | 0.0006 | PASS | Power part 4 |
| 14 | 6 | Laser power for worst product, part of rated | 0.8 | 0.745 | 0.055 | PASS | Power part 3 |
| 15 | 6 | Pulse overlap at maximum speed, part of smallest spot | 0.5 | 0.5398 | 0.0398 | PASS | Power part 5 |
| 16 | 6 | PWM frequency within laser limit, kHz | 100 | 65 | 35 | PASS | Power part 5 |
| 17 | data sheet | Expected depth, largest difference from target, all heads, µm | 2 | 0.3147 | 1.6853 | PASS | Power part 4 |
| 18 | data sheet | Score width at the set line energy, mm | 0.15 to 0.25 | 0.20 / 0.20 / 0.21 |   | PASS | Lab fit, products A / B / C |
| Mechanical |   |   |   |   |   |   |   |
| 19 | 7 | Laser body to side frame, mm | 10 | 45 | 35 | PASS | Laser is the closest shelf part |
| 20 | 7 | M2 block to side frame, mm | 10 | 140 | 130 | PASS |   |
| 21 | 7 | Bottom of lens cell to hood, mm | 10 | 18.75 | 8.75 | PASS | Set by lens focal length |
| 22 | 7 | Underside of rail to hood, mm | 10 | 60.75 | 50.75 | PASS |   |
| 23 | 7 | Head 1 to operator side frame, mm | 10 | 85 | 75 | PASS | Product A |
| 24 | 7 | Space between adjacent heads, least, mm | 100 | 125 | 25 | PASS | Product C |
| 25 | 7 | Tubes between heads (BT-T1), shortest, mm | 110 | 125 | 15 | PASS |   |
| 26 | 7 | Tubes between heads (BT-T1), longest, mm | 210 | 200 | 10 | PASS |   |
| 27 | 7 | Frame tube to head 4 (BT-T2), shortest, mm | 300 | 335 | 35 | PASS |   |
| 28 | 7 | Frame tube to head 4 (BT-T2), longest, mm | 560 | 415 | 145 | PASS |   |
| 29 | 7 | Total fixed tube within one BT-F, mm | 1000 | 530.75 | 469.25 | PASS |   |
| 30 | 7 | Shutter directly after laser, before any fold mirror |   | as required |   | PASS | Drawing 26-0417-300, directly on laser front face |
| 31 | 7 | Beam enclosed from laser to lens |   | as required |   | PASS | Tubes, blocks and heads end to end; BT-EC on head 1 |
| Machine interface and parts |   |   |   |   |   |   |   |
| 32 | interface | Beam axis at rail, above lowest, mm | 1355 | 1418.75 | 63.75 | PASS | 1400-2291-100 note 6 |
| 33 | interface | Beam axis at rail, below highest, mm | 1465 | 1418.75 | 46.25 | PASS | 1400-2291-100 note 6 |
| 34 | interface | Periscope rise, over PP-480 minimum, mm | 380 | 480.75 | 100.75 | PASS | LS-PL-07 |
| 35 | interface | Periscope rise, under PP-480 maximum, mm | 560 | 480.75 | 79.25 | PASS | LS-PL-07 |
| 36 | interface | Top of heads under envelope, Z mm | 1640 | 1483.75 | 156.25 | PASS | 1400-2291-100 note 5 |
| 37 | interface | Rail upstream face inside envelope, Y mm | -160 | -150 | 10 | PASS | 1400-2291-100 note 5 |
| 38 | interface | Heads downstream face inside envelope, Y mm | 90 | 55 | 35 | PASS | 1400-2291-100 note 5 |
| 39 | interface | Water and RF space inside shelf edge, mm | 0 | 40 | 40 | PASS | Laser rear end |
| 40 | interface | Laser body inside shelf inner edge, mm | 0 | 25 | 25 | PASS |   |
| 41 | interface | Post inside shelf downstream edge, mm | 0 | 150 | 150 | PASS |   |
| 42 | interface | Beam tube to frame slot side, mm | 0 | 15 | 15 | PASS | Slot passage, 10 mm rule does not apply |
| 43 | interface | Beam tube to frame slot bottom, mm | 0 | 68.75 | 68.75 | PASS |   |
| 44 | interface | Beam tube to frame slot top, mm | 0 | 51.25 | 51.25 | PASS |   |
| 45 | interface | Beam in hood score slot: 1.5 x beam at hood top, mm | 24 | 17.9007 | 6.0993 | PASS | Slot is 24 wide in Y |
| 46 | LS-PL-07 | Rail end gap, over RB-2 minimum, mm | 20 | 30 | 10 | PASS | Both ends |
| 47 | LS-PL-07 | Rail end gap, under RB-2 maximum, mm | 50 | 30 | 20 | PASS | Both ends |
| 48 | LS-PL-07 | Chiller capacity over laser heat load plus full dump load, kW | 8.6 | 9 | 0.4 | PASS | Dump load counted on top, conservative |
| 49 | LS-PL-07 | Shutter and dump rating over laser rated power, W | 600 | 1000 | 400 | PASS |   |

**Sheet: Setup table**

| Setup table for commissioning |   |   |   |   |
|---|---|---|---|---|
| Job 26-0417. Heads are numbered from the operator side: head 1 is nearest the operator side frame. |   |   |   |   |
|   | Product A | Product B | Product C | Note |
| Customer code | NFP-2210 | NFP-3145 | NFP-4080 |   |
| Maximum web speed, m/min | 300 | 250 | 180 |   |
| Head positions, X mm from machine centerline, + to drive side |   |   |   |   |
| Head 1 | -630 | -555 | -485 | Operator side |
| Head 2 | -300 | -265 | -230 |   |
| Head 3 | 30 | 25 | 25 |   |
| Head 4 | 360 | 315 | 280 | Drive side, first to receive the beam |
| Laser |   |   |   |   |
| Target depth, µm | 10 ± 2 | 15 ± 2 | 17 ± 2 |   |
| Line energy at web, J/m | 21 | 23.5 | 33 | LAB-26-011 at 10.2 µm |
| Laser power at maximum speed, W | 447 | 417 | 422 | Starting value at nominal splitter values. Reset from measured head power. |
| Percent of rated | 0.745 | 0.695 | 0.7033 | LX-102-600, 600 W. Do not exceed 80%. |
| Laser power per m/min of web speed, W | 1.49 | 1.668 | 2.3444 | Straight line through zero. Laser off below 30 m/min. |
| PWM frequency, kHz | 65 | 55 | 40 | Constant over the speed range |
| Expected at each head at maximum speed, power at web, W |   |   |   |   |
| Head 1 | 105.003 | 97.9558 | 99.1304 | Measure below the lens |
| Head 2 | 106.382 | 99.242 | 100.432 |   |
| Head 3 | 106.222 | 99.0928 | 100.281 |   |
| Head 4 | 105.936 | 98.8266 | 100.011 |   |
| Spot at web, mean of heads, mm | 0.1747 | 0.1748 | 0.1748 | Accept 0.162 to 0.198. Check with scanning slit. |
| Set once for all products |   |   |   |   |
|   | Optic | Cell height, mm | Lens slide start, mm | Note |
| Head 1 | MR-38 | 4.4019 | 0.2803 | + is up. Cell is raised to keep the beam on the lens center. |
| Head 2 | SP-38-50 | 2.9346 | 0.2309 | Lens slide start is calculated; finish by focus test on the film. |
| Head 3 | SP-38-33 | 1.4673 | 0.1806 |   |
| Head 4 | SP-38-25 | 0 | 0.1296 |   |
| Beam height at laser, Z mm | 938 |   |   | Above floor |
| Beam height at rail, Z mm | 1418.75 |   |   | At head 4, before any splitter |
| Lens principal plane, Z mm | 1308.75 |   |   | 158.75 above the top of the roll |
| Bottom of lens cell to hood, mm | 18.75 |   |   | At least 10 at all times |
| Procedure notes |   |   |   |   |
| 1. Set the expander with the beam waist at its output lens (collimated) before aligning the rail. |   |   |   |   |
| 2. Align M1 and M2 so the beam runs along the rail at the head 4 axis over the full head 4 travel. Then set the cell heights above, starting at head 4. |   |   |   |   |
| 3. Measure power at the web at all four heads. If any head is more than 3% from the mean, check splitter seating and measured R before going on. See Tolerance sheet. |   |   |   |   |
| 4. Move heads with the shutter closed and all four together. Moving head 1 alone from Product A to Product C would leave 55 mm to head 2, shorter than the tube can close (110 mm). |   |   |   |   |
| 5. On change of product, use the stored positions, laser power and PWM frequency in this table. Cell heights and lens slides do not change. |   |   |   |   |

**Sheet: Parts list**

| Parts list, module 26-0417-300 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Part numbers and standard costs from LS-PL-07 Rev 14, January 12, 2026. USD. |   |   |   |   |   |   |   |   |   |   |   | Order date | 2026-02-16 |   |
| Item | Part no. | Description | Qty per module | Spares | Total qty | Unit cost | Module ext. | Spares ext. | Total ext. | Stock | Short of stock | Lead, wk | In by, if ordered | Use |
| 1 | LX-102-600 | CO2 laser, sealed, RF excited | 1 | 0 | 1 | 48500 | 48500 | 0 | 48500 | 1 | 0 | 12 | 2026-05-11 | Same PO as item 2 |
| 2 | CH-9 | Chiller, recirculating, 9 kW at 20 °C | 1 | 0 | 1 | 7850 | 7850 | 0 | 7850 | 1 | 0 | 5 | 2026-03-23 | Same PO as item 1. Floor standing, not on drawing |
| 3 | BS-1000 | Safety shutter, fail-closed, with water-cooled beam dump, 1000 W | 1 | 0 | 1 | 2150 | 2150 | 0 | 2150 | 2 | 0 | 6 | 2026-03-30 | Directly on laser front face |
| 4 | MB-50 | Corner mirror block, two-axis adjust, water cooled, takes 50.8 mm mirror | 2 | 0 | 2 | 265 | 530 | 0 | 530 | 6 | 0 | 3 | 2026-03-09 | M1 and M2 |
| 5 | MR-50 | Mirror, Si, enhanced copper, 45° | 2 | 0 | 2 | 148 | 296 | 0 | 296 | 7 | 0 | 3 | 2026-03-09 | M1 and M2, in item 4 |
| 6 | PP-480 | Periscope post for two MB-50 blocks, with arm for BX expander | 1 | 0 | 1 | 340 | 340 | 0 | 340 | 2 | 0 | 4 | 2026-03-16 | Carries item 4 and item 7. Needs riser, see note |
| 7 | BX-20 | Beam expander, ZnSe, Galilean, adjustable collimation | 1 | 0 | 1 | 1420 | 1420 | 0 | 1420 | 2 | 0 | 5 | 2026-03-23 | On post, output up |
| 8 | RL-1500 | Score rail with linear-motor track | 1 | 0 | 1 | 2240 | 2240 | 0 | 2240 | 1 | 0 | 5 | 2026-03-23 |   |
| 9 | RB-2 | Rail end bracket set, bolts to inside of side frames | 1 | 0 | 1 | 310 | 310 | 0 | 310 | 3 | 0 | 2 | 2026-03-02 | One set is both ends |
| 10 | LSH-38 | Score head, linear-motor carriage, takes 38.1 mm splitter or mirror and 38.1 mm lens | 4 | 0 | 4 | 3680 | 14720 | 0 | 14720 | 5 | 0 | 6 | 2026-03-30 | Heads 1 to 4 |
| 11 | SP-38-25 | Beamsplitter, ZnSe, 45°, s-pol, 25% | 1 | 1 | 2 | 395 | 395 | 395 | 790 | 3 | 0 | 6 | 2026-03-30 | Head 4 |
| 12 | SP-38-33 | Beamsplitter, ZnSe, 45°, s-pol, 33% | 1 | 1 | 2 | 395 | 395 | 395 | 790 | 4 | 0 | 6 | 2026-03-30 | Head 3 |
| 13 | SP-38-50 | Beamsplitter, ZnSe, 45°, s-pol, 50% | 1 | 1 | 2 | 395 | 395 | 395 | 790 | 3 | 0 | 6 | 2026-03-30 | Head 2 |
| 14 | MR-38 | Mirror, Si, enhanced copper, 45° | 1 | 1 | 2 | 112 | 112 | 112 | 224 | 6 | 0 | 3 | 2026-03-09 | Head 1, last head |
| 15 | FL-38-6.25 | Focusing lens, ZnSe, positive meniscus, AR | 4 | 1 | 5 | 268 | 1072 | 268 | 1340 | 6 | 0 | 3 | 2026-03-09 | Heads 1 to 4 |
| 16 | BT-F | Beam tube, fixed, 60 mm OD, 50 mm ID, with flanges | 1 | 0 | 1 | 96 | 96 | 0 | 96 | 12 | 0 | 1 | 2026-02-23 | Cut into four fixed runs, 531 mm in total |
| 17 | BT-T1 | Beam tube, telescoping bellows | 3 | 0 | 3 | 140 | 420 | 0 | 420 | 9 | 0 | 3 | 2026-03-09 | Head 1-2, 2-3, 3-4 |
| 18 | BT-T2 | Beam tube, telescoping bellows | 1 | 0 | 1 | 185 | 185 | 0 | 185 | 4 | 0 | 3 | 2026-03-09 | Frame tube to head 4 |
| 19 | BT-EC | End cap, blind, for last head | 1 | 0 | 1 | 38 | 38 | 0 | 38 | 11 | 0 | 1 | 2026-02-23 | Operator side of head 1 |
| 20 | PK-4 | Beam path purge kit, dry air, regulator, filter and 4 ports | 1 | 0 | 1 | 720 | 720 | 0 | 720 | 3 | 0 | 2 | 2026-03-02 |   |
|   |   | Total, USD standard cost | 30 | 5 | 35 |   | 82184 | 1565 | 83749 |   | 0 |   | 2026-05-11 |   |
| Spares: one focusing lens, one of each splitter used and one head mirror, per LS-DG-210 section 8. Fold mirrors are not in the spare set. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every item is covered by the stock shown on LS-PL-07 Rev 14 (January 12, 2026). Confirm stock and allocation when placing the order. "In by" is the date if the item has to be bought at its listed lead time. Factory acceptance is the week of June 15, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not in LS-PL-07, not costed here: one riser, 78 mm high, between the laser shelf and the PP-480 post (made part, to be detailed), and shutter support if wanted. FH-12 fume nozzle inserts are supplied with the machine and are left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: LS-PL-07 data**

| Standard parts data used in this workbook |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from LS-PL-07 Rev 14, January 12, 2026. The selected part numbers on Inputs look up here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lasers and chillers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Wavelength, µm | Rated power / cooling, W or kW | M² max | Beam dia, mm | Dia tol, ± mm | Divergence, mrad | Max PWM, kHz | Body L, mm | Body W, mm | Body H, mm | Exit height, mm | Heat load, kW | Cost, USD | Status |
| LX-102-250 | CO2 laser, sealed, RF excited | 10.2 | 250 | 1.2 | 7 | 0.3 | 2.2 | 100 | 890 | 230 | 200 | 102 | 3.6 | 23900 | Active |
| LX-102-450 | CO2 laser, sealed, RF excited | 10.2 | 450 | 1.2 | 7 | 0.3 | 2.2 | 100 | 1120 | 270 | 230 | 118 | 6 | 38600 | Active |
| LX-102-600 | CO2 laser, sealed, RF excited | 10.2 | 600 | 1.2 | 7 | 0.3 | 2.2 | 100 | 1240 | 270 | 230 | 118 | 8 | 48500 | Active |
| LX-106-400 | CO2 laser, sealed, RF excited | 10.6 | 400 | 1.2 | 7 | 0.3 | 2.3 | 100 | 1120 | 270 | 230 | 118 | 5.4 | 31200 | Active |
| LX-106-600 | CO2 laser, sealed, RF excited | 10.6 | 600 | 1.2 | 7 | 0.3 | 2.3 | 100 | 1240 | 270 | 230 | 118 | 8 | 42900 | Active |
| LX-106-1000 | CO2 laser, sealed, RF excited | 10.6 | 1000 | 1.2 | 9 | 0.4 | 1.8 | 100 | 1580 | 330 | 290 | 145 | 13.5 | 74800 | Active |
| LX-106-300F | CO2 laser, flowing gas | 10.6 | 300 | 1.3 | 10 | 0.5 | 1.8 | 5 | 1900 | 400 | 420 | 210 | 9 | n/a | Obsolete, service only |
| CH-5 | Chiller, recirculating, 5 kW at 20 °C |   | 5 |   |   |   |   |   | 600 | 700 | 1000 |   |   | 5200 | Active |
| CH-9 | Chiller, recirculating, 9 kW at 20 °C |   | 9 |   |   |   |   |   | 700 | 800 | 1250 |   |   | 7850 | Active |
| CH-15 | Chiller, recirculating, 15 kW at 20 °C |   | 15 |   |   |   |   |   | 800 | 950 | 1500 |   |   | 11900 | Active |
| Optics |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Dia, mm | Thickness, mm | Clear aperture, mm | Focal length, mm | Magnification, x | R, % | T, % | Irradiance limit, W/cm² |   |   |   |   | Cost, USD | Remarks |
| SP-38-17 | Beamsplitter, ZnSe, 45°, s-pol, 17% | 38.1 | 3 | 34.3 |   |   | 16.6 | 83.1 | 1000 |   |   |   |   | 395 | R tolerance ±1.5 points |
| SP-38-20 | Beamsplitter, ZnSe, 45°, s-pol, 20% | 38.1 | 3 | 34.3 |   |   | 19.9 | 79.8 | 1000 |   |   |   |   | 395 | R tolerance ±1.5 points |
| SP-38-25 | Beamsplitter, ZnSe, 45°, s-pol, 25% | 38.1 | 3 | 34.3 |   |   | 24.8 | 74.9 | 1000 |   |   |   |   | 395 | R tolerance ±1.5 points |
| SP-38-33 | Beamsplitter, ZnSe, 45°, s-pol, 33% | 38.1 | 3 | 34.3 |   |   | 33.2 | 66.5 | 1000 |   |   |   |   | 395 | R tolerance ±1.5 points |
| SP-38-50 | Beamsplitter, ZnSe, 45°, s-pol, 50% | 38.1 | 3 | 34.3 |   |   | 50 | 49.6 | 1000 |   |   |   |   | 395 | R tolerance ±1.5 points |
| SP-50-25 | Beamsplitter, ZnSe, 45°, s-pol, 25% | 50.8 | 5 | 45.7 |   |   | 24.8 | 74.8 | 1000 |   |   |   |   | 610 | R tolerance ±1.5 points |
| SP-50-33 | Beamsplitter, ZnSe, 45°, s-pol, 33% | 50.8 | 5 | 45.7 |   |   | 33.2 | 66.4 | 1000 |   |   |   |   | 610 | R tolerance ±1.5 points |
| SP-50-50 | Beamsplitter, ZnSe, 45°, s-pol, 50% | 50.8 | 5 | 45.7 |   |   | 50 | 49.5 | 1000 |   |   |   |   | 610 | R tolerance ±1.5 points |
| MR-38 | Mirror, Si, enhanced copper, 45° | 38.1 | 4 | 34.3 |   |   | 99.5 | 0 | 5000 |   |   |   |   | 112 | Fits LSH-38 splitter cell |
| MR-50 | Mirror, Si, enhanced copper, 45° | 50.8 | 5 | 45.7 |   |   | 99.5 | 0 | 5000 |   |   |   |   | 148 | Fits MB-50 |
| MR-25 | Mirror, Si, enhanced copper, 45° | 25.4 | 3 | 22.9 |   |   | 99.5 | 0 | 5000 |   |   |   |   | 88 | Fits LSH-28 |
| BX-15 | Beam expander, ZnSe, Galilean, adjustable collimation | 70 |   | 22 |   | 1.5 |   | 97.5 | 4000 |   |   |   |   | 1360 | Clear aperture is at the output lens; input lens 14 mm clear. 160 mm long. |
| BX-20 | Beam expander, ZnSe, Galilean, adjustable collimation | 70 |   | 24 |   | 2 |   | 97.5 | 4000 |   |   |   |   | 1420 | Clear aperture is at the output lens; input lens 14 mm clear. 160 mm long. |
| BX-25 | Beam expander, ZnSe, Galilean, adjustable collimation | 70 |   | 28 |   | 2.5 |   | 97.5 | 4000 |   |   |   |   | 1540 | Clear aperture is at the output lens; input lens 14 mm clear. 160 mm long. |
| BX-30 | Beam expander, ZnSe, Galilean, adjustable collimation | 70 |   | 28 |   | 3 |   | 97.5 | 4000 |   |   |   |   | 1610 | Clear aperture is at the output lens; input lens 14 mm clear. 160 mm long. |
| FL-38-2.5 | Focusing lens, ZnSe, positive meniscus, AR | 38.1 | 7.4 | 34.3 | 63.5 |   |   | 99 | 3000 |   |   |   |   | 238 | Fits LSH-38 |
| FL-38-3.75 | Focusing lens, ZnSe, positive meniscus, AR | 38.1 | 6 | 34.3 | 95.25 |   |   | 99 | 3000 |   |   |   |   | 242 | Fits LSH-38 |
| FL-38-5.0 | Focusing lens, ZnSe, positive meniscus, AR | 38.1 | 6 | 34.3 | 127 |   |   | 99 | 3000 |   |   |   |   | 251 | Fits LSH-38 |
| FL-38-6.25 | Focusing lens, ZnSe, positive meniscus, AR | 38.1 | 6 | 34.3 | 158.75 |   |   | 99 | 3000 |   |   |   |   | 268 | Fits LSH-38 |
| FL-38-7.5 | Focusing lens, ZnSe, positive meniscus, AR | 38.1 | 6 | 34.3 | 190.5 |   |   | 99 | 3000 |   |   |   |   | 279 | Fits LSH-38 |
| FL-28-2.5 | Focusing lens, ZnSe, positive meniscus, AR | 27.9 | 4 | 25.1 | 63.5 |   |   | 99 | 3000 |   |   |   |   | 166 | Fits LSH-28 |
| FL-28-5.0 | Focusing lens, ZnSe, positive meniscus, AR | 27.9 | 4 | 25.1 | 127 |   |   | 99 | 3000 |   |   |   |   | 174 | Fits LSH-28 |
| Mechanical |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Min length, mm | Max length, mm |   |   |   |   |   |   |   |   |   |   | Cost, USD | Key dimensions |
| LSH-38 | Score head, linear-motor carriage, takes 38.1 mm splitter or mirror and 38.1 mm lens |   |   |   |   |   |   |   |   |   |   |   |   | 3680 | 130 mm wide along rail. Splitter cell height adjust ±6 mm. Lens focus slide ±8 mm, independent of cell. |
| LSH-28 | Score head, manual clamp, takes 25.4 mm splitter or mirror and 27.9 mm lens |   |   |   |   |   |   |   |   |   |   |   |   | 1950 | 100 mm wide along rail. Splitter cell height adjust ±3 mm. |
| RL-1200 | Score rail with linear-motor track | 1200 | 1200 |   |   |   |   |   |   |   |   |   |   | 1890 | 1200 mm overall; carriages may run to the ends |
| RL-1500 | Score rail with linear-motor track | 1500 | 1500 |   |   |   |   |   |   |   |   |   |   | 2240 | 1500 mm overall; carriages may run to the ends |
| RL-1800 | Score rail with linear-motor track | 1800 | 1800 |   |   |   |   |   |   |   |   |   |   | 2610 | 1800 mm overall; carriages may run to the ends |
| RB-2 | Rail end bracket set, bolts to inside of side frames | 20 | 50 |   |   |   |   |   |   |   |   |   |   | 310 | Spans 20 to 50 mm gap at each end; height adjustable over full frame slot |
| MB-50 | Corner mirror block, two-axis adjust, water cooled, takes 50.8 mm mirror |   |   |   |   |   |   |   |   |   |   |   |   | 265 | 80 mm cube, beam on center |
| PP-480 | Periscope post for two MB-50 blocks, with arm for BX expander | 380 | 560 |   |   |   |   |   |   |   |   |   |   | 340 | 60 x 60 mm section on the far side of the blocks from the laser. Beam rise 380 to 560 mm. |
| BS-1000 | Safety shutter, fail-closed, with water-cooled beam dump, 1000 W | 70 | 70 |   |   |   |   |   |   |   |   |   |   | 2150 | 70 mm along beam |
| BT-F | Beam tube, fixed, 60 mm OD, 50 mm ID, with flanges | 0 | 1000 |   |   |   |   |   |   |   |   |   |   | 96 | 1000 mm length, cut to suit |
| BT-T1 | Beam tube, telescoping bellows | 110 | 210 |   |   |   |   |   |   |   |   |   |   | 140 | 110 to 210 mm between faces, 60 mm OD |
| BT-T2 | Beam tube, telescoping bellows | 300 | 560 |   |   |   |   |   |   |   |   |   |   | 185 | 300 to 560 mm between faces, 60 mm OD |
| BT-T3 | Beam tube, telescoping bellows | 500 | 950 |   |   |   |   |   |   |   |   |   |   | 235 | 500 to 950 mm between faces, 60 mm OD |
| BT-EC | End cap, blind, for last head |   |   |   |   |   |   |   |   |   |   |   |   | 38 | 60 mm OD |
| PK-4 | Beam path purge kit, dry air, regulator, filter and 4 ports |   |   |   |   |   |   |   |   |   |   |   |   | 720 |   |
| FH-12 | Fume nozzle insert for backing-roll hood |   |   |   |   |   |   |   |   |   |   |   |   | 84 |   |

… (more columns in the original file)
