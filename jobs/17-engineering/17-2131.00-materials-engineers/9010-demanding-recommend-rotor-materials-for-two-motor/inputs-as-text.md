# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 0231-400\_rotor\_assemblies.pdf

[Open the file](inputs/0231-400_rotor_assemblies.pdf) · PDF, 36 KB

```
--- page 1 of 2 ---
CL
28 bars, section 62 mm²
170 core
16
8
14
1
2
3
4
5
6
HSK end
KMS-4524 ROTOR ASSEMBLY, HALF SECTION (Option A shown)
Ø118
Ø106
Ø92
Ø84
Ø70
OPTION A: end ring with retaining ring
Ø118
Ø92
Ø84
Ø70
OPTION B: full-section end ring
Item
Part
Material
1
Shaft
see BOM
2
Core laminations
see BOM
3
Cage bar
see BOM
4
End ring
see BOM
5
Retaining ring (A only)
see BOM
6
Balance ring
see BOM
Fit (interference on diameter, mm)
Item 5 on item 4
0.10 to 0.13
Item 6 on item 1
0.060 to 0.085
KISHWAUKEE MOTOR SPINDLE CO.
ROCKFORD, ILLINOIS
Title
KMS-4524 rotor assembly
Drawing
0231-400   Sheet 1 of 2
Rev
B, preliminary
Drawn
D. Wood, December 8, 2026
Scale
Not to scale
NOTES
1. Dimensions in millimeters. Finished sizes after op 80 of PR-207.
2. Maximum speed 24,000 rpm. Design to DS-014.
3. Core OD, core length, slot count and bar section are released. Do not change.
4. Bar ends are stepped down to pass under item 5 in Option A.
5. End ring and retaining ring may lengthen together. Keep 4 mm to item 6.
6. Shrink tooling for items 5 and 6 is cut to the fits shown.
7. Overspeed per DS-014 before balance.

--- page 2 of 2 ---
CL
22 bars, section 26 mm²
105 core
11
5
10
1
2
3
4
5
6
HSK end
KMS-1540 ROTOR ASSEMBLY, HALF SECTION (Option A shown)
Ø61
Ø53.6
Ø50
Ø43
Ø36
OPTION A: end ring with retaining ring
Ø61
Ø50
Ø43
Ø36
OPTION B: full-section end ring
Item
Part
Material
1
Shaft
see BOM
2
Core laminations
see BOM
3
Cage bar
see BOM
4
End ring
see BOM
5
Retaining ring (A only)
see BOM
6
Balance ring
see BOM
Fit (interference on diameter, mm)
Item 5 on item 4
0.055 to 0.075
Item 6 on item 1
0.030 to 0.045
KISHWAUKEE MOTOR SPINDLE CO.
ROCKFORD, ILLINOIS
Title
KMS-1540 rotor assembly
Drawing
0231-400   Sheet 2 of 2
Rev
B, preliminary
Drawn
D. Wood, December 8, 2026
Scale
Not to scale
NOTES
1. Dimensions in millimeters. Finished sizes after op 80 of PR-207.
2. Maximum speed 40,000 rpm. Design to DS-014.
3. Core OD, core length, slot count and bar section are released. Do not change.
4. Bar ends are stepped down to pass under item 5 in Option A.
5. End ring and retaining ring may lengthen together. Keep 4 mm to item 6.
6. Shrink tooling for items 5 and 6 is cut to the fits shown.
7. Overspeed per DS-014 before balance.
```

## DN-0231-3\_shaft\_core\_calcs.pdf

[Open the file](inputs/DN-0231-3_shaft_core_calcs.pdf) · PDF, 4 KB

```
Kishwaukee Motor Spindle Co., Rockford, Illinois   DN-0231-3   December 8, 2026
Page 1
Design Note DN-0231-3: Shaft, Core and Balance Ring Checks
Dylan Wood, December 8, 2026. For PRD-0231 Rev B. Working note, not checked.
1. Critical speed
Beam model, shaft on front and rear bearing stiffness from the supplier. The core and cage count as mass only; the
stack adds no bending stiffness. The first bending mode is governed by shaft flexure.
KMS-4524
KMS-1540
Shaft material on BOM
Maraging C300
8620H
Shaft mass in model
9.30 kg
2.45 kg
Total rotor mass in model
21.1 kg
4.6 kg
Modulus and density in model
205 GPa, 7.85 (library "steel")
205 GPa, 7.85 (library "steel")
First bending
29,300 rpm
50,400 rpm
Maximum speed
24,000 rpm
40,000 rpm
Margin
22.1%
26.0%
KMS-4524 is the tight one, so I put C300 on the BOM to make the shaft as stiff as possible. Shaft bore and outside
diameters are fixed by the drawbar and bearings.
2. Core lamination stress
Plane stress finite element model of one slot pitch, copper bar load and shrink fit to shaft included. Run at maximum
speed, 165 °C, peak von Mises at the slot bridge.
KMS-4524
KMS-1540
Speed in model
24,000 rpm
40,000 rpm
Peak stress
152 MPa
148 MPa
M-19 yield, Norvik sheet
358 MPa
358 MPa
Ratio
2.4
2.4
NK-560 HS yield, Norvik sheet
560 MPa
560 MPa
Ratio
3.7
3.8
The shrink fit share is small, under 10 MPa, so stress goes with speed squared. Norvik says NK-560 HS would give us
room to go faster later. It also comes with lower loss than M-19 and the KMS-1540 stator sees 1,333 Hz. I am inclined
to take it if you agree.
3. Balance rings
Copied from KMS-2218: 7075-T651, shrunk on shaft. About 300 of those are in the field since 2017 with no loose
rings. KMS-2218 runs 18,000 rpm, 60 mm shaft, 95 °C rotor, 0.090 mm smallest fit.
4. Retaining rings
Not analyzed yet. 4340 at 38-42 HRC has over 1,000 MPa yield, so strength is not going to be a problem.
5. Axial room
End ring length can grow if it helps. Keep 4 mm between the end ring and the balance ring. The gap is 8 mm on
KMS-4524 and 5 mm on KMS-1540. Retaining ring follows the end ring length.
```

