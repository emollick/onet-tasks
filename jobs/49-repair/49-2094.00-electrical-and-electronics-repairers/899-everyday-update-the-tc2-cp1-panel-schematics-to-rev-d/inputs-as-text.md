# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BHS-TC2-E01\_RevC.dxf

[Open the file](inputs/BHS-TC2-E01_RevC.dxf) · CAD drawing (DXF), 116 KB

```
Drawing with 278 objects on the layers 0, Defpoints, BORDER, TITLE, LINEREF, WIRE_PWR, WIRE_AC, WIRE_DC, WIRE_GND, WIRENO, SYMBOL, TERMINAL, PLC, TEXT, XREF, TABLE, REV
Text in the drawing:
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
480VAC 3PH 60HZ FROM MCC-T1-2 BKT 4F, 30A
L1
1011
1012
L2
1021
1022
L3
1031
1032
32A
1051
1052
1061
1062
1071
1072
TB1
(403)
1091
1092
1101
1102
1111
1112
TB1
(404)
1131
1132
1141
1142
1151
1152
TB1
(405)
1171
1172
1181
1182
1191
1192
TB1
SHIELDED VFD CABLE
SHLD TO DRIVE GND
1211
1221
H1
H4
X1
X2
1212
1213
> TO 201  120VAC
1222
> TO 201  NEUTRAL
NOTES:
1. POWER CONDUCTORS 14 AWG THHN UNLESS NOTED.
2. DISC1 LINE SIDE 10 AWG.
3. TERMINALS TB1-1 THRU TB1-12 ARE IN PANEL TC2-CP1.
4. CB1-CB4 ARE MOTOR PROTECTORS, SET AT MOTOR FLA.
REV
DATE
DESCRIPTION
BY
CHK
APP
A
03/18/2014
ORIGINAL ISSUE
JSH
BHO
DCA
B
09/02/2016
ADDED PE-04 TC2-04 DISCHARGE (WO 16-07742)
JSH
BHO
DCA
C
06/14/2019
VFD4 REPLACES STARTER M4 (WO 19-04410)
CMI
BHO
DCA
HALVORSEN AIRPORT SERVICES, INC.
BAGGAGE SYSTEMS O&M  -  LAS VEGAS STATION
CONTROL PANEL TC2-CP1
TICKET COUNTER LINE TC2 (CONVEYORS TC2-01 THRU TC2-04)
```

## BHS-TC2-E02\_RevC.dxf

[Open the file](inputs/BHS-TC2-E02_RevC.dxf) · CAD drawing (DXF), 102 KB

```
Drawing with 223 objects on the layers 0, Defpoints, BORDER, TITLE, LINEREF, WIRE_PWR, WIRE_AC, WIRE_DC, WIRE_GND, WIRENO, SYMBOL, TERMINAL, PLC, TEXT, XREF, TABLE, REV
Text in the drawing:
201
202
203
204
205
206
207
208
209
210
211
212
213
214
215
216
217
218
219
220
221
222
223
224
FROM 121
FROM 122
120VAC
NEUTRAL
1213
1222
2021
ENCLOSURE LIGHT, DOOR SWITCH
2031
ENCLOSURE COOLING FAN, STAT SET 95F
2041
24VDC POWER SUPPLY
2061
2062
+24VDC
0VDC
24VDC BUS, 14 AWG
2071
PLC RACK POWER
2081
> TO 301  FIELD INPUT +24VDC
INPUT DEVICE SUPPLY
2091
E-STOP SAFETY RELAY
XREF 210, 211, 213, 215, 217, 220, 311
2101
2102
2103
E-STOP LOOP CHANNEL A
ES1 PANEL DOOR, ES2 TICKET COUNTER
2111
2112
2113
E-STOP LOOP CHANNEL B
ES1 PANEL DOOR, ES2 TICKET COUNTER
2103
2131
2132
2133
2134
E-STOP RESET, MONITORED START
FEEDBACK: STARTER NC AUX CONTACTS
2151
VFD4 SAFE TORQUE OFF, CHANNEL 1
(117)  FACTORY JUMPERS S+/S1/S2 REMOVED
2171
VFD4 SAFE TORQUE OFF, CHANNEL 2
(117)  FACTORY JUMPERS S+/S1/S2 REMOVED
2201
2202
> TO 402  OUTPUT MODULE +VDC
OUTPUT POWER, DROPS OUT ON E-STOP
0VDC BONDED AT PANEL GROUND BAR
0VDC TO 301, 402
REV
DATE
DESCRIPTION
BY
CHK
APP
A
03/18/2014
ORIGINAL ISSUE
JSH
BHO
DCA
B
09/02/2016
ADDED PE-04 TC2-04 DISCHARGE (WO 16-07742)
JSH
BHO
DCA
C
06/14/2019
VFD4 REPLACES STARTER M4 (WO 19-04410)
CMI
BHO
DCA
HALVORSEN AIRPORT SERVICES, INC.
BAGGAGE SYSTEMS O&M  -  LAS VEGAS STATION
CONTROL PANEL TC2-CP1
TICKET COUNTER LINE TC2 (CONVEYORS TC2-01 THRU TC2-04)
```

