# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 4471-210\_RevC\_schematic.pdf

[Open the file](inputs/4471-210_RevC_schematic.pdf) · PDF, 26 KB

```
--- page 1 of 4 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ROSECRANS THERMAL SYSTEMS
Los Angeles, CA
SCHEMATIC, FAN CONTROL HARNESS, PROTO
SHEET TITLE
POWER & RELAYS
DWG NO  4471-210
DRAWN  R. OLSON  08/24/26
APPR  G. FRANKLIN  09/03/26
REV  C
NTS
SH 1/4
FRB1  FUSE / RELAY BLOCK, SEALED, BUSSED   P/N 4471-118
RT1
BAT + 24V
FROM CB1 125A
101-2-RED
BAT STUD
30
87
87a
K1
24V 70A
30
87
87a
K2
24V 70A
F1  25A
1
2
111-12-RED
FP1
SH 2
F2  25A
1
2
112-12-RED
FP2
SH 2
F3  25A
1
2
113-12-RED
FP3
SH 2
F4  25A
1
2
114-12-RED
FP4
SH 2
F5  25A
1
2
115-12-RED
FP5
SH 2
F6  25A
1
2
116-12-RED
FP6
SH 2
F7  15A
1
2
F9  5A
1
2
151-16-RED
152-18-RED
DP1
SH 3
J2
BUS INTERFACE (1 OF 2)
1
IGN 24V
153-18-PNK
F8  5A
1
2
154A-18-PNK/BLK
S103
154B-18-PNK/BLK
86
85
K1 COIL
24V, INT. RESISTOR
156-18-BRN
86
85
K2 COIL
24V, INT. RESISTOR
157-18-BRN/WHT
S108
155B-18-ORN
155C-18-ORN
SW1
ENGINE DOOR SWITCH, CLOSED W/ DOOR SHUT
2
1
154C-18-PNK/BLK
155A-18-ORN
J3
FAN CONTROLLER (1 OF 3)
1
BATT +
2
IGN
11
RAD RLY (LSD)
12
CAC RLY (LSD)
3
GND
4
GND
RT4
SIGNAL GND
FRAME STUD
161-16-BLK
162-16-BLK
DG1
SH 3
NOTES
1. WIRE LABEL = WIRE NO - AWG - COLOR.
2. HEAVY LINES INSIDE FRB1 ARE BUS BARS, NOT WIRES.
3. CROSSING LINES ARE NOT CONNECTED UNLESS DOTTED.
4. RELAYS SHOWN DE-ENERGIZED. 87a NOT USED.
5. LSD = LOW SIDE DRIVER, SWITCHES TO GROUND.
6. FUSES SHOWN AS FITTED FOR SERVICE.
7. SWITCH SHOWN WITH ENGINE DOOR OPEN.

--- page 2 of 4 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ROSECRANS THERMAL SYSTEMS
Los Angeles, CA
SCHEMATIC, FAN CONTROL HARNESS, PROTO
SHEET TITLE
FANS
DWG NO  4471-210
DRAWN  R. OLSON  08/24/26
APPR  G. FRANKLIN  09/03/26
REV  C
NTS
SH 2/4
J3
FAN CONTROLLER (2 OF 3)
5
FAN 1 PWM CMD
13
FAN 1 DIAG IN
6
FAN 2 PWM CMD
14
FAN 2 DIAG IN
7
FAN 3 PWM CMD
15
FAN 3 DIAG IN
8
FAN 4 PWM CMD
16
FAN 4 DIAG IN
9
FAN 5 PWM CMD
17
FAN 5 DIAG IN
10
FAN 6 PWM CMD
18
FAN 6 DIAG IN
XF1
A
+24V
C
PWM
D
DIAG
B
GND
RAD FAN 1
FP1
SH 1
111-12-RED
131-18-WHT
141-20-GRY
XF2
A
+24V
C
PWM
D
DIAG
B
GND
RAD FAN 2
FP2
SH 1
112-12-RED
132-18-WHT
142-20-GRY
XF3
A
+24V
C
PWM
D
DIAG
B
GND
RAD FAN 3
FP3
SH 1
113-12-RED
133-18-WHT
143-20-GRY
XF4
A
+24V
C
PWM
D
DIAG
B
GND
CAC FAN 1
FP4
SH 1
114-12-RED
134-18-WHT
144-20-GRY
XF5
A
+24V
C
PWM
D
DIAG
B
GND
CAC FAN 2
FP5
SH 1
115-12-RED
135-18-WHT
145-20-GRY
XF6
A
+24V
C
PWM
D
DIAG
B
GND
CAC FAN 3
FP6
SH 1
116-12-RED
136-18-WHT
146-20-GRY
121B-12-BLK
121C-12-BLK
121D-12-BLK
S101
121A-8-BLK
RT2
RAD FAN POWER GND
FRAME STUD
122B-12-BLK
122C-12-BLK
122D-12-BLK
S102
122A-8-BLK
RT3
CAC FAN POWER GND
FRAME STUD
SEE SH 1 FOR NOTES.
FAN DIAG IS AN OPEN COLLECTOR OUTPUT,
PULLED UP IN THE CONTROLLER.

--- page 3 of 4 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ROSECRANS THERMAL SYSTEMS
Los Angeles, CA
SCHEMATIC, FAN CONTROL HARNESS, PROTO
SHEET TITLE
SENSORS & CAN
DWG NO  4471-210
DRAWN  R. OLSON  08/24/26
APPR  G. FRANKLIN  09/03/26
REV  C
NTS
SH 3/4
J3
FAN CONTROLLER (3 OF 3)
21
COOLANT TEMP SIG
22
CHG AIR TEMP SIG
24
SENSOR RTN
20
+5V SENSOR
23
COOLANT PRESS SIG
25
CFG A
26
CFG B
XS1
COOLANT TEMP, 2-WIRE NTC
1
SIG
2
RTN
1
SIG
2
RTN
XS2
CHARGE AIR TEMP,
2-WIRE NTC
XS3
COOLANT PRESSURE, 3-WIRE
A
+5V
B
SIG
C
RTN
192-20-TAN
193-20-TAN/WHT
191-20-ORN/WHT
194-20-TAN/BLK
195A-20-LT BLU
S104
195C-20-LT BLU
195B-20-LT BLU
195D-20-LT BLU
199-20-WHT/BLK
J2
BUS INTERFACE (2 OF 2)
5
AFSS SHUTDOWN
2
J1939 CAN_H
3
J1939 CAN_L
4
SHIELD
J3
FAN CONTROLLER (3 OF 3 CONT.)
19
AFSS IN
27
CAN_H
28
CAN_L
29
CAN SHLD
181-20-VIO
S105
171A-18-YEL
171B-18-YEL
171D-18-YEL
171C-18-YEL
S106
172A-18-GRN
172B-18-GRN
172D-18-GRN
172C-18-GRN
S107
173A-20-BARE
173B-20-BARE
173D-20-BARE
173C-20-BARE
SAE J1939-11 SHIELDED PAIR
SHLD PAIR
XD1
J1939 DIAG, 9-WAY
C
CAN_H
D
CAN_L
E
SHLD
B
+24V
A
GND
DP1
SH 1
152-18-RED
DG1
SH 1
163-18-BLK
XT1
J1939 TERMINATOR TAP, 3-WAY
A
CAN_H
B
CAN_L
C
SHLD
MATES W/ TERMINATOR PLUG TP1
120 OHM, A TO B. C NOT CONNECTED IN PLUG.
BUS END OF BACKBONE HAS ITS OWN
120 OHM TERMINATOR (NOT IN THIS HARNESS).
SHIELD IS GROUNDED ON THE BUS SIDE ONLY. DO NOT GROUND IN THIS HARNESS.
CFG A-B LOOP SETS CONTROLLER TO 6-FAN MODE.
AFSS = AUTOMATIC FIRE SUPPRESSION SYSTEM. BUS PULLS LINE TO GROUND TO STOP FANS.

--- page 4 of 4 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ROSECRANS THERMAL SYSTEMS
Los Angeles, CA
SCHEMATIC, FAN CONTROL HARNESS, PROTO
SHEET TITLE
SCHEDULES
DWG NO  4471-210
DRAWN  R. OLSON  08/24/26
APPR  G. FRANKLIN  09/03/26
REV  C
NTS
SH 4/4
CONNECTOR AND TERMINAL SCHEDULE (HARNESS SIDE)
REF
FUNCTION
P/N
CAVITIES
CAV ID
CAV PLUG
J2
BUS INTERFACE
DT06-6S
6
1-6
114017
J3
FAN CONTROLLER
776164-1 (AMPSEAL)
35
1-35
770678-1
XF1
RAD FAN 1
4471-340 KIT, 2x SZ 12 + 2x SZ 16
4
A-D
-
XF2
RAD FAN 2
4471-340 KIT, 2x SZ 12 + 2x SZ 16
4
A-D
-
XF3
RAD FAN 3
4471-340 KIT, 2x SZ 12 + 2x SZ 16
4
A-D
-
XF4
CAC FAN 1
4471-340 KIT, 2x SZ 12 + 2x SZ 16
4
A-D
-
XF5
CAC FAN 2
4471-340 KIT, 2x SZ 12 + 2x SZ 16
4
A-D
-
XF6
CAC FAN 3
4471-340 KIT, 2x SZ 12 + 2x SZ 16
4
A-D
-
XD1
J1939 DIAGNOSTIC
HD10-9-1939P
9
A-H, J
114017
XT1
J1939 TERMINATOR TAP
DT04-3P
3
A-C
114017
SW1
ENGINE DOOR SWITCH
DT06-2S
2
1-2
114017
XS1
COOLANT TEMP
DT06-2S
2
1-2
114017
XS2
CHARGE AIR TEMP
DT06-2S
2
1-2
114017
XS3
COOLANT PRESSURE
DT06-3S
3
A-C
114017
RT1
BATTERY +
RING, 2 AWG, 3/8
-
-
-
RT2
RAD FAN POWER GND
RING, 8 AWG, 3/8
-
-
-
RT3
CAC FAN POWER GND
RING, 8 AWG, 3/8
-
-
-
RT4
SIGNAL GND
RING, 12-10 AWG, 5/16
-
-
-
FIT A CAVITY PLUG IN EVERY UNUSED CAVITY OF J2, J3 AND XD1.
FUSE AND RELAY SCHEDULE (FRB1)
POS
RATING
CIRCUIT
TYPE
F1
25A
FAN 1 (RAD FAN 1)
ATO
F2
25A
FAN 2 (RAD FAN 2)
ATO
F3
25A
FAN 3 (RAD FAN 3)
ATO
F4
25A
FAN 4 (CAC FAN 1)
ATO
F5
25A
FAN 5 (CAC FAN 2)
ATO
F6
25A
FAN 6 (CAC FAN 3)
ATO
F7
15A
CONTROLLER BATT +
ATO
F8
5A
IGNITION
ATO
F9
5A
DIAG CONNECTOR
ATO
K1
70A
RAD FAN POWER, FANS 1-3
MAXI RELAY 24V
K2
70A
CAC FAN POWER, FANS 4-6
MAXI RELAY 24V
J3 CAVITIES, VIEWED FROM MATING FACE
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
29
30
31
32
33
34
35
COLOR CODE
CODE
COLOR
CODE
COLOR
RED
RED
YEL
YELLOW
BLK
BLACK
GRN
GREEN
WHT
WHITE
PNK
PINK
GRY
GRAY
ORN
ORANGE
BRN
BROWN
VIO
VIOLET
TAN
TAN
LT BLU
LIGHT BLUE
X/Y
X W/ Y STRIPE
BARE
DRAIN WIRE
REVISIONS
REV
DESCRIPTION
DATE
BY
A
INITIAL RELEASE, 4-FAN
04/13/26
RO
B
ADDED CAC FANS 2 AND 3, K2 SPLIT FROM K1
06/22/26
RO
C
ADDED ENGINE DOOR SWITCH SW1, XS3, AFSS INPUT
08/24/26
RO
WIRE: GXL PER SAE J1128 EXCEPT J1939 PAIR. SPLICES: CRIMP + SOLDER, ADHESIVE HEAT SHRINK, NOT PROBEABLE.
HARNESS ROUTING, LENGTHS AND SPLICE LOCATIONS: SEE 4471-211.
```

