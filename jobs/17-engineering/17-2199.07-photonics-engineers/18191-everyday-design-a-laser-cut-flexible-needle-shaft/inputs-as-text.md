# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KCT\_B-size\_border.dxf

[Open the file](inputs/KCT_B-size_border.dxf) · CAD drawing (DXF), 26 KB

```
Drawing with 73 objects on the layers 0, Defpoints, BORDER, TITLE_TEXT
Text in the drawing:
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
KELSEY CREEK TUBE CORPORATION
Laser Processing, Watertown, NY
TITLE
DRAWING / PART NO.
REV
CUSTOMER REF.
DRAWN
DATE
CHECKED
DATE
SCALE
SIZE
SHEET
UNITS
B
mm
CUSTOMER APPROVAL
NAME
SIGNATURE
DATE
NAME
SIGNATURE
DATE
REV
DESCRIPTION
DATE
BY
```

## LCT-014\_revF\_interrupted\_helix.pdf

[Open the file](inputs/LCT-014_revF_interrupted_helix.pdf) · PDF, 11 KB

```
--- page 1 of 3 ---
Kelsey Creek Tube Corporation, Laser Processing, Watertown, NY
LCT-014 rev F   page 1
Laser-cut tube: interrupted helix design standard
LCT-014 rev F, effective 12 January 2026. Owner: James Marshall, Laser Processing. Replaces rev E.
1. Scope
1.1
Covers helical and interrupted helical cut patterns in round metal tube, 0.3 to 3.0 mm OD, cut in Buildings 2 and 6.
Customer drawings take precedence where they differ.
1.2
Straight slots, windows and linkage patterns are in LCT-015. Flat sheet is in LCT-020.
2. Stations
Table 1. Laser stations and nominal cut widths
Station
Source
Tube
Wall (mm)
Kerf at OD (mm)
HAZ (mm)
LS-1
1070 nm fiber, CW/modulated, 300 W
304, 316L
0.15 to 0.40
0.035 ± 0.005
≤ 0.020
LS-3
1070 nm QCW fiber, water-fed, O2
assist
304, 316L, L605
0.05 to 0.15
0.025 ± 0.003
≤ 0.008
LS-5
1030 nm femtosecond, 40 W, Ar assist
NiTi, L605, PtIr
0.03 to 0.25
0.020 ± 0.002
none
measurable
2.1
304 tube with wall up to 0.15 mm goes to LS-3 unless the customer asks for no heat-affected zone.
3. Flat pattern file
3.1
DXF, R2010 or later, millimeters, full size. X is the tube axis with X = 0 at the distal end face. Y is the
circumference developed at nominal OD, from Y = 0 to Y = pi x OD. The outside surface faces the viewer (Figure
1).
X
Y
0
pi x OD
pitch
Outside surface toward viewer. Right-hand helix shown.
Figure 1. Flat pattern axes
3.2
Helical cuts are single-pass. Draw each on the kerf centerline, with no kerf allowance.
3.3
Relief holes are drawn as circles at finished size. The controller offsets inward by half the kerf.
3.4
A cut that crosses the seam is split there: one piece ends on Y = 0 and the next starts on Y = pi x OD at the same
X, or the reverse. No cut is drawn outside the band. A relief hole that straddles the seam is drawn once, whole, at
its center.
3.5
Use lines and polylines for cuts and circles for relief holes. Splines and blocks do not load. Chord error on curved
paths 0.002 mm or less.
3.6
Draw every cut in the part. The programmer loads the file as it stands and does not array features.

--- page 2 of 3 ---
Kelsey Creek Tube Corporation, Laser Processing, Watertown, NY
LCT-014 rev F   page 2
Table 2. Layers
Layer
Color
Holds
CUT
1 (red)
Helical cuts, centerline
RELIEF
3 (green)
Relief holes
TUBE_REF
8 (gray)
Tube outline, 0 to part length. Not cut.
ZONE_REF
5 (blue)
Zone breaks and zone names. Not cut.
3.7
Name the file part number, revision, then FP: for example LC-1940-A_FP.dxf. The drawing PDF takes the same
name with DWG in place of FP. First issue to a customer is rev A.
4. Pattern rules
4.1
Cut angle and bridge angle are measured around the tube axis, between relief hole centers (Figure 2). Hold one
cut angle and one bridge angle through the whole cut field. Vary stiffness with pitch.
cut angle
bridge angle
relief hole 0.060 dia.
kerf
bridge
around tube >
Figure 2. Cut and bridge
4.2
The sum of cut and bridge angles must not divide evenly into 360 degrees. Bridges that line up from turn to turn
make the tube bend in a preferred plane.
4.3
Net bridge, hole edge to hole edge at the OD: 0.20 mm minimum. Pitch less relief hole diameter: 0.25 mm
minimum for wall up to 0.15 mm.
4.4
Every cut ends in a 0.060 mm relief hole at both ends.
4.5
Set pitch from coupon data on the same tube size, temper and finish. Average the valid coupons at each pitch and
interpolate between tested pitches. Do not extrapolate. Aim for the middle of the stiffness range, and round pitch to
0.01 mm.
4.6
Neighboring zones: the larger pitch is no more than 2.5 times the smaller. Between zones, change pitch linearly
with rotation over two full turns, centered on the zone break.
4.7
Cut and bridge angles run on without a break through the blends. If the last cut does not fit inside the field, leave it
out. Do not shorten it.
5. Capability
Table 3. Tolerances held in production, LS-3 and LS-5
Feature
Tolerance
Pitch
± 0.02 mm
Cut angle and bridge angle
± 2 deg
Relief hole diameter
± 0.010 mm
Kerf at OD
see Table 1
Axial position of cut field and zone breaks
± 0.25 mm
Overall part length, 1000 mm and under
± 0.5 mm

--- page 3 of 3 ---
Kelsey Creek Tube Corporation, Laser Processing, Watertown, NY
LCT-014 rev F   page 3
6. Customer drawing
6.1
One sheet where it fits. It shows: the part with overall length, cut field and zone breaks dimensioned from the distal
end; tube size and material; an enlarged developed view of the cut pattern with pitch, cut angle, bridge angle, relief
hole and kerf dimensioned; a zone table; hand of helix; tolerances; finish and cleaning; and revision.
6.2
Zone table columns: zone, from X, to X, pitch, cut angle, bridge angle, turns, and expected stiffness and strength
from the coupon data.
6.3
For pricing, state the number of pierces and the total helical cut length at the OD. Count one pierce for each helical
cut, since the two relief holes are cut on the same pierce. Seam splits add no pierces. Cut length is measured
along the helix between relief hole centers and leaves out the holes.
6.4
Standard notes for 304 tube off LS-3: inside and outside free of dross, spatter and burrs; heat tint removed;
ultrasonic clean, microblast and passivate to ASTM A967; inspect at 40x.
Revision history
Rev
Date
Change
D
14 Aug 2023
Relief holes required on all cuts, was optional
E
3 Feb 2025
LS-5 added. Splines no longer accepted.
F
12 Jan 2026
Blend length set at two turns, was "as needed". Pierce count rule added (6.3).
```