## BHS-TC2-E03\_RevC.dxf

[Open the file](inputs/BHS-TC2-E03_RevC.dxf) · CAD drawing (DXF), 107 KB

```
Drawing with 273 objects on the layers 0, Defpoints, BORDER, TITLE, LINEREF, WIRE_PWR, WIRE_AC, WIRE_DC, WIRE_GND, WIRENO, SYMBOL, TERMINAL, PLC, TEXT, XREF, TABLE, REV
Text in the drawing:
301
302
303
304
305
306
307
308
309
310
311
312
313
314
315
316
317
318
319
320
321
322
323
324
+24VDC
0VDC
FROM 208
FROM 206
2081
2062
1769-IQ16
LOCAL:1
ADDRESS
DESCRIPTION / PROGRAM TAG
XREF
DC COM 1
2062
DC COM 2
2062
IN 0
Local:1:I.Data.0
TC2-01 MOTOR PROTECTOR CB1 CLOSED
TC2_01_CB_OK
105
3031
IN 1
Local:1:I.Data.1
TC2-02 MOTOR PROTECTOR CB2 CLOSED
TC2_02_CB_OK
109
3041
IN 2
Local:1:I.Data.2
TC2-03 MOTOR PROTECTOR CB3 CLOSED
TC2_03_CB_OK
113
3051
IN 3
Local:1:I.Data.3
TC2-04 MOTOR PROTECTOR CB4 CLOSED
TC2_04_CB_OK
117
3061
IN 4
Local:1:I.Data.4
TC2-01 STARTER M1 RUNNING
TC2_01_Run_FB
403
3071
IN 5
Local:1:I.Data.5
TC2-02 STARTER M2 RUNNING
TC2_02_Run_FB
404
3081
IN 6
Local:1:I.Data.6
TC2-03 STARTER M3 RUNNING
TC2_03_Run_FB
405
3091
IN 7
Local:1:I.Data.7
TC2-04 VFD4 READY (OPENS ON FAULT)
TC2_04_VFD_Ready
117
3101
IN 8
Local:1:I.Data.8
E-STOP RELAY SR1 DROPPED OUT
TC2_EStop_Active
209
3111
IN 9
Local:1:I.Data.9
TC2-01 DISCHARGE PHOTO-EYE PE-01
TC2_01_PE_Disch
3121
IN 10
Local:1:I.Data.10
TC2-02 DISCHARGE PHOTO-EYE PE-02
TC2_02_PE_Disch
3141
IN 11
Local:1:I.Data.11
TC2-03 DISCHARGE PHOTO-EYE PE-03
TC2_03_PE_Disch
3161
IN 12
Local:1:I.Data.12
TC2-04 DISCHARGE PHOTO-EYE PE-04
TC2_04_PE_Disch
3181
IN 13
Local:1:I.Data.13
START PUSHBUTTON PB2, TICKET COUNTER
TC2_Start_PB
3201
IN 14
Local:1:I.Data.14
SPARE
IN 15
Local:1:I.Data.15
SPARE
REV
DATE
DESCRIPTION
BY
CHK
APP
A
03/18/2014
ORIGINAL ISSUE
JSH
BHO
DCA
B
09/02/2016
ADDED PE-04 TC2-04 DISCHARGE (WO 16-07742)
JSH
BHO
DCA
C
06/14/2019
VFD4 REPLACES STARTER M4 (WO 19-04410)
CMI
BHO
DCA
HALVORSEN AIRPORT SERVICES, INC.
BAGGAGE SYSTEMS O&M  -  LAS VEGAS STATION
CONTROL PANEL TC2-CP1
TICKET COUNTER LINE TC2 (CONVEYORS TC2-01 THRU TC2-04)
```

