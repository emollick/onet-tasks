# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WNE-26-118-C01\_RevA\_Shield\_Design\_Calculation.pdf

[Open the file](output/WNE-26-118-C01_RevA_Shield_Design_Calculation.pdf) · PDF, 217 KB

```
--- page 1 of 10 ---
Weybosset Industries, Inc. | Nuclear Equipment Division
WNE-26-118-C01 Rev A
Spent Filter Cartridge Transfer Cask, shield design
Weybosset Industries, Inc. - Nuclear Equipment Division
Shield Design Calculation
Spent Filter Cartridge Transfer Cask, SN-FTC-01
Calculation no.
Rev
Customer
Specification
Drawing
WNE-26-118-C01
A
Long Sound Nuclear, Sachem Neck Unit 1
SN-SPEC-RW-231 Rev 1
WNE-26-118-D01 Rev A
Rev
Description
Prepared
Date
Checked
Date
Approved
Date
A
For customer review
A. Mendez
04/14/2026
1. Result
The cask meets every dose rate limit in Section 4.0 of the specification with 4 in. of lead on the side, 3 1/4 in. on
the bottom and 3 1/4 in. in the lid. One lead step (1/4 in.) less on any of the three fails. The load on the hook is
2,700 lb against the 2,900 lb limit. The design-basis cartridge is log no. 25-07, not the cartridge with the highest
bare reading.
Table 1. Dose rates, lid on, design-basis contents x 1.25, minimum lead
Location
At
Calculated, mrem/h
Limit, mrem/h
Side, mid-height of media
contact
90
100
Side, mid-height of media
1 m
7.4
10
Lid, on axis
contact
130
200
Lid, on axis
12 in.
42
50
Bottom, on axis
contact
350
500
Bottom, on axis
12 in.
83
100
Lid joint, highest point on the lid top (over the inner step)
contact
92
200
Lid joint, same
12 in.
38
50
Lid joint, highest point at the side opening
contact
15
100
Lid joint, side
1 m
6.5
10
Drain outlet, on the outlet centerline
contact
12
100
Drain, highest point on the shell near the outlet
contact
50
100
Drain, highest at that side
1 m
7.3
10
Table 2. Weight and center of gravity
Weights
lb
CG above base, in.
Cask empty, lid on
2,580
16.1
Lid with bail and bolts
260
30.1
Cask loaded (cartridge 38 lb, water 2 lb)
2,620
16.0
Total on the hook, with 85 lb rigging
2,700
limit 2,900 lb
2. Inputs
Input
Value
Source
Cartridge activities, dates,
readings
Table 4, Attachment A
Filter changeout log RW-FORM-018,
exported 04/13/2026
Cartridge
Media 18.50 in. long, starts 0.75 in. above the bottom; 6.75 in.
dia.; 21.00 in. overall; 38 lb spent
Northfield PX-629 cut sheet Rev D
Contents, margin, dose points,
limits
Highest dose outside the shield, decay-corrected to removal, x
1.25, line source on the axis, no self-shielding
SN-SPEC-RW-231 R1, 3.0 and 4.0
Configuration, weight limit
Cavity 8.5 in. x 23.0 in. min; liner 1/4, floor 3/8, shell 3/8, base
and lid plate 1/2 in. min; 2,900 lb on the hook
SN-SPEC-RW-231 R1, 5.0 and 6.0
Envelope and cart
19 in. O.D., 36 in. mouth, 40 in. overall, drain 1 1/2 to 5 in.
above base, 24 in. across lugs
SN-SK-RW-0892 R0
Gamma lines, attenuation,
buildup, flux-to-dose, densities,
allowances
Attachment B gives each interpolated value
WNE-DS-014 R6
Page 1 of 10

--- page 2 of 10 ---
Weybosset Industries, Inc. | Nuclear Equipment Division
WNE-26-118-C01 Rev A
Spent Filter Cartridge Transfer Cask, shield design
Densities. Lead 11.2 g/cm³ and stainless 7.9 g/cm³ for dose; 0.41 and 0.29 lb/in³ for weight. Lead allowance.
Minimum lead is nominal less 1/8 in.; outside dimensions stay at nominal and the 1/8 in. is treated as void.
3. Method
Point kernel integrated over the line source. For a gamma line of energy E, with source strength S photons/s spread
uniformly over L = 18.5 in. (46.99 cm):
D = f(E) × ∫ (S/L) · BPb(bPb) · BFe(bFe) · exp(−bPb − bFe) / (4π r²) dz
where b = μ × the path in the material along the ray, r is the distance from the source element to the detector, and
the integral runs over L.
B is the product of the lead factor at the lead mfp and the steel factor at the total steel mfp (WNE-DS-014 Practice 5).
Coefficients and flux-to-dose factors (ANSI/ANS-6.1.1-1977) are interpolated log-log, buildup linearly in mfp and in log
energy; the 0.5 MeV row is used below 0.5 MeV. Beyond 20 mfp buildup is extended linearly from the last two points.
This touches only low-energy lines and long slant rays; lines up to 0.61 MeV give less than 0.01% of the dose at every
point in Table 7. Lines below 0.3 MeV are dropped. Air attenuation and scatter from walls and floor are ignored.
Axial and side points use the exact flat-section path lengths (Gauss quadrature). The lid joint and drain use the same
kernel with each ray traced through the full model of the cask: steps, gaps, chamfers, bosses and the bent drain pipe.
All work was done in a Python script; the working functions are in Attachment C. At the three contact points on the
axis and mid-height, the ray trace gives the same answer as the exact path within 1%.
"Contact" is 1 in. from the outside surface. Distances are from the outside surface. For the drain, distances are taken
from the shell, not from the end of the plug, which is on the high side.
4. Design-basis cartridge
In scope are PX-629 cartridges from letdown, seal injection and SFP purification: 40 assayed entries. Skimmer
(PX-640L) cartridges are out of scope (spec 1.2). Liquid waste cartridges are not in the listed services, read under 2
R/h and were not assayed. Each activity was corrected back from the assay reference date to the removal date, A₀ =
A × 2(days/half-life), and all 40 were run through the final shield. Table 3 gives the leaders. Attachment A gives all 40.
Table 3. Highest six behind the final shield (mrem/h, activities x 1.25)
Log no.
Service
Bare
contact,
R/h
Days to
assay
Co-58 at
removal, Ci
Co-60 at
removal, Ci
Side
contact
Side 1 m
Lid 12
in.
Bottom
12 in.
25-07
SFP purification
160
27
2.60
1.66
90
7.4
42
83
25-05
Letdown
200
16
5.91
1.12
66
5.5
32
63
23-12
Letdown
240
12
8.60
0.930
59
5.0
29
59
25-06
Letdown
110
12
3.40
0.840
48
4.0
23
45
23-15
SFP purification
71
15
1.10
0.720
38
3.2
18
35
23-13
Letdown
140
9
5.20
0.610
38
3.2
19
38
25-07 governs at every point. 23-12 has the highest bare reading (240 R/h), but most of that is Co-58 at 0.81
MeV, which lead stops. 25-07 reads 160 R/h but holds 1.66 Ci of Co-60, whose 1.17 and 1.33 MeV lines carry through
4 in. of lead. A cask sized on 23-12 could have used 3 3/4 in. of side lead (93 mrem/h contact, 7.5 at 1 m). With 25-07
inside, that cask would read 139 and 11 and fail both limits.
Check on the log: the unshielded dose rate calculated 12 in. from the cartridge surface is 1.06 to 1.25 times the
logged 12 in. reading for all 40 entries. That is the expected direction with no self-shielding, so the assays and
surveys agree and no entry was set aside.
Page 2 of 10

--- page 3 of 10 ---
Weybosset Industries, Inc. | Nuclear Equipment Division
WNE-26-118-C01 Rev A
Spent Filter Cartridge Transfer Cask, shield design
Table 4. Design-basis source, log no. 25-07, 1-FC-FL-1B, R22 cavity drain-down
Nuclide
Assay, Ci
(05/26/2025)
Half-life, d
Factor, 27 d
At removal, Ci
(04/29/2025)
x 1.25, Ci
Decays/s
Cr-51
0.0611
27.7
1.9653
0.1201
0.1501
5.554e+09
Mn-54
0.292
312.2
1.0618
0.3100
0.3875
1.434e+10
Co-58
2.00
70.86
1.3023
2.605
3.256
1.205e+11
Fe-59
0.0263
44.49
1.5230
0.04005
0.05007
1.852e+09
Co-60
1.64
1925.3
1.0098
1.656
2.070
7.659e+10
Zr-95
0.0448
64.03
1.3395
0.06001
0.07501
2.775e+09
Nb-95
0.0527
34.99
1.7072
0.08997
0.1125
4.161e+09
Ag-110m
0.130
249.8
1.0778
0.1401
0.1751
6.480e+09
Sb-125
0.108
1007.5
1.0187
0.1100
0.1375
5.089e+09
Cs-134
0.0293
754.3
1.0251
0.03004
0.03755
1.389e+09
Cs-137
0.130
10976
1.0017
0.1302
0.1628
6.023e+09
Total
4.51
5.29
6.61
2.447e+11
5. Thicknesses
Table 5. Shield sections
Surface
Cavity side, in.
Lead
nominal, in.
Lead
minimum, in.
Outside, in.
Steel total,
in.
Source to surface, in.
Side
1/4 liner
4
3 7/8
3/8 shell
5/8
8.875 (axis to shell)
Bottom
3/8 floor at low point
3 1/4
3 1/8
1/2 base
7/8
4.875 (media to base)
Lid
3/4 pilot + 1/4 shoulder
3 1/4
3 1/8
1/2 top plate
1 1/2
8.625 (media to top)
The floor slopes 1/8 in. to the drain. The bottom is calculated with the cartridge at the low point and the floor at 3/8
in.; the lid with the cartridge at the high point. The lid steel counts toward the lid result, so the pilot plate must not be
thinned without a new calculation.
Table 6. Lead selection in 1/4 in. steps, other items fixed
Surface (limits, mrem/h)
Lead nominal, in.
Contact, mrem/h
At distance, mrem/h
Result
Side (100 / 10 at 1 m)
3 1/2
213.6
16.3
Fails both
Side (100 / 10 at 1 m)
3 3/4
138.6
11.0
Fails both
Side (100 / 10 at 1 m)
4, selected
90.1
7.4
Meets both
Side (100 / 10 at 1 m)
4 1/4
58.7
5.0
Meets both
Lid (200 / 50 at 12 in.)
3
189.0
62.4
Fails distance
Lid (200 / 50 at 12 in.)
3 1/4, selected
125.0
41.9
Meets both
Lid (200 / 50 at 12 in.)
3 1/2
82.8
28.2
Meets both
Bottom (500 / 100 at 12 in.)
3
533.7
124.0
Fails both
Bottom (500 / 100 at 12 in.)
3 1/4, selected
346.1
83.0
Meets both
Bottom (500 / 100 at 12 in.)
3 1/2
225.0
55.6
Meets both
Page 3 of 10

--- page 4 of 10 ---
Weybosset Industries, Inc. | Nuclear Equipment Division
WNE-26-118-C01 Rev A
Spent Filter Cartridge Transfer Cask, shield design
6. Dose rates on the axis and at mid-height
Table 7. Contribution by nuclide, mrem/h
Nuclide
Side contact
Side 1 m
Lid contact
Lid 12 in.
Bottom
contact
Bottom 12 in.
Cr-51
<0.001
<0.001
<0.001
<0.001
<0.001
<0.001
Mn-54
0.273
0.026
0.687
0.231
2.09
0.501
Co-58
2.85
0.253
5.79
1.94
17.2
4.13
Fe-59
0.739
0.0615
1.05
0.354
2.92
0.701
Co-60
83.1
6.84
113
37.9
312
74.8
Zr-95
0.0123
0.00123
0.0403
0.0135
0.126
0.0302
Nb-95
0.0277
0.00274
0.0849
0.0285
0.264
0.0633
Ag-110m
3.12
0.254
4.15
1.39
11.4
2.74
Sb-125
<0.001
<0.001
0.002
<0.001
0.0066
0.00158
Cs-134
0.0494
0.00424
0.0862
0.0289
0.25
0.0601
Cs-137
0.0039
<0.001
0.0181
0.00607
0.0585
0.014
Total
90.14
7.441
125
41.94
346.1
83.02
Limit
100
10
200
50
500
100
Share of limit
90%
74%
63%
84%
69%
83%
Side contact is the governing result. Mid-height is the highest point on the side apart from the drain area, which is in
Section 8. Attachment B breaks side contact down line by line.
7. Lid joint
Figure 1. Calculation model at the lid joint and drain, with the weakest rays
The plug has two diameters, 8.31 in. in the cavity mouth and 14.00 in. in a counterbore 14.19 in. in diameter. The 3
1/4 in. lead disc sits entirely above the inner step, so every ray that comes up the inner gap still crosses the full lid
lead. A ray to the outer gap first crosses body lead at a slant. The joint was calculated with the gap at the 1/8 in.
maximum and through a bolt boss.
Page 4 of 10

--- page 5 of 10 ---
Weybosset Industries, Inc. | Nuclear Equipment Division
WNE-26-118-C01 Rev A
Spent Filter Cartridge Transfer Cask, shield design
Highest contact result over the joint on the lid top is 92 mrem/h (4 in. from the axis) and 38 over the outer step. At
the side opening between lid and body it is 11 mrem/h, or 15 if the lid is pushed hard over so the gap is 1/4 in. on one
side. These meet the lid and the side limits.
8. Drain
The bottom lead is not penetrated. The inlet is in the cavity wall at floor level, at 30° from the outlet. The pipe drops
through the side lead to 1 7/8 in. above the base at a radius of 6 3/4 in., bends 45°, and leaves at 0°, 1 3/4 in. above
the base. Extended inward, the bore passes 3.8 in. from the axis, clear of the 3.375 in. cartridge radius, so there is no
line of sight through it to the cartridge.
A simpler route was tried first: straight down from the cavity floor, then out. It gave about 2,800 mrem/h in contact
with the base under the floor hole and about 600 at 12 in., and was dropped. The bend and offset are part of the
shield and must not be changed in the shop.
With the selected route, contact at the outlet is 12 mrem/h. The highest point is on the shell about 1 in. below the
outlet centerline, 50 mrem/h, where rays run along the pipe. Contact under the pipe at the base does not exceed 170
mrem/h, lower than on the axis. No credit is taken for the plug or coupling, and the pipe is taken as dry.
Table 8. Weakest-ray check (WNE-DS-014 Practice 9), minimum lead
Weakest ray
Lead, in.
Steel, in.
mfp at 1.25 MeV
Ray length, in.
Full section: lead, in. /
mfp
Inner lid step
3.17
0.77
6.1
27.6
3.12 / 6.8
Outer lid step, least lead
2.42
3.67
8.0
12.7
3.12 / 6.8
Outer lid step, least mfp
3.34
0.92
6.6
16.5
3.12 / 6.8
Drain outlet opening
2.53
2.54
7.0
9.7
3.88 / 7.1
Shell by the outlet, least lead
2.29
2.65
6.7
10.2
3.88 / 7.1
Shell by the outlet, least mfp
2.55
1.72
6.1
10.7
3.88 / 7.1
Base under the drain, least lead
2.64
1.85
6.4
21.9
3.12 / 6.2
Base under the drain, least mfp
3.01
0.70
5.8
23.9
3.12 / 6.2
For the checker. No ray gets out without crossing lead, and the inner step has the full lid lead (less steel than on
the axis, but a ray more than twice as long). At the outer step, by the drain and at the base under it, steel takes the
place of some lead, so lead alone along the weakest ray is less than the full section. Read strictly as lead only,
Practice 9 is not met there. The design is justified on calculated contact dose rate, which is at or below half of the
limit at each of these places.
Page 5 of 10

--- page 6 of 10 ---
Weybosset Industries, Inc. | Nuclear Equipment Division
WNE-26-118-C01 Rev A
Spent Filter Cartridge Transfer Cask, shield design
9. Weight and center of gravity
Table 9. Weights at nominal dimensions, full lead (z from underside of base; item numbers as on the drawing)
Item
Part
Volume, in³
lb/in³
Weight, lb
z, in.
Moment, in-lb
1
Base plate
123.7
0.29
35.9
0.25
9
2
Outer shell
626.9
0.29
181.8
15.81
2,875
3
Top ring
44.7
0.29
12.9
31.38
406
4
Counterbore wall
34.7
0.29
10.1
29.59
298
5
Mouth ring
42.3
0.29
12.3
27.88
342
6
Cavity liner
161.1
0.29
46.7
15.97
746
7
Cavity floor (mean 7/16)
27.8
0.29
8.1
3.97
32
8
Drain pipe, coupling, plug
-
0.29
0.9
2.78
2
19
Bolt bosses (4)
2.6
0.29
0.7
30.88
23
10
Body lead
4,840.8
0.41
1,984.7
14.21
28,204
18
Lifting lugs (2), allowance
-
0.29
20.0
27.00
540
11
Lid top plate
116.9
0.29
33.9
31.88
1,080
12
Lid shell
35.1
0.29
10.2
30.00
305
13
Plug shoulder plate
38.5
0.29
11.2
28.25
315
14
Pilot plate
40.7
0.29
11.8
27.75
327
15
Lid lead
465.2
0.41
190.7
30.00
5,722
16
Lid bail, allowance
-
0.29
4.0
34.12
136
17
Captive bolts (4)
-
0.29
1.0
31.88
32
Cask empty
2,576.8
16.06
41,395
Cartridge, spent
38.0
14.75
560
Water, 1 quart (57.75 in³)
0.036
2.1
4.70
10
Cask loaded
2,616.9
16.04
41,965
Station rigging
85.0
Total on the hook
2,701.9
limit 2,900
Lugs (20 lb) and bail (4 lb) are allowances until they are sized. If every plate runs 5% heavy and the shell is 1/16 in.
over on diameter and length, the cask gains about 45 lb and the hook load is about 2,750 lb. The empty weight may
not exceed 2,770 lb, or the hook limit is lost.
10. Envelope check (SN-SK-RW-0892 R0)
Item
This cask
Limit
Outside diameter
17 3/4 in.
19 in. max
Height to mouth, lid off
31 5/8 in.
36 in. max
Height over lid bail
35 5/8 in.
40 in. max
Cavity
8.50 in. dia. x 23 1/8 in.
8.5 x 23.0 in. min
Clearance in 19 1/2 in. cart ring
7/8 in. all round
-
Drain centerline / projection
1 3/4 in. / 1 1/2 in. max
1 1/2 to 5 in. / 2 in. max
Across lugs; lug bottom above base
23 in.; 24 1/2 in.
24 in. max; above 8 in., below lid
Loaded cask on cart
2,620 lb
3,500 lb
Page 6 of 10

--- page 7 of 10 ---
Weybosset Industries, Inc. | Nuclear Equipment Division
WNE-26-118-C01 Rev A
Spent Filter Cartridge Transfer Cask, shield design
11. Hand check: side contact, Co-60
Side contact is closest to its limit and Co-60 gives 92% of it. With z = d tan θ the line integral becomes the form
below, done here by Simpson's rule with six intervals from 0 to θ₁. The 1.332 MeV line is worked in full.
D = f · S_L / (4πd) · 2 ∫ B·exp(−b·sec θ) dθ
Source S = 2.0700 Ci × 3.7E10 × 0.9998 = 7.6576E+10 photons/s; S_L = S / 46.99 cm = 1.6296E+09 /cm-s
Geometry d = 8.875 + 1.0 = 9.875 in. = 25.082 cm; θ₁ = atan(9.25/9.875) = 43.13° = 0.7527 rad
Lead w = ln(1.332/1.25)/ln(1.5/1.25) = 0.3485; μ/ρ = 0.05876 × (0.05222/0.05876)^w = 0.05639 cm²/g
b_Pb = 0.05639 × 11.2 × 3.875 × 2.54 = 6.2165 mfp
Steel μ/ρ = 0.05350 × (0.04883/0.05350)^w = 0.05182; b_Fe = 0.05182 × 7.9 × 0.625 × 2.54 = 0.6499 mfp
Dose f = 1.98E-6 × (2.51/1.98)^[ln(1.332)/ln(1.4)] = 2.4234E-06 (rem/h)/(photon/cm²-s)
Buildup energy weight between 1 and 2 MeV = ln(1.332)/ln 2 = 0.4136
Table 10. Simpson ordinates, 1.332 MeV
θ, deg
sec θ
b_Pb
b_Fe
B_Pb
B_Fe
B·exp(−b)
Simpson
weight
0.00
1.0000
6.217
0.650
3.044
1.536
4.873E-03
1
7.19
1.0079
6.266
0.655
3.059
1.540
4.650E-03
4
14.38
1.0323
6.417
0.671
3.106
1.553
4.027E-03
2
21.56
1.0753
6.684
0.699
3.188
1.576
3.123E-03
4
28.75
1.1406
7.091
0.741
3.312
1.611
2.118E-03
2
35.94
1.2351
7.678
0.803
3.490
1.662
1.203E-03
4
43.13
1.3702
8.518
0.891
3.745
1.734
5.328E-04
1
At θ = 0:
B_Pb, between 4 and 7 mfp: 1 MeV 2.26 + (6.217−4)/3 × 0.76 = 2.822; 2 MeV 2.51 + (6.217−4)/3 × 1.15 = 3.360
B_Pb = 2.822 + 0.4136 × (3.360 − 2.822) = 3.044
B_Fe, between 0 and 1 mfp: 1 MeV 1 + 0.650 × 0.87 = 1.565; 2 MeV 1 + 0.650 × 0.76 = 1.494; B_Fe = 1.536
B·exp(−b) = 3.044 × 1.536 × exp(−6.8664) = 4.873E-03
2∫ = 2 × (θ₁/6)/3 × Σ(weight × ordinate) = 4.4829E-03
φ·B = 1.6296E+09 / (4π × 25.082) × 4.4829E-03 = 2.3177E+04 photons/cm²-s
D = 2.3177E+04 × 2.4234E-06 × 1000 = 56.17 mrem/h
Table 11. Comparison
Line
By hand, mrem/h
Script, mrem/h
Difference
1.332 MeV
56.17
56.17
0.0%
1.173 MeV, same steps
26.89
26.89
0.0%
Other nuclides (script)
7.08
7.08
Total
90.1
90.1
limit 100
12. Sensitivity and conditions
Cartridge against the cavity wall. The specified line source is on the cartridge axis, and the cartridge can sit up to
7/8 in. off the cask axis. With the line moved that far toward the detector, side contact is 99.7 mrem/h and 1 m is 7.7.
Still within limits, with almost no margin at contact. A survey of a cartridge this hot should therefore read higher on
one side.
Line source or real media. Spreading the same activity through the media volume (2.50 to 6.75 in. dia., still no
self-shielding) gave lower results at all the points tried, including side contact, both axial points, the lid joint and the
drain. For the cartridge against the wall it gives about 72 mrem/h at side contact. The line source is on the high side.
Lead as poured. The results need the minimum lead in Table 5 everywhere. The drawing requires a gamma scan
against those values.
Contents. Limits hold for one PX-629 cartridge no stronger than Table 4 (behind lead, mainly 2.07 Ci of Co-60).
Compare an R23 or later cartridge on Co-60 at removal, not on its bare reading.
Not covered. Lug, bail, bolt and weld strength. Dose with the lid off during loading.
Page 7 of 10

--- page 8 of 10 ---
Weybosset Industries, Inc. | Nuclear Equipment Division
WNE-26-118-C01 Rev A
Spent Filter Cartridge Transfer Cask, shield design
Attachment A. All in-scope assayed cartridges, ranked by side contact dose rate
Log no.
Service
Removed
Assay ref.
Days
Contact
R/h
12 in.
R/h
Calc.
12 in.
R/h
Total
Ci
Co-60 Ci
Side
mrem/h
Lid
mrem/h
Bottom
mrem/h
1
25-07
SFP purification
2025-04-29
2025-05-26
27
160
22
26.1
5.29
1.66
90
130
350
2
25-05
Letdown
2025-04-07
2025-04-23
16
200
26
32.5
8.99
1.12
66
94
260
3
23-12
Letdown
2023-10-09
2023-10-21
12
240
36
40.8
12.0
0.930
59
88
250
4
25-06
Letdown
2025-04-11
2025-04-23
12
110
17
20.5
5.43
0.840
48
68
190
5
23-15
SFP purification
2023-10-27
2023-11-11
15
71
8.9
10.9
2.27
0.720
38
53
150
6
23-13
Letdown
2023-10-12
2023-10-21
9
140
22
25.1
7.28
0.610
38
56
160
7
25-16
SFP purification
2025-11-05
2025-11-22
17
47
6.5
7.26
1.46
0.556
29
40
110
8
23-08
Letdown
2023-06-26
2023-07-16
20
55
7.7
8.46
1.99
0.452
25
35
96
9
25-12
SFP purification
2025-07-01
2025-07-15
14
31
4.4
5.51
1.06
0.427
22
31
85
10
26-05
Letdown
2026-04-09
2026-04-11
2
32
4.3
5.39
1.24
0.332
18
25
69
11
23-06
SFP purification
2023-05-21
2023-06-07
17
22
3.2
3.71
0.670
0.339
17
24
66
12
25-02
SFP purification
2025-02-15
2025-03-03
16
22
2.9
3.63
0.657
0.321
16
23
62
13
23-10
Letdown
2023-08-28
2023-09-11
14
30
4.2
4.63
1.18
0.277
15
21
59
14
24-07
Letdown
2024-07-25
2024-08-13
19
46
7.1
8.05
2.12
0.257
15
22
61
15
25-04
Letdown
2025-03-21
2025-04-08
18
32
4.7
5.39
1.26
0.262
15
21
57
16
26-02
Letdown
2026-02-01
2026-02-21
20
35
4.7
5.85
1.49
0.258
15
21
58
17
24-09
SFP purification
2024-09-11
2024-09-19
8
19
2.8
3.17
0.604
0.267
14
19
52
18
24-10
Letdown
2024-10-15
2024-11-05
21
25
3.4
4.12
1.02
0.252
14
19
52
19
25-01
Letdown
2025-01-01
2025-01-14
13
28
4.1
4.93
1.31
0.234
13
19
52
20
25-13
Letdown
2025-09-05
2025-09-16
11
32
4.5
5.3
1.56
0.216
13
18
50
21
25-09
Letdown
2025-06-01
2025-06-08
7
25
3.4
4.27
1.06
0.212
12
17
46
22
23-02
Letdown
2023-02-14
2023-02-27
13
22
2.9
3.47
0.979
0.188
10
15
40
23
24-05
Letdown
2024-04-20
2024-05-10
20
26
3.9
4.27
1.11
0.159
9.4
13
37
24
23-11
SFP purification
2023-09-08
2023-09-18
10
13
1.8
2.17
0.442
0.173
8.9
12
34
25
23-17
SFP purification
2023-12-25
2024-01-09
15
14
2.1
2.28
0.467
0.169
8.9
12
34
26
23-01
SFP purification
2023-01-24
2023-02-02
9
13
1.8
2.06
0.401
0.160
8.3
11
32
27
25-15
Letdown
2025-11-05
2025-11-17
12
18
2.4
2.87
0.732
0.132
7.5
11
29
28
24-01
Letdown
2024-02-10
2024-02-21
11
16
2.6
2.81
0.771
0.126
7.4
10
29
29
23-05
Letdown
2023-04-29
2023-05-21
22
19
2.5
2.93
0.810
0.124
7.2
10
28
30
24-04
SFP purification
2024-04-04
2024-04-21
17
9.8
1.5
1.73
0.372
0.119
6.3
8.6
24
31
24-12
Seal injection
2024-11-29
2024-12-08
9
7.3
0.99
1.21
0.273
0.0787
4.3
6.0
17
32
23-09
Seal injection
2023-07-13
2023-07-28
15
3.9
0.6
0.694
0.154
0.0551
2.9
4.0
11
33
25-03
Seal injection
2025-03-17
2025-03-24
7
4.2
0.63
0.689
0.155
0.0523
2.8
3.9
11
34
26-03
Seal injection
2026-02-11
2026-03-01
18
4.6
0.62
0.745
0.185
0.0451
2.4
3.3
9.3
35
25-11
Seal injection
2025-06-25
2025-07-03
8
3.6
0.49
0.546
0.122
0.0362
1.9
2.7
7.4
36
24-02
Seal injection
2024-02-17
2024-03-04
16
2.9
0.41
0.493
0.114
0.0363
1.9
2.6
7.3
37
23-14
Seal injection
2023-10-25
2023-10-28
3
3.1
0.44
0.529
0.131
0.0307
1.7
2.4
6.5
38
25-14
Seal injection
2025-10-12
2025-10-28
16
2.2
0.33
0.367
0.0801
0.0275
1.5
2.0
5.6
39
24-06
Seal injection
2024-07-17
2024-08-02
16
2.7
0.42
0.445
0.111
0.0271
1.4
2.0
5.6
40
23-03
Seal injection
2023-03-02
2023-03-07
5
2
0.27
0.307
0.0665
0.0247
1.3
1.8
4.9
Activities are at removal, before the 1.25 factor. "Calc. 12 in." is unshielded, without the 1.25 factor, for comparison
with the logged reading. Side, lid and bottom are contact dose rates through the final shield with the factor included.
Page 8 of 10

--- page 9 of 10 ---
Weybosset Industries, Inc. | Nuclear Equipment Division
WNE-26-118-C01 Rev A
Spent Filter Cartridge Transfer Cask, shield design
Attachment B. Side contact, line by line
Nuclide
MeV
Yield
Photons/s
Pb μ/ρ
cm²/g
Fe μ/ρ
cm²/g
b Pb
b Fe
B Pb
B Fe
rem/h per
flux
Flux x B
mrem/h
Cr-51
0.32
0.099
5.498e+08
0.35622
0.10611
39.27
1.331
3.038
2.347
8.067e-07
2.42e-13
1.95e-16
Mn-54
0.835
0.9998
1.434e+10
0.08500
0.06558
9.37
0.822
3.231
1.739
1.734e-06
157
0.273
Co-58
0.511
0.298
3.590e+10
0.15652
0.08326
17.25
1.044
2.768
2.025
1.192e-06
0.0887
0.000106
Co-58
0.811
0.9945
1.198e+11
0.08750
0.06654
9.65
0.834
3.227
1.754
1.697e-06
980
1.66
Co-58
0.864
0.0069
8.312e+08
0.08215
0.06447
9.06
0.809
3.233
1.722
1.778e-06
12.7
0.0226
Co-58
1.675
0.0052
6.264e+08
0.04977
0.04636
5.49
0.581
2.966
1.458
2.844e-06
410
1.17
Fe-59
1.099
0.565
1.047e+09
0.06555
0.05713
7.23
0.717
3.166
1.613
2.116e-06
111
0.235
Fe-59
1.292
0.432
8.003e+08
0.05752
0.05262
6.34
0.660
3.058
1.547
2.372e-06
213
0.504
Co-60
1.173
0.9985
7.648e+10
0.06202
0.05526
6.84
0.693
3.121
1.585
2.216e-06
1.21e+04
26.9
Co-60
1.332
0.9998
7.658e+10
0.05639
0.05182
6.22
0.650
3.044
1.536
2.423e-06
2.32e+04
56.2
Zr-95
0.724
0.443
1.230e+09
0.09986
0.07032
11.01
0.882
3.206
1.812
1.559e-06
2.37
0.0037
Zr-95
0.757
0.544
1.510e+09
0.09471
0.06881
10.44
0.863
3.219
1.789
1.612e-06
5.32
0.00857
Nb-95
0.766
0.998
4.153e+09
0.09339
0.06842
10.30
0.858
3.222
1.783
1.626e-06
17.1
0.0277
Ag-110m
0.658
0.943
6.111e+09
0.11185
0.07366
12.33
0.924
3.157
1.865
1.453e-06
2.9
0.00422
Ag-110m
0.678
0.106
6.869e+08
0.10795
0.07260
11.90
0.910
3.175
1.848
1.485e-06
0.515
0.000765
Ag-110m
0.707
0.165
1.069e+09
0.10271
0.07114
11.32
0.892
3.196
1.825
1.531e-06
1.48
0.00226
Ag-110m
0.764
0.222
1.439e+09
0.09368
0.06851
10.33
0.859
3.222
1.784
1.623e-06
5.71
0.00927
Ag-110m
0.818
0.073
4.731e+08
0.08676
0.06625
9.56
0.831
3.228
1.749
1.708e-06
4.22
0.00721
Ag-110m
0.885
0.726
4.705e+09
0.08021
0.06371
8.84
0.799
3.234
1.711
1.810e-06
90.5
0.164
Ag-110m
0.937
0.342
2.216e+09
0.07578
0.06192
8.35
0.777
3.230
1.684
1.887e-06
71.7
0.135
Ag-110m
1.384
0.243
1.575e+09
0.05501
0.05084
6.06
0.638
3.026
1.522
2.490e-06
559
1.39
Ag-110m
1.476
0.04
2.592e+08
0.05277
0.04923
5.82
0.617
2.993
1.499
2.604e-06
119
0.31
Ag-110m
1.505
0.13
8.424e+08
0.05214
0.04875
5.75
0.611
2.984
1.492
2.640e-06
416
1.1
Sb-125
0.428
0.296
1.506e+09
0.20802
0.09089
22.93
1.140
2.777
2.135
1.038e-06
1.07e-05
1.11e-08
Sb-125
0.463
0.105
5.343e+08
0.18297
0.08741
20.17
1.096
2.733
2.087
1.104e-06
6.42e-05
7.08e-08
Sb-125
0.601
0.177
9.007e+08
0.12455
0.07698
13.73
0.965
3.080
1.918
1.362e-06
0.0965
0.000131
Sb-125
0.636
0.112
5.699e+08
0.11646
0.07489
12.84
0.939
3.132
1.885
1.418e-06
0.158
0.000224
Cs-134
0.569
0.154
2.139e+08
0.13450
0.07904
14.83
0.991
3.035
1.951
1.304e-06
0.00719
9.38e-06
Cs-134
0.605
0.976
1.356e+09
0.12358
0.07673
13.62
0.962
3.087
1.914
1.368e-06
0.163
0.000223
Cs-134
0.796
0.855
1.188e+09
0.08923
0.06715
9.84
0.842
3.225
1.763
1.674e-06
7.93
0.0133
Cs-134
0.802
0.087
1.209e+08
0.08848
0.06691
9.75
0.839
3.225
1.759
1.683e-06
0.881
0.00148
Cs-134
1.365
0.03
4.168e+07
0.05551
0.05119
6.12
0.642
3.033
1.527
2.466e-06
14
0.0345
Cs-137
0.662
0.851
5.125e+09
0.11105
0.07345
12.24
0.921
3.161
1.862
1.459e-06
2.67
0.0039
Total
90.14
b and B are for the shortest path (θ = 0). Flux x B is integrated over the 18.5 in. source at 9.875 in. Lines below 0.3
MeV (Fe-59, 0.192 MeV) are dropped.
Page 9 of 10

--- page 10 of 10 ---
Weybosset Industries, Inc. | Nuclear Equipment Division
WNE-26-118-C01 Rev A
Spent Filter Cartridge Transfer Cask, shield design
Attachment C. Working functions (Python 3, NumPy)
# MU, FD, BPb, BFe, LINES: tables from WNE-DS-014 R6
ll=lambda x,X,Y: np.exp(np.interp(np.log(x),np.log(X),np.log(Y)))
def mupb(E): return ll(E,MU[:,0],MU[:,1])*RHO_PB
def mufe(E): return ll(E,MU[:,0],MU[:,2])*RHO_FE
def fd(E): return ll(E,FD[:,0],FD[:,1])
def B(T,E,t):
    E=max(E,.5); X=np.r_[0,mf]; i=min(np.searchsorted(bE,E,side='right')-1,2)
    w=np.log(E/bE[i])/np.log(bE[i+1]/bE[i]); t=np.asarray(t,float)
    def row(k):
        Y=np.r_[1,T[k]]; v=np.interp(t,X,Y)
        return np.where(t>20,Y[-1]+(t-20)*(Y[-1]-Y[-2])/5,v)   # linear extrapolation >20 mfp
    return (1-w)*row(i)+w*row(i+1)
def dose_paths(A,ds,R,tpb,tfe,detail=False):
    tot=0; det=[]
    for n,h,E,y in LINES:
        if not use(E) or A.get(n,0)==0: continue
        mp=mupb(E)*tpb*IN2CM; ms=mufe(E)*tfe*IN2CM
        k=B(BPb,E,mp)*B(BFe,E,ms)*np.exp(-mp-ms)/(4*np.pi*(R*IN2CM)**2)
        phi=A[n]*CI*y*(k*ds).sum(); D=phi*fd(E)*1e3
        tot+=D; det.append((n,E,y,A[n]*CI*y,phi,D))
    return (tot,det) if detail else tot
def gl(a,b,n=200):
    x,w=np.polynomial.legendre.leggauss(n); return (a+b)/2+(b-a)/2*x, w*(b-a)/2
def slab(A,d,tpb,tfe,z1,z2,**k):
    """side: detector at perpendicular distance d, line from z1..z2 rel. to detector"""
    z,w=gl(z1,z2); R=np.hypot(d,z); s=R/d; return dose_paths(A,w/(z2-z1),R,tpb*s,tfe*s,**k)
def axial(A,d,tpb,tfe,L=18.5,**k):
    z,w=gl(d,d+L); o=np.ones_like(z); return dose_paths(A,w/L,z,tpb*o,tfe*o,**k)
# --- ray trace: material 0 void, 1 lead, 2 steel along each ray
def trace(g,S,D,step=.01,mat3=None):
    """S,D arrays (n,3): returns lead, steel inches and R"""
    S=np.atleast_2d(S);D=np.atleast_2d(D); R=np.linalg.norm(D-S,axis=1); n=int(np.ceil(R.max()/step))
    t=(np.arange(n)+.5)/n
    P=S[:,None,:]+(D-S)[:,None,:]*t[None,:,None]
    r=np.hypot(P[...,0],P[...,1]); m=g.mat(r,P[...,2])
    if mat3 is not None: mat3(P,m)
    return (m==1).sum(1)*R/n,(m==2).sum(1)*R/n,R
# --- cask model (in.)
P=dict(R=8.875,Ro=8.5,ri=4.25,rl=4.5,zbp=.5,zfb=3.75,zfl=4.125,zfh=4.25,zpb=27.375,zle=28.0625,zsh=28.125,zll=28.375,z
        t=31.625,tr=.5,rp2=7.0,rp1=4.155,rb2=7.095,rf=8.625,rbc=7.875,xd=3.75,zd=1.75)
Z0B=P['zfl']+.75   # media bottom, cartridge at low side of floor (bottom dose)
Z0T=P['zfh']+.75   # media bottom, cartridge at high side of floor (lid dose)
def geo(allow=.125,gap=.095,boss=False,p=P,shift=0.,floor=None):
    """gap: radial clearance in the r-z plane examined"""
    g=Geo(); H=p['zt']; zf=p['zfl'] if floor is None else floor
    g.add(0,p['R'],0,.5,2); g.add(0,p['Ro'],.5+allow,3.75,1)
    g.add(p['rl'],p['Ro']-allow,3.75-.001,H-.5-allow,1); g.add(0,p['rl'],3.75,zf,2)
    g.add(p['ri'],p['rl'],3.75,p['zle'],2); g.add(p['Ro'],p['R'],0,H,2); g.add(p['rb2'],p['R'],H-.5,H,2)
    g.add(p['ri'],p['rb2']+.25,p['zle']-.375,p['zle'],2); g.add(p['rb2'],p['rb2']+.25,p['zle'],H,2)
    g.add(p['ri'],p['rb2'],p['zle'],H,0)
    if boss: g.add(p['rbc']-.5,p['rbc']+.5,H-1.,H,2)
    r1=p['ri']-gap; r2=p['rb2']-gap
    def lid(r,z,m):
        ch=.25; m[(r>=p['ri'])&(z<p['zle'])&((r-p['ri'])<(z-(p['zle']-ch)))]=0
        def a(ra,rb,z1,z2,k): m[(r>=ra)&(r<rb)&(z>=z1)&(z<z2)]=k
        a(0,r1,p['zpb'],p['zsh']+.01,2); a(0,r2,p['zsh'],H,2); a(0,r2-.25,p['zll'],H-allow,1); a(0,r2-.25,H-allow,H,0)
        a(0,p['rf'],H,H+.5,2)
    g.fn.append(lid); return g
DR=dict(phi=30.,zi=4.436,Q=(6.75,0.,1.875),zo=1.75,ro=.42,ri=.311,rin=4.25)
def legs(d=DR,p=P):
    f=np.radians(d['phi']); a=np.array([d['rin']*np.cos(f),d['rin']*np.sin(f),d['zi']]); q=np.array(d['Q'],float); 
        o=np.array([p['R'],0,d['zo']])
    return a,q,o
def mkdrain(d=DR,p=P):
    a,q,o=legs(d,p)
    def f(P3,m):
        x=P3; r=np.hypot(x[...,0],x[...,1]); out=r>=p['ri']; near=out&(x[...,2]<7)&(x[...,0]>1)
        X=x[near]; mm=m[near]
        def dist(u,v):
            w=v-u; L=np.linalg.norm(w); w=w/L; t=(X-u)@w; tt=np.clip(t,0,L); return 
        np.linalg.norm(X-(u+tt[:,None]*w),axis=1)
        u0=a-(q-a)/np.linalg.norm(q-a)*1.5
        dm=np.minimum(dist(u0,q),dist(q,o+np.array([1.,0,0])*0))
        st=(dm<d['ro']); vo=(dm<d['ri'])
        mm[st]=np.where(mm[st]>0,2,0); mm[vo]=0; m[near]=mm
    return f
def dose(g,D,z0,n=80,step=.01,d3=None,off=0.,A=A,detail=False):
    z,w=gl(z0,z0+18.5,n); S=np.c_[0*z+off,0*z,z]; pb,fe,R=trace(g,S,np.tile(np.array(D,float),(n,1)),step,d3)
    return dose_paths(A,w/18.5,R,pb,fe,detail)
Page 10 of 10
```