## SK-0417\_revB.pdf

[Open the file](inputs/SK-0417_revB.pdf) · PDF, 4 KB

```
19G FLEXIBLE NEEDLE SHAFT: CUT FIELD REQUIREMENTS
Not to scale. Dimensions in mm. Distal end at left.
Z1
Z2
Z3
Z4
solid
solid
12.0
72.0
122.0
162.0
192.0
735.0 ± 0.5
12.0 solid for bevel and dimple grind
hub bond end
Zone breaks ± 1.0
First cut starts 12.0 to 12.5
Last cut ends 189.0 to 192.0
No cut edge outside 12.0 to 192.0
Zone
From
To
Bend stiffness EI
(N·mm²)
Tensile yield
(N)
Torque yield, both
directions (N·mm)
Bend radius with no
permanent set (mm)
Where it sits in use
Z1
12.0
72.0
900 ± 10 %
50 min
12 min
25 or tighter
Past the scope tip, articulated
Z2
72.0
122.0
1700 ± 10 %
50 min
12 min
40 or tighter
Scope bending section
Z3
122.0
162.0
2900 ± 10 %
50 min
12 min
no requirement
Scope insertion tube
Z4
162.0
192.0
4200 ± 10 %
50 min
12 min
no requirement
Run-out to solid shaft
NOTES
1. Tube: 304 stainless, full hard, ASTM A908. OD 1.067 ± 0.008, ID 0.864 ± 0.013. Kelsey Creek lot W26-0188.
2. Helix: single start, right-hand.
3. Stiffness and strength apply to the bare cut tube. The PET sleeve goes on after cutting, at Tilden.
4. Stiffness within a blend between zones may be anywhere between the two zone values.
5. Bore to pass a 0.80 mm dia. stylet, full length, after cutting and finishing.
6. Clean, microblast and passivate. No electropolish. No markings on the shaft.
7. Bevel, dimple pattern, hub and sleeve are by Tilden and are not part of this order.
Tilden Pulmonary Devices, Inc.
Rochester, NY
TITLE
Shaft, needle, 19G flexible
SKETCH NO.
SK-0417
REV
B
DATE
4 May 2026
DRAWN
Nadia Russell
CHECKED
Ronald Green
Rev A, 9 Feb 2026: first issue for coupon trial.
Rev B, 4 May 2026: Z4 added, stiffness targets set.
```

