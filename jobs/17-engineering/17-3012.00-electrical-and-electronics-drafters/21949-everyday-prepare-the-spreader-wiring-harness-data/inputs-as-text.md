# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 90-4410-DL\_RevC\_device\_list.xlsx

[Open the file](inputs/90-4410-DL_RevC_device_list.xlsx) · Excel workbook, 8 KB

**Sheet: Device list**

| Kankakee Valley Truck Equipment, Inc.   Device list 90-4410-DL, KV-9 spreader |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rev C   2026-11-19   Prepared G. Moreno   Checked A. Contreras   Reads with schematic 90-4410 Rev C |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Device | Harness | Device side connector | Ways | Contact size | Contacts in device side | Supply (V) | Rated load (A) | Circuit protection (A) | Max drop in W2, feed plus return (V) | Remarks |
| J1 | Cab bulkhead, controls | W1 | Receptacle, bulkhead, DT pattern, sealed, key A | 12 | 16 | Pins |   |   |   |   | Mates with P1 on W2 |
| J2 | Cab bulkhead, power | W1 | Receptacle, bulkhead, DTP pattern, sealed | 4 | 12 | Pins |   |   |   |   | Mates with P2 on W2 |
| J3 | Cab bulkhead, lighting | W1 | Receptacle, bulkhead, DT pattern, sealed | 4 | 16 | Pins |   |   |   |   | Mates with P3 on W2 |
| A1 | Spreader controller | W1 | Header, 24 way | 24 | 20 | Pins | 12 | 0.4 | 5 |   | In cab |
| A2 | Operator keypad | W1 | Receptacle, M12 | 5 | M12 | Pins | 12 | 0.1 |   |   | In cab |
| Y1 | Conveyor valve coil, proportional | W2 | Receptacle molded on coil, DT pattern, sealed | 2 | 16 | Pins | 12 | 1.5 | 3 | 0.36 | PWM. Twisted pair |
| Y2 | Spinner valve coil, proportional | W2 | Receptacle molded on coil, DT pattern, sealed | 2 | 16 | Pins | 12 | 1.5 | 3 | 0.36 | PWM. Twisted pair |
| B1 | Conveyor speed sensor, Hall | W2 | Receptacle on 6 in pigtail, DT pattern, sealed | 3 | 16 | Pins | 8 | 0.02 | 0.5 | 0.16 |   |
| B2 | Spinner speed sensor, Hall | W2 | Receptacle on 6 in pigtail, DT pattern, sealed | 3 | 16 | Pins | 8 | 0.02 | 0.5 | 0.16 |   |
| B3 | Hopper low sensor, inductive paddle | W2 | Receptacle on 6 in pigtail, DT pattern, sealed | 3 | 16 | Pins | 8 | 0.02 | 0.5 | 0.16 | Added at Rev B |
| S1 | Tank low level float switch | W2 | Receptacle on 10 in pigtail, DT pattern, sealed | 2 | 16 | Pins | 8 | 0.005 | 0.5 | 0.16 | Returns to sensor ground |
| M1 | Pre-wet pump, 12 V diaphragm | W2 | Receptacle on pigtail, DTP pattern, sealed | 2 | 12 | Pins | 12 | 9 | 15 | 0.6 |   |
| M2 | Hopper vibrator, 12 V | W2 | Receptacle on pigtail, DTP pattern, sealed | 2 | 12 | Pins | 12 | 14 | 25 | 0.6 | May run with all other loads on |
| E1 | Spinner work light, LED | W2 | Receptacle on lamp body, DT pattern, sealed | 2 | 16 | Pins | 12 | 2.2 | 10 | 0.72 | Protection shared with E2 |
| E2 | Hopper work light, LED | W2 | Receptacle on lamp body, DT pattern, sealed | 2 | 16 | Pins | 12 | 2.2 | 10 | 0.72 | Protection shared with E1 |
| E3 | Strobe, amber, LH | W2 | Plug on 12 in pigtail, DT pattern, sealed | 3 | 16 | Sockets | 12 | 1.2 | 10 | 0.72 | Protection shared with E4. Sync 10 mA max |
| E4 | Strobe, amber, RH | W2 | Plug on 12 in pigtail, DT pattern, sealed | 3 | 16 | Sockets | 12 | 1.2 | 10 | 0.72 | Protection shared with E3. Sync 10 mA max |
| E5 | Rear camera | Option | Camera cable, M12 | 4 | M12 | Pins | 12 | 0.3 |   |   | Dealer option. Own cable, not part of W2 |
| Pigtail lengths are part of the device and are already reflected in the point coordinates on 90-4415. |   |   |   |   |   |   |   |   |   |   |   |
| No drop limit applies to signal wires or to strobe sync. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pin functions**

