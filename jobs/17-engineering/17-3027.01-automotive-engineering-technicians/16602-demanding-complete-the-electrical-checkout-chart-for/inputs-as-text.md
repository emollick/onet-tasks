# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BM25\_and\_DX480\_Data.pdf

[Open the file](inputs/BM25_and_DX480_Data.pdf) · PDF, 3 KB

```
LDS-80TT-115 Rev A  Purchased module data  May 2026
Page 1
Purchased module data, 80TT kit
Collected from supplier data for U4 (battery management system) and U3 (DC-DC converter).
BM25 battery management system
Item
Data
Supply, X5-1
9 to 32 V DC permanent, less than 2 mA asleep
Wake
CAN traffic on the bus, or CHG WAKE (X5-5) above 7 V
Sleep
30 s after bus traffic stops with CHG WAKE low. CAN pins at 0 V asleep; transceiver active and
sending whenever awake
CHG WAKE input
47 kΩ to ground
X5-2
Module ground, vehicle 12 V system. Cell side isolated from this pin
Isolation monitor (option I)
1.00 MΩ from pack positive to the mounting bracket and 1.00 MΩ from pack negative to the
mounting bracket, permanently connected. Bracket bolts to chassis. Warning at a 20% shift from
balance
Pack
25 cells LFP in series. 82.5 V rested at 3.30 V per cell. 87.5 V at the end of constant-current charge
Ordering code: BM25-80-[a]-[b].   a: I = isolation monitor, X = none.   b: T = 120 Ω across CAN H and CAN L, N = none.
DX480-12 DC-DC converter
Item
Data
Input
60 to 110 V DC. Shuts down below 58 V. Input resistance in standby above 200 kΩ
Output
13.8 V factory set, 480 W. Output stage blocks reverse current when off
Isolation
Input to output and input to case 1500 V AC. OUT- joined to case
ENABLE, X6-1
On above 8.0 V, off below 3.0 V. 10 kΩ to SIG GND (X6-2). SIG GND joined to OUT-
Start time
Less than 0.5 s
```

## Form\_E-27\_T-114\_blank.xlsx

[Open the file](inputs/Form_E-27_T-114_blank.xlsx) · Excel workbook, 14 KB

**Sheet: Conditions**

| LEEWARD RAMP SERVICES   FORM E-27   ELECTRICAL CHECKOUT CHART |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Vehicle: T-114, 80TT conversion, kit 1 of 12        Schematic: LDS-80TT-100 Rev C |   |   |   |   |   |   |   |   |   |   |
| Condition | Key S1 | Seat | Direction | Park brake lever | Accelerator | Hazard S5 | Work lights S6 | Charger | Disconnect SD1 | Pack voltage at BT1 |
| A | OFF | Empty | N | Applied | Released | Off | Off | Unplugged | Out (run) | 82.5 |
| B | OFF | Empty | N | Applied | Released | ON | Off | Unplugged | Out (run) | 82.5 |
| C | ACC | Empty | N | Applied | Released | Off | Off | Unplugged | Out (run) | 82.5 |
| D | RUN | Empty | N | Applied | Released | Off | Off | Unplugged | Out (run) | 82.5 |
| E | RUN | Occupied | Forward | Released | Released | Off | ON | Unplugged | Out (run) | 82.5 |
| F | RUN | Occupied | Reverse | Released | Full travel | Off | Off | Unplugged | Out (run) | 82.5 |
| G | OFF | Empty | N | Applied | Released | Off | Off | Plugged in, charging | Out (run) | 87.5 |
| H | RUN | Occupied | Forward | Released | Released | Off | ON | Unplugged | Pushed in | 82.5 |
| Service brake pedal released, horn not pressed and turn switch at 0 in every condition. Drive wheels off the ground for all conditions. |   |   |   |   |   |   |   |   |   |   |
| Enter the reading after the condition has been held until the meter stops moving. Auxiliary battery alone: 12.7 V. Tray temperature 25 C. |   |   |   |   |   |   |   |   |   |   |
| Meter: digital multimeter, DC volts, 10 megohm input. All connectors mated. Readings are taken at the wire side. X2 and X4 are read on the chassis harness half. |   |   |   |   |   |   |   |   |   |   |
| Volts to 0.1 V. Pedal, seat and temperature signals to 0.01 V. Ignore voltage drop in wires, fuses and contacts. If a reading is not a steady number, say what the meter will do. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Chart**

