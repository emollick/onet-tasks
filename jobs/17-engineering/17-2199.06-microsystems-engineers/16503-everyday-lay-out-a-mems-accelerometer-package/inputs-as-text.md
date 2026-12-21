# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 40417\_connections.xlsx

[Open the file](inputs/40417_connections.xlsx) · Excel workbook, 9 KB

**Sheet: Package pins**

| 40417 package pins, matches board 40382 rev B |   |   |   |   |
|---|---|---|---|---|
| Lead | Net | Type | Goes to on 40382 | Note |
| 1 | CSN | In | U4-7 | Chip select, active low |
| 2 | NC |   | Soldered, no net |   |
| 3 | NC |   | Soldered, no net |   |
| 4 | NC |   | Soldered, no net |   |
| 5 | NC |   | Soldered, no net |   |
| 6 | NC |   | Soldered, no net |   |
| 7 | NC |   | Soldered, no net |   |
| 8 | NC |   | Soldered, no net |   |
| 9 | NC |   | Soldered, no net |   |
| 10 | NC |   | Soldered, no net |   |
| 11 | NC |   | Soldered, no net |   |
| 12 | NC |   | Soldered, no net |   |
| 13 | NC |   | Soldered, no net |   |
| 14 | GND | Ground | AGND plane | Die floor and seal ring, tied inside the package. No wire. |
| 15 | VREF | Analog | TP3 | Reference monitor, from the capacitor |
| 16 | VCM | Analog out | U2-3 | Common mode |
| 17 | OUTP | Analog out | U2-5 | Output + |
| 18 | OUTN | Analog out | U2-6 | Output - |
| 19 | TEMP | Analog out | U4-14 | Temperature |
| 20 | VSSA | Ground | AGND plane | Analog ground |
| 21 | VDD | Power | 3V3A | Analog supply |
| 22 | VPP | Power | TP5 | Trim only, test point |
| 23 | STEN | In | U4-9 | Self-test enable |
| 24 | CLKIN | In | Y1-3 | 2.048 MHz clock |
| 25 | VSSD | Ground | DGND, star to AGND at C11 | Digital ground |
| 26 | VDDIO | Power | 3V3D | Digital I/O supply |
| 27 | SDIO | Bidirectional | U4-5 | Serial data |
| 28 | SCLK | In | U4-6 | Serial clock |

**Sheet: Inside nets**

| Connections inside the package |   |   |   |
|---|---|---|---|
| Net | From | To | Note |
| SHLD | MX2140 SHLD | TA7312 SHD | Shield |
| C1 | MX2140 C1 | TA7312 CA | Sense. +a raises CA |
| PM | MX2140 PM | TA7312 CM | Common drive |
| C2 | MX2140 C2 | TA7312 CB | Sense. +a lowers CB |
| ST | MX2140 ST | TA7312 STO | Self-test drive |
| SUB | MX2140 SUB | TA7312 SUBB | Handle wafer bias |
| VREF | TA7312 VREF | CREF, top plate | Then CREF top plate to lead 15 |
| GND | CREF, bottom plate | Die floor | Through the silver epoxy |
| GND | TA7312 VSUB | Die floor | Downbond |

**Sheet: Parts**

| 40417 parts |   |   |   |   |   |
|---|---|---|---|---|---|
| Item | Stock no. | Supplier part | Description | Size, mm | Qty |
| 1 | 1180-0062 | BTC-28C450-07 | Package, 28-lead LCC, ceramic | 11.43 sq | 1 |
| 2 | 1210-0140 | MX2140 rev C | Accelerometer die | 3.000 x 2.600 x 0.950 | 1 |
| 3 | 1205-0318 | TA7312 B2 | Interface die | 3.300 x 2.300 x 0.380 | 1 |
| 4 | 1150-1027 | 1 nF, 25 V, Au/Au | CREF, single-layer chip capacitor | 0.64 sq x 0.15 | 1 |
| 5 | 1180-0065 | BTC lid 10.60 | Lid, gold-plated Kovar, AuSn preform | 10.60 sq x 0.25 | 1 |
| 6 | 2310-0010 | Au 4N, 25 um | Bond wire | dia 0.025 | A/R |
| 7 | 2405-0007 | Silver-filled epoxy, 150 C cure | Attach, item 3 and item 4 | bond line 0.025 | A/R |
| 8 | 2405-0031 | Silicone, low modulus, 150 C cure | Attach, item 2 | see die sheet | A/R |

