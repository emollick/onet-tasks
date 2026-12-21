# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## E-214\_WH-2\_CP-2\_wiring\_revD.pdf

[Open the file](inputs/E-214_WH-2_CP-2_wiring_revD.pdf) · PDF, 49 KB

```
--- page 1 of 3 ---
8
7
6
5
4
3
2
1
SHINGLE CREEK PRECAST, INC.
MINNEAPOLIS, MN  -  PLANT ENGINEERING
CEMENT WEIGH HOPPER WH-2 / CONTROL PANEL CP-2
120 VAC AND 24 VDC DISTRIBUTION, SETPOINT CIRCUITS
DWG NO.
E-214
REV
D
DRAWN
D. MORALES
DATE
06/11/2014
REV D
10/03/2023
SCALE
NONE
SHEET
1 OF 3
120 VAC, 1PH, 60 HZ  -  FROM LIGHTING PANEL LP-B, CKT 14 (20 A)
101
L1
DS-2
30 A, DOOR INTLK
CB1
10 A
1001
N (WHT, FROM LP-B NEUTRAL)
1002
1001
103
FU1
1 A
1011
PL-1
CONTROL POWER ON (WHT, DOOR)
105
FU2
3 A
1021
PS1
24 VDC, 2.5 A
L
N
SEE LINE 121
107
FU3
1 A, 5x20
1031
WI-2 WEIGHT INDICATOR
FAIRMONT 5200
TB1-1 (L1)
TB1-2 (N)
SEE SHT 2
109
FU4
2 A, 5x20
1061
WI-2 K3
SP3 VIBRATOR ENABLE
1062
TB4-7
TB4-8
SV-2
HOPPER VIBRATOR AIR SOL., 120 VAC, 11 W
111
FU7
5 A
1071
RCPT-1
PANEL SERVICE RECEPTACLE
113
FU8
3 A
1081
HTR-1
ANTI-CONDENSATION HEATER, 100 W, W/ T-STAT
24 VDC  (PS1)
2401 (BLU)
2402 (WHT/BLU), TS3-5 THRU -8
121
+24 V FROM PS1 (+)
24 V COMMON FROM PS1 (-), BONDED TO PE AT TS3-8
123
FU5
2 A
2451
LSH-2 LEVEL PROBE, FL-2 FILTER
CONTROLLER, PT-2  (TS3-1)
125
FU6
1 A, 5x20
SPARE.  NO WIRE ON FU6 LOAD TERMINAL. FUSE LINK NOT FITTED.
PS1 LOAD MEASURED 1.1 A, 10/03/2023.
CIRCUITS FED FROM BATCH CONTROLLER PANEL BCP-1
YELLOW WIRE. STAYS LIVE IN CP-2 WITH DS-2 OPEN.
131
BCP-1 120 VAC
CB7
5 A
3071
TS2-1
WI-2 K1
SP1 OVERFILL PERMISSIVE
TB4-1
TB4-2
BCP-1 DO-6
SC-2 RUN
3072
TS2-2
M2
N
CEMENT SCREW SC-2 STARTER COIL
MCC-B BUCKET 4C, 120 VAC, 25 VA SEALED
133
BCP-1 +24 VDC
CB9
2 A
3083
TS2-3
WI-2 K2
SP2 HOPPER EMPTY
TB4-4
TB4-5
3084
TS2-4
BCP-1 DI-3
24 VDC INPUT, 5 mA
ENERGY SOURCES AT CP-2 AND WH-2
SOURCE
FEEDS
ISOLATE AT
LP-B CKT 14, 120 VAC
CP-2 CONTROL POWER, PS1, WI-2, SV-2
DS-2, CP-2 DOOR, LOCKABLE (LINE LUGS STAY LIVE)
BCP-1 CB7, 120 VAC
WIRES 3071 / 3072 IN CP-2 (TS2-1, -2)
CB7 IN BCP-1, BATCH OFFICE (LOCKOUT CLIP)
BCP-1 CB9, 24 VDC
WIRES 3083 / 3084 IN CP-2 (TS2-3, -4)
CB9 IN BCP-1, BATCH OFFICE (LOCKOUT CLIP)
MCC-B BUCKET 4C, 480 VAC
CEMENT SCREW SC-2 MOTOR, 7-1/2 HP
DISCONNECT HANDLE, BUCKET 4C
PLANT AIR, 90 PSI
DISCHARGE GATE CYL. AND VIBRATOR VB-2
BALL VALVE AV-2 AT WH-2, SELF-BLEEDING
NOTES
1.  WIRE COLORS PER MS-12. CP-2 CONTROL WIRE 14 AWG MTW FOR 120 VAC, 18 AWG MTW FOR 24 VDC, U.N.O.
2.  WI-2 RELAYS SHOWN DE-ENERGIZED. EACH IS ENERGIZED WHILE GROSS WEIGHT IS BELOW ITS SETPOINT.
3.  LOSS OF WI-2 POWER OPENS ALL THREE CONTACTS. SC-2 CANNOT RUN WITH K1 OPEN.
4.  BCP-1 INTERNAL WIRING: SEE E-220. MCC-B: SEE E-105.
5.  NUMBERS 101-133 AT LEFT ARE LINE REFERENCES, NOT WIRE NUMBERS.
REVISIONS
REV
DATE
BY
DESCRIPTION
A
06/11/2014
DM
ISSUED FOR CONSTRUCTION
B
03/22/2017
DM
ADDED REMOTE DISPLAY RD-2 (C-205)
C
08/14/2020
DM
BCP-1 REPLACED; TARE INPUT AND 24 VDC EMPTY SIGNAL ADDED
D
10/03/2023
DM
LOAD CELLS AND JB-2 REPLACED; AS-BUILT CHECKED; PS1 LOAD READ

--- page 2 of 3 ---
8
7
6
5
4
3
2
1
SHINGLE CREEK PRECAST, INC.
MINNEAPOLIS, MN  -  PLANT ENGINEERING
CEMENT WEIGH HOPPER WH-2 / CONTROL PANEL CP-2
WI-2 INTERCONNECTION (FAIRMONT 5200)
DWG NO.
E-214
REV
D
DRAWN
D. MORALES
DATE
06/11/2014
REV D
10/03/2023
SCALE
NONE
SHEET
2 OF 3
WEIGHT INDICATOR WI-2  -  REAR TERMINALS, AS INSTALLED
WI-2
FAIRMONT 5200, 120 VAC
S/N 5200-13-04417
TB1
1
L1
2
N
3
GND
TB2
1
+EX
2
+SN
3
SHLD
4
+SIG
5
-SIG
6
-SN
7
-EX
TB3
1
mA +
2
mA -
3
V +
TB4
1
K1 COM
2
K1 NO
3
K1 NC
4
K2 COM
5
K2 NO
6
K2 NC
7
K3 COM
8
K3 NO
9
K3 NC
TB5
1
ZERO
2
TARE
3
PRINT
4
COM
TB6
1
TXD
2
RXD
3
GND
FU3 LOAD SIDE
1031
BLK
TS1-2
1002
WHT
DOOR GROUND STUD
GND
GRN/YEL
DOOR HARNESS H-1, 14 AWG
JB-2
+EXC
RED
+SEN
BLU
SHIELD / DRAIN
+SIG
GRN
-SIG
WHT
-SEN
BRN
-EXC
BLK
SHIELD CUT BACK
AND TAPED AT JB-2
C-201, 60 FT
6/C 20 AWG SHIELDED
LC-1
2,000 LB
4/C + SHIELD
LC-2
2,000 LB
4/C + SHIELD
LC-3
2,000 LB
4/C + SHIELD
S-TYPE TENSION CELLS
JB-2: STRAIGHT SUMMING BOARD, NO TRIM.
CELL SHIELDS COMMONED ON BOARD AND TIED TO
CELL BODIES. DO NOT DISTURB.
BCP-1 AI-2 (250 OHM)
2041
BLK
AI-2 +
2042
CLR
AI-2 -
C-202
1 PR 18 AWG SHLD, 70 FT. SHIELD GROUNDED
AT BCP-1 ONLY, TAPED BACK AT WI-2.
3071
YEL
TS2-1
BCP-1 CB7 (120 VAC)
3072
YEL
TS2-2
MCC-B 4C, M2 COIL
3083
YEL
TS2-3
BCP-1 CB9 (+24 VDC)
3084
YEL
TS2-4
BCP-1 DI-3
1061
RED
FU4
LOAD SIDE, FU4
1062
RED
TS1-6
SV-2 (C-206)
N.C.
N.C.
N.C.
DOOR HARNESS H-1, 14 AWG (K2 WIRES 18 AWG)
2051
BLU
PB-2 ZERO (DOOR), TERM 3
2052
BLU
TS4-3
BCP-1 DO-5 COM (DRY)
NOT USED
2050
WHT/BLU
TS4-4
BCP-1 DO-5 NO (DRY)
2050
PB-2 TERM 4
H-1, 18 AWG
C-204
2061
WHT
RD-2  RX
2062
BLK
RD-2  SG
NOT USED
C-205, 1 PR 20 AWG SHLD, 85 FT
RS-232 TO REMOTE DISPLAY, BATCH OFFICE
SHIELD ON PE BAR IN CP-2 ONLY. NOT LANDED ON WI-2.
NOTES
1.  ALL WIRES SHOWN LAND DIRECTLY ON WI-2. C-201, C-202 AND C-205
     RUN UNBROKEN THROUGH THE CP-2 DOOR LOOP (NO STRIP).
2.  H-1 CROSSES THE HINGE IN TWO BUNDLES: 120 VAC AND LOW VOLTAGE.
3.  5200 EXCITATION IS 10 VDC, 6-WIRE (REMOTE SENSE).
4.  TB2-3 SHLD IS BONDED TO THE 5200 CASE.
5.  WI-2 CASE GROUNDS THROUGH TB1-3. DOOR STUD IS BONDED TO PE BAR.
6.  PB-2 IS A MOMENTARY N.O. CONTACT.

--- page 3 of 3 ---
8
7
6
5
4
3
2
1
SHINGLE CREEK PRECAST, INC.
MINNEAPOLIS, MN  -  PLANT ENGINEERING
CEMENT WEIGH HOPPER WH-2 / CONTROL PANEL CP-2
PANEL LAYOUT, CABLE SCHEDULE, WIRE NUMBER BLOCKS
DWG NO.
E-214
REV
D
DRAWN
D. MORALES
DATE
06/11/2014
REV D
10/03/2023
SCALE
NONE
SHEET
3 OF 3
CP-2 DOOR, FRONT VIEW
NEMA 12, 24 W x 30 H x 10 D, 14 GA PAINTED STEEL. DIMENSIONS IN INCHES.
WI-2 CUTOUT
8.60 W x 4.40 H
5200 BEZEL 9.30 x 5.20 (DASHED)
PB-2 ZERO
PL-1 POWER ON
DS-2
CEMENT WEIGH HOPPER
WH-2  /  CP-2
HINGE SIDE
24.00
12.00 (C/L WI-2)
8.00
6.50
30.00
PB-2 AND PL-1: 30 MM, LEGEND PLATE 1.97 SQ., C/L 4.00 EACH SIDE OF DOOR C/L.
CLEAR DEPTH BEHIND DOOR AT WI-2, DOOR CLOSED, TO BACKPANEL DEVICES: 5.9 IN.
CP-2 BACKPANEL, DOOR OPEN
21 W x 27 H USABLE. DEVICES SHOWN APPROX. TO SCALE.
WIREWAY 1.5 x 3
WIREWAY 1.5 x 3
WIREWAY 1.5 x 3
WIREWAY 1.5 x 3
RAIL 1 - 120 VAC
CB1
FU1 FU2 FU3 FU4 FU7 FU8
TS1  1-12
RAIL 2 - FOREIGN VOLTAGE / RELAYS
TS2  1-8
OPEN RAIL, 7.0 IN
RCPT-1
RAIL 3 - 24 VDC AND SIGNAL
PS1
FU5 FU6
TS3  1-8
TS4  1-8
PE GROUND BAR
CABLE SCHEDULE
CABLE
TYPE
FROM / TO
LENGTH
SHIELD
C-201
6/C 20 AWG, OA SHLD
JB-2 / WI-2
60 FT
WI-2 END ONLY
C-202
1 PR 18 AWG, SHLD
WI-2 / BCP-1 AI-2
70 FT
BCP-1 END ONLY
C-203
8/C 14 AWG, TC
TS2 / BCP-1, MCC-B
70 FT
NONE
C-204
1 PR 18 AWG, SHLD
TS4 / BCP-1 DO-5
70 FT
BCP-1 END ONLY
C-205
1 PR 20 AWG, SHLD
WI-2 / RD-2
85 FT
CP-2 PE BAR ONLY
C-206
3/C 14 AWG, TC
TS1-6, -7, PE / SV-2
45 FT
NONE
C-207
3/C 12 AWG
LP-B CKT 14 / DS-2
110 FT
NONE
20 AWG COPPER = 10.2 OHM / 1000 FT, EACH CONDUCTOR.
WIRE NUMBER BLOCKS
BLOCK
USE
1001-1099
CP-2 120 VAC. 10n1 = LOAD SIDE OF FUSE FUn
1061-1062
VIBRATOR CIRCUIT (FU4), NUMBERS CARRIED OVER FROM PRE-2014 PANEL
2041-2069
INDICATOR SIGNAL WIRING
2401-2409
24 VDC BUS. 2401 = +24 V, 2402 = COMMON
2451-2459
LOAD SIDE OF FU5
2461-2469
LOAD SIDE OF FU6 (NONE USED)
2471-2479
INDICATOR TRANSISTOR OUTPUTS, IN OUTPUT ORDER (NONE USED)
3071-3089
FED FROM BCP-1
TERMINAL STRIPS
STRIP
POINTS
TS1
1 = 1001;  2 THRU 5 = 1002 (N);  6 = 1062;  7 = 1002 (N) TO SV-2;  8-12 SPARE
TS2
1 = 3071;  2 = 3072;  3 = 3083;  4 = 3084;  5-8 SPARE
TS3
1-2 = 2451;  3-4 = SPARE;  5-8 = 2402 (7 OPEN)
TS4
1-2 SPARE;  3 = 2052;  4 = 2050;  5-8 SPARE
PANEL DEVICES
RAIL: 35 MM DIN. TERMINALS: SCREW CLAMP, 22-10 AWG, 7 LB-IN.
TS1 THRU TS4 AND FUSE HOLDERS ACCEPT TWO FERRULED WIRES OF THE SAME GAUGE, OR ONE TWIN FERRULE.
DOOR HARNESS H-1 HAS A 14 IN. HINGE LOOP AND ENTERS THE LEFT VERTICAL WIREWAY.
120 VAC BUNDLE ENTERS AT RAIL 1; LOW-VOLTAGE BUNDLE AND SIGNAL CABLES ENTER AT RAIL 3.
CP-2 IS ON THE BATCH PLANT 2 MEZZANINE, 12 FT FROM WH-2. BCP-1 AND RD-2 ARE IN THE BATCH OFFICE.
```