## BHS-TC2-E04\_RevC.dxf

[Open the file](inputs/BHS-TC2-E04_RevC.dxf) · CAD drawing (DXF), 104 KB

```
Drawing with 267 objects on the layers 0, Defpoints, BORDER, TITLE, LINEREF, WIRE_PWR, WIRE_AC, WIRE_DC, WIRE_GND, WIRENO, SYMBOL, TERMINAL, PLC, TEXT, XREF, TABLE, REV
Text in the drawing:
401
402
403
404
405
406
407
408
409
410
411
412
413
414
415
416
417
418
419
420
421
422
423
424
1769-OB16
LOCAL:2
2202
FROM 220
+VDC
DC COM
2062
0VDC FROM 206
2062
ADDRESS
DESCRIPTION / PROGRAM TAG
XREF
OUT 0
Local:2:O.Data.0
TC2-01 STARTER M1
TC2_01_Run
105, 213NC, 307
4031
OUT 1
Local:2:O.Data.1
TC2-02 STARTER M2
TC2_02_Run
109, 213NC, 308
4041
OUT 2
Local:2:O.Data.2
TC2-03 STARTER M3
TC2_03_Run
113, 213NC, 309
4051
OUT 3
Local:2:O.Data.3
TC2-04 VFD4 RUN FORWARD
TC2_04_VFD_Run
117
4061
OUT 4
Local:2:O.Data.4
SPARE
OUT 5
Local:2:O.Data.5
START-UP WARNING HORN HN1
TC2_Start_Horn
4081
OUT 6
Local:2:O.Data.6
JAM BEACON BN1
TC2_Jam_Beacon
4091
OUT 7
Local:2:O.Data.7
SYSTEM RUNNING LIGHT PL1
TC2_Run_Light
4101
OUT 8
Local:2:O.Data.8
SYSTEM FAULT LIGHT PL2
TC2_Fault_Light
4111
OUT 9
Local:2:O.Data.9
SPARE
OUT 10
Local:2:O.Data.10
SPARE
OUT 11
Local:2:O.Data.11
SPARE
OUT 12
Local:2:O.Data.12
SPARE
OUT 13
Local:2:O.Data.13
SPARE
OUT 14
Local:2:O.Data.14
SPARE
OUT 15
Local:2:O.Data.15
SPARE
VFD NOTES: TERMINAL 01-11 FACTORY JUMPER LEFT IN. SNK/SRC JUMPER SET TO SRC. SPEED REFERENCE IS INTERNAL PRESET (A410).
PL1, PL2 ARE ON PANEL DOOR. COILS 24VDC ELECTRONIC TYPE.
DRIVE SETTINGS
PARAM
NAME
VFD4
P031
MOTOR NP VOLTS
460 V
P032
MOTOR NP HERTZ
60 HZ
P033
MOTOR OL CURRENT
3.4 A
P034
MOTOR NP FLA
3.4 A
P036
MOTOR NP RPM
1725
P041
ACCEL TIME 1
3.0 S
P042
DECEL TIME 1
2.0 S
P043
MINIMUM FREQ
0.0 HZ
P044
MAXIMUM FREQ
60.0 HZ
P046
START SOURCE 1
2
P047
SPEED REFERENCE 1
7
t076
RELAY OUT1 SEL
0
t105
SAFETY OPEN EN
1
A410
PRESET FREQ 0
45.0 HZ
REV
DATE
DESCRIPTION
BY
CHK
APP
A
03/18/2014
ORIGINAL ISSUE
JSH
BHO
DCA
B
09/02/2016
ADDED PE-04 TC2-04 DISCHARGE (WO 16-07742)
JSH
BHO
DCA
C
06/14/2019
VFD4 REPLACES STARTER M4 (WO 19-04410)
CMI
BHO
DCA
HALVORSEN AIRPORT SERVICES, INC.
BAGGAGE SYSTEMS O&M  -  LAS VEGAS STATION
CONTROL PANEL TC2-CP1
TICKET COUNTER LINE TC2 (CONVEYORS TC2-01 THRU TC2-04)
```