## 4471-211\_RevC\_harness\_layout.pdf

[Open the file](inputs/4471-211_RevC_harness_layout.pdf) · PDF, 6 KB

```
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ROSECRANS THERMAL SYSTEMS
Los Angeles, CA
HARNESS LAYOUT, FAN CONTROL, PROTO
SHEET TITLE
LAYOUT
DWG NO  4471-211
DRAWN  R. OLSON  08/24/26
APPR  G. FRANKLIN  09/03/26
REV  C
NTS
SH 1/1
650
900
1100
700
P1
P2
P3
P4
P5
RT1
BAT +
1400
FRB1
FUSE/RELAY BLOCK
250
J2
BUS INTERFACE
800
J3
CONTROLLER
350
XD1
J1939 DIAG
380
RT4
SIGNAL GND
500
SW1
DOOR SWITCH
1250
XS1
COOLANT TEMP
450
XS3
COOLANT PRESS
520
RT2
RAD FAN GND
550
XF1
RAD FAN 1
350
XF2
RAD FAN 2
760
XF3
RAD FAN 3
1170
XF4
CAC FAN 1
350
XF5
CAC FAN 2
760
XF6
CAC FAN 3
1170
RT3
CAC FAN GND
600
XS2
CHG AIR TEMP
980
XT1
TERMINATOR TAP
200
S103
S105
S106
S107
S104
S108
S101
S102
HARNESS ASSY 4471-212, FAN CONTROL, PROTOTYPE. VIEW FROM CURBSIDE, LAID FLAT.
SPLICE LOCATIONS
SPLICE
CIRCUIT
MM
MEASURED FROM / TOWARD
S101
121
150
P4 INTO RT2 BRANCH
S102
122
150
P5 INTO RT3 BRANCH
S103
154
150
P2 TOWARD P1
S104
195
120
P3 TOWARD P2
S105
171
200
P2 TOWARD P3
S106
172
240
P2 TOWARD P3
S107
173
280
P2 TOWARD P3
S108
155
100
P1 INTO FRB1 BRANCH
NOTES
1. ALL DIMENSIONS IN MILLIMETERS. NOT TO SCALE.
2. BRANCH DIMENSIONS ARE FROM CENTER OF BREAKOUT TO BACK OF CONNECTOR OR RING.
3. CUT LENGTHS FOLLOW THE CENTERLINE DIMENSIONS SHOWN. NO EXTRA ALLOWANCE.
4. WIRE 199 (CFG LOOP, J3-25 TO J3-26) IS 150 LONG AND STAYS WITHIN 80 OF J3.
5. TOLERANCE ON BRANCHES +15 / -0, TRUNK +/-10.
6. COVER: CONVOLUTED TUBE, HIGH TEMP, TAPED AT BREAKOUTS.
7. WIRE NUMBERS, GAUGES, COLORS AND CAVITIES: SEE SCHEMATIC 4471-210.
8. BUILD SOURCE: HARBOR LOOM & CABLE, WILMINGTON, CA.
```