## HW-620\_Installation\_Guide\_620-INS\_RevD.pdf

[Open the file](inputs/HW-620_Installation_Guide_620-INS_RevD.pdf) · PDF, 100 KB

```
--- page 1 of 10 ---
Halvorsen Weigh Systems   HW-620 Installation and Setup Guide   620-INS Rev. D
1
HW-620
Panel-Mount Weight Indicator / Controller
Installation and Setup Guide
Document 620-INS Rev. D  |  Firmware 3.2x  |  Models HW-620-AC and HW-620-DC
0 lb
GROSS   ZERO   STABLE
ZERO
TARE
NET/GR
UP
DOWN
ENTER
Contents
1
Safety
1
2
Specifications
2
3
Mounting
3
4
Rear connectors and power
4
5
Load cell connection
5
6
Digital inputs and outputs
6
7
Analog output and serial port
7
8
Setup parameters
8
9
Calibration by mV/V entry
9
10
Test menu and error messages
10
1  Safety
Disconnect all power before opening the enclosure or touching the rear connectors. Rear connectors may carry
voltage from more than one source. Installation is for qualified electrical personnel. Do not weld on the scale
structure with the load cells connected.
Do not plug or unplug J3 with the indicator powered.

--- page 2 of 10 ---
Halvorsen Weigh Systems   HW-620 Installation and Setup Guide   620-INS Rev. D
2
2  Specifications
Item
Value
Supply, HW-620-AC
100 to 240 VAC, 50/60 Hz, 12 W max
Supply, HW-620-DC
12 to 28 VDC, 12 W max
External fuse, AC model
500 mA time-delay (T), 5 x 20 mm, 250 V, in the line conductor. The unit has no
user-replaceable fuse.
Excitation
5.0 VDC ± 0.1 V at the sense point, 6-wire or 4-wire
Load cell drive
Minimum bridge load 44 Ω (eight 350 Ω cells)
Signal range
-0.5 to 4.0 mV/V
Minimum sensitivity
0.5 µV per display division
Display resolution
100 to 10,000 divisions
Measurement rate
50 per second
Digital inputs DI1 to DI3
Contact closure to DCOM. Internal 5 VDC pull-up, 4 mA. Do not apply external voltage.
Digital outputs DO1 to DO4
Open collector, NPN (sinking) to DCOM. 30 VDC max, 100 mA max each. Not short-circuit
protected.
Analog output
4-20 mA active (sourced by the indicator), 16 bit, 600 Ω max loop; or 0-10 VDC, 2 kΩ min.
Isolated.
Serial port
RS-232 or RS-485. 1200 to 38400 baud
Operating temperature
14 to 122 °F
Front panel rating
Type 4X / IP65 when mounted with supplied gasket
Depth behind panel
4.10 in, plus 1.25 in for plugs and wire bend
Weight
2.2 lb
Isolation
DCOM (both J2-4 and J2-9, internally joined) is isolated from the load cell circuit, the analog output, the serial port
and the chassis. It may be connected to a grounded 24 VDC common.
Wire and torque
Connector
Wire range
Strip length
Torque
J1 (power)
24 to 12 AWG
0.28 in
5.0 lb-in
J2, J3, J4, J5 (signal)
28 to 16 AWG
0.25 in
2.2 lb-in
Mounting clamps (4)
6 lb-in, evenly
Chassis ground stud, #8-32
Ring terminal
16 lb-in
All rear connectors are pluggable screw-cage types. Use ferrules on stranded wire. The plugs are keyed and cannot
be interchanged.

--- page 3 of 10 ---
Halvorsen Weigh Systems   HW-620 Installation and Setup Guide   620-INS Rev. D
3
3  Mounting
Cut the panel 5.43 in wide x 2.68 in high (+0.04 / -0.00). The bezel is 5.90 x 3.15 in. Slide the indicator with its gasket
in from the front, fit the four side clamps from behind and tighten them evenly. Panel thickness 0.06 to 0.25 in.
AP-620-52 adapter plate
Covers the 8.60 x 4.40 in cutout left by the Fairmont 5200 and carries a finished HW-620 cutout. 0.105 in stainless
steel, full-face neoprene gasket supplied.
HW-620 cutout
5.43 x 2.68
5200 cutout 8.60 x 4.40 (dashed, in door)
9.25 hole centers
10.00
5.00
5.75
Figure 1. AP-620-52 adapter plate, front view, inches. Four holes 0.201 in for #10-32. All features are centered on the plate.
1.  Remove the old indicator. Hold the plate against the panel centered on the old cutout, level it, and mark the four
holes through the plate.
2.  Drill 0.201 in (#7) holes in the panel. Deburr. Coat bare steel.
3.  Fit the gasket and plate from the front with the four #10-32 screws, lock washers and nuts supplied. Torque 20
lb-in in a cross pattern.
4.  Mount the HW-620 in the plate as above.
Connect the chassis ground stud on the rear of the case to the panel or door ground with 14 AWG or larger. The
stud and J1-1 are joined inside the unit; when J1-1 is wired to a bonded ground, the stud connection is optional.

--- page 4 of 10 ---
Halvorsen Weigh Systems   HW-620 Installation and Setup Guide   620-INS Rev. D
4
4  Rear connectors and power
REAR VIEW
J1  POWER (AC model)
1
PE
2
N
3
L
J3  LOAD CELL
1
+EXC
2
+SEN
3
+SIG
4
SHLD
5
-SIG
6
-SEN
7
-EXC
J2  DIGITAL I/O
1
DI1
2
DI2
3
DI3
4
DCOM
5
DO1
6
DO2
7
DO3
8
DO4
9
DCOM
J4  ANALOG OUT
1
+mA
2
COM
3
+V
4
COM
J5  SERIAL
1
TX232
2
RX232
3
SG
4
485A
5
485B
SW1
SETUP
RUN
JP1
JP2
SENSE JUMPERS
CHASSIS GND
Figure 2. Rear view. Pin 1 of each connector is at the left.
Connector
Pin
Signal
Pin
Signal
Pin
Signal
J1 power, AC
1
PE
2
N
3
L
J2 digital I/O
1
DI1
2
DI2
3
DI3
4
DCOM
5
DO1
6
DO2
7
DO3
8
DO4
9
DCOM
J3 load cell
1
+EXC
2
+SEN
3
+SIG
4
SHLD
5
-SIG
6
-SEN
7
-EXC
J4 analog out
1
+mA
2
COM
3
+V
4
COM
J5 serial
1
TX232 (out)
2
RX232 (in)
3
SG
4
485A
5
485B
Power
Wire J1 from a fused control circuit. Keep line wiring at least 2 in from J3, J4 and J5 wiring, and cross at right angles.
Draw is under 0.15 A at 120 VAC.
SW1 setup switch
SETUP opens the setup, calibration and test menus. RUN locks them. Leave SW1 in RUN for service. In SETUP the
digital outputs are held OFF, except when driven from the TEST menu.

--- page 5 of 10 ---
Halvorsen Weigh Systems   HW-620 Installation and Setup Guide   620-INS Rev. D
5
5  Load cell connection
6-wire. Run +SEN and -SEN to the junction box. Remove both sense jumpers, JP1 and JP2. Store each on one pin.
4-wire. Leave JP1 and JP2 fitted. They join +SEN to +EXC and -SEN to -EXC inside the unit. The unit ships with
both fitted.
Land the cable shield on J3-4 (SHLD). It is bonded to the chassis inside the unit. Do not ground the shield anywhere
else.
JUNCTION BOX
HW-620  J3
+EXC
1   +EXC
+SEN
2   +SEN
+SIG
3   +SIG
4   SHLD
shield, open at this end
-SIG
5   -SIG
-SEN
6   -SEN
-EXC
7   -EXC
Figure 3. 6-wire connection, JP1 and JP2 removed.
Resistance check
Make this check with the J3 plug wired and pulled from the unit. Cells in parallel read as their parallel value. Add the
loop resistance of the cable for the excitation and signal pairs.
Between
Expect
+EXC and -EXC
Cell input resistances in parallel, plus cable loop
+SIG and -SIG
Cell output resistances in parallel, plus cable loop
+EXC and +SEN; -EXC and -SEN
Cable loop only
+SIG to +EXC, and +SIG to -EXC
Equal within 2 Ω after cable
Any conductor to shield
Open. Over 20 MΩ on a digital multimeter. Do not use a megohmmeter with the
indicator or junction board connected.
Signal at the indicator
With remote sense the indicator holds 5.0 V at the junction box. The signal in millivolts is the load on the cells divided
by their total capacity, times the average rated output in mV/V, times 5.0. Load on the cells includes the empty weight
of the hopper. The TEST menu shows the same signal in mV/V, with excitation divided out.

--- page 6 of 10 ---
Halvorsen Weigh Systems   HW-620 Installation and Setup Guide   620-INS Rev. D
6
6  Digital inputs and outputs
Inputs
An input is active while its terminal is connected to DCOM (J2-4 or J2-9) through a dry contact. Functions are
assigned in setup (DI1.FN to DI3.FN).
Outputs
Each output is a transistor that connects its terminal to DCOM when ON. It cannot switch AC, and it does not supply
voltage. To switch other circuits, use an interposing relay with a 24 VDC coil and built-in suppression. Wire the relay
coil between +24 VDC and the output, and join the 24 VDC supply common to DCOM.
HW-620  J2
+24 VDC, fused
CR
+ (A1)
- (A2)
5   DO1
ON =
conducting
24 VDC common
9   DCOM
Relay contact: COM, NO and NC
go to the switched circuit
Figure 4. Sinking output with interposing relay. DO1 shown; DO2, DO3 and DO4 are the same.
Output modes
DOx.MD
Output is ON when
Action near the setpoint
OFF
never
ABOVE
weight is at or above DOx.SP
Turns ON at SP. Turns OFF at SP minus HY.
BELOW
weight is under DOx.SP
Turns OFF at SP. Turns back ON at SP minus HY.
FAULT
no fault is present
Turns OFF on any error in section 10.
All outputs are OFF with power removed, during start-up (about 4 s), in SETUP, and while a weight error (Err 1 to
Err 4) is shown, whatever mode is set.

--- page 7 of 10 ---
Halvorsen Weigh Systems   HW-620 Installation and Setup Guide   620-INS Rev. D
7
7  Analog output and serial port
Analog output
For 4-20 mA wire the receiver between J4-1 (+mA) and J4-2 (COM). The indicator supplies the loop. Do not connect
it to a transmitter input that supplies its own 24 V. Ground the cable shield at one end only.
AO.LO is the weight that gives 4 mA and AO.HI is the weight that gives 20 mA. AO.HI may be set higher than CAP.
The output is linear between them:
mA = 4 + 16 x (weight - AO.LO) / (AO.HI - AO.LO)
Serial port
RS-232: J5-1 (TX232) goes to the RX of the other device and J5-3 (SG) to its signal ground. J5-2 is needed only
when the other device sends commands. Maximum cable 100 ft at 9600 baud.
In continuous mode (SER.MD = CONT) the indicator sends one string for each display update, about 5 per second.
Choose the format with SER.FM:
SER.FM
String
Length
A
<STX> <pol> <wwwwww> <u> <m> <s> <CR> <LF>
13
B
<pol> <wwwwwww> <sp> <uu> <sp> <mm> <CR> <LF>
16
C
<STX> <pol> <wwwwww> <sp> <uu> <sp> <m> <CR>
14
D
<STX> <swa> <swb> <swc> <wwwwww> <tttttt> <CR>
17
Code
Meaning
STX, CR, LF, sp
02h, 0Dh, 0Ah, 20h
pol
Polarity: space if positive, "-" if negative
w
Displayed weight, right-justified, leading zeros sent as spaces
u / uu
Units: one character (L, K) or two (LB, KG)
m / mm
Mode: one character (G gross, N net) or two (GR, NT)
s
Status: space valid, M motion, O out of range
swa, swb, swc
Status words, bit-coded
t
Tare weight

--- page 8 of 10 ---
Halvorsen Weigh Systems   HW-620 Installation and Setup Guide   620-INS Rev. D
8
8  Setup parameters
Set SW1 to SETUP. UP and DOWN move through the list. ENTER opens a value, UP and DOWN change it, ENTER
stores it. ZERO goes back one level. Set the parameters in the order listed: changing CAP, DIV or UNIT clears the
setpoints and the calibration.
Parameter
Meaning
Choices
Factory
UNIT
Display units
lb, kg
lb
CAP
Scale capacity, display units
100 to 99,999
10000
DIV
Display division
0.5, 1, 2, 5, 10
2
FILT
Averaging time, seconds
OFF, 0.25, 0.5, 1.0, 2.0
0.5
MOT.W
Motion window, divisions
1, 3, 5, 10, OFF
3
AZT
Automatic zero tracking, divisions
OFF, 0.5, 1, 3
OFF
Z.RNG
Zero key range, % of CAP
2, 10, 20, 100
2
Z.PWR
Zero at power-up
OFF, ON
ON
ERR.HI
Over-range display, % of CAP
102, 105, 110
105
DI1.FN
Input 1 function
OFF, ZERO, TARE, CLR.T, PRINT, NET/GR
OFF
DI2.FN
Input 2 function
same
OFF
DI3.FN
Input 3 function
same
OFF
DO1.MD
Output 1 mode (section 6)
OFF, ABOVE, BELOW, FAULT
OFF
DO1.SR
Output 1 weight source
GROSS, NET
NET
DO1.SP
Output 1 setpoint
0 to CAP
0
DO1.HY
Output 1 hysteresis
0 to 999
0
DO2.MD to DO2.HY
Output 2, same four items
as DO1
as DO1
DO3.MD to DO3.HY
Output 3, same four items
as DO1
as DO1
DO4.MD to DO4.HY
Output 4, same four items
as DO1
as DO1
AO.MD
Analog output type
OFF, 4-20, 0-10V
OFF
AO.SR
Analog weight source
GROSS, NET, DISP
DISP
AO.LO
Weight at 4 mA or 0 V
-99,999 to 99,999
0
AO.HI
Weight at 20 mA or 10 V
-99,999 to 99,999
10000
AO.FL
Output on weight error
LOW (3.5 mA), HIGH (21.5 mA), HOLD
HOLD
SER.IF
Serial hardware
232, 485
232
SER.BD
Baud rate
1200, 2400, 4800, 9600, 19200, 38400
9600
SER.DB
Data bits and parity
8N, 7E, 7O, 8E
8N
SER.SB
Stop bits
1, 2
1
SER.MD
Send mode
OFF, CONT, PRINT, POLL
OFF
SER.FM
String format (section 7)
A, B, C, D
A
SER.SR
Weight sent
GROSS, NET, DISP
DISP
The keypad ZERO and TARE keys stay active in RUN. CLR.T (clear tare) on an input returns the display to gross.
When an input is set to TARE, a closure takes a tare. A closure with less than 5 divisions gross on the scale clears it.

--- page 9 of 10 ---
Halvorsen Weigh Systems   HW-620 Installation and Setup Guide   620-INS Rev. D
9
9  Calibration by mV/V entry
Use this method to set the indicator from the load cell certificates when the scale will be calibrated with test weights
afterward. On a hopper scale with free-hanging cells the result is typically within 0.5% of the applied load.
Parameter
Enter
C.MODE
MVV (entry of cell data) or WGT (test weights)
C.CELL
Total load cell capacity: the sum of the rated capacities of all cells, in display units
C.SENS
Average rated output of the cells, mV/V, four decimals
C.DEAD
ENTER captures the present signal as zero. Hopper empty, no motion.
1.  Finish all of section 8 first.
2.  Warm up for 15 minutes with the cells connected.
3.  Set C.MODE to MVV. Enter C.CELL and C.SENS.
4.  With the hopper empty and still, open C.DEAD and press ENTER. The display shows CAPT, then DONE.
5.  Set SW1 to RUN. The display reads 0.
6.  Place a known weight and confirm the reading.
Where the summing board has trim adjustments in circuit, the average output at the board is lower than the
certificate values. With an untrimmed board use the certificate average directly.
C.DEAD stores the empty signal in mV/V. Write this value down. If it is later found to have moved with the hopper
empty, look for build-up, binding or a damaged cell before re-zeroing.
Example
Four 5,000 lb cells with certificate outputs 1.9984, 2.0011, 2.0020 and 1.9997 mV/V: C.CELL = 20000, C.SENS =
2.0003. With 3,200 lb of empty vessel the signal is 3,200 / 20,000 x 2.0003 = 0.3200 mV/V, or 1.600 mV.

--- page 10 of 10 ---
Halvorsen Weigh Systems   HW-620 Installation and Setup Guide   620-INS Rev. D
10
10  Test menu and error messages
SW1 in SETUP, choose TEST.
Item
Function
T.SIG
Shows the live signal in mV/V, four decimals
T.EXC
Shows the sensed excitation in volts
T.DI
Shows the state of DI1 to DI3, 0 open, 1 closed
T.DO
UP and DOWN choose an output; ENTER turns it ON and OFF. All outputs return to OFF on exit.
T.AO
Drives the analog output to 0, 25, 50, 75 or 100% of 4-20 mA
T.SIM
Type a gross weight. The display, analog output, serial string and setpoint outputs all respond as if it were on the
scale. ZERO ends the simulation.
T.SER
Sends the test string "888888" once per second in the selected format
Message
Cause
Err 1
Signal over 4.0 mV/V, or a signal wire open
Err 2
Signal under -0.5 mV/V. Check for reversed signal pair
Err 3
Excitation or sense fault. Sensed voltage outside 4.5 to 5.5 V. Check JP1, JP2 and sense wiring
Err 4
Weight over ERR.HI
Err 7
Parameter memory fault. Reload setup
- - -
Zero request refused: motion present or outside Z.RNG
CAL
Not calibrated since CAP, DIV or UNIT was changed
On Err 1 to Err 4 all digital outputs turn OFF and the analog output goes to the AO.FL condition.
Start-up sequence
At power-on the display shows 888888, then the firmware version, then the weight. A unit that has not been
calibrated shows CAL.
Returning a unit to factory setup: hold ZERO and ENTER for 5 s with SW1 in SETUP. All settings and the calibration
are lost.
Halvorsen Weigh Systems, Eau Claire, Wisconsin.
© 2024. Specifications may change without notice.
```