## BHS-TC2-E05\_RevC.dxf

[Open the file](inputs/BHS-TC2-E05_RevC.dxf) · CAD drawing (DXF), 150 KB

```
Drawing with 539 objects on the layers 0, Defpoints, BORDER, TITLE, LINEREF, WIRE_PWR, WIRE_AC, WIRE_DC, WIRE_GND, WIRENO, SYMBOL, TERMINAL, PLC, TEXT, XREF, TABLE, REV
Text in the drawing:
BILL OF MATERIAL
ITEM
QTY
TAG
MFR
CATALOG NO
DESCRIPTION
1
1
ENC1
HOFFMAN
A483612LP
ENCLOSURE, 48X36X12, NEMA 12
2
1
DISC1
A-B
194E-A32-1753
LOAD SWITCH, 3P 32A, WITH DOOR HANDLE
3
4
CB1-CB4
A-B
140M-C2E-B40
MOTOR PROTECTOR, 2.5-4.0A
4
4
CB1-CB4
A-B
140M-C-AFA11
AUX CONTACT, 1NO 1NC, FRONT MOUNT
5
3
M1-M3
A-B
100-C09EJ10
CONTACTOR, 9A, 24VDC ELECTRONIC COIL, 1NO AUX
6
3
M1-M3
A-B
100-FA11
AUX CONTACT BLOCK, 1NO 1NC
7
1
VFD4
A-B
25B-D4P0N104
AC DRIVE, POWERFLEX 525, 480V 2HP 4.0A
8
1
CB5
A-B
1492-SPM2C030
CIRCUIT BREAKER, 2P 3A C-CURVE
9
1
CB6
A-B
1492-SPM1C030
CIRCUIT BREAKER, 1P 3A C-CURVE
10
1
XF1
SOLAHD
E750
CONTROL TRANSFORMER, 750VA, 480-120V
11
1
FU1
MERSEN
ATQR8
FUSE, CLASS CC TIME DELAY, 8A
12
2
FU2, FU3
BUSSMANN
GMA-2-R
FUSE, 5X20MM, 2A
13
2
FU4, FU5
BUSSMANN
GMA-4-R
FUSE, 5X20MM, 4A
14
4
FU2-FU5
PHOENIX
3004100
FUSE TERMINAL BLOCK, UK 5-HESI, 5X20MM
15
1
PS1
A-B
1606-XLE120E
POWER SUPPLY, 120/240VAC IN, 24VDC 5A
16
1
PLC1
A-B
1769-L33ER
COMPACTLOGIX 5370 CONTROLLER
17
1
PLC1
A-B
1769-PB2
PLC POWER SUPPLY, 24VDC IN
18
1
SLOT 1
A-B
1769-IQ16
INPUT MODULE, 16PT 24VDC
19
1
SLOT 2
A-B
1769-OB16
OUTPUT MODULE, 16PT 24VDC SOURCE
20
1
PLC1
A-B
1769-ECR
RIGHT END CAP
21
1
SR1
PILZ
750104
SAFETY RELAY, PNOZ S4, 24VDC, 3NO 1NC
22
2
ES1, ES2
A-B
800FP-MT44PX02
E-STOP OPERATOR, 40MM TWIST RELEASE, 2NC
23
1
PB1
A-B
800FP-F6PX10
PUSHBUTTON, BLUE, 1NO (RESET)
24
1
PB2
A-B
800FP-F3PX10
PUSHBUTTON, GREEN, 1NO (START)
25
2
PL1, PL2
A-B
800FP-P3PN3G / P4PN3R
PILOT LIGHT, 24VDC LED, GREEN / RED
26
4
PE-01 - PE-04
A-B
42EF-P2MPB-F4
PHOTO-EYE, POLARIZED RETRO, 24VDC, 4-PIN MICRO
27
4
PE-01 - PE-04
A-B
92-39
REFLECTOR, 3 IN ROUND
28
4
PE-01 - PE-04
A-B
889D-F4AC-5
CORDSET, 4-PIN DC MICRO, 5M
29
1
HN1
FEDERAL SIG
350-024-30
HORN, 24VDC
30
1
BN1
FEDERAL SIG
LP3M-012-048A
BEACON, LED AMBER, 12-48VDC
31
1
FAN1 / TS1
HOFFMAN
TFP61 / ATEMNO
FILTER FAN 115V / THERMOSTAT NO
32
1
LT1 / LS1
HOFFMAN
LEDA1S35 / ALFSWD
LED ENCLOSURE LIGHT / DOOR SWITCH
33
12
TB1
A-B
1492-J4
TERMINAL BLOCK, 4MM, GRAY
34
30
TB2
A-B
1492-J3
TERMINAL BLOCK, 2.5MM, GRAY
TERMINAL STRIP TB1
TERM
WIRE
PANEL SIDE
FIELD SIDE
1
1052
M1 2
MTR TC2-01 T1
2
1062
M1 4
MTR TC2-01 T2
3
1072
M1 6
MTR TC2-01 T3
4
1092
M2 2
MTR TC2-02 T1
5
1102
M2 4
MTR TC2-02 T2
6
1112
M2 6
MTR TC2-02 T3
7
1132
M3 2
MTR TC2-03 T1
8
1142
M3 4
MTR TC2-03 T2
9
1152
M3 6
MTR TC2-03 T3
10
1172
VFD4 U/T1
MTR TC2-04 T1
11
1182
VFD4 V/T2
MTR TC2-04 T2
12
1192
VFD4 W/T3
MTR TC2-04 T3
TERMINAL STRIP TB2
TERM
WIRE
PANEL SIDE
FIELD SIDE
1
2081
FU4
PE-01 BN
2
3121
IN 9
PE-01 BK
3
2062
0VDC
PE-01 BU
4
2081
FU4
PE-02 BN
5
3141
IN 10
PE-02 BK
6
2062
0VDC
PE-02 BU
7
2081
FU4
PE-03 BN
8
3161
IN 11
PE-03 BK
9
2062
0VDC
PE-03 BU
10
2081
FU4
PE-04 BN
11
3181
IN 12
PE-04 BK
12
2062
0VDC
PE-04 BU
13
2081
FU4
PB2 START
14
3201
IN 13
PB2 START
15
2102
ES1-12
ES2-11
16
2103
SR1 S12
ES2-12
17
2112
ES1-22
ES2-21
18
2113
SR1 S22
ES2-22
19
4081
OUT 5
HN1 +
20
2062
0VDC
HN1 -
21
4091
OUT 6
BN1 +
22
2062
0VDC
BN1 -
23

SPARE

24

SPARE

25

SPARE

26

SPARE

27

SPARE

28

SPARE

29

SPARE

30

SPARE

REV
DATE
DESCRIPTION
BY
CHK
APP
A
03/18/2014
ORIGINAL ISSUE
JSH
BHO
DCA
B
09/02/2016
ADDED PE-04 TC2-04 DISCHARGE (WO 16-07742)
JSH
BHO
DCA
C
06/14/2019
VFD4 REPLACES STARTER M4 (WO 19-04410)
CMI
BHO
DCA
HALVORSEN AIRPORT SERVICES, INC.
BAGGAGE SYSTEMS O&M  -  LAS VEGAS STATION
CONTROL PANEL TC2-CP1
TICKET COUNTER LINE TC2 (CONVEYORS TC2-01 THRU TC2-04)
```

