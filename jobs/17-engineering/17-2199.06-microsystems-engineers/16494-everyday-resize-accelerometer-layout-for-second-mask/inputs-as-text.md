# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HL20-DT-02\_design\_targets.pdf

[Open the file](inputs/HL20-DT-02_design_targets.pdf) · PDF, 132 KB

```
--- page 1 of 2 ---
Corlears Instrument Company   HL20-DT-02 issue 2
Page 1
HL20 accelerometer die: design targets
Document HL20-DT-02, issue 2, 4 May 2026. Owner: Latoya Hussain, Systems. Applies to all DEV revisions.
In-plane (x) capacitive accelerometer for long-term building and bridge monitoring. Single-mask 25 µm SOI, vapor
HF release, packaged at 1 bar nitrogen with the CI-118 readout chip.
1. Functional targets
Item
Target
Limits
Note
Resonance f0, x, zero bias
1500 Hz
1380 to 1620 Hz every die
Put the design centre within
±2% of 1500 Hz
Moving mass
as designed
84 µg minimum
Noise floor
C0 per side (S1, S2)
1.5 pF
1.4 to 1.6 pF
CI-118 input range
Shock stop
engages before fingers
touch
Finished stop gap at least 0.25
µm less than finished sense gap
Both directions
2. Finished dimensions, in silicon
ID
Feature
Finished, µm
Tolerance, µm
FLX
Flexure leg width
Set by f0 (4.00 at rev A)
±0.10
RF, SF
Rotor and stator finger width
4.00
±0.20
GS
Sense gap
2.50
±0.15
GB
Back gap
7.50
±0.30
STP
Shock stop gap
2.00
±0.20
HOL
Release hole, square
10.0
±0.5
Release hole pitch
Set by the foundry release rule
A finished dimension is the mean of the top and bottom CD. The tolerance on the mean of a lot is the same as on a
single die.
3. Fixed items
These are tied to the CI-118, the probe card or the package and do not change between DEV revisions: die outline
2600 x 1900 µm, pad positions and sizes, plate outline 1800 x 900 µm, finger cell pitch 18.00 µm, 46 cells in each of
four banks, finger length 150 µm and overlap 140 µm, flexure leg length 400 µm and leg centrelines (x = ±928 and
±966 µm).

--- page 2 of 2 ---
Corlears Instrument Company   HL20-DT-02 issue 2
Page 2
4. Plan view and dimension IDs
Plan view shown at rev A. Blue is silicon, yellow is metal. Detail A is stretched in x.
```

## HL20\_CD\_sheet\_revA.xlsx

[Open the file](inputs/HL20_CD_sheet_revA.xlsx) · Excel workbook, 12 KB

**Sheet: Dims**

| HL20 DEV - critical dimension sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Layout rev: A    File: HL20\_DEV\_revA.dxf    Date: 12 Jun 2026    By: T. Franklin    All dims um, finished = mid-height |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Feature | Layer | Type | Target finished | Tol +/- | Bias per edge, edge 1 | Bias per edge, edge 2 | Drawn | Predicted finished | Within tol? | Guide limit (drawn) | Guide ref | Rule OK? |
| FLX | Flexure leg width | SOI | line | 4 | 0.1 | 0.1 | 0.1 | 4.2 | 4 | Y | 3 | L1 | Y |
| RF | Rotor finger width | SOI | line | 4 | 0.2 | 0.1 | 0.1 | 4.2 | 4 | Y | 3 | L1 | Y |
| SF | Stator finger width | SOI | line | 4 | 0.2 | 0.1 | 0.1 | 4.2 | 4 | Y | 3 | L1 | Y |
| GS | Sense gap | SOI | space | 2.5 | 0.15 | 0.1 | 0.1 | 2.3 | 2.5 | Y | 1.8 | S1 | Y |
| GB | Back gap | SOI | space | 7.5 | 0.3 | 0.1 | 0.1 | 7.3 | 7.5 | Y | 1.8 | S1 | Y |
| STP | Shock stop gap | SOI | space | 2 | 0.2 | 0.1 | 0.1 | 1.8 | 2 | Y | 1.8 | S1 | Y |
| HOL | Release hole, square | HOLE | space | 10 | 0.5 | 0.1 | 0.1 | 9.8 | 10 | Y | 4 | H1 | Y |
| Finger cell check (RF+GS+SF+GB, drawn) = 18.00 |   |   |   |   |   |   |   | 18 |   |   |   |   |   |
| Aspect ratio, narrowest drawn trench (guide S2, max 14) |   |   |   |   |   |   |   | 13.8889 |   |   |   |   |   |
| Release hole pitch, X |   |   |   |   |   |   |   | 45 |   |   |   |   |   |
| Release hole pitch, Y |   |   |   |   |   |   |   | 45 |   |   |   |   |   |
| Farthest point to etch edge, plate, drawn |   |   |   |   |   |   |   | 24.8902 | Y |   |   |   |   |
| Guide R3 limit (guide rev 4.1) |   |   |   |   |   |   |   | 25 |   |   |   |   |   |
| Holes in each plate-to-flexure arm |   |   |   |   |   |   |   | 3 |   |   |   |   |   |
| Bias: 0.10 um per edge everywhere, from guide rev 4.1 table 2 (no lot data yet). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plate outline, anchors, trusses and other non-critical edges are drawn at nominal, no bias. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: f0 calc**

