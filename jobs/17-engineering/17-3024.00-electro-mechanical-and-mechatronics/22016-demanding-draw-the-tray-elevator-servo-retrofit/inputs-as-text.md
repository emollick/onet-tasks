# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BD4\_drive\_installation\_extract.pdf

[Open the file](inputs/BD4_drive_installation_extract.pdf) · PDF, 60 KB

```
--- page 1 of 3 ---
Brenholt Motion  BD4-IM-1102 rev 9
1
BRENHOLT MOTION
BD4 Servo Drive - Installation Manual Extract
Model BD4-042-480    Doc. BD4-IM-1102 rev 9    sections 2, 3, 5 and 7 only
2.1 Ratings
Mains supply (X1)
3 ph 380-480 VAC +10 / -15 %, 50/60 Hz
Input current
4.6 A rms
Output (X2)
3 ph 0-480 V, 4.2 A rms continuous, 12.6 A peak
Branch protection
10 A Class CC or Class J fuses. Suitable for use on a circuit capable of delivering not more than 65 kA rms
symmetrical when so protected.
Control supply (X4)
24 VDC ±15 %, 1.0 A, must be present for encoder and safe stop. Not derived from mains.
Conductor, X1 and X2
14 - 10 AWG, 75 °C Cu
3.1 Dimensions and free space (mm)
Mount vertically on an unpainted metal panel, mains terminals up. Keep 100 mm above and below and 10 mm each side free
of other devices and wire duct. The 40 mm in front of the drive is for mating plugs and cable bend and must stay clear with the
door shut.

--- page 2 of 3 ---
Brenholt Motion  BD4-IM-1102 rev 9
2
3.4 Brake resistor
An external resistor is required for vertical and high-inertia loads. Connect between X3-1 and X3-3. Minimum 80 ohm.
Resistor surface may reach 300 °C; keep 150 mm from other devices and wire duct, or mount outside the enclosure under a
guard. Wire the resistor thermal switch (N.C.) to DI8.
5.1 Terminals
Connector
Pin
Name
Function
X1
1 / 2 / 3 / PE
L1 L2 L3 PE
Mains
X2
1 / 2 / 3 / PE
U V W PE
Motor
X3
1 / 2 / 3
B+ / DC- / BR
Brake resistor across B+ and BR
X4
1 / 2
24V / 0V
Control supply
X5
1
STO-A
Safe torque off channel A, 24 VDC = torque enabled, 12 mA
2
STO-B
Safe torque off channel B, 24 VDC = torque enabled, 12 mA
3
STO-0V
Reference for both channels
X6
1
DICOM
Reference for DI1-DI8 (connect to 0 V for PNP)
2
DI1 ENABLE
High = power stage on. See 7.2
3
DI2 RESET
Rising edge clears a fault. See 7.4
4
DI3 START
Rising edge starts move to the selected table position
5
DI4 TBL0
Table position, bit 0
6
DI5 TBL1
Table position, bit 1
7
DI6 PLIM
Positive (up) direction limit, N.C. Low = stop, reverse move allowed
8
DI7 NLIM
Negative (down) direction limit, N.C. Low = stop, reverse move allowed
9
DI8 /EXTFLT
External fault, N.C. Low = fault stop
10
DO-24V
Supply for DO1-DO3
11
DO1 READY
High = no fault, PNP, 0.1 A
12
DO2 INPOS
High = move complete, PNP, 0.1 A
13
DO3 BRAKE
High = release brake, PNP, 0.5 A max.
14
DO-0V
Reference for DO1-DO3
X7
-
FB
Motor feedback, cable BC-FB12-xx
Digital inputs 24 VDC, 5 mA each. Section 4 (EMC and grounding) is not part of this extract.

--- page 3 of 3 ---
Brenholt Motion  BD4-IM-1102 rev 9
3
7.2 ENABLE off
When DI1 goes low while the axis is moving, the drive ramps to zero speed at P2-10. At zero speed DO3 BRAKE goes low.
The power stage stays on and holds position for P2-11, then switches off.
7.3 Safe torque off
When either STO channel goes low the power stage is blocked within 5 ms whatever the axis is doing, and DO3 BRAKE goes
low at the same moment. The motor is not braked electrically. Both channels must drop and return together (100 ms) or the
drive latches fault F41.
7.4 Fault reset
A fault is cleared by a rising edge at DI2. With P0-21 = 1 it is also cleared when ENABLE is switched off for at least 100 ms
and on again; DI2 can then be left unconnected.
7.5 Parameters referred to
Parameter
Meaning
Range
Factory
P0-21
Reset by ENABLE
0 / 1
0
P2-10
Stop ramp, rpm/s
100 - 60000
1000
P2-11
Hold time after brake output off, ms
0 - 1000
0
P3-01
Table mode, DI3 edge start
0 / 1
1
```

