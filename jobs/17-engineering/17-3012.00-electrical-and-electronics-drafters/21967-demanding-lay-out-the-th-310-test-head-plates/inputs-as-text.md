# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Brandt-Keller\_probe\_data.pdf

[Open the file](inputs/Brandt-Keller_probe_data.pdf) · PDF, 27 KB

```
Brandt-Keller Contact Co.   Catalog 22, data sheet 22-4   Printed 11/2024   Dimensions in inches
Page 1
BK Series Spring Contact Probes
Replaceable probes and press-in receptacles for loaded board test. Receptacle: nickel silver, gold over nickel.
Plunger: heat treated BeCu. Barrel mouth seats flush with the receptacle rim.
BK-050
BK-075
BK-100
BK-187
Minimum centers
.050
.075
.100
.187
A receptacle and rim dia
.0375
.0520
.0660
.1170
Press ring dia
.0398
.0555
.0695
.1210
Mounting hole
.0380 / .0395
.0530 / .0550
.0670 / .0690
.1180 / .1200
Suggested drill
#61
#54
#51
#31
T plunger and spear tip dia
.0215
.0330
.0540
.0920
H serrated head dia
.0360
.0500
.0660
.1100
P rim to tip, free
.430
.440
.390
.450
Full travel
.250
.250
.250
.250
Recommended working travel
.167
.167
.167
.167
Spring force at working travel
5.5 oz
6.5 oz
8.0 oz
14 oz
Continuous current, single probe, free air
3 A
5 A
8 A
25 A
Average resistance
30 mΩ
20 mΩ
12 mΩ
5 mΩ
Ordering. Receptacle BK-nnnR. Probe BK-nnn-B (30° spear, point contact) or BK-nnn-H (serrated, for leads and
posts). BK-187 is supplied with the -H tip only. -B and -H tips within a series have the same length.
Installation. Press the receptacle to the required set height with tool BK-IT. The press ring retains the receptacle.
Receptacles should press in by hand force and hold 4 lb minimum pull. Probes may be replaced from the front
without removing the receptacle.
Mounting hole is the finished hole in G-10 or FR-4. Suggested drill is a starting point.
```

## FSTD-07\_test\_head\_drafting.pdf

[Open the file](inputs/FSTD-07_test_head_drafting.pdf) · PDF, 74 KB

```
--- page 1 of 2 ---
Burton Ridge Controls, Inc.   FSTD-07 Rev F   2025-06-16   Owner: M. Rahman / Fixture Shop
Page 1
FSTD-07 Test Head Drafting
Rev F, 2025-06-16. Replaces Rev E. Covers bottom-probed heads built on the TH-14 kit.
1 What gets released, and to whom
A head release is a drawing set, one DXF per plate, a hole list and a release note. It goes to the Fixture Shop,
Building B, attention Marvin Rahman, with a copy to the test engineer who asked for it. Drawing numbers are the
head number plus a sheet dash, for example TH-298-01. The first release is Rev A.
2 TH-14 stack
The UUT sits on the top face of the guide plate. The operator closes the lid and the guide plate travels down onto
the hard stops. The probe plate does not move.
3 Coordinates and views
Fixture origin is the lower left corner of the kit plates, inches, X to the right and Y away from the operator. Tooling
pin A (UUT hole TH1) goes at X9.700 Y7.300. The UUT is placed square to the plate. Its orientation comes from
the test requirements.
Both plates are machined with the UUT face up. Draw them that way, at full scale in the DXF, with the DXF zero on
the fixture origin. Kit holes stay on the drawing for reference.
4 Choosing probes
Series
Min centers, like to
like
Min target dia
Min probe center to part
body edge
Min probe center to tooling
pin center
BK-187
.187
.120
.115
.220
BK-100
.100
.035
.090
.220
BK-075
.075
.030
.075
.220
BK-050
.050
.024
.060
.220
4.1 For two different series next to each other, the minimum is half of one plus half of the other. Same-net probes
follow the same spacing.

--- page 2 of 2 ---
Burton Ridge Controls, Inc.   FSTD-07 Rev F   2025-06-16   Owner: M. Rahman / Fixture Shop
Page 2
4.2 Bigger probes last longer. Over the whole head, use as few BK-050 as possible, then as few BK-075 as
possible. Where two points on a net come out equal, take a test pad first, an open via second and a through-hole
lead third.
4.3 Load a probe to no more than half of its catalog current. Force probes in parallel on one net are all the same
series. A sense connection is its own probe on its own point, and the spacing decides its series. BK-187
receptacles are expensive and slow to get, so they are only for a net that cannot carry its current on BK-100.
4.4 Tips: -B on pads and vias, -H on leads. BK-187 comes in -H only.
5 Holes
5.1 Probe plate: receptacle holes finish inside the catalog mounting hole limits. Tooling pins press into the probe
plate.
5.2 Guide plate: a guide hole finishes .008 to .014 larger than the largest diameter that enters it anywhere in the
stroke. The same applies where a tooling pin shank passes through. Leave .015 minimum web between guide
holes and .020 between a guide hole and a pocket or cutout.
5.3 Use tools on the crib list. One tool per hole type. Holes go through unless the drawing says otherwise.
6 Relief
Relieve the plates around whatever the UUT would otherwise land on: .030 clear all round and .030 clear beyond
maximum height, with the head pressed. If a guide plate pocket would leave less than .060 of floor, cut it through.
Neighboring pockets may be joined.
7 Set height
Set height is the receptacle rim above the top face of the probe plate. Set it so the tip is compressed two thirds of
full travel (.167) with the head on the hard stops. Set heights go in a table on the probe plate drawing.
8 On the drawings
Sheets are ANSI D or B, in this order: probe plate, guide plate, stack section and details. Each plate sheet shows
the view, the pin A datum, a hole chart with a symbol, quantity, tool, finished limits and depth for each hole type,
and notes for material and thickness. Hole coordinates can be on the sheet or in the hole list, as long as the sheet
points to the list by name.
In the DXF, put each tool on its own layer named for the tool, draw holes as circles at finished nominal size, and
keep text and pockets on separate layers.
The hole list is one row per hole, per plate: hole number, access point ID, net, X, Y to three places, probe and tip,
tool, finished limits, set height. Title block: company, title, drawing number, revision, date, drawn by, checked by,
scale, units, sheet.
The release note says what is not probed and why, and anything the shop or the test engineer needs to know
before cutting.
```

