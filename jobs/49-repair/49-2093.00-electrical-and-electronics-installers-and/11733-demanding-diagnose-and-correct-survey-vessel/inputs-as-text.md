# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_RB-401\_Electronics\_Drawings\_RevC.pdf

[Open the file](inputs/01_RB-401_Electronics_Drawings_RevC.pdf) · PDF, 23 KB

```
--- page 1 of 3 ---
MILL COVE HYDROGRAPHIC, INC.
JACKSONVILLE, FL
R/V RIBAULT  -  NAV, COMMS & SONAR ELECTRONICS
POWER DISTRIBUTION & EQUIPMENT LIST
DWG NO
RB-401
SHEET
1 OF 3
REV
C
SIZE
B (11x17)
DRAWN
P. TANAKA
REV
DATE
DESCRIPTION
BY
A
03 APR 2019
AS DELIVERED
PT
B
22 AUG 2023
SC-220 COMPASS, AP-60, A200 AIS, LT-100 SATCOM FITTED
PT
C
12 MAR 2026
MB-400 SONAR ADDED. TALLEYRAND MARINE ELEC. WO 26-0318
JP
EQUIPMENT LIST
REF
EQUIPMENT
MAKER / MODEL
LOCATION
BKR
AMP
SUPPLY WIRE
SC1
SATELLITE COMPASS
NORVANE SC-220
PROCESSOR: CONSOLE / ANT: PAD 1
N1
5
14 AWG, 3.1 m
BU1
NMEA BUFFER 1-IN 4-OUT
CORDELL NB-14
CONSOLE, DIN RAIL
N2
3
16 AWG, 2.8 m
AP1
AUTOPILOT
STEERWELL AP-60
CONSOLE / STEERING FLAT
N3
15
12 AWG, 4.0 m
RD1
RADAR, 4 kW X-BAND
FATHOM & BRAY FB-1240
DISPLAY: CONSOLE / SCANNER: PAD 2
N4
15
12 AWG, 3.4 m
AI1
AIS CLASS A
HALYARD A200
CONSOLE / ANT: PADS 4 & 10
N5
7.5
14 AWG, 3.2 m
VH1
VHF-DSC, 25 W (WORKING + CH 16)
KESTRIN VR-25D
OVERHEAD / ANT: PAD 5
N6
10
12 AWG, 4.6 m
VH2
VHF, 25 W (CREW), OWN GNSS
KESTRIN VR-25G
OVERHEAD / ANT: PAD 6
N7
10
12 AWG, 4.6 m
SAT1
SATCOM DATA TERMINAL
MERIDEL LT-100
CONSOLE / ANT: PAD 9
N8
5
14 AWG, 3.0 m
PL1
SURVEY / CHART COMPUTER
MCH BUILD 7, VIA ISOLATED ADAPTOR UA1
SURVEY DESK
N9
10
12 AWG, 5.2 m
MB1
MULTIBEAM SONAR TOPSIDE
DELTASONDE MB-400
SURVEY DESK / HEAD: BOW POLE
N10
10
12 AWG, 5.4 m
ES1
SINGLE-BEAM SOUNDER
FATHOM & BRAY DS-3
CONSOLE / XDCR: STBD HULL
N2
-
(WITH BU1)
12 V DC DISTRIBUTION (ONE LINE)
NAV BANK
12 V, 2 x 100 Ah AGM
HOUSE BANK
12 V, 3 x 115 Ah AGM
ALTERNATOR, STBD
14 V, 120 A
VSR1
140 A
NAV PANEL
MAIN 60 A
BREAKERS N1-N10
HOUSE PANEL
H4 A-FRAME WINCH
PUMP, 150 A FUSE
H1-H3 LTG, PUMPS
DC NEGATIVE BONDED TO HULL AT ONE POINT, STBD ENGINE ROOM BUS
SERIAL DATA FLOW (SEE SHEET 2)
SC1
COMPASS
BU1
BUFFER
AP1
HDG
RD1
HDG
AI1
SENSOR 1
PL1
COM1
VH1
DSC POSITION
MB1
COM2 + PPS
PORT 1
PORT 2
PORT 3
PPS
PORT 1 TAP (REV C)
ES1
DEPTH DBT
COM2
NOTES
1. ALL SUPPLY WIRE TINNED MARINE GRADE, DUPLEX, YELLOW/RED JACKET. LENGTHS ARE ONE WAY, PANEL TO UNIT.
2. NAV PANEL NEGATIVE BUS IN CONSOLE BEHIND TB2. BOND TO HULL IS IN THE ENGINE ROOM ONLY.
3. ENGINE DATA NETWORK (PORT/STBD GATEWAYS TO HELM DISPLAY) IS SEPARATE. SEE ENGINE BUILDER DWG 7714.
4. DWG SETS HELD: CONSOLE LOCKER (11x17), SHOP FILE, OPS OFFICE.

--- page 2 of 3 ---
MILL COVE HYDROGRAPHIC, INC.
JACKSONVILLE, FL
R/V RIBAULT  -  NAV, COMMS & SONAR ELECTRONICS
SERIAL DATA INTERCONNECTION
DWG NO
RB-401
SHEET
2 OF 3
REV
C
SIZE
B (11x17)
DRAWN
P. TANAKA
REV
DATE
DESCRIPTION
BY
A
03 APR 2019
AS DELIVERED
PT
B
22 AUG 2023
SC-220 COMPASS, AP-60, A200 AIS, LT-100 SATCOM FITTED
PT
C
12 MAR 2026
MB-400 SONAR ADDED. TALLEYRAND MARINE ELEC. WO 26-0318
JP
SC1  NORVANE SC-220 PROCESSOR
PORT 1
PORT 2
PORT 3
PPS
TX1A   J2-1
TX1B   J2-2
SIG GND   J2-3
TX2A   J2-4
TX2B   J2-5
SIG GND   J2-6
TXD3   J2-7
SIG GND   J2-8
PPS OUT   J4 CTR
PPS RTN   J4 SHD
C201
SCRN TO TB2 END ONLY
C202
SCRN TO TB2 END ONLY
C203
SCRN TO TB2 END ONLY
C204 COAX
TB2 (CONSOLE)
1
TX1A
2
TX1B
3
SIG GND
4
TX2A
5
TX2B
6
SIG GND
7
TXD3
8
SIG GND
9
PPS OUT
10
PPS RTN
11
SPARE
12
SPARE
BU1  CORDELL NB-14
J1-1  IN A
J1-2  IN B
C205
TB3 (CONSOLE)
OUT1A  J2-1
1
OUT1A
OUT1B  J2-2
2
OUT1B
OUT2A  J2-3
3
OUT2A
OUT2B  J2-4
4
OUT2B
OUT3A  J2-5
5
OUT3A
OUT3B  J2-6
6
OUT3B
OUT4A  J2-7
7
OUT4A
OUT4B  J2-8
8
OUT4B
C206
AP1
STEERWELL AP-60
J3-1 HDG A
J3-2 HDG B
C207
RD1
FATHOM & BRAY FB-1240
J5-1 HDG A
J5-2 HDG B
C208
AI1
HALYARD A200
J2-1 S1 IN-A
J2-2 S1 IN-B
C209
OUT4 SPARE
PL1 / UA1
COM1 ISOLATED ADAPTOR
A
B
C210
VH1
KESTRIN VR-25D
NMEA IN A  YEL
NMEA IN B  GRN
C211
MB1
DELTASONDE MB-400 TOPSIDE
COM2  DB9-2  RXD
COM2  DB9-5  SIG GND
PPS BNC  CTR
PPS BNC  SHD
C212
C213 COAX
TX1B NOT CARRIED TO MB1 (RS-232 INPUT, SINGLE ENDED).
SPARE CORE OF C212 CUT BACK AT BOTH ENDS.  J. PAPADAKIS 3/12/26
NOTES
1. DOT = JOINED. CROSSING LINES WITHOUT A DOT ARE NOT JOINED.
2. TB2 AND TB3 SHARE ONE DIN RAIL IN THE CONSOLE, 150 mm APART.
3. SERIAL CABLE: 1-PAIR 22 AWG TWISTED, OVERALL FOIL + DRAIN, UNO.
    DRAIN TO CONSOLE GROUND BAR AT TB2/TB3 END, CUT BACK AT UNIT END.
4. CONDUCTOR COLOURS AND LENGTHS: SEE WIRE LIST RB-401-WL.
5. PORT SETTINGS ARE NOT SHOWN ON THIS DRAWING. SEE SETTINGS FILE.
6. ES1 TO PL1 COM2 IS A MAKER-SUPPLIED LEAD. NOT SHOWN.
7. RED = ADDED AT REV C.

--- page 3 of 3 ---
MILL COVE HYDROGRAPHIC, INC.
JACKSONVILLE, FL
R/V RIBAULT  -  NAV, COMMS & SONAR ELECTRONICS
ANTENNA ARRANGEMENT
DWG NO
RB-401
SHEET
3 OF 3
REV
B
SIZE
B (11x17)
DRAWN
P. TANAKA
REV
DATE
DESCRIPTION
BY
A
03 APR 2019
AS DELIVERED
PT
B
22 AUG 2023
SC-220 COMPASS, AP-60, A200 AIS, LT-100 SATCOM FITTED
PT
PLAN ON HARDTOP  (BOW TO RIGHT)   1:29
HARDTOP
CL
AFT GANTRY
1
SC1
2
RADAR
3
SPARE
4
AIS VHF
5
VHF-1
6
VHF-2
7
SPARE
8
SPARE
9
SATCOM
10
AIS GNSS
X = 0.20 (MAST)
ELEVATION, STBD SIDE   1:33
PAD 1
PAD 2
PAD 3
PAD 4
PAD 5
PAD 6
PAD 7
PAD 8
PAD 9
PAD 10
Z = 0  HARDTOP SKIN
PAD SCHEDULE (m, TO MOUNTING CENTRES)
PAD
X fwd
Y stbd
Z up
FITTED (REV B)
ROUTE m
1
+1.55
-0.55
0.60
SC1
MAKER
2
+0.20
+0.00
2.60
RADAR
MAKER
3
+0.20
-0.75
0.95
SPARE
7.2
4
+0.20
+0.75
0.95
AIS VHF
7.2
5
-1.25
-1.00
0.10
VHF-1
8.1
6
-1.35
+1.10
0.10
VHF-2
8.4
7
+0.90
+1.15
0.10
SPARE
6.1
8
-1.50
-0.25
2.35
SPARE
9.6
9
-3.90
+0.00
1.20
SATCOM
9.9
10
+1.75
+0.90
0.10
AIS GNSS
6.4
ANTENNA CABLES AS FITTED (CUT LENGTH)
ANTENNA
CABLE
LENGTH m
VHF-1
RG-213, PL-259
9.0
VHF-2
RG-213, PL-259
9.0
AIS VHF
RG-213, PL-259
9.0
AIS GNSS
MAKER LEAD, TNC
10.0
SATCOM
MAKER LEAD, TNC
10.0
NOTES
1. X = 0 IS 0.20 m AFT OF MAST CENTRE. Z = 0 IS HARDTOP SKIN.
2. ROUTE = CABLE RUN, PAD TO UNIT, VIA MAST GLAND, INCL. DRIP LOOP
    AND SERVICE SLACK. NO IN-LINE JOINTS ABOVE THE GLAND.
3. ALL PADS CARRY THE SAME 1"-14 THREADED STUB.
4. PAD 2 HEIGHT IS TO CENTRE OF THE SCANNER ARRAY. PAD 8 IS ON A
    FIXED 2.25 m POLE (FORMER ANCHOR LIGHT).
5. VHF-2 AND AIS VHF ARE 1.0 m STUB WHIPS. VHF-1 IS A 2.4 m WHIP.
```

## 02\_RB-401\_RevC.dxf

[Open the file](inputs/02_RB-401_RevC.dxf) · CAD drawing (DXF), 150 KB