## BM130\_servomotor\_data.pdf

[Open the file](inputs/BM130_servomotor_data.pdf) · PDF, 93 KB

```
--- page 1 of 2 ---
Brenholt Motion  BM-DS-0417 rev 6
1
BRENHOLT MOTION
BM130 Series Servomotors - Data Sheet Extract
Model BM130-15-30-HB-K    1.5 kW, 480 V class, holding brake, keyed shaft    Doc. BM-DS-0417 rev 6, pp. 11-13
Dimensions in mm. Connector X1 and X2 are centred on one flat of the flange. Motor shown with connectors up.
Electrical and mechanical
Rated power
1.5 kW
Rated / max speed
3000 / 4500 rpm
Rated torque
4.8 Nm
Peak torque
14.3 Nm
Rated current
3.9 A rms
Rotor inertia incl. brake
13.6 kg·cm²
Mass incl. brake
9.4 kg
Enclosure
IP65 (shaft IP54)
Shaft key
8 x 7 x 40 mm
Shaft end thread
M8 x 16
Mounting bolts
M8, 8.8 or better
Insulation
Class F

--- page 2 of 2 ---
Brenholt Motion  BM-DS-0417 rev 6
2
Holding brake (spring-applied, 24 V to release)
Supply
24 VDC +6 / -10 %
Coil current at 20 °C
0.92 A
Static holding torque
11 Nm
Release time (coil on)
80 ms
Engage time (coil off), varistor across coil
35 ms
Engage time (coil off), diode across coil
160 ms
Emergency stops from full speed
2000 max over brake life. The brake is a holding brake, not a service brake.
Suppression
Not built in. Fit externally.
X1 power and brake connector, M23, 8-pole (view on motor pins)
Pin
1
2
3
4
A
B
C
D
Signal
U
PE
W
V
BR +
BR -
n.c.
n.c.
X2 feedback connector, M23, 12-pole, serial absolute encoder. Use pre-made cable BC-FB12-xx. Winding temperature is
reported over the encoder link; no separate thermistor wiring.
Connection cables
Cable
Make-up
OD
Min. bend radius (fixed)
BC-PB15-10 (power + brake, 10
m)
(4 x 1.5 mm²) + (2 x 1.0 mm²) , overall braid. Cores: U, V, W
marked 1, 2, 3 black; PE green/yellow; brake pair white (+) /
black (-)
12.4 mm
62 mm
BC-FB12-10 (feedback, 10 m)
Pre-assembled both ends
8.1 mm
45 mm
Allow 190 mm from the motor centreline to the far side of the X1 mating plug and cable bend.
Mounting
Mount on a flat face with a pilot bore to suit the Ø110 spigot. Do not drive couplings onto the shaft. Any mounting attitude is
permitted.
```

## E-2217\_rev\_C\_EL-07\_schematic\_scan.pdf

[Open the file](inputs/E-2217_rev_C_EL-07_schematic_scan.pdf) · PDF, 1,021 KB

4 drawn or scanned pages (1,021 KB).

## EL-07\_lift\_axis\_scheme.docx

[Open the file](inputs/EL-07_lift_axis_scheme.docx) · Word document, 37 KB

#### EL-07 lift axis: what changes

R. Friedman, 12 January 2026. Work order 26-0119.

EL-07 takes trays of filled jars from the Line 3 conveyor and lifts them to one of three tunnel levels. The DC drive is obsolete and the last spare went in over Thanksgiving. The lift motor becomes a servo. The reducer, chain and carriage stay.

##### Coming out

MTR1 with brake BK1, DCD1, DBR, T2, MCR, CR1, CR2, CR3, FU4 and FU5.

##### Going in

The parts on Noah's list. Use the tags on the list. Feed SD1 straight from PDB1 through FB2.

##### How the axis runs

PLC1 gives the drive ENABLE, RESET, START, TBL0 and TBL1, and reads back READY and INPOS. All of it is 24 VDC. Table positions: 00 infeed, 01 level 1, 10 level 2, 11 level 3. Up is positive. Top speed in the table is 3000 rpm at the motor. I am setting P2-10 to 6000 rpm/s. Put any other parameter the drawings depend on in a note on the control sheet.