## LV-ENG-014\_Panel\_Drawing\_Standard.docx

[Open the file](inputs/LV-ENG-014_Panel_Drawing_Standard.docx) · Word document, 37 KB

Halvorsen Airport Services, Inc. \| Las Vegas Station

**Panel Drawing Standard LV-ENG-014**

Issue 3, 05/22/2023. Owner: Dana Carr, Site Engineering. Applies to all baggage system control panel schematics.

#### 1. Sheets and files

- ANSI B, 17 x 11 in landscape, drawn 1:1 in model space. One DXF file per sheet.

- File name is drawing number, underscore, revision: BHS-TC2-E03_RevC.dxf.

- Plot file is one PDF for the panel with all sheets in order: BHS-TC2-CP1_RevC.pdf. Plot 17 x 11, full size, black on white.

- Do not save over an issued revision.

#### 2. Revisions

- All sheets of a panel carry the same revision letter. When one sheet changes, the whole set moves up.

- Add one line to the revision block on every sheet, same wording on each. Give the main changes and the work order number. Keep earlier lines.

- BY is the person drawing: first initial and first two letters of the last name. CHK and APP stay blank until the checker and the approver sign.

- DRAWN and ORIG DATE in the title block do not change.

- Cloud every change and tag it with the revision triangle (block REV_TRI, layer REV). Take off the clouds and triangles from the revision before.

