# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Dean\_email\_2026-01-09\_G1\_data\_package.eml

[Open the file](inputs/Dean_email_2026-01-09_G1_data_package.eml) · email, 2 KB

```
From: Russell Dean <r.dean@verranocabin.com>
To: Rosa Moore <rosa.moore@mardenkeogh.com>
Cc: Emily Jenkins <e.jenkins@verranocabin.com>, Katherine Lockhart <k.lockhart@verranocabin.com>
Date: Fri, 09 Jan 2026 16:22:41 -0500
Subject: G1 galley, PO 4500-71836: Rev C requirements and data for the attachment model

Rosa,

Here is the full set for the G1 attachment work. All of it is current as of today.

- VCS-DRD-2217 Rev C, the requirements
- VCS-G1-0100 Rev D, the installation drawing
- VCS-WS-2217 Rev D, Emily's weight statement
- WB330-ICD-2530 Issue 7, the extract we are licensed to share
- Tarrant's data sheet for the TL4400 rods

Some background. At PDR we split the loads by hand, with the two fore-aft rods taking a fixed share of the 9 g overturning moment. The airframer did not accept that, and they want the split to come from their spring rates. That is why section 4 of the DRD changed. The galley has also gained about 55 lb since PDR, most of it in the steam ovens and the structure.

I expect the -08 rods to be short in the forward case. I do not know how far off we are, or whether a bigger rod just moves the problem to the overhead hardpoint. The aft rail can go further back now that the galley is 36 in deep. We reserved a spot for a fourth rod as well, but I would like to stay out of adding one if we can, because each ship set then needs another bracket kit. The selection rule in section 6 still governs.

Our stress group will keep using the workbook after you hand it over. Emily expects at least one more weight update before CDR, so they need to be able to type in new weights and see the margins move.

Our interface loads go to the airframer on Tuesday the 20th.

Thanks,
Russell

Russell Dean
Structures Lead, Verrano Cabin Systems
```

## Tarrant\_TL4400\_tie\_rod\_data\_sheet.pdf

[Open the file](inputs/Tarrant_TL4400_tie_rod_data_sheet.pdf) · PDF, 4 KB

```
Tarrant Linkage Products
Data sheet TL4400, Rev 11, March 2025
Tarrant Linkage Products. Data subject to change without notice.
Page 1
TL4400 series adjustable tie rods
Interior and equipment support rods with swaged rod ends
Drawn 2024-T3 aluminum tube to WW-T-700/3, swaged ends, stainless rod-end bearings with 0.250 in pins (-06
to -10) or 0.3125 in pins (-12 to -16). Alodine finish. Adjustment is +/-0.50 in.
Sizes
Dash no.
Tube OD,
in
Wall, in
Assembly rating, lb
(ultimate, tension or
compression)
Weight of
ends, lb
Weight per inch
of pin-to-pin
length, lb/in
Pin-to-pin
length
range, in
TL4400-06
0.625
0.058
2,900
0.34
0.0104
9 to 30
TL4400-08
0.750
0.058
3,700
0.41
0.0127
9 to 30
TL4400-10
0.875
0.058
4,600
0.55
0.0150
9 to 30
TL4400-12
1.000
0.065
6,000
0.78
0.0193
9 to 30
TL4400-14
1.125
0.065
6,000
0.82
0.0219
9 to 30
TL4400-16
1.250
0.083
8,200
1.20
0.0307
9 to 30
Assembly weight = weight of ends + weight per inch x pin-to-pin length.
Tube material, for design
Property
Value
Modulus of elasticity, E
10.5 x 106 psi
Tensile ultimate, Ftu
64 ksi
Tensile yield, Fty
42 ksi
Compressive yield, Fcy
42 ksi
Notes
1. The assembly rating is the lowest of rod-end static strength, swage joint strength and tube tensile strength,
divided by a 1.15 fitting factor.
2. The rating in compression does not cover column buckling of the tube. The installer shall check this for the
installed length.
3. Ordering: TL4400, dash number, then nominal length in tenths of an inch. A TL4400-10 rod 18.5 in long is
TL4400-10-185.
4. Lead time from stock lengths is 2 to 3 weeks for all sizes.
```