| Kankakee Valley Truck Equipment, Inc.   Device list 90-4410-DL, KV-9 spreader |   |   |
|---|---|---|
| Rev C   2026-11-19   Prepared G. Moreno   Checked A. Contreras   Reads with schematic 90-4410 Rev C |   |   |
| Ref | Cavity | Function |
| Y1 | 1 | PWM |
| Y1 | 2 | Return |
| Y2 | 1 | PWM |
| Y2 | 2 | Return |
| B1 | A | +8 V |
| B1 | B | 0 V |
| B1 | C | Signal |
| B2 | A | +8 V |
| B2 | B | 0 V |
| B2 | C | Signal |
| B3 | A | +8 V |
| B3 | B | 0 V |
| B3 | C | Signal |
| S1 | 1 | Switch |
| S1 | 2 | Common |
| M1 | 1 | +12 V |
| M1 | 2 | Negative |
| M2 | 1 | +12 V |
| M2 | 2 | Negative |
| E1 | 1 | +12 V |
| E1 | 2 | Negative |
| E2 | 1 | +12 V |
| E2 | 2 | Negative |
| E3 | A | +12 V |
| E3 | B | 0 V |
| E3 | C | Sync |
| E4 | A | +12 V |
| E4 | B | 0 V |
| E4 | C | Sync |

## 90-4410\_RevC\_schematic.pdf

[Open the file](inputs/90-4410_RevC_schematic.pdf) · PDF, 11 KB