**Sheet: Changes**

| Changes |   |   |
|---|---|---|
| Date | By | Change |
| 2026-08-24 | S. Powell | First list, from 40382 rev A |
| 2026-09-16 | S. Powell | OUTP and OUTN swapped, now leads 17 and 18. Follows 40382 rev B. |
| 2026-09-30 | G. Fowler | Parts tab added |
| 2026-10-09 | S. Powell | VREF brought out on lead 15 for TP3 |

## BORDER\_B\_15X.dxf

[Open the file](inputs/BORDER_B_15X.dxf) · CAD drawing (DXF), 53 KB

```
Drawing with 1 objects on the layers 0, Defpoints, BORDER, PKG, FINGER, DIE, PAD, CAP, ADHESIVE, WIRE, WIRE_NO, DIM, TEXT, SECTION
Text in the drawing:
```

## BTC-28C450-07\_package.pdf

[Open the file](inputs/BTC-28C450-07_package.pdf) · PDF, 7 KB

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
DIE FLOOR, Au
tied to lead 14 and seal ring
11.43 SQ
7.00 SQ  FLOOR
8.50 SQ  UPPER OPENING
8.90 SQ  SEAL RING INSIDE
10.60 SQ  SEAL RING OUTSIDE
1.27
TYP
TOP VIEW, CAVITY SIDE
0.45
0.80 TYP
0.60
0.75
0.05
BOND FINGER DETAIL
7 per side, middle finger on centerline
0.40
1.45
1.95
0.50
LID, 10.60 SQ x 0.25 (ordered separately)
SECTION ON CENTERLINE
heights drawn at 2x; lid underside is flat and sits on the seal ring
NOTES
1. Dimensions in mm, nominal. Tolerance +/-1% but not less than +/-0.05 on fired ceramic features.
2. 92% alumina, dark. Tungsten metallization, Ni 2.0 um min, Au 1.5 um min on fingers and floor.
3. Lead n connects to finger n. Leads count counterclockwise from lead 1 at top center.
4. Die floor and seal ring are tied inside the package to lead 14.
5. Finger centers are tabulated at right from the package center, top view.
6. Lead-to-lead insulation 1 x 10^10 ohm min at 100 V.
FINGER
FINGER
X
X
Y
Y
1
0.00
3.85
2
-0.80
3.85
3
-1.60
3.85
4
-2.40
3.85
5
-3.85
2.40
6
-3.85
1.60
7
-3.85
0.80
8
-3.85
0.00
9
-3.85
-0.80
10
-3.85
-1.60
11
-3.85
-2.40
12
-2.40
-3.85
13
-1.60
-3.85
14
-0.80
-3.85
15
0.00
-3.85
16
0.80
-3.85
17
1.60
-3.85
18
2.40
-3.85
19
3.85
-2.40
20
3.85
-1.60
21
3.85
-0.80
22
3.85
0.00
23
3.85
0.80
24
3.85
1.60
25
3.85
2.40
26
2.40
3.85
27
1.60
3.85
28
0.80
3.85
BLANCHARD TECHNICAL CERAMICS
28-LEAD LEADLESS CHIP CARRIER, .450 SQ, SINGLE SHELF
DRAWING NO.
BTC-28C450-07
REV
D
SHEET
1 OF 1
DATE
2025-08-14
```

## BTC-28C450-07\_top.dxf

[Open the file](inputs/BTC-28C450-07_top.dxf) · CAD drawing (DXF), 51 KB

```
Drawing with 90 objects on the layers 0, Defpoints, BODY, SEAL_RING, UPPER_OPENING, FLOOR, FINGER, CASTELLATION, LEAD_NO, PIN1
Text in the drawing:
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
```

## MX2140\_die\_sheet\_revC.pdf

[Open the file](inputs/MX2140_die_sheet_revC.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
HURON MICRO DEVICES
MX2140 Accelerometer Bare Die Sheet   Rev C
HMD-DS-2140 Rev C   2026-04-20
Page 1
1. Description
The MX2140 is a single-axis, in-plane capacitive accelerometer die. A silicon proof mass moves along die X between two
fixed electrode sets. The die is sealed at wafer level with a bonded silicon cap, so it needs no further hermetic protection.
Bond pads sit on an open shelf along the lower edge of the die.
2. Outline
1
2
3
4
5
6
7
D1
D2
D3
+a  (sense axis, +X)
CAP WAFER
0,0
3.000
2.600
0.450
TOP VIEW (pad side up)
SENSOR + HANDLE
CAP
0.500
0.950
SIDE VIEW
heights drawn at 2x
Dimensions in mm. Diced size tolerance +/-0.025. Drawing not to scale.
Positive acceleration of the die in the direction of the arrow increases C1 and decreases C2.
3. Bond pads
Origin at the lower-left die corner, top view. Coordinates are pad centers in micrometers. Pads are Al-1%Si, 1.0 um thick,
120 x 120 um opening.
Pad
Name
X
Y
Function
1
WLT
450
150
Wafer-level test only. Do not bond.
2
SHLD
1050
150
Electrode shield
3
C1
1350
150
Fixed electrode 1 (increases with +a)
4
PM
1650
150
Proof mass, common
5
C2
1950
150
Fixed electrode 2 (decreases with +a)
6
ST
2250
150
Self-test electrode
7
SUB
2550
150
Handle wafer contact

--- page 2 of 2 ---
HURON MICRO DEVICES
MX2140 Accelerometer Bare Die Sheet   Rev C
HMD-DS-2140 Rev C   2026-04-20
Page 2
4. Assembly
4.1 Die attach. The sensor responds to package stress. Attach with soft silicone only, in three dots, 0.40 mm diameter
after cure, at the positions below. D1 and D2 carry the pad shelf during wire bonding. Do not fill the area between the
dots. The cured bond line is 0.050 mm nominal.
Dot
X (um)
Y (um)
Diameter (mm)
D1
600
300
0.40
D2
2400
300
0.40
D3
1500
2200
0.40
4.2 Wire bonding. Gold ball bonding, 25 um wire. Put the ball bond on this die and the second bond on the mating part.
Stage temperature 150 C maximum.
4.3 Backside. The handle wafer is contacted from the top through pad 7 (SUB). The backside carries no metal and
needs no electrical connection.
4.4 Handling. Pick up on the cap surface with a soft collet, 1.5 mm or smaller. Do not touch the pad shelf.
5. Typical characteristics
Parameter
Min
Typ
Max
Unit
Full-scale range
+/-50
g
Rest capacitance, C1 and C2
3.6
4.0
4.4
pF
Sensitivity, C1 - C2
9.2
fF/g
Resonant frequency
13.5
15.0
16.5
kHz
Pull-in voltage
9.0
11.5
V
Cross-axis sensitivity
1.0
%
Survival shock, any axis
5000
g
Operating temperature
-40
125
C
6. Delivery
Dice ship in gel packs, 64 per tray, pad shelf toward the tray notch. Each tray carries the wafer and lot number. The wafer
map is sent by e-mail with the shipment.
7. Revisions
Rev
Date
Change
A
2025-02-11
First issue
B
2025-09-03
Cap setback 0.400 to 0.450. Pad 1 renamed WLT.
C
2026-04-20
Three-dot attach replaces full-area attach. Section 4.1 rewritten.
```

