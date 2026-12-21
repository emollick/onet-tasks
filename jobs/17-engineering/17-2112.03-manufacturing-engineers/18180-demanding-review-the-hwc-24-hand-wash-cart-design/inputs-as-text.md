# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cotton\_Street\_shop\_data.xlsx

[Open the file](inputs/Cotton_Street_shop_data.xlsx) · Excel workbook, 9 KB

**Sheet: Equipment**

| COTTON STREET STAINLESS   SHOP DATA   rev 11/03/25  E. Esposito |   |   |
|---|---|---|
| Equipment | What it will do | Remarks |
| Laser, 4 kW fiber | Bed 60 x 120. Stainless to .375, aluminum to .250. Nitrogen cut on stainless | Min hole = material thickness. Profile and hole to hole ±.005 on one blank. Will run over PVC film |
| Press brake, 90 ton x 8 ft, CNC back gauge | 96 in between frames 82. Open height 14.5. Segmented punches to make up any length from 1 in | See Bend data and Channel limits |
| Clinch press, 6 ton, 18 in throat | Nuts, studs and standoffs | Run before welding. Needs a flat 1 in anvil landing |
| TIG x 2, MIG x 1 | 304 and aluminum | Earl and one other certified D1.6 sheet |
| Belt and drum grain set | Regrain welds on #4 where the belt can run the full length of the joint with the grain |   |
| Not in house | Turret or punch press, louvers or any other formed feature, shear over 10 ga, roll, spot welder, powder coat | Louvers sent out Feb 2025: 5 week turn, part came back scratched. Avoid |

**Sheet: Bend data**

| 304 stainless | Thickness (in) | V die (in) | Inside radius (in) | Bend deduction at 90° (in) | Min flange, outside (in) |
|---|---|---|---|---|---|
| 18 ga | 0.05 | 0.315 | 0.066 | 0.094 | 0.22 |
| 16 ga | 0.0625 | 0.472 | 0.099 | 0.124 | 0.335 |
| 14 ga | 0.078 | 0.63 | 0.132 | 0.159 | 0.445 |
| 12 ga | 0.109 | 0.787 | 0.165 | 0.214 | 0.555 |
| 11 ga | 0.125 | 0.984 | 0.207 | 0.252 | 0.69 |
| Air bend, test coupons cut 09/2025, #4 with film on. One V die per gauge. These are the dies we own. |   |   |   |   |   |
| Flat = sum of outside dimensions less one deduction per bend. |   |   |   |   |   |
| Min flange is measured outside, finished part. Below it the edge drops in the die. |   |   |   |   |   |
| Keep edge of a hole 2.5 x thickness + inside radius off the inside face of the flange, or it pulls. |   |   |   |   |   |

**Sheet: Channel limits**

| Deepest leg that clears on a U or hat section, gooseneck punch, both legs 90°, outside dimensions |   |
|---|---|
| Web (in) | Max leg (in) |
| 2 | 2.7 |
| 2.5 | 3.2 |
| 3 | 3.7 |
| 3.5 | 4.2 |
| 4 | 4.8 |
| 5 | 5.8 |
| 6 | 6.8 |
| Over 6 | Same as the web |
| Returns or outward flanges up to 3/4 in on the legs do not change these. Any gauge 18 to 14. |   |
| If one leg is short it goes first, and the short leg is the one to look up. |   |

**Sheet: Stock**

| Material | Finish | Sheet | On floor 11/03 | Remarks |
|---|---|---|---|---|
| 304 18 ga .050 | #4 one side, PVC | 48 x 120 | 14 |   |
| 304 18 ga .050 | 2B | 48 x 120 | 9 |   |
| 304 16 ga .0625 | #4 one side, PVC | 48 x 120 | 22 |   |
| 304 14 ga .078 | #4 one side, PVC | 48 x 120 | 11 |   |
| 304 14 ga .078 | 2B | 48 x 120 | 4 |   |
| 304 11 ga .125 | 2B | 48 x 120 | 3 |   |
| 304 16 ga .0625 | #4 one side, PVC | 60 x 120 | 0 | Special order, 2 weeks, no minimum. Same for 14 ga |
| 5052 .090 | Mill | 48 x 120 | 6 |   |

