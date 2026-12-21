# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ED-112\_weld\_lathe\_data.pdf

[Open the file](inputs/ED-112_weld_lathe_data.pdf) · PDF, 3 KB

```
Squalicum Hydraulics & Machine Co. - Equipment data sheet
Weld lathes 1 and 2
Maintenance file ED-112, updated 09/22/26. Power source figures are copied from the nameplates.
Lathe 1 (L1)
Lathe 2 (L2)
Installed
2004, controller replaced 2017
2021
Max piece weight
600 lb
2,500 lb
Max swing under torch
18 in
36 in
Spindle, panel range
0.20 to 4.00 rpm
0.05 to 1.00 rpm
Spindle step
0.02 rpm
0.01 rpm
Speed change
Per pass, programmed
Per pass, programmed
Rotation seen from tailstock
Clockwise
Clockwise
Torch
Water cooled, 500 A at 100% with
argon mixes
Water cooled, 500 A at 100% with
argon mixes
Torch cross-slide from top dead center
2 in each side
3 in each side
Power source output
CV, 400 A maximum
CV, 600 A maximum
Rated output (nameplate, 10 min
period)
350 A, 60% duty
500 A, 100% duty
Wire feeder range
50 to 800 ipm
50 to 800 ipm
Gas plumbed
90/10 and 98/2
90/10 only
Passes per program
20
40
Service notes
03/17/26 L1. Power source tripped on thermal twice on long 12 in barrel welds. Fan and filters cleaned, no fault
found.
09/22/26 L1. Torch cooler flushed, flow good. L2. Tailstock center replaced.
11/30/26 L1. New drive rolls, conduit and spindle belt. Calibration check to follow.
```

## RE\_4471\_weld\_lathe\_hours.eml

[Open the file](inputs/RE_4471_weld_lathe_hours.eml) · email, 2 KB

```
From: Pamela Rivera <privera@squalicumhydraulics.example>
To: Vincent George <vgeorge@squalicumhydraulics.example>
Cc: Lisa Ford <lford@squalicumhydraulics.example>, Gary Watkins <gwatkins@squalicumhydraulics.example>, Keith Perez <kperez@squalicumhydraulics.example>
Date: Thu, 10 Dec 2026 15:42:18 -0800
Subject: RE: 4471 weld lathe hours, week of the 14th

Vince,

Here is what I can give you for 4471. These are hours you can actually plan on, after breaks, cleanup and the Nooksack Forest repair work that is already on the board.

  Lathe 1   Mon 12/14 through Fri 12/18    21.5 h
  Lathe 2   Tue 12/15 through Fri 12/18    26.0 h   (down Monday, annual service)

No overtime. Both lathe crews are at their limit and the week of the 21st is inspection and paint only. We shut down Wed 12/23 at noon and are back Mon 1/4.

Frank White at Padden has a truck booked Tuesday 12/22. I asked him what he needs on it. In order:

  1. 4471-05 luffing cylinders
  2. 4471-01 hoist cylinders
  3. 4471-02 boom extension cylinders
  4. 4471-04 slew pintles
  5. 4471-03 wash-down manifolds

He wants all five. He will take the order short if he has to, but only by whole part number, all 8 sets of that part. He does not want three of one and five of another. The manifolds and the pintles go on in February when the decks are poured, the cylinders go on the first week of January.

Please do not split one joint number across both lathes. Last time we ended up with two setup sheets and two different welds.

Gary says his CNC turning center is open all day Monday if you need fixtures or anything turned.

Keith can get common wire from the will-call counter next morning if he has the order by 2:00. He needs pounds, by wire type.

Danielle is the one to sign anything outside a written WPS and she is out until Monday 1/4. Sandra has UT and hydro set up for Saturday and Monday.

Pam

Pamela Rivera
Production Scheduling
Squalicum Hydraulics & Machine Co.
```

## SP-07\_weld\_lathe\_setting\_calculations.docx

[Open the file](inputs/SP-07_weld_lathe_setting_calculations.docx) · Word document, 37 KB

#### SP-07 Weld lathe setting calculations

Squalicum Hydraulics & Machine Co. Rev 6, 03/02/26 Owner: Danielle Woods, weld engineering

##### 1. Scope

This procedure covers spray-arc GMAW with .045 solid wire on Lathe 1 and Lathe 2. It sets how we work the numbers so two setters get the same answer. It does not replace the WPS. Metal temperatures and wire choice that the WPS leaves open are the setter's to decide and write down.

##### 2. Weld area

Groove: flat at the root plus the two bevels, filled flush, plus the cap. Figure the cap as 3/32 high at center over the width of the groove at the top, with an area of 2/3 x width x height.

