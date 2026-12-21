# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-12\_IO\_Wiring\_Drawing\_Standard\_Rev4.pdf

[Open the file](inputs/DS-12_IO_Wiring_Drawing_Standard_Rev4.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Red Hills Centrifugal, Inc.   DS-12 Rev 4
Page 1
DS-12 Instrument and I/O wiring drawings
Red Hills Centrifugal, Inc. Controls Engineering drafting standard. Rev 4, 09/15/2025. Owner: C. Henderson
1 Scope
Covers wiring sheets for remote I/O panels and test stand instrument panels. The panel shop wires from these
sheets and the stand technicians troubleshoot from them, so each conductor is shown from the device terminal to
the module terminal.
2 Sheets
2.1 B size, 11 x 17 in landscape, drawn 1:1 in model space at plotted size. Units are inches. Start from
RHC_B-size_IO_template.dxf and use its layers, text style and blocks. The symbols to the right of the border are a
library. Clear them from the finished sheet.
2.2 One I/O module to a sheet. Channel 0 goes at the top. Draw every channel, including spares.
2.3 Columns run left to right: field device, field cable, junction box, home run, terminal strip, panel wiring, module,
service and PLC address.
2.4 Minimum text height is 0.08 in, apart from the small labels already in the title block. No text may sit on a line or
on other text.
3 Title block and revisions
3.1 Title line 1 is the stand and panel, line 2 the slot and function, line 3 the module. Fill in work order, drawing
number, sheet, drawn by and date.
3.2 A new sheet is first issued as Rev A, ISSUED FOR REVIEW. Checked and approved stay blank until the
checker signs. The released sheet goes to Rev 0.
4 Layers
Layer
Colour
Weight, mm
Linetype
Use
BORDER
7 White
0.50
Continuous
Border and title block lines
TITLE
7 White
0.25
Continuous
Title block and revision text
DEVICE
4 Cyan
0.35
Continuous
Field and panel devices
TERM
3 Green
0.25
Continuous
Terminal strips and junction box terminals
MODULE
5 Blue
0.35
Continuous
I/O modules
WIRE
1 Red
0.35
Continuous
Conductors, jumpers, connection dots
BUS
1 Red
0.50
Continuous
24 V and 0 V bus lines
SHIELD
6 Magenta
0.18
Dashed
Shields and drain wires
ENCL
8 Grey
0.25
Phantom
Panel and junction box outlines
WIRENO
2 Yellow
0.18
Continuous
Wire numbers
TEXT
7 White
0.18
Continuous
Tags, cable numbers, descriptions
NOTES
7 White
0.18
Continuous
General notes
5 What each channel shows
5.1 Tag in an instrument bubble, device terminal numbers, field cable number, junction box terminals, home run
cable with its pair, triad or quad number and conductor colours, terminal strip numbers, wire numbers, fuse, module
terminal number and name, PLC address, service, range and signal type.
5.2 Cables that run straight from the device to the panel are drawn with no junction box.
5.3 For an instrument with its own supply, note the source beside the device, for example 120 VAC FROM LP-4
CKT 7. Do not draw the power wiring.

--- page 2 of 2 ---
Red Hills Centrifugal, Inc.   DS-12 Rev 4
Page 2
6 Terminal strips
6.1 The strip has the slot number: TB3 is slot 3. Channel n takes terminals in this order.
Module type
Terminals per channel
First terminal
Order
Analog input and output
4
4n + 1
P (supply), S (signal), R (return), SH (shield)
RTD
5
5n + 1
A (EX+), B (S+), C (S-), D (EX-), SH (shield)
6.2 All terminals are drawn, used or not. A terminal with nothing on it is left open.
7 Wire numbers
7.1 Four digits then a letter: stand, slot, two-digit channel, then the terminal letter from 6.1. Stand 4, slot 3, channel
2, signal is 4302S.
7.2 The number stays the same through junction boxes and terminal strips. It changes across a fuse or a device.
Where a panel device sits in series with the signal, the wire between it and the module takes a 1 after the letter, as
in 4302S1.
7.3 Bus conductors keep the bus name, such as 24V2+. Shield drains are not numbered.
7.4 Show the number on the home run or field side and again on the panel side.
8 Analog channels
8.1 Two-wire transmitters are powered from the 24V2+ bus through a fuse at terminal P. Terminal S goes to the
module input. Module return goes to terminal R and R is jumpered to 0V2.
8.2 Self-powered outputs land on S and R. Fit no fuse and no jumper to 0V2. Leave P open.
8.3 Analog output channels land on S and R in the same way. Where the panel also powers the device, use P with
a fuse for the supply and jumper R to 0V2.
8.4 Fuses are numbered F, slot, two-digit channel: F302. Use 0.25 A for a two-wire loop and 1 A for a powered
actuator. Show the rating.
8.5 Spare analog channels are wired from the module to S and R and marked SPARE. Use the current terminal. Fit
no fuse and no jumper.
9 RTD channels
9.1 Four-wire sensors use A, B, C and D. Three-wire sensors use A, C and D, and B stays open. The EX+ to S+
jumper is drawn at the module.
9.2 Where a three-wire sensor comes back in a quad, the green conductor is spare. Tape it back at both ends and
say so on the sheet.
10 Shields
10.1 Draw the shield on every signal cable. Carry it through the junction box on its own terminal, isolated from the
box.
10.2 Shields are grounded at the panel only. Join the SH terminals on the strip and take one lead to the IG bar. At
the device the shield is cut and taped.
11 Supplies and references between sheets
11.1 24V2+, 0V2 and IG come from the power sheet. Mark each with the XREF-IN or GND-IG symbol and the sheet
number it comes from.
12 Files
12.1 One DXF to a sheet, named drawing number, underscore, revision: RHC-TS4-E-402_0.dxf. Plot the set to one
PDF at 11 x 17, monochrome, in sheet order.
```

## RHC-TS4-E-401\_E-402\_rev0.pdf

[Open the file](inputs/RHC-TS4-E-401_E-402_rev0.pdf) · PDF, 891 KB

2 drawn or scanned pages (891 KB).

## RHC-TS4-E-402\_0.dxf

[Open the file](inputs/RHC-TS4-E-402_0.dxf) · CAD drawing (DXF), 141 KB

```
Drawing with 415 objects on the layers 0, Defpoints, BORDER, TITLE, DEVICE, TERM, MODULE, WIRE, BUS, SHIELD, ENCL, WIRENO, TEXT, NOTES
Text in the drawing:
NOTES
1.
CONTACTS ARE SHOWN DE-ENERGIZED, WITH NO FLOW AND NO PRESSURE.
2.
FIELD WIRING AT JB-43 PER TERMINATION RECORD TR-43.
3.
PANEL WIRE #18 AWG MTW, BLUE FOR DC. HOME RUN HR-43 IS 12 PR #18.
4.
SPARE CHANNELS ARE WIRED TO TB1. NO FIELD WIRING.
5.
FOR RACK LAYOUT AND 24 VDC SUPPLY SEE E-401.
FIELD DEVICE
FIELD CABLE
JB-43
HOME RUN HR-43
TB1
PANEL WIRING
SLOT 1
SERVICE / PLC ADDRESS
RIO-4
4100S
E-STOP RELAY HEALTHY
ES-440   RIO4:1:I.Pt00.Data
ES-440
RELAY SR-4
PANEL WIRE
4100P
4100S
4101S
LOCAL / REMOTE SELECTOR, CLOSED IN REMOTE
HS-441   RIO4:1:I.Pt01.Data
HS-441
PANEL DOOR
PANEL WIRE
4101P
4101S
4102S
HIGH-HIGH DISCHARGE PRESSURE
PSHH-442   RIO4:1:I.Pt02.Data
PSHH-442
IC-442
PR 1
WH
BK
4102P
4102S
4103S
CONDENSER WATER FLOW PROVEN
FSL-443   RIO4:1:I.Pt03.Data
FSL-443
IC-443
PR 2
WH
BK
4103P
4103S
4104S
CHILLED WATER FLOW PROVEN
FSL-444   RIO4:1:I.Pt04.Data
FSL-444
IC-444
PR 3
WH
BK
4104P
4104S
4105S
SUCTION ISOLATION VALVE OPEN
ZSO-445   RIO4:1:I.Pt05.Data
ZSO-445
IC-445
PR 4
WH
BK
4105P
4105S
4106S
SUCTION ISOLATION VALVE CLOSED
ZSC-445   RIO4:1:I.Pt06.Data
ZSC-445
IC-445
PR 5
WH
BK
4106P
4106S
4107S
DISCHARGE ISOLATION VALVE OPEN
ZSO-446   RIO4:1:I.Pt07.Data
ZSO-446
IC-446
PR 6
WH
BK
4107P
4107S
4108S
DISCHARGE ISOLATION VALVE CLOSED
ZSC-446   RIO4:1:I.Pt08.Data
ZSC-446
IC-446
PR 7
WH
BK
4108P
4108S
4109S
COMPRESSOR DRIVE READY
YS-447   RIO4:1:I.Pt09.Data
YS-447
DRIVE CD-4
IC-447
4109P
4109S
4110S
COMPRESSOR DRIVE FAULT
YS-448   RIO4:1:I.Pt10.Data
YS-448
DRIVE CD-4
IC-448
4110P
4110S
4111S
REFRIGERANT LEAK MONITOR ALARM
ASH-449   RIO4:1:I.Pt11.Data
ASH-449
CONSOLE
IC-449
4111P
4111S
4112S
TEST ENCLOSURE DOOR CLOSED
ZS-450   RIO4:1:I.Pt12.Data
ZS-450
PNP, NO
0V1
IC-450
4112P
4112S
4113S
INSTRUMENT AIR PRESSURE LOW
PSL-451   RIO4:1:I.Pt13.Data
PSL-451
IC-451
PR 8
WH
BK
4113P
4113S
4114S
SPARE
RIO4:1:I.Pt14.Data
4115S
SPARE
RIO4:1:I.Pt15.Data
F100  1 A
F108  1 A
24V1+
0V1
```

## RHC-TS4-HU-001\_Hookup\_Sheets.pdf

[Open the file](inputs/RHC-TS4-HU-001_Hookup_Sheets.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
RHC-TS4-HU-001 Rev 1
Page 1
Hookup sheets, RIO-4 and Stand 4 devices
Document RHC-TS4-HU-001, Rev 1, 01/30/2026. Terminal data taken from the makers' manuals for the equipment
on the I/O list. Compiled by P. Bowman.
H-1 N5-AI8 analog input, 8 channels (slots 3 and 4)
Each channel takes current or voltage, set in the PLC configuration. Channels are isolated from each other and
from the backplane. Input resistance is 250 ohm on current, over 1 megohm on voltage. The module does not
supply loop power.
Channel
V+
I+
RTN
0
1
2
3
1
4
5
6
2
7
8
9
3
10
11
12
4
13
14
15
5
16
17
18
6
19
20
21
7
22
23
24
H-1.1 Two-wire transmitter
Two-wire transmitter
+
-
V+
I+
RTN
+24 V
0 V
H-1.2 Self-powered 4-20 mA output
Self-powered output
+
-
V+
I+
RTN
H-1.3 0-10 V output
Voltage output
+
-
V+
I+
RTN

--- page 2 of 3 ---
RHC-TS4-HU-001 Rev 1
Page 2
H-2 N5-RTD8 RTD input, 8 channels (slot 5)
Pt100, 2, 3 or 4 wire, set by channel. EX terminals carry the excitation current, S terminals the sense.
Channel
EX+
S+
S-
EX-
0
1
2
3
4
1
5
6
7
8
2
9
10
11
12
3
13
14
15
16
4
17
18
19
20
5
21
22
23
24
6
25
26
27
28
7
29
30
31
32
H-2.1 Four-wire sensor
Pt100
1
2
3
4
EX+
S+
S-
EX-
WH
WH
RD
RD
H-2.2 Three-wire sensor. Jumper EX+ to S+ at the module.
Pt100
1
3
4
EX+
S+
S-
EX-
WH
RD
RD
jumper
H-3 N5-AO4 analog output, 4 channels (slot 6)
Each channel sources 4-20 mA from I+ or 0-10 V from V+, set in the PLC configuration. Channels are isolated. The
current output is powered by the module and drives up to 600 ohm.
Channel
I+
V+
RTN
0
1
2
3
1
4
5
6
2
7
8
9
3
10
11
12

--- page 3 of 3 ---
RHC-TS4-HU-001 Rev 1
Page 3
H-4 Field and panel devices
Ref
Device
Terminal
Function
H-4.1
Corvane 3150G and 3150D pressure transmitter,
two-wire, 12 to 42 VDC
+
Loop supply
-
Loop signal out
TEST
Meter test point, not wired
H-4.2
Aquaflux M200 mag meter, 120 VAC
L, N, PE
120 VAC supply
24
Current output, active, +
25
Current output, active, -
26, 27
Current output, passive. Not used with
active
H-4.3
Tremont VM-20 vibration monitor, 120 VAC
7
4-20 mA output, self-powered, +
8
4-20 mA output, self-powered, -
H-4.4
Wattline PA-3 power analyzer
AO1+
0-10 V output 1, +
AO1-
0-10 V output 1, -
H-4.5
CD-4 compressor drive, control board
31
AI1 + , 4-20 mA speed reference, 250 ohm
32
AI1 -
33
AO1 + , 0-10 V shaft speed
34
AO1 -
H-4.6
Pt100 Class A, connection head
1
White lead
2
White lead, four-wire sensors only
3
Red lead
4
Red lead
H-4.7
Stemco SP-7 electropneumatic positioner, 4-20 mA,
400 ohm
11
Signal +
12
Signal -
H-4.8
Rotova R24-MOD electric actuator, 24 VDC, 8 W
1
Common, for supply and signal
2
+24 VDC supply
3
0-10 V control signal
5
Position feedback, not used on Stand 4
H-4.9
Corvane LPI-1 loop-powered indicator, 4 V drop
+
Loop in
-
Loop out
Head terminals 1 and 2 are one end of the RTD element. Terminals 3 and 4 are the other end. Three-wire heads
have no terminal 2.
```

## RHC-TS4-IO-001\_IO\_List\_RevC.xlsx

[Open the file](inputs/RHC-TS4-IO-001_IO_List_RevC.xlsx) · Excel workbook, 15 KB

**Sheet: IO List**

| Red Hills Centrifugal, Inc.   I/O list, Test Stand 4, panel RIO-4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Document RHC-TS4-IO-001   Rev C   02/05/2026   Prepared by P. Bowman   Work order WO-26-0318 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slot | Ch | Tag | Service | Device | Signal | Range low | Range high | Units | Field cable | Via JB | Instrument power | PLC address | Hookup ref | Remarks | Last rev |
| 1 | 0 | ES-440 | E-stop relay healthy | Safety relay SR-4, in RIO-4 | 24 VDC, NO contact |   |   |   | Panel wire |   | 24V1+ | RIO4:1:I.Pt00.Data |   |   | A |
| 1 | 1 | HS-441 | Local / remote selector, closed in remote | Selector switch, RIO-4 door | 24 VDC, NO contact |   |   |   | Panel wire |   | 24V1+ | RIO4:1:I.Pt01.Data |   |   | A |
| 1 | 2 | PSHH-442 | High-high discharge pressure | Pressure switch | 24 VDC, NC contact |   |   |   | IC-442 | JB-43 | 24V1+ | RIO4:1:I.Pt02.Data |   |   | A |
| 1 | 3 | FSL-443 | Condenser water flow proven | Paddle flow switch | 24 VDC, NO contact |   |   |   | IC-443 | JB-43 | 24V1+ | RIO4:1:I.Pt03.Data |   |   | A |
| 1 | 4 | FSL-444 | Chilled water flow proven | Paddle flow switch | 24 VDC, NO contact |   |   |   | IC-444 | JB-43 | 24V1+ | RIO4:1:I.Pt04.Data |   |   | A |
| 1 | 5 | ZSO-445 | Suction isolation valve open | Valve limit switch | 24 VDC, NO contact |   |   |   | IC-445 | JB-43 | 24V1+ | RIO4:1:I.Pt05.Data |   |   | A |
| 1 | 6 | ZSC-445 | Suction isolation valve closed | Valve limit switch | 24 VDC, NO contact |   |   |   | IC-445 | JB-43 | 24V1+ | RIO4:1:I.Pt06.Data |   |   | A |
| 1 | 7 | ZSO-446 | Discharge isolation valve open | Valve limit switch | 24 VDC, NO contact |   |   |   | IC-446 | JB-43 | 24V1+ | RIO4:1:I.Pt07.Data |   |   | A |
| 1 | 8 | ZSC-446 | Discharge isolation valve closed | Valve limit switch | 24 VDC, NO contact |   |   |   | IC-446 | JB-43 | 24V1+ | RIO4:1:I.Pt08.Data |   |   | A |
| 1 | 9 | YS-447 | Compressor drive ready | CD-4 drive relay R1 | 24 VDC, NO contact |   |   |   | IC-447 |   | 24V1+ | RIO4:1:I.Pt09.Data |   |   | A |
| 1 | 10 | YS-448 | Compressor drive fault | CD-4 drive relay R2 | 24 VDC, NC contact |   |   |   | IC-448 |   | 24V1+ | RIO4:1:I.Pt10.Data |   |   | A |
| 1 | 11 | ASH-449 | Refrigerant leak monitor alarm | Leak monitor, console | 24 VDC, NC contact |   |   |   | IC-449 |   | 24V1+ | RIO4:1:I.Pt11.Data |   |   | A |
| 1 | 12 | ZS-450 | Test enclosure door closed | Inductive prox, PNP NO | 24 VDC, PNP |   |   |   | IC-450 |   | 24V1+ | RIO4:1:I.Pt12.Data |   |   | B |
| 1 | 13 | PSL-451 | Instrument air pressure low | Pressure switch | 24 VDC, NC contact |   |   |   | IC-451 | JB-43 | 24V1+ | RIO4:1:I.Pt13.Data |   |   | B |
| 1 | 14 | SPARE |   |   |   |   |   |   |   |   |   | RIO4:1:I.Pt14.Data |   |   | A |
| 1 | 15 | SPARE |   |   |   |   |   |   |   |   |   | RIO4:1:I.Pt15.Data |   |   | A |
| 2 | 0 | XY-445 | Suction isolation valve solenoid | Solenoid pilot valve | Relay, 24 VDC |   |   |   | IC-455 | JB-43 | 24V1+ | RIO4:2:O.Pt00.Data |   |   | A |
| 2 | 1 | XY-446 | Discharge isolation valve solenoid | Solenoid pilot valve | Relay, 24 VDC |   |   |   | IC-456 | JB-43 | 24V1+ | RIO4:2:O.Pt01.Data |   |   | A |
| 2 | 2 | YC-452 | Compressor drive run command | CD-4 drive DI1 | Relay, Dry contact |   |   |   | IC-452 |   | Drive | RIO4:2:O.Pt02.Data |   |   | A |
| 2 | 3 | YC-453 | Compressor drive fault reset | CD-4 drive DI2 | Relay, Dry contact |   |   |   | IC-453 |   | Drive | RIO4:2:O.Pt03.Data |   |   | A |
| 2 | 4 | YC-454 | Enclosure exhaust fan, interposing relay CR-454 | Relay CR-454, in RIO-4 | Relay, 24 VDC |   |   |   | Panel wire |   | 24V1+ | RIO4:2:O.Pt04.Data |   |   | A |
| 2 | 5 | XL-455 | Stand running beacon | Beacon, green | Relay, 24 VDC |   |   |   | IC-457 |   | 24V1+ | RIO4:2:O.Pt05.Data |   |   | A |
| 2 | 6 | XA-456 | Alarm horn | Horn | Relay, 24 VDC |   |   |   | IC-458 |   | 24V1+ | RIO4:2:O.Pt06.Data |   |   | A |
| 2 | 7 | SPARE |   |   |   |   |   |   |   |   |   | RIO4:2:O.Pt07.Data |   |   | A |
| 3 | 0 | PT-401 | Suction pressure | Corvane 3150G | 4-20 mA | 0 | 100 | psig | IC-401 | JB-41 | Loop, 24V2+ | RIO4:3:I.Ch00.Data | H-4.1 |   | A |
| 3 | 1 | PT-402 | Discharge pressure | Corvane 3150G | 4-20 mA | 0 | 300 | psig | IC-402 | JB-41 | Loop, 24V2+ | RIO4:3:I.Ch01.Data | H-4.1 | PI-402 in series, see row below | A |
|   |   | PI-402 | Discharge pressure indicator | Corvane LPI-1 loop indicator | 4-20 mA, loop powered | 0 | 300 | psig | Panel wire |   | Loop |   | H-4.9 | RIO-4 door. Wired in the PT-402 loop between TB3 and the module | B |
| 3 | 2 | PT-403 | Economizer pressure | Corvane 3150G | 4-20 mA | 0 | 200 | psig | IC-403 | JB-41 | Loop, 24V2+ | RIO4:3:I.Ch02.Data | H-4.1 |   | A |
| 3 | 3 | PDT-404 | Suction flow nozzle DP | Corvane 3150D | 4-20 mA | 0 | 250 | inH2O | IC-404 | JB-41 | Loop, 24V2+ | RIO4:3:I.Ch03.Data | H-4.1 |   | A |
| 3 | 4 | PT-408 | Motor cooling line pressure | Corvane 3150G | 4-20 mA | 0 | 200 | psig | IC-408 | JB-41 | Loop, 24V2+ | RIO4:3:I.Ch04.Data | H-4.1 |   | A |
| 3 | 5 | SPARE |   |   |   |   |   |   |   |   |   | RIO4:3:I.Ch05.Data |   |   | A |
| 3 | 6 | VT-411 | Housing vibration, overall | Tremont VM-20 monitor | 4-20 mA | 0 | 1 | in/s | IC-411 |   | 120 VAC, LP-4 ckt 11 | RIO4:3:I.Ch06.Data | H-4.3 | Monitor sits in the stand console, output is self-powered | C |
| 3 | 7 | SPARE |   |   |   |   |   |   |   |   |   | RIO4:3:I.Ch07.Data |   |   | A |
| 4 | 0 | FT-405 | Condenser water flow | Aquaflux M200 mag meter | 4-20 mA | 0 | 1500 | gpm | IC-405 |   | 120 VAC, LP-4 ckt 7 | RIO4:4:I.Ch00.Data | H-4.2 | Use the active output | A |
| 4 | 1 | FT-406 | Chilled water flow | Aquaflux M200 mag meter | 4-20 mA | 0 | 1200 | gpm | IC-406 |   | 120 VAC, LP-4 ckt 9 | RIO4:4:I.Ch01.Data | H-4.2 | Use the active output | A |
| 4 | 2 | PDT-407 | Chilled water DP, evaporator | Corvane 3150D | 4-20 mA | 0 | 25 | psid | IC-407 | JB-42 | Loop, 24V2+ | RIO4:4:I.Ch02.Data | H-4.1 |   | A |
| 4 | 3 | PDT-409 | Condenser water DP | Corvane 3150D | 4-20 mA | 0 | 25 | psid | IC-409 | JB-42 | Loop, 24V2+ | RIO4:4:I.Ch03.Data | H-4.1 |   | B |
| 4 | 4 | PT-413 | Tower water supply pressure | Corvane 3150G | 4-20 mA | 0 | 100 | psig | IC-413 | JB-42 | Loop, 24V2+ | RIO4:4:I.Ch04.Data | H-4.1 | Moved over from TS-2 | C |
| 4 | 5 | JT-410 | Compressor input power | Wattline PA-3 analyzer | 0-10 V | 0 | 500 | kW | IC-410 |   | 120 VAC, UPS-4 | RIO4:4:I.Ch05.Data | H-4.4 | Analog output 1 | A |
| 4 | 6 | ST-412 | Compressor shaft speed | CD-4 compressor drive | 0-10 V | 0 | 40000 | rpm | IC-412 |   | Drive | RIO4:4:I.Ch06.Data | H-4.5 | Drive AO1 | B |
| 4 | 7 | SPARE |   |   |   |   |   |   |   |   |   | RIO4:4:I.Ch07.Data |   |   | A |
| 5 | 0 | TE-421 | Suction gas temperature | Pt100 Class A | Pt100, 4-wire | 0 | 150 | degF | IC-421 | JB-41 |   | RIO4:5:I.Ch00.Data | H-4.6 |   | A |
| 5 | 1 | TE-422 | Discharge gas temperature | Pt100 Class A | Pt100, 4-wire | 0 | 300 | degF | IC-422 | JB-41 |   | RIO4:5:I.Ch01.Data | H-4.6 |   | A |
| 5 | 2 | TE-423 | Economizer gas temperature | Pt100 Class A | Pt100, 3-wire | 0 | 200 | degF | IC-423 | JB-41 |   | RIO4:5:I.Ch02.Data | H-4.6 | Quad in the home run, 3 conductors used | A |
| 5 | 3 | TE-424 | Motor cooling return temperature | Pt100 Class A | Pt100, 3-wire | 0 | 200 | degF | IC-424 | JB-41 |   | RIO4:5:I.Ch03.Data | H-4.6 | Quad in the home run, 3 conductors used | A |
| 5 | 4 | TE-425 | Condenser water entering temperature | Pt100 Class A | Pt100, 3-wire | 32 | 150 | degF | IC-425 | JB-42 |   | RIO4:5:I.Ch04.Data | H-4.6 |   | A |
| 5 | 5 | TE-426 | Condenser water leaving temperature | Pt100 Class A | Pt100, 3-wire | 32 | 150 | degF | IC-426 | JB-42 |   | RIO4:5:I.Ch05.Data | H-4.6 |   | A |
| 5 | 6 | TE-427 | Chilled water entering temperature | Pt100 Class A | Pt100, 3-wire | 32 | 100 | degF | IC-427 | JB-42 |   | RIO4:5:I.Ch06.Data | H-4.6 |   | A |
| 5 | 7 | TE-428 | Chilled water leaving temperature | Pt100 Class A | Pt100, 3-wire | 32 | 100 | degF | IC-428 | JB-42 |   | RIO4:5:I.Ch07.Data | H-4.6 |   | A |
| 6 | 0 | FV-431 | Condenser water flow control valve | Stemco SP-7 positioner | 4-20 mA | 0 | 100 | % open | IC-431 | JB-42 | Loop, module | RIO4:6:O.Ch00.Data | H-4.7 |   | A |
| 6 | 1 | FV-432 | Chilled water flow control valve | Stemco SP-7 positioner | 4-20 mA | 0 | 100 | % open | IC-432 | JB-42 | Loop, module | RIO4:6:O.Ch01.Data | H-4.7 |   | A |
| 6 | 2 | TV-433 | Hot gas bypass valve | Rotova R24-MOD actuator | 0-10 V | 0 | 100 | % open | IC-433 |   | 24 VDC from TB6, fused | RIO4:6:O.Ch02.Data | H-4.8 | Actuator power and signal in one cable | B |
| 6 | 3 | SC-434 | Compressor drive speed reference | CD-4 compressor drive | 4-20 mA | 0 | 40000 | rpm | IC-434 |   | Loop, module | RIO4:6:O.Ch03.Data | H-4.5 | Drive AI1 | A |

**Sheet: Cables**

| Cable schedule, slots 3 to 6 and home runs |   |   |   |   |   |
|---|---|---|---|---|---|
| Cable | Type | Conductors | From | To | Remarks |
| HR-41A | 8 pair #18, each pair shielded | Pairs numbered. WH / BK | JB-41 | RIO-4 | 3 spare pairs (5, 7, 8) coiled in RIO-4, not landed |
| HR-41B | 4 quad #18, each quad shielded | Quads numbered. WH / GN / RD / BK | JB-41 | RIO-4 |   |
| HR-42A | 8 pair #18, each pair shielded | Pairs numbered. WH / BK | JB-42 | RIO-4 | 3 spare pairs (6, 7, 8) coiled in RIO-4, not landed |
| HR-42B | 4 triad #18, each triad shielded | Triads numbered. WH / RD / BK | JB-42 | RIO-4 |   |
| HR-43 | 12 pair #18 | Pairs numbered. WH / BK | JB-43 | RIO-4 | Discrete, see E-402 and E-403 |
| IC-401 | 1 pair #18, shielded | WH = +, BK = - | PT-401 | JB-41 |   |
| IC-402 | 1 pair #18, shielded | WH = +, BK = - | PT-402 | JB-41 |   |
| IC-403 | 1 pair #18, shielded | WH = +, BK = - | PT-403 | JB-41 |   |
| IC-404 | 1 pair #18, shielded | WH = +, BK = - | PDT-404 | JB-41 |   |
| IC-408 | 1 pair #18, shielded | WH = +, BK = - | PT-408 | JB-41 |   |
| IC-411 | 1 pair #18, shielded | WH = +, BK = - | VM-20 monitor, stand console | RIO-4 |   |
| IC-405 | 1 pair #18, shielded | WH = +, BK = - | FT-405 | RIO-4 |   |
| IC-406 | 1 pair #18, shielded | WH = +, BK = - | FT-406 | RIO-4 |   |
| IC-407 | 1 pair #18, shielded | WH = +, BK = - | PDT-407 | JB-42 |   |
| IC-409 | 1 pair #18, shielded | WH = +, BK = - | PDT-409 | JB-42 |   |
| IC-413 | 1 pair #18, shielded | WH = +, BK = - | PT-413 | JB-42 |   |
| IC-410 | 1 pair #18, shielded | WH = +, BK = - | PA-3 analyzer, stand console | RIO-4 |   |
| IC-412 | 1 pair #18, shielded | WH = +, BK = - | CD-4 compressor drive | RIO-4 |   |
| IC-421 | 4 cond #20, shielded, sensor lead | WH, WH, RD, RD | TE-421 | JB-41 |   |
| IC-422 | 4 cond #20, shielded, sensor lead | WH, WH, RD, RD | TE-422 | JB-41 |   |
| IC-423 | 3 cond #20, shielded, sensor lead | WH, RD, RD | TE-423 | JB-41 |   |
| IC-424 | 3 cond #20, shielded, sensor lead | WH, RD, RD | TE-424 | JB-41 |   |
| IC-425 | 3 cond #20, shielded, sensor lead | WH, RD, RD | TE-425 | JB-42 |   |
| IC-426 | 3 cond #20, shielded, sensor lead | WH, RD, RD | TE-426 | JB-42 |   |
| IC-427 | 3 cond #20, shielded, sensor lead | WH, RD, RD | TE-427 | JB-42 |   |
| IC-428 | 3 cond #20, shielded, sensor lead | WH, RD, RD | TE-428 | JB-42 |   |
| IC-431 | 1 pair #18, shielded | WH = +, BK = - | FV-431 | JB-42 |   |
| IC-432 | 1 pair #18, shielded | WH = +, BK = - | FV-432 | JB-42 |   |
| IC-433 | 3 cond #16, shielded | RD = 24 V, WH = signal, BK = common | TV-433 | RIO-4 |   |
| IC-434 | 1 pair #18, shielded | WH = +, BK = - | CD-4 compressor drive | RIO-4 |   |

**Sheet: Rack**

| RIO-4 rack |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Slot | Module | Function | Points | Used | Spare | Terminal strip | Drawing | Status |
| 0 | N5-EIP | EtherNet/IP adapter |   |   |   |   | RHC-TS4-E-401 | Rev 0 |
| 1 | N5-DI16 | Discrete input, 24 VDC sinking | 16 | 14 | 2 | TB1 | RHC-TS4-E-402 | Rev 0 |
| 2 | N5-RO8 | Relay output, isolated | 8 | 7 | 1 | TB2 | RHC-TS4-E-403 | Rev 0 |
| 3 | N5-AI8 | Analog input, isolated | 8 | 6 | 2 | TB3 | RHC-TS4-E-404 | To draw |
| 4 | N5-AI8 | Analog input, isolated | 8 | 7 | 1 | TB4 | RHC-TS4-E-405 | To draw |
| 5 | N5-RTD8 | RTD input | 8 | 8 | 0 | TB5 | RHC-TS4-E-406 | To draw |
| 6 | N5-AO4 | Analog output, isolated | 4 | 4 | 0 | TB6 | RHC-TS4-E-407 | To draw |

**Sheet: Revisions**

| Revision history |   |   |   |
|---|---|---|---|
| Rev | Date | By | Change |
| A | 12/11/2025 | PB | First issue |
| B | 01/19/2026 | PB | Added ZS-450, PSL-451, PDT-409, ST-412 and PI-402. TV-433 changed from pneumatic to 0-10 V electric actuator |
| C | 02/05/2026 | PB | Added PT-413 (from TS-2) on slot 4 ch 4. VT-411 moved from ch 5 to ch 6. Slots 1 and 2 not affected |

## RHC\_B-size\_IO\_template.dxf

[Open the file](inputs/RHC_B-size_IO_template.dxf) · CAD drawing (DXF), 67 KB

```
Drawing with 54 objects on the layers 0, Defpoints, BORDER, TITLE, DEVICE, TERM, MODULE, WIRE, BUS, SHIELD, ENCL, WIRENO, TEXT, NOTES
Text in the drawing:
SYMBOL LIBRARY (OUTSIDE PLOT AREA)
TERM
Terminal, strip or junction box
MODTERM
Module terminal
DEVTERM
Terminal on a device
FUSE
Fused terminal
DOT
Connection
INSTR
Instrument, field mounted
INSTR-PNL
Instrument, panel face
RTD
RTD element
CONTACT-NO
Contact, normally open
CONTACT-NC
Contact, normally closed
SHIELD2
Shield around a pair
SHIELD3
Shield around a triad
SHIELD4
Shield around a quad
GND-IG
Instrument ground bar
GND-PE
Protective earth
XREF-IN
Supply from another sheet
XREF-OUT
Supply to another sheet
```

## TR-41\_TR-42\_JB\_Termination\_Record.pdf

[Open the file](inputs/TR-41_TR-42_JB_Termination_Record.pdf) · PDF, 9 KB

```
--- page 1 of 4 ---
TR-41 / TR-42   WO-26-0318
Page 1
Junction box termination record TR-41
Box: JB-41. Suction and discharge side, skid column C2.
Home runs: HR-41A, HR-41B. Work order WO-26-0318.
Landed and checked by: J. Bell, 02/06/2026. Every conductor rung out end to end and pull tested. RIO-4 ends are
coiled at the panel location, ready to land.
Strip A, HR-41A
Term
Tag
Field cable
Field side
Home run
Colour
Note
A1
PT-401
IC-401
+ (WH)
Pr 1
WH
A2
- (BK)
Pr 1
BK
A3
Shield
Pr 1
Drain
A4
PT-403
IC-403
+ (WH)
Pr 2
WH
A5
- (BK)
Pr 2
BK
A6
Shield
Pr 2
Drain
A7
PT-402
IC-402
+ (WH)
Pr 3
WH
A8
- (BK)
Pr 3
BK
A9
Shield
Pr 3
Drain
A10
PDT-404
IC-404
+ (WH)
Pr 4
WH
A11
- (BK)
Pr 4
BK
A12
Shield
Pr 4
Drain
A13-A15
Spare
Pr 5
WH, BK, drain
Stays coiled at RIO-4
A16
PT-408
IC-408
+ (WH)
Pr 6
WH
A17
- (BK)
Pr 6
BK
A18
Shield
Pr 6
Drain
A19-A21
Spare
Pr 7
WH, BK, drain
Stays coiled at RIO-4
A22-A24
Spare
Pr 8
WH, BK, drain
Stays coiled at RIO-4

--- page 2 of 4 ---
TR-41 / TR-42   WO-26-0318
Page 2
Strip R, HR-41B
Term
Tag
Field cable
Field side
Home run
Colour
Note
R1
TE-421
IC-421
1 (WH)
Qd 1
WH
R2
2 (WH)
Qd 1
GN
R3
3 (RD)
Qd 1
RD
R4
4 (RD)
Qd 1
BK
R5
Shield
Qd 1
Drain
R6
TE-422
IC-422
1 (WH)
Qd 2
WH
R7
2 (WH)
Qd 2
GN
R8
3 (RD)
Qd 2
RD
R9
4 (RD)
Qd 2
BK
R10
Shield
Qd 2
Drain
R11
TE-424
IC-424
1 (WH)
Qd 3
WH
R12
None
Qd 3
None
GN taped back
R13
3 (RD)
Qd 3
RD
R14
4 (RD)
Qd 3
BK
R15
Shield
Qd 3
Drain
R16
TE-423
IC-423
1 (WH)
Qd 4
WH
R17
None
Qd 4
None
GN taped back
R18
3 (RD)
Qd 4
RD
R19
4 (RD)
Qd 4
BK
R20
Shield
Qd 4
Drain
TE-423 and TE-424 landed out of tag order because of lead length. Left that way.

--- page 3 of 4 ---
TR-41 / TR-42   WO-26-0318
Page 3
Junction box termination record TR-42
Box: JB-42. Water side, pipe rack east end.
Home runs: HR-42A, HR-42B. Work order WO-26-0318.
Landed and checked by: J. Bell, 02/06/2026. Every conductor rung out end to end and pull tested. RIO-4 ends are
coiled at the panel location, ready to land.
Strip A, HR-42A
Term
Tag
Field cable
Field side
Home run
Colour
Note
A1
PDT-409
IC-409
+ (WH)
Pr 1
WH
A2
- (BK)
Pr 1
BK
A3
Shield
Pr 1
Drain
A4
PDT-407
IC-407
+ (WH)
Pr 2
WH
A5
- (BK)
Pr 2
BK
A6
Shield
Pr 2
Drain
A7
PT-413
IC-413
+ (WH)
Pr 3
WH
A8
- (BK)
Pr 3
BK
A9
Shield
Pr 3
Drain
A10
FV-431
IC-431
11 (WH)
Pr 4
WH
A11
12 (BK)
Pr 4
BK
A12
Shield
Pr 4
Drain
A13
FV-432
IC-432
11 (WH)
Pr 5
WH
A14
12 (BK)
Pr 5
BK
A15
Shield
Pr 5
Drain
A16-A18
Spare
Pr 6
WH, BK, drain
Stays coiled at RIO-4
A19-A21
Spare
Pr 7
WH, BK, drain
Stays coiled at RIO-4
A22-A24
Spare
Pr 8
WH, BK, drain
Stays coiled at RIO-4

--- page 4 of 4 ---
TR-41 / TR-42   WO-26-0318
Page 4
Strip R, HR-42B
Term
Tag
Field cable
Field side
Home run
Colour
Note
R1
TE-425
IC-425
1 (WH)
Tr 1
WH
R2
3 (RD)
Tr 1
RD
R3
4 (RD)
Tr 1
BK
R4
Shield
Tr 1
Drain
R5
TE-426
IC-426
1 (WH)
Tr 2
WH
R6
3 (RD)
Tr 2
RD
R7
4 (RD)
Tr 2
BK
R8
Shield
Tr 2
Drain
R9
TE-428
IC-428
1 (WH)
Tr 3
WH
R10
3 (RD)
Tr 3
RD
R11
4 (RD)
Tr 3
BK
R12
Shield
Tr 3
Drain
R13
TE-427
IC-427
1 (WH)
Tr 4
WH
R14
3 (RD)
Tr 4
RD
R15
4 (RD)
Tr 4
BK
R16
Shield
Tr 4
Drain
```