## TA7312\_bare\_die\_sheet\_r1p2.pdf

[Open the file](inputs/TA7312_bare_die_sheet_r1p2.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
TESSALY ANALOG
TA7312 Bare Die Sheet   Rev 1.2
TA7312-BD Rev 1.2   2026-02-09
Page 1
1. Description
The TA7312 is a closed-loop capacitance-to-voltage interface for differential capacitive accelerometers, with a 24-bit
digital path, a temperature output and a self-test driver. This sheet covers bare die, stepping B2. Die thickness is 0.380
mm (+/-0.013) after back-grind. The backside is bare silicon.
2. Die outline
1 TEMP
2 ATB0
3 VSSA
4 VSSA
5 VDD
6 VDD
7 VPP
8 STEN
9 CLKIN
10 VSSD
11 VDDIO
12 TM
13 SDIO
14 SCLK
15 CSN
16 SUBB
17 STO
18 CB
19 CM
20 CA
21 SHD
22 TCAL
23 VREF
24 VSUB
25 VCM
26 OUTP
27 ATB1
28 OUTN
+X
+Y
0,0
TA7312 B2
3.300
2.300
TOP VIEW (pad side up)
Dimensions in mm, after dicing, tolerance +/-0.025. Drawing not to scale.

--- page 2 of 3 ---
TESSALY ANALOG
TA7312 Bare Die Sheet   Rev 1.2
TA7312-BD Rev 1.2   2026-02-09
Page 2
3. Bond pads
Origin at the die center, top view. Coordinates are pad centers in micrometers. Pads are AlCu, 90 x 90 um opening,
numbered counterclockwise from the lower-left corner.
Pad
Name
X
Y
Function
1
TEMP
-1450
-1050
Temperature output, analog
2
ATB0
-1175
-1050
Analog test bus. Leave open.
3
VSSA
-900
-1050
Analog ground. Bond both pads.
4
VSSA
-700
-1050
Analog ground. Bond both pads.
5
VDD
-350
-1050
Analog supply, 3.3 V. Bond both pads.
6
VDD
-150
-1050
Analog supply, 3.3 V. Bond both pads.
7
VPP
150
-1050
Trim supply, 7.5 V during trim only
8
STEN
550
-1050
Self-test enable
9
CLKIN
950
-1050
External clock, 2.048 MHz
10
VSSD
1400
-1050
Digital ground
11
VDDIO
1550
-900
Digital I/O supply
12
TM
1550
-600
Test mode, internal pull-down. Leave open.
13
SDIO
1550
-250
Serial data
14
SCLK
1550
250
Serial clock
15
CSN
1550
800
Chip select, active low
16
SUBB
650
1050
Sensor substrate bias
17
STO
400
1050
Self-test drive to sensor
18
CB
150
1050
Sense input B
19
CM
-100
1050
Sensor common drive
20
CA
-350
1050
Sense input A
21
SHD
-600
1050
Sensor shield drive
22
TCAL
-1000
1050
Wafer trim pad. Leave open.
23
VREF
-1550
850
1.25 V reference. External 1 nF, see 4.2
24
VSUB
-1550
550
Substrate tie. Downbond to die paddle.
25
VCM
-1550
250
Common-mode output
26
OUTP
-1550
-200
Analog output +
27
ATB1
-1550
-550
Analog test bus. Leave open.
28
OUTN
-1550
-900
Analog output -
4. Assembly and layout
4.1 Sense connections. Run CA, CM and CB straight from the sensor die to this die. Each wire is 0.80 mm or shorter.
CA and CB lengths match within 0.02 mm, because any difference shows up directly as offset drift.
4.2 Reference capacitor. VREF needs 1 nF beside the die. The wire from VREF to the capacitor is 1.20 mm or shorter.
Where VREF is also brought out of the package, take it from the capacitor and not from the pad. The other plate returns
to the die paddle.
4.3 Digital lines. Keep the CSN, SCLK, SDIO and CLKIN wires at least 0.50 mm from the CA, CM and CB wires.
4.4 Substrate. Attach with silver-filled epoxy to a metallized paddle. Downbond VSUB to the paddle. The paddle must be
at VSSA potential on the board.
4.5 Open pads. Leave TM, ATB0, ATB1 and TCAL unbonded.
4.6 Parallel bonds. VDD and VSSA each have two pads. Bond both, one wire per pad, to the same package lead.

--- page 3 of 3 ---
TESSALY ANALOG
TA7312 Bare Die Sheet   Rev 1.2
TA7312-BD Rev 1.2   2026-02-09
Page 3
5. Operating conditions
Parameter
Min
Typ
Max
Unit
VDD
3.15
3.30
3.45
V
VDDIO
1.71
3.45
V
Supply current, active
3.8
5.1
mA
Input capacitance range, CA and CB
1.0
8.0
pF
CLKIN frequency
1.95
2.048
2.15
MHz
VPP during trim
7.25
7.50
7.75
V
Operating temperature
-40
125
C
6. Revisions
Rev
Date
Change
1.0
2024-11-15
First bare die sheet, stepping B1
1.1
2025-06-30
Stepping B2. TCAL pad added. Die thickness 0.300 to 0.380.
1.2
2026-02-09
CA/CB length match added to 4.1
```

## WI-418\_revF.docx

[Open the file](inputs/WI-418_revF.docx) · Word document, 39 KB

#### 1. Scope

This instruction covers the layout of dies, chip capacitors and gold ball-bonded wires in open-cavity ceramic packages built in the Cincinnati clean room. It applies to prototypes and to released product. Where a supplier die sheet sets a tighter limit, the die sheet governs.

#### 2. Placement

| **No.** | **Rule**                                              | **Limit**                |
|---------|-------------------------------------------------------|--------------------------|
| 2.1     | Die edge to edge of die floor                         | 0.50 mm min              |
| 2.2     | Chip capacitor edge to edge of die floor              | 0.30 mm min              |
| 2.3     | Die edge to die edge                                  | 0.40 mm min              |
| 2.4     | Chip capacitor edge to any die edge                   | 0.30 mm min              |
| 2.5     | Rotation                                              | Steps of 90 degrees only |
| 2.6     | Center of each die and capacitor, from package center | On a 0.05 mm grid        |
| 2.7     | Highest part or wire loop to underside of lid         | 0.30 mm min              |

#### 3. Wires

All wires are 25 um gold, ball bond first and stitch second. Length is measured in plan view, from bond center to bond center, and wires are drawn straight.

| **No.** | **Rule**                                                                                     | **Limit**       |
|---------|----------------------------------------------------------------------------------------------|-----------------|
| 3.1     | Wire length                                                                                  | 0.50 to 2.50 mm |
| 3.2     | Angle between a wire and the normal to the die edge its pad sits on, at each die it lands on | 45 degrees max  |
| 3.3     | Clear distance between wire centerlines in plan, except two wires on the same capacitor      | 0.10 mm min     |
| 3.4     | Crossing wires                                                                               | Not allowed     |
| 3.5     | Wire over a die or capacitor it does not bond to, or over a MEMS cap                         | Not allowed     |
| 3.6     | Loop height above the higher of the two bonds                                                | 0.20 mm max     |
| 3.7     | Stitch center to any wall or part that stands higher than the stitch                         | 0.35 mm min     |

#### 4. Bond sites

| **Site**          | **Rule**                                                                                                                                                   |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Die pad           | One bond, at pad center.                                                                                                                                   |
| Die to die        | Ball on the MEMS die. Stitch on a gold bump on the mating pad.                                                                                             |
| Die to package    | Ball on the die, stitch on the finger.                                                                                                                     |
| Finger, one wire  | Stitch on the finger centerline, 0.25 mm from the end nearest the dies.                                                                                    |
| Finger, two wires | Same distance from the end, 0.08 mm either side of the centerline. Two wires per finger maximum.                                                           |
| Chip capacitor    | Bond centers 0.12 mm or more from the edge and 0.20 mm or more apart. Ball on the capacitor for the wire that goes on to the package.                      |
| Downbond to floor | Ball on the die. Stitch 0.35 mm or more from any die or capacitor edge, which keeps it clear of the epoxy fillet, and 0.15 mm or more from any other wire. |

#### 5. Assembly layout drawing

One B-size sheet per assembly. The package is drawn full size in millimeters with its center at 0,0 and lead 1 at the top. The scaled border file goes around it, so that the plot comes out at 15:1. Use the layers in the border file. The sheet shows:

- Top view with the lid off: package, fingers with lead numbers, dies, capacitor, pads, adhesive, and every wire with its number. For a sensor, show the sense axis arrow.

- Dimensions from the package centerlines to the center of each die and capacitor, and the gap between dies. State the rotation of each die, counterclockwise from its supplier sheet, top view.

- Section through the dies at the same scale, with the lid on: part heights above the die floor, shelf height, and clearance to the lid.

- Wire table: number, net, from, to, length.

- Parts table: item, stock number, description, quantity.

- Notes: wire, loop height, adhesive for each part, and the die pads left open.

Prototype drawings carry revisions X1, X2 and so on. Checked and Released stay blank until those people sign.

#### 6. Wire file

The bonder loads a CSV with one row per wire and this header. Coordinates are in mm from package center, to three decimals. Numbers match the drawing. Number die-to-die wires first, then wires to a capacitor and downbonds, then wires to package leads in lead order.

WIRE,NET,FROM,X1,Y1,TO,X2,Y2,LENGTH

FROM is the ball bond and TO is the stitch. Name bond sites by part and pad, for example MX2140-PM, TA7312-VDD-5 (the pad number is added where a name repeats), CREF, FLOOR, LEAD-21.

#### 7. Revisions

| **Rev** | **Date**   | **Change**                                                 |
|---------|------------|------------------------------------------------------------|
| D       | 2024-05-06 | Reissued in table form                                     |
| E       | 2025-07-22 | Wire file header changed for the new bonder                |
| F       | 2026-03-17 | Maximum wire length 2.80 to 2.50 mm. Placement grid added. |

## die\_pad\_coordinates.csv

[Open the file](inputs/die_pad_coordinates.csv) · CSV table, 1 KB

| DIE | PAD | NAME | X\_UM | Y\_UM | PAD\_SIZE\_UM | ORIGIN |
|---|---|---|---|---|---|---|
| MX2140 | 1 | WLT | 450 | 150 | 120 | LOWER LEFT CORNER |
| MX2140 | 2 | SHLD | 1050 | 150 | 120 | LOWER LEFT CORNER |
| MX2140 | 3 | C1 | 1350 | 150 | 120 | LOWER LEFT CORNER |
| MX2140 | 4 | PM | 1650 | 150 | 120 | LOWER LEFT CORNER |
| MX2140 | 5 | C2 | 1950 | 150 | 120 | LOWER LEFT CORNER |
| MX2140 | 6 | ST | 2250 | 150 | 120 | LOWER LEFT CORNER |
| MX2140 | 7 | SUB | 2550 | 150 | 120 | LOWER LEFT CORNER |
| TA7312 | 1 | TEMP | -1450 | -1050 | 90 | DIE CENTER |
| TA7312 | 2 | ATB0 | -1175 | -1050 | 90 | DIE CENTER |
| TA7312 | 3 | VSSA | -900 | -1050 | 90 | DIE CENTER |
| TA7312 | 4 | VSSA | -700 | -1050 | 90 | DIE CENTER |
| TA7312 | 5 | VDD | -350 | -1050 | 90 | DIE CENTER |
| TA7312 | 6 | VDD | -150 | -1050 | 90 | DIE CENTER |
| TA7312 | 7 | VPP | 150 | -1050 | 90 | DIE CENTER |
| TA7312 | 8 | STEN | 550 | -1050 | 90 | DIE CENTER |
| TA7312 | 9 | CLKIN | 950 | -1050 | 90 | DIE CENTER |
| TA7312 | 10 | VSSD | 1400 | -1050 | 90 | DIE CENTER |
| TA7312 | 11 | VDDIO | 1550 | -900 | 90 | DIE CENTER |
| TA7312 | 12 | TM | 1550 | -600 | 90 | DIE CENTER |
| TA7312 | 13 | SDIO | 1550 | -250 | 90 | DIE CENTER |
| TA7312 | 14 | SCLK | 1550 | 250 | 90 | DIE CENTER |
| TA7312 | 15 | CSN | 1550 | 800 | 90 | DIE CENTER |
| TA7312 | 16 | SUBB | 650 | 1050 | 90 | DIE CENTER |
| TA7312 | 17 | STO | 400 | 1050 | 90 | DIE CENTER |
| TA7312 | 18 | CB | 150 | 1050 | 90 | DIE CENTER |
| TA7312 | 19 | CM | -100 | 1050 | 90 | DIE CENTER |
| TA7312 | 20 | CA | -350 | 1050 | 90 | DIE CENTER |
| TA7312 | 21 | SHD | -600 | 1050 | 90 | DIE CENTER |
| TA7312 | 22 | TCAL | -1000 | 1050 | 90 | DIE CENTER |
| TA7312 | 23 | VREF | -1550 | 850 | 90 | DIE CENTER |
| TA7312 | 24 | VSUB | -1550 | 550 | 90 | DIE CENTER |
| TA7312 | 25 | VCM | -1550 | 250 | 90 | DIE CENTER |
| TA7312 | 26 | OUTP | -1550 | -200 | 90 | DIE CENTER |
| TA7312 | 27 | ATB1 | -1550 | -550 | 90 | DIE CENTER |
| TA7312 | 28 | OUTN | -1550 | -900 | 90 | DIE CENTER |