Fillet: equal-leg triangle plus 10 percent for convexity.

Use the same bead area for every pass in a joint.

No bead wider than about 5/8. Where the groove is wider than that, split the layer into side-by-side beads.

##### 3. Deposit

Solid wire in spray puts 97 percent of the wire into the joint. Steel is .284 lb per cubic inch; use .290 for stainless.

##### 4. Heat input

Heat input in kJ/in = volts x amps x 60 / (1000 x travel speed in ipm). Use arc volts, not panel volts. No arc-efficiency factor. Every pass has to meet the limit, not the average.

##### 5. Choosing the setting

Take volts and amps from the bead trials for the wire and gas being run. Interpolate between trial points.

When the WPS and the machine leave a choice, use the fewest passes, then the highest wire feed that stays inside every limit. Lathe time is what we are short of.

##### 6. Time and duty

Tie each pass in 3/4 in past its start, measured on the bead.

Allow 0.5 min of index time per pass for the wire wheel, the temperature check and the torch move.

Duty for a joint is arc time divided by arc time plus index time.

Handling per piece: 25 min when the piece is over 200 lb, 12 min when it is not. One handling covers both sides of a flange.

Changeover: 45 min per joint number. This includes the first-piece check.

Preheat is done off the lathe in the oven or with the induction blanket and is not charged to the lathe.

##### 7. Panel settings

The operator keys in what is on the sheet, so the sheet must show the panel number that gives the true value. Correct wire feed, rpm and volts from the latest calibration check for that lathe. Show the true number and the panel number side by side.

Round wire feed to 5 ipm, volts to 0.1, and rpm to the step the controller takes. Recheck heat input after rounding.

##### 8. Anything that does not fit

A setting outside the WPS does not go to the floor. Weld engineering signs any change to a WPS and any joint with no WPS.

## WL-3\_setup\_sheet\_template.xlsx

[Open the file](inputs/WL-3_setup_sheet_template.xlsx) · Excel workbook, 8 KB

**Sheet: Setup sheet**

| Squalicum Hydraulics &amp; Machine Co. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WELD LATHE SETUP SHEET   form WL-3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Joint |   |   |   |   | WO / part no. |   |   |   |   | Pieces / welds |   |   |   |   |
| Lathe |   |   |   |   | WPS |   |   |   |   | Set by / date |   |   |   |   |
| Member A, heat, CE |   |   |   |   | Member B, heat, CE |   |   |   |   | Wire |   |   |   |   |
| Gas / cfh |   |   |   |   | CTWD (in) |   |   |   |   | Preheat min (F) |   |   |   |   |
| Interpass max (F) |   |   |   |   | Why that preheat / interpass |   |   |   |   | After welding (cooling, hold) |   |   |   |   |
| Torch position from top dead center (in, which side) |   |   |   |   | Weld area (sq in) |   |   |   |   | Number of passes |   |   |   |   |
| Duty cycle, this joint (%) |   |   |   |   | Max amps at that duty |   |   |   |   | Heat input limit (kJ/in) |   |   |   |   |
| Prep / checks before first arc |   |   |   |   | Wire needed, all pieces (lb) |   |   |   |   | Lathe time, all pieces (h) |   |   |   |   |
| Pass | Layer | Dia used (in) | WFS true (ipm) | WFS panel | Arc volts | Volts panel | Amps | Travel (ipm) | RPM true | RPM panel | Heat input (kJ/in) | Rotation incl. tie-in (deg) | Arc time (min) | Remarks |

**Sheet: Load**

| LATHE LOAD |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Joint | Lathe | Order | Pieces | Arc time / pc (min) | Index / pc (min) | Handling / pc (min) | Changeover (min) | Total (h) | Status |

## WO26-4471\_joint\_schedule.xlsx

[Open the file](inputs/WO26-4471_joint_schedule.xlsx) · Excel workbook, 7 KB

**Sheet: Joints**

