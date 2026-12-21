# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## F-07\_Programming\_Data\_Sheet\_BLANK.xlsx

[Open the file](inputs/F-07_Programming_Data_Sheet_BLANK.xlsx) · Excel workbook, 9 KB

**Sheet: Dimensions**

| Padden Creek Components |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-07 Programming data sheet: dimensions |   |   |   |   |   |   |   |   |   |   |   |   |
| WO |   |   |   | Prepared by |   |   |   | Stock size |   |   |   |   |
| Part no. / rev |   |   |   | Date |   |   |   | Qty start / good |   |   |   |   |
| Material |   |   |   | Finish |   |   |   | Checked by |   |   |   |   |
| Item (balloon) | Feature | Op | Print nominal (mm) | Tol + (mm) | Tol − (mm) | Finish effect on this dimension, min (in) | Finish effect, max (in) | Cut limit low (in) | Cut limit high (in) | Program to (in) | Crib no. | Note |
| One line per balloon, more if it is cut in two ops or has two sizes. One pair of tabs per part number; copy the tabs. |   |   |   |   |   |   |   |   |   |   |   |   |
| Finish effect is signed: + if the dimension gets bigger in finishing, − if it gets smaller, 0 if it does not move. |   |   |   |   |   |   |   |   |   |   |   |   |
| Tapped holes: put drill size and tap limits on the line. |   |   |   |   |   |   |   |   |   |   |   |   |
| F-07 Rev 4, 2026-02-02 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tools**

| Padden Creek Components |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-07 Programming data sheet: tools and cutting data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WO |   |   |   | Prepared by |   |   |   | Stock size |   |   |   |   |   |   |   |
| Part no. / rev |   |   |   | Date |   |   |   | Qty start / good |   |   |   |   |   |   |   |
| Material |   |   |   | Finish |   |   |   | Checked by |   |   |   |   |   |   |   |
| Op | T no. | Crib no. (holder + insert) | Tool | Dia or nose r (in) | Flutes | Items cut | SFM, MS-03 | Mode G96 / G97 | Largest cut dia. (in) | RPM | G50 limit | SFM actual | Feed per rev (in) | Feed per tooth (in) | Feed (ipm) |
| One line per tool per op; separate lines for rough and finish where the data differs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Give one figure per box, no ranges. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-07 Rev 4, 2026-02-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## MS-03\_Rev6\_Cutting\_Data.pdf

[Open the file](inputs/MS-03_Rev6_Cutting_Data.pdf) · PDF, 45 KB