| Moving mass and resonance from finished dims |   |   |   |
|---|---|---|---|
| Quantity | Value | Unit | Note |
| Device thickness | 25 | um |   |
| Young's modulus, &lt;110&gt; | 169 | GPa | legs run along y, flat &lt;110&gt; |
| Density | 2330 | kg/m3 |   |
| Plate X | 1800 | um |   |
| Plate Y | 900 | um |   |
| Holes in plate | 800 |   |   |
| Hole, finished | 10 | um |   |
| Rotor fingers | 184 |   | 46 x 4 banks |
| Rotor finger length | 150 | um |   |
| Rotor finger width, finished | 4 | um |   |
| Arms, net area (both) | 5800 | um2 | 32 x 100 each, less holes |
| Trusses, effective area | 920 | um2 | move at half amplitude, so 1/4 mass |
| Moving mass | 96.5272 | ug | legs neglected |
| Flexure leg length | 400 | um |   |
| Flexure leg width, finished | 4 | um |   |
| Stiffness, x | 8.45 | N/m | 4 folded flexures, 2 legs in series each |
| f0, ideal | 1489.1 | Hz | zero bias, rigid anchors and trusses |
| f0 target | 1500 | Hz | HL20-DT-02 |
| Difference | -0.0073 |   |   |
| Finger overlap | 140 | um |   |
| C0 per side | 1.5205 | pF | S1 or S2, two banks in parallel |

**Sheet: Rev log**

| Rev | Date | By | Change |
|---|---|---|---|
| P1 | 2026-05-15 | TF | Plan layout for review |
| P2 | 2026-05-29 | TF | Finger banks from 44 to 46 per bank. Stop nub moved to anchor neck |
| A | 2026-06-12 | TF | Released to Oriskany, 0.10 um per edge bias from guide rev 4.1 |

## HL20\_DEV\_revA.dxf

[Open the file](inputs/HL20_DEV_revA.dxf) · CAD drawing (DXF), 216 KB

```
Drawing with 1,243 objects on the layers 0, Defpoints, DIE, SOI, HOLE, METAL, NOTES
Text in the drawing:
HL20 ACCELEROMETER DIE  DEV  REV A
DRAWN T. FRANKLIN  2026-06-12   UNITS UM   DIE 2600 X 1900   SENSE AXIS = X
PM
PM
S1
S1
S2
S2
GND
```

## HL20\_revA\_metrology.xlsx

[Open the file](inputs/HL20_revA_metrology.xlsx) · Excel workbook, 11 KB

**Sheet: Lot**

| HL20 DEV rev A - first silicon metrology |   |
|---|---|
| Foundry lot | OM26-0871 |
| Wafers received | 6 (W01, W03, W05, W07, W09, W11) |
| Wafers measured | W03, W07, W11 |
| SOI | 25 um device / 4 um BOX / 400 um handle, (100), flat &lt;110&gt; |
| Device thickness (FTIR, mean of 3) | 25.0 um |
| Layout | HL20\_DEV\_revA.dxf |
| Measured by | Leilani Adams |
| SEM dates | 27 Oct - 30 Oct 2026 |
| Probe date | 3 Nov 2026 |
| Sites | C, N, E, S, W = centre and four dies 60 mm out (150 mm wafer) |
| CD-SEM | Cleaved and tilted, top CD just under the scallops, bottom CD 1 um above BOX. +/-0.02 um repeatability. |
| Resonance | Vacuum probe, electrostatic drive, swept at 0.1 / 0.2 / 0.3 V and extrapolated to zero bias. |
| PCM ladder | Foundry drop-in trench ladder, same lot, same etch. Mean of 5 sites on W07, mid-height. |