| Squalicum Hydraulics &amp; Machine Co.  -  Bellingham, WA |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WO 26-4471  Rotary joint schedule, rev B, 12/08/26   Customer: Padden Crane &amp; Rigging (F. White), PO 88-2017   8 crane sets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Groove = single V against an integral spigot; root opening is the flat at the bottom. Dimensions in inches. All joints are full circumference, rotated under a fixed torch. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Joint | Part no. | Part | Welds (qty) | Member A | Heat A | Member B | Heat B | Joint type | Weld OD | Groove depth | Root opening | Incl. angle (deg) | Fillet leg | CVN req'd | WPS |
| 01-A | 4471-01 | Hoist cylinder, barrel to blind cap | 8 | Barrel, A513 1026 DOM, 10.000 OD x 1.000 wall | 7M4418 | Cap, A572-50 plate, 2-1/2 thk | C60927 | Groove | 10 | 1 | 0.25 | 45 |   | Y | WPS-C1 |
| 01-B | 4471-01 | Hoist cylinder, mounting flange to barrel | 16 | Barrel, A513 1026 DOM, 10.000 OD x 1.000 wall | 7M4418 | Flange ring, A514 Gr B plate, 1/2 thk, 14.5 OD | U2284-1 | Fillet, both sides of ring | 10 |   |   |   | 0.5 | N | WPS-Q1 |
| 01-C | 4471-01 | Hoist cylinder, rod to clevis | 8 | Rod, 5.000 dia IHCP bar, chromed full length, sawn and beveled | R51187 | Clevis, 4140 HT forging, 5.00 dia neck | F3390 | Groove | 5 | 0.75 | 0.25 | 45 |   | N | WPS-A3 |
| 01-D | 4471-01 | Hoist cylinder, port boss to blind cap | 8 | Boss, A108 CF bar, 2.250 OD, 1-1/2 long, tapped | N18802 | Cap, A572-50 plate, 2-1/2 thk | C60927 | Fillet | 2.25 |   |   |   | 0.25 | N | WPS-C1 |
| 02-A | 4471-02 | Boom extension cylinder, barrel to cap | 16 | Barrel, A513 1026 DOM, 6.500 OD x .563 wall | 7M3960 | Cap, A572-50 plate, 1-1/2 thk | C59814 | Groove | 6.5 | 0.5625 | 0.25 | 45 |   | Y | WPS-C1 |
| 02-B | 4471-02 | Boom extension cylinder, rod to eye | 16 | Rod, 3.000 dia IHCP bar, chromed full length, sawn and beveled | R50961 | Rod eye, 1045 forging, 3.00 dia neck | F3412 | Groove | 3 | 0.5 | 0.25 | 45 |   | N | WPS-A3 |
| 03-A | 4471-03 | Wash-down manifold, tube to base flange | 8 | Tube, A312 TP316L, 5.500 OD x .500 wall | S71530 | Base flange, A516-70 plate, 1 thk | B41176 | Groove | 5.5 | 0.5 | 0.25 | 45 |   | N | WPS-S1 |
| 03-B | 4471-03 | Wash-down manifold, tube to top flange | 8 | Tube, A312 TP316L, 5.500 OD x .500 wall | S71530 | Top flange, A240 316L plate, 3/4 thk | S70894 | Groove | 5.5 | 0.5 | 0.25 | 45 |   | N | WPS-S1 |
| 04-A | 4471-04 | Slew pintle, post to base ring | 8 | Post, 4140 HT bar, 7.000 dia | Q9025 | Base ring, A514 Gr B plate, 1-1/4 thk | U2291-3 | Groove | 7 | 0.75 | 0.25 | 45 |   | N | none assigned |
| 05-A | 4471-05 | Luffing cylinder, barrel to blind cap | 8 | Barrel, A519 1026 tube, 14.000 OD x 1.125 wall | see note | Cap, A572-50 plate, 2-3/4 thk | C61203 | Groove | 14 | 1.125 | 0.25 | 45 |   | Y | WPS-C1 |

… (more columns in the original file)

## WO26-4471\_mill\_certs.pdf