```
--- page 1 of 2 ---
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
D
D
C
C
B
B
A
A
KANKAKEE VALLEY
TRUCK EQUIPMENT, INC.
BRADLEY, ILLINOIS
UNITS: INCHES, AWG
KV-9 V-BOX SPREADER
ELECTRICAL SCHEMATIC
POWER AND LIGHTING
DRAWN G. MORENO
CHECKED A. CONTRERAS
2026-11-19
DWG NO.
REV
SCALE NONE
90-4410
C
SHEET 1 OF 2
REV   DESCRIPTION
DATE
BY
A
RELEASED FOR PROTOTYPE
2026-08-14
GM
B
B3 HOPPER LOW SENSOR ADDED
2026-10-05
GM
C
STROBE SYNC WIRE 305 ADDED; F4 WAS 15A
2026-11-19
GM
CAB HARNESS W1 (REFERENCE, BY KVT)
REAR HARNESS W2  (90-4420)
CAB BULKHEAD
+12V BATTERY BUS
F1  25A
K1 VIBRATOR
F2  15A
K2 PRE-WET PUMP
F3  10A
K3 WORK LIGHTS
F4  10A
K4 STROBES
CHASSIS GROUND STUD G1
1
2
3
4
J2
P2
1
2
3
4
J3
P3
201  RED
202  BLK
203  RED/WHT
204  BLK
SP1
SP2
SP3
SP4
301A  WHT
302A  BLK
303A  PNK
304A  BLK
301B  WHT
302B  BLK
301C  WHT
302C  BLK
303B  PNK
304B  BLK
303C  PNK
304C  BLK
305  GRN/WHT
M
M2
VIBRATOR MOTOR
14.0 A
M
M1
PRE-WET PUMP
9.0 A
E1
SPINNER WORK LIGHT, LED
2.2 A
E2
HOPPER WORK LIGHT, LED
2.2 A
+12V
0V
SYNC
E3
STROBE, AMBER, LH
1.2 A
+12V
0V
SYNC
E4
STROBE, AMBER, RH
1.2 A
1
2
M2
1
2
M1
1
2
E1
1
2
E2
A
B
C
E3
A
B
C
E4
NOTES
1.  SYSTEM 12 VDC NOMINAL, NEGATIVE GROUND.  CURRENTS SHOWN ARE RATED LOAD PER DEVICE.
2.  W2 CONDUCTOR SIZES ARE NOT SHOWN. TO BE ESTABLISHED BY THE HARNESS MANUFACTURER.
3.  CONDUCTORS CONNECT ONLY AT DOTS.  SP = SPLICE WITHIN HARNESS W2. FOR SPLICE LOCATIONS SEE 90-4415.
4.  J = CAB BULKHEAD RECEPTACLE ON W1.  P = MATING CONNECTOR ON W2.
5.  DEVICE CONNECTOR PARTICULARS: SEE W2 DEVICE LIST, 90-4410-DL.

--- page 2 of 2 ---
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
D
D
C
C
B
B
A
A
KANKAKEE VALLEY
TRUCK EQUIPMENT, INC.
BRADLEY, ILLINOIS
UNITS: INCHES, AWG
KV-9 V-BOX SPREADER
ELECTRICAL SCHEMATIC
CONTROLS AND SENSORS
DRAWN G. MORENO
CHECKED A. CONTRERAS
2026-11-19
DWG NO.
REV
SCALE NONE
90-4410
C
SHEET 2 OF 2
CAB HARNESS W1 (REFERENCE, BY KVT)
REAR HARNESS W2  (90-4420)
CAB BULKHEAD
A1
SPREADER
CONTROLLER
(IN CAB)
CONV PWM
CONV RTN
SPIN PWM
SPIN RTN
+8V SENS
SENS GND
CONV SPD
SPIN SPD
HOPPER LOW
TANK LOW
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
J1
P1
P1-11, P1-12 SPARE
101  YEL
102  BRN
103  YEL/BLK
104  BRN/BLK
107  GRN
108  BLU
109  PPL
110  GRY
105A  ORG
106A  BLK/WHT
SP5
SP6
105B  ORG
106B  BLK/WHT
105C  ORG
106C  BLK/WHT
105D  ORG
106D  BLK/WHT
106E  BLK/WHT
TWISTED PAIR
TWISTED PAIR
Y1
CONVEYOR VALVE, PROPORTIONAL
1.5 A
Y2
SPINNER VALVE, PROPORTIONAL
1.5 A
+8V
0V
SIG
B1
CONVEYOR SPEED, HALL
20 mA
+8V
0V
SIG
B2
SPINNER SPEED, HALL
20 mA
+8V
0V
SIG
B3
HOPPER LOW, PROXIMITY
20 mA
S1
TANK LOW LEVEL FLOAT SWITCH
5 mA
1
2
Y1
1
2
Y2
A
B
C
B1
A
B
C
B2
A
B
C
B3
1
2
S1
NOTES
1.  SEE SHEET 1 FOR GENERAL NOTES.
2.  A1 VALVE OUTPUTS ARE ELECTRONICALLY LIMITED TO 3 A. +8V SENSOR SUPPLY IS LIMITED TO 0.5 A.
3.  SP5 JOINS FOUR CONDUCTORS (105A TO 105D).  SP6 JOINS FIVE CONDUCTORS (106A TO 106E).
     SMALL DOTS BELOW SP5 AND SP6 SHOW THE SAME SPLICE, NOT ADDITIONAL SPLICES.
```

## 90-4415\_RevB\_W2\_routing.pdf

[Open the file](inputs/90-4415_RevB_W2_routing.pdf) · PDF, 14 KB