## MF-31\_Installation\_Procedure\_form.docx

[Open the file](inputs/MF-31_Installation_Procedure_form.docx) · Word document, 39 KB

**SHINGLE CREEK PRECAST, INC. INSTALLATION PROCEDURE**

| Procedure no. |     | Rev      |     | Work order |     |
|---------------|-----|----------|-----|------------|-----|
| Equipment     |     | Panel    |     | Location   |     |
| Written by    |     | Date     |     | Work date  |     |
| Installers    |     | Drawings |     |            |     |

#### 1 Scope

*What is removed, what is installed, what does not change.*

#### 2 References

| **Document** | **Rev / date** | **Used for** |
|--------------|----------------|--------------|
|              |                |              |
|              |                |              |
|              |                |              |

#### 3 Parts, materials and tools

| **Item** | **Part no. or ID** | **Qty** | **Used for** |
|----------|--------------------|---------|--------------|
|          |                    |         |              |
|          |                    |         |              |
|          |                    |         |              |
|          |                    |         |              |

#### 4 Energy isolation

*One row per source. MS-12 section 2.*

| **Source** | **Feeds** | **Isolate at** | **Check zero energy at** | **Expect** | **Reading** | **Lock no.** | **Initials** |
|------------|-----------|----------------|--------------------------|------------|-------------|--------------|--------------|
|            |           |                |                          |            |             |              |              |
|            |           |                |                          |            |             |              |              |
|            |           |                |                          |            |             |              |              |
|            |           |                |                          |            |             |              |              |