## DS-014\_RevD\_rotating\_parts.pdf

[Open the file](inputs/DS-014_RevD_rotating_parts.pdf) · PDF, 4 KB

```
Kishwaukee Motor Spindle Co., Rockford, Illinois   DS-014 Rev D   March 14, 2024
Page 1
DS-014 Design Standard: Rotating Parts
Rev D, March 14, 2024. Approved: F. Hughes, C. Pruitt
1. Scope
All parts of motor spindle rotors with a rim speed over 60 m/s. Test rotors and customer returns are included.
2. Speeds
2.1 Maximum speed is the highest speed on the nameplate.
2.2 Overspeed is 1.20 times maximum speed. Every production rotor is spun to overspeed for two minutes at room
temperature before balance. A hot overspeed is possible in service through a drive fault.
3. Strength
3.1 At overspeed, the highest hoop stress in a ring shall not exceed the yield strength divided by 1.25. For laminations,
use the highest von Mises stress.
3.2 Check at 20 °C and at the highest continuous rotor temperature of the design. Use yield strength at that
temperature.
3.3 Use guaranteed minimum yield (0.2% offset). Typical values are not accepted.
3.4 Single ring, plane stress, bore radius a, outer radius b, density ρ, angular speed ω, Poisson ratio ν:
   Hoop stress at bore = (ρω²/4) [ (3+ν) b² + (1−ν) a² ]
   Hoop stress at outside = (ρω²/4) [ (1−ν) b² + (3+ν) a² ]
3.5 End rings are treated as plain rings. The bars add stiffness and mass that roughly cancel; ignore both.
4. Shrunk parts
4.1 Where one ring is shrunk on another, treat the pair as two rotating rings with a common pressure. Include the fit,
growth from speed and growth from temperature. Both rings must meet 3.1.
4.2 Check the pair at rest as well as at overspeed, cold and hot, at smallest and largest fit. At rest the inner ring is in
compression; 3.1 applies to the size of the stress.
4.3 Any shrunk part must still have interference at overspeed, at the temperatures in 3.2, at the smallest fit on the
drawing.
5. Critical speed
5.1 First bending critical speed shall be at least 20% above maximum speed, calculated with the modulus and density
of the material on the drawing.
6. Temperature and life
6.1 Parts are designed for 20,000 hours at the highest continuous rotor temperature unless the requirements
document says otherwise.
7. Records
7.1 Material certificates for end rings, retaining rings and shafts are kept with the spindle serial number for 15 years.
Revisions
Rev
Date
Change
B
June 2, 2015
Overspeed changed from 1.25 to 1.20
C
May 20, 2019
Added section 4
D
March 14, 2024
Added 4.3 after loose encoder hub on S/N 2218-0461. Carrier comments included.
```

## FW\_RE\_4524-1540\_rotor\_materials.eml

[Open the file](inputs/FW_RE_4524-1540_rotor_materials.eml) · email, 3 KB

```
From: Dylan Wood <dwood@kishmotorspindle.com>
To: Emily Henderson <ehenderson@kishmotorspindle.com>
Cc: Cynthia Pruitt <cpruitt@kishmotorspindle.com>
Date: Fri, 11 Dec 2026 16:48:10 -0600
Subject: FW: RE: 4524/1540 rotor materials

Emily,

Thread below so you have it in one place. Heather's quotes, Jesse's numbers and my note are in the folder.

Drawing is 0231-400, sheets 1 and 2. Fits on it are fixed, the shrink tooling is cut. Ring lengths can move a little, see my note.

Dylan

-----Original Message-----
From: Frances Hughes
Sent: Friday, December 11, 2026 2:05 PM
To: Dylan Wood; Cynthia Pruitt
Cc: Tiffany Dean
Subject: RE: 4524/1540 rotor materials

I would still like one bill of materials for both. We have eleven copper items in the crib now and use four of them. If the two sizes have to differ, tell me where and why and I will live with it.

Frances

-----Original Message-----
From: Tiffany Dean
Sent: Friday, December 11, 2026 11:31 AM
To: Dylan Wood
Cc: Frances Hughes; Cynthia Pruitt
Subject: RE: 4524/1540 rotor materials

Hallbrook Aerostructures is holding a cell open for the 4524 on May 4. If we slip past May they go with the Swiss unit. The 1540 customer is easier, a couple of weeks would not hurt.

Tiffany

-----Original Message-----
From: Heather Marquez
Sent: Friday, December 11, 2026 10:12 AM
To: Dylan Wood
Cc: Jesse Garcia; Joe Ferguson
Subject: RE: 4524/1540 rotor materials

Quotes attached. Midland has C15715 in 4.5 inch round on the floor, ships in a week. The LOX version of the same size is 22 weeks. Same strength table and same conductivity, and it is $3 a pound less. I can put a hold on it Monday.

The C110 on the shelf is 900 lb, so that covers the bars for the first two years if we use it.

Heather

-----Original Message-----
From: Joe Ferguson
Sent: Thursday, December 10, 2026 3:40 PM
To: Dylan Wood
Cc: Jesse Garcia; Heather Marquez
Subject: RE: 4524/1540 rotor materials

Everything new goes through F-3. I am not going back to hand brazing 56 joints a rotor. Filler stays BAg-8, that is what we qualified. The shaft, retaining rings and balance rings go on after the furnace so you can use what you like there.

Joe

-----Original Message-----
From: Jesse Garcia
Sent: Thursday, December 10, 2026 9:22 AM
To: Dylan Wood
Cc: Joe Ferguson; Heather Marquez
Subject: RE: 4524/1540 rotor materials

Plan materials put the 4524 at about 682 W and 176 C, the 1540 at 333 W and 166 C. Both over. The temperature numbers are from the bearing people and I can not move them. The watts are mine. I used them to size the chiller, which comes in steps of 250 W for the whole spindle and is not ordered yet.

Jesse

-----Original Message-----
From: Dylan Wood
Sent: Wednesday, December 9, 2026 4:55 PM
To: Jesse Garcia; Joe Ferguson; Heather Marquez
Cc: Tiffany Dean; Frances Hughes; Cynthia Pruitt
Subject: 4524/1540 rotor materials

All,

BOM Rev B is out. Most of it carries over from the 2218. For the end rings I went with C18150 TH04. Alejandra's test in 2023 showed it holds 380 MPa after brazing, so it is the strongest copper we have data on that still conducts. If that is enough strength we could drop the retaining ring on both sizes (Option B) and save two parts.

Send me problems by Friday.

Dylan
```