## LCB-310\_revD\_board.dxf

[Open the file](inputs/LCB-310_revD_board.dxf) · CAD drawing (DXF), 63 KB

```
Drawing with 159 objects on the layers 0, Defpoints, OUTLINE, TOOLING, TH_LEADS, BOT_BODY, TOP_REF, NOTES, DIM
Text in the drawing:
TH1
TH2
J1 POWER IN 2POS
1
F1 FUSE CLIPS
1
J2 MOTOR OUT 4POS
1
J3 KEYPAD 8POS
1
J4 PROG/DEBUG 2x5 2mm
1
J5 ACCESSORY 6POS
1
C1 ELECTROLYTIC
1
C2 ELECTROLYTIC
1
C3 ELECTROLYTIC
1
K1 RELAY
1
J7
L2
C31
U9
U11
Q5
Q6
D8
D9
C40
C41
C42
C43
R70
R71
R72
R52
R41
LCB-310 REV D   PRIMARY (COMPONENT) SIDE VIEW   UNITS MM   1:1
NOTES (UNLESS OTHERWISE SPECIFIED):
1. MATERIAL FR-4, 1.57 THK. 4 LAYER. ENIG.
2. TOOLING HOLES TH1, TH2: 3.175 +0.076/-0.051 NPTH. TH1 TO TH2 LOCATION WITHIN 0.08 OF BASIC IN X AND Y.
3. ROUTED EDGE TO TOOLING HOLES +/-0.25.
4. DASHED OUTLINES ARE PARTS ON THE SECONDARY (SOLDER) SIDE. SEE BOTTOM PARTS LIST FOR HEIGHTS.
5. TEST ACCESS POINTS NOT SHOWN. SEE ACCESS REPORT.
6. THROUGH-HOLE PARTS LOAD FROM PRIMARY SIDE. SELECTIVE SOLDER. LEAD PROTRUSION SECONDARY SIDE 1.0 - 2.3.
7. J3 EDGE IS KEYPAD CABLE EDGE.
DRAWN K. SANDOVAL  2026-02-03    ECO 26-011 INCORPORATED
```

## LCB-310\_revD\_bottom\_parts.csv

[Open the file](inputs/LCB-310_revD_bottom_parts.csv) · CSV table, 1 KB

| # SECONDARY SIDE PARTS - BODY EXTENTS | LCB-310 REV D |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # UNITS: MM   VIEW: PRIMARY SIDE (THROUGH BOARD)   ORIGIN: LOWER LEFT |   |   |   |   |   |   |
| # BODY\_X / BODY\_Y ARE AS PLACED (ROTATION ALREADY APPLIED) |   |   |   |   |   |   |
| REF | DESCRIPTION | CENTER\_X | CENTER\_Y | BODY\_X | BODY\_Y | HEIGHT\_MAX |
| J7 | AUX HEADER 2x10 SHROUDED SMT | 116.84 | 87.63 | 22.86 | 8.89 | 12.00 |
| L2 | INDUCTOR 10x10 SHIELDED | 119.38 | 26.67 | 10.16 | 10.16 | 5.00 |
| C31 | CAP TANT 7343-43 | 52.07 | 69.09 | 7.37 | 4.32 | 4.30 |
| U9 | SOIC-8 | 66.04 | 70.61 | 4.95 | 6.22 | 1.75 |
| U11 | SOIC-14 | 43.18 | 88.90 | 8.64 | 6.22 | 1.75 |
| Q5 | DPAK | 73.66 | 29.21 | 6.60 | 9.91 | 2.40 |
| Q6 | DPAK | 83.82 | 29.21 | 6.60 | 9.91 | 2.40 |
| D8 | SMB | 41.91 | 19.05 | 5.46 | 3.81 | 2.45 |
| D9 | SMB | 125.73 | 11.43 | 5.46 | 3.81 | 2.45 |
| C40 | CAP CER 1210 | 93.98 | 54.61 | 3.30 | 2.54 | 2.70 |
| C41 | CAP CER 0805 | 58.42 | 52.07 | 2.03 | 1.27 | 1.35 |
| C42 | CAP CER 0603 | 83.82 | 74.93 | 1.60 | 0.81 | 0.90 |
| C43 | CAP CER 0603 | 110.49 | 63.50 | 1.60 | 0.81 | 0.90 |
| R70 | RES 0603 | 74.93 | 85.09 | 1.60 | 0.81 | 0.55 |
| R71 | RES 0603 | 74.93 | 86.87 | 1.60 | 0.81 | 0.55 |
| R72 | RES 2512 SHUNT | 105.41 | 33.02 | 6.35 | 3.17 | 0.80 |
| R52 | RES 0603 | 88.39 | 45.72 | 1.60 | 0.81 | 0.55 |
| R41 | RES 0603 | 131.06 | 55.37 | 1.60 | 0.81 | 0.55 |

## LCB-310\_revD\_test\_access.csv

[Open the file](inputs/LCB-310_revD_test_access.csv) · CSV table, 8 KB