**Sheet: CD-SEM**

| Wafer | Site | Feature | Description | Drawn (um) | Top CD (um) | Bottom CD (um) | Remark |
|---|---|---|---|---|---|---|---|
| W03 | C | FLX | Flexure leg, outer, upper left | 4.2 | 3.38 | 3.51 |   |
| W03 | C | RF | Rotor finger, mid bank S1 | 4.2 | 3.72 | 3.84 |   |
| W03 | C | SF | Stator finger, mid bank S1 | 4.2 | 3.71 | 3.82 |   |
| W03 | C | GS | Sense gap (small) | 2.3 | 2.72 | 2.59 |   |
| W03 | C | GB | Back gap (large) | 7.3 | 7.87 | 7.76 |   |
| W03 | C | STP | Shock stop gap, left | 1.8 | 2.18 | 2.06 |   |
| W03 | C | HOL | Release hole, plate centre | 9.8 | 10.42 | 10.31 |   |
| W03 | N | FLX | Flexure leg, outer, upper left | 4.2 | 3.33 | 3.45 |   |
| W03 | N | RF | Rotor finger, mid bank S1 | 4.2 | 3.68 | 3.8 |   |
| W03 | N | SF | Stator finger, mid bank S1 | 4.2 | 3.66 | 3.79 |   |
| W03 | N | GS | Sense gap (small) | 2.3 | 2.73 | 2.62 |   |
| W03 | N | GB | Back gap (large) | 7.3 | 7.91 | 7.79 |   |
| W03 | N | STP | Shock stop gap, left | 1.8 | 2.18 | 2.08 |   |
| W03 | N | HOL | Release hole, plate centre | 9.8 | 10.45 | 10.33 |   |
| W03 | E | FLX | Flexure leg, outer, upper left | 4.2 | 3.33 | 3.44 |   |
| W03 | E | RF | Rotor finger, mid bank S1 | 4.2 | 3.66 | 3.78 |   |
| W03 | E | SF | Stator finger, mid bank S1 | 4.2 | 3.66 | 3.78 |   |
| W03 | E | GS | Sense gap (small) | 2.3 | 2.75 | 2.63 |   |
| W03 | E | GB | Back gap (large) | 7.3 | 7.92 | 7.81 |   |
| W03 | E | STP | Shock stop gap, left | 1.8 | 2.2 | 2.07 |   |
| W03 | E | HOL | Release hole, plate centre | 9.8 | 10.45 | 10.33 |   |
| W03 | S | FLX | Flexure leg, outer, upper left | 4.2 | 3.35 | 3.45 |   |
| W03 | S | RF | Rotor finger, mid bank S1 | 4.2 | 3.69 | 3.81 |   |
| W03 | S | SF | Stator finger, mid bank S1 | 4.2 | 3.66 | 3.81 |   |
| W03 | S | GS | Sense gap (small) | 2.3 | 2.73 | 2.61 |   |
| W03 | S | GB | Back gap (large) | 7.3 | 7.91 | 7.79 |   |
| W03 | S | STP | Shock stop gap, left | 1.8 | 2.18 | 2.07 |   |
| W03 | S | HOL | Release hole, plate centre | 9.8 | 10.46 | 10.33 |   |
| W03 | W | FLX | Flexure leg, outer, upper left | 4.2 | 3.34 | 3.47 |   |
| W03 | W | RF | Rotor finger, mid bank S1 | 4.2 | 3.69 | 3.82 |   |
| W03 | W | SF | Stator finger, mid bank S1 | 4.2 | 3.71 | 3.81 |   |
| W03 | W | GS | Sense gap (small) | 2.3 | 2.73 | 2.59 |   |
| W03 | W | GB | Back gap (large) | 7.3 | 7.9 | 7.78 |   |
| W03 | W | STP | Shock stop gap, left | 1.8 | 2.19 | 2.04 |   |
| W03 | W | HOL | Release hole, plate centre | 9.8 | 10.42 | 10.31 |   |
| W07 | C | FLX | Flexure leg, outer, upper left | 4.2 | 3.34 | 3.45 |   |
| W07 | C | RF | Rotor finger, mid bank S1 | 4.2 | 3.67 | 3.8 |   |
| W07 | C | SF | Stator finger, mid bank S1 | 4.2 | 3.69 | 3.8 |   |
| W07 | C | GS | Sense gap (small) | 2.3 | 2.73 | 2.61 |   |
| W07 | C | GB | Back gap (large) | 7.3 | 7.9 | 7.79 |   |
| W07 | C | STP | Shock stop gap, left | 1.8 | 2.18 | 2.05 |   |
| W07 | C | HOL | Release hole, plate centre | 9.8 | 10.44 | 10.32 |   |
| W07 | N | FLX | Flexure leg, outer, upper left | 4.2 | 3.32 | 3.44 |   |
| W07 | N | RF | Rotor finger, mid bank S1 | 4.2 | 3.67 | 3.8 |   |
| W07 | N | SF | Stator finger, mid bank S1 | 4.2 | 3.66 | 3.79 |   |
| W07 | N | GS | Sense gap (small) | 2.3 | 2.74 | 2.62 |   |
| W07 | N | GB | Back gap (large) | 7.3 | 7.91 | 7.81 |   |
| W07 | N | STP | Shock stop gap, left | 1.8 | 2.2 | 2.1 |   |
| W07 | N | HOL | Release hole, plate centre | 9.8 | 10.48 | 10.36 |   |
| W07 | E | FLX | Flexure leg, outer, upper left | 4.2 | 3.33 | 3.43 |   |
| W07 | E | RF | Rotor finger, mid bank S1 | 4.2 | 3.68 | 3.79 |   |
| W07 | E | SF | Stator finger, mid bank S1 | 4.2 | 3.68 | 3.8 |   |
| W07 | E | GS | Sense gap (small) | 2.3 | 2.75 | 2.63 |   |
| W07 | E | GB | Back gap (large) | 7.3 | 7.92 | 7.8 |   |
| W07 | E | STP | Shock stop gap, left | 1.8 | 2.21 | 2.09 |   |
| W07 | E | HOL | Release hole, plate centre | 9.8 | 10.46 | 10.37 |   |
| W07 | S | FLX | Flexure leg, outer, upper left | 4.2 | 3.28 | 3.42 |   |
| W07 | S | RF | Rotor finger, mid bank S1 | 4.2 | 3.67 | 3.79 |   |
| W07 | S | SF | Stator finger, mid bank S1 | 4.2 | 3.65 | 3.78 |   |

