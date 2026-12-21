# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Halvorsen\_motion\_selection\_guide\_260-E.pdf

[Open the file](inputs/Halvorsen_motion_selection_guide_260-E.pdf) · PDF, 11 KB

```
--- page 1 of 3 ---
Halvorsen Motion   Bulletin 260-E   01/2026
Page 1
Halvorsen Motion: HS servo, ST stepper and PG gearhead
selection guide
Bulletin 260-E, January 2026. Supplied by Saginaw Valley Motion & Control.
HS servo motors
Motor
Rated
power
Supply to
drive
Rated
torque,
continuous,
N-m
Peak
torque, 3
s, N-m
Rated and maximum
speed
Rotor
inertia,
kg-cm2
Flange
Length
A, mm
Mass,
kg
HS-020
200 W
120 or 240
VAC 1-ph
0.64
1.92
3,000 rpm at 120 VAC
(5,000 max at 240)
0.17
60 mm
89
0.9
HS-040
400 W
120 or 240
VAC 1-ph
1.27
3.81
3,000 rpm at 120 VAC
(5,000 max at 240)
0.28
60 mm
108
1.3
HS-075
750 W
120 or 240
VAC 1-ph
2.39
7.17
3,000 rpm at 120 VAC
(5,000 max at 240)
0.96
80 mm
131
2.7
HS-100
1,000 W
240 VAC
1-ph only
3.18
9.54
3,000 rpm
(5,000 max)
1.40
80 mm
152
3.5
Continuous torque is constant from 0 to 3,000 rpm. Operation above 3,000 rpm is not available on 120 VAC. 17-bit absolute encoder on all
models. Suffix -B adds a 24 VDC holding brake (0.4 A) and 36 mm to length A.
Motor mounting, mm
Flange
Square
Pilot
Holes
Bolt circle
Shaft
Shaft length
Key
60 mm
60
50 h7
4 x 5.5 thru
70
14 h6
30
5 x 5 x 20
80 mm
80
70 h7
4 x 6.6 thru
90
19 h6
35
6 x 6 x 25
HSD servo drives
Drive
For motor
Input current at full
rated output, 120 VAC
Control supply
Line fuse,
time delay
H x W x D, mm
Clearance
HSD-020
HS-020
3.1 A
24 VDC, 0.5 A
6 A
150 x 45 x 160
50 mm above and below,
10 mm each side
HSD-040
HS-040
5.6 A
24 VDC, 0.5 A
10 A
150 x 45 x 160
50 mm above and below,
10 mm each side
HSD-075
HS-075
10.2 A
24 VDC, 0.5 A
15 A
170 x 60 x 175
50 mm above and below,
10 mm each side
HSD-100
HS-100
7.4 A at 240 VAC
24 VDC, 0.5 A
15 A
170 x 60 x 175
50 mm above and below,
10 mm each side
Main power (L1, L2) and control power are separate. With main power off and control power on, the drive keeps encoder position, settings and
fault display. The main input may be switched by a contactor up to 20 times per hour. DC bus discharges to below 50 V in 5 minutes. No
safe-torque-off input on this series. Regeneration resistor is built in.

--- page 2 of 3 ---
Halvorsen Motion   Bulletin 260-E   01/2026
Page 2
HSD drive connections
Terminal
Name
Function
TM1-L1 / L2
Main power
120 VAC line and neutral. 14 AWG
TM1-PE (2 screws)
Ground
Supply ground and motor ground
TM2-U / V / W
Motor power
Motor cable: U red, V white, W black, ground green/yellow to TM1-PE. Shield clamp
on drive chassis
TM3-1 / TM3-2
Control power
+24 VDC / 0 V
CN2
Encoder
Plug-in encoder cable
CN1-1 / CN1-2
PULS+ / PULS-
Step input, 5 V differential, 500 kHz maximum
CN1-3 / CN1-4
SIGN+ / SIGN-
Direction input, 5 V differential
CN1-5
SHLD
Shield for step and direction cable
CN1-6
COM+
+24 VDC common for digital inputs
CN1-7
SON
Servo on. Active when connected to 0 V. Motor is free when open
CN1-8
ARST
Alarm reset. Momentary to 0 V. Alarms also clear when control power is cycled
CN1-9 / CN1-10
ALM+ / ALM-
Isolated transistor output, 24 VDC 50 mA. Conducts when drive is healthy and control
power is on. ALM+ is the more positive side. Loss of main power with SON off is not
an alarm
CN1-11 / CN1-12
INP+ / INP-
In position. Isolated transistor output
CN1-13 to 15
No connection
CN1 is supplied as a 15-position pluggable screw terminal, 24 to 16 AWG.
HSD drive settings used in step-and-direction applications
No.
Setting
Range
Factory
PA01
Control mode
0 position, 1 speed, 2 torque
0
PA04
Pulse input type
0 step and direction, 1 CW/CCW, 2
quadrature
2
PA08
Command pulses per motor revolution
1,000 to 10,000 in steps of 500
10,000
PA09
Direction sense
0 or 1
0 (DIR on = CW
facing shaft)
PA13 / PA14
Torque limit, CW / CCW
0 to 300% of motor rated torque, steps of 1%
300 / 300
PA17
At torque limit for longer than 0.5 s
0 hold, 1 alarm and stop
0
PA20
Position error alarm
0.1 to 20.0 motor revolutions
5.0

--- page 3 of 3 ---
Halvorsen Motion   Bulletin 260-E   01/2026
Page 3
ST34 closed-loop stepper motors with STD-80 drive
120 VAC input, 80 V bus. Usable torque in N-m with drive at rated current. The figure is the pull-out curve less the 10%
reserve Halvorsen recommends, so no further derating for stall is needed. Continuous to these values at 40 C ambient.
Motor
0 rpm
100
300
450
600
750
900
1,200
1,500
max
Length,
mm
Mass,
kg
ST34-085
8.2
8.0
5.9
4.5
3.4
2.7
2.2
1.5
1.0
118
3.9
ST34-120
11.6
11.4
7.6
5.7
4.3
3.4
2.8
1.9
1.3
150
5.2
Both motors: 86 mm flange with 80 mm PG adaptor, 14 mm shaft. STD-80 drive: 7.0 A input at 120 VAC, 15 A fuse, 165 x 55 x 130 mm.
Connector CN1 and 24 VDC control supply (0.4 A) as on HSD drives.
PG planetary gearheads
Model
Ratios
Efficiency at
rated load
Rated
output
torque, N-m
Acceleration
torque, N-m
Maximum
input, rpm
Backlash
Length incl.
motor
adaptor, mm
Mass,
kg
PG60
5, 10
95%
35
60
6,000
10 arc-min
94
1.3
PG60
15, 20, 25
90%
40
70
6,000
12 arc-min
112
1.7
PG80
3, 5, 10
95%
85
150
5,000
8 arc-min
121
2.6
PG80
15, 20, 25, 30
90%
110
190
5,000
10 arc-min
150
3.3
PG60 takes 60 mm motors. PG80 takes 80 mm motors and ST34. Order as PG80-20-HS075 and so on. Output turns the same direction as the
motor.
Gearhead output end, mm
Model
Flange
square
Pilot
Mounting holes
Bolt
circle
Output
shaft
Shaft
length
Key
Permitted
overhung load
PG60
60
40 h7
4 x M5 x 10 deep
52
14 h7
30
5 x 5 x 22
400 N
PG80
80
60 h7
4 x M6 x 12 deep
70
20 h7
36
6 x 6 x 28
900 N
Motor connectors
Length A (motor)
Length (gearhead)
Shaft
Output flange, holes at 45 degrees
```