| # TEST ACCESS REPORT | LCB-310 REV D |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # EXPORTED 2026-02-03 16:42 K.SANDOVAL |   |   |   |   |   |   |   |
| # UNITS: INCH   VIEW: SECONDARY SIDE (AS SEEN FROM SOLDER SIDE)   ORIGIN: LOWER LEFT CORNER OF BOARD IN THIS VIEW |   |   |   |   |   |   |   |
| # BOARD SIZE 5.900 X 4.100 |   |   |   |   |   |   |   |
| ID | NET | TYPE | SIDE | X | Y | PAD\_DIA | SECONDARY\_MASK |
| TH1 | - | TOOLING | THRU | 5.6500 | 0.2500 | 0.125 | OPEN |
| TH2 | - | TOOLING | THRU | 0.2500 | 3.6000 | 0.125 | OPEN |
| J5.6 | ACC\_DET | TH LEAD | THRU | 0.2500 | 2.0000 | 0.065 | OPEN |
| TP49 | ACC\_DET | TP | BOT | 0.4200 | 3.5000 | 0.040 | OPEN |
| J5.5 | ACC\_RX | TH LEAD | THRU | 0.2500 | 1.9000 | 0.065 | OPEN |
| J5.4 | ACC\_TX | TH LEAD | THRU | 0.2500 | 1.8000 | 0.065 | OPEN |
| TP33 | ADC\_IM1 | TP | BOT | 3.1400 | 2.3000 | 0.036 | OPEN |
| TP34 | ADC\_IM2 | TP | BOT | 3.0800 | 2.3000 | 0.036 | OPEN |
| V34 | ADC\_IM2 | VIA | THRU | 3.0800 | 2.4250 | 0.031 | OPEN |
| TP36 | ADC\_NTC | TP | BOT | 2.9600 | 2.3000 | 0.036 | OPEN |
| V36 | ADC\_NTC | VIA | THRU | 2.9600 | 2.4250 | 0.030 | TENTED |
| V36A | ADC\_NTC | VIA | THRU | 2.7800 | 2.1800 | 0.028 | TENTED |
| TP37 | ADC\_REF | TP | BOT | 2.9000 | 2.3000 | 0.036 | OPEN |
| TP35 | ADC\_VBUS | TP | BOT | 3.0200 | 2.3000 | 0.036 | OPEN |
| TP47 | AUX\_RX | TP | BOT | 1.3000 | 3.2100 | 0.040 | OPEN |
| V47 | AUX\_RX | VIA | THRU | 1.3000 | 3.0600 | 0.031 | OPEN |
| TP46 | AUX\_TX | TP | BOT | 1.5500 | 3.1940 | 0.040 | OPEN |
| J4.8 | BOOT0 | TH LEAD | THRU | 1.7638 | 2.9287 | 0.055 | OPEN |
| TP63 | BOOT\_U3 | TP | BOT | 5.4550 | 2.7950 | 0.040 | OPEN |
| TP86 | BUZZ\_DRV | TP | BOT | 0.3650 | 2.2800 | 0.036 | OPEN |
| V114 | BUZZ\_DRV | VIA | THRU | 5.3800 | 2.2150 | 0.030 | TENTED |
| TP87 | BUZZ\_RTN | TP | BOT | 5.2350 | 1.3050 | 0.040 | OPEN |
| V115 | BUZZ\_RTN | VIA | THRU | 2.2800 | 1.2000 | 0.030 | TENTED |
| TP94 | COLL\_INT | TP | BOT | 1.9050 | 0.2900 | 0.040 | OPEN |
| V117 | COLL\_INT | VIA | THRU | 3.8200 | 1.4150 | 0.028 | TENTED |
| TP107 | CP1\_HI | TP | BOT | 5.5800 | 3.1800 | 0.040 | OPEN |
| TP108 | CP2\_HI | TP | BOT | 4.3000 | 0.2450 | 0.036 | OPEN |
| V125 | CP2\_HI | VIA | THRU | 4.7800 | 2.2950 | 0.030 | TENTED |
| TP105 | DRV\_EN1 | TP | BOT | 5.2500 | 1.8800 | 0.040 | OPEN |
| TP106 | DRV\_EN2 | TP | BOT | 3.9200 | 3.8250 | 0.040 | OPEN |
| V124 | DRV\_EN2 | VIA | THRU | 3.5350 | 1.5800 | 0.028 | TENTED |
| TP103 | DRV\_FLT1 | TP | BOT | 0.2000 | 2.3200 | 0.050 | OPEN |
| TP104 | DRV\_FLT2 | TP | BOT | 1.2800 | 0.5000 | 0.050 | OPEN |
| V123 | DRV\_FLT2 | VIA | THRU | 1.7800 | 1.6800 | 0.028 | TENTED |
| TP72 | EE\_WP | TP | BOT | 5.7450 | 3.0250 | 0.050 | OPEN |
| V108 | EE\_WP | VIA | THRU | 0.7100 | 1.5450 | 0.026 | TENTED |
| TP61 | EN\_BUCK | TP | BOT | 4.6900 | 3.4550 | 0.036 | OPEN |
| TP43 | FAN\_TACH | TP | BOT | 2.3800 | 1.6450 | 0.036 | OPEN |
| TP44 | FAN\_TACH | TP | TOP | 2.0500 | 1.5000 | 0.040 | N/A |
| V43 | FAN\_TACH | VIA | THRU | 2.2000 | 1.7000 | 0.030 | TENTED |
| TP60 | FB\_BUCK | TP | BOT | 3.6950 | 0.3000 | 0.040 | OPEN |
| TP52 | GM1A\_HI | TP | BOT | 4.5500 | 2.5900 | 0.040 | OPEN |
| TP112 | GM1A\_LO | TP | TOP | 3.8300 | 2.2150 | 0.040 | N/A |
| TP53 | GM1A\_LO | TP | BOT | 3.6650 | 3.3350 | 0.050 | OPEN |
| TP54 | GM1B\_HI | TP | BOT | 0.3850 | 2.6600 | 0.050 | OPEN |
| TP55 | GM1B\_LO | TP | BOT | 2.2350 | 3.7100 | 0.040 | OPEN |
| TP56 | GM2A\_HI | TP | BOT | 3.0800 | 3.0200 | 0.040 | OPEN |
| V102 | GM2A\_HI | VIA | THRU | 0.6200 | 2.8000 | 0.026 | TENTED |
| TP23 | GM2A\_LO | TP | BOT | 2.8500 | 0.7650 | 0.040 | OPEN |
| V23 | GM2A\_LO | VIA | THRU | 2.9870 | 0.6550 | 0.031 | OPEN |
| TP57 | GM2B\_HI | TP | BOT | 3.4500 | 3.1850 | 0.040 | OPEN |
| TP58 | GM2B\_LO | TP | BOT | 5.6750 | 0.8500 | 0.050 | OPEN |
| V103 | GM2B\_LO | VIA | THRU | 2.2250 | 2.4450 | 0.028 | TENTED |
| TP10 | GND\_PWR | TP | BOT | 5.3000 | 1.1000 | 0.070 | OPEN |
| TP6 | GND\_PWR | TP | BOT | 5.4000 | 1.0000 | 0.070 | OPEN |

