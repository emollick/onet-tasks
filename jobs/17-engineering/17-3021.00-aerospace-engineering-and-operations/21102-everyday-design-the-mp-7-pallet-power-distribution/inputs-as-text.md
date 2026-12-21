# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-101\_Rev\_F\_Pallet\_Power\_Distribution.pdf

[Open the file](inputs/DS-101_Rev_F_Pallet_Power_Distribution.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
NISHNA AIRBORNE RESEARCH, INC.
DS-101 Pallet Power Distribution
Rev F, 18 March 2025
DS-101 Rev F
Page 1
1. Scope
1.1
This standard covers 28 VDC power distribution on removable instrument pallets carried in Ship 1 and Ship
2 (C208B). It starts at the mission power receptacle and ends at the power connector on each pallet unit.
Data and antenna wiring is covered in DS-102.
1.2
The mission power receptacle and everything ahead of it is part of the aircraft and is not to be altered by a
pallet design.
2. Power source
2.1
Receptacle J400, cabin left side at FS 284. 28 VDC nominal, protected by the 40 A MISSION PWR breaker
on the aircraft side panel. Insert arrangement 22-2, socket contacts. Pin A = +28 V, pin B = return, pin C =
airframe ground.
2.2
The total continuous load of a pallet, including the PDU's own control circuit, shall not exceed 80 percent of
the source breaker (32 A) in any condition of operation.
3. Load analysis and breakers
3.1
Tabulate every load for each condition of operation in the campaign. Any current lasting more than 2
minutes is continuous. Anything shorter is intermittent. Thermostatically controlled heaters count as
continuous at full current.
3.2
Each unit has its own breaker. Use the smallest stocked rating that the unit's highest continuous current
loads to 80 percent or less. Confirm that starting current will not trip it.
3.3
Use the currents on the equipment power list as given for 28 V. No correction for bus voltage is needed.
4. Wire
4.1
Wire is M22759/16, 22 AWG minimum. Use the smallest gauge that satisfies both Table 1 for the breaker
ahead of it and the voltage drop limits in 4.2.
Table 1. Wire gauge, breaker and resistance
AWG
22
20
18
16
14
12
10
8
Largest breaker, A
5
7.5
10
15
20
30
40
50
Ohms per 1000 ft
16.2
9.88
6.23
4.81
3.06
2.02
1.26
0.701
Table 2. Voltage drop limits, +28 V and return conductors together
Run
Continuous
Intermittent
Feeder, J400 to PDU input, at total pallet load
0.5 V
1.0 V
Each branch, PDU output to unit connector, at unit load
0.5 V
1.0 V
4.2
Calculate drop from Table 1 resistance (20 deg C, no temperature correction) and the one-way length on
the equipment power list, doubled for the return. Wiring inside the PDU is neglected.
4.3
One gauge is used for the whole of a branch, inside the PDU and out: +28 V, return and chassis ground.
The same applies to the feeder, from J400 through K1 to the bus bar and from the return bus through the
shunt back to J400.
4.4
A tap from the feeder to the line side of a breaker may be no smaller than 18 AWG and no longer than 6 in.
4.5
Twist +28 V and return together outside the PDU.
5. Standard PDU circuit
5.1
Master contactor K1 sits between the input receptacle J1 and the +28 V bus bar. It is controlled by the
MASTER switch S1, a lever-lock toggle.

--- page 2 of 3 ---
NISHNA AIRBORNE RESEARCH, INC.
DS-101 Pallet Power Distribution
Rev F, 18 March 2025
DS-101 Rev F
Page 2
5.2
Control breaker CB2 (circuit 02) taps the feeder ahead of K1. It supplies S1 and the K1 coil, the PWR
AVAIL light DS1, the meter M1, and the MASTER ON light DS2 through the K1 auxiliary contact. DS1 and
M1 therefore work before the master is closed.
5.3
Branch breakers are fed from the bus bar. Where a unit has its own panel switch, the switch is wired
between its breaker and its output receptacle.
5.4
Coil suppression. Fit diode CR1 across the K1 coil, cathode to the +28 V side.
5.5
Meter M1 reads supply volts and total pallet amps. Its shunt R1 goes in the return, between the return bus
and J1 pin B.
6. Returns and grounds
6.1
Power return is carried by wire to J400 pin B. It is not connected to the chassis inside the PDU. Branch and
control returns go to the return bus TB1.
6.2
Chassis grounds from J1 pin C and from every output receptacle pin C go to ground bar E1. If a unit has no
chassis terminal, it grounds through its mount. Omit the ground conductor from that cable and leave pin C of
the output receptacle wired to E1.
7. Connectors
7.1
The side of a connector that stays live when unmated has socket contacts. The PDU input J1 has pins and
the outputs have sockets. Pin A = +28 V, pin B = return, pin C = chassis ground, throughout.
Table 3. Contacts
Insert
Contacts
Wire accepted
Continuous limit
Used for
14S-7
3 x #16
22 to 16 AWG
13 A
Outputs
16-10
3 x #12
14 to 12 AWG
23 A
Outputs needing wire heavier than 16 AWG
22-2
3 x #8
10 to 8 AWG
46 A
Feeder
8. Identification
8.1
Pallet units are A1, A2 and so on as shown on the equipment power list. The breaker, output receptacle,
cable and wire circuit for a unit all take the number 10 plus the unit number: unit A4 has CB14, J14, W14
and circuit 14. The feeder is cable W1, circuit 01.
8.2
Wire numbers follow the pattern 7P14B18: pallet 7, P for DC power, circuit 14, segment B, 18 AWG. Add N
for a return and G for a chassis ground (7P14B18N). The segment letter changes at every connector,
switch, breaker or terminal. Letter the +28 V, return and ground runs separately. Each begins at A, at J400
for the feeder and at the PDU bus, return bus or ground bar for a branch. Where several wires meet at one
terminal each has its own letter. Skip I and O.
8.3
The wire list has one line per wire, inside the PDU and out. Enter lengths in feet for cables and CTS (cut to
suit) inside the PDU.
9. Front panel
9.1
Start from blank FP-3U. Components and their bodies stay out of the keep-out areas marked on the blank
and at least 0.10 in from them and from each other. Breakers and switches are at least 0.85 in apart, centre
to centre. Clear depth behind the panel is 3.00 in.
9.2
Bus-fed breakers go in one horizontal row at equal pitch, so that they can share the bus bar, in power-up
order from left to right. CB2 is not on the bus bar and stands apart from that row.
9.3
Toggles are ON in the up position. Place the meter and lights where they can be read while the MASTER
switch is operated.

--- page 3 of 3 ---
NISHNA AIRBORNE RESEARCH, INC.
DS-101 Pallet Power Distribution
Rev F, 18 March 2025
DS-101 Rev F
Page 3
9.4
Engrave a legend for every control, indicator and breaker: upper case, names 0.125 in high, ON/OFF and
units 0.100 in. White fill on black. The legend must not be covered by a bezel, knob or toggle lever. Breaker
ratings are moulded on the button and are not engraved.
10. Drawings
10.1
Wiring diagrams are 11 x 17. They show every unit, connector and contact, terminal, breaker rating, wire
number and gauge, with notes for anything the shop must know. Front panel drawings are full size in the
DXF, in inches. Dimension hole centres from the lower left corner of the panel, two places, hole sizes three
places. Holes are +/- .005, locations +/- .01.
10.2
Title block: company, title, drawing number, revision, date, drawn by, approved by, scale, sheet. First issue
is revision A. The approval block is signed by the Director of Maintenance.
10.3
The parts list covers stock items for the PDU and its cables with stock number and quantity. Terminals,
sleeving and hardware are shop supplies and are not listed.
Revision record
Rev
Date
Change
Approved
D
11 Feb 2022
Lever-lock MASTER switch made standard (5.1)
A. Thompson
E
3 Oct 2023
Table 3 added; 16-10 outputs stocked
A. Thompson
F
18 Mar 2025
Feeder and branch voltage drop limits separated (Table 2)
A. Thompson
```

## FP-3U\_blank.dxf

[Open the file](inputs/FP-3U_blank.dxf) · CAD drawing (DXF), 50 KB

```
Drawing with 22 objects on the layers 0, Defpoints, OUTLINE, MTG_HOLES, KEEPOUT, CENTER, CUTOUTS, BODY, LEGEND, DIM, NOTES
Text in the drawing:
KEEP-OUT OUTSIDE THIS LINE (CHASSIS FLANGES AND RACK RAILS)
FP-3U FRONT PANEL BLANK   REV C   NISHNA AIRBORNE RESEARCH, INC.
1. MATERIAL .125 6061-T6. FINISH BLACK ANODIZE AFTER MACHINING. VIEWED FROM FRONT.
2. RACK SLOTS (4) .281 HIGH AND CHASSIS SCREW HOLES (4) DIA .177 ARE IN THE BLANK AS STOCKED.
3. USABLE AREA 16.50 X 4.32. CLEAR DEPTH BEHIND PANEL 3.00.
4. UNITS INCHES, FULL SIZE. ORIGIN IS THE LOWER LEFT CORNER OF THE PANEL.
```

## Form\_NAR-WL\_Rev\_B.xlsx

[Open the file](inputs/Form_NAR-WL_Rev_B.xlsx) · Excel workbook, 11 KB

**Sheet: Loads**

| Pallet power load analysis |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pallet |   | Document no. |   |   |   |   |   |   |   |   |   |   |   |   |
| Rev / date |   | Prepared by |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Equipment | Breaker | Continuous current for sizing, A | Breaker rating, A | Percent of rating | Wire AWG | One-way run, ft | Drop, continuous, V | Intermittent current, A | Drop, intermittent, V | Condition 1: | Condition 2: | Condition 3: | Remarks |

**Sheet: Wire list**

| Wire list |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Pallet |   | Document no. |   |   |   |   |   |   |   |   |
| Rev / date |   | Prepared by |   |   |   |   |   |   |   |   |
| Wire no. | Cable | From item | From terminal | To item | To terminal | AWG | Wire stock no. | Length | Function | Remarks |

**Sheet: Parts list**

| Parts list |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Pallet |   | Document no. |   |   |   |   |
| Rev / date |   | Prepared by |   |   |   |   |
| Item | Stock no. | Description | Quantity | Unit | Reference designators | Remarks |

## MP7-SK-01\_Pallet\_Arrangement.pdf

[Open the file](inputs/MP7-SK-01_Pallet_Arrangement.pdf) · PDF, 3 KB

```
PALLET MP-7, ARRANGEMENT AND POWER RUNS (operator sits aft of the rack, facing forward)
RACK, 19 in EIA
A7 DISPLAY
on swing arm, converter behind
A8 NETWORK SWITCH
1U
PDU
3U, front faces operator
A1 DAQ
3U
A6 INS
tray, bottom of rack
INSTRUMENT SHELF
A2 NH3 ANALYZER
shock mounted
A3 PUMP
floor isolators
A5 OPC
inlet tee
PALLET BASE, 48 x 40, clamps to seat rails
A4 INLET HEATER
window plate, FS 228
J400 MISSION PWR
cabin left side, FS 284
A9 AIR DATA PROBE
left wing strut pod
W1
W19, existing strut conduit
W14
NOTES
1. Diagrammatic, not to scale. Cable run lengths are on the equipment power list.
2. Only the runs that leave the pallet are shown. Runs W11 to W13 and W15 to W18 stay on the pallet.
3. PDU rear plate faces forward. Allow for connectors behind the rack.
NISHNA AIRBORNE RESEARCH, INC.
Pallet Arrangement, MP-7
DWG MP7-SK-01
REV -
DRAWN A. PALMER
9 SEP 2026
```

## MP7\_Equipment\_Power\_List.xlsx

[Open the file](inputs/MP7_Equipment_Power_List.xlsx) · Excel workbook, 7 KB

**Sheet: MP-7 power**

| Pallet MP-7 equipment power list |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Compiled B. Fisher, 10 September 2026, from manufacturer manuals and bench measurements. All currents at 28.0 VDC. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Equipment | Model | Serial | Running current, A | Highest current, A | Highest current, duration and cause | One-way cable run from PDU, ft | Unit power connector | +28 V | Return | Chassis | Wire accepted at unit | Remarks |
| A1 | Data acquisition system | Corrigan DR-16 | DR16-0418 | 3.2 | 4.5 | 20 s, boot | 4 | J1, 3-pin circular | A | B | C | 22-18 AWG | Records everything. Must stay up the whole flight. |
| A2 | Ammonia analyzer, laser | Tessaro AM-410 | 410-0092 | 7.5 | 11 | 15 min, cell warm-up | 6 | PWR, 3-pin circular | 1 | 2 | 3 | 16-12 AWG | Draws 11.0 A until the cell is at temperature, then 7.5 A. |
| A3 | Scroll pump, brushless | Vanterra SP-80 | V80-2217 | 8.5 | 26 | 0.5 s, motor start | 5 | TB1 screw terminals | 1 | 2 | 3 | 16-10 AWG | Pulls sample flow for A2. Start measured on the bench 2 Sept. |
| A4 | Inlet line heater and controller | NAR-built, 120 W | NAR-IH-3 | 4.3 | 4.3 | Cycles on thermostat | 8 | TB1 screw terminals | 1 | 2 | GND | 20-14 AWG | Window plate inlet. |
| A5 | Optical particle counter | Brightwell P-300 | 300-1140 | 1.8 | 2.6 | 10 s, blower start | 7 | P1, 3-pin circular | 1 | 2 | 3 | 24-20 AWG |   |
| A6 | GPS/INS | Lodestar N2 | N2-5561 | 0.9 | 1.3 | 30 s, alignment | 4 | PWR, 4-pin circular | 1 | 3 | none | 24-20 AWG | Pins 2 and 4 not used. Case grounds through tray. |
| A7 | Operator display and converter | Hallam PD-15 | 15-0733 | 3 | 3.4 | 5 s, start | 6 | TB1 screw terminals | + | - | FG | 22-12 AWG | Laptop docks here too. Figures include it. |
| A8 | Ethernet switch, 8 port | Portway IE-8 | 8E-20931 | 0.5 | 0.5 |   | 3 | Screw terminals | V1+ | V1- | FG | 24-12 AWG | V2 terminals not used. |
| A9 | Air data probe | Stratwell ADP-5 | ADP-077 | 1.2 | 1.5 | 10 s, start | 28 | J1, 3-pin circular | A | B | C | 20-16 AWG | Left strut pod. Run goes through existing conduit, length measured with a pull string. |
|   | GPS antenna | Lodestar GA-1 | 1-8804 |   |   |   |   |   |   |   |   |   | Powered by A6 through the coax. No PDU circuit. |
|   | Filter pack sampler | NAR-built | NAR-FP-1 |   |   |   |   |   |   |   |   |   | Own battery. No PDU circuit. |
|   | Zero-air cylinder and regulator | Size 10 |   |   |   |   |   |   |   |   |   |   | No electrical power. |
| Mating connectors for A1, A2, A5, A6 and A9 come with the units and are in the pallet bin. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Feeder W1, J400 to PDU: 10 ft one way. |   |   |   |   |   |   |   |   |   |   |   |   |   |

## MP7\_Meeting\_Notes\_2026-09-10.docx

[Open the file](inputs/MP7_Meeting_Notes_2026-09-10.docx) · Word document, 37 KB

#### MP-7 pallet meeting, notes

Thursday 10 September 2026, 9:00, Hangar 3 office  
Present: Keisha Pierce, Betty Fisher, Anthony Palmer, Kayla Richardson, Alan Thompson, Hannah Johnston (notes)

##### Campaign

Fall ammonia survey for the Tri-State Nutrient Consortium, Ship 2. Pallet goes into the aircraft Monday 5 October. First survey flight is planned for Monday 12 October. Six flights of about four hours.

##### Equipment

Betty confirmed that the equipment is settled and issued the power list after the meeting. Anthony has the arrangement sketch, MP7-SK-01.

##### How the pallet will be run

Kayla and Betty went through the operating sequence:

1.  After engine start, operator checks volts on the PDU meter, then selects MASTER on.

2.  Breakers DAQ, NETWORK, INS, DISPLAY and AIR DATA in, and left in for the flight.

3.  NH3 and INLET HEAT on. The analyzer needs about 15 minutes to warm up, done on the ramp and in the climb.

4.  OPC on once the analyzer reports ready.

5.  PUMP on last. It is never run while the analyzer is warming up, because ramp air would foul the cell. From then on everything runs until the descent.

Shutdown is PUMP off, then INLET HEAT off, then MASTER off.

##### PDU front panel

- PUMP and INLET HEAT each get a toggle switch on the panel. Pulling a breaker every time is not acceptable to the operator. The other units are controlled by their breakers.

- Betty asked for these breaker legends, in power-up order: DAQ, NETWORK, INS, DISPLAY, AIR DATA, NH3, INLET HEAT, OPC, PUMP. Control breaker is CONTROL.

- Switches: MASTER, INLET HEAT, PUMP. Lights: PWR AVAIL (amber) and MASTER ON (green). Meter: 28 VDC BUS.

- Kayla asked that PUMP and MASTER not be next to each other. She has had the wrong one switched off in turbulence.

##### Fabrication

- Anthony will mill and engrave the panel from the DXF on Monday 21 September. He would like a paper print to check against.

- Cables will be made up from the wire list the same week.

- Alan will review and sign the drawings before release.

## PDU\_Stock\_Parts\_Sheet\_2026-09.pdf

[Open the file](inputs/PDU_Stock_Parts_Sheet_2026-09.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
NISHNA AIRBORNE RESEARCH, INC.
PDU Stock Parts Sheet
September 2026
Stores, Hangar 3
Page 1
Stores reference for PDU builds. Dimensions in inches. Stock count 9 September 2026, A. Palmer.
Stock no.
Description
Bin
On hand
CB-3
Breaker, push-pull, trip-free, 3 A
C2-01
14
CB-5
Breaker, push-pull, trip-free, 5 A
C2-02
11
CB-7.5
Breaker, push-pull, trip-free, 7.5 A
C2-03
6
CB-10
Breaker, push-pull, trip-free, 10 A
C2-04
8
CB-15
Breaker, push-pull, trip-free, 15 A
C2-05
5
CB-20
Breaker, push-pull, trip-free, 20 A
C2-06
4
SW-LL1
Toggle, SPST, lever-lock, 20 A resistive / 15 A motor
C2-11
3
SW-T1
Toggle, SPST, bat handle, 20 A resistive / 15 A motor
C2-12
7
LT-28G
Panel light, LED, green, 28 V, 20 mA
C2-15
9
LT-28A
Panel light, LED, amber, 28 V, 20 mA
C2-16
8
MTR-50
Digital volt/ammeter, 28 V supply, 30 mA, 50 mV shunt input
C2-18
2
SH-50
Shunt, 50 A / 50 mV
C2-19
2
K-50
Contactor, SPST-NO 50 A, 28 V coil, with auxiliary NO contact 5 A
C3-01
3
D-400
Diode, 400 V 1 A, sleeved, ring terminals
C3-02
20
BB-12
Bus bar, copper, 12 in, drilled at assembly to breaker pitch
C3-04
4
TB-R16
Return bus, 2 studs 1/4-28, 16 screws #8
C3-05
3
GB-12
Ground bar, bonds to tray, one stud 1/4-28, 12 screws #8
C3-06
5
RCB-3U
Chassis, 3U x 12 deep, with punched rear plate (Fig. 6)
D1
2
FP-3U
Front panel blank, 3U, .125 6061-T6, see FP-3U_blank.dxf
D1
4
R22-2P
Box receptacle, 22-2, pins
C4-01
3
P22-2S
Cable plug with clamp, 22-2, sockets
C4-02
3
P22-2P
Cable plug with clamp, 22-2, pins
C4-03
3
R14S-7S
Box receptacle, 14S-7, sockets
C4-05
16
P14S-7P
Cable plug with clamp, 14S-7, pins
C4-06
15
R16-10S
Box receptacle, 16-10, sockets
C4-08
6
P16-10P
Cable plug with clamp, 16-10, pins
C4-09
6
BP-14
Blanking plate, 14S position
C4-12
12
BP-16
Blanking plate, 16 position
C4-13
9
W-22
Wire, M22759/16-22-9, white
Reel rack
600 ft
W-20
Wire, M22759/16-20-9, white
Reel rack
450 ft
W-18
Wire, M22759/16-18-9, white
Reel rack
380 ft
W-16
Wire, M22759/16-16-9, white
Reel rack
210 ft
W-14
Wire, M22759/16-14-9, white
Reel rack
165 ft
W-12
Wire, M22759/16-12-9, white
Reel rack
90 ft
W-10
Wire, M22759/16-10-9, white
Reel rack
70 ft
W-8
Wire, M22759/16-8-9, white
Reel rack
85 ft

--- page 2 of 2 ---
NISHNA AIRBORNE RESEARCH, INC.
PDU Stock Parts Sheet
September 2026
Stores, Hangar 3
Page 2
Panel mounting data, viewed from the front
0.50
0.70
1.30
Fig. 1  Breakers, all ratings
Mounting hole dia .445
Key hole dia .130, below centre
Button dia .50, depth behind panel 1.75
Terminals LINE (top), LOAD (bottom)
0.44
0.75
1.30
Fig. 2  SW-LL1, SW-T1
Mounting hole dia .475
Key hole dia .130, above centre
Lever sweep .60 up/down, depth 1.50
Terminals 1 (line), 2 (load)
0.70
0.70
Fig. 3  LT-28G, LT-28A
Mounting hole dia .505
Bezel dia .62, depth 1.40
Terminals + and -
bezel 1.89
CUTOUT
1.772 x .866
bezel 1.02
Fig. 4  MTR-50
Corner radius .03 max, snap-in, depth 2.20
MTR-50 terminals
V+   supply and volts, 10 to 40 VDC
V-   connect to the J1 side of the shunt
S+   shunt sense, return bus side
S-   shunt sense, J1 side
Shunt must be in the return lead.
Sense wires twisted, 22 AWG.
Fig. 5 Terminals on K-50 and SH-50
Item
Terminals
K-50 contactor
A1 line and A2 load (main, 1/4-28 studs); X1 and X2 coil, 28 VDC 0.30 A, pull-in 18 V, no internal
suppression; 13 and 14 auxiliary contact, closes with main
SH-50 shunt
Two 1/4-28 current studs, marked BUS and SUPPLY, each with its own sense screw
Fig. 6 RCB-3U rear plate and tray
Rear plate is punched as supplied: one size 22 position, eight size 14S positions and three size 16 positions.
Cover unused positions with BP-14 or BP-16. K-50, SH-50, TB-R16 and GB-12 mount on the chassis tray at fixed
holes, clear of the front panel depth allowance.
Breaker trip times, CB series, 25 deg C
Percent of rating
100
135
200
300
400
600
Trip time
No trip
Within 1 hour
8 to 35 s
3 to 12 s
1.5 to 6 s
0.6 to 3 s
```