```
--- page 1 of 2 ---
MS-03 Rev 6   2026-05-18   Printed copies are for reference
Page 1
MS-03 Cutting data and programming rules
Padden Creek Components, Bellingham WA. Rev 6, 2026-05-18. Issued by T. Johnston. Replaces Rev 5 (2025-01).
1. Machines
Machine
Max rpm
Limit by holding
Spindle hp (plan
to 75 %)
Other
Haas ST-20 lathe, 12
station
4000
Hard jaws on raw stock: 3000. Bored
soft jaws: 2500. 5C collet nose: 4000.
20 (15)
No live tooling. Posts inch,
G20, feed in ipr (G99).
Haas VF-2 mill, 20 pocket
8100
Vise, plate or mandrel: 8100
30 (22.5)
Rigid tap 2000 rpm max.
Program 300 ipm max. Posts
inch, feed in ipm (G94).
2. Start values
These are the numbers to use on F-07. Speeds are surface feet per minute, rpm = 3.82 × SFM ÷ diameter. Feeds are inches
per rev, or per tooth where shown /t. Depths are per side.
Work
6061-T6
17-4 PH H1025
SFM
Feed
Depth max
SFM
Feed
Depth max
Turn and face, rough
1200
.012
.100
300
.008
.050
Turn and face, finish
1500
by Ra, .008 max
.010
350
by Ra, .005
max
.008
Bore, rough
900
.008
.060
225
.004
.020
Bore, finish
1000
by Ra, .006 max
.015
250
by Ra, .004
max
.006
Groove-turn, rough
800
.006
.060
225
.003
.030
Groove-turn, finish
1000
by Ra, .006 max
.010
275
by Ra, .003
max
.005
Indexable drill
900
.005
300
.003
Solid carbide drill
400
table 3
150
table 3
HSS / cobalt drill
250
table 3
40
table 3
Spot and chamfer, carbide, at largest
cut dia.
500
.002/t
150
.001/t
Spot drill, cobalt, at largest cut dia.
250
.004
40
.003
Cut tap
60
pitch
15
pitch
Form tap
80
pitch
do not
use
End mill carbide, rough
1000
table 3
1×D axial, .5×D
radial
220
table 3
.5×D axial,
.3×D radial
End mill carbide, finish
1200
table 3
.010 radial
260
table 3
.008 radial
Other stock: 7075-T6 use 6061 at 90 % speed. 4130 N use 17-4 at 150 % speed. Delrin 6061 drill and turn values, half speed on taps. Ti
6Al-4V ask before quoting.
3. Feed by tool diameter
Diameter (in)
6061 drill (ipr)
17-4 drill (ipr)
6061 end mill (/t)
17-4 end mill (/t)
up to .125
.002
.001
.001
.0004
over .125 to .250
.004
.002
.002
.0008
over .250 to .375
.007
.004
.003
.0012
over .375 to .500
.008
.005
.004
.0018
over .500 to 1.000
.010
.006
.005
.0025
4. Rules
•
Finish feed. From Ra = f² ÷ (32 × nose radius), all in inches. Aim for 60 % of print Ra, for insert wear and, on coated parts,
the roughening from anodize. Round down to .0005. Do not go over the table maximum.
•
Deep holes. Twist drills deeper than 4×D: 20 % off speed, 10 % off feed, peck. Depth counts the stock left on both faces.

--- page 2 of 2 ---
MS-03 Rev 6   2026-05-18   Printed copies are for reference
Page 2
•
Boring bars. Steel bar 4×D overhang, carbide shank 7×D. Overhang = depth of bore plus .10.
•
Inside radii, milled. Cutter radius no more than two thirds of the wall radius. Feed at tool center = edge feed × (R wall − R
tool) ÷ R wall. F-07 shows the tool center feed, because that is what gets typed in.
•
Stickout, mill. Highest point of the part inside the holder radius down to the lowest tool tip, plus .10. Holders are ER32, nut
Ø1.97. Thru drills break out .02 past the full diameter.
•
Coated parts. Work the print limits back through both ends of the growth range on the finisher’s sheet, so any part in the
cut window finishes inside print. Round the limits inward to .0001. Program the middle of the window. Uncoated parts:
same, with no growth.
•
Constant surface speed. G96 for facing, turning, grooving and boring, with G50 at the holding limit. On F-07 show rpm at
the largest diameter cut, or the G50 limit if that is lower. Drills G97.
•
Power. hp = in³/min × unit power. Unit power 6061 0.30, 17-4 1.10. Show it for roughing and for drills of .500 and over.
•
Rounding. Rpm to 10. Feed to .1 ipm, except taps, which are rpm × pitch to .01 ipm.
•
Tools. One tool may do several features. T numbers are per machine setup, lathe T1–T12, mill T1–T20.
```

## PC-2204-01\_RevC\_Hub\_Shell.pdf

[Open the file](inputs/PC-2204-01_RevC_Hub_Shell.pdf) · PDF, 51 KB