**Sheet: Tolerances**

| Feature | What we hold without special handling |
|---|---|
| Cut profile, hole size, hole to hole on one face | ±.005 |
| Edge or hole to one bend | ±.015 |
| Outside dimension across two bends | ±.030 |
| Each extra bend in the chain | add ±.015 |
| Bend angle | ±1° |
| Welded assembly, up to 36 in | ±.060 |
| Anything tighter: talk to Earl first. |   |

## HWC-101\_flat\_revB.dxf

[Open the file](inputs/HWC-101_flat_revB.dxf) · CAD drawing (DXF), 38 KB

```
Drawing with 11 objects on the layers 0, Defpoints, CUT, BEND_UP, BEND_DOWN, FORM, NOTES
Text in the drawing:
HWC-101 REV B  TOP  FLAT PATTERN  QTY 1
14 GA 304 #4   T=.0747  R=.030  K=.33
FINISHED FACE UP
```

## HWC-102\_flat\_revB.dxf

[Open the file](inputs/HWC-102_flat_revB.dxf) · CAD drawing (DXF), 40 KB

```
Drawing with 35 objects on the layers 0, Defpoints, CUT, BEND_UP, BEND_DOWN, FORM, NOTES
Text in the drawing:
HWC-102 REV B  BODY WRAP  FLAT PATTERN  QTY 1
16 GA 304 #4   T=.0598  R=.030  K=.33
FINISHED FACE UP
BACK
RIGHT SIDE
LEFT SIDE
```

## HWC-24\_BOM\_revB.xlsx

[Open the file](inputs/HWC-24_BOM_revB.xlsx) · Excel workbook, 8 KB

**Sheet: BOM**

| MESQUITE CART COMPANY   HWC-24 HAND-WASH CART   BILL OF MATERIAL |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rev B   01/16/26   Qty per cart |   |   |   |   |   |   |   |   |   |   |   |
| Item | Part no. | Rev | Description | Qty | Make/Buy | Material | Thk (in) | Finish | Source | Source part no. | Notes |
| 1 | HWC-101 | B | Top, sink | 1 | Make | 304 SS 14 ga | 0.0747 | #4 one side | Fabricator |   |   |
| 2 | HWC-102 | B | Body wrap | 1 | Make | 304 SS 16 ga | 0.0598 | #4 one side | Fabricator |   | One piece |
| 3 | HWC-103 | A | Door | 1 | Make | 304 SS 18 ga | 0.0478 | #4 one side | Fabricator |   |   |
| 4 | HWC-104 | B | Base pan | 1 | Make | 304 SS 14 ga | 0.0747 | #4 one side | Fabricator |   |   |
| 5 | HWC-105 | B | Tank tray | 1 | Make | 304 SS 18 ga | 0.0478 | #4 or 2B | Fabricator |   | Loose |
| 6 | HWC-106 | B | Pump cover | 1 | Make | 304 SS 18 ga | 0.0478 | #4 or 2B | Fabricator |   |   |
| 7 | HWC-107 | B | Header | 1 | Make | 304 SS 16 ga | 0.0598 | #4 one side | Fabricator |   |   |
| 8 | LV-1410-6 | - | Sink, drop-in, 14 x 10 x 6 | 1 | Buy | 304 SS |   |   | Lavado Sinkware | LV-1410-6 | Mesquite supplies, fabricator installs |
| 9 | TF-220 | - | Faucet, single hole, lever | 1 | Buy |   |   | Chrome | Trident Faucet | TF-220 | Mesquite supplies, ships loose |
| 10 | JT-6 | - | Tank, 6 gal, natural HDPE | 2 | Buy | HDPE |   |   | Hallmark Poly | JT-6 | 1 fresh, 1 grey. Grey gets a grey cap |
| 11 | S4-125-BK | - | Caster, 4 in swivel w/ brake | 4 | Buy |   |   | Zinc | Border Caster &amp; Truck | S4-125-BK |   |
| 12 | CH-24-106 | - | Hinge, continuous, 24 in | 1 | Buy | 304 SS |   |   | Amerigo Hinge | CH-24-106 |   |
| 13 | CL-75 | - | Latch, compression, keyed | 1 | Buy |   |   | Chrome | Sentinel Latch | CL-75 | In door |
| 14 | CLS-832-2 | - | Nut, self-clinching, stainless, 8-32 | 8 | Buy | Stainless |   | Passivated | PEM | CLS-832-2 | HWC-102 |
| 15 |   | - | Screw, 8-32 x 3/8 truss head Phillips | 11 | Buy | 18-8 SS |   |   | Any |   | Hinge 5, pump cover 6 |
| 16 |   | - | Rivet, 1/8 pop, SS/SS | 5 | Buy | 18-8 SS |   |   | Any |   | Hinge to door |
| 17 |   | - | Hex bolt 5/16-18 x 3/4, flat washer, nylock | 16 | Buy | 18-8 SS |   |   | Any |   | Casters |
| 18 | TL-1500 | - | Heater, inline, 120 V 1500 W, thermostatic | 1 | Buy |   |   |   | Mesquite stock |   | Mesquite installs |
| 19 | DP-12 | - | Pump, diaphragm, 12 V, with supply | 1 | Buy |   |   |   | Mesquite stock |   | Mesquite installs. Body 2.5 W x 3.6 D x 7.0 H |
| 20 |   | - | Sealant, silicone, NSF listed, clear | AR | Buy |   |   |   | Any |   | Sink rim, cord inlet |