| LEEWARD RAMP SERVICES   FORM E-27   ELECTRICAL CHECKOUT CHART |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Red lead at the point listed. Enter the black lead point, the wire number and the expected reading in each condition. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Point | Cavity / terminal | Wire no. | Circuit | Black lead at | A | B | C | D | E | F | G | H | Notes |
| 1 | BT1 traction battery | + post |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 | SD1 disconnect | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 | U2 motor controller | B+ stud |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 | U3 DC-DC converter | IN+ |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 | U3 DC-DC converter | OUT+ |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 | BT2 aux battery | + post |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 | X1 VCU | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | X1 VCU | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 | X1 VCU | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 10 | X1 VCU | 4 |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 | X1 VCU | 5 |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 | X1 VCU | 6 |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 | X1 VCU | 7 |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 | X1 VCU | 8 |   |   |   |   |   |   |   |   |   |   |   |   |
| 15 | X1 VCU | 9 |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 | X1 VCU | 10 |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 | X1 VCU | 11 |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 | X1 VCU | 12 |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 | X1 VCU | 13 |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 | X1 VCU | 14 |   |   |   |   |   |   |   |   |   |   |   |   |
| 21 | X1 VCU | 15 |   |   |   |   |   |   |   |   |   |   |   |   |
| 22 | X1 VCU | 16 |   |   |   |   |   |   |   |   |   |   |   |   |
| 23 | X1 VCU | 17 |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 | X1 VCU | 18 |   |   |   |   |   |   |   |   |   |   |   |   |
| 25 | X1 VCU | 19 |   |   |   |   |   |   |   |   |   |   |   |   |
| 26 | X1 VCU | 20 |   |   |   |   |   |   |   |   |   |   |   |   |
| 27 | X2 dash | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| 28 | X2 dash | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| 29 | X2 dash | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 30 | X2 dash | 4 |   |   |   |   |   |   |   |   |   |   |   |   |
| 31 | X2 dash | 5 |   |   |   |   |   |   |   |   |   |   |   |   |
| 32 | X2 dash | 6 |   |   |   |   |   |   |   |   |   |   |   |   |
| 33 | X2 dash | 7 |   |   |   |   |   |   |   |   |   |   |   |   |
| 34 | X2 dash | 8 |   |   |   |   |   |   |   |   |   |   |   |   |
| 35 | X2 dash | 9 |   |   |   |   |   |   |   |   |   |   |   |   |
| 36 | X2 dash | 10 |   |   |   |   |   |   |   |   |   |   |   |   |
| 37 | X2 dash | 11 |   |   |   |   |   |   |   |   |   |   |   |   |
| 38 | X2 dash | 12 |   |   |   |   |   |   |   |   |   |   |   |   |
| 39 | X2 dash | 13 |   |   |   |   |   |   |   |   |   |   |   |   |
| 40 | X2 dash | 14 |   |   |   |   |   |   |   |   |   |   |   |   |
| 41 | X2 dash | 15 |   |   |   |   |   |   |   |   |   |   |   |   |
| 42 | X2 dash | 16 |   |   |   |   |   |   |   |   |   |   |   |   |
| 43 | X3 motor controller | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| 44 | X3 motor controller | 4 |   |   |   |   |   |   |   |   |   |   |   |   |
| 45 | X3 motor controller | 6 |   |   |   |   |   |   |   |   |   |   |   |   |
| 46 | X3 motor controller | 7 |   |   |   |   |   |   |   |   |   |   |   |   |
| 47 | X3 motor controller | 13 |   |   |   |   |   |   |   |   |   |   |   |   |
| 48 | X3 motor controller | 22 |   |   |   |   |   |   |   |   |   |   |   |   |
| 49 | X3 motor controller | 23 |   |   |   |   |   |   |   |   |   |   |   |   |
| 50 | X3 motor controller | 26 |   |   |   |   |   |   |   |   |   |   |   |   |
| 51 | X3 motor controller | 31 |   |   |   |   |   |   |   |   |   |   |   |   |
| 52 | X3 motor controller | 32 |   |   |   |   |   |   |   |   |   |   |   |   |
| 53 | X3 motor controller | 35 |   |   |   |   |   |   |   |   |   |   |   |   |
| 54 | X4 body | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| 55 | X4 body | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| 56 | X4 body | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 57 | X4 body | 4 |   |   |   |   |   |   |   |   |   |   |   |   |

… (33 more rows in the original file)

**Sheet: Power-off and isolation**

| LEEWARD RAMP SERVICES   FORM E-27   ELECTRICAL CHECKOUT CHART |   |   |   |   |   |
|---|---|---|---|---|---|
| Part 1 in ohms. Part 2 in volts. |   |   |   |   |   |
| Row | Red lead | Black lead | Set-up | Expected reading | Notes |
| R1 | X7-C | X7-D | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated |   |   |
| R2 | X2-2 | G1 | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated |   |   |
| R3 | XC-4 | G1 | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated |   |   |
| R4 | KM1 terminal A1 | KM1 terminal A2 | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated |   |   |
| R5 | X3-13 | X3-6 | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated |   |   |
| R6 | X3-13 | X3-4 | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated |   |   |
| R7 | X1-4 | G1 | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated |   |   |
| V1 | BT1 + post | G1 | Condition A, DC volts |   |   |
| V2 | BT1 - post | G1 | Condition A, DC volts |   |   |

**Sheet: Cavity maps**

- LEEWARD RAMP SERVICES   FORM E-27   ELECTRICAL CHECKOUT CHART
- Each map is the plug as the mechanic sees it when reading: wire side, connector mated, latch up. Upper box = cavity number. Lower box = wire number.
- X1   VCU harness plug
- LATCH
- X2   chassis harness half
- LATCH
- X4   chassis harness half
- LATCH

## LDS-80TT-020\_RevC\_Sequence\_of\_Operation.docx

[Open the file](inputs/LDS-80TT-020_RevC_Sequence_of_Operation.docx) · Word document, 38 KB

Sequence of Operation LDS-80TT-020 Rev C June 30, 2026  
Prepared: G. Coleman Approved: R. Goldberg

#### 1 Purpose

1.1 This document describes how a gasoline baggage tow tractor fitted with kit 80TT is meant to behave. It is read with schematic LDS-80TT-100 Rev C.

#### 2 Supplies

2.1 The traction battery is 80 V nominal. It supplies the motor controller, the motor brake, the main contactor coil and the DC-DC converter.

2.2 The 12 V system is supplied by the auxiliary battery. While the DC-DC converter runs it carries the 12 V load and charges the auxiliary battery.

#### 3 Key switch

3.1 OFF. The motor controller, the DC-DC converter and the VCU are off. The tractor cannot be driven. Horn, stop lamps and hazard lamps work.

3.2 ACC. As OFF, and the 12 V outlet is live.

3.3 RUN. Relay K1 closes and powers the controller logic (KSI). The VCU wakes. The DC-DC converter starts. The beacon flashes.

#### 4 Driving

4.1 With the key in RUN and the operator seated, the main contactor closes. It opens one second after the operator leaves the seat.

4.2 To drive, the operator releases the park brake lever, selects a direction and presses the accelerator. The VCU sends traction enable over CAN and the controller releases the motor brake.

4.3 When the accelerator is released the tractor slows by regeneration, and the motor brake applies at zero speed.

4.4 Turning the key to OFF while moving removes KSI. The main contactor opens and the motor brake applies.

#### 5 Emergency disconnect

5.1 Pushing SD1 removes the traction battery from the motor controller, the KSI circuit and the DC-DC converter. The 12 V system continues on the auxiliary battery.

#### 6 Charging

6.1 The charger plug joins the two proximity contacts in inlet XC. Relay K2 picks up and opens the K1 coil circuit, so the tractor cannot be driven on the charger in any key position.

6.2 The DC-DC converter runs while the charger is plugged in, whatever the key position, to keep the auxiliary battery charged. The BMS wakes and controls the charger.