```
Ø30 N7 (−0.007/−0.028)
18
Ø36.0 ±0.1
17
Ø52.0 ±0.1
14
Ø30 N7 (−0.007/−0.028)
8
Ø34 f7 (−0.025/−0.050)
4
Ø52.0 ±0.1
3
Ø67.0 ±0.1
2
A
↗
0.05
A
3.00 ±0.05
5
14.00 ±0.10
6
69.60 ±0.10
16
83.00 ±0.10
1
3.20 ±0.05
7
3.20 ±0.05
15
69.00 ±0.03
10
7.00 +0.05/−0
9
(7.0)
Ø26.0 +0.1/−0
11
Ø33.0 ±0.1
12
2X R4.0 ±0.2
13
Ra 1.6
Ra 0.8 ON Ø30 BORES, 2 PLACES
SEAT CORNER R0.3 MAX, 2 PLACES
2X 0.5 × 45°
25
SECTION A–A   (SCALE 2:1)
A
A
6X M5×0.8–6H ↧9.0 MIN, DRILL ↧11.5 MAX
EQ SP ON Ø44.00 B.C., POSITION Ø0.2
19
16X Ø2.60 +0.10/−0 THRU FLANGE
EQ SP ON Ø60.00 B.C.
ONE IN LINE WITH M5
22
6X R8.0 ±0.1 ↧8.0 ±0.1 FROM
DISC FACE, CTRS ON Ø58.00,
MIDWAY BETWEEN M5 HOLES
21
DISC END (3:2)
11.25° TO LINE
OF M5 HOLE
16X Ø2.60 +0.10/−0 THRU FLANGE
EQ SP ON Ø45.00 B.C.
23
NON-DISC END (1:1)
PADDEN CREEK COMPONENTS
Bellingham, Washington
Property of Padden Creek Components. Do not copy.
TITLE
HUB SHELL, FRONT 15×110, 32H, 6-BOLT
MATERIAL
6061-T6511 BAR, AMS-QQ-A-200/8
FINISH
ANODIZE MIL-A-8625 TYPE II CL 2, BLACK
UNLESS NOTED (mm)
.X ±0.2   .XX ±0.10   ANGLES ±1°
DRAWING NO.
PC-2204-01
REV
C      SHEET 1 OF 1
DRAWN
A. SIMS   2026-03-09
CHECKED
T. JOHNSTON   2026-06-29
SCALE
AS NOTED
SIZE
B (11×17)
UNITS
mm
PROJECTION
3rd angle
REV
DESCRIPTION
DATE
BY
A
RELEASE FOR PROTOTYPE
2026-03-09
AS
B
SPOKE HOLES WERE Ø2.50; FLANGES WERE 3.0
2026-05-04
AS
C
Ø34 PILOT WAS g6; ADD SCALLOPS ITEM 21
2026-06-29
AS
NOTES
1.  DIMENSIONS AND TOLERANCES APPLY AFTER FINISH. THREADS GAUGE 6H AFTER FINISH.
2.  SURFACE FINISH Ra 3.2 UNLESS NOTED. ROTOR PILOT Ø34 AND DISC FACE Ra 1.6.
3.  DISC FACE RUNOUT 0.05 TO A. BEARINGS: 6903-2RS (17×30×7), 2 PLACES.
4.  CSK Ø5.5 × 90° ON 6X M5.  (20)
5.  CSK Ø3.4 ±0.2 × 90° ON ALL 32 SPOKE HOLES, OUTBOARD FACE ONLY.  (24)
6.  INBOARD EDGE OF SPOKE HOLES: HAND DEBURR 0.1–0.2. BREAK OTHER EDGES 0.2–0.4.
7.  NO COATING DAMAGE ON BEARING BORES. RACK IN Ø26 BORE ONLY.
8.  RED BALLOONS = INSPECTION / PROGRAMMING ITEM NUMBERS.
```

## PC-2204-02\_RevB\_Hub\_Axle.pdf

[Open the file](inputs/PC-2204-02_RevB_Hub_Axle.pdf) · PDF, 38 KB