## ECN\_2614.pdf

[Open the file](inputs/ECN_2614.pdf) · PDF, 44 KB

```
ECN 2614  Engineering Change Notice
ENGINEERING CHANGE NOTICE 2614
Item
Detail
Project
4471, electric cooling package, 40 ft transit bus, 6-fan prototype
Documents affected
4471-210 schematic Rev C; 4471-211 harness layout Rev C
Originator
G. Franklin, Systems Engineering
Date raised / approved
09/22/2026  /  09/24/2026
Approved by
G. Franklin (Engineering), W. Montgomery (Test Lab), S. Hernandez (Purchasing)
Effectivity
Harness assy 4471-212, all prototype serials, starting SN P-003
Drawing incorporation
Open. Drawings to be updated at Rev D.
Changes
No.
Document
Was (Rev C)
Is
Reason
1
4471-210 sh 2
Wire 146, fan 6 diag, at J3-
18
Wire 146, fan 6 diag, at J3-30. J3-
18 becomes unused.
Input 18 on controller 
hardware rev D cannot 
time a pulse signal. Input 
30 can.
2
4471-210 sh 3
XS3-A +5V, XS3-B signal, 
XS3-C return
XS3-A return, XS3-B +5V, XS3-C 
signal. Wire numbers stay with 
their functions.
Pressure sensor changed 
to the second source part, 
different pinout.
3
4471-210 sh 1, sh 
4
F7 15A
F7 10A
Matches controller 
supplier's installation sheet.
4
4471-211
Trunk P4 to P5: 700
Trunk P4 to P5: 950
CAC moved rearward on 
the stand and the bus. 
Branch lengths and splice 
positions from P5 do not 
change.
Disposition
Harbor Loom & Cable has been sent this ECN with PO 60718 and is building SN P-003 to Rev C plus ECN 2614. 
SN P-001 and P-002 are the 4-fan build and are not affected.
Notes
No change to connector part numbers. A cavity plug, 770678-1, moves from J3-30 to J3-18.
Rosecrans Thermal Systems     Form EF-031 Rev B     ECN 2614
```