#### 7 Lighting and warning

7.1 Turn signals work in RUN only.

7.2 The hazard switch flashes all four turn lamps in any key position.

7.3 Stop lamps work in any key position.

7.4 Work and tail lamps work in RUN only, from the work light switch.

7.5 The reverse alarm sounds whenever reverse is selected in RUN.

7.6 The park brake indicator lights in RUN while the lever is applied.

#### 8 Network

8.1 The VCU, the motor controller and the BMS share one CAN bus at 250 kbit/s. Diagnostic receptacle X7 is for the service laptop.

#### 9 Change history

Rev A, March 2, 2026. First issue.

Rev B, May 14, 2026. Section 6 rewritten for the charge lockout relay.

Rev C, June 30, 2026. Hazard lamps added to 3.1 and 7.2 at customer request, for use while parked on the ramp with the key removed.

## LDS-80TT-100\_RevC\_Schematic.pdf

[Open the file](inputs/LDS-80TT-100_RevC_Schematic.pdf) · PDF, 42 KB

```
--- page 1 of 8 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
A
A
B
B
C
C
D
D
LARKSPUR DRIVE SYSTEMS  ROCKFORD, IL
80 V TOW TRACTOR CONVERSION KIT 80TT
SHEET TITLE
INDEX, NOTES AND SYMBOLS
DWG NO.
LDS-80TT-100
REV / SHEET
C      1 OF 8
DRAWN
G. COLEMAN  06-11-26
CHECKED
R. GOLDBERG  06-30-26
SCALE
NONE
SIZE
B
GENERAL NOTES
1.  SCHEMATIC IS DRAWN WITH ALL SOURCES OFF: KEY S1 IN OFF, ALL RELAYS DE-ENERGIZED, NO OPERATOR ON THE SEAT, PARK BRAKE LEVER
     APPLIED, SERVICE BRAKE RELEASED, EMERGENCY DISCONNECT SD1 PULLED OUT (RUN POSITION), HAZARD SWITCH S5 OFF, CHARGER UNPLUGGED.
2.  WIRE LABELS READ:  NUMBER   GAUGE (AWG)   COLOR.  A WIRE KEEPS ITS NUMBER THROUGH AN INLINE CONNECTOR.
3.  LINES THAT CROSS ARE JOINED ONLY WHERE A DOT IS SHOWN.
4.  OFF-SHEET FLAGS READ:  WIRE NUMBER   SHEET-ZONE OF THE OTHER END(S).
5.  CHASSIS GROUND G1 IS THE STUD ON THE LEFT FRAME RAIL BEHIND THE SEAT BASE.
6.  240B IS THE BODY HARNESS GROUND AND 240D IS THE DASH HARNESS GROUND. EACH RETURNS TO G1 THROUGH ONE CONNECTOR CAVITY.
7.  MODULES AND RELAYS THAT APPEAR ON MORE THAN ONE SHEET CARRY THE SAME REFERENCE ON EACH.
8.  X1 = VCU U1,  X2 = DASH INLINE,  X3 = MOTOR CONTROLLER U2,  X4 = BODY INLINE,  X5 = BMS U4,  X6 = DC-DC CONVERTER U3 SIGNAL,
     X7 = DIAGNOSTIC RECEPTACLE,  XC = CHARGE INLET.
9.  COMPONENT VALUES ARE IN SCHEDULE LDS-80TT-110. CONNECTOR CAVITY LAYOUTS ARE ON LDS-80TT-140.
10. 301/302 TWISTED PAIR, 33 TWISTS PER METER MINIMUM. LENGTHS ON SHEET 8 ARE ALONG THE TRUNK.
SHEET INDEX
1    INDEX, NOTES AND SYMBOLS
2    80 V POWER AND MOTOR CONTROLLER
3    12 V SUPPLY, FUSES AND KEY SWITCH
4    TRACTION INTERLOCK AND CHARGING
5    TURN, HAZARD, STOP AND HORN
6    WORK LIGHTS, BEACON, DIRECTION AND ALARM
7    VCU SWITCH AND SENSOR INPUTS
8    CAN NETWORK AND MODULE SUPPLIES
REVISIONS
A    03-02-26   FIRST ISSUE
B    05-14-26   ADDED CHARGE LOCKOUT RELAY K2, DIODES D1 AND D2
C    06-30-26   HAZARD SWITCH S5 ADDED; FLASHER U5 WAS 2-TERMINAL; SEAT SWITCH DIAGNOSTIC RESISTORS R8, R9 ADDED; R7 ADDED AT X7
COLOR CODE
BK BLACK   BR BROWN   RD RED   OR ORANGE   YE YELLOW   GN GREEN   BU BLUE   LB LIGHT BLUE   VT VIOLET   GY GRAY   WH WHITE   PK PINK   TN TAN.   SECOND COLOR IS THE STRIPE.
SYMBOLS
FUSE
RESISTOR
DIODE
COIL
86
85
N.O.
a
b
N.C.
a
b
Xn-cav
INLINE
LAMP
G1
CHASSIS
JOINED

--- page 2 of 8 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
A
A
B
B
C
C
D
D
LARKSPUR DRIVE SYSTEMS  ROCKFORD, IL
80 V TOW TRACTOR CONVERSION KIT 80TT
SHEET TITLE
80 V POWER AND MOTOR CONTROLLER
DWG NO.
LDS-80TT-100
REV / SHEET
C      2 OF 8
DRAWN
G. COLEMAN  06-11-26
CHECKED
R. GOLDBERG  06-30-26
SCALE
NONE
SIZE
B
BT1
80 V NOM LFP
25 CELLS
+
101  4/0 RD
FU1
355 A
102  4/0 RD
SD1
EMERGENCY DISCONNECT
1
2
103  4/0 RD
KM1
MAIN CONTACTOR
A1
A2
104  4/0 RD
R1
FU5
80 A
110  2 RD
XC CHARGE INLET
(PROX. CONTACTS SH 4)
DC+
XC-1
DC-
XC-2
100  4/0 BK
FU2
10 A
105  16 OR
K1
COIL SH 4
30
87
106  16 OR/BK
FU3
20 A
109  12 OR/RD
U3 DC-DC CONVERTER
INPUT SIDE
(OUTPUT SIDE SH 3)
IN+
IN-
100  12 BK
106  16 OR/BK
KM1
+
-
107  16 BR
YB1
MOTOR BRAKE (SPRING APPLIED)
+
-
108  16 BR/WH
100  4/0 BK
U2 MOTOR CONTROLLER MC80
(CAN PINS SH 8)
B+ STUD
KSI
X3-1
COIL RETURN
X3-13
MAIN DRIVER
X3-6
EM BRAKE DRIVER
X3-4
B- STUD
ENC SUPPLY
X3-26
ENC A
X3-31
ENC B
X3-32
I/O GND
X3-7
U STUD
V STUD
W STUD
B1
MOTOR
ENCODER
+
A
B
-
111  20 RD/BU
112  20 WH
113  20 WH/BU
100  20 BK
M1
TRACTION
MOTOR
U
V
W
114  4/0 U
115  4/0 V
116  4/0 W

--- page 3 of 8 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
A
A
B
B
C
C
D
D
LARKSPUR DRIVE SYSTEMS  ROCKFORD, IL
80 V TOW TRACTOR CONVERSION KIT 80TT
SHEET TITLE
12 V SUPPLY, FUSES AND KEY SWITCH
DWG NO.
LDS-80TT-100
REV / SHEET
C      3 OF 8
DRAWN
G. COLEMAN  06-11-26
CHECKED
R. GOLDBERG  06-30-26
SCALE
NONE
SIZE
B
BT2
12 V AGM
+
G1
200  6 RD
FU4
100 A
201  8 RD
U3 DC-DC CONVERTER
OUTPUT SIDE
(ENABLE SH 4)
OUT+
OUT-
201  8 RD
G1
F1
15 A
F2
15 A
203  14 RD/GN
203  6-A1
F3
15 A
204  14 RD/WH
204  5-B1
F4
10 A
205  16 RD/BK
205  4-B7
F5
3 A
206  18 RD/VT
206  4-C2
F6
15 A
207  14 RD/BU
207  5-C1
F7
5 A
208  18 RD/OR
208  8-B3 8-B7
FUSE BLOCK A (BATTERY)
202  12 RD/YE
X2-1
S1 KEY SWITCH
OFF - ACC - RUN
B
IGN
ACC
X2-2
210  12 PK
X2-3
220  14 TN
S1 CONTACTS
POSITION
B-ACC
B-IGN
OFF
OPEN
OPEN
ACC
CLOSED
OPEN
RUN
CLOSED
CLOSED
F8
5 A
211  16 PK/BK
211  4-A1
F9
10 A
212  14 PK/WH
212  5-A1
F11
5 A
213  18 PK/YE
213  4-B1
F12
15 A
214  14 PK/GN
214  6-B1
F10
10 A
221  14 TN/WH
X2-16
XA1 12 V OUTLET
+
-
240D  7-C8
FUSE BLOCK B (KEYED)
DASH HARNESS BELOW X2

--- page 4 of 8 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
A
A
B
B
C
C
D
D
LARKSPUR DRIVE SYSTEMS  ROCKFORD, IL
80 V TOW TRACTOR CONVERSION KIT 80TT
SHEET TITLE
TRACTION INTERLOCK AND CHARGING
DWG NO.
LDS-80TT-100
REV / SHEET
C      4 OF 8
DRAWN
G. COLEMAN  06-11-26
CHECKED
R. GOLDBERG  06-30-26
SCALE
NONE
SIZE
B
211  3-B6
211  16 PK/BK
K2
CHARGE LOCKOUT (87 NOT USED)
30
87A
216  16 GY/BK
K1
KSI RELAY
CONTACT SH 2
86
85
G1
213  3-B6
213  18 PK/YE
D1
215  18 GY/RD
U3
DC-DC
CONVERTER
ENABLE
X6-1
SIG GND
X6-2
G1
CHARGER PLUG
XC
PROX FEED
XC-3
PROX RTN
XC-4
LINK
206  18 RD/VT
206  3-B4
218  18 VT
K2
CHARGE
LOCKOUT
86
85
G1
D2
218  8-B8
U1 VCU
KEY SENSE / WAKE
X1-2
CHARGER PRESENT
X1-16
BATTERY
X1-1
GROUND
X1-3
GROUND
X1-4
205  3-B4
205  16 RD/BK
240  14 BK
G1

--- page 5 of 8 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
A
A
B
B
C
C
D
D
LARKSPUR DRIVE SYSTEMS  ROCKFORD, IL
80 V TOW TRACTOR CONVERSION KIT 80TT
SHEET TITLE
TURN, HAZARD, STOP AND HORN
DWG NO.
LDS-80TT-100
REV / SHEET
C      5 OF 8
DRAWN
G. COLEMAN  06-11-26
CHECKED
R. GOLDBERG  06-30-26
SCALE
NONE
SIZE
B
212  3-B6
212  14 PK/WH
X2-5
212  14 PK/WH
204  3-B3
204  14 RD/WH
X2-4
204  14 RD/WH
S5 POLE 1
13
14
U5 FLASHER
49
49A
31
240D  7-C8
230  16 LB
S4 TURN
L - 0 - R
C
L
R
X2-6
X2-7
S5 POLE 2
23
24
S5 POLE 3
33
34
S5 POLE 4
NOT USED
41
42
231  16 LB/YE
232  16 LB/GN
E1
LH FRT
E2
RH FRT
G1
G1
X4-1
X4-2
231  16 LB/YE
E3
LH REAR
E4
RH REAR
X4-6
G1
240B  5-B8
207  3-B4
207  14 RD/BU
S8
SERVICE BRAKE PEDAL
1
2
233  16 WH/RD
233  7-A7
X4-3
233  16 WH/RD
E5
STOP LH
E6
STOP RH
240B  5-B8
X2-13
S9
HORN BUTTON
1
2
X2-14
235  16 GN/BK
HN1 HORN
+
-
G1

--- page 6 of 8 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
A
A
B
B
C
C
D
D
LARKSPUR DRIVE SYSTEMS  ROCKFORD, IL
80 V TOW TRACTOR CONVERSION KIT 80TT
SHEET TITLE
WORK LIGHTS, BEACON, DIRECTION AND ALARM
DWG NO.
LDS-80TT-100
REV / SHEET
C      6 OF 8
DRAWN
G. COLEMAN  06-11-26
CHECKED
R. GOLDBERG  06-30-26
SCALE
NONE
SIZE
B
203  3-B3
203  14 RD/GN
K3
WORK LIGHTS
30
87
234  14 BR/YE
E7
WORK
G1
E8
WORK
G1
X4-4
234  14 BR/YE
E9
TAIL
E10
TAIL
240B  5-B8
214  3-B7
214  14 PK/GN
K3
WORK LIGHTS
86
85
319  18 BR/GN
214  14 PK/GN
X4-10
E11
BEACON
240B  5-B8
X2-8
S3 DIRECTION
F - N - R
C
F
R
X2-9
316  18 GN/WH
X2-10
317  18 YE/BK
H1
PARK BRAKE
X2-12
315  18 VT/WH
315  7-C4
U1 VCU
FORWARD
X1-14
REVERSE
X1-15
WORK LT RELAY (LSD)
X1-19
ALARM (HSD)
X1-20
320  16 WH/GN X4-5
320  16 WH/GN
HA1 REVERSE
ALARM
+
-
240B  5-B8

--- page 7 of 8 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
A
A
B
B
C
C
D
D
LARKSPUR DRIVE SYSTEMS  ROCKFORD, IL
80 V TOW TRACTOR CONVERSION KIT 80TT
SHEET TITLE
VCU SWITCH AND SENSOR INPUTS
DWG NO.
LDS-80TT-100
REV / SHEET
C      7 OF 8
DRAWN
G. COLEMAN  06-11-26
CHECKED
R. GOLDBERG  06-30-26
SCALE
NONE
SIZE
B
U1 VCU
5 V SUPPLY
X1-7
PEDAL 1
X1-9
PEDAL 2
X1-10
SENSOR GND
X1-8
SEAT
X1-11
PARK BRAKE
X1-13
WORK LT SWITCH
X1-18
TRAY TEMP
X1-12
STOP SWITCH
X1-17
B2 ACCELERATOR
5 V
SIGNAL 1
SIGNAL 2
GND
310  20 OR/WH
312  20 BU
313  20 BU/WH
311  20 BK/WH
311  20 BK/WH
X4-8
314  20 GY
X4-7
R8
S2
SEAT
1
2
R9
SEAT SWITCH ASSY
315  18 VT/WH
X4-9
S7
PARK BRAKE LEVER
1
2
240B  5-B8
315  6-C5
318  18 WH/BK
X2-11
S6
WORK LIGHT SWITCH
1
2
240D  7-C8
321  20 GY/WH
B3
TRAY TEMP (NTC)
233  16 WH/RD
233  5-C4
240D  12 BK
240D  7-C8
X2-15
G1
DASH GROUND

--- page 8 of 8 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
A
A
B
B
C
C
D
D
LARKSPUR DRIVE SYSTEMS  ROCKFORD, IL
80 V TOW TRACTOR CONVERSION KIT 80TT
SHEET TITLE
CAN NETWORK AND MODULE SUPPLIES
DWG NO.
LDS-80TT-100
REV / SHEET
C      8 OF 8
DRAWN
G. COLEMAN  06-11-26
CHECKED
R. GOLDBERG  06-30-26
SCALE
NONE
SIZE
B
301  20 YE
302  20 GN
R7
X7 DIAGNOSTIC RECEPTACLE
C
X7-C
D
X7-D
A
X7-A
B
X7-B
G1
208  3-B5 8-B7
U1 VCU
CAN H
X1-5
CAN L
X1-6
U2 MOTOR CONTROLLER
CAN H
X3-23
CAN L
X3-35
CAN COM
X3-22
TERM
X3-21
TERM
X3-34
G1
U4 BMS
CAN H
X5-3
CAN L
X5-4
12 V
X5-1
GND
X5-2
CHG WAKE
X5-5
208  3-B5 8-B3
G1
218  4-D5
0.4 m
2.1 m
1.6 m
U4 PACK SENSE AND CELL TAPS ARE INSIDE THE BATTERY ENCLOSURE AND ARE NOT SHOWN.
```