```
Drawing with 787 objects on the layers 0, Defpoints, BORDER, EQUIP, WIRE, SCREEN, TEXT, REV-C, DIM, GRID
Text in the drawing:
MILL COVE HYDROGRAPHIC, INC.
JACKSONVILLE, FL
R/V RIBAULT  -  NAV, COMMS & SONAR ELECTRONICS
POWER DISTRIBUTION & EQUIPMENT LIST
DWG NO
RB-401
SHEET
1 OF 3
REV
C
SIZE
B (11x17)
DRAWN
P. TANAKA
REV
DATE
DESCRIPTION
BY
A
03 APR 2019
AS DELIVERED
PT
B
22 AUG 2023
SC-220 COMPASS, AP-60, A200 AIS, LT-100 SATCOM FITTED
PT
C
12 MAR 2026
MB-400 SONAR ADDED. TALLEYRAND MARINE ELEC. WO 26-0318
JP
EQUIPMENT LIST
REF
EQUIPMENT
MAKER / MODEL
LOCATION
BKR
AMP
SUPPLY WIRE
SC1
SATELLITE COMPASS
NORVANE SC-220
PROCESSOR: CONSOLE / ANT: PAD 1
N1
5
14 AWG, 3.1 m
BU1
NMEA BUFFER 1-IN 4-OUT
CORDELL NB-14
CONSOLE, DIN RAIL
N2
3
16 AWG, 2.8 m
AP1
AUTOPILOT
STEERWELL AP-60
CONSOLE / STEERING FLAT
N3
15
12 AWG, 4.0 m
RD1
RADAR, 4 kW X-BAND
FATHOM & BRAY FB-1240
DISPLAY: CONSOLE / SCANNER: PAD 2
N4
15
12 AWG, 3.4 m
AI1
AIS CLASS A
HALYARD A200
CONSOLE / ANT: PADS 4 & 10
N5
7.5
14 AWG, 3.2 m
VH1
VHF-DSC, 25 W (WORKING + CH 16)
KESTRIN VR-25D
OVERHEAD / ANT: PAD 5
N6
10
12 AWG, 4.6 m
VH2
VHF, 25 W (CREW), OWN GNSS
KESTRIN VR-25G
OVERHEAD / ANT: PAD 6
N7
10
12 AWG, 4.6 m
SAT1
SATCOM DATA TERMINAL
MERIDEL LT-100
CONSOLE / ANT: PAD 9
N8
5
14 AWG, 3.0 m
PL1
SURVEY / CHART COMPUTER
MCH BUILD 7, VIA ISOLATED ADAPTOR UA1
SURVEY DESK
N9
10
12 AWG, 5.2 m
MB1
MULTIBEAM SONAR TOPSIDE
DELTASONDE MB-400
SURVEY DESK / HEAD: BOW POLE
N10
10
12 AWG, 5.4 m
ES1
SINGLE-BEAM SOUNDER
FATHOM & BRAY DS-3
CONSOLE / XDCR: STBD HULL
N2
-
(WITH BU1)
12 V DC DISTRIBUTION (ONE LINE)
NAV BANK
12 V, 2 x 100 Ah AGM
HOUSE BANK
12 V, 3 x 115 Ah AGM
ALTERNATOR, STBD
14 V, 120 A
VSR1
140 A
NAV PANEL
MAIN 60 A
BREAKERS N1-N10
HOUSE PANEL
H4 A-FRAME WINCH
PUMP, 150 A FUSE
H1-H3 LTG, PUMPS
DC NEGATIVE BONDED TO HULL AT ONE POINT, STBD ENGINE ROOM BUS
SERIAL DATA FLOW (SEE SHEET 2)
SC1
COMPASS
BU1
BUFFER
AP1
HDG
RD1
HDG
AI1
SENSOR 1
PL1
COM1
VH1
DSC POSITION
MB1
COM2 + PPS
PORT 1
PORT 2
PORT 3
PPS
PORT 1 TAP (REV C)
ES1
DEPTH DBT
COM2
NOTES
1. ALL SUPPLY WIRE TINNED MARINE GRADE, DUPLEX, YELLOW/RED JACKET. LENGTHS ARE ONE WAY, PANEL TO UNIT.
2. NAV PANEL NEGATIVE BUS IN CONSOLE BEHIND TB2. BOND TO HULL IS IN THE ENGINE ROOM ONLY.
3. ENGINE DATA NETWORK (PORT/STBD GATEWAYS TO HELM DISPLAY) IS SEPARATE. SEE ENGINE BUILDER DWG 7714.
4. DWG SETS HELD: CONSOLE LOCKER (11x17), SHOP FILE, OPS OFFICE.
MILL COVE HYDROGRAPHIC, INC.
JACKSONVILLE, FL
R/V RIBAULT  -  NAV, COMMS & SONAR ELECTRONICS
SERIAL DATA INTERCONNECTION
DWG NO
RB-401
SHEET
2 OF 3
REV
C
SIZE
B (11x17)
DRAWN
P. TANAKA
REV
DATE
DESCRIPTION
BY
A
03 APR 2019
AS DELIVERED
PT
B
22 AUG 2023
SC-220 COMPASS, AP-60, A200 AIS, LT-100 SATCOM FITTED
PT
C
12 MAR 2026
MB-400 SONAR ADDED. TALLEYRAND MARINE ELEC. WO 26-0318
JP
SC1  NORVANE SC-220 PROCESSOR
PORT 1
PORT 2
PORT 3
PPS
TX1A   J2-1
TX1B   J2-2
SIG GND   J2-3
TX2A   J2-4
TX2B   J2-5
SIG GND   J2-6
TXD3   J2-7
SIG GND   J2-8
PPS OUT   J4 CTR
PPS RTN   J4 SHD
C201
SCRN TO TB2 END ONLY
C202
SCRN TO TB2 END ONLY
C203
SCRN TO TB2 END ONLY
C204 COAX
TB2 (CONSOLE)
1
TX1A
2
TX1B
3
SIG GND
4
TX2A
5
TX2B
6
SIG GND
7
TXD3
8
SIG GND
9
PPS OUT
10
PPS RTN
11
SPARE
12
SPARE
BU1  CORDELL NB-14
J1-1  IN A
J1-2  IN B
C205
TB3 (CONSOLE)
OUT1A  J2-1
1
OUT1A
OUT1B  J2-2
2
OUT1B
OUT2A  J2-3
3
OUT2A
OUT2B  J2-4
4
OUT2B
OUT3A  J2-5
5
OUT3A
OUT3B  J2-6
6
OUT3B
OUT4A  J2-7
7
OUT4A
OUT4B  J2-8
8
OUT4B
C206
AP1

STEERWELL AP-60
J3-1 HDG A
J3-2 HDG B
C207
RD1

FATHOM & BRAY FB-1240
J5-1 HDG A
J5-2 HDG B
C208
AI1

HALYARD A200
J2-1 S1 IN-A
J2-2 S1 IN-B
C209
OUT4 SPARE
PL1 / UA1

COM1 ISOLATED ADAPTOR
A
B
C210
VH1

KESTRIN VR-25D
NMEA IN A  YEL
NMEA IN B  GRN
C211
MB1
DELTASONDE MB-400 TOPSIDE
COM2  DB9-2  RXD
COM2  DB9-5  SIG GND
PPS BNC  CTR
PPS BNC  SHD
C212
C213 COAX
TX1B NOT CARRIED TO MB1 (RS-232 INPUT, SINGLE ENDED).
SPARE CORE OF C212 CUT BACK AT BOTH ENDS.  J. PAPADAKIS 3/12/26
NOTES
1. DOT = JOINED. CROSSING LINES WITHOUT A DOT ARE NOT JOINED.
2. TB2 AND TB3 SHARE ONE DIN RAIL IN THE CONSOLE, 150 mm APART.
3. SERIAL CABLE: 1-PAIR 22 AWG TWISTED, OVERALL FOIL + DRAIN, UNO.
    DRAIN TO CONSOLE GROUND BAR AT TB2/TB3 END, CUT BACK AT UNIT END.
4. CONDUCTOR COLOURS AND LENGTHS: SEE WIRE LIST RB-401-WL.
5. PORT SETTINGS ARE NOT SHOWN ON THIS DRAWING. SEE SETTINGS FILE.
6. ES1 TO PL1 COM2 IS A MAKER-SUPPLIED LEAD. NOT SHOWN.
7. RED = ADDED AT REV C.
MILL COVE HYDROGRAPHIC, INC.
JACKSONVILLE, FL
R/V RIBAULT  -  NAV, COMMS & SONAR ELECTRONICS
ANTENNA ARRANGEMENT
DWG NO
RB-401
SHEET
3 OF 3
REV
B
SIZE
B (11x17)
DRAWN
P. TANAKA
REV
DATE
DESCRIPTION
BY
A
03 APR 2019
AS DELIVERED
PT
B
22 AUG 2023
SC-220 COMPASS, AP-60, A200 AIS, LT-100 SATCOM FITTED
PT
PLAN ON HARDTOP  (BOW TO RIGHT)   1:29
HARDTOP
CL
AFT GANTRY
1
SC1
2
RADAR
3
SPARE
4
AIS VHF
5
VHF-1
6
VHF-2
7
SPARE
8
SPARE
9
SATCOM
10
AIS GNSS
X = 0.20 (MAST)
ELEVATION, STBD SIDE   1:33
PAD 1
PAD 2
PAD 3
PAD 4
PAD 5
PAD 6
PAD 7
PAD 8
PAD 9
PAD 10
Z = 0  HARDTOP SKIN
PAD SCHEDULE (m, TO MOUNTING CENTRES)
PAD
X fwd
Y stbd
Z up
FITTED (REV B)
ROUTE m
1
+1.55
-0.55
0.60
SC1
MAKER
2
+0.20
+0.00
2.60
RADAR
MAKER
3
+0.20
-0.75
0.95
SPARE
7.2
4
+0.20
+0.75
0.95
AIS VHF
7.2
5
-1.25
-1.00
0.10
VHF-1
8.1
6
-1.35
+1.10
0.10
VHF-2
8.4
7
+0.90
+1.15
0.10
SPARE
6.1
8
-1.50
-0.25
2.35
SPARE
9.6
9
-3.90
+0.00
1.20
SATCOM
9.9
10
+1.75
+0.90
0.10
AIS GNSS
6.4
ANTENNA CABLES AS FITTED (CUT LENGTH)
ANTENNA
CABLE
LENGTH m
VHF-1
RG-213, PL-259
9.0
VHF-2
RG-213, PL-259
9.0
AIS VHF
RG-213, PL-259
9.0
AIS GNSS
MAKER LEAD, TNC
10.0
SATCOM
MAKER LEAD, TNC
10.0
NOTES
1. X = 0 IS 0.20 m AFT OF MAST CENTRE. Z = 0 IS HARDTOP SKIN.
2. ROUTE = CABLE RUN, PAD TO UNIT, VIA MAST GLAND, INCL. DRIP LOOP
    AND SERVICE SLACK. NO IN-LINE JOINTS ABOVE THE GLAND.
3. ALL PADS CARRY THE SAME 1"-14 THREADED STUB.
4. PAD 2 HEIGHT IS TO CENTRE OF THE SCANNER ARRAY. PAD 8 IS ON A
    FIXED 2.25 m POLE (FORMER ANCHOR LIGHT).
5. VHF-2 AND AIS VHF ARE 1.0 m STUB WHIPS. VHF-1 IS A 2.4 m WHIP.
```

## 03\_RB-401-WL\_Wire\_List\_RevC.xlsx

[Open the file](inputs/03_RB-401-WL_Wire_List_RevC.xlsx) · Excel workbook, 9 KB

**Sheet: Wire list**

| RB-401-WL  R/V Ribault serial wire list, Rev C, 12 March 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Cable | Wire no. | Colour | Type | From | To | Signal | Length m | Rev | Remarks |
| C201 | C201-1 | WHT | 22 AWG 3-core, foil + drain | SC1 J2-1 | TB2-1 | TX1A | 1.2 | B |   |
| C201 | C201-2 | BLU | 22 AWG 3-core, foil + drain | SC1 J2-2 | TB2-2 | TX1B | 1.2 | B |   |
| C201 | C201-3 | BLK | 22 AWG 3-core, foil + drain | SC1 J2-3 | TB2-3 | SIG GND | 1.2 | B |   |
| C202 | C202-1 | WHT | 22 AWG 3-core, foil + drain | SC1 J2-4 | TB2-4 | TX2A | 1.2 | B |   |
| C202 | C202-2 | BLU | 22 AWG 3-core, foil + drain | SC1 J2-5 | TB2-5 | TX2B | 1.2 | B |   |
| C202 | C202-3 | BLK | 22 AWG 3-core, foil + drain | SC1 J2-6 | TB2-6 | SIG GND | 1.2 | B |   |
| C203 | C203-1 | WHT | 22 AWG 3-core, foil + drain | SC1 J2-7 | TB2-7 | TXD3 | 1.2 | B |   |
| C203 | C203-2 | BLK | 22 AWG 3-core, foil + drain | SC1 J2-8 | TB2-8 | SIG GND | 1.2 | B |   |
| C203 | C203-3 | BLU | 22 AWG 3-core, foil + drain | - | - | Spare | 1.2 | B | Cut back both ends |
| C204 | C204-1 | CTR | RG-58 C/U | SC1 J4 CTR | TB2-9 | PPS OUT | 1.3 | C |   |
| C204 | C204-2 | SHD | RG-58 C/U | SC1 J4 SHD | TB2-10 | PPS RTN | 1.3 | C |   |
| C205 | C205-1 | WHT | 22 AWG twisted pair | TB2-1 | BU1 J1-1 | TX1A | 0.3 | B |   |
| C205 | C205-2 | BLU | 22 AWG twisted pair | TB2-2 | BU1 J1-2 | TX1B | 0.3 | B |   |
| C206 | C206-1 | WHT | 22 AWG twisted pairs | BU1 J2-1 | TB3-1 | OUT1A | 0.3 | B |   |
| C206 | C206-2 | BLU | 22 AWG twisted pairs | BU1 J2-2 | TB3-2 | OUT1B | 0.3 | B |   |
| C206 | C206-3 | WHT | 22 AWG twisted pairs | BU1 J2-3 | TB3-3 | OUT2A | 0.3 | B |   |
| C206 | C206-4 | BLU | 22 AWG twisted pairs | BU1 J2-4 | TB3-4 | OUT2B | 0.3 | B |   |
| C206 | C206-5 | WHT | 22 AWG twisted pairs | BU1 J2-5 | TB3-5 | OUT3A | 0.3 | B |   |
| C206 | C206-6 | BLU | 22 AWG twisted pairs | BU1 J2-6 | TB3-6 | OUT3B | 0.3 | B |   |
| C206 | C206-7 | WHT | 22 AWG twisted pairs | BU1 J2-7 | TB3-7 | OUT4A | 0.3 | B | OUT4 not used |
| C206 | C206-8 | BLU | 22 AWG twisted pairs | BU1 J2-8 | TB3-8 | OUT4B | 0.3 | B | OUT4 not used |
| C207 | C207-1 | WHT | 22 AWG 3-core, foil + drain | TB3-1 | AP1 J3-1 | HDG A | 4.1 | B |   |
| C207 | C207-2 | BLU | 22 AWG 3-core, foil + drain | TB3-2 | AP1 J3-2 | HDG B | 4.1 | B |   |
| C207 | C207-3 | BLK | 22 AWG 3-core, foil + drain | - | - | Spare | 4.1 | B | Cut back both ends |
| C208 | C208-1 | WHT | 22 AWG 3-core, foil + drain | TB3-3 | RD1 J5-1 | HDG A | 2.6 | B |   |
| C208 | C208-2 | BLU | 22 AWG 3-core, foil + drain | TB3-4 | RD1 J5-2 | HDG B | 2.6 | B |   |
| C208 | C208-3 | BLK | 22 AWG 3-core, foil + drain | - | - | Spare | 2.6 | B | Cut back both ends |
| C209 | C209-1 | WHT | 22 AWG 3-core, foil + drain | TB3-5 | AI1 J2-1 | S1 IN-A | 2.2 | B |   |
| C209 | C209-2 | BLU | 22 AWG 3-core, foil + drain | TB3-6 | AI1 J2-2 | S1 IN-B | 2.2 | B |   |
| C209 | C209-3 | BLK | 22 AWG 3-core, foil + drain | - | - | Spare | 2.2 | B | Cut back both ends |
| C210 | C210-1 | WHT | 22 AWG 3-core, foil + drain | TB2-4 | UA1 A | TX2A | 6.2 | B |   |
| C210 | C210-2 | BLU | 22 AWG 3-core, foil + drain | TB2-5 | UA1 B | TX2B | 6.2 | B |   |
| C210 | C210-3 | BLK | 22 AWG 3-core, foil + drain | - | - | Spare | 6.2 | B | Cut back both ends |
| C211 | C211-1 | WHT | 22 AWG 3-core, foil + drain | TB2-7 | VH1 YEL | TXD3 | 3.8 | B |   |
| C211 | C211-2 | BLU | 22 AWG 3-core, foil + drain | TB2-8 | VH1 GRN | SIG GND | 3.8 | B |   |
| C211 | C211-3 | BLK | 22 AWG 3-core, foil + drain | - | - | Spare | 3.8 | B | 0.6 m slack coiled at the console end |
| C212 | C212-1 | WHT | 22 AWG 3-core, foil + drain | TB2-1 | MB1 COM2 DB9-2 | RXD | 6.6 | C | Per TME WO 26-0318 |
| C212 | C212-2 | BLU | 22 AWG 3-core, foil + drain | - | - | Spare | 6.6 | C | Cut back both ends, per TME WO 26-0318 |
| C212 | C212-3 | BLK | 22 AWG 3-core, foil + drain | TB2-3 | MB1 COM2 DB9-5 | SIG GND | 6.6 | C | Per TME WO 26-0318. 0.5 m slack at the console end |
| C213 | C213-1 | CTR | RG-58 C/U | TB2-9 | MB1 PPS BNC CTR | PPS OUT | 6.8 | C |   |
| C213 | C213-2 | SHD | RG-58 C/U | TB2-10 | MB1 PPS BNC SHD | PPS RTN | 6.8 | C |   |

**Sheet: Terminal strips**