#### 5 As-found readings and removal

| **Step** | **Action** | **Expect / record** | **Reading** | **Initials** |
|----------|------------|---------------------|-------------|--------------|
|          |            |                     |             |              |
|          |            |                     |             |              |
|          |            |                     |             |              |
|          |            |                     |             |              |

#### 6 Mechanical installation

| **Step** | **Action** | **Dimension / torque** | **Initials** |
|----------|------------|------------------------|--------------|
|          |            |                        |              |
|          |            |                        |              |
|          |            |                        |              |
|          |            |                        |              |

#### 7 Termination schedule

*One row per conductor, shields and jumpers included. "Fixed end" is the end that does not move; for a new wire give the starting terminal.*

| **Row** | **Wire no.** | **Color, AWG** | **Cable / harness** | **Fixed end** | **Old terminal** | **New terminal** | **Notes** | **Landed** | **Checked** |
|---------|--------------|----------------|---------------------|---------------|------------------|------------------|-----------|------------|-------------|
|         |              |                |                     |               |                  |                  |           |            |             |
|         |              |                |                     |               |                  |                  |           |            |             |
|         |              |                |                     |               |                  |                  |           |            |             |
|         |              |                |                     |               |                  |                  |           |            |             |
|         |              |                |                     |               |                  |                  |           |            |             |
|         |              |                |                     |               |                  |                  |           |            |             |