## LDS-80TT-110\_RevC\_Component\_Schedule.xlsx

[Open the file](inputs/LDS-80TT-110_RevC_Component_Schedule.xlsx) · Excel workbook, 8 KB

**Sheet: LDS-80TT-110**

| LARKSPUR DRIVE SYSTEMS   COMPONENT SCHEDULE LDS-80TT-110 REV C   06-30-26 |   |   |   |   |
|---|---|---|---|---|
| Ref | Description | Part number | Electrical data | Location |
| B1 | Motor encoder, quadrature, 64 ppr | LDS-3302 | 12 V, open collector A and B | Motor, drive end |
| B2 | Accelerator, dual potentiometer | LDS-3110 | 5 V supply. Signal 1: 15% of supply released, 85% at full travel. Signal 2: half of signal 1 | Pedal bracket |
| B3 | Temperature sensor, NTC | LDS-3121 | 10.0 kohm at 25 C, B 3435 K. 8.27 kohm at 30 C, 12.2 kohm at 20 C | Controller tray |
| BT1 | Traction battery, 25 cell LFP, 280 Ah | LDS-9080 | 80 V nominal | Center bay |
| BT2 | Auxiliary battery, AGM, 35 Ah | LDS-9012 | 12 V nominal | Under seat |
| D1, D2 | Diode, 3 A, 400 V | LDS-2204 | Forward drop 0.7 V | Fuse panel |
| E1-E4 | Turn lamp, incandescent, 21 W | LDS-4401 | 12 V | Front and rear |
| E5, E6 | Stop lamp, incandescent, 21 W | LDS-4402 | 12 V | Rear |
| E7, E8 | Work lamp, halogen, 55 W | LDS-4410 | 12 V | Cowl |
| E9, E10 | Tail lamp, incandescent, 5 W | LDS-4403 | 12 V | Rear |
| E11 | Beacon, LED, amber, strobe | LDS-4420 | 9-32 V, 0.4 A average | Seat post |
| F1-F12 | Blade fuse, ATO | LDS-21xx | Ratings on LDS-80TT-100 sheet 3 | Fuse panel |
| FU1 | Fuse, 355 A, 125 V DC | LDS-2180 |   | Battery enclosure |
| FU2 | Fuse, 10 A, 125 V DC | LDS-2162 |   | Controller tray |
| FU3 | Fuse, 20 A, 125 V DC | LDS-2163 |   | Controller tray |
| FU4 | Fuse, MIDI, 100 A | LDS-2140 | 32 V | Aux battery |
| FU5 | Fuse, 80 A, 125 V DC | LDS-2171 |   | Battery enclosure |
| H1 | Park brake indicator, LED with resistor | LDS-4450 | 12 V, 15 mA | Dash |
| HA1 | Reverse alarm, 97 dB(A) | LDS-4460 | 9-32 V, 0.3 A sounding. Input 10 kohm below 6 V (silent) | Rear frame |
| HN1 | Horn | LDS-4470 | 12 V, 4 A | Front frame |
| K1 | Relay, SPST N.O., 96 V DC contact, sealed | LDS-2310 | 12 V coil, 160 ohm, resistor suppressed (coil figure includes it) | Controller tray |
| K2 | Relay, SPDT, 30 A | LDS-2301 | 12 V coil, 90 ohm, resistor suppressed (coil figure includes it) | Fuse panel |
| K3 | Relay, SPDT, 30 A | LDS-2301 | 12 V coil, 90 ohm, resistor suppressed (coil figure includes it) | Fuse panel |
| KM1 | Main contactor, 400 A | LDS-2380 | 24 V coil, 26 ohm, no internal suppression | Controller tray |
| M1 | Traction motor, AC induction, 12 kW | LDS-3300 | 52 V RMS line to line | Drive axle |
| R1 | Precharge resistor, wirewound, 25 W | LDS-2420 | 1.00 kohm | Controller tray |
| R7 | Resistor plug, 0.5 W | LDS-2431 | 120 ohm | In harness at X7 |
| R8 | Resistor, 0.5 W | Part of S2 | 680 ohm | Seat switch |
| R9 | Resistor, 0.5 W | Part of S2 | 3.30 kohm | Seat switch |
| S1 | Key switch, OFF-ACC-RUN | LDS-2501 | Contact table on LDS-80TT-100 sheet 3 | Dash |
| S2 | Seat switch assembly | LDS-2510 | Contact closes with operator seated | Seat pan |
| S3 | Direction switch, F-N-R | LDS-2502 |   | Column |
| S4 | Turn switch, L-0-R | LDS-2503 |   | Column |
| S5 | Hazard switch, latching, 3 N.O. + 1 N.C. | LDS-2507 | 10 A each pole | Dash |
| S6 | Work light switch | LDS-2504 |   | Dash |
| S7 | Park brake lever switch | LDS-2511 |   | Lever bracket |
| S8 | Stop lamp switch | LDS-2512 |   | Brake pedal |
| S9 | Horn button | LDS-2505 |   | Dash |
| SD1 | Emergency disconnect, push to open, pull to reset | LDS-2390 | 400 A | Beside seat |
| U1 | Vehicle control unit | VCU-2410 | Doc. 7-2410-03, program 80TT-06 | Under dash |
| U2 | Motor controller | MC80-450 | Doc. 53-0080 | Controller tray |
| U3 | DC-DC converter | DX480-12 | LDS-80TT-115 | Controller tray |
| U4 | Battery management system | BM25-80-I-T | LDS-80TT-115 | Battery enclosure |
| U5 | Flasher, electronic, 3-terminal | LDS-4480 | 12 V, 90 flashes per minute, 50% duty, not load sensitive | Dash |
| XA1 | Outlet, 12 V | LDS-4490 |   | Dash |
| YB1 | Motor brake, spring applied | LDS-3350 | 24 V coil, 19 ohm, releases at 14 V, holds at 9 V | Motor, rear |