```
--- page 1 of 3 ---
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
D
D
C
C
B
B
A
A
KANKAKEE VALLEY
TRUCK EQUIPMENT, INC.
BRADLEY, ILLINOIS
UNITS: INCHES, AWG
KV-9 V-BOX SPREADER
HARNESS W2 ROUTING
PLAN VIEW
DRAWN G. MORENO
CHECKED A. CONTRERAS
2026-11-23
DWG NO.
REV
SCALE 1:13
90-4415
B
SHEET 1 OF 3
REV   DESCRIPTION
DATE
BY
A
RELEASED FOR PROTOTYPE
2026-09-02
GM
B
B3 BRANCH AND SPLICE TABLE ADDED
2026-11-23
GM
HOPPER
CAB BULKHEAD PLATE
PRE-WET TANK
SPINNER
FRAME RAIL
CL CHASSIS
REAR HEADER TUBE
P1
P2
P3
N1
N2
N3
N4
N5
N6
M1
S1
M2
B3
B1
Y1
Y2
E3
E2
B2
E1
E4
0.0
6.0
30.0
42.0
84.0
96.0
140.0
144.0
150.0
158.0
160.0
164.0
170.0
176.0
X
40.0 RH
8.0 RH
4.0 RH
0.0 CL
12.0 LH
16.0 LH
20.0 LH
22.0 LH
28.0 LH
30.0 LH
34.0 LH
40.0 LH
44.0 LH
Y
PLAN VIEW. DIMENSIONS ARE ORDINATE FROM REAR FACE OF CAB BULKHEAD PLATE (X) AND CHASSIS CENTERLINE (Y).
WHERE NODES SHARE A LOCATION IN THIS VIEW THEY ARE SEPARATED IN ELEVATION, SHEET 2. COORDINATES ARE TABULATED ON SHEET 3.

--- page 2 of 3 ---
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
D
D
C
C
B
B
A
A
KANKAKEE VALLEY
TRUCK EQUIPMENT, INC.
BRADLEY, ILLINOIS
UNITS: INCHES, AWG
KV-9 V-BOX SPREADER
HARNESS W2 ROUTING
LEFT SIDE ELEVATION
DRAWN G. MORENO
CHECKED A. CONTRERAS
2026-11-23
DWG NO.
REV
SCALE 1:13
90-4415
B
SHEET 2 OF 3
CAB BULKHEAD PLATE
HOPPER
PRE-WET TANK
TOP OF CHASSIS FRAME
SPINNER
P1
P2
P3
N1
N2
N3
N4
N5
N6
M1
S1
M2
B3
B1
Y1
Y2
E3
E2
B2
E1
E4
0.0
6.0
30.0
42.0
84.0
96.0
140.0
144.0
150.0
158.0
160.0
164.0
170.0
176.0
X
4.0
6.0
8.0
10.0
18.0
22.0
26.0
30.0
40.0
44.0
60.0
66.0
Z
ELEVATION FROM LEFT SIDE. X FROM REAR FACE OF CAB BULKHEAD PLATE, Z FROM TOP OF CHASSIS FRAME.
N5 AND N6 COINCIDE IN THIS VIEW, AS DO E3 AND E4.

--- page 3 of 3 ---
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
D
D
C
C
B
B
A
A
KANKAKEE VALLEY
TRUCK EQUIPMENT, INC.
BRADLEY, ILLINOIS
UNITS: INCHES, AWG
KV-9 V-BOX SPREADER
HARNESS W2 ROUTING
COORDINATES AND NOTES
DRAWN G. MORENO
CHECKED A. CONTRERAS
2026-11-23
DWG NO.
REV
SCALE NONE
90-4415
B
SHEET 3 OF 3
HARNESS POINT COORDINATES (INCHES)   Y NEGATIVE = LEFT HAND
POINT
LOCATION
X
Y
Z
ROUTED FROM
P1
Bulkhead, controls
0.0
-20.0
30.0
N1
P2
Bulkhead, power
0.0
-16.0
30.0
N1
P3
Bulkhead, lighting
0.0
-12.0
30.0
N1
N1
Breakout behind bulkhead
6.0
-16.0
18.0
-
N2
Breakout, pre-wet
30.0
-34.0
18.0
N1
M1
Pre-wet pump
30.0
-44.0
8.0
N2
S1
Tank low float switch
42.0
-44.0
26.0
N2
N3
Breakout, mid hopper
84.0
-34.0
18.0
N2
M2
Vibrator
84.0
-22.0
30.0
N3
B3
Hopper low sensor
96.0
-34.0
44.0
N3
N4
Breakout, rear left sill
150.0
-34.0
18.0
N3
B1
Conveyor speed sensor
158.0
-20.0
10.0
N4
Y1
Conveyor valve
140.0
-28.0
6.0
N4
Y2
Spinner valve
144.0
-28.0
6.0
N4
N5
Breakout, rear left post
164.0
-34.0
40.0
N4
E2
Hopper work light
160.0
-30.0
60.0
N5
E3
Strobe LH
164.0
-40.0
66.0
N5
N6
Breakout, rear header
164.0
0.0
40.0
N5
B2
Spinner speed sensor
176.0
4.0
4.0
N6
E1
Spinner work light
170.0
8.0
22.0
N6
E4
Strobe RH
164.0
40.0
66.0
N6
SPLICE LOCATIONS
SPLICE
AT NODE
FUNCTION
SP1
N5
Work light feed
SP2
N5
Work light return
SP3
N5
Strobe feed
SP4
N5
Strobe return
SP5
N3
Sensor +8V
SP6
N3
Sensor ground
NOTES
1.  HARNESS FOLLOWS STRUCTURE. EVERY RUN BETWEEN POINTS IS MADE UP OF LEGS PARALLEL TO THE X, Y AND Z AXES,
     SO ROUTE LENGTH BETWEEN TWO POINTS IS THE SUM OF THE X, Y AND Z OFFSETS.  NO ALLOWANCES ARE INCLUDED.
2.  BREAKOUT NODES ARE CLAMPED TO STRUCTURE. CLAMPS AND GROMMETS ARE SUPPLIED AND FITTED BY KVT.
3.  CONVEYOR DRIVE CLEARANCE: WORST CASE ACCUMULATED SLACK IN THE TRUNK, N1 TO N4, NOT TO EXCEED 12.0 IN.
4.  RUN N5 TO N6 PASSES THROUGH A GROMMET IN THE REAR HEADER TUBE. GROMMET BORE 0.875 IN.
     GROMMET IS SPLIT AND IS FITTED OVER THE FINISHED HARNESS.
5.  W2 AMBIENT: -40 TO +140 DEG F. EXPOSED TO BRINE, ROAD SALT AND PRESSURE WASHING.
6.  REAR CAMERA E5 IS A DEALER OPTION ON ITS OWN CABLE AND IS NOT PART OF W2.
```