… (115 more rows in the original file)

## RE\_LCB-310\_access\_files.eml

[Open the file](inputs/RE_LCB-310_access_files.eml) · email, 2 KB

```
From: Keoni Sandoval <ksandoval@burtonridgecontrols.com>
To: Lauren Morrison <lmorrison@burtonridgecontrols.com>
Cc: Marvin Rahman <mrahman@burtonridgecontrols.com>
Date: Fri, 06 Feb 2026 15:21:08 -0500
Subject: RE: LCB-310 access files

Lauren,

Files are on the job: access report, bottom parts and the board DXF, all Rev D.

Rev D is already at the fab (PO went Wednesday), so I can't move or add pads
for this build. I keep a list for Rev E, so send me anything you wish you had.

The report lists every point I have on each net, good and bad. I didn't
filter it. J1 and J2 pins aren't in it because you said you want the power
harnesses plugged in.

Keoni

-----Original Message-----
From: Marvin Rahman
Sent: Friday, February 6, 2026 1:47 PM
To: Lauren Morrison; Keoni Sandoval
Subject: RE: LCB-310 access files

We have a TH-14 kit on the shelf. Crib count is from last week and nothing has
gone out since. Please don't plan on me buying tools, Luz is closed out for
the month and the head has to be cut the week of the 16th.

Noah runs straight from the DXF and checks it against the hole list, so those
two need to agree.

Marvin

-----Original Message-----
From: Lauren Morrison
Sent: Friday, February 6, 2026 11:02 AM
To: Keoni Sandoval; Marvin Rahman
Subject: LCB-310 access files

Hi both, putting the TH-310 head request in on Monday. Keoni, can you drop the
access report and the mechanical stuff on the job? Marvin, do we have a kit?

Thanks!
Lauren
```

## TH14-PL1\_probe\_plate\_blank.dxf

[Open the file](inputs/TH14-PL1_probe_plate_blank.dxf) · CAD drawing (DXF), 39 KB

```
Drawing with 32 objects on the layers 0, Defpoints, PLATE, KIT_HOLES, UUT_WINDOW, DATUM, NOTES
Text in the drawing:
UUT WINDOW 8.00 X 6.00
PIN A  X9.700 Y7.300
0,0
OPERATOR SIDE (FRONT)
PL1 PROBE PLATE   TH-14 TEST HEAD KIT   VIEWED FROM UUT SIDE   UNITS INCH
MATERIAL G-10/FR-4, .375 THK
KIT HOLES SHOWN ARE IN THE BLANK AS RECEIVED. DO NOT RE-DRILL.
GUIDE POSTS 4 PL, HARD STOPS 6 PL, LIFT SPRINGS 4 PL, CORNER SCREWS 4 PL
ORIGIN 0,0 = LOWER LEFT CORNER, GROUND EDGES. POST CENTERS +/-.001
KIT DWG TH14-PL1 REV B  2024-08-19
```

## TH14-PL2\_guide\_plate\_blank.dxf

[Open the file](inputs/TH14-PL2_guide_plate_blank.dxf) · CAD drawing (DXF), 39 KB

```
Drawing with 29 objects on the layers 0, Defpoints, PLATE, KIT_HOLES, UUT_WINDOW, DATUM, NOTES
Text in the drawing:
UUT WINDOW 8.00 X 6.00
0,0
OPERATOR SIDE (FRONT)
PL2 GUIDE PLATE (MOVING)   TH-14 TEST HEAD KIT   VIEWED FROM UUT SIDE   UNITS INCH
MATERIAL ESD ACETAL, .250 THK
KIT HOLES SHOWN ARE IN THE BLANK AS RECEIVED. DO NOT RE-DRILL.
GUIDE POSTS 4 PL, HARD STOPS 6 PL, LIFT SPRINGS 4 PL, CORNER SCREWS 4 PL
ORIGIN 0,0 = LOWER LEFT CORNER, GROUND EDGES. POST CENTERS +/-.001
KIT DWG TH14-PL2 REV B  2024-08-19
```

## TS-310\_test\_requirements.docx

[Open the file](inputs/TS-310_test_requirements.docx) · Word document, 39 KB

#### TS-310 Test Requirements, LCB-310 Desk Lift Controller

Issue 2, 2026-02-05 L. Morrison, Test Engineering Board: LCB-310 Rev D Head: TH-310

##### 1 What the head does

One board at a time. In-circuit checks first with power off, then a powered run with both motor channels into dummy loads. Everything is probed from the secondary side on one TH-14 head. There is no top-side probe plate and there won't be one for this build.

Expected use is about 400 boards a week, two shifts.

##### 2 Orientation

The keypad cable edge (J3) faces the operator so the keypad cable can be plugged in with the board in the nest. Primary side up.

##### 3 Net classes

Class A nets have to be probed. The test doesn't work without them. Class B nets are for diagnostics. I want all of them, and I would take a small probe over a lost net, but if two nets truly can't both be reached then the A net wins.

One probe per net unless the table says otherwise. All the B nets count the same.

##### 4 Powered run

Currents in the table are the steady current on that net during the run. Each run lasts 90 seconds, so treat it as continuous. Where Sense says Yes, the net needs one more probe for the Kelvin sense line, in addition to the probes carrying current. The sense line itself carries no current.

##### 5 Net list