## KT-DS-07\_powered\_bench\_equipment\_rev4.docx

[Open the file](inputs/KT-DS-07_powered_bench_equipment_rev4.docx) · Word document, 40 KB

Rev 4, January 12, 2026. Owner: Tunde Butler. Applies to every Kearsley product that plugs into a wall outlet.

#### 1 Drive sizing

1.1 Size from torque measured on real machines, not from the actuator catalog. Use the highest running torque recorded on any machine at the maximum load for each test rate.

1.2 Required torque at the actuator shaft is 1.5 times that figure. The motor and gearhead together, after gearhead efficiency, must supply it continuously at the speed the test rate calls for.

1.3 The gearhead rated torque and the coupling nominal torque must also be at or above the required torque. Use a jaw coupling with a spider, so a failed spider does not release the load.

1.4 A holding brake is needed only where the actuator can back-drive.

1.5 Set the drive torque limit so that a stalled drive cannot take the structure past its proof load, on the easiest-running machine as well as the stiffest. The machine must still be able to restart at rated load. Record the setting.

#### 2 Supply

2.1 All bench equipment runs from one 120 VAC, 15 A receptacle. Nameplate current, taken as the sum of the full-load inputs of everything connected, is not to exceed 12 A.

2.2 Inlet is a filtered C14 with a 2-pole switch. Fuse the line conductor separately for the drive (per drive maker) and for the 24 VDC supply (3 A). Do not fuse the neutral.

2.3 Load the 24 VDC supply to no more than 80% of its rating, all devices on. Bond its negative to ground at one point in the panel.

#### 3 Stopping and load protection

3.1 The E-stop removes main power from the drive through a contactor, switching line and neutral. Control power, console and 24 VDC stay on so that test data is kept. A second E-stop contact tells the console.

3.2 Releasing the E-stop must not restore drive power. Use a momentary DRIVE ON button and a seal-in contact on the contactor. The button lamp shows drive power is on.

3.3 The console load trip contact is wired in series with the contactor coil. Set it at 105% of rated capacity.

3.4 Travel limits are switches with normally closed contacts, so that a broken wire stops motion. They trip no closer than 0.10 in to a mechanical stop. Soft limits are set 0.10 in inside the switches.

#### 4 Wiring

4.1 Control voltage is 24 VDC, including contactor coils and lamps. Conductors, minimum sizes and colors are below.

| **Circuit**               | **Size**                                | **Color**    | **Wire numbers** |
|---------------------------|-----------------------------------------|--------------|------------------|
| 120 VAC line              | 14 AWG                                  | Black        | 100 to 149       |
| 120 VAC neutral           | 14 AWG                                  | White        | 150 to 179       |
| Protective ground         | 14 AWG                                  | Green/yellow | PE               |
| +24 VDC and switched 24 V | 18 AWG, 20 AWG in multi-conductor cable | Blue         | 200 to 279       |
| 0 VDC                     | 18 AWG, 20 AWG in multi-conductor cable | White/blue   | 280 to 299       |
| Sensor and step signals   | 22 AWG shielded, twisted pairs          | Per cable    | 300 to 399       |
| Motor and encoder         | Maker's cable                           | Per maker    | By cable number  |

4.2 A wire keeps its number until it passes through a contact, fuse, coil or device.