## LDS-80TT-140\_RevB\_Connectors.pdf

[Open the file](inputs/LDS-80TT-140_RevB_Connectors.pdf) · PDF, 12 KB

```
--- page 1 of 2 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
A
A
B
B
C
C
D
D
LARKSPUR DRIVE SYSTEMS  ROCKFORD, IL
80 V TOW TRACTOR CONVERSION KIT 80TT
SHEET TITLE
CAVITY LAYOUTS X1, X2, X4
DWG NO.
LDS-80TT-100
REV / SHEET
C      1 OF 2
DRAWN
G. COLEMAN  06-11-26
CHECKED
R. GOLDBERG  06-30-26
SCALE
NONE
SIZE
B
LDS-80TT-140
B      1 OF 2
DRAWN
G. COLEMAN  04-20-26
CHECKED
R. GOLDBERG  05-18-26
X1   VCU, 24-WAY
HEADER IS PART OF U1. HARNESS PLUG LDS-5524-P, TERMINAL LDS-T16, CAVITIES 21-24 SEALED WITH LDS-SP1
LATCH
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
VIEW: MATING FACE OF VCU HEADER, HARNESS PLUG REMOVED
X2   DASH INLINE, 18-WAY
CHASSIS HALF LDS-5618-P, DASH HALF LDS-5618-R, TERMINALS LDS-T14, CAVITIES 17, 18 SEALED
LATCH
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
VIEW: MATING FACE OF CHASSIS HARNESS HALF (X2P)
X4   BODY INLINE, 12-WAY
CHASSIS HALF LDS-5612-P, BODY HALF LDS-5612-R, TERMINALS LDS-T14, CAVITIES 11, 12 SEALED
LATCH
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
VIEW: MATING FACE OF CHASSIS HARNESS HALF (X4P)
NOTES
1.  CAVITY NUMBERS ARE MOLDED ON BOTH FACES OF EACH HOUSING BUT ARE NOT READABLE WITH THE SEAL FITTED.
2.  RETAIN TERMINAL POSITION ASSURANCE CLIPS WHEN A CAVITY IS RE-PINNED.
3.  VIEWS ARE NOT TO SCALE.

--- page 2 of 2 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
A
A
B
B
C
C
D
D
LARKSPUR DRIVE SYSTEMS  ROCKFORD, IL
80 V TOW TRACTOR CONVERSION KIT 80TT
SHEET TITLE
CAVITY LAYOUTS X3, X5, X6, X7, XC
DWG NO.
LDS-80TT-100
REV / SHEET
C      2 OF 2
DRAWN
G. COLEMAN  06-11-26
CHECKED
R. GOLDBERG  06-30-26
SCALE
NONE
SIZE
B
LDS-80TT-140
B      2 OF 2
DRAWN
G. COLEMAN  04-20-26
CHECKED
R. GOLDBERG  05-18-26
X3   MOTOR CONTROLLER, 35-WAY
HARNESS PLUG LDS-5735-P, TERMINAL LDS-T16. UNUSED CAVITIES SEALED
LATCH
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
VIEW: WIRE ENTRY SIDE OF HARNESS PLUG
X5   BMS, 8-WAY
HARNESS PLUG LDS-5508-P, CAVITIES 6-8 SEALED
LATCH
1
2
3
4
5
6
7
8
VIEW: WIRE ENTRY SIDE OF HARNESS PLUG
X6   DC-DC SIGNAL, 4-WAY
HARNESS PLUG LDS-5504-P, CAVITIES 3, 4 SEALED
LATCH
1
2
3
4
VIEW: WIRE ENTRY SIDE OF HARNESS PLUG
X7   DIAGNOSTIC RECEPTACLE, 9-PIN ROUND
A  GROUND
B  BATTERY
C  CAN H
D  CAN L
E TO J  NOT USED
CAVITY LETTERS ARE MOLDED BESIDE EACH TERMINAL, FRONT AND REAR
XC   CHARGE INLET
1  DC+   (2 AWG LUG)
2  DC-   (4/0 AWG LUG)
3  PROXIMITY FEED
4  PROXIMITY RETURN
CONTACT NUMBERS ARE MARKED ON THE REAR COVER
RELAY SOCKETS K1, K2, K3
TERMINALS 30, 85, 86, 87 (AND 87A ON K2) ARE MARKED ON THE SOCKET BODY
K1 IS THE SEALED 96 V CONTACT TYPE IN THE CONTROLLER TRAY
K2 AND K3 ARE ON THE FUSE PANEL
```