## WNE-26-118-D01\_RevA\_General\_Arrangement.dxf

[Open the file](output/WNE-26-118-D01_RevA_General_Arrangement.dxf) · CAD drawing (DXF), 243 KB

```
Drawing with 799 objects on the layers 0, Defpoints, BORDER, TITLE, STEEL, LEAD, HATCH, HIDDEN, CENTER, DIM, TEXT, PHANTOM
Text in the drawing:
4
4
3
3
2
2
A
A
B
B
WEYBOSSET INDUSTRIES, INC.
NUCLEAR EQUIPMENT DIVISION   PROVIDENCE, RI
TITLE
DRAWN
DATE
CHECKED
DATE
ENGINEER
DATE
APPROVED
DATE
DRAWING NO.
REV
SIZE  B
SCALE
SHEET     OF
UNLESS OTHERWISE NOTED: DIMENSIONS IN INCHES. TOLERANCES:
FRACTIONS ±1/16   .XX ±.03   .XXX ±.010   ANGLES ±1°
THIRD ANGLE PROJECTION.  DO NOT SCALE.
REV
DESCRIPTION
DATE
BY / APPR
WNE-FMT-B  REV 4
SPENT FILTER CARTRIDGE TRANSFER CASK, SN-FTC-01
GENERAL ARRANGEMENT
CUSTOMER: LONG SOUND NUCLEAR, SACHEM NECK UNIT 1.  SPEC SN-SPEC-RW-231 R1
A. MENDEZ
04/14/26
A. MENDEZ
04/14/26
WNE-26-118-D01
A
1:5
1
2
A
FOR CUSTOMER REVIEW AND QUOTATION
04/14/2026
AM /
NOT FOR FABRICATION
PX-629
CARTRIDGE
(REF)
CG
16
16
11
15
12
10
2
6
7
8
3
4
5
13
14
18
1
9
SECTION A-A
SCALE 1:5.  LEFT HALF AT 270°, RIGHT HALF AT 0°
DRAIN LINE SHOWN DEVELOPED. SEE DETAIL C AND VIEW D, SHEET 2.
ITEMS 16 AND 18 (PHANTOM): LOCATION AND SPACE ENVELOPE ONLY. SEE NOTE 2.
0°
(CART
HANDLE)
90°
270°
180°
Ø17 1/4
LID
4X 1/2-13 UNC
CAPTIVE, ON
15 3/4 B.C.
17
18
9
A
A
PLAN, LID ON
SCALE 1:5
SN-FTC-01
EMPTY WT ____ lb
ONSITE USE ONLY
CART RING
REF
MARKING,
NOTE 9
VIEW FROM 0°
SCALE 1:12
PARTS LIST
ITEM
QTY
DESCRIPTION
ASTM
WT lb
1
1
BASE PLATE, 1/2 PL x Ø17 3/4
A240 TYPE 304L
36
2
1
SHELL, 3/8 PL, Ø17 3/4 O.D. x 30 5/8
A240 TYPE 304L
182
3
1
TOP RING, 1/2 PL, Ø17 3/4 x Ø14.19
A240 TYPE 304L
13
4
1
COUNTERBORE WALL, 1/4 PL, Ø14.19 I.D.
A240 TYPE 304L
10
5
1
MOUTH RING, 3/8 PL, Ø14.69 x Ø8.50
A240 TYPE 304L
12
6
1
CAVITY LINER, 1/4 PL, Ø8.50 I.D.
A240 TYPE 304L
47
7
1
CAVITY FLOOR, 1/2 PL x Ø9, MACHINED
A240 TYPE 304L
8.1
8
1
DRAIN LINE, 1/2 PIPE SCH 40, BENT
A312 TP304L
0.9
9
1
1/2 NPT HALF COUPLING, 3000 lb, AND PLUG
A182 F304L
IN 8
10
1
BODY LEAD, POURED
B29 LEAD
1,985
11
1
LID TOP PLATE, 1/2 PL x Ø17 1/4
A240 TYPE 304L
34
12
1
LID SHELL, 1/4 PL, Ø14.00 O.D.
A240 TYPE 304L
10
13
1
PLUG SHOULDER PLATE, 1/4 PL x Ø14.00
A240 TYPE 304L
11
14
1
PILOT PLATE, 3/4 PL x Ø8.31
A240 TYPE 304L
12
15
1
LID LEAD, POURED
B29 LEAD
191
16
1
LID BAIL, Ø3/4 BAR (ENVELOPE)
A276 TYPE 304L
4.0
17
4
CAPTIVE BOLT, 1/2-13 UNC x 1 1/8
A193 GR B8
1.0
18
2
LIFTING LUG (ENVELOPE)
A240 TYPE 304L
20
19
4
BOLT BOSS, Ø1 x 1 LG (IN ITEM 3)
A276 TYPE 304L
0.7
WEIGHT AND CENTER OF GRAVITY
WEIGHTS, CALCULATED
lb
CG ABOVE BASE
BODY WITHOUT LID
2,310
14.5
LID, WITH BAIL AND BOLTS
260
30.1
CASK EMPTY, LID ON
2,580
16.1
CARTRIDGE 38 + WATER 1 QT (2)
40
-
CASK LOADED
2,620
16.0
STATION RIGGING
85
-
TOTAL ON THE HOOK (LIMIT 2,900)
2,700
-
SHIELDING
LEAD THICKNESS (CALC WNE-26-118-C01)
NOMINAL
MIN, SCANNED
SIDE
4
3 7/8
BOTTOM
3 1/4
3 1/8
LID
3 1/4
3 1/8
4
4
3
3
2
2
A
A
B
B
WEYBOSSET INDUSTRIES, INC.
NUCLEAR EQUIPMENT DIVISION   PROVIDENCE, RI
TITLE
DRAWN
DATE
CHECKED
DATE
ENGINEER
DATE
APPROVED
DATE
DRAWING NO.
REV
SIZE  B
SCALE
SHEET     OF
UNLESS OTHERWISE NOTED: DIMENSIONS IN INCHES. TOLERANCES:
FRACTIONS ±1/16   .XX ±.03   .XXX ±.010   ANGLES ±1°
THIRD ANGLE PROJECTION.  DO NOT SCALE.
REV
DESCRIPTION
DATE
BY / APPR
WNE-FMT-B  REV 4
SPENT FILTER CARTRIDGE TRANSFER CASK, SN-FTC-01
GENERAL ARRANGEMENT - LID JOINT, DRAIN AND NOTES
CUSTOMER: LONG SOUND NUCLEAR, SACHEM NECK UNIT 1.  SPEC SN-SPEC-RW-231 R1
A. MENDEZ
04/14/26
A. MENDEZ
04/14/26
WNE-26-118-D01
A
NOTED
2
2
A
FOR CUSTOMER REVIEW AND QUOTATION
04/14/2026
AM /
NOT FOR FABRICATION
PLUG Ø14.00 +0/-.03
1/4 WALL
Ø14.19
+.03/-0
PILOT Ø8.31 +0/-.03, 1/8 x 45° CHAMFER
MOUTH Ø8.50 +.03/-0, 1/4 x 45° CHAMFER
1/16 GAP
3/8 MOUTH
RING
CAPTIVE BOLT, 1/2-13 UNC, 4X.
SHANK NECKED TO .40, THREAD
RETAINED IN TAPPED LID HOLE
ITEM 19 BOSS
Ø1 x 1 LG
TAP 3/4 DP
LID LEAD

LID SEATS HERE, METAL TO METAL
DETAIL B - LID JOINT
SCALE 1:1.  BOLT SHOWN ROTATED INTO SECTION. RADIAL CLEARANCE 1/8 MAX AT BOTH STEPS.
1/2 PIPE SCH 40
INLET
FLUSH
DETAIL C - DRAIN, DEVELOPED
SCALE 1:2.  ELEVATIONS FROM UNDERSIDE OF BASE.
30°
45° BEND (TRUE),
R 2 C.L.
INLET AND FLOOR LOW POINT AT 30°
0°
VIEW D - DRAIN, PLAN
SCALE 1:3
NOTES
1. THIS DRAWING IS FOR REVIEW AND FIRM QUOTATION. FABRICATION DRAWINGS FOLLOW
   ACCEPTANCE OF THE ARRANGEMENT.
2. ITEMS 16 AND 18: LOCATION AND SPACE ENVELOPE ONLY. WEYBOSSET STRUCTURAL GROUP SIZES
   THE BAIL, LUGS AND WELDS. QUOTE THESE AS A SEPARATE LINE. LUGS AT 90° AND 270°,
   24 MAX ACROSS, BELOW THE LID. WEIGHTS SHOWN INCLUDE 20 lb LUGS AND 4 lb BAIL.
3. LEAD: ASTM B29 CHEMICAL-COPPER OR PURE LEAD, POURED, ONE HEAT WHERE POSSIBLE. SUBMIT
   POUR PROCEDURE. FILL ALL VOIDS; SEAL-WELD POUR AND VENT PORTS FLUSH WITH 304L PLUGS.
4. GAMMA SCAN SIDE, BOTTOM AND LID AFTER COOLING. REJECT ANY POINT BELOW THE MINIMUM LEAD
   ON SHEET 1. OUTSIDE DIMENSIONS STAY AT NOMINAL.
5. ALL LEAD FULLY ENCLOSED. SHELL AND LINER SEAMS FULL PENETRATION. PLATE-TO-SHELL JOINTS
   CONTINUOUS AND LEAK TIGHT. LIQUID PENETRANT EXAMINE FINAL PASSES. WELD SIZES ON
   FABRICATION DRAWINGS.
6. CAVITY: ALL WELDS GROUND SMOOTH, NO CREVICES, 63 MICROINCH Ra. OUTSIDE 125 MICROINCH Ra.
   NO PAINT.
NOTES (CONTINUED)
7. CAVITY FLOOR: MACHINE THE TOP FACE TO FALL 1/8 IN. ACROSS THE CAVITY TO THE DRAIN INLET AT
   30°. THICKNESS 3/8 MIN AT THE INLET. CLEAR HEIGHT 23.0 MIN FROM THE HIGH SIDE, LID ON.
8. DRAIN: BEND AS SHOWN. DO NOT STRAIGHTEN OR RE-ROUTE; THE OFFSET IS PART OF THE SHIELDING.
   LEAK TEST CAVITY AND DRAIN WITH WATER, NO LEAKAGE IN 30 MIN.
9. ENGRAVE OR ETCH ON THE SHELL: "SN-FTC-01", EMPTY WEIGHT AS WEIGHED, "ONSITE USE ONLY".
10. NOTHING PROJECTS BELOW THE BASE. NO PROJECTION IN THE LOWER 8 IN. EXCEPT THE DRAIN AT 0°.
11. WEIGH THE FINISHED CASK AND LID. EMPTY WEIGHT 2,770 lb MAX.
12. NON-SAFETY RELATED, AUGMENTED QUALITY. ONSITE EQUIPMENT, NOT A 10 CFR 71 PACKAGE.
INTERFACE (SN-SK-RW-0892 R0)
THIS CASK
LIMIT
CASK O.D.
17 3/4
19 MAX
HEIGHT TO MOUTH, LID OFF
31 5/8
36 MAX
HEIGHT OVER LID BAIL
35 5/8
40 MAX
CLEARANCE IN 19 1/2 I.D. CART RING
7/8 RADIAL
-
DRAIN CENTERLINE ABOVE BASE
1 3/4
1 1/2 TO 5
DRAIN PROJECTION FROM SHELL
1 1/2 MAX
2 MAX
WIDTH ACROSS LUGS
23
24 MAX
LOADED CASK ON CART, lb
2,620
3,500 MAX
LOAD ON HOOK, lb
2,700
2,900 MAX
```

## WNE-26-118-D01\_RevA\_General\_Arrangement.pdf

[Open the file](output/WNE-26-118-D01_RevA_General_Arrangement.pdf) · PDF, 880 KB

2 drawn or scanned pages (880 KB).