## FI-STD-014\_RevG\_harness\_drafting\_data.pdf

[Open the file](inputs/FI-STD-014_RevG_harness_drafting_data.pdf) · PDF, 65 KB

```
--- page 1 of 3 ---
Fulton Interconnect Co., Chicago, Illinois
FI-STD-014
Rev G
FI-STD-014   Harness Drafting Data
Sealed harnesses for vehicles and mobile equipment, 12 and 24 VDC
1. Purpose
This standard sets how a customer schematic and routing information are turned into the data from which a 
harness drawing and form board are drawn. The result is the harness data sheet described in section 10. The data 
sheet is approved by the customer before drawing starts.
2. Segment lengths
2.1 A segment is the harness between two nodes, or between a node and the rear face of a connector. Splices do 
not create segments.
2.2 Segment length = route length x 1.03, plus a service loop where the segment ends at a connector: 3.0 in for 
size 16 connectors, 4.0 in for size 12 connectors. Round up to the next 0.5 in.
2.3 Segment tolerances are plus only, so that a harness is never short.
Segment length (in)
Tolerance (in)
Up to 12.0
+0.5 / -0
Over 12.0 to 36.0
+1.0 / -0
Over 36.0 to 72.0
+1.5 / -0
Over 72.0
+2.0 / -0
2.4 Accumulated slack over a run of segments = the sum of the segment lengths at upper tolerance, less the sum 
of their route lengths. Check it wherever the customer gives a limit.
3. Wire cut lengths
3.1 Cut length = the sum of the segment lengths the wire passes through, multiplied by 1.05 if the wire is in a 
twisted pair, plus 1.5 in for each end at a contact and 1.0 in for each end at a splice. Round up to the next 0.5 in, 
once, at the end.
3.2 For length purposes a splice lies at the center of its node. Assembly staggers adjacent splices on the board; 
the splice allowance covers this.
Cut length (in)
Tolerance (in)
Up to 24.0
+0.25 / -0
Over 24.0 to 72.0
+0.5 / -0
Over 72.0
+1.0 / -0
3.3 Twisted pairs have a lay of 1.5 to 2.0 in and are twisted to within 3 in of the connector.
4. Conductor size
4.1 Use GXL wire. Every wire in a load circuit, feed and return, on both sides of any splice, is the same size. That 
size is the smallest which meets all of the following.
(a) Not smaller than 18 AWG.
(b) Circuit protection does not exceed the table value for the wire.
(c) Continuous current in the most heavily loaded wire of the circuit, with all devices on, does not exceed the 
table value.
(d) Voltage drop at every device is within the customer limit.
Approved F. Ramirez, Engineering      Effective 2026-06-01      Page 1

--- page 2 of 3 ---
Fulton Interconnect Co., Chicago, Illinois
FI-STD-014
Rev G
(e) The wire is within the range of a contact for the cavity size at each end, and the current is within the 
contact rating.
(f) The nominal insulation OD is within the seal range of the cavity at each end.
AWG
Max circuit protection (A)
Max continuous current in loom 
(A)
18
10
7
16
15
10
14
20
15
12
30
20
10
40
30
8
60
45
4.2 Voltage drop is worked on cut lengths, feed plus return, at rated load with all devices on, and with conductor 
resistance corrected to 80 C: R80 = R20 x (1 + 0.00393 x 60). Where devices share a splice, the common wire 
carries the sum of their currents. Contact and splice resistance is neglected.
4.3 Signal and sync wires are 18 AWG.
5. Bundle diameter and loom
5.1 Bundle diameter = 1.25 x the square root of the sum of the squares of the nominal insulation ODs of the wires 
in the segment. The two wires of a twisted pair count as two wires. Splices are ignored.
5.2 Use the smallest loom in the library whose maximum bundle diameter is not exceeded. Every segment is 
covered.
5.3 Loom stops 1.0 in short of a connector. Loom cut length = segment length, less 1.0 in if the segment ends at a 
connector. Loom cut tolerance is +0 / -0.5 in.
6. Connectors and contacts
6.1 The harness connector is the mate of the device side connector. Plugs carry sockets and receptacles carry 
pins.
6.2 Each connector has its secondary lock. Unused cavities are closed with sealing plugs.
7. Splices
7.1 Choose the splice by the total circular mil area of all the conductors in it. Each splice has its adhesive lined 
shrink tube.
8. Labels
8.1 One branch label per connector, marked with the connector reference, 3.0 in from the connector, sized to the 
loom on that segment. One harness identification label on the trunk, 12.0 in from the first node.
8.2 Every wire is printed with its wire number within 2 in of each end.
9. Parts list quantities
9.1 Quantities are net, for one harness, without scrap. Wire is totaled in feet to one decimal by part number. Loom 
is totaled in feet to one decimal by size.
Approved F. Ramirez, Engineering      Effective 2026-06-01      Page 2

--- page 3 of 3 ---
Fulton Interconnect Co., Chicago, Illinois
FI-STD-014
Rev G
10. Harness data sheet
The data sheet is one Excel workbook. It carries the harness number, the customer drawing numbers and 
revisions worked from, the revision of this standard, and prepared by and date. It contains:
A. Segment schedule: from, to, route length, segment length, tolerance, wires in the segment, bundle 
diameter, loom part number, loom OD and loom cut length.
B. Wire schedule: wire number, color, size, wire part number, from and to with cavity, cut length, tolerance, 
and for each end the contact or splice and strip length. Twisted pairs are identified.
C. Connector schedule: for each connector the part number, secondary lock, what it mates with, and every 
cavity with its wire, contact and function, or sealing plug.
D. Splice schedule: location, wires joined, total area, splice and shrink tube part numbers.
E. Parts list.
F. Design verification: the conductor size calculation for each circuit, showing what governs the size, and the 
result against each customer limit.
Revision record
Rev
Date
Change
E
2023-03-13
Plus only segment tolerances
F
2025-01-20
Loom table moved to component 
library
G
2026-06-01
Seal range check added at 4.1(f); 
design verification added to data 
sheet
Approved F. Ramirez, Engineering      Effective 2026-06-01      Page 3
```