The overtravel switches keep doing what they do now, and the PLC keeps its own contact from each.

##### Stopping

Both E-stops and the gate go to SR1, two channels all the way out to the switch. PB2 resets. When somebody hits a button or opens the gate I want the carriage brought down to zero under control and then dead. A tray is 40 lb of hot glass and I do not want it dumped. Show the SR1 time setting on the drawing with how you got it.

Alice Ramos (EHS) signed off on one condition: when a tray jams, people reach in under the carriage. So SR1 has to open the brake supply itself. The drive output alone is not good enough for her.

##### Fixed

- PLC1 and TB1 stay where they are. No new holes in the door.

- Changeover is one shift, Saturday January 31. Whatever can stay where it is should stay.

- Nothing else about how the machine behaves changes.

- The new set replaces E-2217 completely, so circuits that are staying have to be on it.

##### Sheets, drawing WR-3107

| Sheet | Content                                             |
|-------|-----------------------------------------------------|
| 1     | Motor, adapter and reducer assembly with parts list |
| 2     | Adapter plate, detail for the shop                  |
| 3     | Power                                               |
| 4     | Safety and control                                  |
| 5     | PLC inputs and outputs                              |
| 6     | Panel layout                                        |

## EL-07\_panel\_as\_found.dxf

[Open the file](inputs/EL-07_panel_as_found.dxf) · CAD drawing (DXF), 74 KB

```
Drawing with 89 objects on the layers 0, Defpoints, BORDER, SYMBOL, WIRE-POWER, WIRE-CTRL, TEXT, DEVICE, DIM, HIDDEN, CENTER, DUCT, DIN-RAIL, DOOR, ENCLOSURE
Text in the drawing:
WD1 1.5 x 3
WD2 1.5 x 3
WD3 1.5 x 3
WD4 1.5 x 3
WD5 1.5 x 3
DR2
DR1
DISC1
30 A FUSED
PDB1
MS1-OL1
FB1
FU4-FU7
PLC1
HC-1220R
TB1
TERMINALS 1-64
DCD1
DC DRIVE
MCR
PS1
24 V
FU8
CR1
CR2
CR3
T1
500 VA
GND
21.00
27.00
EL-07 SUBPANEL AS FOUND, FRONT VIEW   SCALE 1:1 INCHES   ORIGIN = LOWER LEFT OF SUBPANEL
HMI1 CUTOUT
DISC1 HANDLE
ES1
PB1
PB2
SS1
STACK LIGHT ON TOP OF ENCLOSURE
DOOR, FRONT VIEW (FROM AISLE)   ENCLOSURE 24 W x 30 H x 10 D, NEMA 12, HINGED LEFT
24.00
30.00
4.70
6.00
15.50
6.00
SUBPANEL IS CENTRED IN THE ENCLOSURE, 1.50 ALL ROUND.
```

## EL-07\_parts\_and\_panel\_list.xlsx

[Open the file](inputs/EL-07_parts_and_panel_list.xlsx) · Excel workbook, 9 KB

**Sheet: On the bench**