| \#  | Net       | Class | Current, A | Sense | Remarks                                |
|-----|-----------|-------|------------|-------|----------------------------------------|
| 1   | ACC_DET   | B     |            |       |                                        |
| 2   | ACC_RX    | A     |            |       |                                        |
| 3   | ACC_TX    | A     |            |       |                                        |
| 4   | ADC_IM1   | A     |            |       |                                        |
| 5   | ADC_IM2   | A     |            |       |                                        |
| 6   | ADC_NTC   | B     |            |       |                                        |
| 7   | ADC_REF   | A     |            |       |                                        |
| 8   | ADC_VBUS  | A     |            |       |                                        |
| 9   | AUX_RX    | A     |            |       |                                        |
| 10  | AUX_TX    | A     |            |       |                                        |
| 11  | BOOT0     | A     |            |       |                                        |
| 12  | BOOT_U3   | B     |            |       |                                        |
| 13  | BUZZ_DRV  | A     |            |       |                                        |
| 14  | BUZZ_RTN  | A     |            |       |                                        |
| 15  | COLL_INT  | B     |            |       |                                        |
| 16  | CP1_HI    | B     |            |       |                                        |
| 17  | CP2_HI    | B     |            |       |                                        |
| 18  | DRV_EN1   | A     |            |       |                                        |
| 19  | DRV_EN2   | A     |            |       |                                        |
| 20  | DRV_FLT1  | A     |            |       |                                        |
| 21  | DRV_FLT2  | A     |            |       |                                        |
| 22  | EE_WP     | B     |            |       |                                        |
| 23  | EN_BUCK   | B     |            |       |                                        |
| 24  | FAN_TACH  | B     |            |       |                                        |
| 25  | FB_BUCK   | A     |            |       |                                        |
| 26  | GM1A_HI   | A     |            |       |                                        |
| 27  | GM1A_LO   | A     |            |       |                                        |
| 28  | GM1B_HI   | A     |            |       |                                        |
| 29  | GM1B_LO   | A     |            |       |                                        |
| 30  | GM2A_HI   | A     |            |       |                                        |
| 31  | GM2A_LO   | A     |            |       |                                        |
| 32  | GM2B_HI   | A     |            |       |                                        |
| 33  | GM2B_LO   | A     |            |       |                                        |
| 34  | GND_PWR   | A     | 16         | Yes   | supply return                          |
| 35  | GND_SIG   | A     |            |       | three probes, at three separate points |
| 36  | HALL1_A   | A     |            |       |                                        |
| 37  | HALL1_B   | A     |            |       |                                        |
| 38  | HALL1_Z   | B     |            |       |                                        |
| 39  | HALL2_A   | A     |            |       |                                        |
| 40  | HALL2_B   | A     |            |       |                                        |
| 41  | HALL2_Z   | B     |            |       |                                        |
| 42  | HALL_PWR  | A     |            |       |                                        |
| 43  | I2C_SCL   | A     |            |       |                                        |
| 44  | I2C_SDA   | A     |            |       |                                        |
| 45  | ID0       | B     |            |       |                                        |
| 46  | ID1       | B     |            |       |                                        |
| 47  | ID2       | B     |            |       |                                        |
| 48  | ISNS1_N   | A     |            |       |                                        |
| 49  | ISNS1_P   | A     |            |       |                                        |
| 50  | ISNS2_N   | A     |            |       |                                        |
| 51  | ISNS2_P   | A     |            |       |                                        |
| 52  | KEY_DN    | A     |            |       |                                        |
| 53  | KEY_LED   | B     |            |       |                                        |
| 54  | KEY_M1    | A     |            |       |                                        |
| 55  | KEY_M2    | A     |            |       |                                        |
| 56  | KEY_M3    | B     |            |       |                                        |
| 57  | KEY_MEM   | A     |            |       |                                        |
| 58  | KEY_UP    | A     |            |       |                                        |
| 59  | KEY_WAKE  | A     |            |       |                                        |
| 60  | LED_PWM   | B     |            |       |                                        |
| 61  | LED_STAT  | B     |            |       | optical check is the fallback          |
| 62  | LIN_BUS   | A     |            |       |                                        |
| 63  | LIN_EN    | B     |            |       |                                        |
| 64  | LIN_WAKE  | B     |            |       |                                        |
| 65  | M1_A      | A     | 8.5        | Yes   | motor 1 load                           |
| 66  | M1_B      | A     | 8.5        | Yes   | motor 1 load                           |
| 67  | M2_A      | A     | 8.5        | Yes   | motor 2 load                           |
| 68  | M2_B      | A     | 8.5        | Yes   | motor 2 load                           |
| 69  | NRST      | A     |            |       | held low during flash                  |
| 70  | NTC_BRD   | B     |            |       |                                        |
| 71  | OC_TRIP   | A     |            |       | trip threshold                         |
| 72  | OSC_IN    | B     |            |       |                                        |
| 73  | OSC_OUT   | B     |            |       |                                        |
| 74  | PG_5V     | A     |            |       |                                        |
| 75  | PRECHG    | A     |            |       |                                        |
| 76  | RLY_DRV   | A     |            |       |                                        |
| 77  | RLY_FB    | A     |            |       |                                        |
| 78  | SNUB1     | B     |            |       |                                        |
| 79  | SNUB2     | B     |            |       |                                        |
| 80  | SPARE_IO1 | B     |            |       |                                        |
| 81  | SPARE_IO2 | B     |            |       |                                        |
| 82  | SPI_CLK   | A     |            |       |                                        |
| 83  | SPI_CS1   | A     |            |       |                                        |
| 84  | SPI_CS2   | B     |            |       |                                        |
| 85  | SPI_MISO  | A     |            |       |                                        |
| 86  | SPI_MOSI  | A     |            |       |                                        |
| 87  | SWCLK     | A     |            |       |                                        |
| 88  | SWDIO     | A     |            |       |                                        |
| 89  | SWO       | B     |            |       |                                        |
| 90  | SW_BUCK   | A     |            |       |                                        |
| 91  | TILT_INT  | B     |            |       |                                        |
| 92  | TILT_VDD  | A     |            |       |                                        |
| 93  | UART1_RX  | A     |            |       |                                        |
| 94  | UART1_TX  | A     |            |       |                                        |
| 95  | USB_DM    | A     |            |       |                                        |
| 96  | USB_DP    | A     |            |       |                                        |
| 97  | USB_VBUS  | A     |            |       |                                        |
| 98  | V12       | A     | 4.5        |       | fan and relay load                     |
| 99  | V3V3      | A     | 1.2        |       |                                        |
| 100 | V5        | A     | 3          |       |                                        |
| 101 | V5_ACC    | A     | 6          |       | accessory load                         |
| 102 | VIN24     | A     | 16         | Yes   | 24 V supply in                         |
| 103 | VREF_2V5  | A     |            |       |                                        |
| 104 | WDT_KICK  | B     |            |       |                                        |