## FI\_component\_library\_extract\_26-11.xlsx

[Open the file](inputs/FI_component_library_extract_26-11.xlsx) · Excel workbook, 13 KB

**Sheet: Connectors**

| Fulton Interconnect Co.   Component library extract, sealed vehicle harness |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Issued 2026-11-30   Library release 26.11   Use with FI-STD-014 Rev G |   |   |   |   |   |   |
| Part no. | Description | Accepts contacts | Ways | Cavity size | Secondary lock part no. | Note |
| FC16-02-PS | Plug, 2 way, DT pattern | Sockets | 2 | 16 | FL16-02-PS |   |
| FC16-02-RP | Receptacle, inline, 2 way, DT pattern | Pins | 2 | 16 | FL16-02-RP |   |
| FC16-03-PS | Plug, 3 way, DT pattern | Sockets | 3 | 16 | FL16-03-PS |   |
| FC16-03-RP | Receptacle, inline, 3 way, DT pattern | Pins | 3 | 16 | FL16-03-RP |   |
| FC16-04-PS | Plug, 4 way, DT pattern | Sockets | 4 | 16 | FL16-04-PS |   |
| FC16-04-RP | Receptacle, inline, 4 way, DT pattern | Pins | 4 | 16 | FL16-04-RP |   |
| FC16-06-PS | Plug, 6 way, DT pattern | Sockets | 6 | 16 | FL16-06-PS |   |
| FC16-06-RP | Receptacle, inline, 6 way, DT pattern | Pins | 6 | 16 | FL16-06-RP |   |
| FC16-08-PS | Plug, 8 way, DT pattern | Sockets | 8 | 16 | FL16-08-PS |   |
| FC16-08-RP | Receptacle, inline, 8 way, DT pattern | Pins | 8 | 16 | FL16-08-RP |   |
| FC16-12-PS-A | Plug, 12 way, DT pattern | Sockets | 12 | 16 | FL16-12-PS | Key A |
| FC16-12-RP-A | Receptacle, inline, 12 way, DT pattern | Pins | 12 | 16 | FL16-12-RP | Key A |
| FC16-12-PS-B | Plug, 12 way, DT pattern | Sockets | 12 | 16 | FL16-12-PS | Key B |
| FC16-12-RP-B | Receptacle, inline, 12 way, DT pattern | Pins | 12 | 16 | FL16-12-RP | Key B |
| FC12-02-PS | Plug, 2 way, DTP pattern | Sockets | 2 | 12 | FL12-02-PS |   |
| FC12-02-RP | Receptacle, inline, 2 way, DTP pattern | Pins | 2 | 12 | FL12-02-RP |   |
| FC12-04-PS | Plug, 4 way, DTP pattern | Sockets | 4 | 12 | FL12-04-PS |   |
| FC12-04-RP | Receptacle, inline, 4 way, DTP pattern | Pins | 4 | 12 | FL12-04-RP |   |
| Order one secondary lock with each connector. Connector bodies include the wire seal grommet and interface seal. |   |   |   |   |   |   |