[Open the file](inputs/WO26-4471_mill_certs.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Squalicum Hydraulics & Machine Co. - Receiving file, mill test report extracts
WO 26-4471 material certs
Transcribed from supplier certs by receiving, 12/07/26. Originals in QA file 4471. Heat analysis, weight percent.
Heat 7M4418
A513 Type 5 DOM 1026, 10.000 OD x 1.000 wall
Puget Tube & Bar
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.25
0.72
0.011
0.008
0.22
0.14
0.06
0.08
0.02
0.003
YS 72 ksi, TS 84 ksi
DOM, stress relieved
Heat C60927
A572 Gr 50 plate, 2-1/2 in
Columbia Plate Supply
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.19
1.34
0.012
0.005
0.28
0.22
0.10
0.06
0.01
0.045
YS 54 ksi, TS 78 ksi
As rolled
Heat U2284-1
A514 Gr B plate, 1/2 in
Columbia Plate Supply
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.17
0.88
0.009
0.003
0.27
0.15
0.03
0.52
0.20
0.040
YS 112 ksi, TS 121 ksi
Quenched and tempered, temper 1180 F min
Heat R51187
Cylinder rod 1045, 5.000 dia IHCP
Northwest Chrome Rod
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.46
0.74
0.014
0.021
0.23
0.18
0.07
0.08
0.02
0.002
Core YS 78 ksi
Induction hardened, case 55 HRC min, .090 to .120 deep. Hard chrome
.0008 min
Heat F3390
4140 forging, HT
Skagit Forge
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.41
0.89
0.010
0.014
0.25
0.20
0.12
0.98
0.19
0.005
YS 98 ksi, TS 118 ksi, 269 HB
Oil quenched, temper 1150 F
Heat N18802
Cold finished bar ASTM A108, 2.250 dia
Puget Tube & Bar
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.070
0.94
0.065
0.310
0.01
0.21
0.08
0.07
0.02
0.001
Not tested
Cold drawn. Grade 1215
Heat 7M3960
A513 Type 5 DOM 1026, 6.500 OD x .563 wall
Puget Tube & Bar
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.24
0.70
0.010
0.007
0.21
0.13
0.05
0.07
0.02
0.002
YS 74 ksi, TS 86 ksi
DOM, stress relieved

--- page 2 of 3 ---
Heat C59814
A572 Gr 50 plate, 1-1/2 in
Columbia Plate Supply
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.17
1.27
0.013
0.006
0.26
0.21
0.09
0.05
0.01
0.040
YS 55 ksi, TS 77 ksi
As rolled
Heat R50961
Cylinder rod 1045, 3.000 dia IHCP
Northwest Chrome Rod
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.45
0.76
0.012
0.019
0.24
0.16
0.06
0.07
0.02
0.002
Core YS 80 ksi
Induction hardened, case 55 HRC min, .070 to .100 deep. Hard chrome
.0008 min
Heat F3412
1045 forging
Skagit Forge
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.46
0.79
0.013
0.020
0.22
0.15
0.08
0.09
0.02
0.003
YS 62 ksi, TS 95 ksi
Normalized
Heat S71530
A312 TP316L pipe/tube, 5.500 OD x .500 wall
Cascade Stainless
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.018
1.55
0.030
0.004
0.42
0.38
10.20
16.70
2.08
0.050
YS 41 ksi, TS 82 ksi
Solution annealed
Heat B41176
A516 Gr 70 plate, 1 in
Columbia Plate Supply
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.20
1.10
0.009
0.004
0.27
0.16
0.10
0.05
0.01
0.003
YS 51 ksi, TS 76 ksi
Normalized
Heat S70894
A240 316L plate, 3/4 in
Cascade Stainless
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.020
1.48
0.031
0.002
0.45
0.41
10.10
16.60
2.05
0.060
YS 43 ksi, TS 84 ksi
Solution annealed
Heat Q9025
4140 HT bar, 7.000 dia
Skagit Forge
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.42
0.91
0.011
0.016
0.26
0.21
0.14
1.01
0.20
0.006
YS 95 ksi, TS 115 ksi, 277 HB
Oil quenched, temper 1125 F
Heat U2291-3
A514 Gr B plate, 1-1/4 in
Columbia Plate Supply
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.19
0.94
0.010
0.003
0.29
0.17
0.04
0.58
0.22
0.045
YS 109 ksi, TS 119 ksi
Quenched and tempered, temper 1180 F min

--- page 3 of 3 ---
Heat K20714
A519 1026 tube, 14.000 OD x 1.125 wall
Puget Tube & Bar
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.24
0.74
0.012
0.009
0.24
0.15
0.07
0.07
0.02
0.003
YS 46 ksi, TS 74 ksi
Hot finished
Heat K20733
A519 1026 tube, 14.000 OD x 1.125 wall
Puget Tube & Bar
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.28
0.89
0.016
0.011
0.25
0.27
0.15
0.15
0.04
0.004
YS 52 ksi, TS 83 ksi
Hot finished
Heat C61203
A572 Gr 50 plate, 2-3/4 in
Columbia Plate Supply
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.19
1.36
0.013
0.005
0.29
0.20
0.11
0.06
0.01
0.048
YS 53 ksi, TS 79 ksi
As rolled
Heat N18655
Cold finished bar ASTM A108, 2.500 dia
Puget Tube & Bar
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
0.18
0.78
0.012
0.018
0.20
0.16
0.06
0.06
0.01
0.002
YS 63 ksi, TS 74 ksi
Cold drawn. Grade 1018
```

## WPS\_book\_weld\_lathes.pdf

[Open the file](inputs/WPS_book_weld_lathes.pdf) · PDF, 8 KB

```
--- page 1 of 4 ---
Squalicum Hydraulics & Machine Co. - Welding Procedure Specification
WPS-C1 Carbon steel and A572 to same
Rev 4 Supported by PQR-31, PQR-31A (Charpy) Approved: Danielle Woods, weld engineering
Process
GMAW, mechanized, axial spray, DCEP. Flat, work rotated. Wire .045 in dia.
Base metals
Carbon steel tube, bar, forging and plate and A572 Gr 50, welded to each other
Weld depth qualified
Groove 3/16 to 1-1/2 in. Fillet, all sizes
Filler
ER70S-6
Gas
90% Ar / 10% CO2, 40 to 50 cfh
CTWD
3/4 in +/- 1/8
Wire feed, groove root pass
350 to 425 ipm
Wire feed, all other passes
350 to 550 ipm
Arc volts
25 to 31
Travel speed
8 to 20 ipm
Heat input, maximum
70 kJ/in. Where Charpy (CVN) is required: 55 kJ/in
Preheat
50 F minimum and dry. Raise for cert chemistry, section and restraint. Setter to set the
figure and record the reason
Interpass, maximum
500 F
After welding
Setter to record

--- page 2 of 4 ---
Squalicum Hydraulics & Machine Co. - Welding Procedure Specification
WPS-A3 Medium-carbon and Cr-Mo steel to same or to carbon steel
Rev 2 Supported by PQR-38 Approved: Danielle Woods, weld engineering
Process
GMAW, mechanized, axial spray, DCEP. Flat, work rotated. Wire .045 in dia.
Base metals
1035 to 1050, 4130 and 4140 to each other or to carbon steel. Not for
quenched-and-tempered plate (A514 and similar)
Weld depth qualified
Groove 3/16 to 1-1/2 in. Fillet, all sizes
Filler
ER80S-D2
Gas
90% Ar / 10% CO2, 40 to 50 cfh
CTWD
3/4 in +/- 1/8
Wire feed, groove root pass
350 to 425 ipm
Wire feed, all other passes
350 to 500 ipm
Arc volts
25 to 30.5
Travel speed
8 to 20 ipm
Heat input, maximum
60 kJ/in
Preheat
Setter to set from the cert chemistry and section, and record the reason
Interpass, maximum
700 F
After welding
Setter to record

--- page 3 of 4 ---
Squalicum Hydraulics & Machine Co. - Welding Procedure Specification
WPS-Q1 A514 plate to carbon steel
Rev 1 Supported by PQR-44 Approved: Danielle Woods, weld engineering
Process
GMAW, mechanized, axial spray, DCEP. Flat, work rotated. Wire .045 in dia.
Base metals
A514 Gr B or F, 1/4 to 1-1/2 in, to carbon steel or A572
Filler
ER70S-6 (fillets and partial-strength joints)
Gas
90% Ar / 10% CO2, 40 to 50 cfh
CTWD
3/4 in +/- 1/8
Wire feed
350 to 550 ipm
Arc volts
25 to 31
Travel speed
8 to 20 ipm
Heat input, maximum
Table Q1 below, by A514 thickness and the interpass maximum on the setup sheet
Preheat
50 F minimum and dry. Setter to set the figure and record the reason
Interpass, maximum
Setter to set. Never over 400 F
After welding
Setter to record
Table Q1. Maximum heat input, kJ/in
A514 thickness
Interpass max 200 F
Interpass max 300 F
Interpass max 400 F
3/8 in
42
35
30
1/2 in
56
47
40
3/4 in
86
65
53
1 in
120
93
76
1-1/4 in
no limit
125
100

--- page 4 of 4 ---
Squalicum Hydraulics & Machine Co. - Welding Procedure Specification
WPS-S1 Austenitic stainless to same or to carbon steel
Rev 3 Supported by PQR-40, PQR-41 Approved: Danielle Woods, weld engineering
Process
GMAW, mechanized, axial spray, DCEP. Flat, work rotated. Wire .045 in dia.
Base metals
304L and 316L to each other or to carbon steel, 3/16 to 3/4 in
Filler
ER308L, ER309L or ER316L. Setter to pick for the base-metal pair
Gas
98% Ar / 2% CO2, 40 to 45 cfh
CTWD
3/4 in +/- 1/8
Wire feed, groove root pass
350 to 425 ipm
Wire feed, all other passes
350 to 475 ipm
Arc volts
24 to 28
Travel speed
8 to 20 ipm
Heat input, maximum
40 kJ/in
Preheat
Setter to set and record
Interpass, maximum
Setter to set and record
After welding
Setter to record
```

## bead\_trials\_2026.xlsx

[Open the file](inputs/bead_trials_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Trials**

| Bead trials, .045 solid wire, flat rotated test rings  -  WFS is true (10 s cut and measured), volts at the arc, amps by clamp meter |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trial | Date | Wire | Gas | CTWD (in) | WFS (ipm) | Arc volts | Amps | Travel (ipm) | Section area (sq in) | Arc / bead | Keep? | By |
| T26-013 | 2026-02-11 | ER70S-6 | 90/10 | 0.75 | 350 | 26.6 | 267 | 11 | 0.0493 | steady spray, flat bead | Y | TR |
| T26-014 | 2026-02-11 | ER70S-6 | 90/10 | 0.75 | 400 | 27.5 | 290 | 11 | 0.0563 | good wash, no spatter | Y | TR |
| T26-015 | 2026-02-11 | ER70S-6 | 90/10 | 0.75 | 450 | 28.4 | 315 | 11 | 0.0632 | steady spray | Y | VG |
| T26-016 | 2026-02-11 | ER70S-6 | 90/10 | 0.75 | 500 | 29.5 | 337 | 12 | 0.065 | flat, toes wet in | Y | TR |
| T26-017 | 2026-02-11 | ER70S-6 | 90/10 | 0.75 | 550 | 30.5 | 363 | 14 | 0.061 | good wash, no spatter | Y | VG |
| T26-018 | 2026-02-12 | ER70S-6 | 90/10 | 0.75 | 350 | 23.5 | 264 | 12 | 0.0448 | popping, spatter | N | TR |
| T26-019 | 2026-02-12 | ER70S-6 | 90/10 | 0.75 | 450 | 26 | 314 | 12 | 0.058 | harsh, ropey bead | N | VG |
| T26-020 | 2026-02-12 | ER70S-6 | 90/10 | 0.75 | 450 | 31.5 | 314 | 12 | 0.0575 | long arc, undercut both toes | N | VG |
| T26-021 | 2026-02-12 | ER70S-6 | 90/10 | 0.75 | 550 | 33.5 | 362 | 12 | 0.0701 | undercut, wide | N | TR |
| T26-022 | 2026-02-12 | ER70S-6 | 90/10 | 0.75 | 500 | 26.5 | 340 | 12 | 0.0648 | ropey, spatter | N | VG |
| T26-023 | 2026-02-12 | ER70S-6 | 90/10 | 1 | 400 | 27.5 | 263 | 12 | 0.0517 | long stickout, colder, lacks root fusion on section | N | VG |
| T26-024 | 2026-02-12 | ER70S-6 | 90/10 | 1 | 500 | 29.5 | 313 | 12 | 0.0652 | long stickout, colder, lacks root fusion on section | N | TR |
| T26-025 | 2026-02-12 | ER70S-6 | 90/10 | 0.75 | 300 | 25 | 229 | 11 | 0.0422 | drops in and out of spray | N | VG |
| T26-026 | 2026-05-19 | ER70S-6 | 90/10 | 0.75 | 350 | 26.5 | 267 | 11 | 0.0489 | good wash, no spatter | Y | TR |
| T26-027 | 2026-05-19 | ER70S-6 | 90/10 | 0.75 | 400 | 27.6 | 292 | 14 | 0.0439 | steady spray, flat bead | Y | TR |
| T26-028 | 2026-05-19 | ER70S-6 | 90/10 | 0.75 | 450 | 28.6 | 316 | 14 | 0.0495 | good profile | Y | VG |
| T26-029 | 2026-05-19 | ER70S-6 | 90/10 | 0.75 | 500 | 29.4 | 340 | 14 | 0.0545 | good profile | Y | VG |
| T26-030 | 2026-05-19 | ER70S-6 | 90/10 | 0.75 | 550 | 30.6 | 367 | 14 | 0.0597 | flat, toes wet in | Y | TR |
| T26-031 | 2026-06-03 | ER80S-D2 | 90/10 | 0.75 | 350 | 26.5 | 268 | 11 | 0.0494 | steady spray | Y | TR |
| T26-032 | 2026-06-03 | ER80S-D2 | 90/10 | 0.75 | 425 | 27.9 | 302 | 11 | 0.0595 | steady spray, flat bead | Y | TR |
| T26-033 | 2026-06-03 | ER80S-D2 | 90/10 | 0.75 | 500 | 29.5 | 338 | 14 | 0.0553 | good profile | Y | VG |
| T26-034 | 2026-08-20 | ER309L | 98/2 | 0.75 | 350 | 25 | 232 | 14 | 0.0389 | good wash, no spatter | Y | VG |
| T26-035 | 2026-08-20 | ER309L | 98/2 | 0.75 | 400 | 25.9 | 255 | 13 | 0.0468 | steady spray, flat bead | Y | VG |
| T26-036 | 2026-08-20 | ER309L | 98/2 | 0.75 | 450 | 26.8 | 278 | 12 | 0.0575 | steady spray | Y | VG |
| T26-037 | 2026-08-20 | ER309L | 98/2 | 0.75 | 475 | 27.5 | 289 | 12 | 0.0614 | good wash, no spatter | Y | VG |
| T26-038 | 2026-08-20 | ER309L | 90/10 | 0.75 | 400 | 26 | 258 | 12 | 0.0509 | dark, oxidized bead | N | VG |
| T26-039 | 2026-08-21 | ER316L | 98/2 | 0.75 | 350 | 25.1 | 234 | 13 | 0.041 | steady spray | Y | TR |
| T26-040 | 2026-08-21 | ER316L | 98/2 | 0.75 | 400 | 25.9 | 254 | 14 | 0.0439 | flat, toes wet in | Y | VG |
| T26-041 | 2026-08-21 | ER316L | 98/2 | 0.75 | 450 | 26.9 | 276 | 14 | 0.0489 | good wash, no spatter | Y | VG |
| T26-042 | 2026-08-21 | ER316L | 98/2 | 0.75 | 475 | 27.2 | 291 | 12 | 0.0614 | good wash, no spatter | Y | TR |

## lathe\_calibration\_checks\_2026.csv

[Open the file](inputs/lathe_calibration_checks_2026.csv) · CSV table, 3 KB

| date | lathe | check | panel\_setting | unit | measured | measured\_unit | by | remark |
|---|---|---|---|---|---|---|---|---|
| 2026-06-12 | L1 | wire feed | 350 | ipm | 57.7 | in of wire in 10 s | T. Richardson |   |
| 2026-06-12 | L1 | wire feed | 450 | ipm | 74.3 | in of wire in 10 s | T. Richardson |   |
| 2026-06-12 | L1 | wire feed | 550 | ipm | 90.8 | in of wire in 10 s | T. Richardson |   |
| 2026-06-12 | L1 | spindle | 0.40 | rpm | 300.1 | s for 2 full turns | T. Richardson |   |
| 2026-06-12 | L1 | spindle | 0.80 | rpm | 150.1 | s for 2 full turns | T. Richardson |   |
| 2026-06-12 | L1 | spindle | 1.60 | rpm | 75.0 | s for 2 full turns | T. Richardson |   |
| 2026-06-12 | L1 | volts | 29.0 | V panel | 27.6 | V at arc, 270 A on clamp meter | T. Richardson |   |
| 2026-06-12 | L1 | volts | 30.5 | V panel | 29.0 | V at arc, 305 A on clamp meter | T. Richardson |   |
| 2026-06-12 | L1 | volts | 32.0 | V panel | 30.3 | V at arc, 340 A on clamp meter | T. Richardson |   |
| 2026-06-12 | L2 | wire feed | 350 | ipm | 58.2 | in of wire in 10 s | T. Richardson |   |
| 2026-06-12 | L2 | wire feed | 450 | ipm | 75.0 | in of wire in 10 s | T. Richardson |   |
| 2026-06-12 | L2 | wire feed | 550 | ipm | 91.8 | in of wire in 10 s | T. Richardson |   |
| 2026-06-12 | L2 | spindle | 0.20 | rpm | 612.7 | s for 2 full turns | T. Richardson |   |
| 2026-06-12 | L2 | spindle | 0.40 | rpm | 305.9 | s for 2 full turns | T. Richardson |   |
| 2026-06-12 | L2 | spindle | 0.80 | rpm | 153.2 | s for 2 full turns | T. Richardson |   |
| 2026-06-12 | L2 | volts | 29.0 | V panel | 28.2 | V at arc, 270 A on clamp meter | T. Richardson |   |
| 2026-06-12 | L2 | volts | 30.5 | V panel | 29.6 | V at arc, 305 A on clamp meter | T. Richardson |   |
| 2026-06-12 | L2 | volts | 32.0 | V panel | 31.0 | V at arc, 340 A on clamp meter | T. Richardson |   |
| 2026-12-04 | L1 | wire feed | 350 | ipm | 56.0 | in of wire in 10 s | T. Richardson | new drive rolls and conduit, new spindle belt since last check |
| 2026-12-04 | L1 | wire feed | 450 | ipm | 72.1 | in of wire in 10 s | T. Richardson |   |
| 2026-12-04 | L1 | wire feed | 550 | ipm | 88.0 | in of wire in 10 s | T. Richardson |   |
| 2026-12-04 | L1 | spindle | 0.40 | rpm | 291.5 | s for 2 full turns | T. Richardson |   |
| 2026-12-04 | L1 | spindle | 0.80 | rpm | 145.7 | s for 2 full turns | T. Richardson |   |
| 2026-12-04 | L1 | spindle | 1.60 | rpm | 72.8 | s for 2 full turns | T. Richardson |   |
| 2026-12-04 | L1 | volts | 29.0 | V panel | 27.2 | V at arc, 270 A on clamp meter | T. Richardson |   |
| 2026-12-04 | L1 | volts | 30.5 | V panel | 28.5 | V at arc, 305 A on clamp meter | T. Richardson |   |
| 2026-12-04 | L1 | volts | 32.0 | V panel | 29.8 | V at arc, 340 A on clamp meter | T. Richardson |   |
| 2026-12-04 | L2 | wire feed | 350 | ipm | 58.4 | in of wire in 10 s | T. Richardson |   |
| 2026-12-04 | L2 | wire feed | 450 | ipm | 74.9 | in of wire in 10 s | T. Richardson |   |
| 2026-12-04 | L2 | wire feed | 550 | ipm | 91.6 | in of wire in 10 s | T. Richardson |   |
| 2026-12-04 | L2 | spindle | 0.20 | rpm | 612.4 | s for 2 full turns | T. Richardson |   |
| 2026-12-04 | L2 | spindle | 0.40 | rpm | 306.0 | s for 2 full turns | T. Richardson |   |
| 2026-12-04 | L2 | spindle | 0.80 | rpm | 153.2 | s for 2 full turns | T. Richardson |   |
| 2026-12-04 | L2 | volts | 29.0 | V panel | 28.2 | V at arc, 270 A on clamp meter | T. Richardson |   |
| 2026-12-04 | L2 | volts | 30.5 | V panel | 29.6 | V at arc, 305 A on clamp meter | T. Richardson |   |
| 2026-12-04 | L2 | volts | 32.0 | V panel | 31.0 | V at arc, 340 A on clamp meter | T. Richardson |   |

## stores\_on\_hand\_2026-12-10.csv

[Open the file](inputs/stores_on_hand_2026-12-10.csv) · CSV table, 1 KB

| item | description | heat\_or\_lot | on\_hand | unit | location | remark |
|---|---|---|---|---|---|---|
| BR-1018-2500 | CF round bar 1018 A108 2.500 dia | N18655 | 38 | in | Rack 4 | cert on file |
| BR-1215-2250 | CF round bar 1215 A108 2.250 dia | N18802 | 31 | in | Rack 4 | left from 4471 bosses |
| BR-12L14-2000 | CF round bar 12L14 A108 2.000 dia | N17340 | 96 | in | Rack 4 |   |
| BR-1144-2500 | SP round bar 1144 A311 2.500 dia | N18011 | 54 | in | Rack 4 |   |
| BR-303-2250 | Round bar 303 stainless 2.250 dia | S69902 | 22 | in | Rack 6 |   |
| BR-4140-4000 | HT round bar 4140 4.000 dia | Q8870 | 61 | in | Rack 5 |   |
| PL-A572-1500 | Plate A572-50 1-1/2 drop, 20 x 34 | C59814 | 1 | ea | Yard B |   |
| PL-A514-0500 | Plate A514-B 1/2 drop, 16 x 40 | U2284-1 | 1 | ea | Yard B |   |
| WR-70S6-045 | Wire ER70S-6 .045, 44 lb spools | L26-1140 | 6 | spool | Cage | unopened |
| WR-80SD2-045 | Wire ER80S-D2 .045, 33 lb spool | L26-0718 | 19 | lb | Cage | one part spool, weighed 12/10 |
| WR-309L-045 | Wire ER309L .045, 33 lb spool | L26-0902 | 1 | spool | Cage | unopened |
| WR-316L-045 | Wire ER316L .045, 33 lb spool | L26-0655 | 2 | spool | Cage | unopened |
| WR-308L-045 | Wire ER308L .045, 33 lb spool | L25-1377 | 1 | spool | Cage | unopened |
| WR-4043-047 | Wire ER4043 3/64, 16 lb spool | L26-0333 | 3 | spool | Cage |   |
| GS-9010 | 90% Ar 10% CO2, bulk manifold |   | 62 | % tank | Pad | fills Wednesdays |
| GS-982 | 98% Ar 2% CO2, cylinder |   | 5 | cyl | Pad |   |
| HT-BLKT | Ceramic fiber blanket 2 in x 24 in |   | 3 | roll | Cage |   |
| HT-STICK | Temp sticks 150 200 250 300 350 400 450 500 600 |   | 1 | set ea | Cage |   |