#### 3. What the drawing shows

- The drawing shows the panel as it is wired today. Removed devices and wires come off the drawing. No strike-outs and no "removed" notes.

- Unused I/O points and terminals read SPARE. A failed point reads BAD POINT - DO NOT USE until the module is changed.

#### 4. Wire numbers

- A wire number is the line number where the wire is drawn, plus a sequence digit. Line 309, first wire: 3091.

- A number carries through terminals and splices. A branch off an existing wire keeps that wire's number.

- Existing wires keep their numbers unless they were re-labelled in the field.

#### 5. Devices and cross-references

- Device tags match the bill of material. Use the symbol blocks already in the files.

- Coils, relays and drives list every line where their contacts or terminals appear. Contacts and drive terminals give the line of the coil or the drive power section.

- Photo-eye terminals are in the order brown, black, blue.

- The bill of material and the terminal schedule are part of the drawing and are revised with it.

#### 6. Layers

| **Layer**             | **Use**                                   |
|-----------------------|-------------------------------------------|
| WIRE_PWR              | 480 VAC conductors                        |
| WIRE_AC               | 120 VAC control                           |
| WIRE_DC               | 24 VDC and 0 VDC                          |
| WIRE_GND              | Grounds                                   |
| WIRENO                | Wire numbers                              |
| LINEREF               | Line reference numbers                    |
| SYMBOL, TERMINAL, PLC | Devices, terminals, PLC modules           |
| TEXT, XREF            | Descriptions, cross-references            |
| TABLE                 | Bill of material, schedules, settings     |
| REV                   | Clouds and revision triangles             |
| BORDER, TITLE         | Sheet border, title block, revision block |

Text is style HAS (Arial). Match the height of the text beside it, not less than 0.06 in.

## TC2-CP1\_redlines\_2026-02-05.pdf

[Open the file](inputs/TC2-CP1_redlines_2026-02-05.pdf) · PDF, 1.2 MB

5 drawn or scanned pages (1,240 KB).

## WO\_26-01873\_completion.pdf

