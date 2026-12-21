# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-S-0318\_Attachment\_Calculation\_Package.pdf

[Open the file](output/26-S-0318_Attachment_Calculation_Package.pdf) · PDF, 292 KB

```
--- page 1 of 13 ---
Job 26-S-0318  |  Quad Avenue Distribution Center, Building 2  |  PV attachment calculations
Page 1
Brandt-Hollis Roofing & Energy, Inc.  |  Solar Group
PV Attachment Calculation Package
Seam clamp spacing, rooftop array, Building 2
Job no.
26-S-0318    (work order ENG-26-0847)
Project
Quad Avenue Distribution Center, Building 2, 965.1 kWdc roof-mounted PV
Address
6431 Quad Avenue, Baltimore, MD 21205
Owner
Kresson Logistics Properties LLC
Permit
Baltimore City, building permit for roof-mounted PV
Project manager
Latoya Ferguson
Reviewing engineer
Cheryl Evans, PE
Array layout
S-101 Rev B, August 5, 2026
Design standard
2021 IBC, ASCE 7-16 (ASD), company standard ES-07 Rev 4
Result
The Corvane SL-2 clamps may be spaced at 24, 48 or 72 in. along the rail, depending on the part of the roof. Every
ES-07 check passes with a demand/capacity ratio (D/C) of 0.95 or less. The layout uses 3,196 clamps and the same
number of L-feet. Sheets P-1 to P-5 show where each one goes.
Region
Zone 2, edge
Zone 1, edge
Zone 1, interior
Zone 1′, edge
Zone 1′, interior
Clamp spacing
24 in
48 in
72 in
72 in
72 in
Largest D/C
0.92
0.92
0.95
0.95
0.95
Governing check
Module, uplift
Roof clip, uplift
Rail deflection
Rail deflection
Rail deflection
Contents
1. Design basis and references
2. Load derivation
3. Roof regions
4. Worked region: zone 1, edge
5. Results for all regions
6. Components and allowables
7. Clamp placement and count
P-1. Regions and clamp spacing (11x17)
P-2 to P-5. Clamp layout, Arrays A to D (11x17)
Prepared by
Date
Reviewed by
Date
Reviewer's seal and signature

--- page 2 of 13 ---
Job 26-S-0318  |  Quad Avenue Distribution Center, Building 2  |  PV attachment calculations
Page 2
1. Design basis and references
Site and building
Item
Value
Source
Roof
320 ft x 200 ft gable, ridge E-W at mid-width, slope 1/4 on 12 (1.19°)
Design criteria 1
Eave height h
30 ft on all sides. No parapet, no higher roof
Design criteria 1
Roof panel
Tarrant TS-324, 3 in. trapezoidal standing seam, 24 ga, 50 ksi, seams at 24 in.
Design criteria 1
Panel clips
Tarrant HC-3 high clip, every seam on every purlin, 2 screws
Design criteria 1
Purlins
8 in. Z, 14 ga, 5 ft on center, including the eave bays
Design criteria 1
Wind
V = 115 mph, Exposure C, Risk Category II, enclosed. Kd = 0.85, Kzt = 1.0, Ke = 1.0
Design criteria 2
Snow
pg = 25 psf, Ce = 0.9, Ct = 1.2, Is = 1.0
Design criteria 2
Seismic
SDC B. Does not govern; no calculation needed
Design criteria 2
Array
1,664 Halvorsen HS-580N-144 modules, portrait, on two CM-300 rails per row. Top
of module 8 in. above the roof pan
S-101 Rev B
References
• ASCE 7-16, Minimum Design Loads: Sections 7.3, 26.10, 29.4.4; Figures 29.4-8 and 30.3-2A.
• Company standard ES-07 Rev 4, Flush-Mounted PV on Standing-Seam Metal Roofs.
• S-101 Rev B, PV array layout, August 5, 2026 (PDF and DXF).
• Project Design Criteria, 26-S-0318, Rev 1, August 6, 2026.
• Corvane ED-0412 Rev F, February 2026: CM-300 rail, SL-2 clamp, LF-2 L-foot.
• Tarrant Panel Technical Manual, Section 4, edition 2010: TS-324 panel and HC-3 clip.
• Halvorsen HS-580N-144 datasheet, EN-US 2026-01.
• Dunmore Structural Associates letter, July 14, 2026, as quoted in the Project Design Criteria.
ES-07 applies
The roof slope is under 7°. The modules sit 8 in. above the roof, within the 2 to 10 in. range. The smallest setback is 8
ft, against a required 2 x 8 = 16 in.
Assumptions
• Gaps between panels are 1/2 in. both ways. They fall every 3.76 ft along the row and every 7.52 ft up the slope.
ASCE 7-16 Section 29.4.4 limits the spacing of gaps to 6.7 ft. This package takes the limit as met by the gaps at
3.76 ft.
• The Tarrant downward load table does not deduct the panel's own weight, so 1.28 psf is taken off the table value.
• The clip check spreads the clamp loads evenly along the seam, as ES-07 does. With the rails where S-101 puts
them, the worst-placed clip in zone 1, edge carries 5.60 ft of PV instead of 5.00 ft. Its D/C ratio is 0.99, which still
passes.
• Wind on the roof panel itself is not added to the clip load. ES-07 checks the clip for the uplift delivered by the array.
Not in this package
• Purlins and frames. The Dunmore letter accepts up to 4.0 psf of added dead load and clamp spacing up to 72 in.
This array adds 2.98 psf and stays within 72 in.
• Module mid clamps and end clamps. The Corvane data sheet gives no allowable loads for them.

--- page 3 of 13 ---
Job 26-S-0318  |  Quad Avenue Distribution Center, Building 2  |  PV attachment calculations
Page 3
2. Load derivation
2.1 Velocity pressure
Kz = 0.98 at 30 ft, Exposure C (ASCE 7-16 Table 26.10-1).
qh = 0.00256 Kz Kzt Kd Ke V2 = 0.00256 x 0.98 x 1.0 x 0.85 x 1.0 x 1152 = 28.20 psf
2.2 Wind pressure on the modules
p = qh (GCp) (γE) (γa), not less than 16 psf (strength level) in either direction.
Zone
GCp at small area
GCp at large area
1′
−0.9 at 100 sf
−0.4 at 1,000 sf
1
−1.7 at 10 sf
−1.0 at 500 sf
2
−2.3 at 10 sf
−1.4 at 500 sf
3
−3.2 at 10 sf
−1.4 at 500 sf
All, downward
+0.3 at 10 sf
+0.2 at 100 sf
Between the two areas A1 and A2:   GCp = GCp1 + (GCp2 − GCp1) x log(A / A1) / log(A2 / A1)
Equalization factor:   γa = 0.8 − 0.4 x log(A / 10), between 0.8 at 10 sf and 0.4 at 100 sf
Array edge factor:   γE = 1.5 for uplift on edge modules, 1.0 for other uplift and for all downward pressure
Downward wind is at most 28.20 x 0.3 x 0.8 = 6.8 psf, so the 16 psf minimum governs everywhere.
2.3 Dead load D
Row pitch = 89.69 + 0.5 = 90.19 in. = 7.516 ft.   Column pitch = 44.65 + 0.5 = 45.15 in. = 3.763 ft.
Module: 69.4 lb / (7.516 x 3.763) = 2.45 psf
Two rails: 2 x 1.05 lb/ft / 7.516 ft = 0.28 psf
Clamps, hardware and wiring: 0.25 psf
D = 2.45 + 0.28 + 0.25 = 2.98 psf
2.4 Snow load S
pf = 0.7 Ce Ct Is pg = 0.7 x 0.9 x 1.2 x 1.0 x 25 = 18.9 psf
Low-slope minimum (Section 7.3.4), pg above 20 psf: pm = 20 Is = 20.0 psf
S = larger of the two = 20.0 psf. Unbalanced snow is not required on a gable flatter than 1/2 on 12. There is no
parapet or higher roof to cause drifting.
2.5 Load combinations (ASD)
Direction
Combination
With p = 16 psf downward
Uplift
0.6D + 0.6W, net uplift = 0.6p − 0.6D
0.6p − 1.79 psf
Downward
D + S
2.98 + 20.0 = 23.0 psf
D + 0.6W
2.98 + 9.6 = 12.6 psf
D + 0.75(0.6W) + 0.75S
2.98 + 7.2 + 15.0 = 25.2 psf (governs everywhere)

--- page 4 of 13 ---
Job 26-S-0318  |  Quad Avenue Distribution Center, Building 2  |  PV attachment calculations
Page 4
3. Roof regions
Roof zones use h = 30 ft: zone 3 is an L at each corner, 6 ft wide with 18 ft legs. Zone 2 runs to 18 ft from the roof edge
and zone 1 to 36 ft. The rest is zone 1′.
An edge module has any part within 1.5 Lp = 1.5 x 89.69 / 12 = 11.21 ft of an array edge. All four sides of every array
are array edges: the outer sides face a roof edge, the aisle is 11 ft 1 1/2 in. wide and the ridge gap is 18 ft 8 3/4 in. The
15 ft x 15 ft opening at EF-1 and EF-2 in Array D is an array edge too. Every module takes the worst zone that any part
of it touches.
In the table, columns are counted from the nearest gable end: from the west in Arrays A and C, and from the east in
Arrays B and D. S-101 numbers the columns in B and D from the west, so column 1 here is S-101 column 38 there.
Region
Modules
Where (each array, unless noted)
2E   Zone 2, edge
376
Rows 1-2, all columns. Rows 3-11, columns 1-2
1E   Zone 1, edge
92
Rows 3-4, columns 3 and 36-38. Rows 5-9, column 3. Rows 10-11, columns 3-7
1I   Zone 1, interior
336
Rows 3-4, columns 4-35. Rows 5-9, columns 4-7
1′E   Zone 1′, edge
320
Rows 5-9, columns 36-38. Rows 10-11, columns 8-38. Array D also: rows 8-9,
columns 15-24
1′I   Zone 1′, interior
540
Rows 5-9, columns 8-35, less the modules above in Array D
Total
1664
No module touches zone 3: the arrays start 8 ft from the eaves and 11 ft 6 in. from the gable ends. Every zone 2
module is an edge module. Those two regions need no calculation. Sheet P-1 shows the regions on the roof plan.

--- page 5 of 13 ---
Job 26-S-0318  |  Quad Avenue Distribution Center, Building 2  |  PV attachment calculations
Page 5
4. Worked region: zone 1, edge, clamps at 48 in.
This region has the tightest strength check on the roof, the roof panel clip. The other regions follow the same steps with
their own GCp, γE and spacing. Section 5 gives their intermediate values. The figures below are rounded; the ratios
come from unrounded values.
Step 1. Wind uplift at the clamp
Rail tributary width = half the row pitch = 7.516 / 2 = 3.758 ft
A = 4.0 ft x 3.758 ft = 15.03 sf
GCp = −1.7 + (−1.0 + 1.7) x log(15.03 / 10) / log(500 / 10) = −1.627
γa = 0.8 − 0.4 x log(15.03 / 10) = 0.729     γE = 1.5
p = 28.20 x 1.627 x 1.5 x 0.729 = 50.2 psf, more than 16 psf
Net uplift = 0.6 x 50.2 − 0.6 x 2.98 = 28.3 psf
Step 2. Clamp on the seam
Uplift = 28.3 x 15.03 = 426 lb.   D/C = 426 / 490 = 0.87
Downward = 25.2 x 15.03 = 379 lb.   D/C = 379 / 690 = 0.55
Step 3. Roof panel clip, uplift
Clamps line up on the same seams from rail to rail, so one clip holds the uplift over the clamp spacing times the 5 ft
purlin spacing.
A = 4.0 ft x 5.0 ft = 20.0 sf
GCp = −1.7 + 0.7 x log(2.0) / log(50) = −1.576     γa = 0.8 − 0.4 x log(2.0) = 0.680
p = 28.20 x 1.576 x 1.5 x 0.680 = 45.3 psf.   Net uplift = 0.6 x 45.3 − 1.79 = 25.4 psf
Uplift on clip = 25.4 x 20.0 = 508 lb.   D/C = 508 / 550 = 0.92 (governs)
Step 4. Roof panel between purlins, downward
Load on the loaded seam = 25.2 psf x 48 / 24 = 50.4 psf
Allowable at 5 ft span = 88 − 1.28 = 86.7 psf.   D/C = 50.4 / 86.7 = 0.58
Step 5. Rail, simple span of 48 in.
The larger of net uplift (28.3 psf) and downward (25.2 psf) is used: w = 28.3 x 3.758 / 12 = 8.87 lb/in
M = w s2 / 8 = 8.87 x 482 / 8 = 2,555 in-lb.   fb = 2,555 / 0.46 = 5.55 ksi.   D/C = 5.55 / 19.5 = 0.28
Deflection = 5 w s4 / (384 E I) = 5 x 8.87 x 484 / (384 x 10,100,000 x 0.72) = 0.084 in.   Limit = 48 / 180 = 0.267 in.  
D/C = 0.32
Step 6. Module (A = one module = 89.69 x 44.65 / 144 = 27.81 sf)
GCp = −1.517, γa = 0.622, p = 28.20 x 1.517 x 1.5 x 0.622 = 39.9 psf, net uplift = 22.2 psf.   D/C = 22.2 / 33.4 = 0.66
Downward = 25.2 psf.   D/C = 25.2 / 75.2 = 0.33.   The rails are 22 7/16 in. (570 mm) from each module end, inside
the 400 to 620 mm the rating requires.
Step 7. Sliding along the seam, and the L-foot
Down-slope load = 379 lb x sin(1.19°) = 7.9 lb.   D/C = 7.9 / 320 = 0.02
L-foot: 426 / 1,120 = 0.38 uplift and 379 / 1,450 = 0.26 downward.   D/C = 0.38
Step 8. Try the next wider spacing, 72 in.
Clip: A = 30 sf, GCp = −1.503, γa = 0.609, p = 38.7 psf, net 21.5 psf, 644 lb.   D/C = 644 / 550 = 1.17. Fails.
Clamp uplift at 72 in. also fails, at 1.11. The widest spacing for zone 1, edge is 48 in.

--- page 6 of 13 ---
Job 26-S-0318  |  Quad Avenue Distribution Center, Building 2  |  PV attachment calculations
Page 6
5. Results for all regions
5.1 Intermediate values at the adopted spacing
2E
Zone 2, edge
1E
Zone 1, edge
1I
Zone 1,
interior
1′E
Zone 1′, edge
1′I
Zone 1′,
interior
Clamp spacing (in)
24
48
72
72
72
γE, uplift
1.5
1.5
1.0
1.5
1.0
Clamp and rail: A (sf)
7.52
15.03
22.55
22.55
22.55
   GCp
−2.300
−1.627
−1.555
−0.900
−0.900
   γa
0.800
0.729
0.659
0.659
0.659
   p, strength (psf)
77.8
50.2
28.9
25.1
16.7
   Net uplift, ASD (psf)
44.9
28.3
15.5
13.3
8.2
Roof clip: A (sf)
10.0
20.0
30.0
30.0
30.0
   GCp
−2.300
−1.576
−1.503
−0.900
−0.900
   γa
0.800
0.680
0.609
0.609
0.609
   p, strength (psf)
77.8
45.3
25.8
23.2
16.0
   Net uplift, ASD (psf)
44.9
25.4
13.7
12.1
7.8
Module, A = 27.81 sf: GCp
−2.065
−1.517
−1.517
−0.900
−0.900
   p, strength (psf)
54.4
39.9
26.6
23.7
16.0
   Net uplift, ASD (psf)
30.8
22.2
14.2
12.4
7.8
Downward load, ASD (psf)
25.2
25.2
25.2
25.2
25.2
5.2 Demand / capacity at the adopted spacing
Check (allowable)
2E
Zone 2, edge
1E
Zone 1, edge
1I
Zone 1,
interior
1′E
Zone 1′, edge
1′I
Zone 1′,
interior
Clamp, uplift (490 lb)
338 lb
0.69
426 lb
0.87
350 lb
0.71
299 lb
0.61
186 lb
0.38
Clamp, downward (690 lb)
189 lb
0.27
379 lb
0.55
568 lb
0.82
568 lb
0.82
568 lb
0.82
Roof clip, uplift (550 lb)
449 lb
0.82
508 lb
0.92
411 lb
0.75
364 lb
0.66
234 lb
0.43
Roof panel, downward (86.7 psf)
25.2 psf
0.29
50.4 psf
0.58
75.6 psf
0.87
75.6 psf
0.87
75.6 psf
0.87
Rail bending (19.5 ksi)
2.20 ksi
0.11
5.55 ksi
0.28
11.11 ksi
0.57
11.11 ksi
0.57
11.11 ksi
0.57
Rail deflection (s / 180)
0.008 in
0.06
0.084 in
0.32
0.379 in
0.95
0.379 in
0.95
0.379 in
0.95
Module, uplift (33.4 psf)
30.8 psf
0.92
22.2 psf
0.66
14.2 psf
0.42
12.4 psf
0.37
7.8 psf
0.23
Module, downward (75.2 psf)
25.2 psf
0.33
25.2 psf
0.33
25.2 psf
0.33
25.2 psf
0.33
25.2 psf
0.33
Sliding along seam (320 lb)
3.9 lb
0.01
7.9 lb
0.02
11.8 lb
0.04
11.8 lb
0.04
11.8 lb
0.04
L-foot, worst direction
0.30
0.38
0.39
0.39
0.39
Governing check
Module, uplift
Roof clip,
uplift
Rail
deflection
Rail
deflection
Rail
deflection
Largest D/C
0.92, passes
0.92, passes
0.95, passes
0.95, passes
0.95, passes
Each cell gives the demand and, in bold, the D/C ratio. The governing check is shaded. A wind pressure of 16.0 psf is the ES-07
minimum.

--- page 7 of 13 ---
Job 26-S-0318  |  Quad Avenue Distribution Center, Building 2  |  PV attachment calculations
Page 7
5.3 Spacings tried
Largest D/C ratio and the check that governs it. The adopted spacing is shaded. The rail maker allows no more than 72
in.
Clamp spacing
2E
Zone 2, edge
1E
Zone 1, edge
1I
Zone 1,
interior
1′E
Zone 1′, edge
1′I
Zone 1′,
interior
24 in
0.92
Module, uplift
0.66
Module, uplift
0.42
Module, uplift
0.37
Module, uplift
0.33
Module,
downward
48 in
1.28 FAILS
Roof clip, uplift
0.92
Roof clip, uplift
0.59
Roof clip, uplift
0.58
Roof panel,
downward
0.58
Roof panel,
downward
72 in
1.63 FAILS
Roof clip, uplift
1.17 FAILS
Roof clip, uplift
0.95
Rail deflection
0.95
Rail deflection
0.95
Rail deflection
6. Components and allowables relied on
Component
Property
Value used
Source
Corvane SL-2 seam clamp
Uplift / downward / along seam, 3 in.
trapezoidal seam, 24 ga steel
490 / 690 / 320 lb
Corvane ED-0412 Rev F.
Test ultimate / 2.0
Set screw torque, 24 ga steel
150 in-lb
Corvane ED-0412 Rev F
Corvane LF-2 L-foot
Uplift / downward / along seam
1,120 / 1,450 / 610 lb
Corvane ED-0412 Rev F
Corvane CM-300 rail,
6005A-T61
Ix, Sx, E
0.72 in4, 0.46 in3, 10,100
ksi
Corvane ED-0412 Rev F
Allowable bending stress
19.5 ksi
Corvane ED-0412 Rev F
Maximum span, two rails per module
72 in.
Corvane ED-0412 Rev F
Longest run without an expansion
joint
150 ft (143.2 ft here)
Corvane ED-0412 Rev F
Tarrant HC-3 high clip
Uplift, 14 ga purlin, 2 screws
550 lb
Tarrant manual, Section 4
Tarrant TS-324 panel, 24 ga
Downward, 5 ft span, three or more
spans
88 psf less 1.28 psf
self-weight
Tarrant manual, Section 4
Halvorsen HS-580N-144
module
Design load, back / front
33.4 / 75.2 psf
Halvorsen datasheet.
Test / 1.5
Size and weight
89.69 x 44.65 x 1.18 in.,
69.4 lb
Halvorsen datasheet

--- page 8 of 13 ---
Job 26-S-0318  |  Quad Avenue Distribution Center, Building 2  |  PV attachment calculations
Page 8
7. Clamp placement and count
Placement rules used on sheets P-2 to P-5
• One SL-2 clamp with one LF-2 L-foot at each marked seam crossing.
• A rail span that touches two regions takes the smaller spacing of the two.
• The last clamp on every rail sits on the last seam under that rail. A span is shortened where needed to get there.
• Rail overhang past the last clamp is at most one third of the spacing for that region. The overhangs are 7 1/2 in. at
the gable ends and 6 3/4 in. at the aisle (limits: 8 in. in zone 2, 16 and 24 in. elsewhere). They are 19 3/8 and 18 5/8
in. at the EF-1 / EF-2 opening (limit 24 in.).
Clamp stations
Stations are in feet from the nearest gable edge: the west edge for Arrays A and C, the east edge for B and D. Station
divided by 2 is the seam number, counting the gable edge as seam 0.
Rails
Clamps
per rail
Clamp spacing by station (ft)
All arrays, rows 1-2
72
24 in from 12 to 154
All arrays, rows 3-4
29
24 in from 12 to 20; 48 in span, 20 to 24; 72 in from 24 to 138; 48 in from 138
to 154
All arrays, rows 5-9
28
24 in from 12 to 20; 48 in span, 20 to 24; 72 in from 24 to 150; 48 in span, 150
to 154
Arrays A, B, C, rows 10-11
29
24 in from 12 to 20; 48 in from 20 to 40; 72 in from 40 to 154
Array D, rows 10-11, east of the
fans
16
24 in from 12 to 20; 48 in from 20 to 40; 72 in from 40 to 70; 48 in span, 70 to
74
Array D, rows 10-11, west of the
fans
12
24 in span, 92 to 94; 72 in from 94 to 154
Installed count
Rows
Array A
Array B
Array C
Array D
1-2
4 rails x 72 = 288
4 rails x 72 = 288
4 rails x 72 = 288
4 rails x 72 = 288
3-4
4 rails x 29 = 116
4 rails x 29 = 116
4 rails x 29 = 116
4 rails x 29 = 116
5-9
10 rails x 28 = 280
10 rails x 28 = 280
10 rails x 28 = 280
10 rails x 28 = 280
10-11
4 rails x 29 = 116
4 rails x 29 = 116
4 rails x 29 = 116
4 rails x 16 = 64
4 rails x 12 = 48
Clamps per array
800
800
800
796
Total: 3,196 SL-2 clamps and 3,196 LF-2 L-feet on 92 rail runs. This is the installed quantity, without spares.

--- page 9 of 13 ---
P-1   REGIONS AND CLAMP SPACING
Quad Avenue Distribution Center, Building 2, 6431 Quad Avenue, Baltimore, MD 21205
Job 26-S-0318   |   Layout from S-101 Rev B   |   Sheet P-1
RIDGE
SOUTH EAVE
NORTH EAVE
WEST GABLE EDGE
EAST GABLE EDGE
EF-1
EF-2
RH-1
24 in
24 in
72 in
72 in
48 in
48 in
48 in
72 in
72 in
72 in
ARRAY A
R1
R2
R3
R4
R5
R6
R7
R8
R9
R10
R11
24 in
24 in
72 in
72 in
48 in
48 in
48 in
72 in
72 in
72 in
ARRAY B
R1
R2
R3
R4
R5
R6
R7
R8
R9
R10
R11
24 in
24 in
72 in
72 in
48 in
48 in
48 in
72 in
72 in
72 in
ARRAY C
R1
R2
R3
R4
R5
R6
R7
R8
R9
R10
R11
24 in
24 in
72 in
72 in
48 in
48 in
48 in
72 in
72 in
72 in
72 in
72 in
ARRAY D
R1
R2
R3
R4
R5
R6
R7
R8
R9
R10
R11
11'-6"
142'-11 1/4"
11'-1 1/2"
142'-11 1/4"
11'-6"
Red dashed lines: roof zone limits. 18 ft from the edge (zone 2 / zone 1), 36 ft (zone 1 / zone 1′). Dotted L at each corner: zone 3, 6 ft wide with 18 ft legs. No module touches zone 3.
CLAMP SPACING
along the rail, maximum
24 in
Zone 2, edge
48 in
Zone 1, edge
72 in
Zone 1, interior
72 in
Zone 1′, edge
72 in
Zone 1′, interior
CLAMPS
Array A
800
Array B
800
Array C
800
Array D
796
Total
3,196
A rail span that touches two regions takes the
smaller spacing. Exact clamp positions are on
P-2 to P-5.
An edge region is any module within 11.21 ft of
an array side or of the fan opening.
N

--- page 10 of 13 ---
P-2   CLAMP LAYOUT, ARRAY A
Quad Avenue Distribution Center, Building 2, 6431 Quad Avenue, Baltimore, MD 21205
Job 26-S-0318   |   Layout from S-101 Rev B   |   Sheet P-2
12
6
14
7
16
8
18
9
20
10
22
11
24
12
26
13
28
14
30
15
32
16
34
17
36
18
38
19
40
20
42
21
44
22
46
23
48
24
50
25
52
26
54
27
56
28
58
29
60
30
62
31
64
32
66
33
68
34
70
35
72
36
74
37
76
38
78
39
80
40
82
41
84
42
86
43
88
44
90
45
92
46
94
47
96
48
98
49
100
50
102
51
104
52
106
53
108
54
110
55
112
56
114
57
116
58
118
59
120
60
122
61
124
62
126
63
128
64
130
65
132
66
134
67
136
68
138
69
140
70
142
71
144
72
146
73
148
74
150
75
152
76
154
77
STATION: feet from the WEST gable edge
SEAM NUMBER: counted from the WEST gable edge (edge = 0), seams at 24 in.
Toward RIDGE
Toward SOUTH EAVE
R1
R1
R2
R2
R3
R3
R4
R4
R5
R5
R6
R6
R7
R7
R8
R8
R9
R9
R10
R10
R11
R11
Rows
Clamps per rail
Clamp spacing by station (ft from the west gable edge)
1-2
72
24 in from 12 to 154
3-4
29
24 in from 12 to 20; 48 in span, 20 to 24; 72 in from 24 to 138; 48 in from 138 to 154
5-9
28
24 in from 12 to 20; 48 in span, 20 to 24; 72 in from 24 to 150; 48 in span, 150 to 154
10-11
29
24 in from 12 to 20; 48 in from 20 to 40; 72 in from 40 to 154
Array A: 800 clamps and 800 L-feet. Black dot = one SL-2 clamp with one
LF-2 L-foot. Blue line = rail.
Count seams from the gable edge and check against the station before
setting clamps. Rows are numbered from the eave.
Tighten set screws to 150 in-lb.
REGION
24 in
Zone 2, edge
48 in
Zone 1, edge
72 in
Zone 1, interior
72 in
Zone 1′, edge
72 in
Zone 1′, interior
N

--- page 11 of 13 ---
P-3   CLAMP LAYOUT, ARRAY B
Quad Avenue Distribution Center, Building 2, 6431 Quad Avenue, Baltimore, MD 21205
Job 26-S-0318   |   Layout from S-101 Rev B   |   Sheet P-3
154
77
152
76
150
75
148
74
146
73
144
72
142
71
140
70
138
69
136
68
134
67
132
66
130
65
128
64
126
63
124
62
122
61
120
60
118
59
116
58
114
57
112
56
110
55
108
54
106
53
104
52
102
51
100
50
98
49
96
48
94
47
92
46
90
45
88
44
86
43
84
42
82
41
80
40
78
39
76
38
74
37
72
36
70
35
68
34
66
33
64
32
62
31
60
30
58
29
56
28
54
27
52
26
50
25
48
24
46
23
44
22
42
21
40
20
38
19
36
18
34
17
32
16
30
15
28
14
26
13
24
12
22
11
20
10
18
9
16
8
14
7
12
6
STATION: feet from the EAST gable edge
SEAM NUMBER: counted from the EAST gable edge (edge = 0), seams at 24 in.
Toward RIDGE
Toward SOUTH EAVE
R1
R1
R2
R2
R3
R3
R4
R4
R5
R5
R6
R6
R7
R7
R8
R8
R9
R9
R10
R10
R11
R11
Rows
Clamps per rail
Clamp spacing by station (ft from the east gable edge)
1-2
72
24 in from 12 to 154
3-4
29
24 in from 12 to 20; 48 in span, 20 to 24; 72 in from 24 to 138; 48 in from 138 to 154
5-9
28
24 in from 12 to 20; 48 in span, 20 to 24; 72 in from 24 to 150; 48 in span, 150 to 154
10-11
29
24 in from 12 to 20; 48 in from 20 to 40; 72 in from 40 to 154
Array B: 800 clamps and 800 L-feet. Black dot = one SL-2 clamp with one
LF-2 L-foot. Blue line = rail.
Count seams from the gable edge and check against the station before
setting clamps. Rows are numbered from the eave.
Tighten set screws to 150 in-lb.
REGION
24 in
Zone 2, edge
48 in
Zone 1, edge
72 in
Zone 1, interior
72 in
Zone 1′, edge
72 in
Zone 1′, interior
N

--- page 12 of 13 ---
P-4   CLAMP LAYOUT, ARRAY C
Quad Avenue Distribution Center, Building 2, 6431 Quad Avenue, Baltimore, MD 21205
Job 26-S-0318   |   Layout from S-101 Rev B   |   Sheet P-4
12
6
14
7
16
8
18
9
20
10
22
11
24
12
26
13
28
14
30
15
32
16
34
17
36
18
38
19
40
20
42
21
44
22
46
23
48
24
50
25
52
26
54
27
56
28
58
29
60
30
62
31
64
32
66
33
68
34
70
35
72
36
74
37
76
38
78
39
80
40
82
41
84
42
86
43
88
44
90
45
92
46
94
47
96
48
98
49
100
50
102
51
104
52
106
53
108
54
110
55
112
56
114
57
116
58
118
59
120
60
122
61
124
62
126
63
128
64
130
65
132
66
134
67
136
68
138
69
140
70
142
71
144
72
146
73
148
74
150
75
152
76
154
77
STATION: feet from the WEST gable edge
SEAM NUMBER: counted from the WEST gable edge (edge = 0), seams at 24 in.
Toward NORTH EAVE
Toward RIDGE
R1
R1
R2
R2
R3
R3
R4
R4
R5
R5
R6
R6
R7
R7
R8
R8
R9
R9
R10
R10
R11
R11
Rows
Clamps per rail
Clamp spacing by station (ft from the west gable edge)
1-2
72
24 in from 12 to 154
3-4
29
24 in from 12 to 20; 48 in span, 20 to 24; 72 in from 24 to 138; 48 in from 138 to 154
5-9
28
24 in from 12 to 20; 48 in span, 20 to 24; 72 in from 24 to 150; 48 in span, 150 to 154
10-11
29
24 in from 12 to 20; 48 in from 20 to 40; 72 in from 40 to 154
Array C: 800 clamps and 800 L-feet. Black dot = one SL-2 clamp with one
LF-2 L-foot. Blue line = rail.
Count seams from the gable edge and check against the station before
setting clamps. Rows are numbered from the eave.
Tighten set screws to 150 in-lb.
REGION
24 in
Zone 2, edge
48 in
Zone 1, edge
72 in
Zone 1, interior
72 in
Zone 1′, edge
72 in
Zone 1′, interior
N

--- page 13 of 13 ---
P-5   CLAMP LAYOUT, ARRAY D
Quad Avenue Distribution Center, Building 2, 6431 Quad Avenue, Baltimore, MD 21205
Job 26-S-0318   |   Layout from S-101 Rev B   |   Sheet P-5
154
77
152
76
150
75
148
74
146
73
144
72
142
71
140
70
138
69
136
68
134
67
132
66
130
65
128
64
126
63
124
62
122
61
120
60
118
59
116
58
114
57
112
56
110
55
108
54
106
53
104
52
102
51
100
50
98
49
96
48
94
47
92
46
90
45
88
44
86
43
84
42
82
41
80
40
78
39
76
38
74
37
72
36
70
35
68
34
66
33
64
32
62
31
60
30
58
29
56
28
54
27
52
26
50
25
48
24
46
23
44
22
42
21
40
20
38
19
36
18
34
17
32
16
30
15
28
14
26
13
24
12
22
11
20
10
18
9
16
8
14
7
12
6
STATION: feet from the EAST gable edge
SEAM NUMBER: counted from the EAST gable edge (edge = 0), seams at 24 in.
Toward NORTH EAVE
Toward RIDGE
R1
R1
R2
R2
R3
R3
R4
R4
R5
R5
R6
R6
R7
R7
R8
R8
R9
R9
R10
R10
R11
R11
EF-1
EF-2
Rows
Clamps per rail
Clamp spacing by station (ft from the east gable edge)
1-2
72
24 in from 12 to 154
3-4
29
24 in from 12 to 20; 48 in span, 20 to 24; 72 in from 24 to 138; 48 in from 138 to 154
5-9
28
24 in from 12 to 20; 48 in span, 20 to 24; 72 in from 24 to 150; 48 in span, 150 to 154
10-11, east of fans
16
24 in from 12 to 20; 48 in from 20 to 40; 72 in from 40 to 70; 48 in span, 70 to 74
10-11, west of fans
12
24 in span, 92 to 94; 72 in from 94 to 154
Array D: 796 clamps and 796 L-feet. Black dot = one SL-2 clamp with one
LF-2 L-foot. Blue line = rail.
Count seams from the gable edge and check against the station before
setting clamps. Rows are numbered from the eave.
Tighten set screws to 150 in-lb.
REGION
24 in
Zone 2, edge
48 in
Zone 1, edge
72 in
Zone 1, interior
72 in
Zone 1′, edge
72 in
Zone 1′, interior
N
```