| Console terminal strips TB2 and TB3, Rev C |   |   |   |   |
|---|---|---|---|---|
| Strip | Terminal | Signal | Source side | Load side |
| TB2 | 1 | TX1A | C201 WHT | C205 WHT, C212 WHT |
| TB2 | 2 | TX1B | C201 BLU | C205 BLU |
| TB2 | 3 | SIG GND | C201 BLK | C212 BLK |
| TB2 | 4 | TX2A | C202 WHT | C210 WHT |
| TB2 | 5 | TX2B | C202 BLU | C210 BLU |
| TB2 | 6 | SIG GND | C202 BLK | - |
| TB2 | 7 | TXD3 | C203 WHT | C211 WHT |
| TB2 | 8 | SIG GND | C203 BLK | C211 BLU |
| TB2 | 9 | PPS OUT | C204 CTR | C213 CTR |
| TB2 | 10 | PPS RTN | C204 SHD | C213 SHD |
| TB2 | 11 | SPARE | - | - |
| TB2 | 12 | SPARE | - | - |
| TB3 | 1 | OUT1A | C206-1 | C207 WHT |
| TB3 | 2 | OUT1B | C206-2 | C207 BLU |
| TB3 | 3 | OUT2A | C206-3 | C208 WHT |
| TB3 | 4 | OUT2B | C206-4 | C208 BLU |
| TB3 | 5 | OUT3A | C206-5 | C209 WHT |
| TB3 | 6 | OUT3B | C206-6 | C209 BLU |
| TB3 | 7 | OUT4A | C206-7 | - |
| TB3 | 8 | OUT4B | C206-8 | - |

## 04\_Norvane\_SC-220\_Installation\_Manual.pdf

[Open the file](inputs/04_Norvane_SC-220_Installation_Manual.pdf) · PDF, 12 KB

```
--- page 1 of 4 ---
NV-220-IM Issue F   Norvane Instruments
1
SC-220 Satellite Compass
Installation and Connection Manual   NV-220-IM   Issue F   (firmware 4.x)
Norvane Instruments
1 Description and specification
The SC-220 gives true heading, rate of turn, position and time from GNSS signals received by two antennas in one
housing. It has two parts: the antenna unit, mounted outside, and the processor unit, mounted in a dry space. The
supplied 15 m antenna cable joins them.
Heading is worked out from the difference in carrier phase between the two antennas. The unit has no gyro or
magnetic sensor.
Item
Value
Heading accuracy
0.4 deg RMS (0.6 m antenna spacing)
Heading resolution
0.1 deg
Rate of turn
Follows up to 45 deg/s
Position accuracy
1.2 m, or 0.6 m with SBAS
Signals received
GPS L1, GLONASS L1, Galileo E1
Start time to first heading
90 s typical, clear sky
Return of heading after signals lost
8 to 15 s after signals return
Supply
10.8 to 31.2 V DC, 0.9 A at 12 V
Temperature, processor
-15 to +55 deg C
Outputs
Port 1 and Port 2 (differential), Port 3 (RS-232), PPS
Setup
USB service socket, with SCView software
2 Choosing the antenna position
Mount the antenna unit level, fore-and-aft line parallel to the keel, with an open view of the sky all round from 10
degrees above the horizon. Measure separations from mounting centre to mounting centre.
Other equipment
Least separation
Remarks
VHF antenna, up to 25 W
1.0 m
MF/HF antenna
4.0 m
Any power
Satcom transmit antenna, 1.6 GHz band
3.0 m
Any power. In any direction
Satcom, Ku or Ka band dome
2.0 m
And outside the dish beam
Radar scanner
1.0 m
And clear of the beam. See the radar maker's
manual
Other GNSS antennas
0.3 m
Fixed objects that hide part of the sky reduce the number of satellites. Heading needs at least five satellites in
common at both antennas. Position needs four.
2.1 Mounting
1.  Fit the antenna unit to the 1"-14 threaded stub. Hand tight, then one quarter turn.
2.  Align the arrow with the ship's head. Correct a small remaining error in SCView, HEADING OFFSET.

--- page 2 of 4 ---
NV-220-IM Issue F   Norvane Instruments
2
3.  Seal the connector with self-amalgamating tape.
4.  Run the antenna cable away from radar and transmitter cables. Cross them at right angles. Do not cut the
cable.
3 Supply
Connect J1 to the ship's supply through a 5 A breaker or fuse. Pin 1 positive, pin 2 negative. Pin 3 is a chassis
stud. The processor restarts if the supply is below 10.8 V for more than 20 ms. After a restart it sends the sentence
shown below on every port, then heading stays empty until the start time in section 1 has passed.
$PNVN,BOOT,4.12,00*25
4 Signal connections
4.1 Connector J2 (8-way plug, 0.2 to 1.5 mm2)
Pin
Name
Function
1
TX1A
Port 1 output, line A
2
TX1B
Port 1 output, line B
3
SIG GND
Port 1 signal ground
4
TX2A
Port 2 output, line A
5
TX2B
Port 2 output, line B
6
SIG GND
Port 2 signal ground
7
TXD3
Port 3 output
8
SIG GND
Port 3 signal ground
J4 (BNC) is the PPS output: centre PPS OUT, shield PPS RTN.
4.2 Electrical characteristics
Ports 1 and 2
Port 3
PPS
Type
EIA-422 driver, to IEC 61162-1 / NMEA
0183
EIA-232
5 V logic
Output, line idle (to SIG
GND)
A 0 to 0.5 V, B 3.0 to 4.5 V
-5 to -8 V
0 V
Listeners
Up to 4
1
2
Output current limit, each
line
150 mA
15 mA
25 mA
Protection
Thermal shutdown, self-resetting, each port
separate. Not reported
Short circuit to ground,
indefinite
Short circuit to
ground, 10 s
Isolation from supply
None. SIG GND is joined to supply negative
None
None
Baud rates
4800, 9600, 38400
4800 to 115200
-
Cable
Screened twisted pair, up to 100 m
Screened, up to 15 m
Coaxial, up to 30 m
All ports use 8 data bits, no parity, one stop bit. Ground the cable screen at one end.
5 Choosing what each port sends
Each port has its own baud rate and its own list of sentences. Set them in SCView, OUTPUTS, then press SAVE
TO UNIT. A setting that is not saved is lost at the next power-off.

--- page 3 of 4 ---
NV-220-IM Issue F   Norvane Instruments
3
Sentence
Content
Rates (Hz)
HDT
True heading
1, 2, 5, 10, 20
ROT
Rate of turn
1, 2, 5, 10
GGA
Position, quality, satellites
1, 2, 5
RMC
Position, speed, course, date
1, 2, 5
VTG
Course and speed
1, 2, 5
ZDA
UTC time and date
1
GLL
Position
1, 2
Sentences are sent in the order in which they are produced. If the line is busy, they wait. Each port can hold 1,024
characters. A sentence that does not fit in the space left is discarded. Keep the port load within the capacity of the
baud rate chosen.
SCView, TOOLS, PAUSE OUTPUTS holds all three ports at idle for meter checks. Outputs start again when
RESUME is pressed or after 15 minutes. SCView, FILE, BACKUP writes all settings to a file on the service laptop.
5.1 Sentence formats
$GPHDT,xxx.x,T*hh
$GPROT,-xxx.x,A*hh
$GPGGA,hhmmss.ss,llll.llll,a,yyyyy.yyyy,a,q,nn,h.h,x.x,M,x.x,M,s.s,rrrr*hh
$GPRMC,hhmmss.ss,A,llll.llll,a,yyyyy.yyyy,a,x.x,x.x,ddmmyy,x.x,a,m*hh
$GPVTG,x.x,T,,M,x.x,N,x.x,K,m*hh
$GPZDA,hhmmss.ss,dd,mm,yyyy,00,00*hh
Each sentence ends with carriage return and line feed. The time field is the UTC time to which the data applies.
6 Time output: PPS and ZDA
The PPS output gives one positive pulse each second. The leading edge marks the start of the UTC second, within
100 ns. The pulse is 100 ms long. This length is fixed.
ZDA carries the UTC time of the pulse that has just started. It is passed to the port 40 ms after the leading edge.
PPS and ZDA continue from the internal clock for up to 30 minutes when satellites are lost.
7 What the outputs show when signals are poor
Condition
HDT
ROT
GGA
ZDA
Normal
Heading
Rate, status A
Quality 1 or 2
Sent
Fewer than five common satellites, or
carrier phase lost, for more than 1 s
Sent with empty
heading field
Sent empty,
status V
Quality 1 while four or
more satellites remain,
otherwise 0 and empty
Sent
Starting up
Sent with empty
heading field
Sent empty,
status V
Quality 0 until first position
Sent
when time
is known
The unit keeps its sentence rates whatever the signal condition.

--- page 4 of 4 ---
NV-220-IM Issue F   Norvane Instruments
4
8 Fault finding
Symptom
Check
POWER lamp off
Breaker, polarity, supply voltage at J1
POWER lamp amber
Starting up, or no heading. Look for obstructions. See section 2
Connected equipment reports no heading,
POWER lamp green
Cable and connections. Port settings in SCView. Baud rate and sentence on the
receiving equipment
Connected equipment reports no heading at
times
Antenna position and antenna connector. Supply voltage. Cable and
connections. If these are in order, exchange the processor unit
Constant heading error
HEADING OFFSET in SCView
Position jumps
Obstructions, reflections from nearby metal surfaces
8.1 Port check
1.  In SCView press PAUSE OUTPUTS.
2.  Measure each output line to its SIG GND. Compare with table 4.2.
3.  If a reading is outside the table, remove the plug from J2 and measure again at the processor pins.
4.  If the reading at the pins is still outside the table, the port is faulty. Exchange the processor unit.
9 Exchange of units
The antenna unit and processor unit are not a matched pair. Either can be exchanged alone. Restore settings from
a SCView backup file and check HEADING OFFSET alongside a known heading.
```

## 05\_RB\_Equipment\_Binder\_Tab4\_Extracts.pdf

[Open the file](inputs/05_RB_Equipment_Binder_Tab4_Extracts.pdf) · PDF, 14 KB

```
--- page 1 of 6 ---
R/V Ribault binder   Tab 4   Makers' connection data (extracts)
1
R/V Ribault equipment binder
Tab 4: makers' connection data, extracts
Compiled for the console locker, August 2023. MB-400 pages added March 2026. Full manuals are held in the
shop.
Section
Unit
Source
A
AP1 Steerwell AP-60 autopilot
AP-60 Installation Guide 7011-204, pages 22 to 27, 61
B
RD1 Fathom & Bray FB-1240 radar
FB-12 Series Installation Manual, chapters 2 and 5
C
AI1 Halyard A200 AIS transponder
A200 Installation Manual HM-A200-3, chapter 4
D
BU1 Cordell NB-14 buffer
NB-14 data sheet, 2 pages
E
VH1, VH2 Kestrin VR-25 series VHF
VR-25 Owner's Manual, pages 14 to 19
F
SAT1 Meridel LT-100 satcom terminal
LT-100 Installation Guide, chapter 2
G
MB1 Deltasonde MB-400 topside
MB-400 Integration Manual, chapter 6
H
UA1 serial adaptor for PL1
Adaptor label and data card

--- page 2 of 6 ---
R/V Ribault binder   Tab 4   Makers' connection data (extracts)
2
A Steerwell AP-60 autopilot
A.1 Heading input (connector J3)
Pin
Name
Note
1
HDG A
Opto-isolated input, 2 mA at 2.0 V
2
HDG B
Return for HDG A
3
SCRN
Cable screen. Not connected inside
4
NAV A
Route data from plotter
5
NAV B
Return for NAV A
Parameter
Heading input
Standard
IEC 61162-1 (NMEA 0183)
Baud rate
4800, fixed
Sentences used
HDT or THS. Others are ignored
Update rate
10 Hz recommended, 5 Hz least
No valid heading
Alarm HDG LOST after 3 s. If in AUTO, the pilot changes to STBY and holds the last
rudder angle
A sentence with an empty heading field or a wrong checksum is not valid. The alarm history (MENU, SERVICE,
ALARMS) holds the last 50 alarms with time on and time off, from the pilot's own clock.
A.2 Adjustment under way
Behaviour
Adjustment
Slow to come to course
Raise RUDDER GAIN one step
Overshoots once, then settles
Raise COUNTER RUDDER one step
Swings either side of course continuously
Lower RUDDER GAIN one step. If no better, raise DEADBAND one
step
Wanders slowly in a following sea
Raise RESPONSE one step
Rudder moves all the time
Raise DEADBAND one step
Factory settings for twin-screw craft, 12 to 16 m: RUDDER GAIN 5, COUNTER RUDDER 4, RESPONSE 3,
DEADBAND 1.
B Fathom & Bray FB-1240 radar
B.1 Scanner position
The array sends and receives a beam 1.8 degrees wide and 25 degrees high, centred on the array. Keep GNSS
and satcom antennas out of this beam where they are less than 5 m from the array, measured horizontally. Thin
whip antennas may stand in the beam.
B.2 Heading input (connector J5)
Pin
Name
Note
1
HDG A
Opto-isolated, 2 mA
2
HDG B
Return
3
SCRN

--- page 3 of 6 ---
R/V Ribault binder   Tab 4   Makers' connection data (extracts)
3
Function
Sentence
Least rate
Baud rate
Head-up with heading line, north-up
HDT
1 Hz
4800 or 38400 (MENU, INSTALL, HDG IN)
Target tracking, chart overlay
HDT
10 Hz
4800 or 38400
B.3 Chart overlay
Position and chart come from the chart computer by network cable. If the overlay does not line up with the chart
when the ship is steady on one heading, set HDG OFFSET. Make the adjustment with the ship alongside or on a
steady course.
C Halyard A200 AIS transponder, Class A
C.1 Sensor inputs (connector J2)
Pin
Name
Pin
Name
1
Sensor 1 IN-A
6
Sensor 2 SG
2
Sensor 1 IN-B
7
Sensor 3 IN-A
3
Sensor 1 SG
8
Sensor 3 IN-B
4
Sensor 2 IN-A
9
Sensor 3 SG
5
Sensor 2 IN-B
10
Screen
Parameter
Sensor inputs 1 to 3
Receiver
RS-485 type, input resistance 12 kilohm, not isolated
Mark (line idle)
V(IN-A) - V(IN-B) greater than +0.2 V
Space
V(IN-A) - V(IN-B) less than -0.2 V
Largest voltage, either pin to SG
-7 to +12 V
SG
Joined to supply negative
Baud rate
4800 or 38400, set for each input. Factory setting 38400
Sentences used
HDT, THS, ROT, GGA, GLL, RMC, VTG, DTM
C.2 Use of external sensors
The A200 has its own GNSS receiver for time slots and for position when no external position is connected.
Heading and rate of turn can only come from an external sensor. HDT is needed at 1 Hz or faster. The unit accepts
up to 20 Hz.
MENU, STATUS, SENSORS shows, for each input, good sentences and receive errors since power-on. MENU,
STATUS, OWN SHIP shows the dynamic data now being sent.
C.3 Antennas
Place the VHF antenna at least 1.2 m from any other VHF antenna. Place the GNSS antenna with a clear view of
the sky, 1.0 m or more from VHF antennas and 3.0 m or more from satcom antennas that transmit in the 1.6 GHz
band.
D Cordell NB-14 NMEA buffer
One input, four outputs. Each character received is repeated on all four outputs with a delay of less than 20
microseconds. The unit has no settings. Data leaves at the baud rate at which it arrives.

--- page 4 of 6 ---
R/V Ribault binder   Tab 4   Makers' connection data (extracts)
4
Connection
Details
J1-1 IN A, J1-2 IN B
Opto-isolated, 2 mA at 2.0 V, to NMEA 0183
J1-3
Screen
J2-1, J2-2
OUT1A, OUT1B
J2-3, J2-4
OUT2A, OUT2B
J2-5, J2-6
OUT3A, OUT3B
J2-7, J2-8
OUT4A, OUT4B
Outputs
EIA-422 drivers to NMEA 0183, up to 3 listeners each. Referred to supply negative
Baud rate
Any, up to 57600
Lamps
IN: flickers with data. OUT1 to OUT4: lit when the driver is healthy
Supply
9 to 32 V DC, 60 mA
E Kestrin VR-25 series VHF
E.1 Position input, VR-25D
Wire
Function
Yellow
NMEA IN A
Green
NMEA IN B
White
NMEA OUT A
Brown
NMEA OUT B
The input is opto-isolated and takes NMEA 0183 differential signals or RS-232 signals (yellow to TXD, green to
signal ground). 4800 baud only. Sentences RMC or GLL, at least once every 5 s. The radio uses the position and
time in a DSC distress call. If no position arrives for 10 minutes the display shows NO POSITION.
The VR-25G has its own GNSS receiver and no NMEA input.
E.2 Antenna
Item
Requirement
Separation from other VHF antennas, AIS included
1.2 m or more
Separation from GNSS antennas
1.0 m or more
Cable
RG-213, up to 15 m. Standing wave ratio below 2.0
Transmit power
25 W high, 1 W low

--- page 5 of 6 ---
R/V Ribault binder   Tab 4   Makers' connection data (extracts)
5
F Meridel LT-100 satcom terminal
F.1 Antenna unit
Item
Value
Frequency, transmit and receive
1616.0 to 1626.5 MHz
Transmit power
7 W peak
Pattern
All round, from 10 degrees above the horizon to overhead
Separation from GNSS antennas
3.0 m or more
Separation from VHF antennas
1.0 m or more
Radar
Keep out of the radar beam
Cable
Maker's lead only, 10 m. Do not cut or join
Mount
1"-14 threaded stub
A mast or whip in view is acceptable. Short breaks in the link are repaired without loss of data.
F.2 Sessions and log
The terminal transmits while a data session is open. The session log (TOOLS, LOG, EXPORT) gives start time in
UTC and length in seconds. TOOLS, TEST DATA opens a session of chosen length, 5 to 300 s, and sends test
data.
G Deltasonde MB-400 multibeam topside
G.1 Navigation input, COM2 (DB9 male)
Pin
Name
Note
2
RXD
Data into MB-400
3
TXD
Not used for navigation
5
SIG GND
Joined to supply negative
Shell
Chassis
Parameter
COM2
Type
EIA-232 only. Mark -3 to -15 V, space +3 to +15 V
Baud rate
4800 to 115200. 38400 recommended
GGA
1 Hz least, 5 Hz recommended
HDT
10 Hz least
ZDA
1 Hz, from the same source as the PPS
VTG
Optional
G.2 Time input, PPS (BNC)
Parameter
Value
Level
5 V logic, 10 kilohm
Edge used
RISING or FALLING, in SETUP, TIME. Factory setting FALLING
Pulse length
10 microseconds to 500 ms
Each PPS edge marks a second. When a ZDA sentence has been received in full, its time is given to the last PPS
edge received before it. Between edges the topside runs on its own clock. If no ZDA is received the count goes on

--- page 6 of 6 ---
R/V Ribault binder   Tab 4   Makers' connection data (extracts)
6
from PPS alone.
If the time given to an edge differs from the running count by one second or more, the count is corrected and a
TIME STEP line is written to the log. Sounding times come from this count. Position times come from the GGA time
field.
G.3 Log
SETUP, LOG, SAVE writes the event log as text. Times in the log are UTC from the topside's own count.
H UA1 serial adaptor (PL1 COM1)
USB to RS-422/RS-485, opto-isolated. Receive terminals A and B to NMEA 0183, 2 mA. 300 to 115200 baud, set
in the computer.
```