… (47 more rows in the original file)

**Sheet: PCM ladder**

| Trench drawn (um) | Trench finished, mid-height (um) |
|---|---|
| 1.8 | 2.14 |
| 2 | 2.36 |
| 2.3 | 2.68 |
| 3 | 3.42 |
| 5 | 5.5 |
| 7.3 | 7.86 |
| 10 | 10.63 |
| 15 | 15.74 |
| 20 | 20.81 |
| 30 | 30.82 |
| 60 | 60.82 |

**Sheet: Resonance**

| Wafer | Site | f0, zero bias (Hz) | Q (0.1 mbar) |
|---|---|---|---|
| W03 | C | 1176 | 833 |
| W03 | N | 1153 | 980 |
| W03 | E | 1143 | 889 |
| W03 | S | 1150 | 921 |
| W03 | W | 1154 | 973 |
| W07 | C | 1149 | 822 |
| W07 | N | 1138 | 988 |
| W07 | E | 1146 | 993 |
| W07 | S | 1131 | 995 |
| W07 | W | 1149 | 881 |
| W11 | C | 1139 | 886 |
| W11 | N | 1136 | 898 |
| W11 | E | 1124 | 844 |
| W11 | S | 1124 | 852 |
| W11 | W | 1142 | 909 |

## OM-DG-25\_rev4.2\_design\_guide.pdf

[Open the file](inputs/OM-DG-25_rev4.2_design_guide.pdf) · PDF, 17 KB