## 26-S-0318\_Attachment\_Calculation\_Workbook.xlsx

[Open the file](output/26-S-0318_Attachment_Calculation_Workbook.xlsx) · Excel workbook, 342 KB

**Sheet: Summary**

| Clamp attachment calculations and clamp count |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-S-0318, Quad Avenue Distribution Center, Building 2. Work order ENG-26-0847. Companion to the calculation package PDF. |   |   |   |   |   |   |
| Adopted clamp spacing |   |   |   |   |   |   |
| Region | 2E | 1E | 1I | 1'E | 1'I |   |
| Description | Zone 2, edge | Zone 1, edge | Zone 1, interior | Zone 1', edge | Zone 1', interior |   |
| Clamp spacing (in) | 24 | 48 | 72 | 72 | 72 |   |
| Largest D/C | 0.9228 | 0.9234 | 0.9487 | 0.9487 | 0.9487 |   |
| Governing check | Module, uplift | Roof clip, uplift | Rail deflection | Rail deflection | Rail deflection |   |
| Installed count (no spares) |   |   |   |   |   |   |
|   | Array A | Array B | Array C | Array D | Total | July estimate |
| SL-2 seam clamps | 800 | 800 | 800 | 796 | 3196 | 6304 |
| LF-2 L-feet | 800 | 800 | 800 | 796 | 3196 | 6304 |
| Change from the July estimate |   |   |   |   |   |   |
|   | Clamps | L-feet | Material (\$) | Labor (h) | Labor (\$) | Total (\$) |
| This design less July | -3108 | -3108 | -34032.6 | -170.94 | -14017.1 | -48049.7 |
| Sheets |   |   |   |   |   |   |
| Inputs | All project data, with source |   |   |   |   |   |
| Loads | Wind velocity pressure, dead load, snow load |   |   |   |   |   |
| Checks | All ES-07 section 5 checks for each region at 24, 48 and 72 in |   |   |   |   |   |
| Results | Widest passing spacing and D/C ratios; override row for testing a tighter spacing |   |   |   |   |   |
| Modules | Roof zone and region for each of the 1,664 modules |   |   |   |   |   |
| Clamp\_layout | Clamp stations along each type of rail, with overhang check |   |   |   |   |   |
| Clamp\_count | Clamps and L-feet by array |   |   |   |   |   |
| Estimate\_change | Quantity, material and labor change from the July estimate |   |   |   |   |   |
| Side\_checks | Two sensitivity checks for the reviewing engineer |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Every project value used in the workbook. Shaded cells with blue text are typed inputs; everything else in the workbook is a formula. |   |   |   |   |
| 1. Building and site |   |   |   |   |
| Item | Value | Unit | Name in formulas | Source |
| Roof length, E-W along ridge | 320 | ft | bldg\_L | Design criteria, section 1 |
| Roof width, N-S | 200 | ft | bldg\_W | Design criteria, section 1 |
| Eave height h | 30 | ft | h\_eave | Design criteria, section 1 |
| Roof slope, rise per 12 | 0.25 | in/ft | slope12 | Design criteria, section 1 |
| Roof angle | 1.1935 | deg | theta\_deg | ES-07 applies at 7 degrees or less |
| Seam spacing | 24 | in | seam\_in | Design criteria, section 1; S-101 note 2 |
| Purlin spacing | 5 | ft | purlin\_ft | Design criteria, section 1 |
| Basic wind speed V | 115 | mph | V\_mph | Design criteria, section 2 (Risk Category II) |
| Velocity pressure coefficient Kz at 30 ft, Exposure C | 0.98 |   | Kz | ASCE 7-16 Table 26.10-1 |
| Topographic factor Kzt | 1 |   | Kzt | Design criteria, section 2 |
| Directionality factor Kd | 0.85 |   | Kd | Design criteria, section 2 |
| Ground elevation factor Ke | 1 |   | Ke | Design criteria, section 2 |
| Ground snow load pg | 25 | psf | pg | Design criteria, section 2 |
| Snow exposure factor Ce | 0.9 |   | Ce | Design criteria, section 2 |
| Thermal factor Ct | 1.2 |   | Ct | Design criteria, section 2 |
| Snow importance factor Is | 1 |   | Is\_ | Design criteria, section 2 |
| Minimum wind pressure, strength level | 16 | psf | p\_min | ES-07 section 2 |
| 2. Array geometry |   |   |   |   |
| Item | Value | Unit | Name in formulas | Source |
| Module length, up-slope (Lp) | 89.69 | in | mod\_L | Halvorsen datasheet |
| Module width, along rail | 44.65 | in | mod\_W | Halvorsen datasheet |
| Gap between modules, both ways | 0.5 | in | gap\_in | S-101 note 3 |
| Module weight | 69.4 | lb | mod\_wt | Halvorsen datasheet |
| Row pitch | 7.5158 | ft | row\_p | Module length + gap |
| Column pitch | 3.7625 | ft | col\_p | Module width + gap |
| Module area | 27.8101 | sf | mod\_A | Effective wind area for the module check |
| Rail tributary width | 3.7579 | ft | trib\_w | ES-07 section 5: half the row pitch |
| Array edge strip, 1.5 Lp | 11.2112 | ft | edge\_w | ES-07 section 2 |
| Array setback from gable edge | 11.5 | ft | set\_x | S-101, 11'-6" |
| Array setback from eave | 8 | ft | set\_y | S-101, 8'-0" |
| Rows per array | 11 |   | n\_rows | S-101 |
| Columns per array | 38 |   | n\_cols | S-101 |
| Rail extension past last module | 1.5 | in | rail\_ext | S-101 note 5 |
| Clear gap that makes an array edge | 4 | ft | gap\_edge | ES-07 section 2 |
| Opening in Array D: first column | 18 |   | op\_c1 | S-101 note 6 |
| Opening in Array D: last column | 21 |   | op\_c2 | S-101 note 6 |
| Opening in Array D: first row | 10 |   | op\_r1 | S-101 note 6 (runs to row 11, the ridge side) |
| 3. Components and allowables (ASD) |   |   |   |   |
| Item | Value | Unit | Name in formulas | Source |
| SL-2 clamp, uplift | 490 | lb | cl\_up | Corvane ED-0412 Rev F: 3 in trapezoidal seam, steel, 24 ga |
| SL-2 clamp, downward | 690 | lb | cl\_dn | Corvane ED-0412 Rev F, same row |
| SL-2 clamp, along seam | 320 | lb | cl\_al | Corvane ED-0412 Rev F, same row |
| LF-2 L-foot, uplift | 1120 | lb | lf\_up | Corvane ED-0412 Rev F |
| LF-2 L-foot, downward | 1450 | lb | lf\_dn | Corvane ED-0412 Rev F |
| LF-2 L-foot, along seam | 610 | lb | lf\_al | Corvane ED-0412 Rev F |
| HC-3 roof clip, 14 ga purlin, 2 screws, uplift | 550 | lb | clip\_up | Tarrant manual section 4, clip table |
| TS-324 panel, 24 ga, 5'-0" span, downward | 88 | psf | pan\_tab | Tarrant manual section 4, downward load table |
| TS-324 panel self-weight, 24 ga | 1.28 | psf | pan\_wt | Tarrant manual section 4. The table does not deduct it |
| Panel allowable left for PV load | 86.72 | psf | pan\_dn | Table value less self-weight |
| CM-300 rail weight | 1.05 | lb/ft | rail\_wt | Corvane ED-0412 Rev F |
| CM-300 rail Ix | 0.72 | in^4 | rail\_I | Corvane ED-0412 Rev F |
| CM-300 rail Sx, minimum | 0.46 | in^3 | rail\_S | Corvane ED-0412 Rev F |
| CM-300 modulus E | 10100 | ksi | rail\_E | Corvane ED-0412 Rev F |
| CM-300 allowable bending stress | 19.5 | ksi | rail\_Fb | Corvane ED-0412 Rev F |
| CM-300 maximum span | 72 | in | rail\_max | Corvane ED-0412 Rev F, two rails per module |
| Rail deflection limit, span divided by | 180 |   | defl\_n | ES-07 section 5 |