## 06\_RB\_Settings\_As\_Found\_2026-09-16.txt

[Open the file](inputs/06_RB_Settings_As_Found_2026-09-16.txt) · text, 5 KB

```
R/V RIBAULT   CONSOLE SETTINGS AS FOUND
Read out by W. Thompson, 16 Sep 2026, alongside, all units on

==============================================================
SC1  NORVANE SC-220   S/N 22-08841   FW 4.12      (SCView > FILE > PRINT SETTINGS)
==============================================================
HEADING OFFSET      +0.6
PORT 1   4800 8N1     HDT 10   ROT 5   GGA 2   VTG 1   ZDA 1
         last change 2026-03-12 10:42  user TME
         before      HDT 10   ROT 5                       (2023-08-22)
PORT 2   38400 8N1    HDT 10   ROT 5   GGA 1   VTG 1   RMC 1   ZDA 1
         last change 2023-08-22 15:10  user PT
PORT 3   4800 8N1     RMC 1
         last change 2023-08-22 15:12  user PT
PPS      ON
EVENT LIST (last 10)
  2026-09-16 11:20  USB service session
  2026-09-16 11:14  POWER ON
  2026-09-15 17:42  POWER OFF
  2026-09-15 11:18  POWER ON
  2026-09-14 20:31  POWER OFF
  2026-09-14 11:09  POWER ON
  2026-09-11 19:55  POWER OFF
  2026-09-11 11:31  POWER ON
  2026-09-10 20:12  POWER OFF
  2026-09-10 11:26  POWER ON
  (times UTC)

==============================================================
BU1  CORDELL NB-14    no settings
==============================================================
Lamps: IN flickering, OUT1 OUT2 OUT3 OUT4 lit

==============================================================
AP1  STEERWELL AP-60   S/N 60-11733  SW 3.06      (MENU > SERVICE > SETTINGS)
==============================================================
HDG SOURCE          J3 HDG      HDT
RUDDER GAIN         3           (changed 2026-07-21, was 5)
COUNTER RUDDER      4
RESPONSE            3
DEADBAND            3           (changed 2026-07-21, was 1)
ALARM HISTORY       see workbook

==============================================================
RD1  FATHOM & BRAY FB-1240   S/N FB12-3390       (MENU > INSTALL)
==============================================================
HDG IN              4800      HDT   10 per s
HDG OFFSET          0.0
OVERLAY             ON, network chart

==============================================================
AI1  HALYARD A200   S/N A2-70518                  (MENU > STATUS > SENSORS / OWN SHIP)
==============================================================
SENSOR 1   38400    good sentences 0        receive errors 61842
SENSOR 2   38400    good sentences 0        receive errors 0
SENSOR 3   38400    good sentences 0        receive errors 0
OWN SHIP   POS internal GNSS   SOG 0.0   COG ---   HDG ---   ROT ---
VHF ANT SWR 1.3     TX OK

==============================================================
PL1  SURVEY / CHART COMPUTER
==============================================================
COM1  38400  UA1 adaptor   HDT GGA VTG RMC ZDA ROT    OK
COM2  4800   DS-3 sounder  DBT                        OK
SURVEY SOFTWARE, VESSEL FILE "RIBAULT_2026B"
  MB1 latency (s)      2.10     entered S. Jones 2026-09-14
  MB1 latency (s)      0.00     RIBAULT_2026A, 2026-03-13 to 2026-09-14
  Roll / pitch / yaw   -0.42 / 1.15 / 0.80

==============================================================
VH1  KESTRIN VR-25D        position 30 24.9N 081 40.6W   OK   time OK
VH2  KESTRIN VR-25G        position internal             OK
==============================================================

==============================================================
MB1  DELTASONDE MB-400   S/N MB4-0957             (SETUP > PRINT,  SETUP > LOG > SAVE)
==============================================================
COM2     4800 8N1     GGA HDT ZDA VTG
TIME     SOURCE ZDA + PPS     EDGE FALLING     last change: none since factory
PPS      1 per s  OK
LOG 2026-09-15 (UTC, own count)
  12:04:12  POWER ON
  12:05:31  TIME SET FROM ZDA
  12:07:37  TIME STEP +1.000 s
  12:07:49  TIME STEP +1.000 s
  12:08:34  TIME STEP -1.000 s
  12:08:49  TIME STEP -1.000 s
  13:05:29  TIME STEP +1.000 s
  13:05:41  TIME STEP +1.000 s
  13:06:48  TIME STEP -1.000 s
  13:07:03  TIME STEP -1.000 s
  14:12:11  TIME STEP +1.000 s
  14:12:23  TIME STEP +1.000 s
  14:13:55  TIME STEP -1.000 s
  14:14:10  TIME STEP -1.000 s
  14:55:39  TIME STEP +1.000 s
  14:55:51  TIME STEP +1.000 s
  14:56:47  TIME STEP -1.000 s
  14:57:02  TIME STEP -1.000 s
  15:41:26  TIME STEP +1.000 s
  15:41:38  TIME STEP +1.000 s
  15:42:54  TIME STEP -1.000 s
  15:43:08  TIME STEP -1.000 s
  16:15:50  TIME STEP +1.000 s
  16:16:02  TIME STEP +1.000 s
  16:16:52  TIME STEP -1.000 s
  16:17:07  TIME STEP -1.000 s
  16:57:30  TIME STEP +1.000 s
  16:57:34  TIME STEP +1.000 s
  16:58:03  TIME STEP -1.000 s
  16:58:19  TIME STEP -1.000 s
  17:00:48  POWER OFF
```

## 07\_LineMonitor\_RB\_2026-09-15.csv

[Open the file](inputs/07_LineMonitor_RB_2026-09-15.csv) · CSV table, 988 KB

| # LM-8 serial line monitor  S/N 20817  shop asset MC-T-044 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Job: R/V Ribault console  Set by: W. Thompson  Date: 2026-09-15 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Clock: local | set by hand |   |   |   |   |   |   |   |   |   |   |   |   |
| # CH1 = TB2-1/2 (SC1 Port 1)   4800 8N1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # CH2 = TB2-4/5 (SC1 Port 2)   38400 8N1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # CH3 = TB3-1/2 (BU1 OUT1)     4800 8N1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # AIN = SC1 J1 supply | V DC |   |   |   |   |   |   |   |   |   |   |   |   |
| # chars = characters received in the second; hdt\_ok = HDT with heading; hdt\_empty = HDT with empty field; err = checksum or framing errors |   |   |   |   |   |   |   |   |   |   |   |   |   |
| time | ch1\_chars | ch1\_hdt\_ok | ch1\_hdt\_empty | ch1\_err | ch2\_chars | ch2\_hdt\_ok | ch2\_hdt\_empty | ch2\_err | ch3\_chars | ch3\_hdt\_ok | ch3\_hdt\_empty | ch3\_err | ain\_v |
| 07:25:48 | 480 | 10 | 0 | 0 | 512 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:25:49 | 480 | 10 | 0 | 0 | 507 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.94 |
| 07:25:50 | 480 | 10 | 0 | 0 | 507 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.89 |
| 07:25:51 | 480 | 10 | 0 | 0 | 508 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:25:52 | 480 | 10 | 0 | 0 | 505 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.90 |
| 07:25:53 | 480 | 10 | 0 | 0 | 507 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:25:54 | 480 | 10 | 0 | 0 | 508 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.93 |
| 07:25:55 | 480 | 10 | 0 | 0 | 508 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:25:56 | 480 | 10 | 0 | 0 | 507 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:25:57 | 480 | 10 | 0 | 0 | 510 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.93 |
| 07:25:58 | 480 | 10 | 0 | 0 | 510 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:25:59 | 480 | 10 | 0 | 0 | 504 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:00 | 480 | 10 | 0 | 0 | 512 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.93 |
| 07:26:01 | 480 | 10 | 0 | 0 | 511 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:26:02 | 480 | 10 | 0 | 0 | 507 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:26:03 | 480 | 10 | 0 | 0 | 509 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:04 | 480 | 10 | 0 | 0 | 512 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.89 |
| 07:26:05 | 480 | 10 | 0 | 0 | 506 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:06 | 480 | 10 | 0 | 0 | 508 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:07 | 480 | 10 | 0 | 0 | 509 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.90 |
| 07:26:08 | 480 | 10 | 0 | 0 | 507 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:26:09 | 480 | 10 | 0 | 0 | 505 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:26:10 | 480 | 10 | 0 | 0 | 508 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:11 | 480 | 10 | 0 | 0 | 507 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:12 | 480 | 10 | 0 | 0 | 507 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:26:13 | 480 | 10 | 0 | 0 | 512 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:14 | 480 | 10 | 0 | 0 | 505 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:26:15 | 480 | 10 | 0 | 0 | 508 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:16 | 480 | 10 | 0 | 0 | 512 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:26:17 | 480 | 10 | 0 | 0 | 509 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:18 | 480 | 10 | 0 | 0 | 508 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.94 |
| 07:26:19 | 480 | 10 | 0 | 0 | 512 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:20 | 480 | 10 | 0 | 0 | 509 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:26:21 | 480 | 10 | 0 | 0 | 506 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.90 |
| 07:26:22 | 480 | 10 | 0 | 0 | 511 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:26:23 | 480 | 10 | 0 | 0 | 506 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:26:24 | 480 | 10 | 0 | 0 | 507 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:25 | 480 | 10 | 0 | 0 | 509 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:26:26 | 480 | 10 | 0 | 0 | 509 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:27 | 480 | 10 | 0 | 0 | 507 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.92 |
| 07:26:28 | 480 | 10 | 0 | 0 | 508 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.90 |
| 07:26:29 | 480 | 10 | 0 | 0 | 508 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.93 |
| 07:26:30 | 480 | 10 | 0 | 0 | 507 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.93 |
| 07:26:31 | 480 | 10 | 0 | 0 | 511 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.89 |
| 07:26:32 | 480 | 10 | 0 | 0 | 512 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:33 | 480 | 10 | 0 | 0 | 506 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:34 | 480 | 10 | 0 | 0 | 510 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.90 |
| 07:26:35 | 480 | 10 | 0 | 0 | 512 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:36 | 480 | 10 | 0 | 0 | 507 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |
| 07:26:37 | 480 | 10 | 0 | 0 | 508 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.90 |
| 07:26:38 | 480 | 10 | 0 | 0 | 512 | 10 | 0 | 0 | 480 | 10 | 0 | 0 | 12.91 |

… (20,679 more rows in the original file)

## 08\_LineCapture\_RB\_2026-09-15.txt

[Open the file](inputs/08_LineCapture_RB_2026-09-15.txt) · text, 416 KB