```
2X Ø17 g6 (−0.006/−0.017)
4
Ø19.50 ±0.10
5
Ø15.10 +0.10/−0
6
11.00 ±0.05
3
(11.0)
69.10 ±0.02
2
91.10 ±0.05
1
CORNER R0.3 MAX, 2 PLACES
7
2X 0.5 × 45° OD
2X 0.3 × 45° ID
8
Ra 0.8
Ra 0.8
Ra 1.6 IN BORE
A
 ↗
0.02
A
SECTION ON CENTERLINE   (SCALE 5:2)
END VIEW
PADDEN CREEK COMPONENTS
Bellingham, Washington
Property of Padden Creek Components. Do not copy.
TITLE
AXLE SLEEVE, FRONT 15×110
MATERIAL
17-4 PH (UNS S17400) BAR, COND H1025
FINISH
PASSIVATE ASTM A967 NITRIC 2
UNLESS NOTED (mm)
.X ±0.2   .XX ±0.10   ANGLES ±1°
DRAWING NO.
PC-2204-02
REV
B      SHEET 1 OF 1
DRAWN
A. SIMS   2026-03-11
CHECKED
T. JOHNSTON   2026-05-04
SCALE
5:2
SIZE
B (11×17)
UNITS
mm
PROJECTION
3rd angle
REV
DESCRIPTION
DATE
BY
A
RELEASE FOR PROTOTYPE
2026-03-11
AS
B
69.10 WAS 69.05; BORE WAS Ø15.05
2026-05-04
AS
NOTES
1.  DIMENSIONS AND TOLERANCES APPLY TO FINISHED PART.
2.  SURFACE FINISH Ra 3.2 UNLESS NOTED.
3.  MATERIAL BOUGHT IN CONDITION H1025, 35 HRC MIN. NO HEAT TREAT AFTER MACHINING.
4.  THIN WALL. NO CHATTER, NO JAW MARKS ON Ø17 JOURNALS.
5.  BREAK EDGES 0.1–0.3 UNLESS DIMENSIONED.
6.  RED BALLOONS = INSPECTION / PROGRAMMING ITEM NUMBERS.
```

## Slater\_Road\_Anodizing\_PS-212.pdf

[Open the file](inputs/Slater_Road_Anodizing_PS-212.pdf) · PDF, 42 KB

```
PS-212   2026-06-22   Customer 0187
Page 1
Slater Road Anodizing
Ferndale, Washington
Process sheet PS-212, customer 0187 Padden Creek Components
Issued 2026-06-22 by Beverly Wheeler, process control. Replaces sheet dated 2025-08-04.
Process
Item
Value
Specification
MIL-A-8625 Type II, Class 2, black, hot water and nickel seal
Alloy on this sheet
6061-T6, T651, T6511. Other alloys need their own coupon.
Coating thickness
.0004 to .0006 in, aim .0005
Growth per surface, net of etch and
deox
.00015 to .00025 in. This is the change in position of each coated surface, measured.
Threads
Coated. Plugs only when the PO asks for them, $0.85 per hole.
Holes
Full coating to 6×D in through holes, 3×D in blind holes
Racking
Through bore, spring contact. Expect two bare marks about .06 in. wide at the contact.
Roughness
Turned faces at Ra 16 to 32 µin come back 4 to 8 µin rougher
Batch
Up to 72 hub shells per rack load
Turn
5 working days from receipt
Coupon readings, last ten lots for customer 0187
Coupon 6061-T6511, Ø1.000 × 1.00 in. Diameter measured before and after at 68 °F. Growth per surface is half the change
in diameter.
Lot
Date
Parts
Thickness (in)
Ø before
Ø after
Growth per
surface
25-1181
2025-09-11
Stem caps
0.00048
0.99980
1.00018
0.00019
25-1264
2025-10-02
Hub shells (proto)
0.00052
0.99990
1.00032
0.00021
25-1390
2025-11-06
Seat clamps
0.00045
0.99960
0.99994
0.00017
25-1502
2025-12-09
Stem caps
0.00050
1.00010
1.00050
0.00020
26-0077
2026-01-22
Brake adapters
0.00055
1.00020
1.00066
0.00023
26-0190
2026-02-19
Seat clamps
0.00051
0.99970
1.00010
0.00020
26-0302
2026-03-26
Hub shells Rev A
0.00047
0.99960
0.99996
0.00018
26-0418
2026-04-23
Brake adapters
0.00053
0.99960
1.00004
0.00022
26-0533
2026-05-21
Hub shells Rev B
0.00056
0.99950
0.99998
0.00024
26-0611
2026-06-12
Stem caps
0.00049
1.00010
1.00050
0.00020
Bright dip and Type III are not covered here. Type III on 6061 grows about .0010 in. per surface at .002 in. thick and has its
own sheet, PS-230.
```