… (17 more rows in the original file)

**Sheet: Loads**

| Load derivation |   |   |   |
|---|---|---|---|
| Loads common to every region. Wind pressure by region and clamp spacing is on the Checks sheet. |   |   |   |
| 1. Wind |   |   |   |
| Item | Value | Unit | How it is calculated |
| Velocity pressure qh | 28.202 | psf | 0.00256 Kz Kzt Kd Ke V^2, ASCE 7-16 Eq. 26.10-1, at eave height |
| Zone 3 width 0.2h | 6 | ft | ES-07 section 2 |
| Zone 2 width and zone 3 leg 0.6h | 18 | ft | ES-07 section 2 |
| Zone 1 outer limit to zone 1' 1.2h | 36 | ft | ES-07 section 2 |
| 2. Dead load of the array |   |   |   |
| Item | Value | Unit | How it is calculated |
| Module | 2.4542 | psf | Module weight / (row pitch x column pitch), so it matches the tributary areas |
| Two rails per row | 0.2794 | psf | 2 x rail weight / row pitch |
| Clamps, hardware and wiring | 0.25 | psf | ES-07 section 4 |
| Dead load D | 2.9836 | psf | Sum |
| Within the 4.0 psf accepted by Dunmore? | Yes |   | Purlin and frame capacity is outside this package |
| 3. Snow load |   |   |   |
| Item | Value | Unit | How it is calculated |
| Balanced roof snow load pf | 18.9 | psf | 0.7 Ce Ct Is pg, ASCE 7-16 Eq. 7.3-1. Cs = 1.0 at this slope |
| Low-slope minimum pm | 20 | psf | ASCE 7-16 Section 7.3.4: 20 x Is when pg is more than 20 psf |
| Snow load S | 20 | psf | Larger of the two |
| Unbalanced snow needed? | No |   | ASCE 7-16 Section 7.6.1: not required on a gable flatter than 1/2 on 12. No parapet or higher roof, so no drift |
| 4. Array edges (clear gap of more than 4 ft, or facing a roof edge) |   |   |   |
| Item | Value | Unit | How it is calculated |
| Aisle between arrays, E-W | 11.1333 | ft | Both sides of the aisle are array edges if more than 4 ft |
| Gap across the ridge | 18.735 | ft | Both ridge-side rows are array edges if more than 4 ft |
| Opening at EF-1 / EF-2, narrowest way | 15.0917 | ft | Sides of the opening are array edges if more than 4 ft. Also open to the ridge |
| All three are array edges? | Yes |   | The Modules sheet measures from every array side and from the opening |