```
LM-8 S/N 20817  RAW CAPTURE EXPORT   2026-09-15
Time stamp = last character of sentence, monitor clock, local
CH1 = SC1 Port 1 at TB2-1/2    CH2 = SC1 Port 2 at TB2-4/5

=== CAPTURE 1  trigger: manual, survey line  start 09:23:58  length 60 s ===
09:23:58.005 CH2 $GPHDT,254.2,T*34
09:23:58.010 CH2 $GPROT,56.8,A*0A
09:23:58.032 CH2 $GPGGA,132710.00,3024.1032,N,08136.5731,W,2,17,0.8,6.4,M,-28.4,M,5.0,0138*7C
09:23:58.042 CH2 $GPVTG,255.3,T,,M,4.2,N,7.8,K,D*00
09:23:58.061 CH2 $GPRMC,132710.00,A,3024.1032,N,08136.5731,W,4.2,255.4,150926,006.9,W,D*39
09:23:58.071 CH2 $GPZDA,132710.00,15,09,2026,00,00*6B
09:23:58.075 CH1 $GPGGA,132708.00,3024.1038,N,08136.5707,W,2,17,0.8,6.3,M,-28.4,M,5.0,0138*7D
09:23:58.105 CH2 $GPHDT,254.2,T*34
09:23:58.150 CH1 $GPVTG,251.9,T,,M,4.2,N,7.8,K,D*0E
09:23:58.190 CH1 $GPHDT,250.8,T*3A
09:23:58.205 CH2 $GPHDT,254.3,T*35
09:23:58.210 CH2 $GPROT,58.3,A*0F
09:23:58.229 CH1 $GPHDT,251.0,T*33
09:23:58.267 CH1 $GPROT,92.2,A*08
09:23:58.305 CH2 $GPHDT,254.5,T*33
09:23:58.306 CH1 $GPHDT,251.2,T*31
09:23:58.346 CH1 $GPHDT,251.4,T*37
09:23:58.383 CH1 $GPROT,99.7,A*06
09:23:58.405 CH2 $GPHDT,254.5,T*33
09:23:58.410 CH2 $GPROT,65.8,A*0A
09:23:58.423 CH1 $GPHDT,251.6,T*35
09:23:58.505 CH2 $GPHDT,254.7,T*31
09:23:58.585 CH1 $GPGGA,132708.50,3024.1037,N,08136.5713,W,2,17,0.8,6.1,M,-28.4,M,5.0,0138*70
09:23:58.605 CH2 $GPHDT,254.7,T*31
09:23:58.610 CH2 $GPROT,59.9,A*04
09:23:58.625 CH1 $GPHDT,251.9,T*3A
09:23:58.665 CH1 $GPROT,103.3,A*30
09:23:58.704 CH1 $GPHDT,252.0,T*30
09:23:58.705 CH2 $GPHDT,254.7,T*31
09:23:58.744 CH1 $GPHDT,252.2,T*32
09:23:58.783 CH1 $GPROT,123.4,A*35
09:23:58.805 CH2 $GPHDT,255.0,T*37
09:23:58.810 CH2 $GPROT,79.8,A*07
09:23:58.823 CH1 $GPHDT,252.5,T*35
09:23:58.862 CH1 $GPHDT,252.7,T*37
09:23:58.902 CH1 $GPROT,107.3,A*34
09:23:58.905 CH2 $GPHDT,255.1,T*36
09:23:59.005 CH2 $GPHDT,255.1,T*36
09:23:59.010 CH2 $GPROT,86.8,A*07
09:23:59.032 CH2 $GPGGA,132711.00,3024.1029,N,08136.5744,W,2,17,0.8,6.2,M,-28.4,M,5.0,0138*73
09:23:59.042 CH2 $GPVTG,256.4,T,,M,4.2,N,7.8,K,D*04
09:23:59.061 CH2 $GPRMC,132711.00,A,3024.1029,N,08136.5744,W,4.2,256.4,150926,006.9,W,D*33
09:23:59.065 CH1 $GPGGA,132709.00,3024.1035,N,08136.5719,W,2,17,0.8,6.4,M,-28.4,M,5.0,0138*79
09:23:59.071 CH2 $GPZDA,132711.00,15,09,2026,00,00*6A
09:23:59.105 CH2 $GPHDT,255.3,T*34
09:23:59.140 CH1 $GPVTG,253.9,T,,M,4.2,N,7.8,K,D*0C
09:23:59.179 CH1 $GPHDT,252.9,T*39
09:23:59.205 CH2 $GPHDT,255.6,T*31
09:23:59.210 CH2 $GPROT,102.5,A*37
09:23:59.219 CH1 $GPHDT,253.1,T*30
09:23:59.258 CH1 $GPROT,114.5,A*30
09:23:59.298 CH1 $GPHDT,253.2,T*33
09:23:59.305 CH2 $GPHDT,255.7,T*30
09:23:59.337 CH1 $GPHDT,253.4,T*35
09:23:59.375 CH1 $GPROT,83.0,A*0A
09:23:59.405 CH2 $GPHDT,255.8,T*3F
09:23:59.410 CH2 $GPROT,98.5,A*05
09:23:59.415 CH1 $GPHDT,253.6,T*37
09:23:59.505 CH2 $GPHDT,256.0,T*34
09:23:59.577 CH1 $GPGGA,132709.50,3024.1034,N,08136.5725,W,2,17,0.8,6.1,M,-28.4,M,5.0,0138*77
09:23:59.605 CH2 $GPHDT,256.2,T*36
09:23:59.610 CH2 $GPROT,94.1,A*0D
09:23:59.617 CH1 $GPHDT,253.7,T*36
09:23:59.654 CH1 $GPROT,89.3,A*03
09:23:59.694 CH1 $GPHDT,253.9,T*38
09:23:59.705 CH2 $GPHDT,256.4,T*30
09:23:59.733 CH1 $GPHDT,254.0,T*36
09:23:59.771 CH1 $GPROT,63.1,A*05
09:23:59.805 CH2 $GPHDT,256.6,T*32
09:23:59.810 CH2 $GPROT,117.8,A*3E
09:23:59.810 CH1 $GPHDT,254.0,T*36
09:23:59.850 CH1 $GPHDT,254.1,T*37
09:23:59.887 CH1 $GPROT,52.3,A*05
09:23:59.905 CH2 $GPHDT,256.8,T*3C
09:24:00.005 CH2 $GPHDT,257.0,T*35
09:24:00.010 CH2 $GPROT,106.5,A*33
09:24:00.032 CH2 $GPGGA,132712.00,3024.1026,N,08136.5756,W,2,17,0.8,6.2,M,-28.4,M,5.0,0138*7C
09:24:00.042 CH2 $GPVTG,258.2,T,,M,4.2,N,7.8,K,D*0C
09:24:00.050 CH1 $GPGGA,132710.00,3024.1032,N,08136.5731,W,2,17,0.8,6.2,M,-28.4,M,5.0,0138*7A
09:24:00.061 CH2 $GPRMC,132712.00,A,3024.1026,N,08136.5756,W,4.2,258.2,150926,006.9,W,D*34
09:24:00.071 CH2 $GPZDA,132712.00,15,09,2026,00,00*69
09:24:00.105 CH2 $GPHDT,257.2,T*37
09:24:00.125 CH1 $GPVTG,255.4,T,,M,4.2,N,7.8,K,D*07
09:24:00.165 CH1 $GPHDT,254.2,T*34
09:24:00.204 CH1 $GPHDT,254.4,T*32
09:24:00.205 CH2 $GPHDT,257.3,T*36
09:24:00.210 CH2 $GPROT,85.9,A*05
09:24:00.242 CH1 $GPROT,50.3,A*07
09:24:00.281 CH1 $GPHDT,254.5,T*33
09:24:00.305 CH2 $GPHDT,257.5,T*30
09:24:00.321 CH1 $GPHDT,254.5,T*33
09:24:00.358 CH1 $GPROT,53.5,A*02
09:24:00.398 CH1 $GPHDT,254.7,T*31
09:24:00.405 CH2 $GPHDT,257.6,T*33
09:24:00.410 CH2 $GPROT,65.1,A*03
09:24:00.505 CH2 $GPHDT,257.6,T*33
09:24:00.560 CH1 $GPGGA,132710.50,3024.1031,N,08136.5738,W,2,17,0.8,6.3,M,-28.4,M,5.0,0138*74
09:24:00.600 CH1 $GPHDT,254.7,T*31
09:24:00.605 CH2 $GPHDT,257.8,T*3D
09:24:00.610 CH2 $GPROT,37.3,A*06
09:24:00.637 CH1 $GPROT,50.0,A*04
09:24:00.677 CH1 $GPHDT,254.9,T*3F
09:24:00.705 CH2 $GPHDT,257.9,T*3C
09:24:00.717 CH1 $GPHDT,254.9,T*3F
09:24:00.754 CH1 $GPROT,74.9,A*0B
09:24:00.794 CH1 $GPHDT,255.0,T*37
09:24:00.805 CH2 $GPHDT,257.9,T*3C
09:24:00.810 CH2 $GPROT,26.2,A*07
09:24:00.833 CH1 $GPHDT,255.2,T*35
09:24:00.871 CH1 $GPROT,81.5,A*0D
09:24:00.905 CH2 $GPHDT,257.9,T*3C
09:24:01.005 CH2 $GPHDT,258.0,T*3A
09:24:01.010 CH2 $GPROT,-11.0,A*2C
09:24:01.032 CH2 $GPGGA,132713.00,3024.1023,N,08136.5769,W,2,17,0.8,6.4,M,-28.4,M,5.0,0138*72
09:24:01.033 CH1 $GPGGA,132711.00,3024.1029,N,08136.5744,W,2,17,0.8,6.4,M,-28.4,M,5.0,0138*75
09:24:01.042 CH2 $GPVTG,259.2,T,,M,4.2,N,7.8,K,D*0D
09:24:01.061 CH2 $GPRMC,132713.00,A,3024.1023,N,08136.5769,W,4.2,259.1,150926,006.9,W,D*3E
09:24:01.071 CH2 $GPZDA,132713.00,15,09,2026,00,00*68
09:24:01.105 CH2 $GPHDT,258.0,T*3A
09:24:01.108 CH1 $GPVTG,256.5,T,,M,4.2,N,7.8,K,D*05
09:24:01.148 CH1 $GPHDT,255.3,T*34
09:24:01.187 CH1 $GPHDT,255.4,T*33
09:24:01.205 CH2 $GPHDT,258.0,T*3A
09:24:01.209 CH2 $GPROT,2.5,A*36
09:24:01.227 CH1 $GPROT,101.1,A*30
09:24:01.267 CH1 $GPHDT,255.7,T*30
09:24:01.305 CH2 $GPHDT,258.0,T*3A
09:24:01.306 CH1 $GPHDT,255.9,T*3E
09:24:01.346 CH1 $GPROT,104.8,A*3C
09:24:01.385 CH1 $GPHDT,256.0,T*34
09:24:01.405 CH2 $GPHDT,257.8,T*3D
09:24:01.410 CH2 $GPROT,-1.5,A*18
09:24:01.505 CH2 $GPHDT,257.9,T*3C
09:24:01.548 CH1 $GPGGA,132711.50,3024.1027,N,08136.5750,W,2,17,0.8,6.5,M,-28.4,M,5.0,0138*7A
09:24:01.587 CH1 $GPHDT,256.3,T*37
09:24:01.605 CH2 $GPHDT,257.9,T*3C
09:24:01.610 CH2 $GPROT,-25.5,A*2E
09:24:01.627 CH1 $GPROT,108.4,A*3C
09:24:01.667 CH1 $GPHDT,256.3,T*37
09:24:01.705 CH2 $GPHDT,257.8,T*3D
09:24:01.706 CH1 $GPHDT,256.7,T*33
09:24:01.746 CH1 $GPROT,114.5,A*30
09:24:01.785 CH1 $GPHDT,256.8,T*3C
09:24:01.805 CH2 $GPHDT,257.8,T*3D
09:24:01.810 CH2 $GPROT,-9.1,A*14
09:24:01.825 CH1 $GPHDT,257.0,T*35
09:24:01.865 CH1 $GPROT,113.2,A*30
09:24:01.905 CH2 $GPHDT,257.8,T*3D
09:24:02.005 CH2 $GPHDT,257.8,T*3D
09:24:02.010 CH2 $GPROT,-3.0,A*1F
09:24:02.027 CH1 $GPGGA,132712.00,3024.1026,N,08136.5756,W,2,17,0.8,6.3,M,-28.4,M,5.0,0138*7D
09:24:02.032 CH2 $GPGGA,132714.00,3024.1020,N,08136.5781,W,2,17,0.8,6.4,M,-28.4,M,5.0,0138*70
09:24:02.042 CH2 $GPVTG,259.0,T,,M,4.2,N,7.8,K,D*0F
09:24:02.061 CH2 $GPRMC,132714.00,A,3024.1020,N,08136.5781,W,4.2,258.9,150926,006.9,W,D*35
09:24:02.071 CH2 $GPZDA,132714.00,15,09,2026,00,00*6F
09:24:02.102 CH1 $GPVTG,258.2,T,,M,4.2,N,7.8,K,D*0C
09:24:02.105 CH2 $GPHDT,257.8,T*3D
09:24:02.142 CH1 $GPHDT,257.2,T*37
09:24:02.181 CH1 $GPHDT,257.4,T*31
09:24:02.205 CH2 $GPHDT,257.7,T*32
09:24:02.209 CH2 $GPROT,4.5,A*30
09:24:02.219 CH1 $GPROT,87.8,A*06
09:24:02.258 CH1 $GPHDT,257.4,T*31
09:24:02.298 CH1 $GPHDT,257.6,T*33
09:24:02.305 CH2 $GPHDT,257.8,T*3D
09:24:02.335 CH1 $GPROT,65.5,A*07
09:24:02.375 CH1 $GPHDT,257.7,T*32
09:24:02.405 CH2 $GPHDT,257.8,T*3D
09:24:02.409 CH2 $GPROT,8.6,A*3F
09:24:02.505 CH2 $GPHDT,257.9,T*3C
09:24:02.537 CH1 $GPGGA,132712.50,3024.1024,N,08136.5762,W,2,17,0.8,6.4,M,-28.4,M,5.0,0138*7A
09:24:02.577 CH1 $GPHDT,257.7,T*32
09:24:02.605 CH2 $GPHDT,257.8,T*3D
09:24:02.610 CH2 $GPROT,11.6,A*07
09:24:02.615 CH1 $GPROT,60.8,A*0F
09:24:02.654 CH1 $GPHDT,257.8,T*3D
09:24:02.694 CH1 $GPHDT,257.9,T*3C
09:24:02.705 CH2 $GPHDT,257.8,T*3D
09:24:02.731 CH1 $GPROT,36.1,A*05
09:24:02.771 CH1 $GPHDT,257.9,T*3C
09:24:02.805 CH2 $GPHDT,257.9,T*3C
09:24:02.810 CH2 $GPROT,25.2,A*04
09:24:02.810 CH1 $GPHDT,258.0,T*3A
09:24:02.846 CH1 $GPROT,4.8,A*3D
09:24:02.905 CH2 $GPHDT,257.9,T*3C
09:24:03.005 CH2 $GPHDT,257.9,T*3C
09:24:03.008 CH1 $GPGGA,132713.00,3024.1023,N,08136.5769,W,2,17,0.8,6.2,M,-28.4,M,5.0,0138*74
09:24:03.009 CH2 $GPROT,9.2,A*3A
09:24:03.032 CH2 $GPGGA,132715.00,3024.1017,N,08136.5793,W,2,17,0.8,6.1,M,-28.4,M,5.0,0138*73
09:24:03.042 CH2 $GPVTG,259.1,T,,M,4.2,N,7.8,K,D*0E
09:24:03.061 CH2 $GPRMC,132715.00,A,3024.1017,N,08136.5793,W,4.2,259.1,150926,006.9,W,D*3A
09:24:03.071 CH2 $GPZDA,132715.00,15,09,2026,00,00*6E
09:24:03.083 CH1 $GPVTG,259.1,T,,M,4.2,N,7.8,K,D*0E
09:24:03.105 CH2 $GPHDT,257.9,T*3C
09:24:03.162 CH1 $GPZDA,132713.00,15,09,2026,00,00*68
09:24:03.202 CH1 $GPHDT,258.0,T*3A
09:24:03.205 CH2 $GPHDT,258.0,T*3A
09:24:03.210 CH2 $GPROT,-17.4,A*2E
09:24:03.242 CH1 $GPHDT,257.9,T*3C
09:24:03.281 CH1 $GPROT,-12.1,A*2E
09:24:03.305 CH2 $GPHDT,257.9,T*3C
09:24:03.321 CH1 $GPHDT,258.0,T*3A
09:24:03.360 CH1 $GPHDT,257.9,T*3C
09:24:03.400 CH1 $GPROT,-34.4,A*2F
09:24:03.405 CH2 $GPHDT,257.9,T*3C
09:24:03.410 CH2 $GPROT,-28.3,A*25
09:24:03.440 CH1 $GPHDT,257.9,T*3C
09:24:03.505 CH2 $GPHDT,258.0,T*3A
09:24:03.602 CH1 $GPGGA,132713.50,3024.1021,N,08136.5775,W,2,17,0.8,6.2,M,-28.4,M,5.0,0138*7E
09:24:03.605 CH2 $GPHDT,257.9,T*3C
09:24:03.610 CH2 $GPROT,-31.2,A*2C
09:24:03.642 CH1 $GPHDT,257.8,T*3D
09:24:03.679 CH1 $GPROT,-8.6,A*12
09:24:03.705 CH2 $GPHDT,257.8,T*3D
09:24:03.719 CH1 $GPHDT,257.9,T*3C
09:24:03.758 CH1 $GPHDT,257.9,T*3C
09:24:03.798 CH1 $GPROT,-17.4,A*2E
09:24:03.805 CH2 $GPHDT,257.6,T*33
09:24:03.810 CH2 $GPROT,-70.0,A*2B
09:24:03.837 CH1 $GPHDT,257.8,T*3D
09:24:03.877 CH1 $GPHDT,257.7,T*32
09:24:03.905 CH2 $GPHDT,257.4,T*31
09:24:03.915 CH1 $GPROT,-8.5,A*11
09:24:04.005 CH2 $GPHDT,257.4,T*31
09:24:04.010 CH2 $GPROT,-103.7,A*19
09:24:04.032 CH2 $GPGGA,132716.00,3024.1014,N,08136.5806,W,2,17,0.8,6.4,M,-28.4,M,5.0,0138*75
09:24:04.042 CH2 $GPVTG,258.6,T,,M,4.2,N,7.8,K,D*08
09:24:04.061 CH2 $GPRMC,132716.00,A,3024.1014,N,08136.5806,W,4.2,258.5,150926,006.9,W,D*3C
09:24:04.071 CH2 $GPZDA,132716.00,15,09,2026,00,00*6D
09:24:04.077 CH1 $GPGGA,132714.00,3024.1020,N,08136.5781,W,2,17,0.8,6.5,M,-28.4,M,5.0,0138*71
09:24:04.105 CH2 $GPHDT,257.2,T*37
09:24:04.156 CH1 $GPZDA,132714.00,15,09,2026,00,00*6F
09:24:04.196 CH1 $GPHDT,257.7,T*32
09:24:04.205 CH2 $GPHDT,257.0,T*35
09:24:04.210 CH2 $GPROT,-102.0,A*1F
09:24:04.235 CH1 $GPHDT,257.6,T*33
09:24:04.271 CH1 $GPROT,3.7,A*35
09:24:04.305 CH2 $GPHDT,256.8,T*3C
09:24:04.310 CH1 $GPHDT,257.8,T*3D
09:24:04.350 CH1 $GPHDT,257.9,T*3C
09:24:04.387 CH1 $GPROT,19.0,A*09
09:24:04.405 CH2 $GPHDT,256.6,T*32
09:24:04.410 CH2 $GPROT,-117.1,A*1A
09:24:04.427 CH1 $GPHDT,257.8,T*3D
09:24:04.505 CH2 $GPHDT,256.5,T*31
09:24:04.590 CH1 $GPGGA,132714.50,3024.1018,N,08136.5787,W,2,17,0.8,6.4,M,-28.4,M,5.0,0138*78
09:24:04.605 CH2 $GPHDT,256.3,T*37
09:24:04.610 CH2 $GPROT,-103.6,A*18
09:24:04.629 CH1 $GPHDT,257.8,T*3D
09:24:04.667 CH1 $GPROT,32.1,A*01
09:24:04.705 CH2 $GPHDT,256.1,T*35
09:24:04.706 CH1 $GPHDT,257.9,T*3C
09:24:04.746 CH1 $GPHDT,258.0,T*3A
09:24:04.783 CH1 $GPROT,14.8,A*0C
09:24:04.805 CH2 $GPHDT,255.9,T*3E
09:24:04.810 CH2 $GPROT,-120.3,A*1C
09:24:04.823 CH1 $GPHDT,257.9,T*3C
09:24:04.862 CH1 $GPHDT,258.0,T*3A
09:24:04.898 CH1 $GPROT,5.6,A*32
09:24:04.905 CH2 $GPHDT,255.7,T*30
09:24:05.005 CH2 $GPHDT,255.5,T*32
09:24:05.010 CH2 $GPROT,-108.2,A*17
09:24:05.032 CH2 $GPGGA,132717.00,3024.1011,N,08136.5818,W,2,17,0.8,6.1,M,-28.4,M,5.0,0138*7B
09:24:05.042 CH2 $GPVTG,256.7,T,,M,4.2,N,7.8,K,D*07
09:24:05.060 CH1 $GPGGA,132715.00,3024.1017,N,08136.5793,W,2,17,0.8,6.4,M,-28.4,M,5.0,0138*76
09:24:05.061 CH2 $GPRMC,132717.00,A,3024.1011,N,08136.5818,W,4.2,256.6,150926,006.9,W,D*3A
09:24:05.071 CH2 $GPZDA,132717.00,15,09,2026,00,00*6C
09:24:05.105 CH2 $GPHDT,255.3,T*34
09:24:05.135 CH1 $GPVTG,259.1,T,,M,4.2,N,7.8,K,D*0E
09:24:05.175 CH1 $GPHDT,257.9,T*3C
09:24:05.205 CH2 $GPHDT,255.2,T*35
09:24:05.210 CH2 $GPROT,-106.6,A*1D
09:24:05.215 CH1 $GPHDT,257.9,T*3C
09:24:05.252 CH1 $GPROT,-5.1,A*18
09:24:05.292 CH1 $GPHDT,258.0,T*3A
09:24:05.305 CH2 $GPHDT,255.0,T*37
09:24:05.331 CH1 $GPHDT,257.9,T*3C
09:24:05.371 CH1 $GPROT,-21.8,A*27
09:24:05.405 CH2 $GPHDT,254.8,T*3E
09:24:05.410 CH2 $GPROT,-76.8,A*25
09:24:05.410 CH1 $GPHDT,257.8,T*3D
09:24:05.505 CH2 $GPHDT,254.8,T*3E
09:24:05.573 CH1 $GPGGA,132715.50,3024.1015,N,08136.5800,W,2,17,0.8,6.2,M,-28.4,M,5.0,0138*72
09:24:05.605 CH2 $GPHDT,254.7,T*31
09:24:05.610 CH2 $GPROT,-71.3,A*29
09:24:05.612 CH1 $GPHDT,257.8,T*3D
09:24:05.652 CH1 $GPROT,-42.2,A*28
09:24:05.692 CH1 $GPHDT,257.8,T*3D
09:24:05.705 CH2 $GPHDT,254.5,T*33
09:24:05.731 CH1 $GPHDT,257.6,T*33
09:24:05.771 CH1 $GPROT,-74.6,A*29
09:24:05.805 CH2 $GPHDT,254.5,T*33
09:24:05.810 CH2 $GPROT,-62.9,A*21
09:24:05.810 CH1 $GPHDT,257.5,T*30
09:24:05.850 CH1 $GPHDT,257.3,T*36
09:24:05.890 CH1 $GPROT,-92.6,A*21
09:24:05.905 CH2 $GPHDT,254.3,T*35
09:24:06.005 CH2 $GPHDT,254.4,T*32
09:24:06.010 CH2 $GPROT,-46.1,A*2F
09:24:06.032 CH2 $GPGGA,132718.00,3024.1008,N,08136.5831,W,2,17,0.8,6.3,M,-28.4,M,5.0,0138*75
09:24:06.042 CH2 $GPVTG,255.5,T,,M,4.2,N,7.8,K,D*06
09:24:06.052 CH1 $GPGGA,132716.00,3024.1014,N,08136.5806,W,2,17,0.8,6.4,M,-28.4,M,5.0,0138*75
09:24:06.061 CH2 $GPRMC,132718.00,A,3024.1008,N,08136.5831,W,4.2,255.6,150926,006.9,W,D*35
09:24:06.071 CH2 $GPZDA,132718.00,15,09,2026,00,00*63
09:24:06.105 CH2 $GPHDT,254.2,T*34
09:24:06.127 CH1 $GPVTG,258.5,T,,M,4.2,N,7.8,K,D*0B
09:24:06.167 CH1 $GPHDT,257.2,T*37
09:24:06.205 CH2 $GPHDT,254.1,T*37
09:24:06.206 CH1 $GPHDT,257.0,T*35
09:24:06.210 CH2 $GPROT,-51.7,A*2F
09:24:06.248 CH1 $GPROT,-100.9,A*14
09:24:06.287 CH1 $GPHDT,256.9,T*3D
09:24:06.305 CH2 $GPHDT,254.1,T*37
09:24:06.327 CH1 $GPHDT,256.6,T*32
09:24:06.369 CH1 $GPROT,-104.8,A*11
09:24:06.405 CH2 $GPHDT,254.0,T*36
09:24:06.408 CH1 $GPHDT,256.4,T*30
09:24:06.410 CH2 $GPROT,-78.3,A*20
09:24:06.505 CH2 $GPHDT,253.9,T*38
09:24:06.571 CH1 $GPGGA,132716.50,3024.1012,N,08136.5812,W,2,17,0.8,6.5,M,-28.4,M,5.0,0138*72
09:24:06.605 CH2 $GPHDT,253.7,T*36
09:24:06.610 CH2 $GPROT,-80.4,A*20
09:24:06.610 CH1 $GPHDT,256.2,T*36
09:24:06.652 CH1 $GPROT,-105.3,A*1B
09:24:06.692 CH1 $GPHDT,256.1,T*35
09:24:06.705 CH2 $GPHDT,253.6,T*37
09:24:06.731 CH1 $GPHDT,255.9,T*3E
09:24:06.773 CH1 $GPROT,-111.9,A*14
09:24:06.805 CH2 $GPHDT,253.5,T*34
09:24:06.810 CH2 $GPROT,-93.8,A*2E
09:24:06.812 CH1 $GPHDT,255.7,T*30
09:24:06.852 CH1 $GPHDT,255.6,T*31
09:24:06.892 CH1 $GPROT,-95.9,A*29
09:24:06.905 CH2 $GPHDT,253.3,T*32
09:24:07.005 CH2 $GPHDT,253.1,T*30
09:24:07.010 CH2 $GPROT,-103.2,A*1C
09:24:07.032 CH2 $GPGGA,132719.00,3024.1004,N,08136.5843,W,2,17,0.8,6.3,M,-28.4,M,5.0,0138*7D
09:24:07.042 CH2 $GPVTG,254.3,T,,M,4.2,N,7.8,K,D*01
09:24:07.054 CH1 $GPGGA,132717.00,3024.1011,N,08136.5818,W,2,17,0.8,6.2,M,-28.4,M,5.0,0138*78
09:24:07.061 CH2 $GPRMC,132719.00,A,3024.1004,N,08136.5843,W,4.2,254.2,150926,006.9,W,D*38
09:24:07.071 CH2 $GPZDA,132719.00,15,09,2026,00,00*62
09:24:07.105 CH2 $GPHDT,252.9,T*39
09:24:07.129 CH1 $GPVTG,256.8,T,,M,4.2,N,7.8,K,D*08
09:24:07.169 CH1 $GPHDT,255.3,T*34
09:24:07.205 CH2 $GPHDT,252.8,T*38
09:24:07.208 CH1 $GPHDT,255.2,T*35
09:24:07.210 CH2 $GPROT,-131.6,A*19
09:24:07.250 CH1 $GPROT,-102.0,A*1F
09:24:07.290 CH1 $GPHDT,254.9,T*3F
09:24:07.305 CH2 $GPHDT,252.5,T*35
09:24:07.329 CH1 $GPHDT,254.9,T*3F
09:24:07.369 CH1 $GPROT,-72.8,A*21
09:24:07.405 CH2 $GPHDT,252.3,T*33
09:24:07.408 CH1 $GPHDT,254.8,T*3E
09:24:07.410 CH2 $GPROT,-137.7,A*1E
09:24:07.505 CH2 $GPHDT,252.1,T*31
09:24:07.571 CH1 $GPGGA,132717.50,3024.1009,N,08136.5824,W,2,17,0.8,6.3,M,-28.4,M,5.0,0138*7A
09:24:07.605 CH2 $GPHDT,252.0,T*30
09:24:07.610 CH2 $GPROT,-122.6,A*1B
09:24:07.610 CH1 $GPHDT,254.7,T*31
09:24:07.650 CH1 $GPROT,-59.6,A*26
09:24:07.690 CH1 $GPHDT,254.5,T*33
09:24:07.705 CH2 $GPHDT,251.6,T*35
09:24:07.729 CH1 $GPHDT,254.5,T*33
09:24:07.769 CH1 $GPROT,-49.7,A*26
09:24:07.805 CH2 $GPHDT,251.5,T*36
09:24:07.808 CH1 $GPHDT,254.4,T*32
09:24:07.810 CH2 $GPROT,-111.6,A*1B
09:24:07.848 CH1 $GPHDT,254.3,T*35
09:24:07.887 CH1 $GPROT,-69.0,A*23
09:24:07.905 CH2 $GPHDT,251.3,T*30
09:24:08.005 CH2 $GPHDT,251.2,T*31
09:24:08.010 CH2 $GPROT,-103.4,A*1A
09:24:08.032 CH2 $GPGGA,132720.00,3024.1001,N,08136.5855,W,2,17,0.8,6.3,M,-28.4,M,5.0,0138*75
09:24:08.042 CH2 $GPVTG,252.4,T,,M,4.2,N,7.8,K,D*00
09:24:08.050 CH1 $GPGGA,132718.00,3024.1008,N,08136.5831,W,2,17,0.8,6.3,M,-28.4,M,5.0,0138*75
09:24:08.061 CH2 $GPRMC,132720.00,A,3024.1001,N,08136.5855,W,4.2,252.3,150926,006.9,W,D*37
09:24:08.071 CH2 $GPZDA,132720.00,15,09,2026,00,00*68
09:24:08.105 CH2 $GPHDT,251.0,T*33
09:24:08.125 CH1 $GPVTG,255.5,T,,M,4.2,N,7.8,K,D*06
09:24:08.165 CH1 $GPHDT,254.2,T*34
09:24:08.204 CH1 $GPHDT,254.1,T*37
09:24:08.205 CH2 $GPHDT,250.8,T*3A
09:24:08.210 CH2 $GPROT,-67.3,A*2E
09:24:08.244 CH1 $GPROT,-62.0,A*28
09:24:08.283 CH1 $GPHDT,254.1,T*37
09:24:08.305 CH2 $GPHDT,250.6,T*34
09:24:08.323 CH1 $GPHDT,254.0,T*36
09:24:08.362 CH1 $GPROT,-62.6,A*2E
09:24:08.402 CH1 $GPHDT,253.8,T*39
09:24:08.405 CH2 $GPHDT,250.7,T*35
09:24:08.410 CH2 $GPROT,-50.5,A*2C
09:24:08.505 CH2 $GPHDT,250.5,T*37
09:24:08.565 CH1 $GPGGA,132718.50,3024.1006,N,08136.5837,W,2,17,0.8,6.1,M,-28.4,M,5.0,0138*7A
09:24:08.604 CH1 $GPHDT,253.7,T*36
09:24:08.605 CH2 $GPHDT,250.5,T*37
09:24:08.610 CH2 $GPROT,-20.5,A*2B
09:24:08.644 CH1 $GPROT,-91.8,A*2C
09:24:08.683 CH1 $GPHDT,253.6,T*37
09:24:08.705 CH2 $GPHDT,250.3,T*31
09:24:08.723 CH1 $GPHDT,253.4,T*35
09:24:08.762 CH1 $GPROT,-90.7,A*22
09:24:08.802 CH1 $GPHDT,253.3,T*32
09:24:08.805 CH2 $GPHDT,250.4,T*36
09:24:08.810 CH2 $GPROT,-11.0,A*2C
09:24:08.842 CH1 $GPHDT,253.0,T*31
09:24:08.881 CH1 $GPROT,-97.8,A*2A
09:24:08.905 CH2 $GPHDT,250.3,T*31
09:24:09.005 CH2 $GPHDT,250.3,T*31
09:24:09.010 CH2 $GPROT,-18.1,A*24
09:24:09.032 CH2 $GPGGA,132721.00,3024.0998,N,08136.5868,W,2,17,0.8,6.2,M,-28.4,M,5.0,0138*73
09:24:09.042 CH2 $GPVTG,251.5,T,,M,4.2,N,7.8,K,D*02
09:24:09.044 CH1 $GPGGA,132719.00,3024.1004,N,08136.5843,W,2,17,0.8,6.5,M,-28.4,M,5.0,0138*7B
09:24:09.061 CH2 $GPRMC,132721.00,A,3024.0998,N,08136.5868,W,4.2,251.5,150926,006.9,W,D*35
09:24:09.071 CH2 $GPZDA,132721.00,15,09,2026,00,00*69
09:24:09.105 CH2 $GPHDT,250.3,T*31
09:24:09.119 CH1 $GPVTG,254.3,T,,M,4.2,N,7.8,K,D*01
09:24:09.158 CH1 $GPHDT,252.9,T*39
09:24:09.198 CH1 $GPHDT,252.6,T*36
09:24:09.205 CH2 $GPHDT,250.3,T*31
09:24:09.209 CH2 $GPROT,7.0,A*36
09:24:09.240 CH1 $GPROT,-121.8,A*16
09:24:09.279 CH1 $GPHDT,252.5,T*35
09:24:09.305 CH2 $GPHDT,250.3,T*31
09:24:09.319 CH1 $GPHDT,252.2,T*32
09:24:09.360 CH1 $GPROT,-110.4,A*18
09:24:09.400 CH1 $GPHDT,252.0,T*30
09:24:09.405 CH2 $GPHDT,250.3,T*31
09:24:09.410 CH2 $GPROT,11.2,A*03
09:24:09.505 CH2 $GPHDT,250.4,T*36
09:24:09.562 CH1 $GPGGA,132719.50,3024.1003,N,08136.5849,W,2,17,0.8,6.4,M,-28.4,M,5.0,0138*72
09:24:09.602 CH1 $GPHDT,251.8,T*3B
09:24:09.605 CH2 $GPHDT,250.4,T*36
09:24:09.610 CH2 $GPROT,-11.0,A*2C
09:24:09.644 CH1 $GPROT,-119.2,A*17
09:24:09.683 CH1 $GPHDT,251.6,T*35
09:24:09.705 CH2 $GPHDT,250.3,T*31
09:24:09.723 CH1 $GPHDT,251.4,T*37
09:24:09.765 CH1 $GPROT,-115.3,A*1A
09:24:09.804 CH1 $GPHDT,251.2,T*31
09:24:09.805 CH2 $GPHDT,250.3,T*31
09:24:09.810 CH2 $GPROT,-0.5,A*19
09:24:09.844 CH1 $GPHDT,251.1,T*32
09:24:09.885 CH1 $GPROT,-100.6,A*1B
09:24:09.905 CH2 $GPHDT,250.3,T*31
09:24:10.005 CH2 $GPHDT,250.3,T*31
09:24:10.010 CH2 $GPROT,-34.4,A*2F
09:24:10.032 CH2 $GPGGA,132722.00,3024.0995,N,08136.5880,W,2,17,0.8,6.4,M,-28.4,M,5.0,0138*7D
09:24:10.042 CH2 $GPVTG,251.5,T,,M,4.2,N,7.8,K,D*02

… (the rest is in the original file)
```