4.3 Ground one end of each shield. The load cell and displacement shields land at the console. The step and direction shield lands at the drive.

4.4 Every wire leaving the enclosure passes through a panel terminal strip, except maker's motor and encoder cables and the sensor and step cables, which run unbroken.

#### 5 Wiring diagrams

5.1 One sheet, 11 x 17 landscape, with border and title block: company, product, title, drawing number, revision, date, drawn by, sheet. First issue for review is Rev A.

5.2 Show every device with its tag, part number or model, and terminal numbers, and every wire with its number, size and color. A cable list on the sheet may carry sizes and colors.

5.3 Show contacts de-energized, with E-stop released and limit switches clear. Mark which parts are inside the enclosure and which are on the machine.

| **Tag** | **Device**           | **Tag** | **Device**                      |
|---------|----------------------|---------|---------------------------------|
| CB, FU  | Breaker, fuse        | S       | Pushbutton, E-stop              |
| KM      | Contactor            | LS      | Limit switch                    |
| PS      | Power supply         | LC, LP  | Load cell, linear potentiometer |
| DR, M   | Drive, motor         | A       | Console                         |
| TS      | Panel terminal strip | J       | Inlet or connector              |

## KTC-2\_connection\_sheet\_revC.pdf

[Open the file](inputs/KTC-2_connection_sheet_revC.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Kearsley Testing Equipment Co.   KT-TS-31 Rev C
Page 1
KTC-2 Test Console: connection and settings sheet
Kearsley Testing Equipment Co.  |  Document KT-TS-31 Rev C  |  Y. Fontenot, March 2, 2026  |  Firmware 3.4 and later
The KTC-2 reads one load cell and one displacement sensor, runs a step-and-direction drive at a set rate, stores the test
curve and shows both readings. It is the same console used on the CM-250. Housing 7.5 x 5.5 x 2.4 in, with its own
post-mount arm. All wiring enters through the bottom gland plate to pluggable terminals, 26 to 14 AWG.
Terminals
Term.
Name
What it is
TB1
Power in
24 VDC +/-10%, 0.65 A maximum including everything fed from TB4-8
TB1-1
+24 V
TB1-2
0 V
Common with TB4-7 inside the console
TB1-3
PE
Housing ground
TB2
Load cell
Strain gauge bridge, 350 ohm or higher. 5.00 VDC excitation. Input range +/-4.0 mV/V
TB2-1
EXC+
TB2-2
SEN+
Jumper to TB2-1 for a 4-wire cell
TB2-3
SIG+
TB2-4
SIG-
TB2-5
SEN-
Jumper to TB2-6 for a 4-wire cell
TB2-6
EXC-
TB2-7
SHLD
Cable shield, this end only
TB3
Displacement
Ratiometric potentiometer input, 1 k to 10 k ohm, 16 bit over full stroke
TB3-1
REF
+5.00 V out
TB3-2
WIPER
0 to 5 V in
TB3-3
AGND
TB3-4
SHLD
Cable shield, this end only
TB4
24 V inputs
Input is ON with +24 V applied (PNP / sourcing devices or dry contacts from TB4-8). 5 mA each
TB4-1
DI1 UP LIMIT
ON = clear. OFF stops and blocks UP only
TB4-2
DI2 DOWN LIMIT
ON = clear. OFF stops and blocks DOWN only
TB4-3
DI3 E-STOP OK
ON = E-stop released. OFF ends the test, saves data, shows E-STOP
TB4-4
DI4 DRIVE OK
ON = drive healthy. OFF ends the test, saves data, shows DRIVE FAULT
TB4-5
DI5 FOOTSWITCH
Optional start/stop. Leave open if not used
TB4-6
DI6 SPARE
TB4-7
DCOM
0 V
TB4-8
+24 V OUT
0.3 A maximum, for switches and contacts
TB5
Motion
5 V differential line driver. 200 kHz maximum step rate
TB5-1
STEP+
TB5-2
STEP-
TB5-3
DIR+
Direction is ON for platen UP
TB5-4
DIR-
TB5-5
SHLD
Leave the shield open at this end. Land it at the drive
TB6
Relays
Dry contacts, 24 VDC, 2 A
TB6-1 / TB6-2
K1 RUN ENABLE
Normally open. Closes whenever the console is commanding or holding motion
TB6-3 / TB6-4
K2 LOAD TRIP
Closed when healthy. Opens when load passes setting P07, when the load cell circuit is open
or shorted, or when the console loses power. Re-closes while the DOWN key is held so the
load can be backed off

--- page 2 of 2 ---
Kearsley Testing Equipment Co.   KT-TS-31 Rev C
Page 2
Settings entered at commissioning
Settings are entered in the SETUP menu and recorded on the frame build card.
No.
Setting
Range and units
Notes
P01
Step scale
1 to 9,999,999 pulses per inch of platen
travel
Whole number. Includes drive, gearhead and
screw
P02
Test rate A
0.0010 to 5.0000 in/min
P03
Test rate B
0.0010 to 5.0000 in/min
P04
Jog rate
0.01 to 5.00 in/min
UP and DOWN keys
P05
Load cell capacity
lbf
From the cell nameplate
P06
Load cell output
mV/V at capacity
Nameplate nominal to start. Replaced by the
calibration value
P07
Load trip
lbf
Opens K2. 0.02 s response
P08
Displacement stroke
in
Full electrical stroke of the sensor
P09
Soft limit, upper
in of platen travel
0 = jack lower stop
P10
Soft limit, lower
in of platen travel
P11
Load polarity
NORM or INV
INV when the cell gives negative output in
compression
P12
Acceleration
0.1 to 50 in/min per s
Default 5.0
Readout performance
Load: 24-bit converter, 20,000 noise-free counts at +/-3 mV/V, added error less than 0.01% of cell capacity. Displacement:
added error less than 0.02% of stroke.
Homing
At power-up the operator holds DOWN until the DOWN limit opens. The console sets the platen position from that switch
and uses it for P09 and P10. No separate home switch is needed.
Installation notes
Keep load cell, displacement and step cables out of the duct that carries motor and 120 V wiring, 4 in apart on parallel runs
and crossing at right angles. The relays have no internal suppression. Coils they switch need a diode at the coil.
```

## LF-10\_BOM\_revD.xlsx

[Open the file](inputs/LF-10_BOM_revD.xlsx) · Excel workbook, 11 KB

**Sheet: LF-10 Rev D**

| LF-10 LOAD FRAME, HAND CRANK: BILL OF MATERIALS |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Assembly 10-0100 Rev D.  Costs rolled 07/06/2026, D. Drummond.  Material and shop cost per frame. Final assembly labor is not in this BOM. |   |   |   |   |   |   |   |   |   |   |
| Item | Part no. | Description | Qty | UOM | Make / buy | Unit cost, \$ | Ext. cost, \$ | Source | Rev | Notes |
| 1 | 10-0110 | Base weldment, LF-10 | 1 | EA | Make | 186 | 186 | Shop | D |   |
| 2 | 10-0114 | Cover, rear, base | 1 | EA | Make | 21.5 | 21.5 | Shop | B |   |
| 3 | 40-0105 | Screw jack MJ5-24-U, 5 ton, 24:1 | 1 | EA | Buy | 418 | 418 | Brandt-Leland |   |   |
| 4 | 30-0231 | SHCS 1/2-13 x 1-3/4, jack to base | 4 | EA | Buy | 0.62 | 2.48 | Genesee Fastener |   |   |
| 5 | 30-0318 | Lockwasher 1/2 | 4 | EA | Buy | 0.06 | 0.24 | Genesee Fastener |   |   |
| 6 | 20-0121 | Column, 1.250 dia x 46.0, TGP, threaded one end | 2 | EA | Make | 58.4 | 116.8 | Shop | C |   |
| 7 | 30-0412 | Nut, 1-1/4-12, column base | 4 | EA | Buy | 3.85 | 15.4 | Genesee Fastener |   |   |
| 8 | 20-0127 | Crosshead, 18 x 3.5 x 2.5, tapped 3/4-16 | 1 | EA | Make | 96 | 96 | Shop | B |   |
| 9 | 20-0129 | Nut, crosshead adjusting, knurled | 4 | EA | Make | 11.2 | 44.8 | Shop | A |   |
| 10 | 20-0133 | Platen, 8.00 dia, ground | 1 | EA | Make | 44.75 | 44.75 | Shop | B |   |
| 11 | 20-0136 | Platen screw adaptor | 1 | EA | Make | 19.3 | 19.3 | Shop | A |   |
| 12 | 20-0138 | Guide rod, 5/8 dia, with collar | 1 | EA | Make | 16.9 | 16.9 | Shop | B | Collar 1018 steel |
| 13 | 40-0121 | Bushing, guide rod, bronze, 5/8 | 1 | EA | Buy | 4.15 | 4.15 | Genesee Fastener |   |   |
| 14 | 20-0141 | Crank arm, 8.00 R | 1 | EA | Make | 38 | 38 | Shop | B |   |
| 15 | 40-0126 | Handle, revolving, crank | 1 | EA | Buy | 11.4 | 11.4 | Genesee Fastener |   |   |
| 16 | 30-0507 | Key, 3/16 sq x 1-1/4 | 1 | EA | Buy | 0.35 | 0.35 | Genesee Fastener |   | Jack shaft |
| 17 | 30-0511 | Set screw, 1/4-20 x 3/8, crank arm | 1 | EA | Buy | 0.12 | 0.12 | Genesee Fastener |   |   |
| 18 | 40-0129 | Cap, jack shaft, left end | 1 | EA | Buy | 1.1 | 1.1 | Brandt-Leland |   |   |
| 19 | 40-0140 | Proving ring, 10,000 lbf, with 0.0001 dial and cert | 1 | EA | Buy | 742 | 742 | Tri-County Metrology |   | Was 40-0138 to SN 0871 |
| 20 | 20-0150 | Piston adaptor, 3/4-16 UNF female | 1 | EA | Make | 22.6 | 22.6 | Shop | A |   |
| 21 | 20-0152 | CBR penetration piston, 1.954 dia | 1 | EA | Make | 47.5 | 47.5 | Shop | A | 3.000 sq in |
| 22 | 40-0146 | Dial indicator, 1.000 in x 0.001 | 1 | EA | Buy | 68 | 68 | Tri-County Metrology |   |   |
| 23 | 20-0155 | Bracket, dial, 3/8 split stem clamp | 1 | EA | Make | 18.25 | 18.25 | Shop | B |   |
| 24 | 40-0151 | Level, bullseye | 1 | EA | Buy | 3.9 | 3.9 | Genesee Fastener |   |   |
| 25 | 40-0153 | Foot, leveling, 3/8-16 | 4 | EA | Buy | 4.1 | 16.4 | Genesee Fastener |   |   |
| 26 | 50-0020 | Paint, gray, and masking | 1 | LOT | Make | 14 | 14 | Shop |   |   |
| 27 | 60-0011 | Nameplate, LF-10 | 1 | EA | Buy | 7 | 7 | Flushing Nameplate | C |   |
| 28 | 60-0014 | Decal, crank direction and rate | 1 | EA | Buy | 3.2 | 3.2 | Flushing Nameplate | A |   |
| 29 | 60-0016 | Decal, pinch point | 2 | EA | Buy | 1.4 | 2.8 | Flushing Nameplate | A |   |
| 30 | 90-0010 | Operator manual, LF-10 | 1 | EA | Make | 9 | 9 | Office | E |   |
| 31 | 90-0031 | Calibration certificate and folder | 1 | EA | Make | 6 | 6 | Cal lab |   |   |
| 32 | 70-0008 | Crate, LF series | 1 | EA | Buy | 64 | 64 | Lapeer Pallet | B |   |
|   |   |   |   |   |   | Total | 2061.94 |   |   |   |

**Sheet: Revisions**

| Rev | Date | Change | ECO | By |
|---|---|---|---|---|
| A | 09/14/2009 | First release | - | C. Ray |
| B | 06/03/2011 | Columns 1.250 dia, was 1.125 | ECO-0114 | C. Ray |
| C | 02/09/2015 | Base 14.00 high with jig holes, new rear cover | ECO-0163 | J. Adams |
| D | 04/17/2023 | Right wall of base to 3/8 plate. Cost re-rolled yearly since | ECO-0229 | J. Adams |

## LF-10\_crank\_torque\_2026-08-06.csv

[Open the file](inputs/LF-10_crank_torque_2026-08-06.csv) · CSV table, 1 KB

| frame\_sn | built | load\_lbf | raise\_running\_inlb | raise\_breakaway\_inlb | lower\_running\_inlb | remarks |
|---|---|---|---|---|---|---|
| 1187 | 07/2026 | 0 | 9 | 10 | 9 | New build, not shipped |
| 1187 | 07/2026 | 2000 | 45 | 50 | 36 | Setup: dial torque wrench on crank shaft; load from proving ring 2217; 72 F; C. Ray |
| 1187 | 07/2026 | 4000 | 80 | 91 | 64 |   |
| 1187 | 07/2026 | 6000 | 118 | 134 | 89 |   |
| 1187 | 07/2026 | 8000 | 153 | 175 | 115 |   |
| 1187 | 07/2026 | 10000 | 189 | 216 | 143 |   |
| 1162 | 10/2023 | 0 | 8 | 9 | 8 | Demo frame, well run in |
| 1162 | 10/2023 | 2000 | 41 | 47 | 33 |   |
| 1162 | 10/2023 | 4000 | 78 | 88 | 60 |   |
| 1162 | 10/2023 | 6000 | 111 | 127 | 84 |   |
| 1162 | 10/2023 | 8000 | 146 | 166 | 111 |   |
| 1162 | 10/2023 | 10000 | 180 | 206 | 136 |   |
| 0958 | 05/2016 | 0 | 10 | 11 | 10 | County lab unit, in for recal. Regreased before test |
| 0958 | 05/2016 | 2000 | 49 | 55 | 39 |   |
| 0958 | 05/2016 | 4000 | 88 | 100 | 67 |   |
| 0958 | 05/2016 | 6000 | 127 | 145 | 98 |   |
| 0958 | 05/2016 | 8000 | 166 | 189 | 126 |   |
| 0958 | 05/2016 | 10000 | 205 | 234 | 156 |   |

## LF-10\_general\_arrangement\_revD.pdf

[Open the file](inputs/LF-10_general_arrangement_revD.pdf) · PDF, 8 KB

```
FRONT VIEW
SCALE 1:6
CBR mold (ref)
14.00 C-C
20.00
2.00
9.50
14.00
45.50
14.00 TO 26.00 DAYLIGHT, PLATEN DOWN
8.00 R CRANK
1
2
3
4
5
6
7
8
9
RIGHT SIDE VIEW (crank removed)
SCALE 1:6
5.00
5.00
14.00
9.50
10
11
REAR
FRONT
ITEMS
1  Base weldment, 3/16 in plate, removable rear cover
2  Screw jack MJ5-24-U, 5 ton, 24:1
3  Column, 1.250 dia, 2 off
4  Crosshead, adjustable on column nuts
5  Proving ring, 10,000 lbf, 10.00 in over studs,
    3/4-16 UNF male stud each end
6  Piston adaptor, 3/4-16 UNF female, with CBR piston
7  Penetration dial, 1.000 in travel, on bracket with
    3/8 in split stem clamp
8  Platen, 8.00 dia
9  Crank arm and handle
10  Platen guide rod, 5/8 dia, with steel collar
11  4 holes, 3/8-16 UNC x 0.62 deep, on 5.00 x 5.00
    (factory jig holes, all Rev C and later bases)
NOTES
1. Rated capacity 10,000 lbf. Frame proof loaded to 15,000 lbf
    at build. Do not exceed proof load in service.
2. Platen travel 4.00 in, stop to stop, on jack stop nuts.
    0 = lower stop. Dimensions shown with platen at 0.
3. Crosshead tapped 3/4-16 UNF for ring stud.
4. Crank input 64 turns per inch. CW raises platen.
5. Guide rod collar moves 1:1 with platen. Inside rear wall has
    a 10-32 tapped strip, 1/2 in pitch, full height of collar
    travel, for brackets.
6. Left end of jack shaft is capped.
7. Weight 238 lb less test accessories.
8. Right wall of base is 3/8 in plate at item 11.
TEST REQUIREMENTS
Test
ASTM
Rate, in/min
Max, lbf
Soil CBR
D1883
0.05
10,000
Marshall stability
D6927
2.0 +/-0.15
6,000
Unconfined comp.
D2166
0.03 to 0.11
1,000
Marshall and D2166 rates cannot be held or are tedious by hand crank.
KEARSLEY TESTING EQUIPMENT CO.
Flint, Michigan
LF-10 LOAD FRAME, HAND CRANK
GENERAL ARRANGEMENT
DWG NO.
10-0100
REV
D
DRAWN
JA  04/17/23
SCALE / SHEET
1:6   1 of 1
REV  DATE        DESCRIPTION
BY
D
04/17/23
Right wall to 3/8 plate, item 11 note added
JA
C
02/09/15
Jig holes added to right wall, base height 14.00 was 12.50
JA
B
06/03/11
Column dia 1.250 was 1.125
CR
DIMENSIONS IN INCHES. .XX +/-.03  .XXX +/-.005 UNLESS NOTED
```

## MJ5-24-U\_jack\_data\_sheet.pdf

[Open the file](inputs/MJ5-24-U_jack_data_sheet.pdf) · PDF, 4 KB

```
Brandt-Leland Actuator Co.   MJ5-24-U   Rev 6
Page 1
Brandt-Leland MJ5 Series Machine Screw Jack
Data sheet MJ5-24-U  |  5-ton upright, translating screw, 24:1 worm gear  |  Rev 6
Ratings
Parameter
Value
Parameter
Value
Static capacity
10,000 lbf (tension or compression)
Worm gear ratio
24:1
Structural overload, no
permanent set
16,000 lbf
Input turns per inch of travel
64
Lift screw
1.500 in dia x 0.375 in pitch, Acme,
single start
Maximum input speed
1,800 rpm
Stroke, stop to stop
4.00 in (internal stop nuts both ends)
Maximum input torque
400 in-lb
Self-locking
Yes, at all loads, static. Will not
back-drive.
Maximum input power, 25%
duty
0.75 hp
Backlash, axial
0.006 in maximum
Lubricant
NLGI 2 EP grease, 2 fittings
Torque at the worm shaft
Typical values for a new, greased jack at 70 F. Interpolate between loads. Installed torque also depends on alignment, side
load and lubrication and should be checked on the finished machine.
Load, lbf
0
2,000
4,000
6,000
8,000
10,000
Raising, running, in-lb
8
43
78
113
148
183
Raising, breakaway, in-lb
10
50
90
131
171
211
Lowering, running, in-lb
8
33
58
83
108
133
Worm shaft (both ends alike)
Diameter
Extension
Keyway
Centerline height above
mounting face
Permitted
overhung load
0.750 +0.000/-0.001 in
2.00 in beyond
housing
3/16 x 3/32 x 1-1/4 in
1.75 in
110 lbf at
mid-extension
Outline (not to scale)
2.00
Worm shaft, 0.750 dia
Lift screw 1.500-0.375 Acme
Mounting face
CW input (facing this end) raises the screw
Second end, plain capped
```

## Price\_book\_and\_motion\_quote\_2026-08-11.xlsx

[Open the file](inputs/Price_book_and_motion_quote_2026-08-11.xlsx) · Excel workbook, 13 KB

**Sheet: Price book**

| PURCHASED PARTS PRICE BOOK: MOTION, SENSORS, ELECTRICAL |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Pulled 08/11/2026, D. Drummond.  Prices each in US dollars at 1 to 9 pieces. |   |   |   |   |   |   |   |   |
| Blank part no. = not set up yet. Block 41-0620 to 41-0639 is reserved for LF-10M, use in order.  Wiring diagram number reserved: 41-W-0107. |   |   |   |   |   |   |   |   |
| Part no. | Supplier no. | Supplier | Description | Data | UOM | Unit price, \$ | Lead time | Used on / notes |
| 40-0310 | LCS-5K | Tri-County Metrology | Load cell, S-beam, 5,000 lbf | 3.0 mV/V, +/-0.03% of capacity, 1/2-20 UNF female both ends, 350 ohm, safe overload 150%, 10 ft cable | EA | 238 | 2 wk | Used on UC-5 |
|   | LCS-10K | Tri-County Metrology | Load cell, S-beam, 10,000 lbf | 3.0 mV/V, +/-0.03% of capacity, 3/4-16 UNF female both ends, 7.00 in high, 350 ohm, safe overload 150%, 10 ft shielded cable, flying leads: red EXC+, black EXC-, green SIG+, white SIG-. Output positive in tension | EA | 286 | 2 wk |   |
|   | LCS-20K | Tri-County Metrology | Load cell, S-beam, 20,000 lbf | 3.0 mV/V, +/-0.03% of capacity, 1-1/4-12 UNF female, 9.75 in high, 350 ohm, safe overload 150% | EA | 418 | 3 wk |   |
| 40-0322 | LCP-10K | Tri-County Metrology | Load cell, low profile, 10,000 lbf | 2.0 mV/V, +/-0.05% of capacity, 1-1/4-12 UNF female center, 350 ohm, safe overload 150% | EA | 495 | 4 wk | CM-250 spare tooling |
|   | LCC-10K-MA | Tri-County Metrology | Load cell, canister, 10,000 lbf | Built-in amplifier, 4 to 20 mA, +/-0.10% of capacity, load button top | EA | 410 | 4 wk |   |
|   | STUD-34 | Tri-County Metrology | Stud, 3/4-16 UNF x 2.50, grade 8, with jam nut | Load cell to crosshead or adaptor | EA | 6.5 | Stock |   |
|   | LP-25 | Tri-County Metrology | Linear potentiometer, spring return, 1.000 in | 5 k ohm, +/-0.10% of stroke, 3/8 in dia stem, 6 ft shielded cable: brown REF, black wiper, blue ground | EA | 164 | 1 wk |   |
|   | LP-50 | Tri-County Metrology | Linear potentiometer, spring return, 2.000 in | 5 k ohm, +/-0.15% of stroke, 3/8 in dia stem, 6 ft shielded cable | EA | 189 | 1 wk |   |
|   | LV-05D | Tri-County Metrology | DC LVDT, +/-0.500 in | +/-0.25% of full range, +/-10 VDC output, needs +/-15 VDC supply, 3/4 in dia body | EA | 227 | 3 wk |   |
| 40-0148 | DI-1USB | Tri-County Metrology | Digital indicator, 1.000 in x 0.00005 | Serial/USB output, battery, 3/8 in stem | EA | 142 | Stock | Sold as accessory |
| 41-0410 | LS-RP11 | Wolverine Controls Supply | Limit switch, roller plunger, snap action | 1 NO + 1 NC, direct opening NC. NC 11-12, NO 23-24. Trip repeat 0.002 in, reset travel 0.04 in. M4 mounting | EA | 27.5 | Stock | CM-250 ram |
| 41-0412 | PX12-PNO | Wolverine Controls Supply | Proximity sensor, M12, PNP, normally open | 10 to 30 VDC, 4 mm, M12 connector | EA | 24 | Stock | UC-5 |
| 41-0413 | PX12-NPNC | Wolverine Controls Supply | Proximity sensor, M12, NPN, normally closed | 10 to 30 VDC, 4 mm, M12 connector | EA | 25.5 | Stock | Old stock, 7 left |
| 41-0420 | ES40-2NC | Wolverine Controls Supply | E-stop, 40 mm red mushroom, twist release | 2 NC direct opening (11-12, 21-22), 22 mm, with yellow ring | EA | 29 | Stock |   |
| 41-0423 | PB22-GL24 | Wolverine Controls Supply | Pushbutton, green, illuminated, momentary | 1 NO (13-14), 24 VDC LED lamp (X1 +, X2 -) 15 mA, 22 mm | EA | 19 | Stock |   |
| 41-0424 | PB22-BK | Wolverine Controls Supply | Pushbutton, black, momentary | 1 NO (13-14), 22 mm | EA | 11.5 | Stock |   |
| 41-0430 | CT18-24D | Wolverine Controls Supply | Contactor, 3 pole, 24 VDC coil | 25 A AC-1, 18 A AC-3, poles 1-2, 3-4, 5-6. 1 NO auxiliary 13-14. Coil A1 +, A2 -, 4 W, built-in diode | EA | 46 | Stock | CM-250 |
| 41-0431 | CT18-120A | Wolverine Controls Supply | Contactor, 3 pole, 120 VAC coil | 25 A AC-1, 18 A AC-3. 1 NO auxiliary 13-14 | EA | 41 | Stock |   |
| 41-0440 | DP24-30 | Wolverine Controls Supply | Power supply, DIN rail, 24 VDC 1.25 A | Input 0.7 A at 120 VAC. L, N, PE in; +V, -V out | EA | 34 | Stock |   |
| 41-0441 | DP24-60 | Wolverine Controls Supply | Power supply, DIN rail, 24 VDC 2.5 A | Input 1.3 A at 120 VAC. L, N, PE in; +V, -V out | EA | 47 | Stock | CM-250 |
| 41-0442 | DP24-120 | Wolverine Controls Supply | Power supply, DIN rail, 24 VDC 5.0 A | Input 2.6 A at 120 VAC. L, N, PE in; +V, -V out | EA | 71 | 1 wk |   |
| 41-0450 | IN15-F | Wolverine Controls Supply | Power inlet, C14, with EMC filter and 2-pole lighted switch | 15 A, 125 VAC. Terminals L, N, PE on load side | EA | 31 | Stock | CM-250 |
| 41-0451 | IN10-F | Wolverine Controls Supply | Power inlet, C14, with EMC filter and 2-pole switch | 10 A, 250 VAC | EA | 24 | Stock | UC-5 |
| 41-0453 | CS-515-14 | Wolverine Controls Supply | Cord set, NEMA 5-15P to C13, 8 ft, 14 AWG | 15 A, 125 VAC | EA | 9 | Stock |   |
| 41-0460 | FB-CC2 | Wolverine Controls Supply | Fuse holder, class CC, 2 pole, DIN rail | 30 A, 600 V | EA | 18 | Stock |   |
| 41-0463 | FCC-03T | Wolverine Controls Supply | Fuse, class CC, time delay, 3 A |   | EA | 6.8 | Stock |   |
| 41-0465 | FCC-10T | Wolverine Controls Supply | Fuse, class CC, time delay, 10 A |   | EA | 7.1 | Stock |   |
| 41-0466 | FCC-15T | Wolverine Controls Supply | Fuse, class CC, time delay, 15 A |   | EA | 7.5 | Stock |   |
| 41-0470 | EN-12106 | Wolverine Controls Supply | Enclosure, steel, 12 x 10 x 6, with subpanel | NEMA 12 | EA | 88 | 1 wk | UC-5 |
| 41-0471 | EN-16128 | Wolverine Controls Supply | Enclosure, steel, 16 x 12 x 8, with subpanel | NEMA 12, subpanel 14.2 x 10.2 | EA | 124 | 1 wk | CM-250 |
| 41-0475 | LOT-P | Wolverine Controls Supply | Panel hardware lot | DIN rail, wire duct, 24 feed-through terminals, 4 ground terminals, end stops, jumpers, labels | LOT | 42 | Stock | As CM-250 |
| 41-0476 | LOT-W | Wolverine Controls Supply | Wire and cable lot | 14 and 18 AWG hookup in DS-07 colors, 18 AWG 2-cond power, 20 AWG 12-cond control, 22 AWG 2-pair shielded, cord grips, ferrules | LOT | 46 | Stock | As CM-250 |
| 41-0500 | KTC-2 | Kearsley electronics bench | KTC-2 test console with post arm | See KT-TS-31 | EA | 585 | Stock | Transfer cost |
|   | CJ075-N | Wolverine Controls Supply | Jaw coupling, complete, size 075, nitrile spider | 90 in-lb nominal, bores to 7/8 in / 22 mm | EA | 24 | Stock | Price incl. 2 bored and keyed hubs |
|   | CJ095-N | Wolverine Controls Supply | Jaw coupling, complete, size 095, nitrile spider | 194 in-lb nominal, bores to 1-1/8 in / 28 mm, hub OD 2.11 in, 2.50 in overall | EA | 33 | Stock | Price incl. 2 bored and keyed hubs |
|   | CJ095-U | Wolverine Controls Supply | Jaw coupling, complete, size 095, urethane spider | 291 in-lb nominal, bores to 1-1/8 in / 28 mm, hub OD 2.11 in, 2.50 in overall | EA | 37 | Stock | Price incl. 2 bored and keyed hubs |
|   | CJ095-H | Wolverine Controls Supply | Jaw coupling, complete, size 095, Hytrel spider | 561 in-lb nominal, bores to 1-1/8 in / 28 mm, hub OD 2.11 in, 2.50 in overall | EA | 46 | Stock | Price incl. 2 bored and keyed hubs |
|   | CJ100-N | Wolverine Controls Supply | Jaw coupling, complete, size 100, nitrile spider | 417 in-lb nominal, bores to 1-3/8 in / 35 mm, hub OD 2.54 in, 3.50 in overall | EA | 58 | Stock | Price incl. 2 bored and keyed hubs |
| 20-0190 |   | Shop | Motor bracket, coupling guard and switch bracket set, LF-10M | Estimate, J. Adams 08/10/2026. Design follows motor selection | SET | 185 | 3 wk | Covers open shaft end |
| 60-0021 |   | Flushing Nameplate | Nameplate, LF-10M, with electrical rating | 120 VAC, 12 A, 60 Hz, 1 ph | EA | 9 | 2 wk |   |
| 60-0017 |   | Flushing Nameplate | Decal, electrical hazard |   | EA | 1.5 | Stock |   |
| 90-0012 |   | Office | Operator manual, LF-10M | E. Ward drafting | EA | 14 | - |   |

**Sheet: Motion quote**

| SAGINAW VALLEY MOTION &amp; CONTROL: QUOTATION Q-26-3318 |   |   |   |
|---|---|---|---|
| Date 08/07/2026.  Valid 60 days.  To: Duane Drummond, Kearsley Testing Equipment Co.  FOB Saginaw, net 30. |   |   |   |
| Halvorsen Motion products. Price each, quantity 1 to 4. Add motor suffix to gearhead number when ordering, for example PG80-10-HS075. |   |   |   |
| Model | Description | Price each, \$ | Lead time |
| HS-020 | Servo motor, 200 W, 120/240 VAC | 214 | Stock |
| HS-040 | Servo motor, 400 W, 120/240 VAC | 248 | Stock |
| HS-075 | Servo motor, 750 W, 120/240 VAC | 318 | 1 wk |
| HS-075-B | Servo motor, 750 W, 120/240 VAC, with 24 VDC brake | 396 | 3 wk |
| HS-100 | Servo motor, 1,000 W, 240 VAC | 362 | 2 wk |
| HSD-020 | Servo drive for HS-020 | 288 | Stock |
| HSD-040 | Servo drive for HS-040 | 326 | Stock |
| HSD-075 | Servo drive for HS-075 | 402 | 1 wk |
| HSD-100 | Servo drive for HS-100 | 428 | 2 wk |
| HSC-3M | Motor and encoder cable set, 3 m, HS-020 to HS-100 | 68 | Stock |
| HSC-3M-B | Motor, encoder and brake cable set, 3 m | 84 | 2 wk |
| ST34-085 | Closed-loop stepper, 8.5 N-m | 196 | Stock |
| ST34-120 | Closed-loop stepper, 12 N-m | 238 | Stock |
| STD-80 | Stepper drive, 120 VAC | 264 | Stock |
| STC-3M | Stepper cable set, 3 m | 44 | Stock |
| PG60-05 / -10 | Gearhead, 60 mm, single stage | 212 | 2 wk |
| PG60-15 / -20 / -25 | Gearhead, 60 mm, two stage | 262 | 2 wk |
| PG80-03 / -05 / -10 | Gearhead, 80 mm, single stage | 274 | 3 wk |
| PG80-15 / -20 / -25 / -30 | Gearhead, 80 mm, two stage | 336 | 3 wk |