## EF-112\_RevD\_blank.xlsx

[Open the file](inputs/EF-112_RevD_blank.xlsx) · Excel workbook, 11 KB

**Sheet: Cover**

| ROSECRANS THERMAL SYSTEMS |   |   |   |
|---|---|---|---|
| EF-112  HARNESS CHECKOUT FORM |   |   |   |
| Project |   |   |   |
| Harness assy no. |   |   |   |
| Harness serial no. |   |   |   |
| System voltage |   |   |   |
| Schematic no. / rev |   |   |   |
| Harness layout no. / rev |   |   |   |
| Open ECNs included |   |   |   |
| Harness supplier / PO |   |   |   |
| Form prepared by / date |   |   |   |
| Release | Name | Initials | Date |
| Bench technician |   |   |   |
| Test lab supervisor |   |   |   |
| Equipment | Asset no. | Cal due |   |
| Milliohm meter |   |   |   |
| Insulation tester |   |   |   |
| DMM |   |   |   |
| Bench supply |   |   |   |

**Sheet: 1 Visual**

| ROSECRANS THERMAL SYSTEMS |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| TAB 1  VISUAL |   |   |   |   |   |   |   |
| 1A  Connectors and ring terminals |   |   |   |   |   |   |   |
| Ref | Function | P/N | Cavities wired | Cavities plugged | P/F | Initials | Remarks |
| 1B  Fuses and relays |   |   |   |   |   |   |   |
| Position | Circuit | Type | Rating to fit | Rating found | P/F | Initials | Remarks |