**Sheet: Rev history**

| Rev | Date | By | Drawing | Change |
|---|---|---|---|---|
| A | 2025-12-04 | JM | All | First issue, for quotation |
| B | 2026-01-16 | JM | HWC-101 | Splash 3.000 to 4.000. Return added at top of splash |
| B | 2026-01-16 | JM | HWC-102 | 5 louvers each side added for heater. Cord inlet moved from side to back |
| B | 2026-01-16 | JM | HWC-103 | Door height 26.750 to 27.500 so it laps the header more |
| B | 2026-01-16 | JM | HWC-104 | Flanges flipped from down to up so the floor holds a spill |
| B | 2026-01-16 | JM | HWC-105 | New part |
| B | 2026-01-16 | JM | HWC-106 | Depth 3.250 to 4.500, new pump is deeper |
| B | 2026-01-16 | JM | HWC-107 | No change, letter rolled |

## HWC-24\_drawings\_revB.pdf

[Open the file](inputs/HWC-24_drawings_revB.pdf) · PDF, 40 KB

```
--- page 1 of 10 ---
GREY
FRESH
30.125
30.000 BODY
5.125
28.750
33.953
27.500
FRONT ELEVATION
SCALE .165:1
1
3
2
8
9
11
10
GREY TANK
PUMP
20.000 BODY
20.125
4.000
24.250 CLR OPNG
SECTION THRU SINK CL  (FRONT AT LEFT)   .165:1
4
5
6
7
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
MESQUITE CART COMPANY
LAS CRUCES, NM     PROPRIETARY - FOR QUOTATION AND MANUFACTURE ONLY
HWC-24 HAND-WASH CART
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, OUTSIDE OF MATERIAL
.XX ±.010    .XXX ±.005    ANGLES ±0°30'
DO NOT SCALE DRAWING
TITLE
HAND-WASH CART ASSEMBLY
MATERIAL
SEE DETAILS
FINISH
SEE DETAILS
DWG NO.
HWC-100
DRAWN  J. MORGAN   01/16/26
CHECKED  ____________
SCALE
AS NOTED
SHEET
1 OF 10
REV
B
NOTES:
1.  HWC-104 BASE SITS INSIDE HWC-102, FLANGES UP, BOTTOM FACES FLUSH.
2.  HWC-107 HEADER FITS BETWEEN RETURNS OF HWC-102, FRONT FACES FLUSH, TOP EDGES FLUSH.
3.  HWC-101 TOP DROPS OVER HWC-102 AND SEATS ON ITS TOP EDGE. REAR FACE OF SPLASH FLUSH WITH BACK OF BODY.
4.  DOOR HINGED LEFT. BOTTOM OF DOOR .125 ABOVE BOTTOM OF BODY. TRAY HWC-105 LIFTS OUT.
5.  GREY TANK IN LEFT BAY DIRECTLY BELOW DRAIN, FRESH TANK IN RIGHT BAY.
6.  WELD ALL JOINTS. BREAK SHARP EDGES.
7.  HEATER, PUMP, CORD AND PLUMBING INSTALLED BY MESQUITE AFTER DELIVERY.

--- page 2 of 10 ---
GREY  JT-6
FRESH  JT-6
PUMP, REF
(BY MESQUITE)
HWC-106
HWC-103 DOOR
30.000
20.000
27.000 OPNG
PLAN SECTION, TOP REMOVED   (BASE HWC-104 NOT SHOWN)   .27:1
HWC-102
ITEM
QTY
PART NO.
DESCRIPTION
1
1
HWC-101
TOP
2
1
HWC-102
BODY WRAP
3
1
HWC-103
DOOR
4
1
HWC-104
BASE PAN
5
1
HWC-105
TANK TRAY
6
1
HWC-106
PUMP COVER
7
1
HWC-107
HEADER
8
1
LV-1410-6
SINK, DROP-IN
9
1
TF-220
FAUCET
10
2
JT-6
TANK, 6 GAL
11
4
S4-125-BK
CASTER, 4" SWIVEL BRAKE
12
1
CH-24-106
HINGE, CONTINUOUS
13
1
SEE BOM
LATCH
14
-
SEE BOM
HARDWARE
PLAN NOTES
TANKS SIT IN TRAY, HANDLES FORE AND AFT.
SHORT FLEX HOSE FROM DRAIN TAILPIECE TO GREY TANK CAP FITTING.
PUMP COVER CENTERED ON BACK, BOTTOM 2.500 ABOVE BOTTOM OF BODY.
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
MESQUITE CART COMPANY
LAS CRUCES, NM     PROPRIETARY - FOR QUOTATION AND MANUFACTURE ONLY
HWC-24 HAND-WASH CART
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, OUTSIDE OF MATERIAL
.XX ±.010    .XXX ±.005    ANGLES ±0°30'
DO NOT SCALE DRAWING
TITLE
HAND-WASH CART ASSEMBLY
MATERIAL
SEE DETAILS
FINISH
SEE DETAILS
DWG NO.
HWC-100
DRAWN  J. MORGAN   01/16/26
CHECKED  ____________
SCALE
AS NOTED
SHEET
2 OF 10
REV
B
NOTES:
1.  SEE SHEET 1 FOR NOTES.

--- page 3 of 10 ---
30.125
10.125
16.000
13.000
10.500
18.625
20.125
Ø1.375 THRU
FAUCET, ITEM 9
4X R1.50
CUTOUT, ITEM 8
GRAIN
PLAN   .225:1
1.500
4.000
SIDE VIEW  (SIDE SKIRT 1.500 BOTH SIDES)   .225:1
.375
.078 REF
DETAIL B, TOP OF SPLASH   1:1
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
MESQUITE CART COMPANY
LAS CRUCES, NM     PROPRIETARY - FOR QUOTATION AND MANUFACTURE ONLY
HWC-24 HAND-WASH CART
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, OUTSIDE OF MATERIAL
.XX ±.010    .XXX ±.005    ANGLES ±0°30'
DO NOT SCALE DRAWING
TITLE
TOP, SINK
MATERIAL
14 GA 304 STAINLESS
FINISH
#4 BRUSHED ONE SIDE (EXT)
DWG NO.
HWC-101
DRAWN  J. MORGAN   01/16/26
CHECKED  ____________
SCALE
AS NOTED
SHEET
3 OF 10
REV
B
NOTES:
1.  FINISHED SIDE UP AND ON FRONT OF SPLASH.
2.  GRAIN LEFT TO RIGHT.
3.  WELD AND GRIND FRONT CORNERS.
4.  HOLE AND CUTOUT LOCATIONS ARE FROM OUTSIDE OF FRONT AND LEFT SKIRT.
5.  SPLASH HEIGHT IS FROM DECK SURFACE.

--- page 4 of 10 ---
30.000
20.000
27.000 OPNG
INSIDE
ONE PIECE, 6 BENDS AT 90°
REAR
FRONT
PLAN (PROFILE)   .2:1
1.500
.500
DETAIL C, FRONT RETURN   1:1
LEFT SHOWN, RIGHT OPPOSITE. 28.750 LONG.
28.750
19.000
8.000
5X FORMED LOUVER, 4.00 X .25 HIGH
OPENING DOWN, RAISED OUT
1.250 PITCH, BOTH SIDES
GRAIN
FRONT
REAR
LEFT SIDE (RIGHT SIDE OPPOSITE)   .2:1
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
MESQUITE CART COMPANY
LAS CRUCES, NM     PROPRIETARY - FOR QUOTATION AND MANUFACTURE ONLY
HWC-24 HAND-WASH CART
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, OUTSIDE OF MATERIAL
.XX ±.010    .XXX ±.005    ANGLES ±0°30'
DO NOT SCALE DRAWING
TITLE
BODY WRAP
MATERIAL
16 GA 304 STAINLESS
FINISH
#4 BRUSHED ONE SIDE (EXT)
DWG NO.
HWC-102
DRAWN  J. MORGAN   01/16/26
CHECKED  ____________
SCALE
AS NOTED
SHEET
4 OF 10
REV
B
NOTES:
1.  FINISHED SIDE OUT. GRAIN VERTICAL ON ALL FACES.
2.  FLAT PATTERN SUPPLIED, HWC-102_flat_revB.dxf.

--- page 5 of 10 ---
27.000 OPNG
.800
2.625
4X 5.500
BODY LEFT
BODY RIGHT
5X CLS-832-2, NUT INSIDE
HINGE, ITEM 12
GRAIN
VIEW ON FRONT   .2:1
15.000 CL
3.700
1.250
4.000
3.500
6.000
6.000
Ø1.125 THRU
CORD INLET
6X CLS-832-2
NUT ON REAR FACE, FOR ITEM 6
BODY RIGHT
BODY LEFT
VIEW ON REAR   .2:1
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
MESQUITE CART COMPANY
LAS CRUCES, NM     PROPRIETARY - FOR QUOTATION AND MANUFACTURE ONLY
HWC-24 HAND-WASH CART
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, OUTSIDE OF MATERIAL
.XX ±.010    .XXX ±.005    ANGLES ±0°30'
DO NOT SCALE DRAWING
TITLE
BODY WRAP
MATERIAL
16 GA 304 STAINLESS
FINISH
#4 BRUSHED ONE SIDE (EXT)
DWG NO.
HWC-102
DRAWN  J. MORGAN   01/16/26
CHECKED  ____________
SCALE
AS NOTED
SHEET
5 OF 10
REV
B
NOTES:
1.  FINISHED SIDE OUT. GRAIN VERTICAL ON ALL FACES.
2.  FLAT PATTERN SUPPLIED, HWC-102_flat_revB.dxf.

--- page 6 of 10 ---
29.000
27.500
GRAIN
LATCH PER BOM, OPPOSITE HINGE
FRONT VIEW, OUTSIDE FACE   .2:1
.750 TYP 4 SIDES
2.500
4X 5.250
.450
OUTSIDE FACE
5X Ø.129 THRU
HINGE LEAF, ITEM 12
1/8 POP RIVET
LEFT EDGE (DEPTH AT 2X)
PLAN SECTION, NTS
OUTSIDE FACE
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
MESQUITE CART COMPANY
LAS CRUCES, NM     PROPRIETARY - FOR QUOTATION AND MANUFACTURE ONLY
HWC-24 HAND-WASH CART
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, OUTSIDE OF MATERIAL
.XX ±.010    .XXX ±.005    ANGLES ±0°30'
DO NOT SCALE DRAWING
TITLE
DOOR
MATERIAL
18 GA 304 STAINLESS
FINISH
#4 BRUSHED ONE SIDE (EXT)
DWG NO.
HWC-103
DRAWN  J. MORGAN   01/16/26
CHECKED  ____________
SCALE
AS NOTED
SHEET
6 OF 10
REV
B
NOTES:
1.  FINISHED SIDE OUT. GRAIN VERTICAL.
2.  CORNERS WELDED AND GROUND.
3.  HINGE CENTERED ON HOLE PATTERN.

--- page 7 of 10 ---
29.875
19.875
1.750 TYP
2.875
16X Ø.344 THRU
4 CASTER PATTERNS, ITEM 11
PLAN   .22:1
1.500
FRONT SECTION (FLANGE UP, 4 SIDES)   .17:1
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
MESQUITE CART COMPANY
LAS CRUCES, NM     PROPRIETARY - FOR QUOTATION AND MANUFACTURE ONLY
HWC-24 HAND-WASH CART
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, OUTSIDE OF MATERIAL
.XX ±.010    .XXX ±.005    ANGLES ±0°30'
DO NOT SCALE DRAWING
TITLE
BASE PAN
MATERIAL
14 GA 304 STAINLESS
FINISH
#4 BRUSHED ONE SIDE (EXT)
DWG NO.
HWC-104
DRAWN  J. MORGAN   01/16/26
CHECKED  ____________
SCALE
AS NOTED
SHEET
7 OF 10
REV
B
NOTES:
1.  FLANGES UP ON ALL FOUR SIDES TO HOLD SPILLS.
2.  WELD CORNERS WATERTIGHT.
3.  FINISHED SIDE DOWN.

--- page 8 of 10 ---
20.250
11.750
10.050 BAY
10.050 BAY
2X Ø.500 WEEP
5.100
5.100
5.875
PLAN   .33:1
1.000
DIVIDER, 18 GA X .75 HIGH
PLUG WELD FROM BELOW, 3 PLACES
FRONT SECTION (FLANGE UP, 4 SIDES)   .25:1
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
MESQUITE CART COMPANY
LAS CRUCES, NM     PROPRIETARY - FOR QUOTATION AND MANUFACTURE ONLY
HWC-24 HAND-WASH CART
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, OUTSIDE OF MATERIAL
.XX ±.010    .XXX ±.005    ANGLES ±0°30'
DO NOT SCALE DRAWING
TITLE
TANK TRAY
MATERIAL
18 GA 304 STAINLESS
FINISH
#4 OR 2B, SHOP OPTION
DWG NO.
HWC-105
DRAWN  J. MORGAN   01/16/26
CHECKED  ____________
SCALE
AS NOTED
SHEET
8 OF 10
REV
B
NOTES:
1.  CORNERS BUTTED, TACK AND DEBURR. WATERTIGHT NOT REQUIRED.
2.  LOOSE PART. SITS ON FLOOR OF HWC-104.

--- page 9 of 10 ---
3.000
4.500
.750 TYP
3.700
PLAN SECTION, WALL SIDE UP   .7:1
14.000
1.000
6.000
6.000
6X Ø.188
#8 SCREW
FRONT VIEW   .3:1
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
MESQUITE CART COMPANY
LAS CRUCES, NM     PROPRIETARY - FOR QUOTATION AND MANUFACTURE ONLY
HWC-24 HAND-WASH CART
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, OUTSIDE OF MATERIAL
.XX ±.010    .XXX ±.005    ANGLES ±0°30'
DO NOT SCALE DRAWING
TITLE
PUMP COVER
MATERIAL
18 GA 304 STAINLESS
FINISH
#4 OR 2B, SHOP OPTION
DWG NO.
HWC-106
DRAWN  J. MORGAN   01/16/26
CHECKED  ____________
SCALE
AS NOTED
SHEET
9 OF 10
REV
B
NOTES:
1.  4 BENDS AT 90°. ONE PIECE.
2.  ENDS OPEN. NO SHARP EDGES.

--- page 10 of 10 ---
26.940
3.000
GRAIN
FRONT VIEW   .25:1
.500
1.000
PLAN, FRONT FACE DOWN   .25:1
1.000
3.000
END SECTION   .6:1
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
MESQUITE CART COMPANY
LAS CRUCES, NM     PROPRIETARY - FOR QUOTATION AND MANUFACTURE ONLY
HWC-24 HAND-WASH CART
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS IN INCHES, OUTSIDE OF MATERIAL
.XX ±.010    .XXX ±.005    ANGLES ±0°30'
DO NOT SCALE DRAWING
TITLE
HEADER
MATERIAL
16 GA 304 STAINLESS
FINISH
#4 BRUSHED ONE SIDE (EXT)
DWG NO.
HWC-107
DRAWN  J. MORGAN   01/16/26
CHECKED  ____________
SCALE
AS NOTED
SHEET
10 OF 10
REV
B
NOTES:
1.  FINISHED SIDE OUT. GRAIN VERTICAL.
2.  END FLANGES .500, TOP AND BOTTOM FLANGES 1.000, ALL TO REAR.
3.  END FLANGES WELD TO RETURNS OF HWC-102 ON ASSEMBLY.
```