#### 8 Device settings

*In order of entry. Switches and jumpers first.*

| **No.** | **Parameter** | **Enter** | **Source of value** | **Entered** | **Checked** |
|---------|---------------|-----------|---------------------|-------------|-------------|
|         |               |           |                     |             |             |
|         |               |           |                     |             |             |
|         |               |           |                     |             |             |
|         |               |           |                     |             |             |
|         |               |           |                     |             |             |
|         |               |           |                     |             |             |

#### 9 Checkout

*MS-12 section 8. Say what is powered and what stays locked at each stage.*

##### 9A Power off

| **Step** | **Check, and where** | **Expect** | **Tolerance** | **Reading** | **Initials** |
|----------|----------------------|------------|---------------|-------------|--------------|
|          |                      |            |               |             |              |
|          |                      |            |               |             |              |
|          |                      |            |               |             |              |

##### 9B First power and signal

| **Step** | **Check, and where** | **Expect** | **Tolerance** | **Reading** | **Initials** |
|----------|----------------------|------------|---------------|-------------|--------------|
|          |                      |            |               |             |              |
|          |                      |            |               |             |              |
|          |                      |            |               |             |              |

##### 9C Function

| **Step** | **Check, and where** | **Expect** | **Tolerance** | **Reading** | **Initials** |
|----------|----------------------|------------|---------------|-------------|--------------|
|          |                      |            |               |             |              |
|          |                      |            |               |             |              |
|          |                      |            |               |             |              |