| EL-07 retrofit, parts received, checked in by N. Garcia 1/9/26 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Item | Tag | Description | Maker / part no. | Qty | PO | Size / note |
| 1 | SM1 | Servomotor 1.5 kW 480 V, brake, keyed | Brenholt BM130-15-30-HB-K | 1 | 48812 |   |
| 2 | SD1 | Servo drive 4.2 A 480 V | Brenholt BD4-042-480 | 1 | 48812 |   |
| 3 | BR1 | Brake resistor 100 ohm 300 W, N.C. thermal switch T1-T2, in guard | Brenholt BR-100-300G | 1 | 48812 | 10.2 x 4.7 x 4.9 in over guard. Outdoor/indoor wall or top mount |
| 4 |   | Power + brake cable, 10 m | Brenholt BC-PB15-10 | 1 | 48812 | Motor end plugged, drive end open |
| 5 |   | Feedback cable, 10 m | Brenholt BC-FB12-10 | 1 | 48812 |   |
| 6 | CPL1 | Jaw coupling 24H7 + 8 key / .625 + 3/16 key | Vossler GS-24-98A | 1 | 48815 |   |
| 7 | SR1 | Safety relay, 2 inst + 2 delayed | Pellman SR-42T-24 | 1 | 48820 |   |
| 8 | K1 | Relay 2 C/O, 24 VDC coil, with socket. 11-12-14, 21-22-24, coil A1-A2 | Dorn R2-024 | 1 | 48820 | 0.63 W x 3.0 H x 2.8 D in. 5 A 24 VDC |
| 9 | RV1 | Varistor module, 30 V | Dorn SV-30 | 1 | 48820 | DIN rail terminal style |
| 10 | D1 | Diode module, 1 A 1000 V | Dorn SD-1 | 1 | 48820 | DIN rail terminal style |
| 11 | FB2 | Fuse block 3 pole Class CC, DIN rail | Marlow CC3-30 | 1 | 48821 | 2.1 W x 3.2 H x 2.5 D in |
| 12 | FU9-FU11 | Fuse 10 A Class CC time delay | Marlow CCT-10 | 6 | 48821 |   |
| 13 |   | Contact block N.C., for ES1 | Orrick PB-01NC | 1 | 48820 | Terminals 5-6 |
| 14 |   | EMC cable gland, 3/4 NPT | Orrick EG-75 | 2 | 48821 |   |
| 15 |   | EMC shield clamp for subpanel, 10-16 mm | Orrick SC-16 | 4 | 48821 |   |
| 16 |   | DIN rail 35 mm, 1 m |   | 1 | crib |   |
| 17 |   | Wire duct 1.5 x 3, 2 m |   | 1 | crib |   |

**Sheet: Crib**

| Hardware and plate in the crib, 1/9/26 |   |   |
|---|---|---|
| Item | On hand | Note |
| Hex cap screw 3/8-16 x 1, Gr 5 | 40 |   |
| Hex cap screw 3/8-16 x 1-1/4, Gr 5 | 60 |   |
| Hex cap screw 3/8-16 x 1-1/2, Gr 5 | 35 |   |
| Hex cap screw 3/8-16 x 2, Gr 5 | 50 |   |
| Lock washer 3/8 | 200 | .094 thick |
| SHCS M8-1.25 x 20, 12.9 | 25 |   |
| SHCS M8-1.25 x 25, 12.9 | 25 |   |
| SHCS M8-1.25 x 30, 12.9 | 50 |   |
| SHCS M8-1.25 x 40, 12.9 | 30 |   |
| Lock washer M8 | 100 | 2.0 mm thick |
| Plate 6061-T6, 3/4 x 8 x 12 | 2 |   |
| Plate 6061-T6, 1 x 8 x 8 | 1 | Floyd holding for this |
| Plate 6061-T6, 1-1/2 x 8 x 10 | 1 |   |
| Plate A36 HR, 3/4 x 8 x 8 | 3 |   |

**Sheet: Devices in panel**

| What is on the subpanel now (R. Day, with the DXF) |   |   |   |   |   |
|---|---|---|---|---|---|
| Device | What | W in | H in | Depth in | Wires landed |
| DISC1 | Fused disconnect, shaft to door handle | 4.5 | 7 | 6.5 | 7 |
| PDB1 | Power distribution block | 3.2 | 2.2 | 2.6 | 14 |
| MS1 / OL1 | Conveyor starter and overload | 2.2 | 4.6 | 4 | 13 |
| FB1 | Fuse block FU4-FU7 | 1.9 | 3.2 | 2.6 | 8 |
| PLC1 | Halvorsen HC-1220R | 7.2 | 3.6 | 3.5 | 49 |
| TB1 | Terminals 1-64 | 19 | 2 | 2.2 | 97 |
| DCD1 | DC drive | 6.8 | 10.4 | 4.5 | 11 |
| MCR | Master relay | 3 | 3.6 | 3.9 | 10 |
| PS1 | 24 VDC 5 A supply, DIN | 2.2 | 4.9 | 4.6 | 7 |
| FU8 | Fuse terminal, DIN | 0.6 | 3.2 | 2.4 | 2 |
| CR1-CR3 | Relays, DIN | 0.4 | 3 | 2.8 | 21 |
| T1 | Control transformer | 4.1 | 3.8 | 4.2 | 5 |

## EL-07\_walkdown\_2026-01-08.pdf

[Open the file](inputs/EL-07_walkdown_2026-01-08.pdf) · PDF, 120 KB