## HWC-24\_product\_spec\_v1.3.docx

[Open the file](inputs/HWC-24_product_spec_v1.3.docx) · Word document, 37 KB

#### HWC-24 Hand-Wash Cart

Product specification, version 1.3, January 12, 2026  
Mesquite Cart Company, Las Cruces, NM  
Prepared by Samantha Park. Launch customer: Alameda Event Catering, El Paso (Olga Garza)

##### 1. Use

> 1.1 Self-contained hand-washing station for food handlers at catered events and temporary kitchens, indoors or under a tent.
>
> 1.2 Alameda runs the carts with its food trailers under its City of El Paso mobile food permit. The cart is inspected with the trailer. It has to pass.
>
> 1.3 One person sets it up. Tanks are filled and emptied off the cart.

##### 2. Performance

> 2.1 At least 50 hand washes between fills, at 0.10 gallon a wash.
>
> 2.2 Warm water from the inline heater. 120 V, one 15 A circuit, 0.25 gpm aerator.
>
> 2.3 Fresh and grey tanks lift out through the front door without tools.

##### 3. Appearance

> 3.1 304 stainless, \#4 finish, all outside faces.
>
> 3.2 Grain vertical on body, door and header. Alameda puts these next to its BC-36 bar carts, which are vertical. Olga Garza signed the finish sample December 11. Not open for change.
>
> 3.3 Body to be one piece. No seams and no exposed fasteners on the front or on either side.
>
> 3.4 The back goes against a wall or tent side. It should be neat.