**Sheet: 2 Continuity**

| ROSECRANS THERMAL SYSTEMS |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TAB 2  CONTINUITY |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Wire | From | To | Function | AWG | Color | Length mm | Splices | Limit mΩ max | Measured mΩ | P/F | Initials | Remarks |

**Sheet: 3 Isolation**

| ROSECRANS THERMAL SYSTEMS |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| TAB 3  ISOLATION |   |   |   |   |   |   |   |   |   |   |
| 3A  Circuits |   |   |   |   |   |   |   |   |   |   |
| Line | Circuit | Function | Probe at | To ground, min MΩ | Measured MΩ | To battery +, min MΩ | Measured MΩ | P/F | Initials | Remarks |
| 3B  Pairs |   |   |   |   |   |   |   |   |   |   |
| Line | Pair | Function | From | To | Min MΩ | Measured MΩ | P/F | Initials | Remarks |   |
| 3C  CAN termination |   |   |   |   |   |   |   |   |   |   |
| Line | Terminator fitted | Between | And | Expected Ω | Min Ω | Max Ω | Measured Ω | P/F | Initials | Remarks |

**Sheet: 4 Power-up**

| ROSECRANS THERMAL SYSTEMS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TAB 4  POWER-UP |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Test point | Function | Wire | A exp V | A meas V | B exp V | B meas V | C exp V | C meas V | D exp V | D meas V | E exp V | E meas V | F exp V | F meas V |
| States A to F are defined in ES-0417 section 7. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## ES-0417\_RevE\_harness\_checkout\_spec.pdf

[Open the file](inputs/ES-0417_RevE_harness_checkout_spec.pdf) · PDF, 56 KB