Issue 1 2026-01-20 first issue. Issue 2 2026-02-05 added GND_SIG points, raised M1/M2 load to 8.5 A.

## hole\_coupon\_log.csv

[Open the file](inputs/hole_coupon_log.csv) · CSV table, 5 KB

| DATE | COUPON | TOOL | MATERIAL | THK\_IN | TOOL\_TYPE | HITS\_ON\_TOOL | HOLES\_GAGED | DEV\_MIN | DEV\_AVG | DEV\_MAX | BY | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # DEV = FINISHED HOLE MINUS TOOL NOMINAL, IN .0001 INCH, PIN GAGED AFTER 24 HR |   |   |   |   |   |   |   |   |   |   |   |   |
| 2025-02-18 | C-411 | 1/16 | ESD acetal | .250 | HSS | 299 | 10 | -21 | -17.5 | -15 | NM |   |
| 2025-02-21 | C-412 | #52 | ESD acetal | .250 | HSS | 270 | 10 | -22 | -18.0 | -14 | NM |   |
| 2025-03-03 | C-413 | #60 | G-10/FR-4 | .375 | carbide | 891 | 10 | -6 | -4.5 | -2 | NM |   |
| 2025-03-10 | C-415 | 0.95 mm | G-10/FR-4 | .375 | carbide | 699 | 10 | -5 | -4.5 | -3 | FB |   |
| 2025-03-12 | C-417 | #53 | G-10/FR-4 | .375 | carbide | 610 | 10 | -9 | -5.5 | -3 | NM |   |
| 2025-03-17 | C-419 | #50 | G-10/FR-4 | .375 | carbide | 378 | 10 | -8 | -6.5 | -4 | NM |   |
| 2025-03-18 | C-420 | #42 | ESD acetal | .250 | HSS | 358 | 10 | -29 | -24.5 | -21 | NM |   |
| 2025-03-20 | C-421 | #56 | ESD acetal | .250 | HSS | 305 | 10 | -22 | -17.5 | -14 | NM |   |
| 2025-03-25 | C-422 | #56 | ESD acetal | .250 | carbide | 7 | 10 | -21 | -17.0 | -14 | NM |   |
| 2025-04-01 | C-424 | #31 | G-10/FR-4 | .375 | carbide | 311 | 10 | -11 | -8.5 | -6 | NM |   |
| 2025-04-07 | C-425 | #30 | G-10/FR-4 | .375 | carbide | 73 | 10 | -11 | -9.0 | -6 | FB |   |
| 2025-04-14 | C-426 | #7 | ESD acetal | .250 | HSS | 352 | 10 | -35 | -30.0 | -25 | NM |   |
| 2025-04-16 | C-427 | 1/8 | G-10/FR-4 | .375 | carbide | 417 | 10 | -11 | -9.0 | -6 | NM |   |
| 2025-04-18 | C-429 | 1.45 mm | G-10/FR-4 | .375 | carbide | 735 | 10 | -9 | -5.5 | -3 | NM |   |
| 2025-04-25 | C-430 | 13/64 | ESD acetal | .250 | HSS | 45 | 10 | -34 | -29.5 | -25 | NM |   |
| 2025-04-28 | C-431 | 1.00 mm | G-10/FR-4 | .375 | carbide | 507 | 10 | -6 | -4.0 | -2 | FB |   |
| 2025-05-05 | C-432 | #61 | G-10/FR-4 | .375 | carbide | 266 | 10 | -5 | -4.0 | -3 | NM |   |
| 2025-05-07 | C-433 | #51 | G-10/FR-4 | .375 | carbide | 2350 | 10 | -19 | -16.0 | -12 | NM | tool worn, pulled |
| 2025-05-12 | C-434 | #46 | ESD acetal | .250 | HSS | 388 | 10 | -30 | -24.5 | -20 | NM |   |
| 2025-05-15 | C-436 | 1.45 mm | G-10/FR-4 | .375 | carbide | 435 | 10 | -8 | -6.0 | -4 | FB |   |
| 2025-05-19 | C-437 | #50 | G-10/FR-4 | .375 | carbide | 562 | 10 | -8 | -5.5 | -3 | FB |   |
| 2025-05-27 | C-438 | 3/16 | ESD acetal | .250 | HSS | 265 | 10 | -35 | -31.0 | -26 | FB |   |
| 2025-06-04 | C-440 | 1.00 mm | G-10/FR-4 | .375 | carbide | 456 | 10 | -6 | -4.0 | -2 | NM |   |
| 2025-06-12 | C-441 | #52 | G-10/FR-4 | .375 | carbide | 122 | 10 | -9 | -7.0 | -4 | NM |   |
| 2025-06-20 | C-443 | 13/64 | ESD acetal | .250 | HSS | 135 | 10 | -34 | -29.5 | -26 | NM |   |
| 2025-06-25 | C-444 | #56 | ESD acetal | .250 | HSS | 33 | 10 | -22 | -18.0 | -15 | NM |   |
| 2025-06-30 | C-445 | #52 | G-10/FR-4 | .375 | carbide | 81 | 10 | -8 | -5.5 | -3 | NM |   |
| 2025-07-03 | C-446 | #30 | ESD acetal | .250 | HSS | 14 | 10 | -29 | -25.0 | -21 | NM |   |
| 2025-07-07 | C-448 | #53 | G-10/FR-4 | .375 | carbide | 117 | 10 | -9 | -7.0 | -4 | FB |   |
| 2025-07-15 | C-449 | #54 | G-10/FR-4 | .375 | carbide | 397 | 10 | -8 | -5.5 | -3 | NM |   |
| 2025-07-17 | C-450 | 5/64 | ESD acetal | .250 | HSS | 210 | 10 | -29 | -25.0 | -21 | FB |   |
| 2025-07-18 | C-451 | #57 | ESD acetal | .250 | HSS | 204 | 10 | -22 | -19.0 | -15 | FB |   |
| 2025-07-21 | C-452 | 3/32 | ESD acetal | .250 | HSS | 40 | 10 | -29 | -25.0 | -20 | NM |   |
| 2025-07-22 | C-454 | #51 | G-10/FR-4 | .375 | carbide | 298 | 10 | -8 | -6.0 | -3 | NM |   |
| 2025-07-29 | C-455 | #53 | G-10/FR-4 | .375 | carbide | 329 | 10 | -8 | -6.0 | -4 | NM |   |
| 2025-08-06 | C-456 | #50 | G-10/FR-4 | .375 | carbide | 251 | 10 | -8 | -6.0 | -4 | FB |   |
| 2025-08-11 | C-457 | 3/16 | ESD acetal | .250 | HSS | 104 | 10 | -34 | -29.5 | -26 | NM |   |
| 2025-08-18 | C-458 | #46 | ESD acetal | .250 | HSS | 381 | 10 | -30 | -25.5 | -20 | FB |   |
| 2025-08-26 | C-459 | 1/8 | ESD acetal | .250 | HSS | 156 | 10 | -30 | -25.0 | -21 | NM |   |
| 2025-09-02 | C-461 | #54 | G-10/FR-4 | .375 | carbide | 1980 | 10 | -18 | -14.5 | -11 | FB | tool worn, pulled |
| 2025-09-03 | C-463 | #31 | G-10/FR-4 | .375 | carbide | 280 | 10 | -12 | -9.5 | -7 | NM |   |
| 2025-09-04 | C-464 | #52 | ESD acetal | .250 | carbide | 122 | 10 | -21 | -17.5 | -15 | FB |   |
| 2025-09-09 | C-465 | #50 | G-10/FR-4 | .375 | carbide | 521 | 10 | -8 | -5.5 | -4 | NM |   |
| 2025-09-10 | C-466 | 1.45 mm | G-10/FR-4 | .375 | carbide | 885 | 10 | -9 | -6.5 | -3 | FB |   |
| 2025-09-17 | C-467 | 1/32 | ESD acetal | .250 | HSS | 394 | 10 | -21 | -17.5 | -14 | FB |   |
| 2025-09-24 | C-468 | #46 | ESD acetal | .250 | HSS | 49 | 10 | -29 | -25.0 | -21 | FB |   |
| 2025-09-26 | C-469 | #53 | G-10/FR-4 | .375 | carbide | 228 | 10 | -9 | -5.5 | -3 | NM |   |
| 2025-10-06 | C-471 | 1/8 | G-10/FR-4 | .375 | carbide | 679 | 10 | -11 | -9.0 | -7 | NM |   |
| 2025-10-13 | C-472 | 13/64 | ESD acetal | .250 | HSS | 345 | 10 | -34 | -30.0 | -25 | NM |   |
| 2025-10-14 | C-473 | #53 | G-10/FR-4 | .375 | carbide | 857 | 10 | -9 | -6.0 | -3 | NM |   |
| 2025-10-20 | C-474 | 3/32 | ESD acetal | .250 | HSS | 255 | 10 | -30 | -25.0 | -21 | NM |   |
| 2025-10-27 | C-475 | #31 | G-10/FR-4 | .375 | carbide | 244 | 10 | -12 | -9.5 | -7 | NM |   |
| 2025-10-28 | C-477 | #57 | ESD acetal | .250 | carbide | 350 | 10 | -21 | -17.5 | -14 | NM |   |
| 2025-11-03 | C-479 | #54 | G-10/FR-4 | .375 | carbide | 584 | 10 | -8 | -6.0 | -3 | NM |   |
| 2025-11-06 | C-480 | #30 | G-10/FR-4 | .375 | carbide | 129 | 10 | -12 | -8.5 | -6 | FB |   |
| 2025-11-07 | C-481 | #52 | G-10/FR-4 | .375 | carbide | 864 | 10 | -8 | -5.5 | -3 | NM |   |
| 2025-11-10 | C-482 | 1.45 mm | G-10/FR-4 | .375 | carbide | 706 | 10 | -9 | -6.0 | -3 | FB |   |
| 2025-11-13 | C-483 | 0.95 mm | G-10/FR-4 | .375 | carbide | 196 | 10 | -5 | -3.0 | -2 | NM |   |