## 09\_Satcom\_Session\_Log\_LT-100.csv

[Open the file](inputs/09_Satcom_Session_Log_LT-100.csv) · CSV table, 2 KB

| LT-100 SESSION LOG EXPORT | S/N LT1-40392 | FW 2.8 |   |   |   |   |
|---|---|---|---|---|---|---|
| session | start\_utc | length\_s | type | bytes\_up | bytes\_down | result |
| 3107 | 2026-09-13 12:37:26 | 44 | DATA | 12760 | 239 | OK |
| 3108 | 2026-09-13 13:51:43 | 83 | DATA | 24568 | 156 | OK |
| 3109 | 2026-09-13 14:13:41 | 65 | DATA | 19565 | 398 | OK |
| 3110 | 2026-09-13 15:26:39 | 9 | STATUS | 389 | 707 | OK |
| 3111 | 2026-09-13 16:30:57 | 6 | STATUS | 330 | 93 | OK |
| 3112 | 2026-09-13 17:52:27 | 8 | STATUS | 332 | 784 | OK |
| 3113 | 2026-09-13 18:20:10 | 44 | DATA | 13244 | 157 | OK |
| 3114 | 2026-09-13 19:12:11 | 9 | STATUS | 259 | 453 | OK |
| 3115 | 2026-09-14 12:57:07 | 7 | STATUS | 389 | 403 | OK |
| 3116 | 2026-09-14 13:56:17 | 9 | STATUS | 303 | 803 | OK |
| 3117 | 2026-09-14 14:17:10 | 9 | STATUS | 260 | 279 | OK |
| 3118 | 2026-09-14 15:05:01 | 28 | DATA | 8680 | 573 | OK |
| 3119 | 2026-09-14 15:37:26 | 57 | DATA | 16587 | 148 | OK |
| 3120 | 2026-09-14 16:08:19 | 7 | STATUS | 245 | 113 | OK |
| 3121 | 2026-09-14 16:37:47 | 65 | DATA | 19630 | 503 | OK |
| 3122 | 2026-09-15 12:07:30 | 41 | DATA | 11521 | 652 | OK |
| 3123 | 2026-09-15 12:52:10 | 9 | STATUS | 381 | 518 | OK |
| 3124 | 2026-09-15 13:05:22 | 63 | DATA | 19089 | 475 | OK |
| 3125 | 2026-09-15 13:36:48 | 7 | STATUS | 328 | 99 | OK |
| 3126 | 2026-09-15 14:12:05 | 88 | DATA | 27104 | 137 | OK |
| 3127 | 2026-09-15 14:55:33 | 52 | DATA | 15132 | 728 | OK |
| 3128 | 2026-09-15 15:08:10 | 8 | STATUS | 230 | 211 | OK |
| 3129 | 2026-09-15 15:41:20 | 71 | DATA | 20945 | 563 | OK |
| 3130 | 2026-09-15 16:15:44 | 46 | DATA | 13892 | 614 | OK |
| 3131 | 2026-09-15 16:49:05 | 6 | STATUS | 270 | 627 | OK |
| 3132 | 2026-09-16 12:29:01 | 6 | STATUS | 244 | 884 | OK |
| 3133 | 2026-09-16 13:55:23 | 6 | STATUS | 298 | 200 | OK |
| 3134 | 2026-09-16 14:29:40 | 9 | STATUS | 330 | 856 | OK |
| 3135 | 2026-09-16 15:55:12 | 8 | STATUS | 379 | 466 | OK |
| 3136 | 2026-09-16 17:14:45 | 8 | STATUS | 400 | 392 | OK |
| 3137 | 2026-09-17 12:41:24 | 9 | STATUS | 189 | 533 | OK |
| 3138 | 2026-09-17 13:38:12 | 9 | STATUS | 203 | 303 | OK |
| 3139 | 2026-09-17 14:10:36 | 9 | STATUS | 267 | 615 | OK |
| 3140 | 2026-09-17 15:36:35 | 57 | DATA | 18183 | 461 | OK |
| 3141 | 2026-09-17 16:16:58 | 6 | STATUS | 415 | 241 | OK |
| 3142 | 2026-09-17 17:01:37 | 57 | DATA | 17157 | 372 | OK |