## KMS\_rotor\_BOM\_RevB.xlsx

[Open the file](inputs/KMS_rotor_BOM_RevB.xlsx) · Excel workbook, 10 KB

**Sheet: KMS-4524**

| KMS-4524-400 rotor assembly, preliminary BOM Rev B |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Preliminary. Per rotor assembly. Blank allowance for turned rings: finished length + 3 mm saw kerf + 2 mm facing. |   |   |   |   |   |   |   |   |   |   |
| Item | Part | Qty | Plan material and condition | Finished size (mm) | Blank size | Blank wt, each (lb) | Finished mass, total (kg) | Price (\$/lb) | Ext. cost (\$) | Designer note |
| 1 | Shaft | 1 | Maraging C300, aged, nitrided taper | Dwg 4524-401 | 3.625 in dia x 20.5 in round | 61.9 | 9.6 | 27 | 1671.3 | Highest strength steel we can buy. Chosen for stiffness at 24,000 rpm, see DN-0231-3. |
| 2 | Core laminations | 1 | M-19, 0.35 mm, C-3 coating | OD 118, ID 70, stack 170, 28 slots | 125 mm square sheets, 97% stacking | 43.4 | 6.75 | 2.35 | 101.99 | Same as KMS-2218. Norvik is pushing NK-560 HS as a step up, 560 MPa yield. Open. |
| 3 | Cage bars | 28 | C11000, H04 | Profile 62 mm2 x 202 long | Drawn profile bar, cut to 207 mm, 8% scrap | 0.273 | 3.14 | 7.8 | 59.62 | On the shelf from a cancelled order, 900 lb. Best conductivity per dollar. |
| 4 | End ring (Option A shown) | 2 | C18150, TH04 | OD 106, ID 84, length 16 | 4.5 in dia round x 21 mm | 4.22 | 0.93 | 19 | 160.36 | KMS-2218 used C18150 and brazed coupons held 380 MPa yield, see TR-23-041. |
| 5 | Retaining ring (Option A only) | 2 | 4340, Q&amp;T 38-42 HRC | OD 118, ID 106, length 16 | 4.75 in dia round x 21 mm | 4.15 | 0.53 | 2.1 | 17.43 | Strong and cheap, in stock. |
| 6 | Balance ring | 2 | 7075-T651 | OD 92, ID 70, length 14 | 3.75 in dia round x 19 mm | 0.84 | 0.22 | 6.5 | 10.92 | Same as KMS-2218. Light, drills well. |
| 7 | Filler metal | a/r | BAg-8 foil and wire | per PR-207 |   |   |   |   |   | Not in cost target. |
| 8 | Balance screws, pins | a/r | Stock |   |   |   | 0.22 |   |   | Not in cost target. |
|   | Total |   |   |   |   |   | 21.39 |   | 2021.62 |   |
|   | Full-section ring (Option B): OD 118, ID 84, length 16. Item 5 deleted. |   |   |   |   |   |   |   |   |   |
|   | Blank weights use density of the plan material. |   |   |   |   |   |   |   |   |   |

**Sheet: KMS-1540**

| KMS-1540-400 rotor assembly, preliminary BOM Rev B |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Preliminary. Per rotor assembly. Blank allowance for turned rings: finished length + 3 mm saw kerf + 2 mm facing. |   |   |   |   |   |   |   |   |   |   |
| Item | Part | Qty | Plan material and condition | Finished size (mm) | Blank size | Blank wt, each (lb) | Finished mass, total (kg) | Price (\$/lb) | Ext. cost (\$) | Designer note |
| 1 | Shaft | 1 | 8620H, carburized, 58-62 HRC | Dwg 1540-401 | 2.25 in dia x 13 in round | 14.7 | 2.45 | 1.55 | 22.79 | Critical speed margin is comfortable on this size, so kept our usual steel. |
| 2 | Core laminations | 1 | M-19, 0.35 mm, C-3 coating | OD 61, ID 36, stack 105, 22 slots | 68 mm square sheets, 97% stacking | 7.9 | 1.04 | 2.35 | 18.57 | Open, as KMS-4524. |
| 3 | Cage bars | 22 | C11000, H04 | Profile 26 mm2 x 127 long | Drawn profile bar, cut to 132 mm, 8% scrap | 0.073 | 0.65 | 7.8 | 12.53 | Would need redraw from shelf stock. Drawer says no problem. |
| 4 | End ring (Option A shown) | 2 | C18150, TH04 | OD 53.6, ID 43, length 11 | 2.5 in dia round x 16 mm | 0.99 | 0.16 | 18 | 35.64 | As KMS-4524. |
| 5 | Retaining ring (Option A only) | 2 | 4340, Q&amp;T 38-42 HRC | OD 61, ID 53.6, length 11 | 2.5 in dia round x 16 mm | 0.88 | 0.12 | 2.1 | 3.7 | As KMS-4524. |
| 6 | Balance ring | 2 | 7075-T651 | OD 50, ID 36, length 10 | 2.125 in dia round x 15 mm | 0.21 | 0.05 | 6.8 | 2.86 | As KMS-4524. |
| 7 | Filler metal | a/r | BAg-8 foil and wire | per PR-207 |   |   |   |   |   | Not in cost target. |
| 8 | Balance screws, pins | a/r | Stock |   |   |   | 0.06 |   |   | Not in cost target. |
|   | Total |   |   |   |   |   | 4.53 |   | 96.09 |   |
|   | Full-section ring (Option B): OD 61, ID 43, length 11. Item 5 deleted. |   |   |   |   |   |   |   |   |   |
|   | Blank weights use density of the plan material. |   |   |   |   |   |   |   |   |   |