… (10 more rows in the original file)

## tool\_crib\_2026-01-30.xlsx

[Open the file](inputs/tool_crib_2026-01-30.xlsx) · Excel workbook, 9 KB

**Sheet: Drills**

| Tool crib - drills on hand   (count 2026-01-30, L. Little) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Bin | Size | Type | Shank | Flute length, incl. point (in) | On hand | Remarks |
| C1-01 | 0.80 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.394 | 12 |   |
| C1-02 | #67 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.354 | 5 |   |
| C1-03 | 0.85 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.394 | 8 |   |
| C1-04 | #65 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.394 | 4 |   |
| C1-05 | 0.95 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.394 | 6 |   |
| C1-06 | #62 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.433 | 7 |   |
| C1-07 | #61 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.315 | 22 | regrind lot, OK |
| C1-08 | 1.00 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.472 | 9 |   |
| C1-09 | #60 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.433 | 11 |   |
| C1-10 | 1.10 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.472 | 6 |   |
| C1-11 | #57 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.433 | 3 |   |
| C1-12 | #56 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.433 | 8 |   |
| C2-01 | 1.20 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.472 | 10 |   |
| C2-02 | 1.30 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.472 | 5 |   |
| C2-03 | #55 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.472 | 4 |   |
| C2-04 | 1.35 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.472 | 6 |   |
| C2-05 | #54 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.39 | 19 |   |
| C2-06 | 1.40 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.472 | 7 |   |
| C2-07 | 1.45 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.472 | 4 |   |
| C2-08 | #53 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.472 | 5 |   |
| C2-09 | 1.60 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.472 | 6 |   |
| C2-10 | #52 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.472 | 3 |   |
| C2-11 | 1.65 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.512 | 4 |   |
| C2-12 | #51 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.512 | 26 | standard head drill |
| C3-01 | 1.70 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.512 | 9 |   |
| C3-02 | 1.75 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.512 | 6 |   |
| C3-03 | #50 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.512 | 8 |   |
| C3-04 | 1.80 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.512 | 5 |   |
| C3-05 | #49 | Solid carbide, 130° pt | 1/8 shank, ring set | 0.512 | 2 | reorder |
| C3-06 | 2.00 mm | Solid carbide, 130° pt | 1/8 shank, ring set | 0.512 | 7 |   |
| C3-07 | 3.00 mm | Solid carbide, 130° pt | straight shank | 0.748 | 4 |   |
| C3-08 | #31 | Solid carbide, 130° pt | straight shank | 0.748 | 5 |   |
| C3-09 | 1/8 | Solid carbide, 130° pt | straight shank | 0.748 | 6 |   |
| C3-10 | #30 | Solid carbide, 130° pt | straight shank | 0.748 | 3 |   |
| H1-01 | 1/32 | HSS jobber, 118° pt | straight shank | 0.5 | 10 |   |
| H1-02 | #66 | HSS jobber, 118° pt | straight shank | 0.5 | 6 |   |
| H1-03 | #65 | HSS jobber, 118° pt | straight shank | 0.563 | 5 |   |
| H1-04 | #61 | HSS jobber, 118° pt | straight shank | 0.688 | 10 |   |
| H1-05 | #60 | HSS jobber, 118° pt | straight shank | 0.688 | 12 |   |
| H1-06 | #57 | HSS jobber, 118° pt | straight shank | 0.75 | 6 |   |
| H1-07 | #56 | HSS jobber, 118° pt | straight shank | 0.75 | 10 |   |
| H1-08 | 3/64 | HSS jobber, 118° pt | straight shank | 0.75 | 12 |   |
| H1-09 | #54 | HSS jobber, 118° pt | straight shank | 0.875 | 9 |   |
| H1-10 | #53 | HSS jobber, 118° pt | straight shank | 0.875 | 11 |   |
| H1-11 | 1/16 | HSS jobber, 118° pt | straight shank | 0.875 | 20 |   |
| H1-12 | #52 | HSS jobber, 118° pt | straight shank | 0.875 | 8 |   |
| H2-01 | #51 | HSS jobber, 118° pt | straight shank | 1 | 14 |   |
| H2-02 | #50 | HSS jobber, 118° pt | straight shank | 1 | 12 |   |
| H2-03 | #48 | HSS jobber, 118° pt | straight shank | 1 | 9 |   |
| H2-04 | 5/64 | HSS jobber, 118° pt | straight shank | 1 | 16 |   |
| H2-05 | #46 | HSS jobber, 118° pt | straight shank | 1.125 | 4 |   |
| H2-06 | #45 | HSS jobber, 118° pt | straight shank | 1.125 | 6 |   |
| H2-07 | #43 | HSS jobber, 118° pt | straight shank | 1.25 | 8 |   |
| H2-08 | #42 | HSS jobber, 118° pt | straight shank | 1.25 | 9 |   |
| H2-09 | 3/32 | HSS jobber, 118° pt | straight shank | 1.25 | 15 |   |
| H2-10 | #31 | HSS jobber, 118° pt | straight shank | 1.625 | 8 |   |
| H2-11 | 1/8 | HSS jobber, 118° pt | straight shank | 1.625 | 24 |   |
| H2-12 | #30 | HSS jobber, 118° pt | straight shank | 1.625 | 14 |   |