**Sheet: Checks**

| Region checks at every candidate clamp spacing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each column is one region at one clamp spacing (one, two and three seams). Read down the column to follow the calculation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Region | zone + E (edge) or I (interior) |   | 2E | 2E | 2E | 1E | 1E | 1E | 1I | 1I | 1I | 1'E | 1'E | 1'E | 1'I |
| Roof zone |   |   | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1' | 1' | 1' | 1' |
| Edge or interior |   |   | Edge | Edge | Edge | Edge | Edge | Edge | Interior | Interior | Interior | Edge | Edge | Edge | Interior |
| Array edge factor, uplift | edge 1.5, interior 1.0 |   | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1 | 1 | 1 | 1.5 | 1.5 | 1.5 | 1 |
| Clamp spacing s | 1, 2 or 3 seams | in | 24 | 48 | 72 | 24 | 48 | 72 | 24 | 48 | 72 | 24 | 48 | 72 | 24 |
| A. Uplift on the clamp and rail |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Effective wind area A | s x rail tributary width | sf | 7.5158 | 15.0317 | 22.5475 | 7.5158 | 15.0317 | 22.5475 | 7.5158 | 15.0317 | 22.5475 | 7.5158 | 15.0317 | 22.5475 | 7.5158 |
| GCp | log interpolation |   | -2.3 | -2.2062 | -2.113 | -1.7 | -1.6271 | -1.5545 | -1.7 | -1.6271 | -1.5545 | -0.9 | -0.9 | -0.9 | -0.9 |
| Equalization factor | log interpolation |   | 0.8 | 0.7292 | 0.6588 | 0.8 | 0.7292 | 0.6588 | 0.8 | 0.7292 | 0.6588 | 0.8 | 0.7292 | 0.6588 | 0.8 |
| Wind uplift p, strength | max(qh GCp gE ga, 16) | psf | 77.8377 | 68.0563 | 58.8829 | 57.5322 | 50.1907 | 43.3207 | 38.3548 | 33.4605 | 28.8805 | 30.4582 | 27.7626 | 25.0808 | 20.3055 |
| Net uplift, ASD | 0.6W - 0.6D | psf | 44.9124 | 39.0436 | 33.5396 | 32.7292 | 28.3243 | 24.2023 | 21.2227 | 18.2861 | 15.5381 | 16.4848 | 14.8674 | 13.2584 | 10.3931 |
| B. Downward load on the clamp and rail |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| GCp, downward | log interpolation |   | 0.3 | 0.2823 | 0.2647 | 0.3 | 0.2823 | 0.2647 | 0.3 | 0.2823 | 0.2647 | 0.3 | 0.2823 | 0.2647 | 0.3 |
| Wind downward p, strength | max(qh GCp ga, 16) | psf | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 |
| D + S |   | psf | 22.9836 | 22.9836 | 22.9836 | 22.9836 | 22.9836 | 22.9836 | 22.9836 | 22.9836 | 22.9836 | 22.9836 | 22.9836 | 22.9836 | 22.9836 |
| D + 0.6W |   | psf | 12.5836 | 12.5836 | 12.5836 | 12.5836 | 12.5836 | 12.5836 | 12.5836 | 12.5836 | 12.5836 | 12.5836 | 12.5836 | 12.5836 | 12.5836 |
| D + 0.75(0.6W) + 0.75S |   | psf | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 |
| Downward load, ASD | largest of the three | psf | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 |
| C. Clamp on seam |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Uplift per clamp | net uplift x A | lb | 337.554 | 586.891 | 756.234 | 245.987 | 425.761 | 545.701 | 159.506 | 274.871 | 350.346 | 123.897 | 223.482 | 298.943 | 78.1131 |
| D/C clamp uplift | / 490 lb |   | 0.6889 | 1.1977 | 1.5433 | 0.502 | 0.8689 | 1.1137 | 0.3255 | 0.561 | 0.715 | 0.2529 | 0.4561 | 0.6101 | 0.1594 |
| Downward per clamp | downward x A | lb | 189.276 | 378.551 | 567.827 | 189.276 | 378.551 | 567.827 | 189.276 | 378.551 | 567.827 | 189.276 | 378.551 | 567.827 | 189.276 |
| D/C clamp downward | / 690 lb |   | 0.2743 | 0.5486 | 0.8229 | 0.2743 | 0.5486 | 0.8229 | 0.2743 | 0.5486 | 0.8229 | 0.2743 | 0.5486 | 0.8229 | 0.2743 |
| D. Roof panel clip, uplift |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Effective wind area A | s x purlin spacing | sf | 10 | 20 | 30 | 10 | 20 | 30 | 10 | 20 | 30 | 10 | 20 | 30 | 10 |
| GCp | log interpolation |   | -2.3 | -2.1405 | -2.0473 | -1.7 | -1.576 | -1.5034 | -1.7 | -1.576 | -1.5034 | -0.9 | -0.9 | -0.9 | -0.9 |
| Equalization factor | log interpolation |   | 0.8 | 0.6796 | 0.6092 | 0.8 | 0.6796 | 0.6092 | 0.8 | 0.6796 | 0.6092 | 0.8 | 0.6796 | 0.6092 | 0.8 |
| Wind uplift p, strength | max(qh GCp gE ga, 16) | psf | 77.8377 | 61.5375 | 52.7556 | 57.5322 | 45.3071 | 38.7416 | 38.3548 | 30.2047 | 25.8277 | 30.4582 | 25.8738 | 23.1921 | 20.3055 |
| Net uplift, ASD | 0.6W - 0.6D | psf | 44.9124 | 35.1323 | 29.8632 | 32.7292 | 25.3941 | 21.4548 | 21.2227 | 16.3327 | 13.7065 | 16.4848 | 13.7341 | 12.1251 | 10.3931 |
| Uplift per clip | net uplift x A | lb | 449.124 | 702.647 | 895.897 | 327.291 | 507.882 | 643.644 | 212.227 | 326.654 | 411.194 | 164.848 | 274.683 | 363.753 | 103.931 |
| D/C roof clip | / 550 lb |   | 0.8166 | 1.2775 | 1.6289 | 0.5951 | 0.9234 | 1.1703 | 0.3859 | 0.5939 | 0.7476 | 0.2997 | 0.4994 | 0.6614 | 0.189 |
| E. Roof panel between purlins, downward |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load on loaded seam | downward x s / seam spacing | psf | 25.1836 | 50.3672 | 75.5508 | 25.1836 | 50.3672 | 75.5508 | 25.1836 | 50.3672 | 75.5508 | 25.1836 | 50.3672 | 75.5508 | 25.1836 |
| D/C roof panel | / (88 - 1.28) psf |   | 0.2904 | 0.5808 | 0.8712 | 0.2904 | 0.5808 | 0.8712 | 0.2904 | 0.5808 | 0.8712 | 0.2904 | 0.5808 | 0.8712 | 0.2904 |
| F. Rail, simple span between clamps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line load w | max(uplift, downward) x trib / 12 | lb/in | 14.0648 | 12.2269 | 10.5032 | 10.2495 | 8.87 | 7.8865 | 7.8865 | 7.8865 | 7.8865 | 7.8865 | 7.8865 | 7.8865 | 7.8865 |
| Moment | w s^2 / 8 | in-lb | 1012.66 | 3521.34 | 6806.11 | 737.961 | 2554.57 | 5110.44 | 567.827 | 2271.31 | 5110.44 | 567.827 | 2271.31 | 5110.44 | 567.827 |
| Bending stress | M / Sx / 1000 | ksi | 2.2014 | 7.6551 | 14.7959 | 1.6043 | 5.5534 | 11.1097 | 1.2344 | 4.9376 | 11.1097 | 1.2344 | 4.9376 | 11.1097 | 1.2344 |
| D/C rail bending | / 19.5 ksi |   | 0.1129 | 0.3926 | 0.7588 | 0.0823 | 0.2848 | 0.5697 | 0.0633 | 0.2532 | 0.5697 | 0.0633 | 0.2532 | 0.5697 | 0.0633 |
| Deflection | 5 w s^4 / (384 E I) | in | 0.0084 | 0.1162 | 0.5054 | 0.0061 | 0.0843 | 0.3795 | 0.0047 | 0.075 | 0.3795 | 0.0047 | 0.075 | 0.3795 | 0.0047 |
| Limit | s / 180 | in | 0.1333 | 0.2667 | 0.4 | 0.1333 | 0.2667 | 0.4 | 0.1333 | 0.2667 | 0.4 | 0.1333 | 0.2667 | 0.4 | 0.1333 |
| D/C rail deflection |   |   | 0.0627 | 0.4358 | 1.2635 | 0.0457 | 0.3162 | 0.9487 | 0.0351 | 0.2811 | 0.9487 | 0.0351 | 0.2811 | 0.9487 | 0.0351 |
| G. Module (A = one module; does not change with clamp spacing) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| GCp | at module area |   | -2.0647 | -2.0647 | -2.0647 | -1.517 | -1.517 | -1.517 | -1.517 | -1.517 | -1.517 | -0.9 | -0.9 | -0.9 | -0.9 |
| Equalization factor | at module area |   | 0.6223 | 0.6223 | 0.6223 | 0.6223 | 0.6223 | 0.6223 | 0.6223 | 0.6223 | 0.6223 | 0.6223 | 0.6223 | 0.6223 | 0.6223 |
| Wind uplift p, strength | max(qh GCp gE ga, 16) | psf | 54.3551 | 54.3551 | 54.3551 | 39.9361 | 39.9361 | 39.9361 | 26.624 | 26.624 | 26.624 | 23.6934 | 23.6934 | 23.6934 | 16 |
| Net uplift, ASD | 0.6W - 0.6D | psf | 30.8229 | 30.8229 | 30.8229 | 22.1715 | 22.1715 | 22.1715 | 14.1843 | 14.1843 | 14.1843 | 12.4259 | 12.4259 | 12.4259 | 7.8098 |
| D/C module, back | / 33.4 psf |   | 0.9228 | 0.9228 | 0.9228 | 0.6638 | 0.6638 | 0.6638 | 0.4247 | 0.4247 | 0.4247 | 0.372 | 0.372 | 0.372 | 0.2338 |
| GCp, downward | at module area |   | 0.2556 | 0.2556 | 0.2556 | 0.2556 | 0.2556 | 0.2556 | 0.2556 | 0.2556 | 0.2556 | 0.2556 | 0.2556 | 0.2556 | 0.2556 |
| Wind downward p, strength | max(qh GCp ga, 16) | psf | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 |
| Downward load, ASD | largest combination | psf | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 | 25.1836 |
| D/C module, front | / 75.2 psf |   | 0.3349 | 0.3349 | 0.3349 | 0.3349 | 0.3349 | 0.3349 | 0.3349 | 0.3349 | 0.3349 | 0.3349 | 0.3349 | 0.3349 | 0.3349 |
| H. Sliding along the seam |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Down-slope load per clamp | downward per clamp x sin(angle) | lb | 3.9424 | 7.8848 | 11.8272 | 3.9424 | 7.8848 | 11.8272 | 3.9424 | 7.8848 | 11.8272 | 3.9424 | 7.8848 | 11.8272 | 3.9424 |
| D/C sliding | / 320 lb |   | 0.0123 | 0.0246 | 0.037 | 0.0123 | 0.0246 | 0.037 | 0.0123 | 0.0246 | 0.037 | 0.0123 | 0.0246 | 0.037 | 0.0123 |
| I. L-foot (same loads as the clamp) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D/C L-foot | largest of uplift, downward, along seam |   | 0.3014 | 0.524 | 0.6752 | 0.2196 | 0.3801 | 0.4872 | 0.1424 | 0.2611 | 0.3916 | 0.1305 | 0.2611 | 0.3916 | 0.1305 |