## MCA\_copper\_alloys\_data\_2026.pdf

[Open the file](inputs/MCA_copper_alloys_data_2026.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Midland Conductive Alloys, Elgin, Illinois   Data book CU-26   Values are minimums unless marked typical
Page 1
Midland Conductive Alloys: High Conductivity Copper Data Book
CU-26
Pages supplied for Kishwaukee Motor Spindle, quotes MCA-77412, 77430, 77431. Conductivity at 20 °C. Strength
tested at temperature after 1 h soak. 1 ksi = 6.895 MPa.
1. Composition and physical properties
Alloy
Nominal composition (wt %)
Density
(g/cm3)
IACS min
(%)
Modulus
(GPa)
Poisson
CTE 20-200
°C (1e-6/°C)
C10100
Cu 99.99, O 0.0005 max
8.94
101
117
0.34
17.0
C11000
Cu 99.90, O 0.02 to 0.04
8.94
100
117
0.34
17.0
C18150
Cu, Cr 0.5 to 1.5, Zr 0.05 to 0.25
8.89
80
128
0.34
17.0
C17510
Cu, Ni 1.4 to 2.2, Be 0.2 to 0.6
8.80
48
132
0.30
17.6
C15715
Cu, Al2O3 0.3, O 0.04 max*
8.90
92
130
0.34
16.6
C15715 LOX
Cu, Al2O3 0.3, B 0.02, O 0.002 max*
8.90
92
130
0.34
16.6
C15725 LOX
Cu, Al2O3 0.5, B 0.02, O 0.002 max*
8.86
87
130
0.34
16.6
C15760 LOX
Cu, Al2O3 1.1, B 0.03, O 0.002 max*
8.81
78
130
0.34
16.6
* Oxygen other than that held in Al2O3.
2. Yield strength, 0.2% offset, minimum (MPa)
Alloy and temper
Form and section
20 °C
150 °C
200 °C
Tensile 20
°C
Elong.
(%)
C10100, H04
Bar to 0.5 in
275
245
205
310
14
C10100, O60
Bar to 0.5 in
69
62
58
220
45
C11000, H04
Bar to 0.5 in
275
240
195
310
14
C18150, TH04
Round to 2.5 in
380
345
330
430
14
C18150, TH04
Round over 2.5 to 5 in
310
285
272
380
15
C17510, TH04
Round to 5 in
655
610
590
760
9
C15715 and C15715 LOX
Round to 2.5 in
290
250
232
365
20
C15715 and C15715 LOX
Round over 2.5 to 5 in
240
210
196
345
20
C15715 LOX
Plate 0.5 to 1.5 in, in plane
255
222
208
350
18
C15725 LOX
Round to 2.5 in
340
295
272
410
18
C15725 LOX
Round over 2.5 to 5 in
290
255
238
385
18
C15760 LOX
Round to 2.5 in
400
350
325
470
12
3. Temper notes
C18150 TH04. Solution treated at 980 °C and water quenched, cold worked, aged 475 °C for 3 h. Softening
temperature 500 °C (1 h, 15% hardness loss).
C17510 TH04. Solution treated at 925 °C and water quenched, cold worked, aged 480 °C for 2 h. Contains beryllium;
see safety data sheet SDS-175.
C157xx. Extruded or hot rolled from internally oxidized powder. Not heat treatable. Minimums above still apply after 1
h at 900 °C.
C10100, C11000. H04 is cold drawn. O60 is annealed.
4. Forms
C157xx rounds 0.25 to 6 in, except C15760 which is limited to 2.5 in. Plate to 1.5 in. LOX grades are made to order
except where stock is quoted.
5. Machining and finish

--- page 2 of 2 ---
Midland Conductive Alloys, Elgin, Illinois   Data book CU-26   Values are minimums unless marked typical
Page 2
All alloys turn with sharp carbide and flood coolant. C157xx machines like C18150. Remove extrusion skin, 0.3 mm on
radius minimum, before inspection.
```

## PR-207\_RevC\_cage\_furnace\_braze.pdf

[Open the file](inputs/PR-207_RevC_cage_furnace_braze.pdf) · PDF, 4 KB

```
Kishwaukee Motor Spindle Co., Rockford, Illinois   PR-207 Rev C   September 9, 2026
Page 1
PR-207 Process Route: Rotor Cage Furnace Braze
Rev C, September 9, 2026. J. Ferguson. Applies to KMS-2230, KMS-4524, KMS-1540. Replaces hand induction
brazing (PR-112) for all new rotors.
Equipment
Muffle belt furnace F-3, commissioned July 2026. Dissociated ammonia atmosphere, 75% hydrogen and 25%
nitrogen, dew point −40 °C or better. Nine-point survey passed August 21, 2026, ±5 °C.
Sequence
Op
Operation
Detail
Where
10
Receive laminations
Laser cut, deburred. Check count and stack height.
Core bench
20
Stack core
Stack on mandrel, skew key, clamp 1.0 MPa.
Core bench
30
Clean bars and rings
Alkaline clean, citric dip, rinse, dry. Cotton gloves after this.
Wash line
40
Load cage
Bars through slots. BAg-8 foil 0.10 mm at each bar to ring joint, wire ring at
fillet. End rings on, weights on. No flux.
Core bench
50
Furnace braze
Complete cage and core, one pass. See profile below.
F-3
60
Inspect
Visual, then ultrasonic on each joint. 90% bond minimum.
Quality
70
Rough turn
Core OD and end rings. Leave 0.3 mm on fit diameters.
Lathe 4
80
Finish turn end rings
To drawing.
Lathe 4
90
Fit retaining rings
Option A only. Heat ring to 350 °C, drop on.
Assembly
100
Shrink rotor to shaft
Rotor to 220 °C, shaft at room temperature. Shaft arrives finished.
Assembly
110
Fit balance rings
Heat ring to 200 °C, or cool shaft as needed.
Assembly
120
Overspeed
DS-014 2.2
Spin pit
130
Balance
G0.4
Balance
Furnace profile, op 50 (thermocouple in end ring)
Segment
KMS-4524
KMS-1540
Heat to 720 °C
34 min
19 min
Above 700 °C
26 min
17 min
Peak
815 °C ± 8
815 °C ± 8
At peak
8 min
6 min
Cool 800 to 300 °C
about 20 °C/min, muffle cooling zone
about 28 °C/min
Unload
below 90 °C
below 90 °C
Notes
1. Filler is fixed at BAg-8 for all rotors. Joint strength and wetting were qualified on copper in August (QR-26-014).
2. Cooling rate is set by the muffle. There is no gas quench on F-3.
3. Nothing with zinc, cadmium or lead goes in F-3.
Revisions
Rev
Date
Change
A
July 27, 2026
First issue
B
August 24, 2026
Profile from survey
C
September 9, 2026
Added KMS-4524 and KMS-1540 profiles from dummy loads
```

## PRD-0231\_RevB\_rotor\_requirements.docx

[Open the file](inputs/PRD-0231_RevB_rotor_requirements.docx) · Word document, 40 KB

#### Product Requirements: KMS-4524 and KMS-1540 motor spindle rotors

| Document | PRD-0231 Rev B                                                                      |
|----------|-------------------------------------------------------------------------------------|
| Issued   | December 7, 2026                                                                    |
| Owner    | Dylan Wood, Design Engineering                                                      |
| Reviewed | Jesse Garcia (electromagnetics), Tiffany Dean (sales), Joe Ferguson (manufacturing) |
| Status   | Open for material review. Drawings release after materials are agreed.              |

##### 1. Background

The KMS-2218 (22 kW, 18,000 rpm) has been our standard milling spindle since 2017. Two customers have moved to aluminum structural work that wants more speed, and both have quoted European spindles against us. This plan covers two new integral motor spindles that share one design approach: a copper cage brazed into a laminated core, shrunk onto a hollow steel shaft.

The stator, housing, bearings, drawbar and encoder are covered by PRD-0230 and are not part of this document.

##### 2. Ratings

|                            | **KMS-4524**                                                              | **KMS-1540**             |
|----------------------------|---------------------------------------------------------------------------|--------------------------|
| Rated power, S1 continuous | 45 kW from 9,000 rpm                                                      | 15 kW from 16,000 rpm    |
| Maximum speed              | 24,000 rpm                                                                | 40,000 rpm               |
| Poles                      | 4                                                                         | 4                        |
| Tool interface             | HSK-A63                                                                   | HSK-E40                  |
| Rotor core OD x length     | 118 x 170 mm                                                              | 61 x 105 mm              |
| Cooling                    | Oil/water jacket on stator; rotor loses heat through air gap and bearings | Same                     |
| Design life                | 20,000 h at rated torque                                                  | 20,000 h at rated torque |

##### 3. Rotor requirements

| **No.** | **Requirement**                                        | **KMS-4524**                   | **KMS-1540**                   | **Basis**                                                                       |
|---------|--------------------------------------------------------|--------------------------------|--------------------------------|---------------------------------------------------------------------------------|
| R1      | Maximum rotor temperature, S1                          | 170 °C                         | 155 °C                         | Firm. Bearing supplier preload limit (inner ring growth).                       |
| R2      | Rotor cage loss (bars + both end rings), S1, rotor hot | 620 W                          | 300 W                          | Target. Allocation used to size the chiller. Chiller order not yet placed.      |
| R3      | Structural margins                                     | DS-014                         | DS-014                         | Firm. Insurance carrier requires the overspeed criteria.                        |
| R4      | First bending critical speed                           | DS-014                         | DS-014                         | Firm                                                                            |
| R5      | Rotor assembly mass                                    | 21.5 kg max                    | 5.0 kg max                     | Firm. Bearing load and spin-up time.                                            |
| R6      | Rotor material cost, production quantities             | \$900 each                     | \$160 each                     | Target. Materials at quoted price, no labor, no filler metal, no laser cutting. |
| R7      | HSK taper and front bearing seat                       | 58 HRC min surface, tough core | 58 HRC min surface, tough core | Firm. Tool change wear.                                                         |

##### 4. Volumes and dates

|                               | **KMS-4524**          | **KMS-1540**          |
|-------------------------------|-----------------------|-----------------------|
| Prototype rotors              | 2                     | 3                     |
| Prototype cage braze          | week of March 8, 2027 | week of March 8, 2027 |
| Prototype run-off at customer | May 4, 2027           | May 18, 2027          |
| First production cage braze   | week of June 21, 2027 | week of June 21, 2027 |
| Annual volume, years 1 to 3   | 60                    | 140                   |

##### 5. Design approach

- Solid copper bars pass through the core and are brazed to a solid end ring at each end. The complete cage is brazed in one operation with the core in place (PR-207).

- The end rings run at about the same surface speed as the core. The drawing shows a retaining ring shrunk over each end ring (Option A). Option B leaves out the retaining ring and makes the end ring full section out to the core diameter. Envelope is the same either way.

- Balance rings are shrunk onto the shaft outboard of each end ring and drilled for correction.

- Preliminary materials are in the rotor BOM, Rev B. They were carried over from the KMS-2218 where possible.

##### 6. Objectives in order of importance

1.  Survive overspeed and 20,000 h at temperature.

2.  Keep the rotor inside the temperature limit at rated torque.

3.  Meet the prototype dates.

4.  Meet the rotor material cost target.

5.  Keep to one bill of materials across both sizes, if it can be done. Frances Hughes has asked for this to hold down the number of mill buys. Same alloys, same options, different dimensions.

##### 7. Open items

| **Item**                                                                        | **Who**                      | **State**                      |
|---------------------------------------------------------------------------------|------------------------------|--------------------------------|
| Bar and end ring material. Plan-material losses are over on both sizes.         | Emily Henderson              | Open                           |
| Core steel: stay with M-19 or move to the high strength grade offered by Norvik | Emily Henderson / Dylan Wood | Open                           |
| Shaft material for KMS-4524                                                     | Dylan Wood                   | Preliminary, see DN-0231-3     |
| End ring Option A or B                                                          | Dylan Wood                   | Open, depends on ring material |
| Chiller size                                                                    | Jesse Garcia                 | Waiting on final cage loss     |
| Stator slot liner                                                               | Jesse Garcia                 | Closed, PRD-0230               |

##### Revision history

| **Rev** | **Date**         | **Change**                                                                                                    |
|---------|------------------|---------------------------------------------------------------------------------------------------------------|
| A       | October 19, 2026 | First issue, KMS-4524 only                                                                                    |
| B       | December 7, 2026 | Added KMS-1540. R1 for KMS-4524 changed from 180 to 170 °C on bearing supplier advice. Prototype dates added. |

## TR-23-041\_C18150\_brazed\_bars.pdf

[Open the file](inputs/TR-23-041_C18150_brazed_bars.pdf) · PDF, 4 KB

```
Kishwaukee Motor Spindle Co., Rockford, Illinois   TR-23-041   May 16, 2023
Page 1
TR-23-041: Tensile and Hardness Tests, Brazed C18150 Bars
Author: Alejandra Brooks, Quality. Date: May 16, 2023. Requested by: Dylan Wood. Project: KMS-2218 cage change
from C10200 to C18150.
Summary
C18150 bars in TH04 temper were tested after brazing to C18150 end ring blocks. Average yield strength was 381
MPa. C18150 keeps its strength after brazing and is acceptable for KMS-2218.
Samples
Bars 8 x 6 mm, heat 5512-C, mill certificate yield 388 MPa. Brazed to 14 mm thick ring blocks per PR-112: hand-held
induction coil, BAg-7 filler with flux, 45 s heating, joint at about 670 °C, air cool. Eight tensile specimens, 25 mm
gauge. Tested at 22 °C, ASTM E8 subsize.
Table 1. Tensile results
Specimen
Gauge center, distance
from joint (mm)
Yield 0.2% (MPa)
Tensile (MPa)
Elongation (%)
Note
T1
45
384
431
17
T2
45
379
428
18
T3
45
391
436
16
T4
45
372
422
19
T5
45
386
433
17
T6
45
374
425
18
T7
13
108
242
39
Joint affected. Left out of
average
T8
13
101
238
41
Joint affected. Left out of
average
Table 2. Hardness along bar, specimen H2
Distance from joint (mm)
2
5
8
12
16
20
25
30
40
Hardness (HRB)
39
41
48
61
72
77
79
80
80
Table 3. Conductivity, eddy current, % IACS
Location
As received
Brazed, 2 mm from joint
Brazed, 40 mm from joint
Average of 4
81
74
81
Discussion
T7 and T8 yielded in the length next to the joint. The soft zone is about 15 mm long. In the KMS-2218 the joint is at the
inner face of the ring and stress in the ring at 18,000 rpm is low, 74 MPa at overspeed, so the soft zone is not a
concern for that rotor.
Ring blocks were not tested.
Conclusion
Release C18150 TH04 for KMS-2218 bars and rings. Signed: A. Brooks.
```

## rotor\_circuit\_summary\_JG.xlsx

[Open the file](inputs/rotor_circuit_summary_JG.xlsx) · Excel workbook, 9 KB

**Sheet: Inputs**

| Rotor equivalent circuit summary, KMS-4524 and KMS-1540 |   |   |   |   |   |
|---|---|---|---|---|---|
| J. Garcia, December 4, 2026. From the finite element run, rated torque, S1. Worst point across the speed range. |   |   |   |   |   |
| Quantity | Symbol | Unit | KMS-4524 | KMS-1540 | Remark |
| Number of bars | N |   | 28 | 22 |   |
| Pole pairs | p |   | 2 | 2 |   |
| Bar current, rms | Ib | A | 500 | 335 | Set by torque. Does not change with cage material; slip does. |
| Bar section | Ab | mm2 | 62 | 26 | Constant over core length |
| Bar length carrying current | Lb | mm | 170 | 105 | Core length. Ignore the short piece inside the ring. |
| End ring current, rms | Ir | A | 1123.49 | 594.535 | Ib / (2 sin(pi p / N)) |
| End ring mean path, each ring |   | mm | pi x (OD+ID)/2 of the copper | same | Use the copper section only: (OD-ID)/2 x length. A retaining ring carries no useful current. |
| Other rotor losses | Po | W | 85 | 45 | Core surface, harmonics, air drag |
| Thermal resistance, rotor to coolant | Rth | K/W | 0.19 | 0.36 | From KMS-2218 thermocouple test, scaled by surface area |
| Coolant temperature | Tc | °C | 30 | 30 |   |
| Slip frequency at rated torque | fs | Hz | 4 to 6 | 9 to 12 | Skin effect in bars is negligible at slip frequency |
| Stator supply frequency at max speed | f1 | Hz | 800 | 1333 | Two pole pairs |
| Rotor temperature = Tc + Rth x (cage loss + Po). Resistance depends on temperature, so iterate. One temperature for the whole rotor is close enough, balance rings included. |   |   |   |   |   |
| Stator and rotor laminations are laser cut from separate sheets, so the two do not have to be the same grade. |   |   |   |   |   |

**Sheet: Plan materials result**

| Result with plan materials, Option A rings |   |   |   |
|---|---|---|---|
|   | Unit | KMS-4524 | KMS-1540 |
| Bars: C11000 | % IACS at 20 °C | 100 | 100 |
| End rings: C18150 | % IACS at 20 °C | 80 | 80 |
| Bar loss | W | 534 | 271 |
| End ring loss, both rings | W | 148 | 62 |
| Cage loss | W | 682 | 333 |
| Rotor temperature | °C | 176 | 166 |
| Cage loss target (R2) | W | 620 | 300 |
| Temperature limit (R1) | °C | 170 | 155 |
| 100% IACS = 1.7241 microhm-cm at 20 °C. |   |   |   |
| I used the copper coefficient, 0.00393 per °C, on both alloys. Good enough for a first pass. |   |   |   |
| Both sizes are over. I can not take more current out of the bars without losing torque. |   |   |   |
| Core length, bar section and core diameter are fixed. Punch layout and stator are already released. |   |   |   |

## rotor\_material\_quotes\_2026-12-11.xlsx

[Open the file](inputs/rotor_material_quotes_2026-12-11.xlsx) · Excel workbook, 10 KB

**Sheet: Quotes**

| Rotor material quotes, KMS-4524 and KMS-1540 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| H. Marquez, December 11, 2026. Good for 30 days. FOB Rockford. Lead times run from order date and include certs. |   |   |   |   |   |   |   |   |
| Line | Alloy and condition | Form and size | Supplier | Quote ref | Price (\$/lb) | Minimum | Lead time | Remark |
| 1 | C10100, H04 | Profile bar, 62 mm2 (KMS-4524) | Great Lakes Drawn Copper | GL-26-1188 | 14.5 | 200 lb | 7 weeks | New die included |
| 2 | C10100, H04 | Profile bar, 26 mm2 (KMS-1540) | Great Lakes Drawn Copper | GL-26-1188 | 14.9 | 150 lb | 7 weeks | New die included |
| 3 | C11000, H04 | Profile bar, 62 mm2 | Our shelf, lot 24-0317 |   | 7.8 | none | now | 900 lb on hand, book value |
| 4 | C11000, H04 | Redraw to 26 mm2 | Great Lakes Drawn Copper | GL-26-1191 | 9.1 | none | 3 weeks | From our shelf stock |
| 5 | C18150, TH04 | Round to 2.5 in | Midland Conductive Alloys | MCA-77412 | 18 | none | 1 week |   |
| 6 | C18150, TH04 | Round 4.5 in | Midland Conductive Alloys | MCA-77412 | 19 | none | 1 week |   |
| 7 | C17510, TH04 | Round 4.5 in | Midland Conductive Alloys | MCA-77412 | 41 | none | 3 weeks |   |
| 8 | C15715 | Round 2.5 in | Midland Conductive Alloys | MCA-77430 | 29 | none | 1 week | In stock |
| 9 | C15715 | Round 4.5 in | Midland Conductive Alloys | MCA-77430 | 28 | none | 1 week | In stock, 8 ft |
| 10 | C15715 LOX | Round 2.5 in | Midland Conductive Alloys | MCA-77430 | 32 | none | 1 week | In stock, 2 bars x 24 in. Restock 16 weeks, 250 lb |
| 11 | C15715 LOX | Round 4.5 in | Midland Conductive Alloys | MCA-77430 | 31 | 300 lb | 22 weeks | Mill run |
| 12 | C15715 LOX | Plate 1.0 x 12 x 24 in | Midland Conductive Alloys | MCA-77431 | 32 | 1 plate | 2 weeks | 1 plate in stock, 92.6 lb, sold whole. More plate 20 weeks |
| 13 | C15725 LOX | Round 2.5 in or 4.5 in | Midland Conductive Alloys | MCA-77430 | 36 | 300 lb per size | 22 weeks | Mill run |
| 14 | C15760 LOX | Round to 2.5 in | Midland Conductive Alloys | MCA-77430 | 52 | 250 lb | 26 weeks | Mill run. 2.5 in is the largest they make |
| 15 | Ti-6Al-4V, annealed | Round 2.125, 2.5, 3.75 and 4.75 in | Stateline Titanium &amp; Nickel | ST-5093 | 29 | none | 1 week | AMS 4928 |
| 16 | Alloy 718, sol. + aged | Round 2.125, 2.5, 3.75 and 4.75 in | Stateline Titanium &amp; Nickel | ST-5093 | 34 | none | 2 weeks | AMS 5663 |
| 17 | A-286, sol. + aged | Round 2.5, 3.75 and 4.75 in | Stateline Titanium &amp; Nickel | ST-5093 | 17 | none | 3 weeks | AMS 5732 |
| 18 | 18Mn-18Cr-N, cold expanded | Ring forging | Arden Forge | AF-2217 | 24 | 500 lb per size | 30 weeks | Generator ring practice. No small lots |
| 19 | 4340, Q&amp;T 38-42 HRC | Round 2.5 and 4.75 in | Blackhawk Alloy &amp; Tool Steel | BH-30455 | 2.1 | none | now |   |
| 20 | Maraging C300, sol. annealed | Round 3.625 in | Blackhawk Alloy &amp; Tool Steel | BH-30455 | 27 | none | 4 weeks | Age and nitride not included |
| 21 | 8620H | Round 2.25 and 3.625 in | Blackhawk Alloy &amp; Tool Steel | BH-30455 | 1.55 | none | now | Our usual carburizer |
| 22 | 304, annealed | Round 2.125 and 3.75 in | Blackhawk Alloy &amp; Tool Steel | BH-30455 | 2.6 | none | now |   |
| 23 | 7075-T651 | Round 2.125 and 3.75 in | Blackhawk Alloy &amp; Tool Steel | BH-30456 | 6.5 | none | now | \$6.80 for 2.125 in |
| 24 | M-19, 0.35 mm, C-3 | Sheet | Norvik Electrical Steel | NV-1106 | 2.35 | none | 1 week | Our usual |
| 25 | M-19, 0.35 mm, C-5 | Sheet | Norvik Electrical Steel | NV-1106 | 2.45 | 500 lb | 3 weeks | Same steel, other coating |
| 26 | NK-560 HS, 0.35 mm, C-3 or C-5 | Sheet | Norvik Electrical Steel | NV-1107 | 6.4 | 1,000 lb | 10 weeks |   |
| 27 | Fe-49Co-2V, 0.35 mm | Sheet, unannealed | Norvik Electrical Steel | NV-1107 | 43 | 250 lb | 14 weeks | Needs final anneal by us |

**Sheet: Buying notes**

- Lead times already allow for the supplier shutdowns December 24 to January 3, if orders are out by Friday, December 18.
- Plate from Midland is sold whole. Waterjet for rings: allow 4.75 in pitch both ways for the KMS-4524 ring.
- The C11000 on the shelf would otherwise go back for scrap credit at about \$3.60 per lb.
- Prices per lb are on blank weight, not finished weight.
- Holding stock on the LOX round and plate until December 21, then first come.

## structural\_and\_core\_materials\_data.pdf

[Open the file](inputs/structural_and_core_materials_data.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Collected supplier data for PRD-0231   H. Marquez, December 10, 2026
Page 1
Structural, Nonferrous and Core Steel Data
Collected from Blackhawk Alloy & Tool Steel, Stateline Titanium & Nickel, Arden Forge and Norvik Electrical Steel for
PRD-0231. Minimum yield values. CTE is the mean from 20 °C to 200 °C.
1. Physical properties
Material
Density (g/cm3)
Modulus (GPa)
Poisson
CTE (1e-6/°C)
Electrical resistivity
(microhm-cm)
8620H
7.85
205
0.29
11.9
23
4340
7.85
205
0.29
12.3
25
Maraging C300, aged
8.10
190
0.30
10.1
60
304
8.00
193
0.29
17.2
72
A-286
7.94
201
0.31
16.8
91
18Mn-18Cr-N
7.85
200
0.29
16.5
70
Alloy 718
8.19
200
0.29
13.2
121
Ti-6Al-4V
4.43
114
0.33
8.9
171
7075-T651
2.81
71.7
0.33
23.6
5.2
M-19 core steel
7.65
200
0.29
12.0
50
2. Yield strength, minimum (MPa)
Material and condition
20 °C
150 °C
200 °C
Remark
8620H, carburized, tempered 175 °C
690 core
650
620
Case 58 to 62 HRC, 0.9 to 1.2 mm deep
4340, Q&T; 38-42 HRC
1,030
940
900
Maraging C300, aged 480 °C
1,930
1,790
1,740
52 to 54 HRC. Gas nitriding gives 60 HRC
or better, 0.1 mm
304, annealed
205
155
145
A-286, AMS 5732
655
630
620
18Mn-18Cr-N, cold expanded
1,070
930
880
Alloy 718, AMS 5663
1,034
980
965
Ti-6Al-4V, annealed, AMS 4928
828
650
600
7075-T651
440
345
180
Tested after 0.5 h at temperature
3. Norvik core steel, 0.35 mm
M-19
NK-560 HS
Yield, as delivered, 20 °C (MPa)
358
560
Yield, as delivered, 150 °C (MPa)
312
505
Yield after 1 h at 815 °C, 20 °C (MPa)
345
Not tested
Yield after 1 h at 815 °C, 150 °C (MPa)
300
Not tested
Yield after 1 h at 815 °C, 200 °C (MPa)
290
Not tested
Core loss, 1.0 T, 400 Hz (W/kg)
17.5
16.0
Silicon (wt %)
3.1
3.2
Mill finish
Fully processed, final anneal 1,020
°C
Cold rolled, final anneal 620 °C,
unrecrystallized
Coating options (ASTM A976)
C-3, C-5
C-3, C-5

--- page 2 of 2 ---
Collected supplier data for PRD-0231   H. Marquez, December 10, 2026
Page 2
Coating
Thickness per side (µm)
Surface resistance, as delivered (ohm-cm2)
Punching
C-3
3.0
Over 30
Excellent
C-5
1.5
Over 15
Very good
4. Fe-49Co-2V, 0.35 mm
Delivered cold rolled. Yield after final anneal of 2 h at 720 °C in dry hydrogen: 450 MPa. After 2 h at 865 °C: 250 MPa.
Density 8.12 g/cm3.
```