## TR-26-031\_coupon\_tests.xlsx

[Open the file](inputs/TR-26-031_coupon_tests.xlsx) · Excel workbook, 20 KB

**Sheet: Report**

| Kelsey Creek Tube Corporation - Process Development Lab, Building 6, Watertown, NY |   |
|---|---|
| Laser-cut coupon test report |   |
| Report no. | TR-26-031 |
| Customer | Tilden Pulmonary Devices, Inc. |
| Subject | 19G needle tube, interrupted helix, stiffness and strength against pitch |
| Tested by | Kavita Castro |
| Reviewed by | Wayne Parker |
| Test dates | 16 to 27 March 2026 |
| Issued | 31 March 2026 |
| Tube |   |
| Material | 304 stainless, welded and drawn, full hard, ASTM A908 |
| Tube lot | W26-0188 |
| OD / ID nominal | 1.067 mm / 0.864 mm |
| OD measured | 1.066 to 1.069 mm (20 places) |
| ID measured | 0.861 to 0.867 mm (20 places) |
| Cutting |   |
| Station | LS-3, 1070 nm QCW fiber laser, water-fed, oxygen assist |
| Kerf measured at OD | 0.023 to 0.027 mm |
| Cut-end relief holes | 0.060 mm dia., every cut, both ends (LCT-014 para. 4.4) |
| Hand | Right-hand, single start |
| Coupon | 120 mm long, 80 mm cut length, constant pitch |
| Finish | Ultrasonic clean, microblast, passivate. No electropolish. |
| Patterns | Cut angle / bridge angle at OD, between relief hole centers |
| A | 120 deg cut / 30 deg bridge |
| B | 110 deg cut / 40 deg bridge |
| C | 100 deg cut / 50 deg bridge |
| Tests |   |
| Bend stiffness | All coupons. Three-point bend, 50 mm span. EI = slope x span^3 / 48. Mean of four rotations, 90 deg apart. |
| Tensile yield | Coupons -1 to -3. Load at 0.2 % offset over 80 mm gauge length. |
| Torque yield | Coupons -4 to -6. Torque at 2 deg/cm permanent twist, worst of the two directions. |
| Bend radius | Coupons -7 and -8. Wrapped 180 deg on mandrels of decreasing radius. Value is the tightest radius with no permanent set. Mandrels: 10, 12, 15, 20, 25, 30, 40, 50, 60, 75, 100, 125 mm. |
| Blank cell | Test not run on that coupon. |
| Void | Result discarded, reason in Remarks. Coupon not replaced. |

**Sheet: Coupons**

