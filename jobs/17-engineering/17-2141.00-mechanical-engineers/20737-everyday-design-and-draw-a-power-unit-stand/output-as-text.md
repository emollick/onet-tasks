# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0417-S02\_HPU-stand-calc.pdf

[Open the file](output/26-0417-S02_HPU-stand-calc.pdf) · PDF, 99 KB

```
--- page 1 of 3 ---
Rapid Run Machinery Co.
Job 26-0417   Sinking Valley Hardwoods, Inc.
Calculation sheet: HPU stand over belt conveyor, drawing 26-0417-S02 Rev 0
By: V. Burton   4/16/2026
Checked: ____________   Date: ________
Page 1 of 3
Refs: ES-114 Rev D; 26-0417-L02 Rev A; SSH 5527-DS Rev 1; shop stock list 3/30/2026; AISC 360 ASD (compression).
Result. Legs and top frame 3 x 3 x 3/16 tube (TS-107), braces and lower side rails 2 x 2 x 3/16 tube (TS-102). Sway across the
conveyor sets the size: 0.16 in. against 0.26 in. allowed. Stress is low everywhere and no foot lifts. The next lighter 3/16 wall
tube, 2-1/2 x 2-1/2 x 3/16 (TS-104), sways 0.29 in. and fails.
1. Loads (ES-114 Section 2)
Load
Value
Basis
Equipment, operating
2,443 lb
1,640 dry + 803 oil, SSH data sheet 5527-DS Rev 1
Vertical, with drive factor
2,443 x 1.25 = 3,054 lb
Motor end 27.5/48 = 57.3%: 875 lb per foot. Reservoir end: 652 lb per
foot. CG 1/2 in. off center crosswise raises the worst foot to 908 lb.
Service
300 lb
Moved along every top frame member to find the worst point
Lateral
0.10 x 2,443 = 244 lb
At CG, 21 in. above pad, 99 in. above slab. Across and along, each way,
one at a time
Lateral couple on the feet
Across 197 lb, along 107 lb
244 x 21/26 and 244 x 21/48, total up and down on each pair of feet
Self weight
400 lb steel, 405 lb painted
From the bill of material. Frame model carries tube and pads
Combinations: (A) vertical + service + self weight. (B) vertical + lateral + self weight. (C) 0.6 x 2,443 = 1,466 lb against lateral,
no self weight.
2. Model and assumptions
Elastic 3-D frame on member centerlines. Feet pinned at underside of base plate, 0.75 above slab; tube joints rigid (ES-114 3.1,
3.2). Dashed lines are combination B, deflection drawn 45 times size (left) and 300 times (right).
K = 2.0 both ways for the legs. The side bracing has to stop 24 in. above the slab (ES-114 5.4), so that plane is not braced full
height and does not qualify for K = 1.0. L = 78 in., KL = 156 in.
HPU skid is not counted on to tie the top frame together. HPU feet bear on the cross beams at 13.00 each side of center,
directly on the leg lines, so the side rails carry no HPU load directly.

--- page 2 of 3 ---
Rapid Run Machinery Co.
Job 26-0417   Sinking Valley Hardwoods, Inc.
Calculation sheet: HPU stand over belt conveyor, drawing 26-0417-S02 Rev 0
By: V. Burton   4/16/2026
Checked: ____________   Date: ________
Page 2 of 3
Refs: ES-114 Rev D; 26-0417-L02 Rev A; SSH 5527-DS Rev 1; shop stock list 3/30/2026; AISC 360 ASD (compression).
3. Size checks (ES-114 Section 4)
Member
Governing case
Forces
Check
Ratio
Legs, TS-107
KL/r = 156/1.14 = 137
B, across
P = 1166 lb
M = 9,737 in-lb
fa/Fa + fb/Fb = 0.617/8.03 + 6.01/27.6
0.29
Cross beams, TS-107
A, 300 lb at pad, at the
3/4 run-out hole
M = 9,652 in-lb
S net = 1.34 in3
fb = 7.2 ksi against 27.6
0.26
Cross beams, full section
B, across
P = 130 lb
M = 9,938 in-lb
fa/Fa + fb/Fb = 0.069/23.69 + 6.3/27.6
0.23
Side rails, TS-107
A, 300 lb at mid-span
M = 2,465 in-lb
fa/Fa + fb/Fb = 0.017/24.45 + 1.53/27.6
0.06
Braces, TS-102
KL/r = 64.6/.733 = 88
B, across
P = 43 lb, M = 981 in-lb
(P max 258, B along)
fa/Fa + fb/Fb = 0.036/16.34 + 1.59/27.6
0.06
Lower rails, TS-102
KL/r = 48/.733 = 65
B, along
P = 97 lb, M = 619 in-lb
fa/Fa + fb/Fb = 0.082/20.64 + 1.0/27.6
0.04
Shear, all members
A, cross beam
V = 1,174 lb
fv = 1.1 ksi against 18.4
0.06
Slenderness, legs
137 against 200
0.68
Top frame deflection
A less self weight
300 lb at mid-span
0.039 in. against 54/360 = 0.150
0.26
Sway at top, across
B
0.163 in. against 78/300 = 0.260
0.63
Sway at top, along
B
0.014 in. against 0.260
0.05
Hand check of the frame. Motor end frame alone, pinned feet, h = 75, L = 54, side load P = 0.573 x 244 = 140 lb, I = 2.46:
Sway = Ph3/6EI + Ph2L/12EI = 0.188 in. Frame model gives 0.163 in. It is lower because the side rails share load with the other
end frame and the HPU couple turns the beam ends back. Both pass.
Leg top moment = 70 x 75 (lateral) + 4,889 (gravity, 908 lb at 14 in. from each leg) = 10,139 in-lb. Frame model 9,738.
Second-order effect (3,450 lb above the sway) adds 3%: sway 0.168 in., still under the limit.
4. Why not a lighter tube
Stock
lb/ft
KL/r
(200)
Leg ratio
(1.0)
Deflection
(0.150)
Sway
(0.260)
Finding
TS-102
2 x 2 x 3/16
4.32
213
0.89
0.140
0.584
Fails KL/r and sway
TS-106
3 x 3 x 1/8
4.75
133
-
-
-
Wall under 3/16, not allowed (ES-114 5.2).
TS-101 the same
TS-103
2 x 2 x 1/4
5.41
222
0.76
0.121
0.507
Fails KL/r and sway
TS-104
2-1/2 x 2-1/2 x 3/16
5.59
166
0.48
0.069
0.290
Next lighter. Fails sway (hand check 0.34 in.)
TS-107
3 x 3 x 3/16
6.87
137
0.29
0.039
0.163
Used. Lightest that meets all limits
TS-105
2-1/2 x 2-1/2 x 1/4
7.11
172
0.40
0.058
0.243
Meets limits but heavier than TS-107
Stock: TS-107 needs 41.5 ft, two 24 ft lengths (3 legs + 1 beam; 1 leg + 1 beam + 2 side rails), 216 ft on hand. TS-102 needs
17.9 ft, one length, 264 ft on hand. All other items are within the 3/30/2026 count.
5. Base plates and anchors
Uplift, combination C. Least leg load is 57 lb down (reservoir end, lateral along the stand, CG 1/2 in. off). No uplift, so no
anchor tension.
Anchors. Two 1/2 x 5-1/2 wedge anchors per plate (HW-1403), 8 total. Average shear 244/8 = 31 lb. Worst leg including frame
thrust 119/2 = 60 lb per anchor. No allowable is given on the stock list; this load is nominal for a 1/2 in. anchor, and the
two-anchor minimum governs.
Anchor length. Grout .75 + plate .50 + washer .11 + nut .44 = 1.80. At 3.00 embedment, .70 of thread stands above the nut.
The 1/2 x 4-1/4 anchor (HW-1402) has only .20 left over at 2.25 minimum embedment, no room for a low slab, so it was not
used.

--- page 3 of 3 ---
Rapid Run Machinery Co.
Job 26-0417   Sinking Valley Hardwoods, Inc.
Calculation sheet: HPU stand over belt conveyor, drawing 26-0417-S02 Rev 0
By: V. Burton   4/16/2026
Checked: ____________   Date: ________
Page 3 of 3
Refs: ES-114 Rev D; 26-0417-L02 Rev A; SSH 5527-DS Rev 1; shop stock list 3/30/2026; AISC 360 ASD (compression).
Plate. 1/2 x 8 x 5. Highest leg load 1,286 lb on 40 in2 = 32 psi bearing. Bending at 2.5 in. overhang = 2.4 ksi against 21.6. Holes
5/8, 1.35 to edge (1.25 min.). Washer edge clears the leg weld by .27.
6. Welds and mounting pads (21 ksi on throat, 3/16 fillet throat .133 in.)
Joint
Forces
Throat stress
Ratio
Leg to cross beam (governs)
M = 9,738 in-lb, P = 1,166 lb. Only the two fillets across the beam
counted, 2.25 in. flat length each, 3 in. apart
12.8 ksi
0.61
Side rail to cross beam
M = 1,345 in-lb, V = 162 lb, two vertical fillets 2.25 in. only
6.5 ksi
0.31
Brace and lower rail ends
P = 258 lb with M = 982 in-lb, all around 2 x 2
1.6 ksi
0.08
Leg to base plate, pad to beam
Under 150 lb shear, weld in compression otherwise
Under 1 ksi
Nil
Where tube faces are flush the weld is a flare-bevel. It seals the joint and is not counted for strength.
Pad bolts. 5/8-11 x 1-3/4 (HW-1023): 1.75 less foot .50, flat washer .095, lock washer .156 leaves 1.00, full .75 engagement in
the pad (.625 needed), still full with a 1/8 shim under the foot. A 1-1/2 bolt would drop to .624 with that shim. The 1-3/4 bolt runs
.25 past the pad, so the beam top wall is drilled 3/4 for run-out.
7. Clearances
Base plate inner edge 24.50 from center, 3.50 from the conveyor (3 min.). Underside of top frame 74.25, 8.25 above the
conveyor (6 min.). Base plate outer edge 29.50, 3.50 inside the walkway line. Underside of lower rail 25.00 above slab (24
min.).
8. To confirm
Slab thickness and condition at Sinking Valley are not in the job file. 5 in. minimum is assumed for 3 in. embedment and is
stated on the drawing.
```