#### 10 Return to service and back-out

| **Step** | **Action** | **Initials** |
|----------|------------|--------------|
|          |            |              |
|          |            |              |
|          |            |              |
|          |            |              |

#### 11 Sign-off

|                                  | **Name** | **Signature** | **Date / time** |
|----------------------------------|----------|---------------|-----------------|
| Written by                       |          |               |                 |
| EHS review                       |          |               |                 |
| Approved, Maintenance Manager    |          |               |                 |
| HOLD A, Controls Engineer        |          |               |                 |
| HOLD B, Controls Engineer        |          |               |                 |
| Installer                        |          |               |                 |
| Installer                        |          |               |                 |
| Accepted, Batch Plant Supervisor |          |               |                 |

## MS-12\_Control\_Panel\_Wiring\_Rev4.docx

[Open the file](inputs/MS-12_Control_Panel_Wiring_Rev4.docx) · Word document, 39 KB

**SHINGLE CREEK PRECAST, INC.**

**MS-12 Control Panel Wiring and Device Installation**

| Revision | 4                                    | Effective     | 04/15/2024      |
|----------|--------------------------------------|---------------|-----------------|
| Owner    | Layla Lockhart, Maintenance Planning | Safety review | Jessica Le, EHS |

#### 1 Scope

1.1 Applies to every device added to or replaced in a plant control panel. The written procedure goes on form MF-31.

#### 2 Energy isolation

2.1 The procedure lists every energy source in the panel and at the machine, its isolation point, and where the zero-energy check is made with the expected reading. Include circuits fed from other panels and air.

2.2 Each person on the job hangs a personal lock on every isolation point in the list.

2.3 Check for voltage live-dead-live: prove the meter on a known live source, check the circuit phase to neutral and phase to ground, prove the meter again.

2.4 If some sources must be turned back on for testing, the procedure says which ones, at what step, and which ones stay locked.

2.5 When test weights are handled at a weigh hopper, the feeder and the discharge gate air stay locked out.

#### 3 Conductors

| **Use**                                                          | **Color**              | **Minimum size**                    |
|------------------------------------------------------------------|------------------------|-------------------------------------|
| 120 VAC control, unswitched                                      | Black                  | 14 AWG                              |
| 120 VAC control, switched                                        | Red                    | 14 AWG                              |
| 120 VAC neutral                                                  | White                  | 14 AWG                              |
| 24 VDC positive and 24 VDC switched                              | Blue                   | 18 AWG                              |
| 24 VDC common                                                    | White with blue stripe | 18 AWG                              |
| Circuits that stay live with the panel disconnect open, AC or DC | Yellow                 | 14 AWG at 120 VAC, 18 AWG at 24 VDC |
| Protective earth                                                 | Green/yellow           | 14 AWG                              |

#### 4 Wire numbers and markers

4.1 Every conductor carries a heat-shrink label at both ends. A wire keeps its number when it moves to a new terminal. A jumper carries the number of the wire that feeds it.

4.2 New wires take the next unused number from the block on the panel drawing, lowest first.

4.3 Relays, fuses and terminals carry the tag shown on the drawing or in the procedure. A spare relay is marked SPARE under its tag.

#### 5 Terminations

5.1 Ferrule all stranded wire. One wire per terminal unless the maker rates it for two. Where two are needed, use a twin ferrule.

5.2 Torque to the maker's value with a torque screwdriver. Tug-test each wire.

5.3 A wire moved off a removed device stays full length until the change is accepted. Coil the slack in the wireway.

5.4 Leave a 3 in service loop at plug-in connectors. Wires that cross a hinge go through the existing loop and spiral wrap.

#### 6 Shields and separation

6.1 Ground a signal cable shield at one end only. A shield that is not landed is cut back, folded and taped.

6.2 Keep 120 VAC wiring 2 in from signal and 24 VDC wiring. Cross at right angles. Relays are the one place where both may meet.

#### 7 Panel metalwork

7.1 Cover the backpanel and wireways before drilling. Use a magnetic tray and vacuum. No compressed air.

7.2 Deburr. Coat bare steel with cold-galvanizing spray, then touch-up paint. Openings keep the enclosure rating.

#### 8 Checks

8.1 Order of checks: resistance and continuity with power off; supply voltages with the new device unplugged; device power-up; settings; function of each input and output through to the receiving device.

8.2 Each check has a stated expected value and tolerance. Unless the maker gives one: ± 5% on resistance over 10 ohms, ± 0.3 ohm below that; ± 10% on 120 VAC; ± 5% on 24 VDC; ± 0.02 mA on current loops.

8.3 HOLD A: the controls engineer reviews the power-off checks and signs before first power. HOLD B: the controls engineer reviews all results and signs before the machine is released.

8.4 Check each interlock both ways: it permits when it should and it stops when it should, including on loss of power to the device.

#### 9 Back-out and records

9.1 The procedure tells the crew how to restore the old device if the new one cannot be accepted. Tag removed parts with the work order number and keep them 90 days.

9.2 Mark up one print of the panel drawing in red as the work is done and return it to Engineering with the procedure.

## RR-26-0093\_kit\_list.pdf

[Open the file](inputs/RR-26-0093_kit_list.pdf) · PDF, 42 KB

```
Form MF-12 Rev 3
Page 1
SHINGLE CREEK PRECAST, INC.
RECEIVING REPORT AND JOB KIT LIST
Receiving report
RR-26-0093
Purchase order
48217
Job
WO 26-0387, WH-2 indicator changeout
Date received
02/04/2026
Location
Maintenance cage, shelf C-4, tote marked WH-2
Received by
Aisha Armstrong
A. Received on this PO
Item
Part no.
Description
Ord
Rec
1
HW-620-AC
Weight indicator, panel mount, 120 VAC. S/N HW6-25-11832. With gasket, 4
side clamps, plugs J1 to J5
1
1
2
AP-620-52
Adapter plate, stainless, for Fairmont 5200 cutout. With gasket and four #10-32
x 3/4 screws, lock washers, nuts
1
1
3
RSL-24
Slim relay with socket, 24 VDC coil, 6 A contact
3
3
4
RSL-24-G
Slim relay with socket, 24 VDC coil, gold contact
1
1
5
RSL-CB3
Jumper comb, 3 pole, red
1
1
6
RSL-PP
Partition plate
2
2
7
RSL-ES
DIN rail end stop
2
2
8
F5T500
Fuse, 5 x 20 mm, 500 mA time-delay, 250 V
5
5
9
F5T1A
Fuse, 5 x 20 mm, 1 A time-delay, 250 V
5
5
B. From stock, pulled into the tote
Item
Description
Qty
10
MTW wire, 18 AWG, blue
50 ft
11
MTW wire, 18 AWG, white with blue stripe
50 ft
12
Ferrules, 14, 18 and 20 AWG, insulated
1 kit
13
Heat-shrink wire labels, printer cartridge, 1/4 in and 3/8 in
1 each
14
Device markers, blank, for relays and fuse holders
1 card
15
Cold-galvanizing spray and gray touch-up paint
1 each
16
Spiral wrap 1/2 in, cable ties, electrical tape
1 lot
C. Test equipment and tools reserved for 02/21/2026
ID
Description
Cal due
DMM-07
Digital multimeter, 4-1/2 digit, 0.01 mV and 0.01 mA resolution
06/30/2026
TD-03
Torque screwdriver, 2 to 20 lb-in
09/15/2026
TD-05
Torque screwdriver, 15 to 80 lb-in
09/15/2026
TW-50
Test weights, 50 lb, class F, set of ten (500 lb)
08/31/2026
DR-02
Drill, #7 bit, step-bit deburr, HEPA vacuum, magnetic chip tray
Count complete, no damage, no back orders. A.A. 02/04/2026
```