## 10\_RB\_Checks\_15-16\_Sep\_2026.xlsx

[Open the file](inputs/10_RB_Checks_15-16_Sep_2026.xlsx) · Excel workbook, 14 KB

**Sheet: Deck log 15 Sep**

| R/V Ribault deck log, Tuesday 15 September 2026 (typed from the wheelhouse book) |   |   |
|---|---|---|
| Times to the nearest 5 minutes. |   |   |
| Time (local) | Entry | Init. |
| 07:20 | Nav electronics on. W. Thompson aboard with line monitor. | BG |
| 07:40 | Lines off, Trout River dock. 3 on board + WT. | BG |
| 07:55 | Under Main St bridge and the railroad trestle, hand steering. HDG LOST alarm, cleared after. | BG |
| 08:05 | Sonar topside on. | SJ |
| 08:10 | A-frame: sound velocity cast 1. HDG LOST alarm on pilot. | BG |
| 08:20 | Start of lines, Drummond Creek Range. Pilot in AUTO. | BG |
| 08:30 | Pilot dropped out, HDG LOST. Back in AUTO 08:35. | BG |
| 08:45 | A-frame: cast 2. | SJ |
| 09:05 | Pilot dropped out. | BG |
| 09:15 | Pilot dropped out again. Hand steered rest of line. | BG |
| 09:30 | A-frame: cast 3. | SJ |
| 09:45 | Pilot hunting 4 either side on easterly lines, same on westerly. | BG |
| 10:00 | Pilot dropped out. | BG |
| 10:15 | A-frame: cast 4. Pilot dropped out again with winch running. | BG |
| 10:35 | A-frame: cast 5. | SJ |
| 10:40 | Pilot dropped out. | BG |
| 10:55 | Pilot dropped out. | BG |
| 11:00 | A-frame: cast 6. | SJ |
| 11:20 | Pilot dropped out. | BG |
| 11:40 | A-frame: cast 7. Pilot dropped out, winch running. | BG |
| 11:55 | Pilot dropped out. Wheelhouse 88 F. | BG |
| 12:05 | A-frame: cast 8. | SJ |
| 12:15 | Pilot dropped out. | BG |
| 12:30 | Pilot dropped out. Staying in hand steering. | BG |
| 12:40 | A-frame: cast 9. End of lines. Head up. | SJ |
| 12:55 | Main St bridge inbound. Alarm again. | BG |
| 13:10 | Alongside. Electronics left on for W. Thompson. | BG |

**Sheet: AP1 alarms 15 Sep**

| AP-60 alarm history, 15 September 2026 (copied from MENU &gt; SERVICE &gt; ALARMS) |   |   |   |   |   |
|---|---|---|---|---|---|
| Pilot clock read 10:14:47 when GPS time was 10:14:00 local, 16 Sep. |   |   |   |   |   |
| No. | Date | Time on | Time off | Alarm | Mode at alarm |
| 1 | 15 Sep | 07:54:01 | 07:54:16 | HDG LOST | STBY |
| 2 | 15 Sep | 08:08:27 | 08:09:09 | HDG LOST | STBY |
| 3 | 15 Sep | 08:32:09 | 08:33:21 | HDG LOST | AUTO |
| 4 | 15 Sep | 09:06:19 | 09:07:23 | HDG LOST | AUTO |
| 5 | 15 Sep | 09:17:54 | 09:19:13 | HDG LOST | AUTO |
| 6 | 15 Sep | 09:59:29 | 10:00:55 | HDG LOST | AUTO |
| 7 | 15 Sep | 10:13:02 | 10:14:31 | HDG LOST | AUTO |
| 8 | 15 Sep | 10:42:01 | 10:43:36 | HDG LOST | AUTO |
| 9 | 15 Sep | 10:56:30 | 10:57:23 | HDG LOST | AUTO |
| 10 | 15 Sep | 11:20:39 | 11:22:21 | HDG LOST | AUTO |
| 11 | 15 Sep | 11:42:17 | 11:43:29 | HDG LOST | AUTO |
| 12 | 15 Sep | 11:57:19 | 11:59:09 | HDG LOST | AUTO |
| 13 | 15 Sep | 12:16:41 | 12:17:28 | HDG LOST | AUTO |
| 14 | 15 Sep | 12:29:04 | 12:31:00 | HDG LOST | AUTO |
| 15 | 15 Sep | 12:58:21 | 12:58:39 | HDG LOST | STBY |

**Sheet: Meter readings 16 Sep**