```
--- page 1 of 2 ---
WO 26-0119  EL-07 walkdown
1
EL-07 walkdown, Thursday 1/8/26, 2nd shift
J. Watson. Motor pulled off and put back. Inches, calipers on the machined parts, tape on the rest. Work order 26-0119.
Drive end
What
Found
C-face to end of reducer shaft
1.891, 1.889, 1.890 at three places. Shaft pushed in.
Register in reducer flange
4.502 bore, .160 deep. Clean. Flange 6.50 O.D., .50 thick
Flange holes
4, 13/32 drill slips through. On the 45s with the reducer level
Gusset
Left side. Inside face 3.15 from shaft centre, full height. Starts 1/4 out from the C-face and runs 14 past it.
Welded, carries the guide rail, cannot be cut. Frame works a bit under load, so anything new needs 1/8 air
to it.
Above
Chain guard 4.0 above shaft centre, over the whole motor
Right
Aisle panel 5.1 from shaft centre
Below
Drip tray 9.0 below shaft centre. Dry, no wax on the motor
Old motor
6.0 dia. body, 56C face, weighs a ton. Motor conduit comes up from below

--- page 2 of 2 ---
WO 26-0119  EL-07 walkdown
2
Panel
What
Found
Subpanel and door
Ronald's DXF checks out with the tape. Nothing has been moved
Depth
9.4 from face of subpanel to inside of door skin, door shut
HMI
Swapped in 2022. Same cutout. Back of the new one fills the whole cutout and sticks in 2.4 with the plugs
on
Door buttons
Contact blocks come in 2.1
Outside
Room on the left side of the box and on top. Right side is against a post
24 V load
1.9 A with everything running, clamp on 24P
Wiring that does not match E-2217 or that you will want to know
Where
Found
I/11
PE3 jam eye, PNP like the others, wire 3111. Put in 2019
I/15
Wire landed, no number. Other end is cut off in WD4. Dead
O/11
Amber stack light, 24 VDC, wire 4111. 2019 same job
I/13, wire 3131
Reads 24 V with DISC1 pulled. Comes from FP-3. Yellow
ES1 (door)
One N.C. block 1-2, one N.O. block 3-4 with nothing on it. Room for a third block
ES2 (infeed)
Two N.C. blocks 1-2 and 5-6. 4-conductor cable, only two used
GS1 (gate)
Two N.C. contacts 11-12 and 21-22. Cable is 2-conductor. Conduit has room
LS1, LS2
Both contacts of each come back to TB1 on 4-conductor cable, 11-12 and 21-22
PB2
One N.O. block 3-4
MS1
Has a spare N.C. aux, 21-22
CM1, SV1, horn, rest of stack
light
As drawn
Motor to panel along the conduit is 22 ft. JW
```

## HG-262\_reducer\_and\_GS-24\_coupling.pdf

[Open the file](inputs/HG-262_reducer_and_GS-24_coupling.pdf) · PDF, 161 KB

```
--- page 1 of 2 ---
Receiving copy - scanned to job folder EL-07
1
HADLEY GEAR WORKS
HG-262 Worm Reducer, 56C Coupled Input
Catalog 88-B page 41    S/N 03-61877 (EL-07)
Dimensions in inches. Input shaft stands free inside the bell; motor shaft and reducer shaft are joined by a flexible coupling through the access hole.
Four 3/8-16 screws pass through the flange from the reducer side.
Ratio
20:1
Input rating
2.4 HP @ 1750 rpm, 3.3 HP @ 3000 rpm
Input end play
.002 - .006 in
Mounting
Any

--- page 2 of 2 ---
Receiving copy - scanned to job folder EL-07
2
VOSSLER COUPLINGS
GS-24 Zero-backlash Jaw Coupling, Clamp Hubs
Leaflet GS-04    Ordered as GS-24 / 98A / 24H7 + 8 mm key / .625 + 3/16 key
Dimensions in mm.
Rated / peak torque
35 / 70 Nm
Permissible change in E
+1.0 / -0.5 mm
Permissible radial misalignment
0.14 mm
Permissible angular misalignment
0.9°
Max speed
10 000 rpm
Clamp screw
M6, 10.5 Nm, 15 mm from the inner hub face
Fit each hub with the shaft end flush with the inner (jaw side) hub face. The shafts must not enter the spider space. Set E
before tightening the second hub.
```

## SR-42T\_safety\_relay\_extract.pdf

[Open the file](inputs/SR-42T_safety_relay_extract.pdf) · PDF, 3 KB