… (4 more rows and more columns in the original file)

**Sheet: Results**

| Adopted clamp spacing by region |   |   |   |   |   |
|---|---|---|---|---|---|
| Widest spacing that passes every check. To test a tighter spacing, type 24, 48 or 72 in the override row; the layout and count follow. |   |   |   |   |   |
| Region | 2E | 1E | 1I | 1'E | 1'I |
| Description | Zone 2, edge | Zone 1, edge | Zone 1, interior | Zone 1', edge | Zone 1', interior |
| Modules in region | 376 | 92 | 336 | 320 | 540 |
| Widest passing spacing (in) | 24 | 48 | 72 | 72 | 72 |
| Override (in), blank = none |   |   |   |   |   |
| ADOPTED CLAMP SPACING (in) | 24 | 48 | 72 | 72 | 72 |
| Adopted spacing (seams) | 1 | 2 | 3 | 3 | 3 |
| Demand / capacity at adopted spacing |   |   |   |   |   |
| D/C clamp, uplift | 0.6889 | 0.8689 | 0.715 | 0.6101 | 0.3793 |
| D/C clamp, downward | 0.2743 | 0.5486 | 0.8229 | 0.8229 | 0.8229 |
| D/C roof clip, uplift | 0.8166 | 0.9234 | 0.7476 | 0.6614 | 0.426 |
| D/C roof panel, downward | 0.2904 | 0.5808 | 0.8712 | 0.8712 | 0.8712 |
| D/C rail bending | 0.1129 | 0.2848 | 0.5697 | 0.5697 | 0.5697 |
| D/C rail deflection | 0.0627 | 0.3162 | 0.9487 | 0.9487 | 0.9487 |
| D/C module, uplift | 0.9228 | 0.6638 | 0.4247 | 0.372 | 0.2338 |
| D/C module, downward | 0.3349 | 0.3349 | 0.3349 | 0.3349 | 0.3349 |
| D/C sliding | 0.0123 | 0.0246 | 0.037 | 0.037 | 0.037 |
| D/C L-foot | 0.3014 | 0.3801 | 0.3916 | 0.3916 | 0.3916 |
| Largest D/C | 0.9228 | 0.9234 | 0.9487 | 0.9487 | 0.9487 |
| Governing check | Module, uplift | Roof clip, uplift | Rail deflection | Rail deflection | Rail deflection |
| Result | PASS | PASS | PASS | PASS | PASS |
| Why not wider |   |   |   |   |   |
| Next wider spacing (in) | 48 | 72 | none: rail max | none: rail max | none: rail max |
| Largest D/C at that spacing | 1.2775 | 1.1703 | - | - | - |
| Governing check there | Roof clip, uplift | Roof clip, uplift | - | - | - |
| No module touches zone 3 (6 ft wide; the arrays start 8 ft and 11.5 ft from the edges), and every zone 2 module is an edge module. Those regions do not occur. |   |   |   |   |   |
| Check: none found on the Modules sheet. OK |   |   |   |   |   |