## RSL\_relay\_data\_sheet.pdf

[Open the file](inputs/RSL_relay_data_sheet.pdf) · PDF, 60 KB

```
Norvane Controls   RSL-DS-03   06/2024
Page 1
RSL Series Slim Interface Relays
Norvane Controls  |  Data sheet RSL-DS-03  |  One changeover contact, relay and socket supplied assembled
11
COM
14
NO
12
NC
MARKER
A1
+
A2
-
6.2 mm wide
11
12  (NC)
14  (NO)
A1 +
A2 -
COIL
LED and suppression diode inside
Shown with coil off.
Terminal side view at left.
Coil polarity must be observed.
Socket layout and internal circuit
RSL-24
RSL-24-G
Coil voltage
24 VDC (19.2 to 30)
24 VDC (19.2 to 30)
Coil current at 24 VDC
7 mA
7 mA
Contact material
AgSnO2
AgSnO2 with gold flash, 5 µm
Maximum contact rating
6 A, 250 VAC resistive; 3 A, 250 VAC, AC-15
(coils)
50 mA, 36 VDC. Higher loads destroy the
gold layer
Minimum contact load
12 V, 10 mA
5 V, 1 mA
Typical use
Contactor coils, solenoids, lamps
PLC inputs and other low-level signals
Coil to contact insulation
4 kV, reinforced
4 kV, reinforced
Body color
Grey
Grey with yellow stripe
Mounting and wiring
1.  Snaps on 35 mm DIN rail. Hook the top edge, press the bottom. Fit an end stop (RSL-ES) at each end of a group.
2.  Each screw terminal takes one wire, 26 to 14 AWG, ferruled. Strip 0.31 in. Torque 3.5 lb-in. A1 also has a slot for
the jumper comb.
3.  RSL-CB3 comb joins A1 on three neighboring relays. Feed one A1 terminal. Comb rating 6 A.
4.  Fit a partition plate (RSL-PP) between neighboring relays whose contacts switch different voltages or different
sources. Plates are 0.5 mm thick; the comb passes over them.
5.  The green LED lights when the coil is energized.
```

## WH-2\_5200\_setup\_and\_BCP-1\_points.xlsx

[Open the file](inputs/WH-2_5200_setup_and_BCP-1_points.xlsx) · Excel workbook, 9 KB

**Sheet: 5200 setup**

| WI-2 Fairmont 5200 setup, as read from the front panel |   |   |   |
|---|---|---|---|
| Read 02/05/2026, V. Cox. Sealed setup menu, all pages. |   |   |   |
| General |   |   |   |
| Code | Item | Value | Remarks |
| F1.1 | Units | lb |   |
| F1.2 | Capacity | 3000 |   |
| F1.3 | Graduation | 1 |   |
| F1.4 | Averaging | 1.0 s |   |
| F1.5 | Motion band | 3 grad |   |
| F1.6 | Auto zero tracking | 0.5 grad |   |
| F1.7 | Zero range | 2% | of capacity |
| F1.8 | Zero on power-up | OFF | Cement left in hopper must still show after a power loss |
| F1.9 | Overload display | 105% | of capacity |
| Setpoint relays |   |   |   |
| Code | Item | Value | Remarks |
| F2.1 | SP1 value | 2900 | K1, overfill permissive to SC-2 |
| F2.2 | SP1 deadband | 20 | K1 opens at 2,900 rising, recloses at 2,880 falling |
| F2.3 | SP1 action | ENERGIZE BELOW |   |
| F2.4 | SP2 value | 15 | K2, hopper empty to BCP-1 |
| F2.5 | SP2 deadband | 5 | K2 opens at 15 rising, recloses at 10 falling |
| F2.6 | SP2 action | ENERGIZE BELOW |   |
| F2.7 | SP3 value | 400 | K3, vibrator enable |
| F2.8 | SP3 deadband | 20 | K3 opens at 400 rising, recloses at 380 falling |
| F2.9 | SP3 action | ENERGIZE BELOW |   |
| F2.10 | Setpoint basis | GROSS | all three |
| Analog output |   |   |   |
| Code | Item | Value | Remarks |
| F3.1 | Type | 4-20 mA | 5200 powers the loop |
| F3.2 | Basis | GROSS |   |
| F3.3 | Low | 0 | lb at 4 mA |
| F3.4 | High | 4000 | lb at 20 mA |
| F3.5 | On error | LOW |   |
| Remote inputs |   |   |   |
| Code | Item | Value | Remarks |
| F4.1 | Input 1 | ZERO | PB-2 |
| F4.2 | Input 2 | TARE | BCP-1 DO-5. Takes tare; clears tare when gross is under 5 grad |
| F4.3 | Input 3 | OFF |   |
| Serial port |   |   |   |
| Code | Item | Value | Remarks |
| F5.1 | Baud | 2400 | RD-2 is fixed at this rate |
| F5.2 | Data / parity / stop | 7 / even / 1 |   |
| F5.3 | Output | Continuous | Displayed weight, gross or net |
| F5.4 | String | Type 2 | STX, polarity, 6 weight digits (leading blanks), space, LB, space, G or N, CR |

**Sheet: Last cal**

| WH-2 last calibration |   |   |   |   |
|---|---|---|---|---|
| 09/16/2025, Nokomis Scale Service, report 25-1187. 5200 excitation read at 10.00 VDC. |   |   |   |   |
| Readings |   |   |   |   |
| Applied, lb | As found, lb | As left, lb | Signal at TB2-4 / TB2-5, mV | Output to BCP-1, mA |
| 0 | 1 | 0 | 4.31 | 4 |
| 500 | 501 | 500 | 6.82 | 6 |
| 1000 | 1001 | 1000 | 9.31 | 8.01 |
| 1500 | 1502 | 1500 | 11.8 | 10 |
| 2000 | 2002 | 2000 | 14.31 | 11.99 |
| 2500 | 2502 | 2500 | 16.82 | 14 |
| 3000 | 3003 | 3000 | 19.31 | 16 |
| Notes |   |   |   |   |
| Item | Detail |   |   |   |
| Empty hopper weight on cells | 862 lb |   |   |   |
| Method | 500 lb of 50 lb weights on the hopper weight ring, then substitution with cement |   |   |   |
| Weight ring | Ten 50 lb weights maximum, five each side. Load alternate sides. |   |   |   |
| Division | 1 lb. Not used for sale by weight. |   |   |   |

**Sheet: BCP-1 points**