## MC80\_Manual\_Extract.pdf

[Open the file](inputs/MC80_Manual_Extract.pdf) · PDF, 4 KB

```
MC80 AC Motor Controller  Installation Manual  Doc. 53-0080 Rev D  Extract, sections 2 to 4
Page 1
MC80 AC Motor Controller
Extract from the installation manual supplied with the 80TT kit: sections 2 to 4.
2 Installation
2.1 Mounting. Mount the base plate to a flat metal surface. The base plate is isolated from all terminals, tested at 1500 V
AC. Torque studs to 10.2 N·m.
2.2 Battery circuit. The control electronics, the coil drivers and the encoder interface are all referenced to the B- stud. X3-7
is joined to the B- stud inside the controller. B- is not joined to the base plate.
2.3 Capacitor bank. The power stage has 12 000 µF across the B+ and B- studs with a 9.1 kΩ bleeder resistor permanently
in parallel. While the main contactor is open the power stage draws no other current through the B+ stud. The controller
accepts an external precharge resistor across the main contactor. The main contactor is closed only when the B+ stud is
above 70% of KSI voltage.
2.4 KSI. KSI (X3-1) powers the logic. The logic runs above 45 V and draws 25 to 40 mA. With KSI off, all drivers, the
encoder supply and the CAN transceiver are off.
3 Low-power connector X3
Pin
Name
Description
1
KSI
Logic supply input, 45 to 105 V
4
EM brake driver
Low-side coil driver to B-, PWM, 2 A
6
Main driver
Low-side coil driver to B-, PWM, 2 A
7
I/O ground
Return for encoder
13
Coil return
Cathode of the flyback diode of each coil driver. Connect to the positive side of the coils
21
CAN term H
See 3.3
22
CAN common
Reference of the isolated CAN interface. Connect to the ground used by the other CAN modules
23
CAN H
Isolated
26
Encoder supply
12.0 V ±5%, 100 mA, on whenever KSI is on
31
Encoder A
10 kΩ pull-up to encoder supply
32
Encoder B
10 kΩ pull-up to encoder supply
34
CAN term L
See 3.3
35
CAN L
Isolated
Others
Not used on 80TT
Seal cavity
3.1 Coil drivers. Each driver switches its pin to B- at 200 Hz. The pin is 0.2 V above B- while the driver conducts. When a
driver is commanded on it runs at the pull-in value for 1 s and then at the holding value. Pull-in and holding values are
parameters entered as duty cycle, in percent on-time, and are not corrected for battery voltage. Coil inductance must keep
the coil current continuous; the coils listed for the 80TT kit meet this.
3.2 Encoder. Use a quadrature encoder with open-collector outputs, 64 pulses per revolution, 50% duty.
3.3 CAN. The CAN interface is galvanically isolated from B- and from KSI. A 120 Ω resistor is fitted inside between X3-21
and X3-34. To put it on the bus, join X3-21 to X3-23 and X3-34 to X3-35 in the harness.
4 Operating sequence
Condition
Main driver
EM brake driver
KSI on, no run enable
Off
Off
Run enable received and B+ stud charged
On
Off
As above, plus traction enable and accelerator past 5% of travel
On
On, motor brake released
Accelerator released
On
Off when motor speed reaches zero
When run enable is withdrawn the controller ramps the motor to zero speed and then opens the main contactor after 1 s.
```