```
--- page 1 of 2 ---
Oriskany Microfab   OM-DG-25 rev 4.2
Page 1
SOI-25 process: customer design guide
Oriskany Microfab, Utica, NY. Guide OM-DG-25, revision 4.2, 19 October 2026.
Rev
Date
Change
4.0
14 Jan 2025
150 mm wafers. Metal moved to lift-off
4.1
2 Mar 2026
Table 2 bias values added. S2 raised from 12 to 14
4.2
19 Oct 2026
Shorter vapor HF release. Table 4 replaced, R3 from 25 to 12 µm, R4 from 90 to 84 µm
1. Process summary
Start: (100) SOI, 25 ± 0.5 µm device layer, 4 µm buried oxide (BOX), 400 µm handle, flat along <110>. Steps: metal
lift-off (Cr/Au 20/300 nm), device DRIE to BOX, strip, timed vapor HF release, critical clean, dice-before-release
singulation.
2. Etch bias
Trenches finish wider than drawn and lines finish narrower. Customers apply their own bias: drawn data goes to
the mask shop unchanged. The loss depends on the width of the trench beside the edge. Narrow trenches lose
less per edge, and the loss levels off in trenches wider than about 20 µm. Table 2 is a starting value for a first lot.
Use lot data once you have it.
Table 2
Per edge, µm
Starting value, all features
0.10
Run to run repeatability
± 0.03
3. Device layer rules (drawn dimensions)
Table 3
Rule
Limit
G1
Mask address grid, all vertices
0.005 µm
L1
Silicon line width
3.0 µm min
L2
Silicon web between two holes, or between a hole and a trench
6.0 µm min
S1
Trench or gap width
1.8 µm min
S2
Trench aspect ratio (25 µm / drawn width)
14 max
H1
Release hole side
4.0 µm min, 20 µm max
H2
Hole area, share of plate area
20% max
M1
Metal inside silicon
5 µm min
M2
Metal pad side
80 µm min

--- page 2 of 2 ---
Oriskany Microfab   OM-DG-25 rev 4.2
Page 2
4. Release rules
Table 4
Rule
Limit
R1
Lateral undercut from any etch edge, nominal
16 µm
R2
Undercut range, all sites
14 to 18 µm
R3
Released silicon: distance from any point to the nearest drawn etch edge (hole or
trench)
12 µm max
R4
Anchored silicon: narrowest width
84 µm min
R3 applies to every part that must come free, including arms and trusses. Measure it to the corner of a hole, not to
the middle of its side, when the point is on the diagonal.
5. Layout data
Layer
Use
On mask?
SOI
Silicon that stays. Overlapping polygons are merged
Yes
HOLE
Openings cut out of SOI
Yes
METAL
Pads and die label
Yes
DIE
Die outline, one rectangle
No
NOTES
Text for people reading the file
No
Send DXF, units in micrometres, one die. Use closed polylines only on mask layers, with no text, splines, arcs or
open lines. Keep the layer names above. Do not scale or mirror. The die label on METAL must be drawn as
polygons and must show the current revision letter, matching the file name. We step the die and add alignment
marks, dicing streets and our PCM.
```

## Oriskany\_release\_change.eml

[Open the file](inputs/Oriskany_release_change.eml) · email, 2 KB

```
From: Michael Meyer <mmeyer@oriskanymicrofab.com>
To: Reggie Dixon <rdixon@corlearsinstruments.com>
Cc: Thuy Franklin <tfranklin@corlearsinstruments.com>
Date: Thu, 12 Nov 2026 10:22:41 -0500
Subject: HL20 rev B - release change and data date

Hi Reggie,

Good talking yesterday. Two things before you send us the rev B data.

1. Release. Since October every lot runs on the shorter vapor HF release. The
   old one was taking too much oxide out from under people's anchors. It's in
   guide rev 4.2 (attached), table 4. The undercut we can promise is now 14 um
   at the low end instead of 27, so R3 drops from 25 um to 12 um. Your rev A
   hole pattern won't clear under the new release. R3 is for everything that
   has to come free, so the arms and trusses as well as the plate. Your anchors
   and stator bars looked fine to us against the new R4.

2. Etch. No change to the DRIE recipe, resist or mask shop since your lot
   OM26-0871. The bias you measured on that lot is what you should expect on
   rev B. As always we don't touch your data, what you draw is what goes on
   the mask.

Same SOI stock as last time (25 um device, 4 um BOX).

You're booked on the mask order that goes out Monday 23 November. I need the
DXF by noon on Friday the 20th to run our checks. We can't waive S1 or R3 on
this one.

Best,
Mike

Michael Meyer
Customer Process Engineering
Oriskany Microfab, Utica, NY
```