**Sheet: Modules**

| Module-by-module zone and region |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Coordinates in feet along the roof, from the southwest corner, to match the S-101 DXF. One line per module (1,664). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Array | Row | Col | x west | x east | y south | y north | To nearest gable edge | To nearest eave | Roof zone | To array side | To D opening | Edge? | Region | Col from gable | Spacing (in) |
| A | 1 | 1 | 11.5 | 15.2208 | 8 | 15.4742 | 11.5 | 8 | 2 | 0 |   | E | 2E | 1 | 24 |
| A | 1 | 2 | 15.2625 | 18.9833 | 8 | 15.4742 | 15.2625 | 8 | 2 | 0 |   | E | 2E | 2 | 24 |
| A | 1 | 3 | 19.025 | 22.7458 | 8 | 15.4742 | 19.025 | 8 | 2 | 0 |   | E | 2E | 3 | 24 |
| A | 1 | 4 | 22.7875 | 26.5083 | 8 | 15.4742 | 22.7875 | 8 | 2 | 0 |   | E | 2E | 4 | 24 |
| A | 1 | 5 | 26.55 | 30.2708 | 8 | 15.4742 | 26.55 | 8 | 2 | 0 |   | E | 2E | 5 | 24 |
| A | 1 | 6 | 30.3125 | 34.0333 | 8 | 15.4742 | 30.3125 | 8 | 2 | 0 |   | E | 2E | 6 | 24 |
| A | 1 | 7 | 34.075 | 37.7958 | 8 | 15.4742 | 34.075 | 8 | 2 | 0 |   | E | 2E | 7 | 24 |
| A | 1 | 8 | 37.8375 | 41.5583 | 8 | 15.4742 | 37.8375 | 8 | 2 | 0 |   | E | 2E | 8 | 24 |
| A | 1 | 9 | 41.6 | 45.3208 | 8 | 15.4742 | 41.6 | 8 | 2 | 0 |   | E | 2E | 9 | 24 |
| A | 1 | 10 | 45.3625 | 49.0833 | 8 | 15.4742 | 45.3625 | 8 | 2 | 0 |   | E | 2E | 10 | 24 |
| A | 1 | 11 | 49.125 | 52.8458 | 8 | 15.4742 | 49.125 | 8 | 2 | 0 |   | E | 2E | 11 | 24 |
| A | 1 | 12 | 52.8875 | 56.6083 | 8 | 15.4742 | 52.8875 | 8 | 2 | 0 |   | E | 2E | 12 | 24 |
| A | 1 | 13 | 56.65 | 60.3708 | 8 | 15.4742 | 56.65 | 8 | 2 | 0 |   | E | 2E | 13 | 24 |
| A | 1 | 14 | 60.4125 | 64.1333 | 8 | 15.4742 | 60.4125 | 8 | 2 | 0 |   | E | 2E | 14 | 24 |
| A | 1 | 15 | 64.175 | 67.8958 | 8 | 15.4742 | 64.175 | 8 | 2 | 0 |   | E | 2E | 15 | 24 |
| A | 1 | 16 | 67.9375 | 71.6583 | 8 | 15.4742 | 67.9375 | 8 | 2 | 0 |   | E | 2E | 16 | 24 |
| A | 1 | 17 | 71.7 | 75.4208 | 8 | 15.4742 | 71.7 | 8 | 2 | 0 |   | E | 2E | 17 | 24 |
| A | 1 | 18 | 75.4625 | 79.1833 | 8 | 15.4742 | 75.4625 | 8 | 2 | 0 |   | E | 2E | 18 | 24 |
| A | 1 | 19 | 79.225 | 82.9458 | 8 | 15.4742 | 79.225 | 8 | 2 | 0 |   | E | 2E | 19 | 24 |
| A | 1 | 20 | 82.9875 | 86.7083 | 8 | 15.4742 | 82.9875 | 8 | 2 | 0 |   | E | 2E | 20 | 24 |
| A | 1 | 21 | 86.75 | 90.4708 | 8 | 15.4742 | 86.75 | 8 | 2 | 0 |   | E | 2E | 21 | 24 |
| A | 1 | 22 | 90.5125 | 94.2333 | 8 | 15.4742 | 90.5125 | 8 | 2 | 0 |   | E | 2E | 22 | 24 |
| A | 1 | 23 | 94.275 | 97.9958 | 8 | 15.4742 | 94.275 | 8 | 2 | 0 |   | E | 2E | 23 | 24 |
| A | 1 | 24 | 98.0375 | 101.758 | 8 | 15.4742 | 98.0375 | 8 | 2 | 0 |   | E | 2E | 24 | 24 |
| A | 1 | 25 | 101.8 | 105.521 | 8 | 15.4742 | 101.8 | 8 | 2 | 0 |   | E | 2E | 25 | 24 |
| A | 1 | 26 | 105.562 | 109.283 | 8 | 15.4742 | 105.562 | 8 | 2 | 0 |   | E | 2E | 26 | 24 |
| A | 1 | 27 | 109.325 | 113.046 | 8 | 15.4742 | 109.325 | 8 | 2 | 0 |   | E | 2E | 27 | 24 |
| A | 1 | 28 | 113.088 | 116.808 | 8 | 15.4742 | 113.088 | 8 | 2 | 0 |   | E | 2E | 28 | 24 |
| A | 1 | 29 | 116.85 | 120.571 | 8 | 15.4742 | 116.85 | 8 | 2 | 0 |   | E | 2E | 29 | 24 |
| A | 1 | 30 | 120.612 | 124.333 | 8 | 15.4742 | 120.612 | 8 | 2 | 0 |   | E | 2E | 30 | 24 |
| A | 1 | 31 | 124.375 | 128.096 | 8 | 15.4742 | 124.375 | 8 | 2 | 0 |   | E | 2E | 31 | 24 |
| A | 1 | 32 | 128.137 | 131.858 | 8 | 15.4742 | 128.137 | 8 | 2 | 0 |   | E | 2E | 32 | 24 |
| A | 1 | 33 | 131.9 | 135.621 | 8 | 15.4742 | 131.9 | 8 | 2 | 0 |   | E | 2E | 33 | 24 |
| A | 1 | 34 | 135.662 | 139.383 | 8 | 15.4742 | 135.662 | 8 | 2 | 0 |   | E | 2E | 34 | 24 |
| A | 1 | 35 | 139.425 | 143.146 | 8 | 15.4742 | 139.425 | 8 | 2 | 0 |   | E | 2E | 35 | 24 |
| A | 1 | 36 | 143.188 | 146.908 | 8 | 15.4742 | 143.188 | 8 | 2 | 0 |   | E | 2E | 36 | 24 |
| A | 1 | 37 | 146.95 | 150.671 | 8 | 15.4742 | 146.95 | 8 | 2 | 0 |   | E | 2E | 37 | 24 |
| A | 1 | 38 | 150.713 | 154.433 | 8 | 15.4742 | 150.713 | 8 | 2 | 0 |   | E | 2E | 38 | 24 |
| A | 2 | 1 | 11.5 | 15.2208 | 15.5158 | 22.99 | 11.5 | 15.5158 | 2 | 0 |   | E | 2E | 1 | 24 |
| A | 2 | 2 | 15.2625 | 18.9833 | 15.5158 | 22.99 | 15.2625 | 15.5158 | 2 | 3.7625 |   | E | 2E | 2 | 24 |
| A | 2 | 3 | 19.025 | 22.7458 | 15.5158 | 22.99 | 19.025 | 15.5158 | 2 | 7.5158 |   | E | 2E | 3 | 24 |
| A | 2 | 4 | 22.7875 | 26.5083 | 15.5158 | 22.99 | 22.7875 | 15.5158 | 2 | 7.5158 |   | E | 2E | 4 | 24 |
| A | 2 | 5 | 26.55 | 30.2708 | 15.5158 | 22.99 | 26.55 | 15.5158 | 2 | 7.5158 |   | E | 2E | 5 | 24 |
| A | 2 | 6 | 30.3125 | 34.0333 | 15.5158 | 22.99 | 30.3125 | 15.5158 | 2 | 7.5158 |   | E | 2E | 6 | 24 |
| A | 2 | 7 | 34.075 | 37.7958 | 15.5158 | 22.99 | 34.075 | 15.5158 | 2 | 7.5158 |   | E | 2E | 7 | 24 |
| A | 2 | 8 | 37.8375 | 41.5583 | 15.5158 | 22.99 | 37.8375 | 15.5158 | 2 | 7.5158 |   | E | 2E | 8 | 24 |
| A | 2 | 9 | 41.6 | 45.3208 | 15.5158 | 22.99 | 41.6 | 15.5158 | 2 | 7.5158 |   | E | 2E | 9 | 24 |
| A | 2 | 10 | 45.3625 | 49.0833 | 15.5158 | 22.99 | 45.3625 | 15.5158 | 2 | 7.5158 |   | E | 2E | 10 | 24 |
| A | 2 | 11 | 49.125 | 52.8458 | 15.5158 | 22.99 | 49.125 | 15.5158 | 2 | 7.5158 |   | E | 2E | 11 | 24 |
| A | 2 | 12 | 52.8875 | 56.6083 | 15.5158 | 22.99 | 52.8875 | 15.5158 | 2 | 7.5158 |   | E | 2E | 12 | 24 |
| A | 2 | 13 | 56.65 | 60.3708 | 15.5158 | 22.99 | 56.65 | 15.5158 | 2 | 7.5158 |   | E | 2E | 13 | 24 |
| A | 2 | 14 | 60.4125 | 64.1333 | 15.5158 | 22.99 | 60.4125 | 15.5158 | 2 | 7.5158 |   | E | 2E | 14 | 24 |
| A | 2 | 15 | 64.175 | 67.8958 | 15.5158 | 22.99 | 64.175 | 15.5158 | 2 | 7.5158 |   | E | 2E | 15 | 24 |
| A | 2 | 16 | 67.9375 | 71.6583 | 15.5158 | 22.99 | 67.9375 | 15.5158 | 2 | 7.5158 |   | E | 2E | 16 | 24 |
| A | 2 | 17 | 71.7 | 75.4208 | 15.5158 | 22.99 | 71.7 | 15.5158 | 2 | 7.5158 |   | E | 2E | 17 | 24 |
| A | 2 | 18 | 75.4625 | 79.1833 | 15.5158 | 22.99 | 75.4625 | 15.5158 | 2 | 7.5158 |   | E | 2E | 18 | 24 |
| A | 2 | 19 | 79.225 | 82.9458 | 15.5158 | 22.99 | 79.225 | 15.5158 | 2 | 7.5158 |   | E | 2E | 19 | 24 |