… (13 more rows in the original file)

**Sheet: Reamers &amp; pins**

| Tool crib - chucking reamers, tooling pins, probes |   |   |   |   |
|---|---|---|---|---|
| Bin | Item | Description | On hand | Remarks |
| R1-01 | REAMER .1855 | HSS chucking, straight flute | 1 |   |
| R1-02 | REAMER .1865 | HSS chucking, straight flute | 2 |   |
| R1-03 | REAMER .1870 | HSS chucking, straight flute | 2 |   |
| R1-04 | REAMER .1875 | HSS chucking, straight flute | 1 |   |
| R1-05 | REAMER .1880 | HSS chucking, straight flute | 2 |   |
| R1-06 | REAMER .2500 | HSS chucking, straight flute | 1 |   |
| P2-01 | TP-R-1180 | Tooling pin, round, .1180 locating dia | 6 |   |
| P2-02 | TP-R-1220 | Tooling pin, round, .1220 locating dia | 8 |   |
| P2-03 | TP-R-1240 | Tooling pin, round, .1240 locating dia | 10 |   |
| P2-04 | TP-R-1250 | Tooling pin, round, .1250 locating dia | 4 |   |
| P2-05 | TP-D-1220 | Tooling pin, diamond, .1220 across lands | 5 |   |
| P2-06 | TP-D-1240 | Tooling pin, diamond, .1240 across lands | 7 |   |
| P2-07 | TP-D-1250 | Tooling pin, diamond, .1250 across lands | 2 |   |
|   | All TP pins | Shank .1875 +.0002/-.0000, press fit, runs to .430 above mounting face; locating dia from there to 1.000 |   | from pin vendor sheet |
| K1-01 | BK-100R / BK-100-B / BK-100-H | Receptacle / spear tip / serrated tip | 240 / 310 / 65 |   |
| K1-02 | BK-075R / BK-075-B / BK-075-H | Receptacle / spear tip / serrated tip | 60 / 48 / 20 |   |
| K1-03 | BK-050R / BK-050-B | Receptacle / spear tip | 25 / 22 |   |
| K1-04 | BK-187R / BK-187-H | Receptacle / serrated tip | 6 / 6 |   |