```
--- page 1 of 2 ---
ES-0417  Low Voltage Harness Checkout, Prototype and Pilot
ES-0417 Rev E
Low Voltage Harness Checkout, Prototype and Pilot
1. Scope
Applies to every prototype and pilot harness, 12 V or 24 V, before it is connected to a controller, fan, sensor or 
vehicle. Results are recorded on form EF-112, one form per harness serial number.
2. Equipment
4-wire milliohm meter, 1 mΩ resolution. Insulation tester set to 50 V DC. DMM, 10 MΩ input. Bench supply, current 
limit 2 A. Fused jumper leads, 1 A.
3. Preparing the form
3.1
The form is made up from the released schematic and harness layout plus any open ECN against them. 
List the drawing revisions and ECN numbers on the cover tab.
3.2
Name each probe point by connector and cavity, e.g. J3-14. Points in a fuse/relay block are named by 
position and terminal, e.g. F2-1, K1-87.
3.3
Fill in every expected value and limit. Leave the measured, pass/fail and initial columns blank for the 
bench.
4. Visual (tab 1)
4.1
List every connector and ring terminal with its part number, the cavities that must carry a wire, and the 
cavities that must carry a plug.
4.2
List every fuse and relay position with the rating to be fitted.
5. Continuity (tab 2)
5.1
Fuses, relays and terminator plug out. Every connector unmated.
5.2
One line for each wire that runs terminal to terminal.
5.3
Splices are sealed and cannot be probed. For a spliced circuit, probe from the free end of the A leg to the 
free end of each other leg, one line each. Show both legs in the wire column, e.g. 201A+201C.
5.4
One line for each bus bar connection in a fuse/relay block. Probe from the stud to each position it feeds, 
and from each relay terminal 87 to each fuse it feeds. Limit 5 mΩ each.
5.5
The limit for a wire line is the wire resistance from Table 1 at the drawing length, plus 5 mΩ for each end 
terminal, plus 3 mΩ for each splice in the path. Round up to the next whole milliohm. On a spliced line, add 
the legs separately if the gauge changes.
Table 1. Maximum wire resistance, 20 °C to 25 °C
AWG
2
8
10
12
14
16
18
20
mΩ per meter
0.6
2.3
3.7
5.8
9.2
14.6
23.1
36.9
5.6
A drain wire counts as a wire of its marked gauge.
6. Isolation (tab 3)
6.1
Set up as 5.1. Tie all chassis ground rings together; that is the ground reference. A ground here means a 
circuit that ends on a chassis ground ring. Sensor returns and shields are not grounds.
6.2
One line for each circuit that is not a ground. A circuit is everything joined by wires, splices and bus bars 
with the fuses and relays out. Give one probe point per circuit.
6.3
Test each circuit to ground, and each circuit except the battery circuit to battery +. Minimum 10 MΩ.
Rosecrans Thermal Systems     ES-0417 Rev E     Issued 02/17/2026     Owner: Test Lab

--- page 2 of 2 ---
ES-0417  Low Voltage Harness Checkout, Prototype and Pilot
6.4
Pairs: also test between CAN_H and CAN_L, CAN_H and shield, CAN_L and shield, and between the 
command and feedback cavities in each fan or pump connector. Minimum 10 MΩ.
6.5
CAN termination: fit the harness terminator plug and measure CAN_H to CAN_L with the DMM at the bus 
interface connector. Give the expected value for the harness on the bench by itself, ±5 %.
7. Power-up (tab 4)
7.1
Fit all fuses and relays. Every other connector stays unmated: no controller, no fans, no sensors. Supply + 
to the battery ring, supply – to all chassis ground rings. Ignition is fed from supply + through a switched 
lead to the ignition cavity of the bus interface connector. Supply set to 24.0 V on a 24 V system.
7.2
List every connector cavity that is fed from battery or ignition in any state below, directly or through a fuse, 
relay contact or relay coil. The points where the supply itself is clipped on are not listed.
7.3
Give the expected DMM reading to ground, black lead on a chassis ground ring, for every listed cavity in 
every state. A live point is 24 V (accept 23.5 to 24.5). A dead or open point is 0 V (accept under 0.5).
State
Ignition lead
Interlock switch connector
Relay driver cavities at controller connector
A
Off
Open
Open
B
On
Open
Open
C
On
Jumpered
Open
D
On
Jumpered
First relay driver jumpered to ground
E
On
Jumpered
Second relay driver jumpered to ground, first removed
F
On
Open
Both relay drivers jumpered to ground
7.4
Relay drivers are taken in relay number order: K1 is first. If any reading is wrong, stop, remove the supply 
and go back to tab 2.
8. Release
The harness may go on the stand when all four tabs are passed and signed by the bench technician and the test 
lab supervisor.
Rosecrans Thermal Systems     ES-0417 Rev E     Issued 02/17/2026     Owner: Test Lab
```