## VCS-DRD-2217\_RevC\_G1\_attachment\_requirements.pdf

[Open the file](inputs/VCS-DRD-2217_RevC_G1_attachment_requirements.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Verrano Cabin Systems
VCS-DRD-2217 Rev C
Proprietary to Verrano Cabin Systems. Released to Marden Keogh Group under PO 4500-71836.
Page 1
Design Requirements Document
Galley G1 attachment and aircraft interface loads
Document
VCS-DRD-2217
Revision
C, 8 January 2026
Program
WB-330 cabin retrofit, ship set 1 to 14
Item
G1 forward galley, right-hand, P/N VCS-G1-0100-1
Prepared
R. Dean, Structures
Approved
K. Lockhart, Chief Engineer
Rev
Date
Change
A
12 Sep 2025
First issue for PDR.
B
3 Nov 2025
ICD reference updated. Load cases L1 to L5 added.
C
8 Jan 2026
Steam ovens and revised structure weight (see weight statement Rev D). Section 4 now calls for an
elastic model. Section 6 added.
1. Scope
This document sets the requirements for the loads that galley G1 puts into the airframe at its floor fittings and
upper tie rods, and for the attachment hardware between them. Strength of the galley panels, inserts and fitting
bodies is covered in VCS-DRD-2218 and is not part of this work.
2. Reference documents
Ref
Document
Title
[1]
WB330-ICD-2530 extract, Issue 7
Cabin interior attachment hardpoints, forward zone
[2]
VCS-G1-0100 Rev D
G1 galley installation and attachment
[3]
VCS-WS-2217 Rev D
G1 weight statement
[4]
Tarrant TL4400 data sheet
Adjustable tie rods
[5]
14 CFR 25.301 to 25.307, 25.561, 25.625
Transport category airworthiness standards
3. Axes, signs and design loads
3.1 Axes are aircraft axes: X positive aft (STA), Y positive right (RBL), Z positive up (WL), all in inches. Item CGs
in the weight statement are in galley axes, which are parallel to aircraft axes with the origin shown on the
installation drawing.
3.2 Load factors in Table 1 are ultimate and give the direction in which the galley is loaded. Each case is applied
on its own. Do not add a separate 1 g.

--- page 2 of 3 ---
Verrano Cabin Systems
VCS-DRD-2217 Rev C
Proprietary to Verrano Cabin Systems. Released to Marden Keogh Group under PO 4500-71836.
Page 2
Table 1. Ultimate load factors
Case
Condition
nx (+ aft)
ny (+ right)
nz (+ up)
E1
Emergency landing, forward
-9.00
0
0
E2
Emergency landing, aft
+1.50
0
0
E3
Emergency landing, up
0
0
+3.00
E4
Emergency landing, down
0
0
-6.00
E5
Emergency landing, side right
0
+3.00
0
E6
Emergency landing, side left
0
-3.00
0
L1
Vertical gust, down
-0.30
0
-5.40
L2
Vertical gust, up
+0.30
0
+2.55
L3
Lateral gust, right
0
+1.65
-1.50
L4
Lateral gust, left
0
-1.65
-1.50
L5
Hard landing with braking
-1.80
0
-4.80
3.3 Use the placarded maximum weights, with every bay full. Each item's load acts at its own CG.
3.4 Trolleys stand on the cabin floor. Where nz is negative, the vertical load of the trolleys goes through their
wheels into the floor panel and is not a galley interface load. Trolley fore-aft, side and upward loads are always
carried by the galley, at the trolley CG.
3.5 The 1.33 factor of 25.561(c)(2) does not apply to the galley attachments, since the galley is not a
quick-change item.
4. Analysis method
4.1 The attachment is statically indeterminate, so loads shall be shared by stiffness. Treat the galley as a rigid
body with six degrees of freedom on linear elastic supports. Small displacements apply. The same stiffness is
used in tension and compression. Friction and preload are ignored.
4.2 Floor fittings F1 to F6 act at the floor hardpoints at WL 200.0. Use the ICD spring rates. They carry forces only,
no moments. The forward row (F1, F2, F3) carries X, Y and Z. The aft row (F4, F5, F6) has fore-aft slotted holes
and carries Y and Z only.
4.3 Tie rods carry axial load only and are pinned at both ends. The stiffness of each rod is that of the tube, EA/L
over the full pin-to-pin length, in series with the overhead hardpoint spring rate. Galley brackets are taken as rigid.
5. Strength requirements
5.1 Every floor fitting and tie rod shall show a margin of safety of +0.10 or better in every case of Table 1. The
0.10 is held for weight growth.
5.2 Floor hardpoints. Combine the vertical load with the resultant of the X and Y shears: MS = 1 / sqrt[ (Pz/Pz
allow)2 + (V/V allow)2 ] - 1, with the tension allowable for an upward pull on the aircraft and the compression
allowable for a downward push.
5.3 Tie rods. Use the lowest of the overhead hardpoint allowable, the rod assembly rating and, in compression,
the column strength of the tube. For column strength take pinned ends (c = 1.0), pin-to-pin length, and the Euler or
Johnson curve as applicable, with Fcy as the Johnson intercept.
5.4 The ICD allowables and the rod ratings are ultimate and already include the 1.15 fitting factor. Do not apply it
again.
6. Changes open to the analyst
If the drawing configuration does not meet 5.1, only these changes may be used, alone or together:

--- page 3 of 3 ---
Verrano Cabin Systems
VCS-DRD-2217 Rev C
Proprietary to Verrano Cabin Systems. Released to Marden Keogh Group under PO 4500-71836.
Page 3
Change
Limits
Added weight
Move the aft fitting row
F4, F5 and F6 move together, since they share one rail. Any ICD
station from 333 to 339.
0.11 lb per inch aft of STA 333
Change tie rod size
Any size in the TL4400 data sheet. R1 and R2 shall be the same
size. R3 may differ.
Difference in rod weight
Add tie rod R4
From galley point T4 (reserved on the drawing) to overhead
hardpoint UH-2. Any TL4400 size.
Rod weight plus 1.65 lb for
brackets
Of the configurations that meet 5.1, the one with the least added weight is to be selected. Item weights, item
positions, the forward row and the hardpoints for R1 to R3 are frozen.
7. What the model shall contain
7.1 The model shall be a Microsoft Excel workbook without macros. A change to an item weight or CG, a load
factor, the aft row station or a rod size shall carry through to the loads and margins with no other action by the
user.
7.2 It shall show, for the drawing configuration and for the selected configuration: (a) the load at every floor fitting
(Px, Py, Pz) and tie rod (axial, tension positive) in every case, as loads by the galley on the aircraft, in pounds; (b)
the margin of safety for each, with the critical case and failure mode; (c) a check that the interface loads balance
the applied forces and moments.
7.3 It shall show the alternatives considered in reaching the selected configuration, with the added weight and
minimum margin of each.
```

## VCS-G1-0100\_RevD\_G1\_installation.pdf

[Open the file](inputs/VCS-G1-0100_RevD_G1_installation.pdf) · PDF, 52 KB

```
PLAN VIEW (looking down, forward at left)
SIDE VIEW (looking outboard, forward at left)
VIEW LOOKING FORWARD
FLOOR FITTINGS
Fitting
Row
Hardpoint
STA
RBL
WL
Carries
F1
Forward
A-307
307.0
39.0
200.0
X, Y, Z
F2
Forward
B-307
307.0
58.0
200.0
X, Y, Z
F3
Forward
C-307
307.0
77.0
200.0
X, Y, Z
F4
Aft
A-333
333.0
39.0
200.0
Y, Z (slotted X)
F5
Aft
B-333
333.0
58.0
200.0
Y, Z (slotted X)
F6
Aft
C-333
333.0
77.0
200.0
Y, Z (slotted X)
UPPER TIE RODS (galley-end pin centres)
Rod
Galley point
STA
RBL
WL
To hardpoint
Rod P/N
R1
T1
309.0
41.5
281.0
UH-1
TL4400-08
R2
T2
309.0
75.0
281.0
UH-3
TL4400-08
R3
T3
314.0
78.0
281.0
UH-4
TL4400-06
R4
T4
309.0
59.5
281.0
UH-2
Not fitted
NOTES
1. Dimensions in inches. Do not scale.
2. Axes: STA + aft, RBL + right, WL + up.
3. Overhead pin centres are per
    WB330-ICD-2530.
4. T4 is a reserved bracket position.
    No rod is fitted at Rev D.
5. Aft fittings share base rail
    VCS-G1-1015-1. Holes slotted
    fore-aft, +/-0.25.
6. Aft rail position carried over from
    the 32 in deep G1A galley.
7. Rod lengths set at installation from
    the pin centres given.
REVISIONS
Rev
Date
Description
B
29 OCT 2025
PDR issue
C
02 DEC 2025
T4 position reserved. R3 moved to UH-4 from UH-5
D
07 JAN 2026
Steam ovens in bays 201 and 202. Upper brackets resized
VERRANO CABIN SYSTEMS
G1 GALLEY INSTALLATION AND ATTACHMENT, WB-330
DWG NO.  VCS-G1-0100
REV  D
SHEET 1 OF 1
DRAWN  O. MARTIN   05 JAN 2026
APPROVED  R. DEAN   07 JAN 2026
SCALE  NONE (SIZE B)
NEXT ASSY  VCS-WB330-2530
Track A
RBL 39.0
Track B
RBL 58.0
Track C
RBL 77.0
F1
F2
F3
F4
F5
F6
R1
R2
R4 (reserved)
R3
UH-1
UH-3
UH-4
UH-2
3.0
26.0
36.0
44.0
Galley origin (x = y = z = 0)
STA 304.0, RBL 36.0, WL 200.0
TROLLEY BAYS
101 to 103
WASTE 104
OVENS, BEV MAKERS
201 to 204
STOWAGE
301 to 304
F1, F2, F3
F4, F5, F6
R1
(R2 similar)
UH-1, WL 287.5
(UH-3, WL 286.0)
T3 (R3)
81.0
WL 200.0
WL 281.0
101
102
103
104
201
202
203
204
301
302
303
304
RBL 39.0
RBL 58.0
RBL 77.0
R3
UH-4
WL 284.0
T1
T4
T2
44.0
```

## VCS-WS-2217\_RevD\_G1\_weight\_statement.xlsx

[Open the file](inputs/VCS-WS-2217_RevD_G1_weight_statement.xlsx) · Excel workbook, 10 KB

**Sheet: Weight statement**

| Verrano Cabin Systems: G1 galley weight statement |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Document | VCS-WS-2217 Rev D, 7 January 2026 |   |   |   |   |   |   |   |   |   |
| Prepared by | E. Jenkins, Weights |   |   |   |   |   |   |   |   |   |
| Item | VCS-G1-0100-1, forward galley, right-hand, WB-330 |   |   |   |   |   |   |   |   |   |
| Basis | Placarded maximum contents, all bays full. Weights in lb. |   |   |   |   |   |   |   |   |   |
| CG axes | Galley axes, in: x aft, y right, z up, from the origin on VCS-G1-0100 |   |   |   |   |   |   |   |   |   |
| Item | Description | P/N | Empty weight, lb | Max contents, lb | Total, lb | x, in | y, in | z, in | Type | Basis |
| 1 | Galley structure, bonded panel assy | VCS-G1-1000-1 | 206.4 | 0 | 206.4 | 17.6 | 21.8 | 39.5 | Structure/systems | CAD, 3% growth |
| 2 | Base rail and lower close-out | VCS-G1-1015-1 | 19.8 | 0 | 19.8 | 18 | 22 | 2.1 | Structure/systems | CAD, 3% growth |
| 3 | Upper fitting support structure | VCS-G1-1040-1 | 11.2 | 0 | 11.2 | 10.5 | 24 | 78.6 | Structure/systems | CAD, 3% growth |
| 4 | Worktop, splash panel, latches | VCS-G1-1060-3 | 27.5 | 0 | 27.5 | 22.4 | 22 | 42.8 | Structure/systems | CAD, 3% growth |
| 5 | Electrical panel and harness | VCS-G1-2400-1 | 24.6 | 0 | 24.6 | 8.2 | 39.2 | 70.4 | Structure/systems | Weighed, unit 001 |
| 6 | Water and waste plumbing, filter | VCS-G1-3800-5 | 18.9 | 0 | 18.9 | 5.6 | 36.8 | 38 | Structure/systems | CAD, 3% growth |
| 7 | Trolley, full size, bay 101 | ATLAS FS | 55 | 165 | 220 | 19.2 | 6.6 | 20.4 | Trolley | Placard |
| 8 | Trolley, full size, bay 102 | ATLAS FS | 55 | 165 | 220 | 19.2 | 18.7 | 20.4 | Trolley | Placard |
| 9 | Trolley, full size, bay 103 | ATLAS FS | 55 | 165 | 220 | 19.2 | 30.8 | 20.4 | Trolley | Placard |
| 10 | Waste bin, bay 104 | VCS-WB-12 | 9.5 | 22 | 31.5 | 20.5 | 40.2 | 21.5 | Equipment | Vendor spec + placard |
| 11 | Steam oven, bay 201 | OVN-S32 | 52.9 | 24.3 | 77.2 | 18.8 | 10.4 | 53.6 | Equipment | Vendor spec + placard |
| 12 | Steam oven, bay 202 | OVN-S32 | 52.9 | 24.3 | 77.2 | 18.8 | 23.2 | 53.6 | Equipment | Vendor spec + placard |
| 13 | Beverage maker, bay 203 | BEV-6L | 20.7 | 4.4 | 25.1 | 20.1 | 32.4 | 51.8 | Equipment | Vendor spec + placard |
| 14 | Beverage maker, bay 204 | BEV-6L | 20.7 | 4.4 | 25.1 | 20.1 | 39.6 | 51.8 | Equipment | Vendor spec + placard |
| 15 | Standard container, bay 301 | ATLAS SC | 5.5 | 26.5 | 32 | 17.5 | 6.4 | 70.9 | Equipment | Vendor spec + placard |
| 16 | Standard container, bay 302 | ATLAS SC | 5.5 | 26.5 | 32 | 17.5 | 17.9 | 70.9 | Equipment | Vendor spec + placard |
| 17 | Standard container, bay 303 | ATLAS SC | 5.5 | 26.5 | 32 | 17.5 | 29.4 | 70.9 | Equipment | Vendor spec + placard |
| 18 | Misc stowage, bay 304 | - | 0 | 18 | 18 | 18.4 | 39.4 | 64.5 | Equipment | Placard |
|   | Total, and CG |   | 646.6 | 671.9 | 1318.5 | 18.408 | 21.1648 | 34.6504 |   |   |

**Sheet: Changes since PDR**

| Item | Description | Rev B (PDR) total, lb | Rev D total, lb | Change, lb | Reason |
|---|---|---|---|---|---|
| 1 | Galley structure, bonded panel assy | 192 | 206.4 | 14.4 | Doublers at upper corners, thicker aft panel |
| 3 | Upper fitting support structure | 8.4 | 11.2 | 2.8 | Bracket resized after PDR |
| 5 | Electrical panel and harness | 26 | 24.6 | -1.4 | Weighed |
| 6 | Water and waste plumbing, filter | 17.1 | 18.9 | 1.8 | Filter housing added |
| 11 | Steam oven, bay 201 | 58.7 | 77.2 | 18.5 | Convection oven replaced by steam oven |
| 12 | Steam oven, bay 202 | 58.7 | 77.2 | 18.5 | Convection oven replaced by steam oven |
|   | Net change |   |   | 54.6 | Other items unchanged |

## WB330-ICD-2530\_Iss7\_extract.pdf

[Open the file](inputs/WB330-ICD-2530_Iss7_extract.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
WB-330 Program, Cabin Integration
WB330-ICD-2530 Issue 7 (extract)
Licensed data. Use limited to the work named in DL-0932.
Page 1
Interface Control Document, extract
Cabin interior attachment hardpoints, forward zone, STA 280 to 345, right-hand side
Extract of WB330-ICD-2530 Issue 7, sections 4.2 and 4.3, supplied to Verrano Cabin Systems under data licence
DL-0932. Values apply to aircraft MSN 1104 and on.
4.2 Floor hardpoints
4.2.1 Hardpoints are positions on the seat tracks at which a double-stud fitting may be installed. Intermediate
positions are not approved for galley attachment. Track crown is at WL 200.0. Floor beams are at STA 299, 320
and 341.
4.2.2 Track positions: track A at RBL 39.0, track B at RBL 58.0, track C at RBL 77.0.
4.2.3 Spring rates are for the track and floor grid with the stud fitting installed, each direction taken separately.
Allowables are ultimate, per fitting, and include a 1.15 fitting factor. Tension is an upward pull on the track. Shear
is the resultant in the track plane.
Table 4-3. Floor hardpoint spring rates and allowables
Hardpoint
Track
STA
Kx, lb/in
Ky, lb/in
Kz, lb/in
Tension, lb
Compression,
lb
Shear, lb
A-303
A
303.0
21,000
16,500
46,000
2,350
4,450
3,750
A-305
A
305.0
20,000
15,500
36,000
2,250
4,300
3,600
A-307
A
307.0
19,000
15,000
30,000
2,200
4,200
3,500
A-331
A
331.0
19,000
15,000
23,000
2,150
4,100
3,450
A-333
A
333.0
19,500
15,000
26,000
2,200
4,200
3,500
A-335
A
335.0
20,000
15,500
33,000
2,300
4,350
3,700
A-337
A
337.0
21,000
16,500
43,000
2,400
4,550
3,850
A-339
A
339.0
22,000
17,000
56,000
2,500
4,750
4,000
B-303
B
303.0
20,000
15,500
40,500
2,200
4,200
3,550
B-305
B
305.0
19,000
15,000
31,500
2,100
4,000
3,400
B-307
B
307.0
18,000
14,000
26,500
2,050
3,950
3,300
B-331
B
331.0
18,000
14,000
20,000
2,000
3,850
3,250
B-333
B
333.0
18,500
14,500
23,000
2,050
3,950
3,300
B-335
B
335.0
19,000
15,000
29,000
2,150
4,100
3,450
B-337
B
337.0
20,000
15,500
38,000
2,250
4,300
3,600
B-339
B
339.0
21,000
16,500
49,500
2,350
4,450
3,750
C-303
C
303.0
23,000
18,000
54,500
2,550
4,800
4,050
C-305
C
305.0
22,000
17,000
42,500
2,450
4,600
3,900
C-307
C
307.0
21,000
16,500
35,500
2,400
4,500
3,800
C-331
C
331.0
21,000
16,500
27,000
2,300
4,400
3,700
C-333
C
333.0
21,500
16,500
30,500
2,400
4,500
3,800
C-335
C
335.0
22,000
17,000
39,000
2,500
4,700
3,950
C-337
C
337.0
23,000
18,000
50,500
2,600
4,900
4,150
C-339
C
339.0
24,000
19,000
66,000
2,700
5,150
4,300
4.3 Overhead hardpoints
4.3.1 Overhead hardpoints are clevis fittings on the frames and the upper intercostals. The coordinates below are
the pin centres. Load shall act within 20 degrees of the nominal axis. The spring rate is along the rod axis and is
valid for any direction in that cone.

--- page 2 of 2 ---
WB-330 Program, Cabin Integration
WB330-ICD-2530 Issue 7 (extract)
Licensed data. Use limited to the work named in DL-0932.
Page 2
4.3.2 The allowable is ultimate, applies to both tension and compression along the rod, and includes a 1.15 fitting
factor.
Table 4-5. Overhead hardpoints
Hardpoint
STA
RBL
WL
Nominal axis
K, lb/in
Allowable, lb
UH-1
286.0
42.0
287.5
Fore-aft
9,500
2,470
UH-2
286.0
60.0
287.5
Fore-aft
8,500
2,350
UH-3
286.0
75.0
286.0
Fore-aft
9,800
2,470
UH-4
314.0
97.5
284.0
Lateral
14,000
2,100
UH-5
334.0
97.5
284.0
Lateral
14,000
2,100
4.3.3 One rod per hardpoint.
```