## MC80\_Parameters\_N22714.csv

[Open the file](inputs/MC80_Parameters_N22714.csv) · CSV table, 2 KB

| Programmer file | 80TT-06\_PROD.prm |   |   |
|---|---|---|---|
| Controller model | MC80-450 |   |   |
| Serial | N22714 |   |   |
| Software | OS 4.11 / VCL 80TT-06 |   |   |
| Exported | 2026-10-08 14:22 |   |   |
| Menu | Parameter | Value | Unit |
| Battery | Nominal voltage | 80 | V |
| Battery | Undervoltage cutback | 62 | V |
| Battery | Overvoltage cutback | 98 | V |
| Battery | KSI undervoltage trip | 45 | V |
| Speed | Max speed forward | 3600 | rpm |
| Speed | Max speed reverse | 2200 | rpm |
| Speed | Full accel rate HS | 3.5 | s |
| Speed | Full accel rate LS | 2.2 | s |
| Speed | Low accel rate | 6.0 | s |
| Speed | Neutral decel rate HS | 5.0 | s |
| Speed | Neutral decel rate LS | 5.0 | s |
| Speed | Full brake rate HS | 3.0 | s |
| Speed | Full brake rate LS | 3.0 | s |
| Speed | Kp | 30 | % |
| Speed | Ki LS | 15 | % |
| Speed | Ki HS | 5 | % |
| Current | Drive current limit | 100 | % |
| Current | Regen current limit | 60 | % |
| Current | Brake current limit | 80 | % |
| Current | Interlock brake current limit | 100 | % |
| Throttle | Source | CAN |   |
| Throttle | Deadband | 5 | % |
| Throttle | Map | 35 | % |
| Throttle | HPD/SRO enable | ON |   |
| Main contactor | Main enable | ON |   |
| Main contactor | Pull-in | 45 | % duty |
| Main contactor | Holding | 30 | % duty |
| Main contactor | Open delay | 1.0 | s |
| Main contactor | Weld check enable | OFF |   |
| Main contactor | DNC check enable | ON |   |
| Main contactor | Precharge source | EXTERNAL |   |
| EM brake | EM brake type | 2 |   |
| EM brake | Pull-in | 40 | % duty |
| EM brake | Holding | 20 | % duty |
| EM brake | Set speed threshold | 10 | rpm |
| EM brake | Release delay | 0.10 | s |
| EM brake | Set delay | 0.20 | s |
| EM brake | Torque preload delay | 0.15 | s |
| Driver 3 | Enable | OFF |   |
| Driver 3 | Pull-in | 100 | % duty |
| Driver 3 | Holding | 100 | % duty |
| Driver 4 | Enable | OFF |   |
| Driver 4 | Pull-in | 100 | % duty |
| Driver 4 | Holding | 80 | % duty |
| Encoder | Pulses per rev | 64 |   |
| Encoder | Swap A/B | OFF |   |
| Encoder | Fault detect enable | ON |   |
| Motor | Motor type | 37 |   |
| Motor | Temp sensor enable | OFF |   |
| Motor | Base speed | 1650 | rpm |
| Motor | Field weakening | 80 | % |
| CAN | Baud rate | 250 | kbit/s |
| CAN | Node ID | 0x26 |   |
| CAN | Heartbeat rate | 100 | ms |