## Tool\_Crib\_2026-07-11.xlsx

[Open the file](inputs/Tool_Crib_2026-07-11.xlsx) · Excel workbook, 11 KB

**Sheet: Crib**

| Tool crib, shelf count 2026-07-11 (M. Campbell) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inches. Qty is pieces on the shelf; inserts count as inserts. Tools out on a running job are not counted. |   |   |   |   |   |   |   |   |   |   |   |   |
| Crib no. | Type | Description | Dia or size | Flutes | Flute length or reach | Overall | Nose or corner r | Material / coat | For | Qty | Loc | Remark |
| CN-01 | Lathe insert | CNMG 432 chipbreaker M, CVD |   |   |   |   | 0.031 | Carbide, CVD | Steel, stainless | 14 | L1-A |   |
| CN-02 | Lathe insert | CNMG 431 chipbreaker M, PVD |   |   |   |   | 0.016 | Carbide, PVD | Stainless, 17-4 | 10 | L1-A |   |
| CN-03 | Lathe insert | CNMG 432-AL polished |   |   |   |   | 0.031 | Carbide, uncoated | Aluminum | 20 | L1-A |   |
| CN-04 | Lathe insert | CNMG 433 chipbreaker R, CVD |   |   |   |   | 0.047 | Carbide, CVD | Steel | 5 | L1-A | old grade, use up |
| DC-01 | Lathe insert | DCGT 32.51-AL polished |   |   |   |   | 0.016 | Carbide, uncoated | Aluminum | 18 | L1-B |   |
| DC-02 | Lathe insert | DCGT 32.50.5-AL polished |   |   |   |   | 0.008 | Carbide, uncoated | Aluminum | 6 | L1-B |   |
| DC-03 | Lathe insert | DCMT 32.51 finishing, PVD |   |   |   |   | 0.016 | Carbide, PVD | Steel, stainless | 12 | L1-B |   |
| DC-04 | Lathe insert | DCMT 32.50.5 finishing, PVD |   |   |   |   | 0.008 | Carbide, PVD | Steel, stainless | 9 | L1-B |   |
| VN-01 | Lathe insert | VNMG 331 finishing, CVD |   |   |   |   | 0.016 | Carbide, CVD | Steel | 4 | L1-B |   |
| CC-01 | Lathe insert | CCGT 32.51-AL polished |   |   |   |   | 0.016 | Carbide, uncoated | Aluminum | 16 | L1-C | fits BB-04, BB-05 |
| CC-02 | Lathe insert | CCGT 32.50.5-AL polished |   |   |   |   | 0.008 | Carbide, uncoated | Aluminum | 11 | L1-C | fits BB-04, BB-05 |
| CC-03 | Lathe insert | CCMT 32.51 PVD |   |   |   |   | 0.016 | Carbide, PVD | Steel, stainless | 8 | L1-C | fits BB-04, BB-05 |
| CC-04 | Lathe insert | CCMT 21.51 PVD |   |   |   |   | 0.016 | Carbide, PVD | Steel, stainless | 12 | L1-C | fits BB-01, BB-02, BB-03 |
| CC-05 | Lathe insert | CCMT 21.50.5 PVD |   |   |   |   | 0.008 | Carbide, PVD | Steel, stainless | 7 | L1-C | fits BB-01, BB-02, BB-03 |
| CC-06 | Lathe insert | CCGT 21.51-AL polished |   |   |   |   | 0.016 | Carbide, uncoated | Aluminum | 9 | L1-C | fits BB-01, BB-02, BB-03 |
| GR-01 | Lathe insert | Groove-turn 3 mm, square, .008 corner | .118 wide |   |   |   | 0.008 | Carbide, PVD | Steel, stainless | 10 | L1-D | fits GH-01 |
| GR-02 | Lathe insert | Groove-turn 4 mm, full radius, AL | .157 wide |   |   |   | 0.079 | Carbide, uncoated | Aluminum | 12 | L1-D | fits GH-02, GH-03 |
| GR-03 | Lathe insert | Groove-turn 4 mm, square, .016 corner, AL | .157 wide |   |   |   | 0.016 | Carbide, uncoated | Aluminum | 5 | L1-D | fits GH-02, GH-03 |
| TH-01 | Lathe insert | 16ER AG60 threading |   |   |   |   |   | Carbide, PVD | General | 8 | L1-D |   |
| LH-01 | Lathe holder | MCLNR 12-4B, for CNMG 43x | 3/4 sq |   |   |   |   | Steel |   | 2 | L2-A |   |
| LH-02 | Lathe holder | SDJCR 12-3B, for DC.. 32.5x | 3/4 sq |   |   |   |   | Steel |   | 2 | L2-A |   |
| LH-03 | Lathe holder | MVJNR 12-3B, for VNMG 33x | 3/4 sq |   |   |   |   | Steel |   | 1 | L2-A |   |
| GH-01 | Lathe holder | Groove holder 3 mm, depth .472 | 3/4 sq |   | 0.472 |   |   | Steel |   | 1 | L2-B |   |
| GH-02 | Lathe holder | Groove holder 4 mm, depth .472 | 3/4 sq |   | 0.472 |   |   | Steel |   | 1 | L2-B |   |
| GH-03 | Lathe holder | Groove holder 4 mm, depth .787, reinforced | 3/4 sq |   | 0.787 |   |   | Steel |   | 1 | L2-B |   |
| BB-01 | Boring bar | S06 SCLCR2, min bore .470 | 0.375 |   |   | 6 |   | Steel shank |   | 1 | L2-C |   |
| BB-02 | Boring bar | A06 SCLCR2, carbide shank, thru coolant, min bore .470 | 0.375 |   |   | 6 |   | Carbide shank |   | 1 | L2-C |   |
| BB-03 | Boring bar | S08 SCLCR2, min bore .600 | 0.5 |   |   | 8 |   | Steel shank |   | 2 | L2-C |   |
| BB-04 | Boring bar | A10 SCLCR3, carbide shank, thru coolant, min bore .770 | 0.625 |   |   | 10 |   | Carbide shank |   | 1 | L2-C |   |
| BB-05 | Boring bar | S12 SCLCR3, min bore .900 | 0.75 |   |   | 10 |   | Steel shank |   | 1 | L2-C |   |
| ID-01 | Drill, indexable | Indexable drill 3×D, 2 insert | 0.75 | 1 eff | 2.25 |   |   |   | All | 1 | L2-D |   |
| ID-02 | Drill, indexable | Indexable drill 4×D, 2 insert | 1 | 1 eff | 4 |   |   |   | All | 1 | L2-D | AL and SS inserts in drawer, 8 each |
| DR-01 | Drill, twist | #38 cobalt stub, 135° | 0.1015 | 2 | 0.812 | 1.81 |   | Cobalt | All | 6 | D1 |   |
| DR-02 | Drill, twist | 2.6 mm cobalt jobber, 135° | 0.1024 | 2 | 1.3 | 2.4 |   | Cobalt | All | 5 | D1 | bought for Rev A hub |
| DR-03 | Drill, twist | #37 cobalt stub, 135° | 0.104 | 2 | 0.812 | 1.81 |   | Cobalt | All | 12 | D1 |   |
| DR-04 | Drill, twist | #36 HSS jobber, 118° | 0.1065 | 2 | 1.44 | 2.5 |   | HSS | All | 9 | D1 |   |
| DR-05 | Drill, twist | #29 HSS jobber, 118° | 0.136 | 2 | 1.75 | 2.88 |   | HSS | All | 10 | D1 | 8-32 tap drill |
| DR-06 | Drill, twist | 4.2 mm carbide stub, 140° | 0.1654 | 2 | 0.94 | 2.17 |   | Carbide, uncoated | Aluminum | 4 | D1 | M5 cut tap |
| DR-07 | Drill, twist | #14 HSS jobber, 118° | 0.182 | 2 | 2.19 | 3.38 |   | HSS | All | 7 | D1 | M5 form tap |
| DR-08 | Drill, twist | 5.0 mm cobalt jobber, 135° | 0.1969 | 2 | 2.05 | 3.39 |   | Cobalt | All | 5 | D1 | M6 tap drill |
| DR-09 | Drill, twist | 7/32 HSS jobber, 118° | 0.2188 | 2 | 2.5 | 3.75 |   | HSS | All | 6 | D1 |   |
| DR-10 | Drill, twist | 1/4 cobalt jobber, 135° | 0.25 | 2 | 2.75 | 4 |   | Cobalt | All | 6 | D1 |   |
| DR-11 | Drill, twist | 1/2 cobalt jobber, 135° | 0.5 | 2 | 4.5 | 6 |   | Cobalt | Steel, stainless | 2 | D2 |   |
| DR-12 | Drill, twist | 9/16 cobalt jobber, 135° split | 0.5625 | 2 | 4.88 | 6.63 |   | Cobalt | Steel, stainless | 3 | D2 |   |
| DR-13 | Drill, twist | 19/32 HSS S&amp;D, 118°, 1/2 shank | 0.5938 | 2 | 3.12 | 6 |   | HSS | Steel | 1 | D2 | chipped lip, regrind |
| SD-01 | Spot / chamfer | 1/4 × 90° spot and chamfer | 0.25 | 2 | 0.25 | 2.5 |   | Carbide, AlTiN | All | 5 | D3 | pointed |
| SD-02 | Spot / chamfer | 1/2 × 90° spot and chamfer | 0.5 | 2 | 0.5 | 3 |   | Carbide, AlTiN | All | 3 | D3 | pointed |
| SD-03 | Spot / chamfer | 1/2 × 120° spot drill | 0.5 | 2 | 1 | 3 |   | Cobalt | All | 3 | D3 |   |
| SD-04 | Spot / chamfer | 3/8 × 90° spot drill | 0.375 | 2 | 0.88 | 3.12 |   | Cobalt | All | 2 | D3 |   |
| TP-01 | Tap | M5×0.8 D3 spiral point, plug | M5 | 3 | 0.88 | 2.38 |   | HSSE | Thru holes | 4 | D4 |   |
| TP-02 | Tap | M5×0.8 D4 spiral flute, modified bottoming | M5 | 3 | 0.5 | 2.76 |   | HSSE, TiCN | Blind holes | 5 | D4 |   |
| TP-03 | Tap | M5×0.8 D7 form, bottoming | M5 | form | 0.88 | 2.38 |   | HSSE, TiN | Aluminum | 3 | D4 |   |
| TP-04 | Tap | M6×1.0 D5 spiral flute, bottoming | M6 | 3 | 0.59 | 3.15 |   | HSSE, TiCN | Blind holes | 4 | D4 |   |
| TP-05 | Tap | 8-32 H3 spiral point, plug | 8-32 | 2 | 0.75 | 2.12 |   | HSS | Thru holes | 3 | D4 |   |
| TP-06 | Tap | 1/4-20 H3 spiral flute | 1/4-20 | 3 | 0.63 | 2.5 |   | HSS | Blind holes | 2 | D4 |   |
| EM-01 | End mill | 1/8 sq, 3 fl, 37° AL | 0.125 | 3 | 0.375 | 1.5 | sharp | Carbide, ZrN | Aluminum | 6 | E1 |   |
| EM-02 | End mill | 1/4 sq, 3 fl, 37° AL | 0.25 | 3 | 0.75 | 2.5 | sharp | Carbide, ZrN | Aluminum | 8 | E1 |   |