```
Pellman Safety  21-4402 EN rev 3
1
PELLMAN SAFETY
SR-42T Safety Relay with Delayed Contacts
Operating instructions, extract    Doc. 21-4402 EN rev 3
Use
Two-channel monitoring of emergency stop buttons and interlocked gates. Instantaneous contacts suit stop category 0,
delayed contacts stop category 1. Up to PL e / Cat 4 (instantaneous), PL d / Cat 3 (delayed), when wired two-channel.
Terminals
Terminal
Function
A1 / A2
+24 VDC / 0 V, 90 mA
S11 - S12
Input channel 1. Connect through N.C. contacts
S21 - S22
Input channel 2. Connect through N.C. contacts. Cross-faults between channels are detected
S33 - S34
Start circuit. N.O. button in series with N.C. mirror contacts of any external contactors (feedback loop). Monitored:
unit starts on release of the button
13-14, 23-24
Safety contacts, N.O., instantaneous
37-38, 47-48
Safety contacts, N.O., delayed on switch-off
Y32
Semiconductor output, 24 V PNP 20 mA, on while the instantaneous contacts are closed. Not for safety use
Contacts
Rating per contact
6 A 240 VAC AC-1, 3 A 240 VAC AC-15, 4 A 24 VDC DC-13
Fusing
6 A max
Delay selector
0.3 / 0.5 / 1.0 / 1.5 / 2.0 / 3.0 / 5.0 s
Delay accuracy
±5 % of setting
Response time, instantaneous
15 ms max
Housing
22.5 W x 99 H x 115 D mm, 35 mm DIN rail
All contacts are isolated from each other. Contacts are shown in the instructions with the unit off.
```

## WR-B\_border.dxf

[Open the file](inputs/WR-B_border.dxf) · CAD drawing (DXF), 62 KB

```
Drawing with 54 objects on the layers 0, Defpoints, BORDER, SYMBOL, WIRE-POWER, WIRE-CTRL, TEXT, DEVICE, DIM, HIDDEN, CENTER
Text in the drawing:
4
4
A
A
3
3
B
B
2
2
C
C
1
1
D
D
WINTON RIDGE CANDLE COMPANY
5140 ESTE AVE, CINCINNATI, OH 45232   PLANT ENGINEERING
TITLE
DRAWN
DATE
CHECKED
SCALE
DWG NO
SHEET
REV
SUPERSEDES
REV
DESCRIPTION
DATE
BY
UNLESS OTHERWISE SPECIFIED: DIMENSIONS IN INCHES [MM].
.XX ±.01  .XXX ±.005  ANGLES ±0.5°  BREAK EDGES .015 MAX
MACHINED SURFACES 125 µin Ra
DO NOT SCALE DRAWING
```

## WR-ENG-012\_drawing\_practice.docx

[Open the file](inputs/WR-ENG-012_drawing_practice.docx) · Word document, 37 KB

#### WR-ENG-012 Drawing practice

Plant Engineering, rev 4, 6 May 2024. Owner: L. Fuller

##### 1 Sheets and files

- ANSI B, 11 x 17 landscape, on WR-B_border.dxf. Fill in every box of the title block.

- One DXF per sheet, named WR-nnnn-s_revX.dxf, AutoCAD 2013 format or later. One PDF of the whole set, plotted full size, black on white.

- First issue is rev A, "Issued for construction".

- A drawing that replaces another names it in the SUPERSEDES box.

##### 2 Mechanical

- Third angle projection. Inches first, millimetres in brackets. The shop DROs read inches.

- State material, finish, quantity and thread class on the detail. Give threads in their own system.

- Draw at a standard scale and state it. Use geometric tolerances to ASME Y14.5 where a fit or alignment depends on them.

- Assemblies have balloons and a parts list. The parts list names hardware by size and length.

##### 3 Electrical

- JIC symbols. Number the lines: sheet 3 from 300, sheet 4 from 400, sheet 5 from 500. Cross-reference every coil to its contacts and every wire that leaves the sheet.

- Wires that stay keep their number. New wires on an existing machine take numbers from the next unused thousand. A number is never used again for a different job.

- Show device terminal numbers, cable numbers and pin numbers.

- Wire colours follow the current NFPA 79. Give the colour key on the drawing.

- Panel layouts are to scale with positions that can be measured from the lower left of the subpanel. Mark devices that move.

##### 4 Layers and text

- BORDER, SYMBOL, WIRE-POWER, WIRE-CTRL, DEVICE, DUCT, DIM, TEXT, HIDDEN, CENTER. Object outlines 0.5 mm, everything else 0.18 to 0.35 mm.

- Text 0.09 in minimum on the plot, capitals.
