# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 7240-ICD\_interface\_RevD.pdf

[Open the file](inputs/7240-ICD_interface_RevD.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
7240-ICD Rev D    Cinder Mesa Flight Test, Inc.    Proprietary
Page 1
7240-ICD Wing Pod Telemetry System
Interface Control Document, Revision D, 14 April 2026
Prepared: O. Gordon    Approved: K. Kowalski
1. Scope
This document defines the equipment-side electrical interfaces that harness 7240-W41 connects to. Part numbers are
those of the receptacles installed in the equipment, read from the units at receiving on 13 April 2026.
2. A1 data acquisition unit
J1 analog, D38999/20WE35SN. Excitation outputs are 10.00 V. All analog shields are grounded inside A1 at pins 50, 51
and 52 and nowhere else in the system.
Pin
Signal
Function
Pin
Signal
Function
1
SG1 EXC+
Bridge input ch. 1
29
-
No internal connection
2
SG1 EXC-
Bridge input ch. 1
30
ACC EXC
Accelerometer excitation, one output
for all channels
3
SG1 SNS+
Bridge input ch. 1
31
ACC RTN
Accelerometer return, common
4
SG1 SNS-
Bridge input ch. 1
32
ACC1 SIG
Single-ended input 1
5
SG1 SIG+
Bridge input ch. 1
33
ACC2 SIG
Single-ended input 2
6
SG1 SIG-
Bridge input ch. 1
34
ACC3 SIG
Single-ended input 3
7
-
No internal connection
35
ACC4 SIG
Single-ended input 4
8
SG2 EXC+
Bridge input ch. 2
36
-
No internal connection
9
SG2 EXC-
Bridge input ch. 2
37
-
No internal connection
10
SG2 SNS+
Bridge input ch. 2
38
PT EXC+
Pressure excitation, one output for all
channels
11
SG2 SNS-
Bridge input ch. 2
39
PT EXC-
Pressure excitation return
12
SG2 SIG+
Bridge input ch. 2
40
PT1 SIG+
Differential input 9
13
SG2 SIG-
Bridge input ch. 2
41
PT1 SIG-
Differential input 9
14
-
No internal connection
42
PT2 SIG+
Differential input 10
15
SG3 EXC+
Bridge input ch. 3
43
PT2 SIG-
Differential input 10
16
SG3 EXC-
Bridge input ch. 3
44
PT3 SIG+
Differential input 11
17
SG3 SNS+
Bridge input ch. 3
45
PT3 SIG-
Differential input 11
18
SG3 SNS-
Bridge input ch. 3
46
-
No internal connection
19
SG3 SIG+
Bridge input ch. 3
47
AUX DIFF 12+
Differential input 12, not assigned
20
SG3 SIG-
Bridge input ch. 3
48
AUX DIFF 12-
Differential input 12, not assigned
21
-
No internal connection
49
-
No internal connection
22
SG4 EXC+
Bridge input ch. 4
50
SG SHIELDS
Shield ground, bridge group
23
SG4 EXC-
Bridge input ch. 4
51
ACC SHIELDS
Shield ground, accelerometer group
24
SG4 SNS+
Bridge input ch. 4
52
PT SHIELDS
Shield ground, pressure group
25
SG4 SNS-
Bridge input ch. 4
53
-
No internal connection
26
SG4 SIG+
Bridge input ch. 4
54
-
No internal connection
27
SG4 SIG-
Bridge input ch. 4
55
-
No internal connection
28
-
No internal connection
J2 thermocouple, D38999/20WB35SN. Cavities 1 to 8 are fitted with type K thermocouple-grade contacts. Cavities 9 to
13 are standard. A1 measures its reference temperature at the rear of J2. Channel accuracy budget is 2.0 deg F total
from the probe to A1, with the pylon cavity between -20 and +160 deg F while A1 sits at cabin temperature.
Pin
Signal
Pin
Signal
Pin
Signal
Pin
Signal
1
TC1 +
2
TC1 -
3
TC2 +
4
TC2 -

--- page 2 of 2 ---
7240-ICD Rev D    Cinder Mesa Flight Test, Inc.    Proprietary
Page 2
Pin
Signal
Pin
Signal
Pin
Signal
Pin
Signal
5
TC3 +
6
TC3 -
7
TC4 +
8
TC4 -
9
TC1 SH
10
TC2 SH
11
TC3 SH
12
TC4 SH
13
No connection
J3 digital, D38999/20WB98SA. PCM output is RS-422, 10 Mbit/s.
Pin
Signal
Pin
Signal
Pin
Signal
A
PCM+
B
PCM-
C
PCM SH
D
TX INH
E
TX INH RTN
F
INH SH
3. A2 power distribution unit
J4 TX supply, D38999/20WB2SN. A = +28 V, B = return. Output at J4 under load is 27.5 V minimum, 29.5 V maximum.
The feed is protected by a 5 A breaker. A2 return is isolated from structure.
4. A3 PCM transmitter
J5 D38999/20WB98PN. Shields are not connected at A3.
Pin
Signal
Pin
Signal
Pin
Signal
A
+28 V IN
B
+28 V RTN
C
PCM+
D
PCM-
E
TX INH
F
TX INH RTN
Supply voltage measured at J5 shall be 26.2 V to 32.0 V. Supply current is 2.8 A maximum, continuous. Below 26.2 V the
RF output stage folds back and the link drops out.
5. Pod transducers
Unit
Receptacle
Pin assignment
Mounting
SG1, SG3
D38999/20WA35PN
1 EXC+, 2 SIG+, 3 SIG-, 4 EXC-, 5 SNS+, 6 SNS-
Inboard position of each
bracket
SG2, SG4
D38999/20WA35PA
1 EXC+, 2 SIG+, 3 SIG-, 4 EXC-, 5 SNS+, 6 SNS-
Outboard position of each
bracket
ACC1 - ACC4
D38999/20WA35PB
1 EXC, 2 SIG, 3 RTN. 4 to 6 open
Single
PT1 - PT3
D38999/20WA35PC
1 EXC+, 2 EXC-, 3 SIG+, 4 SIG-. 5, 6 open
Single
TC1 - TC4
Miniature flat-pin jack, type
K
+ and - per jack marking
Probe lead, ungrounded
junction
Strain bridge units are remote sense. SNS+ and SNS- carry no current. Transducer cases are bonded to pod structure.
6. Pylon bulkhead
J10 to J13 are part of W41A and are mounted in the pylon bulkhead. Pin numbers carry straight through to P10 to P13.
The four receptacles are keyed so that no plug can be mated to the wrong one.
```

## 7240-L41\_layout\_RevC.pdf

[Open the file](inputs/7240-L41_layout_RevC.pdf) · PDF, 10 KB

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
A
A
B
B
C
C
D
D
CINDER MESA FLIGHT TEST, INC.
MOJAVE, CALIFORNIA
W41A FUSELAGE HARNESS LAYOUT
DRAWN
DWG NO.
REV
SHEET
O. GORDON 03/24/26
7240-L41
C
1 OF 3
REV
B
C
DESCRIPTION
POD BRANCHES ADDED
SPLIT AT PYLON BULKHEAD, SHEET 3 ADDED
DATE
01/19/26
03/24/26
APPD
KK
KK
14
P1
A1-J1
11
P2
A1-J2
16
P3
A1-J3
22
64
38
P4
A2-J4
9
J10
BULKHEAD
12
J11
BULKHEAD
10
J12
BULKHEAD
11
J13
BULKHEAD
N1
N2
N3
CL
10 FROM N2
CL
31 FROM N2
CL
54 FROM N2
NOTES:
1. NOT TO SCALE. DIMENSIONS ARE INCHES ALONG THE HARNESS CENTERLINE.
2. DIMENSIONS RUN FROM NODE CENTER TO THE REAR FACE OF THE CONNECTOR, OR TO THE TIP OF THE MINI PLUG.
3. TERMINATION AND SERVICE ALLOWANCES ARE NOT INCLUDED. THE BUILDER ADDS HIS OWN.
4. FINISHED TOLERANCE +1.0 / -0.0 ON BRANCHES, +/-1.0 ON TRUNK.
5. CL = CLAMP STATION. CLAMPS ARE CUSTOMER INSTALLED.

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
A
A
B
B
C
C
D
D
CINDER MESA FLIGHT TEST, INC.
MOJAVE, CALIFORNIA
W41B POD HARNESS LAYOUT
DRAWN
DWG NO.
REV
SHEET
O. GORDON 03/24/26
7240-L41
C
2 OF 3
10
P10
BULKHEAD
12
P11
BULKHEAD
11
P12
BULKHEAD
13
P13
BULKHEAD
48
36
52
30
22
P21
SG1
28
P22
SG2
17
P31
ACC1
36
P51
TC1
25
P23
SG3
31
P24
SG4
40
P41
PT1
19
P32
ACC2
44
P52
TC2
26
P33
ACC3
34
P42
PT2
39
P53
TC3
64
P5
A3-J5
21
P34
ACC4
44
P43
PT3
52
P54
TC4
N4
N5
N6
N7
N8
RIB 3, 49 FROM N7
SEE SHEET 3 DETAIL B
CL 57 FROM N7
CL 22 FROM N4
CL 18 FROM N5
CL 26 FROM N6
NOTES:
1. NOTES 1 - 5 OF SHEET 1 APPLY.
2. W41B IS INSTALLED FROM THE PYLON CAVITY OUTBOARD, POD END FIRST.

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
A
A
B
B
C
C
D
D
CINDER MESA FLIGHT TEST, INC.
MOJAVE, CALIFORNIA
INSTALLATION DETAILS
DRAWN
DWG NO.
REV
SHEET
O. GORDON 03/24/26
7240-L41
C
3 OF 3
DETAIL A - PYLON BULKHEAD, VIEWED FROM FUSELAGE SIDE
J10
SHELL 19
J11
SHELL 11
J12
SHELL 11
J13
SHELL 11
RECEPTACLES MOUNT FROM THE FUSELAGE SIDE. CUTOUTS ARE IN THE BULKHEAD. MOUNTING HARDWARE IS CUSTOMER INSTALLED.
DETAIL B - RIB 3 AT TX BRANCH
DIA .75 HOLE, CLOSED
NYLON GROMMET INSTALLED, .63 CLEAR
2.10
TX BRANCH (P5) PASSES THROUGH THIS HOLE. POD STRUCTURE IS CERTIFIED AS BUILT; NO REWORK OF RIB 3.
ROUTING SUMMARY
LOCATION
PYLON CAVITY TO POD
RIB 1
RIB 2
RIB 3
RIB 4
TX BAY
PASSAGE
OPEN, 4.0 X 6.0
2.50 DIA
2.50 DIA
SEE DETAIL B
2.00 DIA
OPEN AFT OF RIB 3
BRANCHES
ALL W41B
TRUNK N5 - N6
TRUNK N6 - N7
TX ONLY
TRUNK N7 - N8
TX ONLY
BEND RADIUS
MINIMUM 10 X THE LARGEST CABLE OD IN THE BRANCH. 3 X AT BREAKOUTS WHERE THE BRANCH IS TIED BOTH SIDES.
A3 (TX) SITS 15 AFT OF RIB 3. WITH THE ACCESS PANEL OFF BOTH SIDES OF THE TX BAY ARE REACHABLE BY HAND.
```

## 7240-W41\_schematic\_RevC.pdf

[Open the file](inputs/7240-W41_schematic_RevC.pdf) · PDF, 24 KB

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
CINDER MESA FLIGHT TEST, INC.
MOJAVE, CALIFORNIA
WING POD TELEMETRY HARNESS - SCHEMATIC
DRAWN
DWG NO.
REV
SHEET
O. GORDON 03/24/26
7240-W41
C
1 OF 4
REV
A
B
C
DESCRIPTION
INITIAL RELEASE
ADDED PT3, TX INHIBIT
SPLIT AT PYLON BULKHEAD; ACC/PT COMMONS MOVED TO W41A
DATE
11/03/25
01/19/26
03/24/26
APPD
KK
KK
KK
INTERCONNECT BLOCK DIAGRAM
A1
DATA ACQUISITION UNIT
FUSELAGE PALLET
A2
POWER DIST. UNIT
FUSELAGE PALLET
PYLON
BULKHEAD
SG1 - SG4
STRAIN BRIDGE UNITS
ACC1 - ACC4
ACCELEROMETERS
PT1 - PT3
PRESSURE XDCR
TC1 - TC4
TYPE K PROBES
A3
PCM TRANSMITTER (TX)
J1/P1
J10
J2/P2
J11
J3/P3
J13
J4/P4
J12
W41A
W41B
P10
P11
P13
P12
CONNECTOR SCHEDULE (HARNESS SIDE)
REF
P1
P2
P3
P4
J10
J11
J12
J13
ASSY
W41A
W41A
W41A
W41A
W41A
W41A
W41A
W41A
MATES
A1-J1
A1-J2
A1-J3
A2-J4
P10
P11
P12
P13
PART NO.
D38999/26WE35PN
D38999/26WB35PN
D38999/26WB98PA
D38999/26WB2PN
D38999/20WF35SN
D38999/20WB35SN
D38999/20WB2SA
D38999/20WB98SB
REF
P10
P11
P12
P13
P5
P21 - P24
P31 - P34
P41 - P43
P51 - P54
ASSY
W41B
W41B
W41B
W41B
W41B
W41B
W41B
W41B
W41B
MATES
J10
J11
J12
J13
A3-J5
SG1 - SG4
ACC1 - ACC4
PT1 - PT3
TC1 - TC4
PART NO.
D38999/26WF35PN
D38999/26WB35PN
D38999/26WB2PA
D38999/26WB98PB
D38999/26WB98SN
D38999/26WA35SN
D38999/26WA35SB
D38999/26WA35SC
MINI PLUG TYPE K, CFE
CABLE TABLE
TYPE SHOWN
M27500-24SB2T23
M27500-24SB3T23
M27500-24SB4T23
M27500-22SB2T23
TYPE K TSP
M22759/16-18-9
CONSTRUCTION
24 AWG TWISTED PAIR, SHIELDED, JACKETED
24 AWG THREE CONDUCTOR, SHIELDED, JACKETED
24 AWG FOUR CONDUCTOR, SHIELDED, JACKETED
22 AWG TWISTED PAIR, SHIELDED, JACKETED
24 AWG STRANDED TYPE K THERMOCOUPLE PAIR, TWISTED, SHIELDED, ANSI COLORS
18 AWG HOOK-UP WIRE, WHITE
NOTES
1. INTERPRET WITH CMFT-HS-012 (HARNESS SPECIFICATION), 7240-ICD AND 7240-L41 (LAYOUT).
2. W41 CONSISTS OF W41A (FUSELAGE) AND W41B (POD), MATED AT THE PYLON BULKHEAD.
3. CONDUCTOR SIZES SHOWN ARE MINIMUM.
4. A DOT IS AN ELECTRICAL COMMON. LINES CROSSING WITHOUT A DOT ARE NOT CONNECTED.
5. COMMONS IN W41A ARE MADE BETWEEN P1 AND LAYOUT NODE N1.
6. A SHIELD IS TERMINATED ONLY WHERE A LINE IS DRAWN FROM IT. OTHERWISE IT FLOATS.
7. CAVITIES NOT SHOWN ON SHEETS 2 - 4 ARE UNUSED. TREAT PER CMFT-HS-012.
8. CONDUCTOR COLORS PER CMFT-HS-012 PARA 3.4.
9. "SH" = CABLE SHIELD. "CFE" = CUSTOMER FURNISHED, SHIPPED TO THE BUILDER BEFORE FINAL TEST.
10. CABLE NUMBERS C1xx ARE IN W41A, C2xx IN W41B.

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
CINDER MESA FLIGHT TEST, INC.
MOJAVE, CALIFORNIA
STRAIN BRIDGE CHANNELS SG1 - SG4
DRAWN
DWG NO.
REV
SHEET
O. GORDON 03/24/26
7240-W41
C
2 OF 4
A1-J1 / P1
J10
P10
W41A
W41B
1
1
1
1
EXC+
EXC+
2
2
2
4
EXC-
EXC-
3
3
3
5
SNS+
SNS+
4
4
4
6
SNS-
SNS-
SG1 EXC+
SG1 EXC-
SG1 SNS+
SG1 SNS-
5
5
SH
C101  M27500-24SB4T23
C201  M27500-24SB4T23
5
6
6
2
SIG+
SIG+
6
7
7
3
SIG-
SIG-
SG1 SIG+
SG1 SIG-
8
8
SH
C102  M27500-24SB2T23
C202  M27500-24SB2T23
SG1
P21
STRAIN BRIDGE
8
9
9
1
EXC+
EXC+
9
10
10
4
EXC-
EXC-
10
11
11
5
SNS+
SNS+
11
12
12
6
SNS-
SNS-
SG2 EXC+
SG2 EXC-
SG2 SNS+
SG2 SNS-
13
13
SH
C103  M27500-24SB4T23
C203  M27500-24SB4T23
12
14
14
2
SIG+
SIG+
13
15
15
3
SIG-
SIG-
SG2 SIG+
SG2 SIG-
16
16
SH
C104  M27500-24SB2T23
C204  M27500-24SB2T23
SG2
P22
STRAIN BRIDGE
15
17
17
1
EXC+
EXC+
16
18
18
4
EXC-
EXC-
17
19
19
5
SNS+
SNS+
18
20
20
6
SNS-
SNS-
SG3 EXC+
SG3 EXC-
SG3 SNS+
SG3 SNS-
21
21
SH
C105  M27500-24SB4T23
C205  M27500-24SB4T23
19
22
22
2
SIG+
SIG+
20
23
23
3
SIG-
SIG-
SG3 SIG+
SG3 SIG-
24
24
SH
C106  M27500-24SB2T23
C206  M27500-24SB2T23
SG3
P23
STRAIN BRIDGE
22
25
25
1
EXC+
EXC+
23
26
26
4
EXC-
EXC-
24
27
27
5
SNS+
SNS+
25
28
28
6
SNS-
SNS-
SG4 EXC+
SG4 EXC-
SG4 SNS+
SG4 SNS-
29
29
SH
C107  M27500-24SB4T23
C207  M27500-24SB4T23
26
30
30
2
SIG+
SIG+
27
31
31
3
SIG-
SIG-
SG4 SIG+
SG4 SIG-
32
32
SH
C108  M27500-24SB2T23
C208  M27500-24SB2T23
SG4
P24
STRAIN BRIDGE
50
SG SHIELDS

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
CINDER MESA FLIGHT TEST, INC.
MOJAVE, CALIFORNIA
ACCELEROMETER AND PRESSURE CHANNELS
DRAWN
DWG NO.
REV
SHEET
O. GORDON 03/24/26
7240-W41
C
3 OF 4
A1-J1 / P1
J10
P10
W41A
W41B
33
33
1
EXC
EXC
34
34
3
RTN
RTN
32
35
35
2
SIG
SIG
ACC1 SIG
36
36
SH
C109  M27500-24SB3T23
C209  M27500-24SB3T23
ACC1
P31
ACCEL
37
37
1
EXC
EXC
38
38
3
RTN
RTN
33
39
39
2
SIG
SIG
ACC2 SIG
40
40
SH
C110  M27500-24SB3T23
C210  M27500-24SB3T23
ACC2
P32
ACCEL
41
41
1
EXC
EXC
42
42
3
RTN
RTN
34
43
43
2
SIG
SIG
ACC3 SIG
44
44
SH
C111  M27500-24SB3T23
C211  M27500-24SB3T23
ACC3
P33
ACCEL
45
45
1
EXC
EXC
46
46
3
RTN
RTN
35
47
47
2
SIG
SIG
ACC4 SIG
48
48
SH
C112  M27500-24SB3T23
C212  M27500-24SB3T23
ACC4
P34
ACCEL
30
ACC EXC
31
ACC RTN
51
ACC SHIELDS
49
49
1
EXC+
EXC+
50
50
2
EXC-
EXC-
40
51
51
3
SIG+
SIG+
41
52
52
4
SIG-
SIG-
PT1 SIG+
PT1 SIG-
53
53
SH
C113  M27500-24SB4T23
C213  M27500-24SB4T23
PT1
P41
PRESSURE
54
54
1
EXC+
EXC+
55
55
2
EXC-
EXC-
42
56
56
3
SIG+
SIG+
43
57
57
4
SIG-
SIG-
PT2 SIG+
PT2 SIG-
58
58
SH
C114  M27500-24SB4T23
C214  M27500-24SB4T23
PT2
P42
PRESSURE
59
59
1
EXC+
EXC+
60
60
2
EXC-
EXC-
44
61
61
3
SIG+
SIG+
45
62
62
4
SIG-
SIG-
PT3 SIG+
PT3 SIG-
63
63
SH
C115  M27500-24SB4T23
C215  M27500-24SB4T23
PT3
P43
PRESSURE
38
PT EXC+
39
PT EXC-
52
PT SHIELDS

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
CINDER MESA FLIGHT TEST, INC.
MOJAVE, CALIFORNIA
THERMOCOUPLE, PCM, INHIBIT AND TX POWER
DRAWN
DWG NO.
REV
SHEET
O. GORDON 03/24/26
7240-W41
C
4 OF 4
A1-J2 / P2
J11
P11
W41A
W41B
1
1
1
+
+
+
2
2
2
-
-
-
TC1 +
TC1 -
TC1 SH
9
9
9
SH
C116  TYPE K TSP
C216  TYPE K TSP
TC1
P51
PROBE, TYPE K
3
3
3
+
+
+
4
4
4
-
-
-
TC2 +
TC2 -
TC2 SH
10
10
10
SH
C117  TYPE K TSP
C217  TYPE K TSP
TC2
P52
PROBE, TYPE K
5
5
5
+
+
+
6
6
6
-
-
-
TC3 +
TC3 -
TC3 SH
11
11
11
SH
C118  TYPE K TSP
C218  TYPE K TSP
TC3
P53
PROBE, TYPE K
7
7
7
+
+
+
8
8
8
-
-
-
TC4 +
TC4 -
TC4 SH
12
12
12
SH
C119  TYPE K TSP
C219  TYPE K TSP
TC4
P54
PROBE, TYPE K
A1-J3 / P3
J13
P13
W41A
W41B
A
A
A
C
PCM+
PCM+
B
B
B
D
PCM-
PCM-
PCM+
PCM-
PCM SH
C
C
C
SH
C120  M27500-22SB2T23
C220  M27500-22SB2T23
D
D
D
E
TX INH
TX INH
E
E
E
F
INH RTN
INH RTN
TX INH
INH RTN
INH SH
F
F
F
SH
C121  M27500-22SB2T23
C221  M27500-22SB2T23
A2-J4 / P4
J12
P12
W41A
W41B
A
A
A
A
TX +28V
TX +28V
B
B
B
B
TX RTN
TX RTN
TX +28V
C122  M22759/16-18-9  18 AWG
C222  M22759/16-18-9  18 AWG
TX RTN
C123  M22759/16-18-9  18 AWG
C223  M22759/16-18-9  18 AWG
A3 - J5
P5
PCM XMTR
```

## CMFT-HS-012\_Rev4\_harness\_specification.docx

[Open the file](inputs/CMFT-HS-012_Rev4_harness_specification.docx) · Word document, 38 KB

#### CMFT-HS-012 Instrumentation Harness Specification

Revision 4, 17 February 2026. Approved: K. Kowalski, Instrumentation Lead

##### 1. Scope

1.1 This specification covers the materials, construction, identification, test and delivery of instrumentation harnesses bought by Cinder Mesa Flight Test (CMFT) for installation in test aircraft and pods.

1.2 Where documents disagree the order of precedence is: purchase order, engineering change notice, interface control document for anything that mates with equipment, this specification, schematic, layout. The builder reports every disagreement to CMFT. He does not correct it silently.

##### 2. Reference standards

2.1 Workmanship: IPC/WHMA-A-620, Class 3. Installation practice: SAE AS50881. Connectors: MIL-DTL-38999 Series III. Crimp tools: MIL-DTL-22520. CMFT does not supply copies.

##### 3. Materials and construction

3.1 Traceability. Wire, cable, connectors, contacts and splices carry a manufacturer's certificate of conformance with lot number. Uncertified or surplus material is not accepted.

3.2 Lot control. Within any one assembly (a W41A or a W41B, for example) all cable of a given part number comes from one manufacturer's lot. Different assemblies may use different lots, including the two halves of one set. The rule lets CMFT trace a channel-to-channel difference to one lot. It does not apply to hook-up wire.

3.3 Conductor size. Sizes on the schematic are minimum. Any change of cable part number, including a larger conductor, needs written approval.

3.4 Color. In M27500 cable the conductors are used in the order white, blue, orange, green, matched to the signals of that cable in the order the schematic lists them from top to bottom. Thermocouple cable is used as its color code requires.

3.5 Unused cavities. Every unused cavity in every harness connector is fitted with the same type of contact as that cavity would normally carry, uncrimped, and a sealing plug behind it.

3.6 Shields. Shields are terminated with solder sleeves with a factory lead. Shields stay isolated from each other and from connector shells through the bulkhead. A shield end that is not terminated is cut back, insulated and left floating.

3.7 Splices. Environment-resistant crimp splices to SAE AS81824/1 are permitted where the schematic shows a common. Any other splice, and any conductor smaller than the schematic size, needs written approval before the work is done. No splice is placed within 2.0 in. of a clamp, a grommet or the rear of a backshell. Splices in one bundle are staggered so that no two lie side by side.

3.8 Backshells. Every circular connector has a straight strain relief backshell of the same shell size.

3.9 Bundling. Lacing tape at 4 in. maximum spacing on trunks, 2 in. within 6 in. of a connector or breakout. No plastic cable ties.

##### 4. Identification

4.1 Each assembly carries one label with part number including dash number, serial number, date and builder.

4.2 Each connector is labeled with its reference designator within 4 in. of the backshell.

4.3 Each cable and each single wire is marked with its cable number within 6 in. of each end. Markers are heat-shrink sleeves, printed, not handwritten.

##### 5. Test

5.1 Continuity. Every circuit point to point, and every circuit to every other and to shell for isolation.

5.2 Insulation resistance. 100 megohms minimum at 500 V DC, each conductor to all others and to shell, held 60 seconds.

5.3 Thermocouple circuits are also checked for polarity.

5.4 Final test is run on the completed harness with every connector installed. If a contact is removed or inserted after final test, the result for that circuit is void and the circuit is tested again.

5.5 Crimp sample pull results are recorded by contact part number, conductor size and tool serial number.

5.6 The equipment is never connected during insulation resistance test.

##### 6. Delivery

6.1 Caps on every connector. Coil diameter 12 in. minimum. One assembly to a bag, bag marked with part and serial number.

6.2 The shipment includes certificates of conformance, test results, crimp records and the list of lots used in each assembly.

## ECN-7240-03.pdf

[Open the file](inputs/ECN-7240-03.pdf) · PDF, 3 KB

```
ECN-7240-03
Page 1
ENGINEERING CHANGE NOTICE
ECN
Date
Originator
Affects
ECN-7240-03
22 May 2026
O. Gordon
7240-W41 Rev C (sh 3), 7240-L41 Rev C (sh 2)
Effectivity: W41 S/N 005 and subsequent. S/N 003 and 004 are built to Rev C without this ECN.
Reason: Pod 3 and later carry the extended tail cone. The aft sensor group moves outboard with it. A1 units shipped with
those pods have analog input 11 retired.
Change
Item
Document
Was
Is
1
7240-L41 sh 2
N7 to N8 is 30
N7 to N8 is 44
2
7240-L41 sh 2
P34 (ACC4) branch from N8 is 21
Branch is 59
3
7240-L41 sh 2
P43 (PT3) branch from N8 is 44
Branch is 71
4
7240-W41 sh 3
PT3 SIG+ at P1-44, PT3 SIG- at P1-45
PT3 SIG+ at P1-47, PT3 SIG- at P1-48. P1-44 and
P1-45 become unused.
Branches from N8 that are not listed keep their branch length. Bulkhead pins do not change.
Identification: assemblies built to this ECN are marked 7240-W41A-2 and 7240-W41B-2. Assemblies without it are
marked 7240-W41A-1 and 7240-W41B-1.
Disposition of drawings: changes will be incorporated at Rev D. Attach this ECN to the Rev C prints until then.
Approval
Name
Date
Design
O. Gordon
05/22/26
Instrumentation
K. Kowalski
05/22/26
Quality
R. Webb
05/26/26
```

## PO\_26-0611.pdf

[Open the file](inputs/PO_26-0611.pdf) · PDF, 3 KB

```
PO 26-0611
Page 1
CINDER MESA FLIGHT TEST, INC.
Hangar 161, Mojave, CA 93501
PURCHASE ORDER 26-0611
Date
Vendor
Buyer
Ship to
8 June 2026
Oildale Interconnect Co., 1840 Norris Road,
Bakersfield, CA 93308
E. OBrien
Receiving, Hangar 161, attn. K. Kowalski
Line
Item
Qty
Detail
Ship date
1
7240-W41 harness set, S/N 003 and 004
2 sets
One W41A-1 and one W41B-1 per set
17 July 2026
2
7240-W41 harness set, S/N 005 and 006
2 sets
One W41A-2 and one W41B-2 per set, per
ECN-7240-03
17 July 2026
3
Build package
1
Due before material is cut
12 June 2026
Terms
1. Build to 7240-W41 Rev C, 7240-L41 Rev C, ECN-7240-03, 7240-ICD Rev D and CMFT-HS-012 Rev 4.
2. S/N 003 to 005 are needed for pod installations starting 20 July. The pod for S/N 006 is installed the week of 17
August.
3. Early or partial shipment of complete sets is accepted if it is agreed in writing before the ship date.
4. No substitution of material or deviation from the drawings without written approval from K. Kowalski.
5. Customer furnished: type K miniature plugs, 16 each, shipped to arrive by 26 June 2026.
6. Certificates of conformance are to accompany each shipment.
```

## TB-60942\_quotation.pdf

[Open the file](inputs/TB-60942_quotation.pdf) · PDF, 5 KB

```
Quotation TB-60942
Page 1
TRI-BASIN WIRE & CONNECTOR SUPPLY
Ontario, California
Quotation TB-60942
To: Luz Oliver, Purchasing, Oildale Interconnect Co.    Date: 8 June 2026    Valid 30 days
Your RFQ: standing list plus aerospace cable and contacts, sent 4 June
Lead times are working days (or calendar weeks where stated) from the day the order is placed to your dock. Quantities
are sold in multiples of the pack; cable cut to length may be ordered to any footage at or above the minimum. Certificates
of conformance are included unless noted.
Part number
Min / pack
UOM
Unit $
Lead
Remarks
M27500-24SB4T23
500 ft reel
ft
1.94
10 weeks
Mill run. No partial reels.
M27500-24SB4T23 (surplus)
cut, 50 ft min
ft
1.10
2 days
300 ft in stock. No mill certificate, sold as is.
M27500-22SB4T23
cut, 100 ft min
ft
2.31
3 days
OD .139. Full certificate. One lot.
M27500-24SB3T23
cut, 100 ft min
ft
1.52
5 days
One lot per cut
M27500-24SB2T23
cut, 100 ft min
ft
1.18
3 days
M27500-22SB2T23
cut, 100 ft min
ft
1.36
4 days
One lot per cut
TCK-24-TSP
250 ft reel
ft
3.05
7 weeks
Factory lot
D38999/26WB35PN
1
ea
61.40
8 days
Less contacts
D38999/26WB98PB
1
ea
58.10
10 days
Less contacts
D38999/26WB2PA
1
ea
57.75
11 days
Less contacts
D38999/20WF35SN
1
ea
88.20
10 days
Less contacts
D38999/20WB98SB
1
ea
54.90
11 days
Less contacts
D38999/26WA35SA
1
ea
49.30
12 days
Less contacts
D38999/26WA35SN
1
ea
49.30
2 days
Less contacts
D38999/26WA35SB
1
ea
49.30
9 days
Less contacts
M39029/58-360
100
ea
1.05
2 days
M39029/56-348
100
ea
1.62
2 days
M39029/56-351
50
ea
1.48
2 days
TCC-22D-P-CR
25
ea
9.80
10 days
Pin, 22D, Chromel (KP)
TCC-22D-P-AL
25
ea
9.80
10 days
Pin, 22D, Alumel (KN)
TCC-22D-S-CR
25
ea
11.25
10 days
Socket, 22D, Chromel (KP)
TCC-22D-S-AL
25
ea
11.25
10 days
Socket, 22D, Alumel (KN)
TCC-22D-P-CO
25
ea
9.80
10 days
Pin, 22D, Constantan
TCC-22D-P-FE
25
ea
9.80
10 days
Pin, 22D, Iron
MS27488-22-2
100
ea
0.18
2 days
M81824/1-2
25
ea
3.40
2 days
M81824/1-3
10
ea
3.85
2 days
SST-24-22W
50
ea
1.92
3 days
Solder sleeve, shield OD .085 - .170, 22 AWG
lead
BS-3809-S
1
ea
31.50
7 days
Backshell, straight, shell 09
BS-3811-S
1
ea
33.10
7 days
Backshell, straight, shell 11
DC-P11
1
ea
4.10
3 days
Cap, plug, shell 11
DC-R19
1
ea
6.20
3 days
Cap, receptacle, shell 19
Freight: FOB Ontario, will-call Tuesday and Friday.
Wanda Daniels, Inside Sales
```

## WI-20\_kitting\_cutting\_termination\_RevK.pdf

[Open the file](inputs/WI-20_kitting_cutting_termination_RevK.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
WI-20 Rev K    Oildale Interconnect Co.
Page 1
OILDALE INTERCONNECT CO.
WI-20 Kitting, Cutting and Termination Data
Revision K, 2 February 2026. Owner: M. Garrett, Quality. Applies to every harness job unless the customer specification
says otherwise.
1. Cut length
Cut length = route length along the layout + the end allowance at each end. Round up to the next whole inch. All
conductors in a cable are cut to the full cable length, including conductors that will end at a splice. Trim at the splice.
End
Allowance, in.
Circular connector, shell 09
4
Circular connector, shell 11
4
Circular connector, shell 13
4
Circular connector, shell 15 to 25
6
Miniature thermocouple plug
5
Terminal lug or open end
5
Splice pigtails and stubs are cut 6 in. unless the job calls for another length. Cable is never spliced to recover length.
2. Reels and cut plans
Reel footages in stock are measured, not estimated, and are usable to the end. A cut comes off one reel in one piece.
Cable has no attrition factor; crimp samples come from offcuts. Material allocated to another work order is not available.
3. Job attrition
Add to the job total, not to each set. Round up.
Item
Add
Contacts, 22D, 20, 16, 12
5 percent, minimum 4, per part number
Special alloy and coaxial contacts
10 percent, minimum 2, per part number
Sealing plugs
10 percent
Splices
10 percent, minimum 2, per part number
Solder sleeves
5 percent
Connectors, backshells, caps
None
4. Crimp samples
Before production crimping, pull three samples for every combination of contact part number and conductor size used on
the job. The contacts for samples are in addition to attrition.
Conductor AWG
Minimum pull, lbf (shop limit)
24
8
22
12
20
20
18
32
5. Wire and cable data
Part number
AWG
OD, in.
Circular mils per conductor
Ohms per 1000 ft at 20 C, max
M22759/32-24
24
.037
475
26.2
M22759/32-22
22
.043
754
16.2
M22759/16-20
20
.058
1216
9.88

--- page 2 of 2 ---
WI-20 Rev K    Oildale Interconnect Co.
Page 2
Part number
AWG
OD, in.
Circular mils per conductor
Ohms per 1000 ft at 20 C, max
M22759/16-18
18
.070
1900
6.23
M27500-24SB2T23
24
.104
475
26.2
M27500-24SB3T23
24
.111
475
26.2
M27500-24SB4T23
24
.121
475
26.2
M27500-22SB2T23
22
.116
754
16.2
TCK-24-TSP
24
.118
475
n/a
6. Environment-resistant crimp splices, M81824/1
The circular mil total is taken separately for each end of the splice and both ends must fall inside the range. Solder sleeve
leads are 22 AWG, M22759/32.
Part number
Color
Circular mil range, each end
M81824/1-1
Red
304 to 1510
M81824/1-2
Blue
779 to 2680
M81824/1-3
Yellow
1900 to 6755
7. Job timing
A job is released to the floor when its kit is complete. Allow 14 working days from kit complete to ship for build, test and
inspection. The shop is closed Friday 3 July 2026. 19 June is a working day. Purchased material is usable the day it is
received.
```

## stock\_status\_2026-06-09.xlsx

[Open the file](inputs/stock_status_2026-06-09.xlsx) · Excel workbook, 12 KB

**Sheet: Parts**

| OILDALE INTERCONNECT CO. - STOCK STATUS, PARTS |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Printed 06/09/2026 07:42. Available = on hand less allocated. |   |   |   |   |   |   |   |   |   |   |
| Stock no. | Description | Mfr / Mil P/N | UOM | On hand | Allocated | To W.O. | Cert on file | Lot | Bin | Last count |
| OI-3016 | PLUG, SZ 17-35, PIN, KEY N, LESS CONTACTS | D38999/26WE35PN | EA | 4 | 0 |   | Y | 2626 | A1-1 | 2026-02-28 |
| OI-3017 | PLUG, SZ 11-35, PIN, KEY N, LESS CONTACTS | D38999/26WB35PN | EA | 6 | 0 |   | Y | 2525 | A1-2 | 2026-03-05 |
| OI-3021 | PLUG, SZ 11-35, PIN, KEY A, LESS CONTACTS | D38999/26WB35PA | EA | 3 | 0 |   | Y | 2540 | A1-3 | 2026-05-19 |
| OI-3025 | PLUG, SZ 11-35, SKT, KEY N, LESS CONTACTS | D38999/26WB35SN | EA | 9 | 4 | WO 26-112 | Y | 2446 | A1-4 | 2026-03-15 |
| OI-3032 | PLUG, SZ 11-98, PIN, KEY A, LESS CONTACTS | D38999/26WB98PA | EA | 5 | 0 |   | Y | 2521 | A1-5 | 2026-03-26 |
| OI-3040 | PLUG, SZ 11-98, PIN, KEY B, LESS CONTACTS | D38999/26WB98PB | EA | 2 | 0 |   | Y | 2418 | A1-6 | 2026-03-06 |
| OI-3044 | PLUG, SZ 11-98, PIN, KEY N, LESS CONTACTS | D38999/26WB98PN | EA | 7 | 0 |   | Y | 2410 | A2-1 | 2026-03-07 |
| OI-3050 | PLUG, SZ 11-98, SKT, KEY N, LESS CONTACTS | D38999/26WB98SN | EA | 6 | 2 | WO 26-112 | Y | 2428 | A2-2 | 2026-03-07 |
| OI-3057 | PLUG, SZ 11-2, PIN, KEY N, LESS CONTACTS | D38999/26WB2PN | EA | 4 | 0 |   | Y | 2622 | A2-3 | 2026-04-02 |
| OI-3060 | PLUG, SZ 11-2, SKT, KEY N, LESS CONTACTS | D38999/26WB2SN | EA | 3 | 0 |   | Y | 2536 | A2-4 | 2026-03-10 |
| OI-3065 | RCPT, WALL, SZ 19-35, SKT, KEY N, LESS CONTACTS | D38999/20WF35SN | EA | 4 | 1 | WO 26-121 | Y | 2431 | A2-5 | 2026-02-21 |
| OI-3067 | RCPT, WALL, SZ 11-35, SKT, KEY N, LESS CONTACTS | D38999/20WB35SN | EA | 5 | 0 |   | Y | 2631 | A2-6 | 2026-04-13 |
| OI-3073 | RCPT, WALL, SZ 11-2, SKT, KEY A, LESS CONTACTS | D38999/20WB2SA | EA | 4 | 0 |   | Y | 2540 | A3-1 | 2026-03-17 |
| OI-3074 | RCPT, WALL, SZ 11-98, SKT, KEY N, LESS CONTACTS | D38999/20WB98SN | EA | 6 | 0 |   | Y | 2521 | A3-2 | 2026-04-02 |
| OI-3081 | PLUG, SZ 19-35, PIN, KEY N, LESS CONTACTS | D38999/26WF35PN | EA | 4 | 0 |   | Y | 2632 | A3-3 | 2026-02-19 |
| OI-3088 | PLUG, SZ 9-35, SKT, KEY N, LESS CONTACTS | D38999/26WA35SN | EA | 18 | 0 |   | Y | 2533 | A3-4 | 2026-02-16 |
| OI-3092 | PLUG, SZ 9-35, SKT, KEY A, LESS CONTACTS | D38999/26WA35SA | EA | 3 | 0 |   | Y | 2421 | A3-5 | 2026-02-26 |
| OI-3098 | PLUG, SZ 9-35, SKT, KEY B, LESS CONTACTS | D38999/26WA35SB | EA | 16 | 4 | WO 26-121 | Y | 2439 | A3-6 | 2026-04-18 |
| OI-3100 | PLUG, SZ 9-35, SKT, KEY C, LESS CONTACTS | D38999/26WA35SC | EA | 13 | 0 |   | Y | 2539 | A4-1 | 2026-04-11 |
| OI-3102 | PLUG, SZ 9-35, PIN, KEY N, LESS CONTACTS | D38999/26WA35PN | EA | 11 | 0 |   | Y | 2437 | A4-2 | 2026-03-12 |
| OI-3108 | PLUG, SZ 13-35, PIN, KEY N, LESS CONTACTS | D38999/26WC35PN | EA | 6 | 6 | WO 26-112 | Y | 2649 | A4-3 | 2026-04-10 |
| OI-3110 | PLUG, SZ 15-35, SKT, KEY N, LESS CONTACTS | D38999/26WD35SN | EA | 2 | 0 |   | Y | 2644 | A4-4 | 2026-04-23 |
| OI-3113 | RCPT, JAM NUT, SZ 13-35, SKT, KEY N, LESS CONTACTS | D38999/24WC35SN | EA | 6 | 6 | WO 26-112 | Y | 2529 | A4-5 | 2026-03-25 |
| OI-3308 | CONTACT, PIN, SZ 22D | M39029/58-360 | EA | 1240 | 500 | WO 26-112 | Y | L60270 | B1-1 | 2026-02-04 |
| OI-3317 | CONTACT, SKT, SZ 22D | M39029/56-348 | EA | 610 | 150 | WO 26-118 | Y | L79364 | B1-2 | 2026-02-09 |
| OI-3323 | CONTACT, PIN, SZ 20 | M39029/58-363 | EA | 240 | 0 |   | Y | L78925 | B1-3 | 2026-04-16 |
| OI-3326 | CONTACT, SKT, SZ 20 | M39029/56-351 | EA | 44 | 0 |   | Y | L67640 | B1-4 | 2026-02-22 |
| OI-3334 | CONTACT, PIN, SZ 16 | M39029/58-364 | EA | 60 | 10 | WO 26-118 | Y | L42144 | B1-5 | 2026-03-06 |
| OI-3337 | CONTACT, SKT, SZ 16 | M39029/56-352 | EA | 31 | 0 |   | Y | L76965 | B1-6 | 2026-05-05 |
| OI-3344 | CONTACT, PIN, SZ 12 | M39029/58-365 | EA | 18 | 0 |   | Y | L51063 | B2-1 | 2026-04-06 |
| OI-3351 | CONTACT, PIN, SZ 22D, CHROMEL | TCC-22D-P-CR | EA | 18 | 0 |   | Y | L43851 | B2-2 | 2026-04-06 |
| OI-3354 | CONTACT, PIN, SZ 22D, ALUMEL | TCC-22D-P-AL | EA | 14 | 0 |   | Y | L69697 | B2-3 | 2026-05-17 |
| OI-3362 | CONTACT, SKT, SZ 22D, ALUMEL | TCC-22D-S-AL | EA | 6 | 0 |   | Y | L60820 | B2-4 | 2026-04-11 |
| OI-3369 | CONTACT, PIN, SZ 22D, CONSTANTAN | TCC-22D-P-CO | EA | 22 | 0 |   | Y | L70807 | B2-5 | 2026-03-05 |
| OI-3378 | SEALING PLUG, SZ 22D, BLACK | MS27488-22-2 | EA | 160 | 0 |   | Y | L64707 | B2-6 | 2026-03-22 |
| OI-3384 | SEALING PLUG, SZ 20, RED | MS27488-20-2 | EA | 300 | 0 |   | Y | L72723 | B3-1 | 2026-03-04 |
| OI-3389 | SEALING PLUG, SZ 16, BLUE | MS27488-16-2 | EA | 120 | 0 |   | Y | L72234 | B3-2 | 2026-04-04 |
| OI-3390 | SPLICE, CRIMP, ENVIRONMENTAL, RED | M81824/1-1 | EA | 34 | 0 |   | Y | L63311 | B3-3 | 2026-04-13 |
| OI-3395 | SPLICE, CRIMP, ENVIRONMENTAL, BLUE | M81824/1-2 | EA | 9 | 0 |   | Y | L76655 | B3-4 | 2026-05-10 |
| OI-3401 | SPLICE, CRIMP, ENVIRONMENTAL, YELLOW | M81824/1-3 | EA | 9 | 4 | WO 26-121 | Y | L59257 | B3-5 | 2026-03-20 |
| OI-3409 | SOLDER SLEEVE, SHIELD OD .085-.170, 22 AWG LEAD | SST-24-22W | EA | 300 | 60 | WO 26-121 | Y | L40758 | B3-6 | 2026-04-12 |
| OI-3417 | SOLDER SLEEVE, SHIELD OD .170-.235, 22 AWG LEAD | SST-32-22W | EA | 85 | 0 |   | Y | L57936 | B4-1 | 2026-04-28 |
| OI-3506 | BACKSHELL, STR, STRAIN RELIEF, SHELL 09 | BS-3809-S | EA | 30 | 0 |   | Y | 2538 | C1-1 | 2026-04-10 |
| OI-3513 | BACKSHELL, STR, STRAIN RELIEF, SHELL 11 | BS-3811-S | EA | 40 | 6 | WO 26-118 | Y | 2498 | C1-2 | 2026-03-24 |
| OI-3519 | BACKSHELL, STR, STRAIN RELIEF, SHELL 13 | BS-3813-S | EA | 12 | 12 | WO 26-118 | Y | 2525 | C1-3 | 2026-03-18 |
| OI-3523 | BACKSHELL, STR, STRAIN RELIEF, SHELL 15 | BS-3815-S | EA | 3 | 0 |   | Y | 2452 | C1-4 | 2026-04-17 |
| OI-3525 | BACKSHELL, STR, STRAIN RELIEF, SHELL 17 | BS-3817-S | EA | 5 | 0 |   | Y | 2482 | C1-5 | 2026-05-07 |
| OI-3532 | BACKSHELL, STR, STRAIN RELIEF, SHELL 19 | BS-3819-S | EA | 8 | 0 |   | Y | 2542 | C1-6 | 2026-04-21 |
| OI-3537 | BACKSHELL, 90 DEG, STRAIN RELIEF, SHELL 09 | BS-3909-S | EA | 9 | 0 |   | Y | 2551 | C2-1 | 2026-02-08 |
| OI-3545 | BACKSHELL, 90 DEG, STRAIN RELIEF, SHELL 11 | BS-3911-S | EA | 4 | 0 |   | Y | 2450 | C2-2 | 2026-03-09 |
| OI-3546 | CAP, PLUG, SHELL 09 | DC-P09 | EA | 60 | 0 |   | Y | 2456 | C2-3 | 2026-05-09 |
| OI-3547 | CAP, PLUG, SHELL 11 | DC-P11 | EA | 20 | 0 |   | Y | 2452 | C2-4 | 2026-03-05 |
| OI-3550 | CAP, PLUG, SHELL 17 | DC-P17 | EA | 6 | 0 |   | Y | 2491 | C2-5 | 2026-05-08 |
| OI-3551 | CAP, PLUG, SHELL 19 | DC-P19 | EA | 4 | 0 |   | Y | 2550 | C2-6 | 2026-05-16 |
| OI-3558 | CAP, RECEPTACLE, SHELL 11 | DC-R11 | EA | 15 | 0 |   | Y | 2499 | C3-1 | 2026-02-20 |
| OI-3562 | CAP, RECEPTACLE, SHELL 19 | DC-R19 | EA | 2 | 0 |   | Y | 2462 | C3-2 | 2026-04-02 |
| OI-3706 | SHRINK TUBING, POLYOLEFIN, 1/8, BLACK | M23053/5-104-0 | FT | 210 | 0 |   | Y |   | D1-1 | 2026-05-10 |

… (18 more rows in the original file)

**Sheet: Reels**

| OILDALE INTERCONNECT CO. - STOCK STATUS, CABLE AND WIRE BY REEL |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Printed 06/09/2026 07:42. Available = on hand less allocated. |   |   |   |   |   |   |   |   |
| Reel | Part number | Measured ft | Allocated ft | To W.O. | Cert on file | Mfr lot | Rack | Last measured |
| R-0359 | M27500-24SB4T23 | 120 | 0 |   | N | UNKNOWN | W1-1 | 2026-05-11 |
| R-0388 | M27500-24SB4T23 | 132 | 0 |   | Y | K24-1162 | W1-2 | 2026-03-17 |
| R-0391 | M27500-24SB4T23 | 81 | 0 |   | Y | K24-1162 | W1-3 | 2026-02-05 |
| R-0402 | M27500-24SB4T23 | 38 | 0 |   | Y | K24-1162 | W1-4 | 2026-05-09 |
| R-0417 | M27500-24SB4T23 | 118 | 0 |   | Y | K25-0318 | W1-5 | 2026-04-03 |
| R-0418 | M27500-24SB4T23 | 77 | 0 |   | Y | K25-0318 | W1-6 | 2026-03-28 |
| R-0425 | M27500-24SB4T23 | 34 | 0 |   | Y | K25-0318 | W1-7 | 2026-05-02 |
| R-0431 | M27500-24SB4T23 | 150 | 150 | WO 26-118 | Y | K25-0318 | W2-1 | 2026-05-19 |
| R-0440 | M27500-24SB4T23 | 96 | 0 |   | Y | K25-0907 | W2-2 | 2026-04-09 |
| R-0446 | M27500-24SB4T23 | 58 | 0 |   | Y | K25-0907 | W2-3 | 2026-05-27 |
| R-0405 | M27500-24SB2T23 | 500 | 120 | WO 26-118 | Y | K25-0442 | W2-4 | 2026-02-09 |
| R-0412 | M27500-24SB3T23 | 210 | 0 |   | Y | K25-0611 | W2-5 | 2026-05-10 |
| R-0427 | M27500-24SB3T23 | 95 | 0 |   | Y | K25-0877 | W2-6 | 2026-03-25 |
| R-0399 | M27500-22SB2T23 | 140 | 0 |   | Y | K24-1390 | W2-7 | 2026-04-11 |
| R-0371 | TCK-24-TSP | 250 | 0 |   | Y | TK-8841 | W3-1 | 2026-05-21 |
| R-0433 | TCK-24-TSP | 160 | 0 |   | Y | TK-9027 | W3-2 | 2026-05-18 |
| R-0438 | TCJ-24-TSP | 190 | 0 |   | Y | TJ-4410 | W3-3 | 2026-02-02 |
| R-0420 | M22759/16-18-9 | 300 | 0 |   | Y | H18-6023 | W3-4 | 2026-03-11 |
| R-0367 | M27500-20SB2T23 | 88 | 0 |   | Y | K24-0718 | W3-5 | 2026-04-19 |
| R-0444 | M27500-22SB3T23 | 140 | 140 | WO 26-121 | Y | K25-0866 | W3-6 | 2026-04-21 |

## tool\_register\_2026-06-09.csv

[Open the file](inputs/tool_register_2026-06-09.csv) · CSV table, 2 KB

| Asset | Description | Model / Mil No. | Serial | Cal due | Location | Remarks |
|---|---|---|---|---|---|---|
| OI-T-011 | Crimp frame, 8 indent, 12-26 AWG | AF8 (M22520/1-01) | 114207 | 2026-11-04 | Crib 2 |   |
| OI-T-012 | Crimp frame, 8 indent, 12-26 AWG | AF8 (M22520/1-01) | 118833 | 2026-05-29 | Crib 2 | Out for calibration, back 15 June |
| OI-T-013 | Turret head | TH1A (M22520/1-02) | - | - | Crib 2 |   |
| OI-T-014 | Turret head | TH163 (M22520/1-04) | - | - | Crib 2 |   |
| OI-T-021 | Crimp frame, miniature, 20-32 AWG | AFM8 (M22520/2-01) | 60418 | 2026-12-01 | Crib 2 |   |
| OI-T-022 | Crimp frame, miniature, 20-32 AWG | AFM8 (M22520/2-01) | 61277 | 2026-09-18 | Crib 2 |   |
| OI-T-023 | Positioner | K13-1 (M22520/2-02) | - | - | Crib 2 |   |
| OI-T-024 | Positioner | K40 (M22520/2-07) | - | - | Crib 2 |   |
| OI-T-025 | Positioner | K41 (M22520/2-06) | - | - | Crib 2 |   |
| OI-T-026 | Positioner | K42 (M22520/2-09) | - | - | Crib 2 |   |
| OI-T-027 | Positioner | K43 (M22520/2-10) | - | - | Crib 2 |   |
| OI-T-031 | Splice crimper, red/blue/yellow nest | AD-1377 | 3309 | 2026-10-22 | Crib 1 |   |
| OI-T-035 | Hot air gun with solder sleeve reflector | - | 7712 | - | Bench 4 |   |
| OI-T-041 | Pull tester, 0-100 lbf | - | PT-226 | 2027-01-15 | QA bench |   |
| OI-T-044 | Automatic harness tester, 256 point | - | HT-09 | 2026-08-30 | Test |   |
| OI-T-046 | Insulation tester, 500/1000 V | - | MG-14 | 2026-08-30 | Test |   |
| OI-T-047 | Thermocouple simulator / indicator, J K T E | - | TS-3 | 2026-07-31 | Test |   |
| OI-T-051 | Insert/extract tool, plastic, size 22D | M81969/14-01 | - | - | Crib 1 | Stock 40 |
| OI-T-052 | Insert/extract tool, plastic, size 20 | M81969/14-10 | - | - | Crib 1 | Stock 22 |
| OI-T-053 | Insert/extract tool, plastic, size 16 | M81969/14-03 | - | - | Crib 1 | Stock 15 |
| OI-T-061 | Backshell torque wrench, 20-200 in-lb | - | TW-5 | 2026-12-12 | Crib 1 |   |
| OI-T-062 | Soft jaw connector pliers | - | - | - | Crib 1 |   |
| OI-T-070 | Form board, 4 x 12 ft, gridded | - | - | - | Floor | 2 available |