| BCP-1 batch controller, points shared with CP-2 and WH-2 |   |   |   |   |   |
|---|---|---|---|---|---|
| From BCP-1 program print, 08/14/2020. No change since. |   |   |   |   |   |
| Point | Tag | Description | Signal | Scaling / state | Remarks |
| AI-1 | WT-1 | Aggregate weigh belt | 4-20 mA | 0 to 20,000 lb | From WI-1, panel CP-1 |
| AI-2 | WT-2 | Cement weigh hopper WH-2, gross | 4-20 mA, 250 ohm, passive input | 4.00 mA = 0 lb, 20.00 mA = 4,000 lb | Below 3.8 mA alarms "WT-2 SIGNAL" and stops the batch |
| AI-3 | MT-1 | Sand moisture | 4-20 mA | 0 to 15% |   |
| DI-3 | WH2-EMPTY | Hopper empty | 24 VDC, 5 mA, from CB9 through WI-2 K2 | 1 = empty | Lamp on the WH-2 screen |
| DI-4 | LSH-2 | Silo 2 high level | 24 VDC | 1 = not high | By CP-2 24 VDC loop, not through WI-2 |
| DO-5 | WH2-TARE | Tare WI-2 at batch start | Dry relay contact | 0.5 s closure | Manual test button on the WH-2 screen |
| DO-6 | SC2-RUN | Run cement screw SC-2 | Dry relay contact in the M2 coil circuit, after WI-2 K1 | Closed = run | M2 pulls in only with WI-2 K1 and DO-6 both closed |
| DO-7 | WH2-GATE | Open discharge gate | 120 VAC |   |   |
| Remote display RD-2, batch office |   |   |   |   |   |
| Item | Value |   |   |   |   |
| Make / model | Larkfield LD-4, six digit, RS-232 |   |   |   |   |
| Fixed settings | 2400 baud, 7 data, even, 1 stop |   |   |   |   |
| String accepted | 14 characters: STX, polarity, 6 weight digits, space, LB, space, G or N, CR |   |   |   |   |
| On loss of string | Shows dashes after 3 s |   |   |   |   |

## WH-2\_load\_cell\_certificates.pdf

[Open the file](inputs/WH-2_load_cell_certificates.pdf) · PDF, 46 KB

```
--- page 1 of 3 ---
Marquette Load Cell Co., Marquette, Michigan
Page 1
Marquette Load Cell Co.
CERTIFICATE OF CALIBRATION
Certificate no.
ML-23-60411
Date of test
08/29/2023
Model
ST-2K, S-type, tension and compression
Serial no.
ST2K-230817
Rated capacity
2,000 lb
Customer
Shingle Creek Precast, Inc.
Customer PO
45103
Customer tag
LC-1 (WH-2)
Calibration data, tension, 10.000 VDC excitation, 72 °F
Applied load, lb
Output, mV/V, increasing
Output, mV/V, decreasing
Deviation from line, %
RO
0
0.0080
0.0080
0.000
500
0.7589
0.7592
0.011
1,000
1.5097
1.5100
0.015
1,500
2.2601
2.2604
0.011
2,000
3.0104
-
0.000
Characteristic
Result
Specification
Rated output (RO), output at capacity less zero balance
3.0024 mV/V
3.0000 ± 0.0075 mV/V
Zero balance
+0.0080 mV/V
± 1% RO
Nonlinearity
0.016% RO
0.03% RO
Hysteresis
0.011% RO
0.02% RO
Input resistance (red to black)
386 Ω
385 ± 5 Ω
Output resistance (green to white)
351.0 Ω
350 ± 3.5 Ω
Insulation resistance, 50 VDC
> 5,000 MΩ
5,000 MΩ min
Safe overload
150% of capacity
Cable
20 ft, 4-conductor shielded. Red +excitation, black -excitation, green +signal, white -signal. Output is positive in
tension. The resistance values include the attached cable. Do not shorten the cable.
Standards used: load standard 5K-07, due 02/2024; indicator HP-3, due 01/2024. Traceable to NIST.
Tested by: R. Halloran        Approved: D. Finch, Quality

--- page 2 of 3 ---
Marquette Load Cell Co., Marquette, Michigan
Page 2
Marquette Load Cell Co.
CERTIFICATE OF CALIBRATION
Certificate no.
ML-23-60412
Date of test
08/29/2023
Model
ST-2K, S-type, tension and compression
Serial no.
ST2K-230818
Rated capacity
2,000 lb
Customer
Shingle Creek Precast, Inc.
Customer PO
45103
Customer tag
LC-2 (WH-2)
Calibration data, tension, 10.000 VDC excitation, 72 °F
Applied load, lb
Output, mV/V, increasing
Output, mV/V, decreasing
Deviation from line, %
RO
0
-0.0060
-0.0060
0.000
500
0.7440
0.7443
0.010
1,000
1.4937
1.4941
0.013
1,500
2.2433
2.2436
0.010
2,000
2.9927
-
0.000
Characteristic
Result
Specification
Rated output (RO), output at capacity less zero balance
2.9987 mV/V
3.0000 ± 0.0075 mV/V
Zero balance
-0.0060 mV/V
± 1% RO
Nonlinearity
0.014% RO
0.03% RO
Hysteresis
0.013% RO
0.02% RO
Input resistance (red to black)
385 Ω
385 ± 5 Ω
Output resistance (green to white)
350.5 Ω
350 ± 3.5 Ω
Insulation resistance, 50 VDC
> 5,000 MΩ
5,000 MΩ min
Safe overload
150% of capacity
Cable
20 ft, 4-conductor shielded. Red +excitation, black -excitation, green +signal, white -signal. Output is positive in
tension. The resistance values include the attached cable. Do not shorten the cable.
Standards used: load standard 5K-07, due 02/2024; indicator HP-3, due 01/2024. Traceable to NIST.
Tested by: R. Halloran        Approved: D. Finch, Quality

--- page 3 of 3 ---
Marquette Load Cell Co., Marquette, Michigan
Page 3
Marquette Load Cell Co.
CERTIFICATE OF CALIBRATION
Certificate no.
ML-23-60413
Date of test
08/29/2023
Model
ST-2K, S-type, tension and compression
Serial no.
ST2K-230822
Rated capacity
2,000 lb
Customer
Shingle Creek Precast, Inc.
Customer PO
45103
Customer tag
LC-3 (WH-2)
Calibration data, tension, 10.000 VDC excitation, 72 °F
Applied load, lb
Output, mV/V, increasing
Output, mV/V, decreasing
Deviation from line, %
RO
0
-0.0014
-0.0014
0.000
500
0.7491
0.7493
0.013
1,000
1.4993
1.4996
0.017
1,500
2.2493
2.2495
0.013
2,000
2.9990
-
0.000
Characteristic
Result
Specification
Rated output (RO), output at capacity less zero balance
3.0004 mV/V
3.0000 ± 0.0075 mV/V
Zero balance
-0.0014 mV/V
± 1% RO
Nonlinearity
0.018% RO
0.03% RO
Hysteresis
0.010% RO
0.02% RO
Input resistance (red to black)
387 Ω
385 ± 5 Ω
Output resistance (green to white)
351.2 Ω
350 ± 3.5 Ω
Insulation resistance, 50 VDC
> 5,000 MΩ
5,000 MΩ min
Safe overload
150% of capacity
Cable
20 ft, 4-conductor shielded. Red +excitation, black -excitation, green +signal, white -signal. Output is positive in
tension. The resistance values include the attached cable. Do not shorten the cable.
Standards used: load standard 5K-07, due 02/2024; indicator HP-3, due 01/2024. Traceable to NIST.
Tested by: R. Halloran        Approved: D. Finch, Quality
```