**Sheet: Contacts**

| Fulton Interconnect Co.   Component library extract, sealed vehicle harness |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Issued 2026-11-30   Library release 26.11   Use with FI-STD-014 Rev G |   |   |   |   |   |   |
| Part no. | Description | Cavity size | Wire range (AWG) | Rating (A) | Wire strip length (in) | Type |
| FT16-S-2016 | Socket, size 16, solid, crimp | 16 | 20 to 16 | 13 | 0.25 to 0.31 | Socket |
| FT16-S-14 | Socket, size 16, solid, crimp | 16 | 14 | 13 | 0.25 to 0.31 | Socket |
| FT16-P-2016 | Pin, size 16, solid, crimp | 16 | 20 to 16 | 13 | 0.25 to 0.31 | Pin |
| FT16-P-14 | Pin, size 16, solid, crimp | 16 | 14 | 13 | 0.25 to 0.31 | Pin |
| FT12-S-1412 | Socket, size 12, solid, crimp | 12 | 14 to 12 | 25 | 0.22 to 0.28 | Socket |
| FT12-S-10 | Socket, size 12, solid, crimp | 12 | 10 | 25 | 0.22 to 0.28 | Socket |
| FT12-P-1412 | Pin, size 12, solid, crimp | 12 | 14 to 12 | 25 | 0.22 to 0.28 | Pin |
| FT12-P-10 | Pin, size 12, solid, crimp | 12 | 10 | 25 | 0.22 to 0.28 | Pin |

**Sheet: Cavity seals**