## 26-0417-S02\_HPU-stand-weldment.dxf

[Open the file](output/26-0417-S02_HPU-stand-weldment.dxf) · CAD drawing (DXF), 261 KB

```
Drawing with 894 objects on the layers 0, Defpoints, OBJ, HID, CEN, PHA, DIM, TXT, WLD, BORDER, TITLE
Text in the drawing:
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
RAPID RUN MACHINERY CO.
MIFFLINBURG, PENNSYLVANIA
SAWMILL, LUMBER HANDLING & PALLET MACHINERY
CUSTOMER
JOB NO.
TITLE
DRAWN
DATE
CHECKED
DATE
APPROVED
SIZE
DWG NO.
REV
SCALE
WEIGHT
SHEET
SINKING VALLEY HARDWOODS, INC.
26-0417
WELDMENT, HPU STAND OVER BELT CONVEYOR
TRIM SAW LINE
VB
4/16/26
D
26-0417-S02
0
1:8
405 LB
1 OF 1
UNLESS OTHERWISE SPECIFIED:
DIMENSIONS ARE IN INCHES
TOLERANCES, FABRICATED:
   .XX    ±.06
   .XXX  ±.010 (MACHINED)
   OVERALL WELDMENT  ±.12
   ANGLES  ±1°
WELDS PER AWS D1.1, E70
BREAK SHARP EDGES
DO NOT SCALE DRAWING
THIRD ANGLE PROJECTION
REV
DESCRIPTION
DATE
BY
CHK
0
FIRST ISSUE
4/16/26
VB
ITEM
QTY
STOCK NO.
DESCRIPTION
MATERIAL
CUT LENGTH
WT EA, LB
5/8-11 TAP IN PAD, (4)
26.00 X 48.00
HOLD ±.03, SEE B
5/8 DIA THRU, (8)
FOR 1/2 ANCHOR
STAND CL
2
3
7
N
MOTOR
END
PLAN
SCALE 1:8
GROUT
T.O. SLAB EL. 0.00
1
6
8
E
A
B
FRONT ELEVATION
SCALE 1:8   LOOKING NORTH
42°
4
5
3
C
D
SIDE ELEVATION
SCALE 1:8   LOOKING WEST   EAST SIDE SHOWN, WEST SIDE BRACE ALSO RISES TO NORTH
1-3/8 WASHER
EMBED
(2.25 MIN)
3/16
GROUT BY
CUSTOMER
9
DETAIL A - BASE
SCALE 1:4   TYP 4
3/16
NOTE 2
ITEMS 10, 11, 12
HPU FOOT
3/4 DRILL
TOP WALL
ONLY
TAP 5/8-11
UNC-2B
THRU PAD
DETAIL B - MOUNTING PAD
SCALE 1:2   TYP 4
UNDERSIDE 23.75 FROM
BOTTOM END OF LEG,
25.00 ABOVE SLAB
3/16
3/16
DETAIL C - BRACE, LOWER END
SCALE 1:4   TYP 2
3/16
DETAIL D - BRACE, UPPER END
SCALE 1:4   TYP 2
3/16
NOTE 2
1/8
SEAL
ELEVATION
3/16
NOTE 2
PLAN
DETAIL E - TOP CORNER
SCALE 1:4   TYP 4
42°
DETAIL F - BRACE CUT, ITEM 5
SCALE 1:4   BOTH CUTS PARALLEL
CG
HPU
SSH-40-120
BELT CONVEYOR
ENVELOPE
INCL. SIDEBOARDS
WALKWAY LINE
STEEL CLEARS: BASE 3.50 SIDE, TOP FRAME 8.25 ABOVE
CONVEYOR; BASE 3.50 INSIDE WALKWAY LINE
CLEARANCE
SCALE 1:16   LOOKING NORTH
NOTES
1.
MATERIAL: RRM SHOP STOCK PER BILL. TUBE A500
GR B, BAR A36.
2.
WELD: AWS D1.1, E70 LOW HYDROGEN. ALL JOINTS
3/16 FILLET ALL AROUND, U.N.O. WHERE TUBE FACES
ARE FLUSH, AND UNDER PAD OVERHANG, FILL THE
FLARE (FLARE-BEVEL) AND TIE INTO THE FILLETS.
SEAL ALL TUBES.
3.
SHOP ORDER:
A.
DRILL ITEM 2 TOP WALL 3/4 DIA AT 13.00 EACH
SIDE OF CL.
B.
DRILL ITEM 6. DRILL AND TAP ITEM 7.
C.
WELD TWO END FRAMES FLAT AND SQUARE:
ITEMS 1, 2, 6, 8.
D.
JOIN WITH ITEMS 3, 4, 5. BOTH BRACES RISE TO
THE SAME END. STAMP THAT END "N".
E.
WELD ITEM 7 LAST, BOLTED TO A 26.00 X 48.00
TEMPLATE, HOLES ±.03. PADS COPLANAR WITHIN
1/8 AFTER WELDING. CHASE THREADS.
4.
FINISH: WIRE BRUSH, SSPC-SP 3, ONE COAT PRIMER,
ONE COAT RRM GREEN. MASK TAPPED HOLES AND
UNDERSIDE OF BASE PLATES. KEEP HOLES TAPED
UNTIL HPU IS SET.
5.
SHIP ITEMS 9-13 LOOSE.
6.
SET OVER CONVEYOR IN ONE PIECE, END STAMPED
"N" TO NORTH. NO MEMBERS ADDED ACROSS
CONVEYOR.
7.
LEVEL ON ITEM 13 SHIMS, DRILL SLAB 1/2 DIA THRU
BASE PLATES, SET ANCHORS. SLAB 5 IN. MIN. THICK.
CUSTOMER PACKS 3/4 NON-SHRINK GROUT.
8.
HPU 2,443 LB OPERATING. MAX LOAD PER LEG 1,290
LB. SHIM HPU FEET IF OUT OVER 1/8.
9.
REF: 26-0417-L02 REV A; ES-114 REV D; SSH 5527-DS
REV 1.
1
4
TS-107
TUBE, SQ, 3 X 3 X 3/16, LEG
A500 GR B
73.00 SQ
41.8
2
2
TS-107
TUBE, SQ, 3 X 3 X 3/16, CROSS BEAM
A500 GR B
58.00 SQ
33.2
3
2
TS-107
TUBE, SQ, 3 X 3 X 3/16, SIDE RAIL, TOP
A500 GR B
45.00 SQ
25.8
4
2
TS-102
TUBE, SQ, 2 X 2 X 3/16, RAIL, LOWER
A500 GR B
45.00 SQ
16.2
5
2
TS-102
TUBE, SQ, 2 X 2 X 3/16, BRACE, SEE DETAIL F
A500 GR B
60.55 MITER 42°
21.8
6
4
FB-507
FLAT BAR, 1/2 X 8, BASE PLATE
A36
5.00 SQ
5.7
7
4
FB-508
FLAT BAR, 3/4 X 4, MOUNTING PAD, TAPPED
A36
4.50 SQ
3.8
8
4
FB-501
FLAT BAR, 1/8 X 3, END CAP
A36
3.00 SQ
0.3
HARDWARE, SHIPPED LOOSE (NOT IN WEIGHT BOX)
9
8
HW-1403
WEDGE ANCHOR, 1/2 X 5-1/2, W/ NUT & WASHER
CARBON STL
-
0.32
10
4
HW-1023
HHCS, 5/8-11 X 1-3/4, ZINC
SAE GR 5
-
0.22
11
4
HW-1206
FLAT WASHER, 5/8, SAE, ZINC
STEEL
-
0.03
12
4
HW-1306
LOCK WASHER, 5/8, SPLIT, ZINC
STEEL
-
0.02
13
4
HW-1510
HORSESHOE SHIM SET, 4 X 4, ASST
STEEL
-
1.60
```

## 26-0417-S02\_HPU-stand-weldment.pdf

[Open the file](output/26-0417-S02_HPU-stand-weldment.pdf) · PDF, 811 KB

1 drawn or scanned page (811 KB).