[Open the file](inputs/WO_26-01873_completion.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
WO 26-01873  BHS-TC2-CP1
Page 1
HALVORSEN AIRPORT SERVICES, INC.
Baggage Systems O&M - Las Vegas Station   |   WORK ORDER COMPLETION
Work order
26-01873
Status
WORK COMPLETE - DRAWINGS OPEN
Asset
BHS-TC2-CP1, control panel, ticket counter line
TC2
Type / priority
Corrective + modification / 2
Opened
01/20/2026 by Jennifer Robinson, BHS Operations
Work window
02/03/2026 - 02/05/2026, 2300-0430
Lead tech
Caleb Mitchell
Second tech
Sophia Santiago
PLC changes
Alice Hernandez
Lockout
MCC-T1-2 bucket 4F, LOTO permit 26-0211
Problem reported
Contactor M3 (TC2-03) chattering and dropping out. TC2-03 also runs across the line while TC2-04 is on a drive, so bags jam at the
merge. Operations asked for TC2-03 to be matched to TC2-04 and for a jam eye at the merge. During the first night PS1 was found
at 22.1 VDC under load and the TC2 jam beacon would not light.
Work performed
1. Removed starter M3 and its aux block. Installed VFD3, PowerFlex 525, in the M3 space. CB3 stays, dial at 3.4 A. Pulled new
shielded VFD cable to motor TC2-03, shield landed at the drive ground.
2. M3 NC aux taken out of the SR1 reset loop. VFD3 safe torque off jumpered from VFD4 S1 and S2 to VFD3 S1 and S2. VFD3
factory safety jumpers removed. 01-11 jumper left in, SNK/SRC jumper set to SRC.
3. VFD3 relay 1 (R1-R2) wired to IN 6 in place of the M3 aux. OUT 2 now gives VFD3 run forward.
4. Replaced PS1, 5 A unit, with 10 A unit from stores (5 A no longer stocked). CB6 changed from 3 A to 6 A to suit. Output set to
24.1 VDC.
5. Beacon BN1: OUT 6 has no output with the point LED on. Moved to OUT 9, new wire 4121 from the module to TB2-21. OUT 6 left
empty. Module to be changed at the next shutdown.
6. Installed PE-05 at the TC2-04 merge, wired to IN 14.
7. Start button PB2 found landed on TB2-28 and TB2-29, not 13 and 14 as drawn. Works correctly. Left as found.
Parts issued
Qty
UM
Catalog no
Description
Used for
1
EA
25B-D4P0N104
AC DRIVE, POWERFLEX 525, 480V 2HP 4.0A
VFD3
1
EA
1606-XLE240E
POWER SUPPLY, 120/240VAC IN, 24VDC 10A
PS1
1
EA
1492-SPM1C060
CIRCUIT BREAKER, 1P 6A C-CURVE
CB6
1
EA
42EF-P2MPB-F4
PHOTO-EYE, POLARIZED RETRO, 24VDC, 4-PIN MICRO
PE-05
1
EA
92-39
REFLECTOR, 3 IN ROUND
PE-05
1
EA
889D-F4AC-5
CORDSET, 4-PIN DC MICRO, 5M
PE-05
65
FT
CBL-VFD-14-4S
CABLE, VFD, 14 AWG 4/C SHIELDED
MTR TC2-03
1
PK
FER-16-100
FERRULE, 16 AWG, 100/PK
SHOP STOCK
1
RL
LBL-WM-050
WIRE MARKER LABEL, 1/2 IN
SHOP STOCK
Parts removed
Qty
Catalog no
Description
From
Disposition
1
100-C09EJ10
CONTACTOR, 9A, 24VDC
M3
SCRAP
1
100-FA11
AUX CONTACT BLOCK, 1NO 1NC
M3
STORES
1
1606-XLE120E
POWER SUPPLY, 24VDC 5A
PS1
SCRAP
1
1492-SPM1C030
CIRCUIT BREAKER, 1P 3A
CB6
STORES

--- page 2 of 2 ---
WO 26-01873  BHS-TC2-CP1
Page 2
VFD3 settings as left 02/05/2026
Param
Name
VFD3
P031
MOTOR NP VOLTS
460 V
P032
MOTOR NP HERTZ
60 HZ
P033
MOTOR OL CURRENT
3.4 A
P034
MOTOR NP FLA
3.4 A
P036
MOTOR NP RPM
1740
P041
ACCEL TIME 1
2.0 S
P042
DECEL TIME 1
1.5 S
P043
MINIMUM FREQ
0.0 HZ
P044
MAXIMUM FREQ
60.0 HZ
P046
START SOURCE 1
2
P047
SPEED REFERENCE 1
7
t076
RELAY OUT1 SEL
0
t105
SAFETY OPEN EN
1
A410
PRESET FREQ 0
52.0 HZ
Program changes, TC2_CP1 (downloaded 02/05/2026, A. Hernandez)
Address
Was
Now
Description
Local:1:I.Data.6
TC2_03_Run_FB
TC2_03_VFD_Ready
TC2-03 VFD3 READY (OPENS ON FAULT)
Local:1:I.Data.14
SPARE
TC2_04_PE_Jam
TC2-04 MERGE JAM PHOTO-EYE PE-05
Local:2:O.Data.2
TC2_03_Run
TC2_03_VFD_Run
TC2-03 VFD3 RUN FORWARD
Local:2:O.Data.6
TC2_Jam_Beacon
not used
BAD POINT
Local:2:O.Data.9
SPARE
TC2_Jam_Beacon
JAM BEACON BN1
Checkout
E-stop from ES1 and ES2 drops SR1, both drives and the output module supply. Reset OK. TC2-03 rotation correct, 2.9 A running at
52 Hz. I/O checked point to point for IN 6, IN 13, IN 14, OUT 2 and OUT 9. Line returned to Operations 02/05/2026 0415, accepted
by Priya Cruz.
Open items
1. Drawings BHS-TC2-E01 through E05 to be updated from redlines dated 2/5/26.
2. Change 1769-OB16 in slot 2 at next shutdown (WO 26-02240).
Completed by: C. Mitchell 02/05/2026      Reviewed by: B. Howell 02/06/2026
```