… (8 more rows in the original file)

## WO\_26114\_Traveler.pdf

[Open the file](inputs/WO_26114_Traveler.pdf) · PDF, 43 KB

```
WO 26114   Released 2026-07-10
Page 1
Job order and traveler WO 26114
Padden Creek Components, Bellingham WA
Released
Due to assembly
Customer
Released by
Program by
Priority
2026-07-10
2026-08-14
Stock build, FR110 front hub,
fall run
T. Johnston
S. Wells (F-07), V. Perez
(CAM)
2
Part 1
Part no.
Description
Rev
Material, lot
Good qty
Start qty
PC-2204-01
Hub shell, front 15×110, 32h,
6-bolt
C
6061-T6511 round Ø2.750 in, lot 88A-4471,
slugs sawn 3.50 in long
60
64
Op
Where
Holding
Work (item numbers are the red balloons)
Tools and
data
5
Saw
Cut slugs 3.50 ±.02. Done 7/9, MC. 64 pcs.
—
10
ST-20
Hard jaws, non-disc end,
grip .65 in. on raw Ø2.75
Face, .030 off. Drill Ø1.000 thru. Bore Ø26 thru (11). Bore disc-end
bearing seat (8, 9, 25). Turn pilot, disc face, boss, flange front and OD (2,
3, 4, 5, 6). Groove-turn the valley between flanges (12, 13) with the
inboard face of each flange (7, 15).
F-07
20
ST-20
Bored soft jaws on Ø52
boss, stop on flange
Face to length (1). Turn Ø36 boss, flange face and flange OD (17, 16,
15, 14). Bore non-disc bearing seat off the disc-end shoulder (10, 18,
25).
F-07
30
VF-2
Mandrel FX-118 in Ø26
bore, flush below seat,
disc end up
Spot and csk 6X M5 and 16X spoke (20, 24). Drill and tap M5 (19). Mill 6
scallops (21). Drill 16 spoke holes (22).
F-07
40
VF-2
FX-118, non-disc end up,
clocked on M5 pin
Spot and csk, drill 16 spoke holes (23, 24).
F-07
50
Bench
Deburr inboard edges of spoke holes. Blow out M5 holes.
—
60
Inspect
100 % on 8, 18, 10 before anodize, to F-07 cut limits. 1 in 5 on the rest.
F-07
70
Outside
Anodize, Slater Road, PS-212. M5 holes not plugged.
PO 3390
80
Inspect /
assy
Final to print. Press bearings.
—
Part 2
Part no.
Description
Rev
Material, lot
Good qty
Start qty
PC-2204-02
Axle sleeve, front 15×110
B
17-4 PH cond. H1025 round Ø.875 in, lot
61T-209, cert 36 HRC, sawn 3.75 in long
60
66
Op
Where
Holding
Work
Tools and
data
5
Saw
Cut 3.75 ±.02. Done 7/9, MC. 66 pcs.
—
10
ST-20
5C collet .875, 2.75 in. out
Face, .030 off. Spot, drill Ø9/16 thru. Bore Ø15.10 to 47 mm deep (6).
Turn journal and shoulder (3, 4, 7, 8). Turn Ø19.50 to 60 mm from the
end (5).
F-07
20
ST-20
5C emergency collet bored
to fit Ø19.50
Face to length (1). Bore Ø15.10 from this end, 47 mm deep, to meet (6).
Turn second journal off the first shoulder (2, 4, 7, 8). Finish Ø19.50 (5).
F-07
30
Bench
Deburr, wash.
—
40
Inspect
100 % on 4, 1 in 5 on the rest.
F-07
50
Outside
Passivate, A967 nitric 2. No size change.
PO 3391
Last run: WO 25377 (prototype, Rev A, 8 sets, run from hand-edited code, no F-07 on file). Two shells scrapped at op 80, bearing bores small
after anodize.
Op 5 counts M. Campbell. Outside POs placed by R. Scott 2026-07-10.
```