| Coupon | Test date | Pattern | Cut (deg) | Bridge (deg) | Pitch (mm) | Bend slope (N/mm) | EI (N·mm²) | Tensile yield (N) | Torque yield (N·mm) | Min bend radius (mm) | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S-1 | 2026-03-16 | Solid |   |   |   | 2.719 | 7081 | 323.2 |   |   |   |
| S-2 | 2026-03-16 | Solid |   |   |   | 2.747 | 7154 | 333.1 |   |   |   |
| S-3 | 2026-03-16 | Solid |   |   |   | 2.642 | 6880 | 343.8 |   |   |   |
| S-4 | 2026-03-16 | Solid |   |   |   | 2.569 | 6690 |   | 81.7 |   |   |
| S-5 | 2026-03-16 | Solid |   |   |   | 2.745 | 7148 |   | 83.1 |   |   |
| S-6 | 2026-03-16 | Solid |   |   |   | 2.671 | 6956 |   | 80.7 |   |   |
| S-7 | 2026-03-16 | Solid |   |   |   | 2.567 | 6685 |   |   | 100 |   |
| S-8 | 2026-03-16 | Solid |   |   |   | 2.752 | 7167 |   |   | 100 |   |
| A030-1 | 2026-03-17 | A | 120 | 30 | 0.3 | 0.1295 | 337 | 37.3 |   |   |   |
| A030-2 | 2026-03-17 | A | 120 | 30 | 0.3 | 0.1312 | 342 | 40.2 |   |   |   |
| A030-3 | 2026-03-17 | A | 120 | 30 | 0.3 | 0.1294 | 337 | 39.5 |   |   |   |
| A030-4 | 2026-03-17 | A | 120 | 30 | 0.3 | 0.1283 | 334 |   | 8.8 |   |   |
| A030-5 | 2026-03-17 | A | 120 | 30 | 0.3 | 0.1292 | 336 |   | 9.5 |   |   |
| A030-6 | 2026-03-17 | A | 120 | 30 | 0.3 | 0.1277 | 333 |   | 8.9 |   |   |
| A030-7 | 2026-03-17 | A | 120 | 30 | 0.3 | 0.1298 | 338 |   |   | 10 |   |
| A030-8 | 2026-03-17 | A | 120 | 30 | 0.3 | 0.1282 | 334 |   |   | 10 |   |
| A040-1 | 2026-03-17 | A | 120 | 30 | 0.4 | 0.1679 | 437 | 40.1 |   |   |   |
| A040-2 | 2026-03-17 | A | 120 | 30 | 0.4 | 0.1682 | 438 | 40.3 |   |   |   |
| A040-3 | 2026-03-17 | A | 120 | 30 | 0.4 | 0.1671 | 435 | 40.6 |   |   |   |
| A040-4 | 2026-03-17 | A | 120 | 30 | 0.4 | 0.1709 | 445 |   | 9 |   |   |
| A040-5 | 2026-03-17 | A | 120 | 30 | 0.4 | 0.167 | 435 |   | 9.3 |   |   |
| A040-6 | 2026-03-17 | A | 120 | 30 | 0.4 | 0.169 | 440 |   | 9.9 |   |   |
| A040-7 | 2026-03-17 | A | 120 | 30 | 0.4 | 0.1694 | 441 |   |   | 10 |   |
| A040-8 | 2026-03-17 | A | 120 | 30 | 0.4 | 0.1708 | 445 |   |   | 10 |   |
| A050-1 | 2026-03-17 | A | 120 | 30 | 0.5 | 0.2086 | 543 | 41.9 |   |   |   |
| A050-2 | 2026-03-17 | A | 120 | 30 | 0.5 | 0.2067 | 538 | 40.8 |   |   |   |
| A050-3 | 2026-03-17 | A | 120 | 30 | 0.5 | 0.2037 | 530 | 40.9 |   |   |   |
| A050-4 | 2026-03-17 | A | 120 | 30 | 0.5 | 0.2098 | 546 |   | 9.7 |   |   |
| A050-5 | 2026-03-17 | A | 120 | 30 | 0.5 | 0.2061 | 537 |   | 9.7 |   |   |
| A050-6 | 2026-03-17 | A | 120 | 30 | 0.5 | 0.209 | 544 |   | 9.4 |   |   |
| A050-7 | 2026-03-17 | A | 120 | 30 | 0.5 | 0.2031 | 529 |   |   | 10 |   |
| A050-8 | 2026-03-17 | A | 120 | 30 | 0.5 | 0.2042 | 532 |   |   | 10 |   |
| A070-1 | 2026-03-18 | A | 120 | 30 | 0.7 | 0.2851 | 742 | 43.2 |   |   |   |
| A070-2 | 2026-03-18 | A | 120 | 30 | 0.7 | 0.2744 | 715 | Void |   |   | Void tensile, slipped in grip |
| A070-3 | 2026-03-18 | A | 120 | 30 | 0.7 | 0.2771 | 722 | 43.7 |   |   |   |
| A070-4 | 2026-03-18 | A | 120 | 30 | 0.7 | 0.2773 | 722 |   | 9.4 |   |   |
| A070-5 | 2026-03-18 | A | 120 | 30 | 0.7 | 0.2795 | 728 |   | 9.8 |   |   |
| A070-6 | 2026-03-18 | A | 120 | 30 | 0.7 | 0.2816 | 733 |   | 9.7 |   |   |
| A070-7 | 2026-03-18 | A | 120 | 30 | 0.7 | 0.2806 | 731 |   |   | 15 |   |
| A070-8 | 2026-03-18 | A | 120 | 30 | 0.7 | 0.2779 | 724 |   |   | 15 |   |
| A100-1 | 2026-03-18 | A | 120 | 30 | 1 | 0.3776 | 983 | 44.1 |   |   |   |
| A100-2 | 2026-03-18 | A | 120 | 30 | 1 | 0.3895 | 1014 | 44.2 |   |   |   |
| A100-3 | 2026-03-18 | A | 120 | 30 | 1 | 0.384 | 1000 | 46.2 |   |   |   |
| A100-4 | 2026-03-18 | A | 120 | 30 | 1 | 0.3713 | 967 |   | 10.5 |   |   |
| A100-5 | 2026-03-18 | A | 120 | 30 | 1 | 0.392 | 1021 |   | 9.7 |   |   |
| A100-6 | 2026-03-18 | A | 120 | 30 | 1 | 0.3793 | 988 |   | 10.2 |   |   |
| A100-7 | 2026-03-18 | A | 120 | 30 | 1 | 0.393 | 1023 |   |   | 20 |   |
| A100-8 | 2026-03-18 | A | 120 | 30 | 1 | 0.3831 | 998 |   |   | 20 |   |
| A150-1 | 2026-03-18 | A | 120 | 30 | 1.5 | 0.5332 | 1389 | 46.9 |   |   |   |
| A150-2 | 2026-03-18 | A | 120 | 30 | 1.5 | 0.5199 | 1354 | 46.6 |   |   |   |
| A150-3 | 2026-03-18 | A | 120 | 30 | 1.5 | 0.5366 | 1397 | 47.4 |   |   |   |
| A150-4 | 2026-03-18 | A | 120 | 30 | 1.5 | 0.5341 | 1391 |   | 11.1 |   |   |
| A150-5 | 2026-03-18 | A | 120 | 30 | 1.5 | 0.5319 | 1385 |   | 10.9 |   |   |
| A150-6 | 2026-03-18 | A | 120 | 30 | 1.5 | 0.5214 | 1358 |   | 10.4 |   |   |
| A150-7 | 2026-03-18 | A | 120 | 30 | 1.5 | 0.5393 | 1404 |   |   | 25 |   |
| A150-8 | 2026-03-18 | A | 120 | 30 | 1.5 | 0.5441 | 1417 |   |   | 30 |   |
| A200-1 | 2026-03-19 | A | 120 | 30 | 2 | 0.6656 | 1733 | 51 |   |   |   |
| A200-2 | 2026-03-19 | A | 120 | 30 | 2 | 0.6964 | 1814 | 51 |   |   |   |
| A200-3 | 2026-03-19 | A | 120 | 30 | 2 | 0.658 | 1714 | 52.1 |   |   |   |

… (165 more rows in the original file)