| Console readings, alongside, 16 September 2026. W. Thompson. Fluke 87V, asset MC-T-019 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| No. | Group | From (+) | To (-) | Unit | Reading | Note |
| 1 | Supply, engines off, all nav breakers on | SC1 J1-1 | SC1 J1-2 | V DC | 12.71 |   |
| 2 | Supply, engines off, all nav breakers on | BU1 + | BU1 - | V DC | 12.74 |   |
| 3 | Supply, engines off, all nav breakers on | AP1 + | AP1 - | V DC | 12.66 | Pilot in STBY |
| 4 | Supply, engines off, all nav breakers on | RD1 + | RD1 - | V DC | 12.58 | Transmitting |
| 5 | Supply, engines off, all nav breakers on | AI1 + | AI1 - | V DC | 12.7 |   |
| 6 | Supply, engines off, all nav breakers on | VH1 + | VH1 - | V DC | 12.69 | Receive |
| 7 | Supply, engines off, all nav breakers on | VH1 + | VH1 - | V DC | 12.31 | Transmit, high power, dummy load |
| 8 | Supply, engines off, all nav breakers on | SAT1 + | SAT1 - | V DC | 12.7 |   |
| 9 | Supply, engines off, all nav breakers on | MB1 + | MB1 - | V DC | 12.62 |   |
| 10 | Supply, engines off, all nav breakers on | SC1 J1-2 | Nav negative bus | mV DC | 9 |   |
| 11 | Supply, engines off, all nav breakers on | MB1 - | Nav negative bus | mV DC | 31 |   |
| 12 | Supply, engines off, all nav breakers on | Nav negative bus | Hull at engine room bond | mV DC | 14 |   |
| 13 | Signals, SC1 outputs paused in SCView | TB2-1 | TB2-3 | V DC | 0.14 |   |
| 14 | Signals, SC1 outputs paused in SCView | TB2-2 | TB2-3 | V DC | 0.06 |   |
| 15 | Signals, SC1 outputs paused in SCView | TB2-4 | TB2-6 | V DC | 0.16 |   |
| 16 | Signals, SC1 outputs paused in SCView | TB2-5 | TB2-6 | V DC | 3.81 |   |
| 17 | Signals, SC1 outputs paused in SCView | TB2-7 | TB2-8 | V DC | -5.9 |   |
| 18 | Signals, SC1 outputs paused in SCView | BU1 J1-1 | BU1 J1-2 | V DC | 0.08 |   |
| 19 | Signals, SC1 outputs paused in SCView | TB3-1 | TB3-2 | V DC | -3.62 |   |
| 20 | Signals, SC1 outputs paused in SCView | TB3-3 | TB3-4 | V DC | -3.64 |   |
| 21 | Signals, SC1 outputs paused in SCView | TB3-5 | TB3-6 | V DC | -3.71 |   |
| 22 | Signals, SC1 outputs paused in SCView | TB3-7 | TB3-8 | V DC | -3.88 |   |
| 23 | Signals, SC1 outputs paused in SCView | AP1 J3-1 | AP1 J3-2 | V DC | -3.6 | Plug in place |
| 24 | Signals, SC1 outputs paused in SCView | RD1 J5-1 | RD1 J5-2 | V DC | -3.62 | Plug in place |
| 25 | Signals, SC1 outputs paused in SCView | AI1 J2-1 | AI1 J2-2 | V DC | -3.7 | Plug in place |
| 26 | Signals, SC1 outputs paused in SCView | UA1 A | UA1 B | V DC | -3.64 |   |
| 27 | Signals, SC1 outputs paused in SCView | VH1 yellow | VH1 green | V DC | -5.8 |   |
| 28 | Signals, SC1 outputs paused in SCView | MB1 DB9-2 | MB1 DB9-5 | V DC | 0.09 | Back-probed |
| 29 | Signals, SC1 outputs running | TB2-9 | TB2-10 | Hz | 1 | PPS |
| 30 | Signals, SC1 outputs running | TB2-9 | TB2-10 | V peak | 4.9 | PPS, meter peak hold |
| 31 | Signals, SC1 outputs running | MB1 PPS BNC ctr | MB1 PPS BNC shield | V peak | 4.8 |   |
| 32 | Continuity, all nav breakers off, plugs in place | SC1 J2-1 | TB2-1 | ohm | 0.3 |   |
| 33 | Continuity, all nav breakers off, plugs in place | SC1 J2-2 | TB2-2 | ohm | 0.3 |   |
| 34 | Continuity, all nav breakers off, plugs in place | SC1 J2-3 | TB2-3 | ohm | 0.3 |   |
| 35 | Continuity, all nav breakers off, plugs in place | SC1 J2-4 | TB2-4 | ohm | 0.3 |   |
| 36 | Continuity, all nav breakers off, plugs in place | SC1 J2-5 | TB2-5 | ohm | 0.3 |   |
| 37 | Continuity, all nav breakers off, plugs in place | SC1 J2-6 | TB2-6 | ohm | 0.3 |   |
| 38 | Continuity, all nav breakers off, plugs in place | SC1 J2-7 | TB2-7 | ohm | 0.3 |   |
| 39 | Continuity, all nav breakers off, plugs in place | SC1 J2-8 | TB2-8 | ohm | 0.3 |   |
| 40 | Continuity, all nav breakers off, plugs in place | TB2-1 | BU1 J1-1 | ohm | 0.1 |   |
| 41 | Continuity, all nav breakers off, plugs in place | TB2-2 | BU1 J1-2 | ohm | 0.1 |   |
| 42 | Continuity, all nav breakers off, plugs in place | TB2-1 | MB1 DB9-2 | ohm | 0.6 |   |
| 43 | Continuity, all nav breakers off, plugs in place | TB2-2 | MB1 DB9-5 | ohm | 0.6 |   |
| 44 | Continuity, all nav breakers off, plugs in place | TB2-3 | MB1 DB9-5 | ohm | 0.8 |   |
| 45 | Continuity, all nav breakers off, plugs in place | TB2-2 | TB2-3 | ohm | 0.7 |   |
| 46 | Continuity, all nav breakers off, plugs in place | TB2-5 | TB2-6 | kohm | 38 |   |
| 47 | Continuity, all nav breakers off, plugs in place | TB2-1 | TB2-3 | kohm | 41 |   |
| 48 | Continuity, all nav breakers off, plugs in place | TB2-4 | UA1 A | ohm | 0.6 |   |
| 49 | Continuity, all nav breakers off, plugs in place | TB2-5 | UA1 B | ohm | 0.6 |   |
| 50 | Continuity, all nav breakers off, plugs in place | TB2-7 | VH1 yellow | ohm | 0.4 |   |
| 51 | Continuity, all nav breakers off, plugs in place | TB2-8 | VH1 green | ohm | 0.4 |   |
| 52 | Continuity, all nav breakers off, plugs in place | TB3-1 | AP1 J3-1 | ohm | 0.4 |   |
| 53 | Continuity, all nav breakers off, plugs in place | TB3-2 | AP1 J3-2 | ohm | 0.4 |   |
| 54 | Continuity, all nav breakers off, plugs in place | TB3-3 | RD1 J5-1 | ohm | 0.3 |   |
| 55 | Continuity, all nav breakers off, plugs in place | TB3-4 | RD1 J5-2 | ohm | 0.3 |   |
| 56 | Continuity, all nav breakers off, plugs in place | TB3-5 | AI1 J2-1 | ohm | 0.3 |   |
| 57 | Continuity, all nav breakers off, plugs in place | TB3-6 | AI1 J2-2 | ohm | 0.3 |   |
| 58 | Continuity, all nav breakers off, plugs in place | TB2-9 | MB1 PPS BNC ctr | ohm | 0.7 |   |

… (4 more rows in the original file)

**Sheet: Mast look 16 Sep**

| What is on each pad, looked at from the ladder, 16 September 2026. W. Thompson |   |   |   |
|---|---|---|---|
| Pad | Fitted | Condition | SWR |
| 1 | SC-220 antenna unit | Tight, level. Connector dry, taped | - |
| 2 | Radar scanner | Turns freely | - |
| 3 | LT-100 satcom antenna | Moved here 24 Apr 2026, deck crew. Tight. Own 10 m lead | - |
| 4 | AIS VHF stub whip | Tight | 1.3 |
| 5 | VHF-1, 2.4 m whip | Tight | 1.4 |
| 6 | VHF-2 stub whip | Tight | 1.5 |
| 7 | Empty stub, capped |   |   |
| 8 | Empty stub, capped |   |   |
| 9 | None. Stub cut off when the new A-frame was fitted, April 2026 |   |   |
| 10 | AIS GNSS antenna | Tight, connector taped | - |

**Sheet: Stores on hand**

| Electronics stores that can be used on R/V Ribault, counted 17 September 2026 |   |   |   |   |
|---|---|---|---|---|
| Stock no. | Item | Unit | Qty | Where |
| W-22-3 | Cable, 22 AWG 3-core twisted, foil + drain | m | 30 | Shop |
| W-22-2P | Cable, 22 AWG 2-pair, foil + drain | m | 18 | Shop |
| W-COAX-58 | RG-58 C/U | m | 25 | Shop |
| W-COAX-213 | RG-213 | m | 6 | Shop |
| C-FER-05 | Ferrule, 0.5 mm2, insulated | ea | 180 | Van |
| C-FER-T05 | Twin ferrule, 2 x 0.5 mm2 | ea | 40 | Van |
| C-DB9F | DB9 female, solder, with hood | ea | 4 | Van |
| C-PL259 | PL-259, RG-213 | ea | 6 | Van |
| C-TNC | TNC plug, RG-58 | ea | 5 | Van |
| C-BNC | BNC plug, RG-58 | ea | 5 | Van |
| T-DIN-25 | DIN terminal, 2.5 mm2, grey | ea | 14 | Van |
| T-JMP | Jumper bar, 2-way | ea | 10 | Van |
| L-SLV | Wire marker sleeves, printed on request | set | 1 | Shop |
| S-AMAL | Self-amalgamating tape | roll | 5 | Van |
| S-HS | Heat shrink, adhesive, assorted | box | 1 | Van |
| S-ANT | Thread anti-seize, aluminum-safe | tube | 1 | Van |
| F-3A | Blade fuse 3 A | ea | 10 | Van |
| F-5A | Blade fuse 5 A | ea | 10 | Van |
| R-120 | Resistor 120 ohm 0.5 W | ea | 12 | Shop |
| E-DL50 | Dummy load, 50 ohm, 100 W | ea | 1 | Shop |
| E-LAP | Service laptop, SCView loaded, USB lead | ea | 1 | Van |
| E-LM8 | LM-8 line monitor | ea | 1 | Van |

## 11\_Talleyrand\_Service\_History\_2026-09-17.docx

[Open the file](inputs/11_Talleyrand_Service_History_2026-09-17.docx) · Word document, 37 KB

**TALLEYRAND MARINE ELECTRONICS, LLC**

Talleyrand Avenue, Jacksonville, FL Sales, service, installation

**Service history and recommendation**

| Customer       | Mill Cove Hydrographic, Inc., attn. Silvia Rojas |
|----------------|--------------------------------------------------|
| Vessel         | R/V Ribault                                      |
| Our references | WO 26-0318, WO 26-0742                           |
| Written by     | Jose Papadakis, field service                    |
| Date           | 17 September 2026                                |

**1. WO 26-0318, 12 March 2026: MB-400 sonar topside, connection to ship's data**

- Ran one 3-core data cable (C212) and one coax (C213) from the console terminal strip TB2 to the survey desk.

- The MB-400 takes RS-232 only. Data is taken from compass Port 1. RXD (DB9-2) to TX1A at TB2-1. Signal ground (DB9-5) to SIG GND at TB2-3. TX1B left unconnected at the sonar, as is normal for a single-ended listener on a differential talker. Blue core cut back at both ends.

- Compass Port 1: added GGA, VTG and ZDA for the sonar. Port stays at 4800 because the pilot accepts nothing else. MB-400 COM2 set to 4800 to match.

- PPS coax connected, TB2-9 and TB2-10 to the BNC. Topside shows PPS OK, position OK, heading OK, time OK.

- Pilot, radar and AIS left as found. Drawing sheets 1 and 2 and the wire list marked up as Rev C and left aboard.

- Tested alongside for 25 minutes. No alarms.

**2. WO 26-0742, 21 July 2026: pilot hunting, heading alarms**

- Captain reported the pilot swinging about 5 degrees either side on survey lines, and several HDG LOST alarms a day.

- Alongside: no alarm in 40 minutes. All screws on TB2 and TB3 checked tight. Compass heading agreed with the dock heading.

- Followed the AP-60 tuning table. RUDDER GAIN 5 to 3. DEADBAND 1 to 3. Short run on the river. Swing now about 4 degrees.

- Steering gear checked for play. None found. Rudder reference smooth.

**3. Recommendation**

The pilot, the radar and the sonar all take their heading from the SC-220, and all three have had trouble since the spring. The alarms come and go with no pattern we can repeat at the dock. The compass manual says to exchange the processor once the antenna position, supply and cabling are in order. We recommend:

1.  Exchange the SC-220 complete, antenna unit and processor unit.

2.  Run a separate supply to the new compass from its own battery. The captain sees the alarm when the A-frame winch runs, and we believe the supply dips.

3.  If the pilot still hunts with the new compass, exchange the AP-60 course computer.

We have an SC-220 on the shelf and can hold it until 30 September.

Jose Papadakis  
Talleyrand Marine Electronics, LLC

## 12\_Fwd\_Ribault\_messages.eml

[Open the file](inputs/12_Fwd_Ribault_messages.eml) · email, 4 KB

```
From: Silvia Rojas <s.rojas@millcovehydro.com>
To: Pedro Tanaka <p.tanaka@millcovehydro.com>
Date: Fri, 18 Sep 2026 08:41:07 -0400
Subject: Fwd: Ribault electronics, messages for the file

Pedro,

The messages on Ribault's electronics, in one place for the file.

Silvia Rojas
Vessel Systems Manager
Mill Cove Hydrographic, Inc.


---------- Forwarded message ----------
From: Samantha Novak <s.novak@millcovehydro.com>
Date: Thu, Sep 17, 2026 at 4:52 PM
Subject: Ribault, Tuesday 29 September
To: Silvia Rojas <s.rojas@millcovehydro.com>

Silvia,

Ribault is yours on Tuesday the 29th from 07:00 to 15:00 at the Trout River dock. She leaves for the Fernandina job at 15:30 and is booked every day after that until 24 October, so there is no second visit.

The man lift for the mast is ours from 09:00 to 11:00 only. After that it goes to the yard next door. Captain Guerrero can take her out on the river between 13:00 and 14:30 if you want a run. Selam will be aboard all day.

No welding, drilling or cutting on the hardtop or mast. The coating warranty inspection is on 5 October. Use the stubs that are there.

Nothing ordered now will be here by the 29th. Accounts has closed the month to new purchase orders.

Samantha Novak
Operations


---------- Forwarded message ----------
From: Wei Thompson <w.thompson@millcovehydro.com>
Date: Wed, Sep 16, 2026 at 5:20 PM
Subject: Ribault readings
To: Pedro Tanaka <p.tanaka@millcovehydro.com>
Cc: Silvia Rojas <s.rojas@millcovehydro.com>

Pedro,

Yesterday I rode along with the LM-8 on the console. Today I took the meter round it at the dock. The monitor file, a raw capture with three pieces in it, the satcom log, the settings from every unit and my readings are in the job folder. I copied the pilot's alarm list by hand and checked it twice.

I measured at the terminals and plugs. I did not move any wires.

I set the LM-8 clock from my watch.

Wei


---------- Forwarded message ----------
From: Selam Jones <s.jones@millcovehydro.com>
Date: Mon, Sep 14, 2026 at 7:06 PM
Subject: Sonar timing on Ribault
To: Silvia Rojas <s.rojas@millcovehydro.com>

Silvia,

I ran a patch test on Ribault this afternoon because features were not lining up between opposite lines. Roll, pitch and yaw came out close to the spring values. Latency came out at 2.10 seconds, and it repeated on all three pairs. The figure in the vessel file had been zero since March, because nobody ran a latency pair in the spring. I have put 2.10 in the survey software and the opposite lines now agree.

What I cannot correct is that the bottom still jumps along track now and then, by about two meters, twice in a row, then jumps back the same way a minute or so later. The topside writes TIME STEP lines when it happens. Deltasonde says the topside is following the time it is given.

I would like to know whether the 2.10 is safe to survey with at Fernandina, where we sail at higher speed and the client checks our overlaps.

Selam Jones
Party Chief


---------- Forwarded message ----------
From: Benjamin Guerrero <b.guerrero@millcovehydro.com>
Date: Fri, Sep 11, 2026 at 6:38 PM
Subject: Ribault pilot and radar
To: Silvia Rojas <s.rojas@millcovehydro.com>

Silvia,

Here is what is wrong in my wheelhouse, for the record.

1. The pilot drops out with HDG LOST, a dozen times or more in a working day. It began in the spring and is worse in the heat. The first hour is nearly always clean. It happens when they run the A-frame winch, so I would look there.
2. The pilot hunts 4 or 5 degrees each side on the lines. It never did that last year. Talleyrand turned the gain down in July and it helped very little. Now she is slow to come round as well.
3. The radar picture swings off the chart every time we turn, then comes back once she is steady.
4. Two ship pilots have told me our AIS target shows no heading. One of them said it has been so as long as he has seen the boat.

The VHF is good. Position on the red-button radio is good. Please keep it that way.

Benjamin Guerrero
Master, R/V Ribault
```