##### 4. Size

> 4.1 Not over 31 wide x 22 deep x 40 high, without faucet.
>
> 4.2 Deck height 34 or just under, on 4 inch casters.
>
> 4.3 Rolls through a 32 inch door with the cart going through narrow way first.

##### 5. Hygiene

> 5.1 Smooth, cleanable, no open seams where water collects.
>
> 5.2 Sink rim sealed to deck. Floor of the cabinet holds a spill of at least one gallon.

##### 6. Quantities

> 6.1 Two first articles, then 38 carts on one release if the first two are right.
>
> 6.2 First articles on show at Alameda on February 27, 2026.

| Version | Date     | By  | Change                                     |
|---------|----------|-----|--------------------------------------------|
| 1.0     | 11/20/25 | SP  | First issue                                |
| 1.1     | 12/02/25 | SP  | Added 50 wash minimum at Alameda's request |
| 1.2     | 12/12/25 | SP  | Grain and finish sample                    |
| 1.3     | 01/12/26 | SP  | Spill floor, quantities                    |

## Purchased\_parts\_cut\_sheets.pdf

[Open the file](inputs/Purchased_parts_cut_sheets.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
LAVADO SINKWARE
LV-1410-6
Drop-in hand sink, 18 ga 304, satin
Sheet 0419, 2024
16.00 RIM
13.00
14.00 BOWL
10.00
6.00
3.50
Cutout, deck mount
15.25 x 12.25, corner radius 1.50
Rim
16.00 x 13.00, .12 high, sits on deck
Hold-down
8 clips, deck .040 to .125. Allow 1 in clear below deck around cutout
Drain
3-1/2 strainer and 1-1/4 tailpiece included, 3.50 below bowl, centered
TRIDENT FAUCET
TF-220
Single-hole deck faucet, rear lever, gooseneck 5 in reach
Spec TF-220 rev 6
WALL OR SPLASH
2.25 MIN
Item
Value
Deck hole
1.375 dia
Base
2.00 dia
Spout reach
5.00 from hole center
Hole center to wall or splash
2.25 min, lever swing
Deck thickness
up to 1.25
Flow
0.25 gpm aerator fitted

--- page 2 of 3 ---
HALLMARK POLY
JT SERIES
Portable water tanks, natural HDPE, potable or waste caps
Catalog 31, page 18
Model
Capacity
Width
Length
Height, body
With cap
With cap and hose fitting
Empty
JT-5
5 gal
9.00
10.00
15.00
15.50
17.00
2.1 lb
JT-6
6 gal
9.50
11.00
16.50
17.00
18.50
2.4 lb
JT-7
7 gal
11.00
11.00
18.25
18.75
20.25
2.9 lb
Capacity is to the fill line. Dimensions in inches, +1/8, -0.
Cap opening is centered on the width, 3.00 from the rear end. Molded handle at the front end.
Hose fitting threads into the cap, hand tight.
Same cap thread on all three. Caps in white, blue and grey.
JT-5
JT-6
JT-7
BORDER CASTER & TRUCK
S4-125-BK
4 in x 1-1/4 swivel caster, total lock brake, poly wheel
El Paso counter stock
Item
Value
Overall height
5.125
Top plate
2-3/8 x 3-5/8
Bolt pattern
1-3/4 x 2-7/8, 5/16 bolts
Swivel radius
3.40
Load
250 lb each

--- page 3 of 3 ---
AMERIGO HINGE
CH-24-106
Continuous hinge, 304, 24 in long
Drawing CH-24 rev 2
24.00
1.00
5.500 TYP, 5 HOLES
Item
Value
Open width
1.06
Leaf thickness
1/32 (.031)
Hole, frame leaf
.177 dia, .30 from pin center
Hole, door leaf
.129 dia, .30 from pin center
Holes
5 per leaf, 5.500 pitch, both leaves in line
SENTINEL LATCH
CL-75
Keyed compression latch, quarter turn
Form 75-C
Item
Value
Panel hole
.765 dia with one flat at .690
Panel thickness
.030 to .187
Cam
Grip adjusts .75 to 1.50, cam length 1.63 from center
Clearance behind panel
2.10
```

## email\_thread\_HWC-24.txt

[Open the file](inputs/email_thread_HWC-24.txt) · text, 2 KB

```
From: Samantha Park (Mesquite Cart Company)
To: Richard Adams <radams@cottonstreetstainless.com>
Cc: Elijah Walsh <ewalsh@cottonstreetstainless.com>; Jose Morgan
Date: Mon, January 19, 2026 4:52 PM
Subject: RE: RE: HWC-24 rev B

Fine by me. I'll send Elijah the package tomorrow and say what I need back.

Jose's contract hours run out on the 30th, so I get one more round of drawings
out of him. One. Whatever goes in the notes goes in rev C.

Sam

-----
From: Richard Adams <radams@cottonstreetstainless.com>
To: Samantha Park (Mesquite Cart Company)
Cc: Elijah Walsh; Jose Morgan
Date: Mon, January 19, 2026 1:15 PM
Subject: RE: HWC-24 rev B

Sam,

I can hold laser time Monday the 26th for the first two carts. I'm not cutting
anything Elijah hasn't looked at. We priced off rev A in December and I know rev B
moved some things around.

If there are parts that are good as drawn we can get those out of the way Monday
and cut the rest when rev C shows up. Earl would rather have work than wait.

We'll run from our own flats, not Jose's. Nothing against Jose, every brake is
different.

Richard Adams
Cotton Street Stainless, El Paso

-----
From: Jose Morgan
To: Samantha Park (Mesquite Cart Company); Richard Adams
Date: Fri, January 16, 2026 5:40 PM
Subject: HWC-24 rev B

Rev B drawings, BOM and flats attached. All of Olga's comments are in: taller splash
with a lip so cups don't fall behind, louvers for the heater, floor that holds a
spill. Door got a bit taller so it covers the header properly. Pump changed so the
cover is deeper.

Flats for 101 and 102 are straight out of the model, default sheet metal settings.

I didn't get to a full check of the assembly after the changes. Individual parts
are good.

Jose

-----
From: Samantha Park (Mesquite Cart Company)
To: Jose Morgan
Cc: Richard Adams
Date: Thu, January 8, 2026 8:07 AM
Subject: tanks

Jose, go with two of the JT-6. Same tank both sides is on purpose, one spare on the
truck covers either one and Olga's crew likes that. If that ever has to change I can
sell it to her, just tell me why in one line I can forward.

The 50 washes is a different story. It's in her contract, I can't go below it.

Sam
```