| Fulton Interconnect Co.   Component library extract, sealed vehicle harness |   |   |   |
|---|---|---|---|
| Issued 2026-11-30   Library release 26.11   Use with FI-STD-014 Rev G |   |   |   |
| Cavity size | Seal range, wire insulation OD min (in) | Seal range, wire insulation OD max (in) | Sealing plug for unused cavity |
| 16 | 0.088 | 0.145 | FS16-PLUG |
| 12 | 0.134 | 0.195 | FS12-PLUG |

**Sheet: Wire GXL**

| Fulton Interconnect Co.   Component library extract, sealed vehicle harness |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Issued 2026-11-30   Library release 26.11   Use with FI-STD-014 Rev G |   |   |   |   |   |   |
| Part no. prefix | AWG | Stranding | Nominal insulation OD (in) | Resistance at 20 C (ohm per 1000 ft) | Conductor area (circular mils) | Stocked colors |
| GXL18- | 18 | 16/30 | 0.097 | 6.6 | 1608 | All solid colors, all stripes |
| GXL16- | 16 | 19/29 | 0.106 | 4.4 | 2426 | All solid colors, all stripes |
| GXL14- | 14 | 19/27 | 0.12 | 2.8 | 3831 | All solid colors, all stripes |
| GXL12- | 12 | 19/25 | 0.139 | 1.75 | 6088 | All solid colors, all stripes |
| GXL10- | 10 | 19/23 | 0.165 | 1.1 | 9702 | BLK, RED |
| GXL8- | 8 | 19/21 | 0.199 | 0.69 | 16420 | BLK, RED |
| Part no. is the prefix followed by the color code, for example GXL18-ORG or GXL16-YEL/BLK. |   |   |   |   |   |   |
| Color codes: BLK RED WHT BLU GRN YEL ORG BRN PPL GRY PNK TAN. Stripe color follows the slash. |   |   |   |   |   |   |

**Sheet: Loom**

| Fulton Interconnect Co.   Component library extract, sealed vehicle harness |   |   |   |   |
|---|---|---|---|---|
| Issued 2026-11-30   Library release 26.11   Use with FI-STD-014 Rev G |   |   |   |   |
| Part no. | Nominal size (in) | Max bundle diameter (in) | Outside diameter (in) | Description |
| FLM-025 | 1/4 | 0.23 | 0.39 | Convoluted loom, split, nylon, black |
| FLM-038 | 3/8 | 0.36 | 0.52 | Convoluted loom, split, nylon, black |
| FLM-050 | 1/2 | 0.5 | 0.67 | Convoluted loom, split, nylon, black |
| FLM-062 | 5/8 | 0.64 | 0.82 | Convoluted loom, split, nylon, black |
| FLM-075 | 3/4 | 0.75 | 0.95 | Convoluted loom, split, nylon, black |
| FLM-100 | 1 | 1 | 1.24 | Convoluted loom, split, nylon, black |
| Breakout and end tape FTP-75 is a floor stock item and is not scheduled. |   |   |   |   |

**Sheet: Splices**

| Fulton Interconnect Co.   Component library extract, sealed vehicle harness |   |   |   |   |
|---|---|---|---|---|
| Issued 2026-11-30   Library release 26.11   Use with FI-STD-014 Rev G |   |   |   |   |
| Splice part no. | Total conductor area, min (circular mils) | Total conductor area, max (circular mils) | Adhesive lined shrink tube part no. | Wire strip length (in) |
| FSP-A | 3000 | 7000 | FHS-A | 0.34 to 0.40 |
| FSP-B | 7001 | 10000 | FHS-B | 0.34 to 0.40 |
| FSP-C | 10001 | 20000 | FHS-C | 0.44 to 0.50 |
| Order one shrink tube with each splice. |   |   |   |   |

**Sheet: Labels**

| Fulton Interconnect Co.   Component library extract, sealed vehicle harness |   |   |
|---|---|---|
| Issued 2026-11-30   Library release 26.11   Use with FI-STD-014 Rev G |   |   |
| Part no. | Use | Fits loom OD (in) |
| FLB-H | Harness identification, one per harness | All |
| FLB-S | Branch label, small | Up to 0.55 |
| FLB-L | Branch label, large | Over 0.55 to 1.30 |