… (2 more rows in the original file)

## VCU-2410\_IO\_Data.pdf

[Open the file](inputs/VCU-2410_IO_Data.pdf) · PDF, 4 KB

```
VCU-2410 I/O Data  Doc. 7-2410-03  Issue 5  February 2026
Page 1
VCU-2410 Vehicle Control Unit
Input and output data for harness designers. Supply 9 to 32 V DC. 24-way header.
1 Power states
The unit is awake while KEY SENSE (pin 2) is above 7.0 V. When KEY SENSE falls below 5.0 V the unit stores data and
goes to sleep within 10 s. No other pin wakes the unit. Asleep, it draws less than 1 mA from BATTERY; the 5 V supply, all
pull-up resistors, all outputs and the CAN transceiver are off. Pull-down resistors are passive and remain in circuit.
2 Pin table
Pin
Function as configured for 80TT
Type
Circuit data
1
Battery
Supply
Permanent supply. Pull-up rail for digital inputs.
2
Key sense / wake
Digital in, active high
22 kΩ to ground
3, 4
Ground
Supply return
Joined inside the unit
5, 6
CAN H, CAN L
CAN 2.0B, 250 kbit/s
120 Ω fitted between pins 5 and 6, all units. Recessive
level 2.5 V. Average at typical bus load: pin 5 about 2.6
V, pin 6 about 2.4 V
7
5 V sensor supply
Output
5.00 V ±1%, 100 mA max
8
Sensor ground
Return
Joined to pins 3 and 4 inside the unit
9, 10
Pedal 1, pedal 2
Analog in
220 kΩ to ground
11
Seat
Analog in
2.20 kΩ pull-up to internal 5.00 V
12
Tray temperature
Analog in
2.20 kΩ pull-up to internal 5.00 V
13
Park brake
Digital in, active low
4.7 kΩ pull-up to pin 1
14
Forward
Digital in, active high
10 kΩ to ground
15
Reverse
Digital in, active high
10 kΩ to ground
16
Charger present
Digital in, active high
10 kΩ to ground
17
Stop switch
Digital in, active high
10 kΩ to ground
18
Work light switch
Digital in, active low
4.7 kΩ pull-up to pin 1
19
Work light relay
Low-side output, 1 A
On: 0.2 V typical at relay load. Off: open
20
Reverse alarm
High-side output, 2.5 A
On: pin 1 less 0.1 V. Off, unit awake: see section 3
21-24
Not used
3 High-side output diagnostics
To detect an open load, each high-side output has a 47 kΩ resistor from pin 1 to the output pin that is switched in whenever
the unit is awake and the output is commanded off. The unit reports an open load when the output pin is above 80% of the
pin 1 voltage for 2 s in this condition. The resistor is out of circuit when the output is on and when the unit is asleep.
4 Input thresholds
Active-high digital inputs: on above 7.0 V, off below 4.0 V. Active-low digital inputs: on below 2.0 V, off above 5.0 V. Pedal
inputs: valid range 0.25 V to 4.75 V; pedal 2 must track at half of pedal 1 within 0.20 V.
5 Application logic, program 80TT-06
Output
Commanded on when
Work light relay
Work light switch on
Reverse alarm
Reverse input on
Traction enable (CAN message)
Seat occupied, one direction input on, park brake released, charger not present
Run enable for main contactor (CAN message)
Seat occupied and charger not present
```