… (1,607 more rows and more columns in the original file)

**Sheet: Clamp\_layout**

| Clamp stations for each rail type |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Feet from the nearest gable edge: west gable for Arrays A and C, east gable for Arrays B and D. Station / 2 = seam number, counting the gable edge as 0. |   |   |   |   |   |   |   |   |   |
| Rail type | T1 | T2 | T3 | T4 | T5 | T6 | T7 |   |   |
| Where | All arrays, rows 1-2 | All arrays, rows 3-4 | Rows 5-9 (D: 5-7) | Array D, rows 8-9 | A, B, C, rows 10-11 | D rows 10-11, west of fans | D rows 10-11, east of fans |   |   |
| Rail start (ft) | 11.375 | 11.375 | 11.375 | 11.375 | 11.375 | 90.3875 | 11.375 |   |   |
| Rail end (ft) | 154.558 | 154.558 | 154.558 | 154.558 | 154.558 | 154.558 | 75.5458 |   |   |
| First seam under rail (ft) | 12 | 12 | 12 | 12 | 12 | 92 | 12 |   |   |
| Last seam under rail (ft) | 154 | 154 | 154 | 154 | 154 | 154 | 74 |   |   |
| CLAMPS PER RAIL | 72 | 29 | 28 | 28 | 29 | 12 | 16 |   |   |
| July estimate, clamps per rail (every seam) | 72 | 72 | 72 | 72 | 72 | 32 | 32 |   |   |
| Overhang at gable-side end (in) | 7.5 | 7.5 | 7.5 | 7.5 | 7.5 | 19.35 | 7.5 |   |   |
| limit: 1/3 of spacing there (in) | 8 | 8 | 8 | 8 | 8 | 24 | 8 |   |   |
| Overhang at far end (in) | 6.7 | 6.7 | 6.7 | 6.7 | 6.7 | 6.7 | 18.55 |   |   |
| limit: 1/3 of spacing there (in) | 8 | 16 | 24 | 24 | 24 | 24 | 24 |   |   |
| Overhang check | OK | OK | OK | OK | OK | OK | OK |   |   |
| Last clamp reaches the last seam? | OK | OK | OK | OK | OK | OK | OK |   |   |
| Same spacing in every row of the type? | OK | OK | OK | OK | OK | OK | OK |   |   |
| How the stations are set: start at the gable-side end seam, then step to the farthest seam (up to 3) whose span touches no region with a smaller spacing. |   |   |   |   |   |   |   |   |   |
| ES-07 section 3: a span that touches two regions takes the smaller spacing. The last span is cut short where needed so the last clamp lands on the last seam under the rail. |   |   |   |   |   |   |   |   |   |
| T6 is stepped from the aisle end back toward the fans, so its clamps line up with the rows below. |   |   |   |   |   |   |   |   |   |
| Types T6 and T7 are the two rail runs either side of the EF-1 / EF-2 opening. |   |   |   |   |   |   |   |   |   |
| Clamp stations (ft from nearest gable edge) |   |   |   |   |   |   |   |   |   |
| Clamp no. | T1 | T2 | T3 | T4 | T5 | T6 | T7 |   |   |
| (T6 is listed from the aisle end) |   |   |   |   |   |   |   |   |   |
| 1 | 12 | 12 | 12 | 12 | 12 | 154 | 12 |   |   |
| 2 | 14 | 14 | 14 | 14 | 14 | 148 | 14 |   |   |
| 3 | 16 | 16 | 16 | 16 | 16 | 142 | 16 |   |   |
| 4 | 18 | 18 | 18 | 18 | 18 | 136 | 18 |   |   |
| 5 | 20 | 20 | 20 | 20 | 20 | 130 | 20 |   |   |
| 6 | 22 | 24 | 24 | 24 | 24 | 124 | 24 |   |   |
| 7 | 24 | 30 | 30 | 30 | 28 | 118 | 28 |   |   |
| 8 | 26 | 36 | 36 | 36 | 32 | 112 | 32 |   |   |
| 9 | 28 | 42 | 42 | 42 | 36 | 106 | 36 |   |   |
| 10 | 30 | 48 | 48 | 48 | 40 | 100 | 40 |   |   |
| 11 | 32 | 54 | 54 | 54 | 46 | 94 | 46 |   |   |
| 12 | 34 | 60 | 60 | 60 | 52 | 92 | 52 |   |   |
| 13 | 36 | 66 | 66 | 66 | 58 |   | 58 |   |   |
| 14 | 38 | 72 | 72 | 72 | 64 |   | 64 |   |   |
| 15 | 40 | 78 | 78 | 78 | 70 |   | 70 |   |   |
| 16 | 42 | 84 | 84 | 84 | 76 |   | 74 |   |   |
| 17 | 44 | 90 | 90 | 90 | 82 |   |   |   |   |
| 18 | 46 | 96 | 96 | 96 | 88 |   |   |   |   |
| 19 | 48 | 102 | 102 | 102 | 94 |   |   |   |   |
| 20 | 50 | 108 | 108 | 108 | 100 |   |   |   |   |
| 21 | 52 | 114 | 114 | 114 | 106 |   |   |   |   |
| 22 | 54 | 120 | 120 | 120 | 112 |   |   |   |   |
| 23 | 56 | 126 | 126 | 126 | 118 |   |   |   |   |
| 24 | 58 | 132 | 132 | 132 | 124 |   |   |   |   |
| 25 | 60 | 138 | 138 | 138 | 130 |   |   |   |   |
| 26 | 62 | 142 | 144 | 144 | 136 |   |   |   |   |
| 27 | 64 | 146 | 150 | 150 | 142 |   |   |   |   |
| 28 | 66 | 150 | 154 | 154 | 148 |   |   |   |   |
| 29 | 68 | 154 |   |   | 154 |   |   |   |   |
| 30 | 70 |   |   |   |   |   |   |   |   |
| 31 | 72 |   |   |   |   |   |   |   |   |
| 32 | 74 |   |   |   |   |   |   |   |   |
| 33 | 76 |   |   |   |   |   |   |   |   |
| 34 | 78 |   |   |   |   |   |   |   |   |
| 35 | 80 |   |   |   |   |   |   |   |   |
| 36 | 82 |   |   |   |   |   |   |   |   |

… (126 more rows in the original file)

**Sheet: Clamp\_count**

| Clamp and L-foot count by array |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Installed quantity, no spares. One LF-2 L-foot on each SL-2 clamp. |   |   |   |   |   |   |   |
| Array | Rows | Rail type | Rows in group | Rails (2 per row) | Clamps per rail | Clamps, this design | Clamps, July estimate |
| A | 1-2 | T1 | 2 | 4 | 72 | 288 | 288 |
| A | 3-4 | T2 | 2 | 4 | 29 | 116 | 288 |
| A | 5-9 | T3 | 5 | 10 | 28 | 280 | 720 |
| A | 10-11 | T5 | 2 | 4 | 29 | 116 | 288 |
| B | 1-2 | T1 | 2 | 4 | 72 | 288 | 288 |
| B | 3-4 | T2 | 2 | 4 | 29 | 116 | 288 |
| B | 5-9 | T3 | 5 | 10 | 28 | 280 | 720 |
| B | 10-11 | T5 | 2 | 4 | 29 | 116 | 288 |
| C | 1-2 | T1 | 2 | 4 | 72 | 288 | 288 |
| C | 3-4 | T2 | 2 | 4 | 29 | 116 | 288 |
| C | 5-9 | T3 | 5 | 10 | 28 | 280 | 720 |
| C | 10-11 | T5 | 2 | 4 | 29 | 116 | 288 |
| D | 1-2 | T1 | 2 | 4 | 72 | 288 | 288 |
| D | 3-4 | T2 | 2 | 4 | 29 | 116 | 288 |
| D | 5-7 | T3 | 3 | 6 | 28 | 168 | 432 |
| D | 8-9 | T4 | 2 | 4 | 28 | 112 | 288 |
| D | 10-11 west of fans | T6 | 2 | 4 | 12 | 48 | 128 |
| D | 10-11 east of fans | T7 | 2 | 4 | 16 | 64 | 128 |
| Array |   | Rails | SL-2 clamps | LF-2 L-feet | July clamps | Change | Change % |
| A | Array A | 22 | 800 | 800 | 1584 | -784 | -0.4949 |
| B | Array B | 22 | 800 | 800 | 1584 | -784 | -0.4949 |
| C | Array C | 22 | 800 | 800 | 1584 | -784 | -0.4949 |
| D | Array D | 26 | 796 | 796 | 1552 | -756 | -0.4871 |
|   | TOTAL | 92 | 3196 | 3196 | 6304 | -3108 | -0.493 |
| July column check: every-seam count from S-101 Rev B against the estimate quantity |   |   |   |   |   |   |   |
| Matches the estimate. OK |   |   |   |   |   |   |   |

**Sheet: Estimate\_change**

| Change from the July estimate |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Unit costs, labor units and labor rate from 26-S-0318\_racking\_estimate.xlsx. Only the two clamp lines change. Sales tax not included. |   |   |   |   |   |   |   |   |   |   |
| Labor rate (\$/h) |   | 82 |   |   |   |   |   |   |   |   |
| Part | Description | July qty | This design | Change | Unit cost (\$) | Material change (\$) | Labor h/unit | Labor h change | Labor change (\$) | Total change (\$) |
| SL-2 | Seam clamp | 6304 | 3196 | -3108 | 7.85 | -24397.8 | 0.04 | -124.32 | -10194.2 | -34592 |
| LF-2 | L-foot with hardware | 6304 | 3196 | -3108 | 3.1 | -9634.8 | 0.015 | -46.62 | -3822.84 | -13457.6 |
| Total |   |   |   |   |   | -34032.6 |   | -170.94 | -14017.1 | -48049.7 |
| Racking estimate, July and revised |   |   |   |   |   |   |   |   |   |   |
| Part | Description | July qty | Revised qty | Unit cost (\$) | Labor h/unit | July material (\$) | July labor (\$) | Revised material (\$) | Revised labor (\$) | Revised total (\$) |
| CM-300-204 | Rail, 204 in | 760 | 760 | 64.5 | 0.12 | 49020 | 7478.4 | 49020 | 7478.4 | 56498.4 |
| CM-SPL | Rail splice | 696 | 696 | 6.85 | 0.04 | 4767.6 | 2282.88 | 4767.6 | 2282.88 | 7050.48 |
| SL-2 | Seam clamp | 6304 | 3196 | 7.85 | 0.04 | 49486.4 | 20677.1 | 25088.6 | 10482.9 | 35571.5 |
| LF-2 | L-foot with hardware | 6304 | 3196 | 3.1 | 0.015 | 19542.4 | 7753.92 | 9907.6 | 3931.08 | 13838.7 |
| CM-MC30 | Mid clamp, 30 mm | 3236 | 3236 | 2.15 | 0.02 | 6957.4 | 5307.04 | 6957.4 | 5307.04 | 12264.4 |
| CM-EC30 | End clamp, 30 mm | 184 | 184 | 2.4 | 0.02 | 441.6 | 301.76 | 441.6 | 301.76 | 743.36 |
| CM-GL | Ground lug | 92 | 92 | 5.6 | 0.05 | 515.2 | 377.2 | 515.2 | 377.2 | 892.4 |
| Total |   |   |   |   |   | 130731 | 44178.3 | 96698 | 30161.2 | 126859 |
| July total racking (\$) |   |   | 174909 |   |   |   |   |   |   |   |
| Revised total racking (\$) |   |   | 126859 |   |   |   |   |   |   |   |
| Change (\$) |   |   | -48049.7 | Matches the line-item change above. OK |   |   |   |   |   |   |

**Sheet: Side\_checks**

| Side checks for the reviewing engineer |   |   |   |   |   |
|---|---|---|---|---|---|
| Neither check changes the adopted spacing. Both show how sensitive the result is. |   |   |   |   |   |
| 1. Roof clip at actual rail positions, zone 1 edge |   |   |   |   |   |
| ES-07 spreads the clamp loads evenly, so each clip carries 5.00 ft of PV. The rails are 3.74 and 3.78 ft apart, and the purlin 85 ft from the eave sits |   |   |   |   |   |
| almost under a rail in row 11, with rails close on both sides. Here each clamp load goes to the two nearest purlins by simple span. This is the worst purlin where zone 1 edge clamps run at a full 48 in. |   |   |   |   |   |
| Distance from module end to first rail (in), S-101 detail 1 | 22.4375 |   |   |   |   |
| Distance between rails of one row (in) | 44.8125 |   |   |   |   |
| Purlin checked (ft from eave) | 85 |   |   |   |   |
| Rail | From eave (ft) | To purlin (ft) | Share to clip |   |   |
| Row 10, lower rail | 77.5123 | 7.4877 | 0 |   |   |
| Row 10, upper rail | 81.2467 | 3.7533 | 0.2493 |   |   |
| Row 11, lower rail | 85.0281 | 0.0281 | 0.9944 |   |   |
| Row 11, upper rail | 88.7625 | 3.7625 | 0.2475 |   |   |
| Length of PV carried by the clip (ft) | 5.6038 |   |   |   |   |
| Area carried A (sf) | 22.4153 |   |   |   |   |
| GCp, zone 1 | -1.5556 |   |   |   |   |
| Equalization factor | 0.6598 |   |   |   |   |
| Net uplift, ASD (psf) | 24.2602 |   |   |   |   |
| Uplift on clip (lb) | 543.8 |   |   |   |   |
| D/C against 550 lb | 0.9887 | Still passes |   |   |   |
| 2. If the pressure equalization factor were not allowed |   |   |   |   |   |
| ASCE 7-16 Section 29.4.4 also limits the spacing of the gaps between panels to 6.7 ft. Here the gaps are 3.76 ft apart along the rail and 7.52 ft apart up the slope, |   |   |   |   |   |
| because the module is 7.47 ft long. The package takes the limit as met by the 3.76 ft spacing. ES-07 does not mention the limit. This table shows uplift D/C with the factor at 1.0. |   |   |   |   |   |
| At the adopted spacing | 2E | 1E | 1I | 1'E | 1'I |
| D/C clamp, uplift | 0.868 | 1.212 | 1.128 | 0.9688 | 0.6184 |
| D/C roof clip, uplift | 1.0289 | 1.3895 | 1.29 | 1.1484 | 0.733 |
| D/C module, uplift | 1.5154 | 1.0992 | 0.7149 | 0.6303 | 0.4024 |
| The module check does not depend on clamp spacing. If the factor is not allowed, the module itself fails in zones 1 and 2 at the array edges, and more clamps would not fix it. |   |   |   |   |   |
