# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_M4-IN-014C\_extract.pdf

[Open the file](inputs/Corvane_M4-IN-014C_extract.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Corvane Automation   M4-IN-014C
Extract page 1
M4 Series Controllers and I/O
Installation Data
Publication M4-IN-014C, May 2024. Extract: M4-30, M4-IF4OF2, M4-IQ16, M4-IA8, M4-OW8.
1 Mounting
Modules lock together on 35 mm rail, controller at the left, M4-END at the right. Slots are numbered from the controller,
which is slot 0. Up to 12 modules.
Module
Width
Max. heat
M4-30 controller
4.0 in.
9 W
All I/O modules
1.6 in.
4 W
M4-END
0.4 in.
-
Leave 2 in. clear above and below. Analog modules must not sit directly beside an M4-IA8 or M4-OW8. The controller or an
M4-IQ16 may sit on either side of an analog module.
2 Addresses
Type
Form
Example
Discrete input
%I slot . point
%I2.0
Discrete output
%Q slot . point
%Q5.3
Analog input
%IW slot . channel
%IW1.0
Analog output
%QW slot . channel
%QW1.0
A discrete module can also be read or written as one 16-bit word, %I slot or %Q slot, point 0 in bit 0. Unused bits of an
8-point module read 0.
3 M4-30 controller power
Item
Value
Supply
24 VDC, 20.4 to 28.8 V
Current, with any mix of modules in this extract
1.1 A max.
Terminals
L+, M (0 V), PE
M to PE
Not connected internally

--- page 2 of 3 ---
Corvane Automation   M4-IN-014C
Extract page 2
M4-IQ16 16-point 24 VDC input
M4-IQ16
IN 0
field
...
IN 7
field
COM 0
DC- or DC+
IN 8
field
...
IN 15
field
COM 1
DC- or DC+
Group 0
IN 0 to IN 7
Group 1
IN 8 to IN 15
Specification
Value
Groups
2 groups of 8, isolated from each other and from the bus
Input type
COM to DC-: sinking input. COM to DC+: sourcing input. All 8 points of a group work
the same way.
ON-state voltage
10 to 30 VDC
ON-state current
2.0 mA min., 6 mA typical at 24 VDC
OFF-state voltage / current
5 VDC max. / 1.5 mA max.
Filter
0.5, 2, 8, 16 ms, set per group. Default 8 ms.
Input limit
30 VDC. AC or higher voltage destroys the group.
Terminal wire
22 to 14 AWG
M4-IA8 8-point 120 VAC input
M4-IA8
IN 0
field
...
IN 7
field
COM
L2 / N
COM
L2 / N
One group
IN 0 to IN 7, both COM
terminals joined inside
Specification
Value
Groups
1 group of 8
ON-state voltage
79 to 132 VAC, 47 to 63 Hz
ON-state current
5 mA min. at 79 VAC, 8 mA typical at 120 VAC
OFF-state voltage
20 VAC max.
OFF-state current
1.3 mA max.
Nominal impedance
15 kohm at 60 Hz
Filter
ON 20 ms, OFF 20 ms, fixed

--- page 3 of 3 ---
Corvane Automation   M4-IN-014C
Extract page 3
M4-OW8 8-point relay output
M4-OW8
V 0
supply
OUT 0
load
...
OUT 3
load
V 1
supply
OUT 4
load
...
OUT 7
load
Group 0
OUT 0 to OUT 3
Group 1
OUT 4 to OUT 7
Specification
Value
Groups
2 groups of 4, isolated from each other and from the bus, 250 VAC
Contact
Normally open, one side of each group joined at V
Voltage
5 to 250 VAC, 5 to 125 VDC
Continuous current
2.5 A per point, 8 A per group
Pilot duty, 120 VAC
3600 VA make, 360 VA break
Contact life, electrical
100,000 operations at rated pilot duty
300,000 operations at 0.5 A or less
Contact life, mechanical
10 million operations
Output suppression
None
State on fault or controller stop
Open
M4-IF4OF2 4-channel input, 2-channel output analog
M4-IF4OF2
IN 0 +
signal
IN 0 -
return
IN 1 to 3 +/-
OUT 0
load +
OUT 1
load +
ANL COM
load -
Differential inputs
Single-ended outputs
Specification
Value
Ranges
0 to 20 mA, 4 to 20 mA, 0 to 10 V, set per channel in the programming software
Input impedance, current
250 ohm
Output load, current
0 to 500 ohm
Loop power
None. Supply 2-wire transmitters from an outside 24 VDC source.
Data, current ranges, in and out
0 mA = 0, 20 mA = 32000, linear. 4 mA = 6400.
Data limit
0 to 32767
```

## ES-04\_control\_schematics\_Rev3.docx

[Open the file](inputs/ES-04_control_schematics_Rev3.docx) · Word document, 38 KB

#### ES-04 Control schematics

##### 1 Sheets

1.1 11 x 17 landscape, same border and title block on every sheet of a set. One DXF per set, sheets side by side in model space, left to right in sheet order. One PDF plot of the whole set, black on white, full size.

1.2 Line numbers are the sheet number times 100 plus the line: 305 is sheet 3 line 5, 1105 is sheet 11 line 5. Number every line down the left edge.

1.3 Text no smaller than 0.065 in. on the plotted sheet. No text on top of wires, symbols or other text.

##### 2 Layers and symbols

2.1 Use the layers in the existing file. Wiring inside the panel is solid, on WIRE. Field wiring is dashed, on FIELD. Revision clouds and triangles go on REV.

2.2 Use the symbols in the legend on sheet 1. Add any new symbol to the legend.

##### 3 PLC sheets

3.1 Show every point on every module, with module terminal, address, field device, terminal strip number and wire number. Mark unused points SPARE. A point held for known future equipment says what it is held for.

3.2 Show the common or supply connection of every group on the module, with its source.

##### 4 Wire numbers

4.1 One number is one electrical potential. Every conductor at that potential carries it and nothing else does.

4.2 New numbers come from the line where the wire starts, with a letter for a second wire on the same line.

4.3 Field conductors keep the number on their sleeve as long as they stay on the same voltage. A field conductor that changes between 120 VAC and 24 VDC is re-sleeved with a new number.

4.4 A retired number is not used again anywhere in the set.

##### 5 Conductor color

5.1 Conductors inside panels are colored to NFPA 79, current edition. The wire list gives the color of every panel conductor that is new or changed.

5.2 Field cable is the color it came.

##### 6 Cross-references

6.1 A wire that leaves a sheet gives the line it goes to, and the other end gives the line it came from.

6.2 A relay coil lists the line of each contact used. Each contact gives the line of its coil.

6.3 References are to the revision they are printed on.

##### 7 Revisions

7.1 Add a row to the revision block on every sheet. Cloud or flag what changed on sheets that carry over. A sheet drawn new needs only the revision row.

7.2 The index on sheet 1 matches the set.

Approved A. Papadakis 02/14/2023

## FW\_PCP-1\_cutover.eml

[Open the file](inputs/FW_PCP-1_cutover.eml) · email, 2 KB

```
From: Anita Papadakis <apapadakis@antelopeflatrock.com>
To: Electrical Shop <electrical@antelopeflatrock.com>
Cc: Emeka Cooper <ecooper@antelopeflatrock.com>, Tyler Parker <tparker@antelopeflatrock.com>
Date: Thu, 08 Jan 2026 07:41:00 -0800
Subject: FW: PCP-1 cutover, what we have and what we need

For the WO-26-0117 file. Three things settled this week.

Anita

-----Original Message-----
From: Emeka Cooper
Sent: Wednesday, January 7, 2026 4:26 PM
To: Anita Papadakis
Subject: RE: PCP-1 cutover, what we have and what we need

The Corvane converter takes the 5/03 file and handles instructions, timers, math and
the status file. It does straight address substitution from a table, old address to
new address, one bit or one channel at a time. That table is the first thing I need.

It will not catch a rung where the I/O change means more than a new address. I need
those called out by rung number, with what the rung should say. Use the numbering in
the listing I uploaded Monday. I am not going to go looking for them.

Emeka

-----Original Message-----
From: Ronald Wright
Sent: Wednesday, January 7, 2026 1:10 PM
To: Anita Papadakis
Subject: RE: PCP-1 cutover, what we have and what we need

C-6 is in the budget for next winter. Radial stacker, same as C-4: size 3 starter in
MCC-2 bucket 9A with an aux contact, pull cord on the walkway, and the same speed
sensor we have on C-4 and C-5. It starts and stops with the plant like the others.

I do not want to open that panel again to find it a place. Hold the points and the
terminals now.

Ron

-----Original Message-----
From: Dwight Perkins
Sent: Wednesday, January 7, 2026 11:52 AM
To: Anita Papadakis
Subject: RE: PCP-1 cutover, what we have and what we need

Kit is in the cage, all seven modules, checked against the packing slip. Distributor is
quoting five to six weeks on anything else from Corvane and the local house is out of
most control parts until February. Work from the kit and what is on the shelf. I
counted the shelf today, list attached to the WO.

Dwight
```

## P2-E-100\_RevD.dxf

[Open the file](inputs/P2-E-100_RevD.dxf) · CAD drawing (DXF), 473 KB

```
Drawing with 2,416 objects on the layers 0, Defpoints, BORDER, TITLE, BUS, WIRE, FIELD, SYMBOL, TERMINAL, PLC, WIRENO, XREF, TEXT, NOTE, REV, TABLE
Text in the drawing:
ANTELOPE FLAT ROCK PRODUCTS, INC.
PLANT 2 - MEDFORD, OREGON
PCP-1 CRUSHING & SCREENING CONTROL PANEL
INDEX, LEGEND & NOTES
DRAWN  R. WRIGHT
DATE  03/18/2019
CHKD  D. PERKINS
SCALE  NONE
DWG NO.
P2-E-100
SHEET
1 OF 9
REV
D
REV
DATE
BY
DESCRIPTION
A
11/02/1999
RW
AS BUILT
B
05/14/2006
RW
SOFT STARTER SST-1 REPLACES ATL STARTER ON CR-1
C
08/09/2012
RW
ADDED IV8 CARD, ZS-4, LS-2, BELT SCALE
D
03/18/2019
RW
VFD-1 REPLACED, MISC. CORRECTIONS
DRAWING INDEX
1
INDEX, LEGEND & NOTES
2
CONTROL POWER, E-STOP & 24 VDC
3
PLC SLOT 1 - 1746-IA16 INPUTS I:1
4
PLC SLOT 2 - 1746-IA16 INPUTS I:2
5
PLC SLOT 3 - 1746-IV8 INPUTS I:3, RACK LAYOUT
6
PLC SLOT 4 - 1746-OA16 OUTPUTS O:4
7
PLC SLOTS 5 & 6 - ANALOG
8
INTERPOSING RELAYS, DESK LAMP, JB-3
9
TERMINAL PLAN TB1, TB2, TB3
GENERAL NOTES
1.  LINE NUMBERS ARE SHEET NUMBER x 100 + LINE. WIRE NUMBERS FOLLOW THE LINE WHERE THE WIRE STARTS.
2.  DASHED LINES ARE FIELD WIRING. CIRCLES ARE PCP-1 TERMINALS. TB1-5 IS STRIP TB1 TERMINAL 5.
3.  N IS THE GROUNDED SIDE OF CPT-1, 120 VAC.  0V IS THE GROUNDED SIDE OF PSU-1, 24 VDC.
4.  ALL SWITCHES SHOWN DE-ENERGIZED, BELTS STOPPED, OIL COLD, TANK AND BIN EMPTY, CORDS SET.
5.  FIELD CABLE IS 14 AWG THHN/TC, 600 V. ANALOG IS 18 AWG SHIELDED PAIR, 600 V.
6.  SHIELDS GROUNDED AT PCP-1 ONLY. TAPE BACK AT THE INSTRUMENT.
7.  A LINE NUMBER BESIDE A SHORT TAP IS THE LINE WHERE THE SAME WIRE CONTINUES.
MACHINE LIST
FDR-1  TUNNEL FEEDER, VFD-1, 15 HP
C-1  RECLAIM CONVEYOR TO SCREEN, 75 HP
SCR-1  8 x 20 TRIPLE-DECK SCREEN, 40 HP
C-2  SCREEN OVERSIZE TO CONE, 25 HP
CR-1  CONE CRUSHER, SST-1, 300 HP
C-3  CONE DISCHARGE RETURN TO C-1, 25 HP
C-4  3/4 IN. STACKER, 30 HP
C-5  FINES STACKER, 30 HP
LP-1  CONE LUBE PUMP, 5 HP
LEGEND
CONTACT, OPEN
CONTACT, CLOSED
PUSHBUTTON, OPEN
PUSHBUTTON, CLOSED
EMERGENCY STOP
PULL-CORD SWITCH
SELECTOR
2-WIRE SPEED SWITCH
FLOW SWITCH
TEMPERATURE SWITCH
PRESSURE SWITCH
LEVEL SWITCH
COIL
PILOT LIGHT
FUSE
OVERLOAD CONTACT
SOLENOID
HORN
ANTELOPE FLAT ROCK PRODUCTS, INC.
PLANT 2 - MEDFORD, OREGON
PCP-1 CRUSHING & SCREENING CONTROL PANEL
CONTROL POWER, E-STOP & 24 VDC
DRAWN  R. WRIGHT
DATE  03/18/2019
CHKD  D. PERKINS
SCALE  NONE
DWG NO.
P2-E-100
SHEET
2 OF 9
REV
D
REV
DATE
BY
DESCRIPTION
A
11/02/1999
RW
AS BUILT
B
05/14/2006
RW
SOFT STARTER SST-1 REPLACES ATL STARTER ON CR-1
C
08/09/2012
RW
ADDED IV8 CARD, ZS-4, LS-2, BELT SCALE
D
03/18/2019
RW
VFD-1 REPLACED, MISC. CORRECTIONS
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
L1
FU1  6A
L2
FU2  6A
DS-1
480 V FROM MCC-2 BKT 2C
CPT-1
480:120
2 KVA
FU3  20A
X1
X2
203
N
203
N
FU4  3A
204
1746-P2 RACK POWER SUPPLY
FU5  7A
205
TO 611   OA16 VAC 2, OUTPUTS 8-15
FU6  3A
206
TO 302, 402   INPUT FEEDS, 120 VAC
FU7  3A
207
PSU-1
120 VAC / 24 VDC  5 A
FU8  2A
208
+
+24 V TO 502, 702
209
-
0 V TO 502, 702
FU9 3A
211
TB2-15
ES-1
DESK
TB2-16
211A
ES-2
SCREEN TOWER
TB2-17
211B
PC-1
C-1
TB2-18
211C
PC-2
C-2
TB2-19
211D
PC-3
C-3
TB2-20
211E
PC-4
C-4
TB2-21
211F
PC-5
C-5
TB2-22
211G
211G
ESR  SAFETY RELAY
COIL A1-A2, 120 VAC
S33-S34 MANUAL RESET
A2
A1
PB-4 ESR RESET (DOOR)
S33 / S34 DRY LOOP
FU10 10A
215A
ESR 13-14
215
TO 602   OA16 VAC 1, OUTPUTS 0-7
ESR 23-24
SPARE
ESR 33-34
307
ESR 41-42
SPARE
ANTELOPE FLAT ROCK PRODUCTS, INC.
PLANT 2 - MEDFORD, OREGON
PCP-1 CRUSHING & SCREENING CONTROL PANEL
PLC SLOT 1  1746-IA16  I:1
DRAWN  R. WRIGHT
DATE  03/18/2019
CHKD  D. PERKINS
SCALE  NONE
DWG NO.
P2-E-100
SHEET
3 OF 9
REV
D
REV
DATE
BY
DESCRIPTION
A
11/02/1999
RW
AS BUILT
B
05/14/2006
RW
SOFT STARTER SST-1 REPLACES ATL STARTER ON CR-1
C
08/09/2012
RW
ADDED IV8 CARD, ZS-4, LS-2, BELT SCALE
D
03/18/2019
RW
VFD-1 REPLACED, MISC. CORRECTIONS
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
206
FROM 206   120 VAC, FU6
1746-IA16  SLOT 1
AC COM
N
N
IN 0
I:1/0
PB-1
PB-1  SEQUENCE START
TB1-2
303
IN 1
I:1/1
PB-2
PB-2  SEQUENCE STOP
TB1-3
304
IN 2
I:1/2
PB-3
PB-3  FAULT RESET
TB1-4
305
IN 3
I:1/3
SEL-1
SEL-1  AUTO / CLEAN-OUT (CLOSED IN AUTO)
TB1-5
306
IN 4
I:1/4
ESR
ESR  E-STOP RELAY HEALTHY
307
IN 5
I:1/5
M1
M1  C-1 STARTER AUX
TB1-7
308
IN 6
I:1/6
M2
M2  C-2 STARTER AUX
TB1-8
309
IN 7
I:1/7
M3
M3  C-3 STARTER AUX
TB1-9
310
IN 8
I:1/8
M4
M4  C-4 STARTER AUX
TB1-10
311
IN 9
I:1/9
M5
M5  C-5 STARTER AUX
TB1-11
312
IN 10
I:1/10
M6
M6  SCR-1 STARTER AUX
TB1-12
313
IN 11
I:1/11
M7
M7  LP-1 STARTER AUX
TB1-14
314
IN 12
I:1/12
ZS-1
ZS-1  C-1 SPEED SWITCH
TB1-16
315
IN 13
I:1/13
ZS-2
ZS-2  C-2 SPEED SWITCH
TB1-18
316
IN 14
I:1/14
ZS-3
ZS-3  C-3 SPEED SWITCH
TB1-20
317
IN 15
I:1/15
SPARE
TB1-1
W-1
DESK OD-1
TB1-6
W-2
MCC-2
TB1-13
W-11
LP-1 LOCAL STARTER
TB1-15
W-5
C-1 TAIL
TB1-17
W-6
C-2 TAIL
TB1-19
W-7
C-3 TAIL
COIL 213
814
ANTELOPE FLAT ROCK PRODUCTS, INC.
PLANT 2 - MEDFORD, OREGON
PCP-1 CRUSHING & SCREENING CONTROL PANEL
PLC SLOT 2  1746-IA16  I:2
DRAWN  R. WRIGHT
DATE  03/18/2019
CHKD  D. PERKINS
SCALE  NONE
DWG NO.
P2-E-100
SHEET
4 OF 9
REV
D
REV
DATE
BY
DESCRIPTION
A
11/02/1999
RW
AS BUILT
B
05/14/2006
RW
SOFT STARTER SST-1 REPLACES ATL STARTER ON CR-1
C
08/09/2012
RW
ADDED IV8 CARD, ZS-4, LS-2, BELT SCALE
D
03/18/2019
RW
VFD-1 REPLACED, MISC. CORRECTIONS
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
206
FROM 206   120 VAC, FU6
1746-IA16  SLOT 2
AC COM
N
N
IN 0
I:2/0
SST-1
SST-1  CR-1 UP TO SPEED
TB1-22
403
IN 1
I:2/1
SST-1
SST-1  CR-1 SOFT STARTER FAULT (OPENS)
TB1-23
404
IN 2
I:2/2
VFD-1
VFD-1  FDR-1 DRIVE HEALTHY
TB1-25
405
IN 3
I:2/3
PC-1
PC-1  C-1 PULL CORD
TB1-27
406
IN 4
I:2/4
PC-2
PC-2  C-2 PULL CORD
TB1-28
407
IN 5
I:2/5
PC-3
PC-3  C-3 PULL CORD
TB1-29
408
IN 6
I:2/6
PC-4
PC-4  C-4 PULL CORD
TB1-30
409
IN 7
I:2/7
PC-5
PC-5  C-5 PULL CORD
TB1-31
410
IN 8
I:2/8
FS-1
FS-1  LUBE OIL FLOW
TB1-33
411
IN 9
I:2/9
TS-1
TS-1  LUBE OIL WARM
TB1-34
412
IN 10
I:2/10
TS-2
TS-2  LUBE OIL HOT (OPENS)
TB1-35
413
IN 11
I:2/11
LS-1
LS-1  LUBE TANK LEVEL OK
TB1-36
414
IN 12
I:2/12
PS-1
PS-1  TRAMP RELEASE (OPENS)
TB1-40
415
IN 13
I:2/13
LSL-1
LSL-1  SURGE BIN MATERIAL PRESENT
TB1-42
416
IN 14
I:2/14
ZS-5
ZS-5  C-5 SPEED SWITCH
TB1-44
417
IN 15
I:2/15
SPARE
TB1-21
W-9
SST-1 ENCLOSURE
TB1-24
W-8
VFD-1
TB1-26
W-3
BELT LINE
TB1-32
W-12
JB-3 LUBE SKID
TB1-39
W-13
CR-1 HYD. UNIT
TB1-41
W-14
SURGE BIN
TB1-43
W-10
C-5 TAIL
812
ANTELOPE FLAT ROCK PRODUCTS, INC.
PLANT 2 - MEDFORD, OREGON
PCP-1 CRUSHING & SCREENING CONTROL PANEL
PLC SLOT 3  1746-IV8  I:3
DRAWN  R. WRIGHT
DATE  03/18/2019
CHKD  D. PERKINS
SCALE  NONE
DWG NO.
P2-E-100
SHEET
5 OF 9
REV
D
REV
DATE
BY
DESCRIPTION
A
11/02/1999
RW
AS BUILT
B
05/14/2006
RW
SOFT STARTER SST-1 REPLACES ATL STARTER ON CR-1
C
08/09/2012
RW
ADDED IV8 CARD, ZS-4, LS-2, BELT SCALE
D
03/18/2019
RW
VFD-1 REPLACED, MISC. CORRECTIONS
501
502
503
504
505
506
507
508
509
510
511
512
513
514
515
516
517
518
519
208
+24 V FROM 208
209
0 V FROM 209
1746-IV8  SLOT 3
IN 0
I:3/0
ZS-4
3-WIRE
TB3-4
TB3-5
W-15
TB3-3
503
ZS-4  C-4 SPEED SENSOR
IN 1
I:3/1
SPARE
IN 2
I:3/2
LS-2
3-WIRE
TB3-10
TB3-11
W-17
TB3-9
505
LS-2  C-2 HEAD CHUTE PLUG PROBE
IN 3
I:3/3
SPARE
IN 4
I:3/4
SPARE
IN 5
I:3/5
SPARE
IN 6
I:3/6
SPARE
IN 7
I:3/7
SPARE
VDC +
208
+24 V
RACK LAYOUT, 1746-A7 CHASSIS (FRONT)
P2
PWR
SLOT 0
CPU
5/03
SLOT 1
IA16
SLOT 2
IA16
SLOT 3
IV8
SLOT 4
OA16
SLOT 5
NI4
SLOT 6
NO4I
BACKPANEL SPACE FOR RACK:
19 IN. WIDE x 10 IN. HIGH, 35 MM RAIL FITS
ANTELOPE FLAT ROCK PRODUCTS, INC.
PLANT 2 - MEDFORD, OREGON
PCP-1 CRUSHING & SCREENING CONTROL PANEL
PLC SLOT 4  1746-OA16  O:4
DRAWN  R. WRIGHT
DATE  03/18/2019
CHKD  D. PERKINS
SCALE  NONE
DWG NO.
P2-E-100
SHEET
6 OF 9
REV
D
REV
DATE
BY
DESCRIPTION
A
11/02/1999
RW
AS BUILT
B
05/14/2006
RW
SOFT STARTER SST-1 REPLACES ATL STARTER ON CR-1
C
08/09/2012
RW
ADDED IV8 CARD, ZS-4, LS-2, BELT SCALE
D
03/18/2019
RW
VFD-1 REPLACED, MISC. CORRECTIONS
601
602
603
604
605
606
607
608
609
610
611
612
613
614
615
616
617
618
619
1746-OA16  SLOT 4
N
VAC 1
215
FROM 215 (0-7)
VAC 2
205
FROM 205 (8-15)
OUT 0
O:4/0
603
TB2-1
TB2-7
W-4
M1
C-1 STARTER
OUT 1
O:4/1
604
TB2-2
TB2-7
W-4
M2
C-2 STARTER
OUT 2
O:4/2
605
TB2-3
TB2-7
W-4
M3
C-3 STARTER
OUT 3
O:4/3
606
TB2-4
TB2-7
W-4
M4
C-4 STARTER
OUT 4
O:4/4
607
TB2-5
TB2-7
W-4
M5
C-5 STARTER
OUT 5
O:4/5
608
TB2-6
TB2-7
W-4
M6
SCR-1 STARTER
OUT 6
O:4/6
609
CR6
CR-1 RUN INTERPOSING
CONTACT 803
OUT 7
O:4/7
610
CR7
FDR-1 RUN INTERPOSING
CONTACT 808
OUT 8
O:4/8
611
TB2-8
TB2-13
W-16
M7
LP-1 STARTER
OUT 9
O:4/9
612
TB2-9
TB2-13
W-16
HRN-1
START WARNING HORN
OUT 10
O:4/10
613
TB2-10
TB2-14
W-16
BCN-1
FAULT BEACON
OUT 11
O:4/11
614
TB2-11
TB2-14
W-16
SV-1
DUST SPRAY SOLENOID
OUT 12
O:4/12
SPARE
OUT 13
O:4/13
SPARE
OUT 14
O:4/14
SPARE
OUT 15
O:4/15
SPARE
LPR
812
609A
ANTELOPE FLAT ROCK PRODUCTS, INC.
PLANT 2 - MEDFORD, OREGON
PCP-1 CRUSHING & SCREENING CONTROL PANEL
PLC SLOTS 5 & 6  ANALOG
DRAWN  R. WRIGHT
DATE  03/18/2019
CHKD  D. PERKINS
SCALE  NONE
DWG NO.
P2-E-100
SHEET
7 OF 9
REV
D
REV
DATE
BY
DESCRIPTION
A
11/02/1999
RW
AS BUILT
B
05/14/2006
RW
SOFT STARTER SST-1 REPLACES ATL STARTER ON CR-1
C
08/09/2012
RW
ADDED IV8 CARD, ZS-4, LS-2, BELT SCALE
D
03/18/2019
RW
VFD-1 REPLACED, MISC. CORRECTIONS
701
702
703
704
705
706
707
708
709
710
711
712
713
714
715
716
717
718
719
208  +24 V FROM 208
1746-NI4  SLOT 5
IN 0 +
IN 0 -
I:5.0
SST-1
4-20 mA SOURCE
TB3-13
703
TB3-14
704
W-18
TB3-15 SH
SST-1  CR-1 MOTOR AMPS, 0-500 A
IN 1 +
IN 1 -
I:5.1
LT-1
2-WIRE, LOOP POWERED
TB3-16
TB3-17
706
209
0 V FROM 209
W-19
TB3-18 SH
LT-1  SURGE BIN LEVEL, 0-100 %
IN 2 +
IN 2 -
I:5.2
WT-1
4-20 mA SOURCE
TB3-19
709
TB3-20
710
W-20
TB3-21 SH
WT-1  C-4 BELT SCALE, 0-400 TPH
IN 3
SPARE
1746-NO4I  SLOT 6
OUT 0
O:6.0
ANL COM
VFD-1  FDR-1 SPEED REF, 0-100 %
OUT 1, 2, 3
SPARE
VFD-1
4-20 mA REF IN
TB3-22
715
TB3-23
716
W-21
TB3-24 SH
ANTELOPE FLAT ROCK PRODUCTS, INC.
PLANT 2 - MEDFORD, OREGON
PCP-1 CRUSHING & SCREENING CONTROL PANEL
INTERPOSING RELAYS, DESK LAMP, JB-3
DRAWN  R. WRIGHT
DATE  03/18/2019
CHKD  D. PERKINS
SCALE  NONE
DWG NO.
P2-E-100
SHEET
8 OF 9
REV
D
REV
DATE
BY
DESCRIPTION
A
11/02/1999
RW
AS BUILT
B
05/14/2006
RW
SOFT STARTER SST-1 REPLACES ATL STARTER ON CR-1
C
08/09/2012
RW
ADDED IV8 CARD, ZS-4, LS-2, BELT SCALE
D
03/18/2019
RW
VFD-1 REPLACED, MISC. CORRECTIONS
801
802
803
804
805
806
807
808
809
810
811
812
813
814
815
816
817
818
819
SST-1  CR-1 SOFT STARTER
OWN CPT 480:120, 250 VA, X2 GROUNDED IN SST-1
X1F  (120 VAC)
RUN
CR6
609
TB2-23
803
TB2-24
804
W-9
VFD-1  FDR-1 DRIVE
CONTROL SUPPLY INTERNAL TO DRIVE
+24 V
DI1  FWD RUN
CR7
610
TB2-25
808
TB2-26
809
W-8
411
411
LPR
N
N
CONTACT 609
LUBE PERMISSIVE, 120 VAC COIL
314
314
TB2-27
PL-7
TB2-28
N
N
LUBE PUMP RUNNING, 120 VAC, ON DESK OD-1
W-1
JB-3  LUBE SKID JUNCTION BOX
W-12 TO PCP-1
TB1-32
206
1
TB1-33
411
2
FS-1
TB1-34
412
3
TS-1
TB1-35
413
4
TS-2
TB1-36
414
5
LS-1
TB1-37
SP
6
TB1-38
SP
7
CORES LANDED AT BOTH ENDS, NOT USED AT THE SKID
ANTELOPE FLAT ROCK PRODUCTS, INC.
PLANT 2 - MEDFORD, OREGON
PCP-1 CRUSHING & SCREENING CONTROL PANEL
TERMINAL PLAN  TB1, TB2, TB3
DRAWN  R. WRIGHT
DATE  03/18/2019
CHKD  D. PERKINS
SCALE  NONE
DWG NO.
P2-E-100
SHEET
9 OF 9
REV
D
REV
DATE
BY
DESCRIPTION
A
11/02/1999
RW
AS BUILT
B
05/14/2006
RW
SOFT STARTER SST-1 REPLACES ATL STARTER ON CR-1
C
08/09/2012
RW
ADDED IV8 CARD, ZS-4, LS-2, BELT SCALE
D
03/18/2019
RW
VFD-1 REPLACED, MISC. CORRECTIONS
TB1  INPUTS
TERM
WIRE
CABLE
GOES TO
1
206
W-1
DESK OD-1 FEED (COMMON)
2
303
W-1
PB-1  SEQUENCE START
3
304
W-1
PB-2  SEQUENCE STOP
4
305
W-1
PB-3  FAULT RESET
5
306
W-1
SEL-1  AUTO / CLEAN-OUT (CLOSED IN AUTO)
6
206
W-2
MCC-2 FEED (COMMON)
7
308
W-2
M1  C-1 STARTER AUX
8
309
W-2
M2  C-2 STARTER AUX
9
310
W-2
M3  C-3 STARTER AUX
10
311
W-2
M4  C-4 STARTER AUX
11
312
W-2
M5  C-5 STARTER AUX
12
313
W-2
M6  SCR-1 STARTER AUX
13
206
W-11
LP-1 LOCAL STARTER FEED
14
314
W-11
M7  LP-1 STARTER AUX
15
206
W-5
C-1 TAIL FEED
16
315
W-5
ZS-1  C-1 SPEED SWITCH
17
206
W-6
C-2 TAIL FEED
18
316
W-6
ZS-2  C-2 SPEED SWITCH
19
206
W-7
C-3 TAIL FEED
20
317
W-7
ZS-3  C-3 SPEED SWITCH
21
206
W-9

… (the rest is in the original file)
```

## P2-E-100\_RevD\_plot.pdf

[Open the file](inputs/P2-E-100_RevD_plot.pdf) · PDF, 2.2 MB

9 drawn or scanned pages (2,231 KB).

## PCP-1\_field\_check.xlsx

[Open the file](inputs/PCP-1_field_check.xlsx) · Excel workbook, 14 KB

**Sheet: Terminal check**

| PCP-1 terminal check, P2-E-100 Rev D |   |   |   |   |   | T. Parker | 1/5/26 - 1/6/26 |
|---|---|---|---|---|---|---|---|
| Strip | Term | Wire no. on sleeve | Cable | Core | Lands at / goes to | Matches print? | Remark |
| TB1 | 1 | 206 | W-1 | 1 | DESK OD-1 FEED (COMMON) | Y |   |
| TB1 | 2 | 303 | W-1 | 2 | PB-1  SEQUENCE START | Y |   |
| TB1 | 3 | 304 | W-1 | 3 | PB-2  SEQUENCE STOP | Y |   |
| TB1 | 4 | 305 | W-1 | 4 | PB-3  FAULT RESET | Y |   |
| TB1 | 5 | 306 | W-1 | 5 | SEL-1  AUTO / CLEAN-OUT (CLOSED IN AUTO) | Y |   |
| TB1 | 6 | 206 | W-2 | 1 | MCC-2 FEED (COMMON) | Y |   |
| TB1 | 7 | 308 | W-2 | 2 | M1  C-1 STARTER AUX | Y |   |
| TB1 | 8 | 309 | W-2 | 3 | M2  C-2 STARTER AUX | Y |   |
| TB1 | 9 | 310 | W-2 | 4 | M3  C-3 STARTER AUX | Y |   |
| TB1 | 10 | 311 | W-2 | 5 | M4  C-4 STARTER AUX | Y |   |
| TB1 | 11 | 312 | W-2 | 6 | M5  C-5 STARTER AUX | Y |   |
| TB1 | 12 | 313 | W-2 | 7 | M6  SCR-1 STARTER AUX | Y |   |
| TB1 | 13 | 206 | W-11 | 1 | LP-1 LOCAL STARTER FEED | Y |   |
| TB1 | 14 | 314 | W-11 | 2 | M7  LP-1 STARTER AUX | Y |   |
| TB1 | 15 | 206 | W-5 | 1 | C-1 TAIL FEED | Y |   |
| TB1 | 16 | 315 | W-5 | 2 | ZS-1  C-1 SPEED SWITCH | Y |   |
| TB1 | 17 | 206 | W-7 | 1 | C-3 TAIL FEED | N | C-3 tail, not C-2. Barred the pulley to prove it. |
| TB1 | 18 | 316 | W-7 | 2 | ZS-3  C-3 SPEED SWITCH | N | Crossed with 20. Sleeve says 316. |
| TB1 | 19 | 206 | W-6 | 1 | C-2 TAIL FEED | N | C-2 tail, not C-3. |
| TB1 | 20 | 317 | W-6 | 2 | ZS-2  C-2 SPEED SWITCH | N | Crossed with 18. Sleeve says 317. |
| TB1 | 21 | 206 | W-9 | 1 | SST-1 ENCLOSURE FEED (COMMON) | Y |   |
| TB1 | 22 | 403 | W-9 | 2 | SST-1  CR-1 UP TO SPEED | Y |   |
| TB1 | 23 | 404 | W-9 | 3 | SST-1  CR-1 SOFT STARTER FAULT (OPENS) | Y |   |
| TB1 | 24 | 206 | W-8 | 1 | VFD-1 FEED | Y |   |
| TB1 | 25 | 405 | W-8 | 2 | VFD-1  FDR-1 DRIVE HEALTHY | Y |   |
| TB1 | 26 | 206 | W-3 | 1 | BELT LINE FEED (COMMON) | Y | Second wire under the screw, jumper to TB1-30 |
| TB1 | 27 | 406 | W-3 | 2 | PC-1  C-1 PULL CORD | Y |   |
| TB1 | 28 | 407 | W-3 | 3 | PC-2  C-2 PULL CORD | Y |   |
| TB1 | 29 | 408 | W-3 | 4 | PC-3  C-3 PULL CORD | Y |   |
| TB1 | 30 | 409 | W-3 | 5 | PC-4  C-4 PULL CORD | N | Jumper to TB1-26, yellow 14 AWG, tag "PC-4 flooded, RS 10/22/24" |
| TB1 | 31 | 410 | W-3 | 6 | PC-5  C-5 PULL CORD | Y |   |
| TB1 | 32 | 206 | W-12 | 1 | JB-3 LUBE SKID FEED (COMMON) | Y | One core to JB-3 terminal 1, jumpered there to all four switches. JB-3 is packed and the lid bolts are seized. |
| TB1 | 33 | 411 | W-12 | 2 | FS-1  LUBE OIL FLOW | Y |   |
| TB1 | 34 | 412 | W-12 | 3 | TS-1  LUBE OIL WARM | Y |   |
| TB1 | 35 | 413 | W-12 | 4 | TS-2  LUBE OIL HOT (OPENS) | Y |   |
| TB1 | 36 | 414 | W-12 | 5 | LS-1  LUBE TANK LEVEL OK | Y |   |
| TB1 | 37 |   | W-12 | 6 | JB-3 SPARE CORE | Y | Landed, nothing on the skid end |
| TB1 | 38 |   | W-12 | 7 | JB-3 SPARE CORE | Y | Landed, nothing on the skid end |
| TB1 | 39 | 206 | W-13 | 1 | CR-1 HYD. UNIT FEED | Y |   |
| TB1 | 40 | 415 | W-13 | 2 | PS-1  TRAMP RELEASE (OPENS) | Y |   |
| TB1 | 41 | 206 | W-14 | 1 | SURGE BIN FEED | Y |   |
| TB1 | 42 | 416 | W-14 | 2 | LSL-1  SURGE BIN MATERIAL PRESENT | Y |   |
| TB1 | 43 | 206 | W-22 | 1 | MD-1 FEED | N | ZS-5 no longer here |
| TB1 | 44 | 417 | W-22 | 2 | MD-1  METAL DETECTOR RELAY | N | Opens on metal. Detector has its own supply, relay contact is dry. |
| TB1 | 45 |   |   |   | SPARE | Y |   |
| TB1 | 46 |   |   |   | SPARE | Y |   |
| TB1 | 47 |   |   |   | SPARE | Y |   |
| TB1 | 48 |   |   |   | SPARE | Y |   |
| TB1 | 49 |   |   |   | SPARE | Y |   |
| TB1 | 50 |   |   |   | SPARE | Y |   |
| TB2 | 1 | 603 | W-4 | 1 | M1  C-1 STARTER | Y |   |
| TB2 | 2 | 604 | W-4 | 2 | M2  C-2 STARTER | Y |   |
| TB2 | 3 | 605 | W-4 | 3 | M3  C-3 STARTER | Y |   |
| TB2 | 4 | 606 | W-4 | 4 | M4  C-4 STARTER | Y |   |
| TB2 | 5 | 607 | W-4 | 5 | M5  C-5 STARTER | Y |   |
| TB2 | 6 | 608 | W-4 | 6 | M6  SCR-1 STARTER | Y |   |
| TB2 | 7 | N | W-4 | 7 | MCC-2 STARTER COILS | Y |   |
| TB2 | 8 | 611 | W-16 | 1 | M7  LP-1 STARTER | Y |   |

… (52 more rows in the original file)

**Sheet: Device schedule**

| PCP-1 field and panel devices. Nameplate data read 1/5/26. |   |   |   |   |   |
|---|---|---|---|---|---|
| Tag | Device | Where | Electrical data | Contact / output | Remark |
| PB-1 | Pushbutton, 30 mm, green | Desk OD-1 | 600 V contact block, A600 / P300 | NO |   |
| PB-2 | Pushbutton, 30 mm, red | Desk OD-1 | 600 V contact block, A600 / P300 | NC |   |
| PB-3 | Pushbutton, 30 mm, black | Desk OD-1 | 600 V contact block, A600 / P300 | NO |   |
| PB-4 | Pushbutton, 22 mm, blue | PCP-1 door | ESR reset only | NO | Not on PLC |
| SEL-1 | Selector, 2-position | Desk OD-1 | 600 V contact block, A600 / P300 | Closed in AUTO |   |
| PL-7 | Pilot light, LED, green | Desk OD-1 | 120 VAC, 30 mA |   | Lit by the M7 aux, wire 314 |
| ES-1 | E-stop, mushroom, maintained | Desk OD-1 | A600 | 1 NC | Chain only |
| ES-2 | E-stop, mushroom, maintained | Screen tower | A600 | 1 NC | Chain only |
| PC-1 | Pull-cord switch, double ended, manual reset | C-1 walkway | A600 / P300 | 2 NC, isolated blocks | One block in the E-stop chain, one to the PLC |
| PC-2 | Pull-cord switch, double ended, manual reset | C-2 walkway | A600 / P300 | 2 NC, isolated blocks | One block in the E-stop chain, one to the PLC |
| PC-3 | Pull-cord switch, double ended, manual reset | C-3 walkway | A600 / P300 | 2 NC, isolated blocks | One block in the E-stop chain, one to the PLC |
| PC-4 | Pull-cord switch, double ended, manual reset | C-4 walkway | A600 / P300 | 2 NC, isolated blocks | Housing full of water in Oct 2024. Both blocks jumpered at PCP-1. Cord is still strung. |
| PC-5 | Pull-cord switch, double ended, manual reset | C-5 walkway | A600 / P300 | 2 NC, isolated blocks | One block in the E-stop chain, one to the PLC |
| M1 | NEMA size 4 starter | MCC-2 bucket 3A | 120 VAC coil, 1225 VA inrush / 69 VA sealed | 1 NO aux, dry, A600 / P300 | C-1 |
| M2 | NEMA size 2 starter | MCC-2 bucket 4C | 120 VAC coil, 240 VA inrush / 31 VA sealed | 1 NO aux, dry, A600 / P300 | C-2 |
| M3 | NEMA size 2 starter | MCC-2 bucket 4F | 120 VAC coil, 240 VA inrush / 31 VA sealed | 1 NO aux, dry, A600 / P300 | C-3 |
| M4 | NEMA size 3 starter | MCC-2 bucket 5A | 120 VAC coil, 660 VA inrush / 45 VA sealed | 1 NO aux, dry, A600 / P300 | C-4 |
| M5 | NEMA size 3 starter | MCC-2 bucket 5F | 120 VAC coil, 660 VA inrush / 45 VA sealed | 1 NO aux, dry, A600 / P300 | C-5 |
| M6 | NEMA size 3 starter | MCC-2 bucket 6A | 120 VAC coil, 660 VA inrush / 45 VA sealed | 1 NO aux, dry, A600 / P300 | SCR-1 |
| M7 | NEMA size 0 starter | LP-1 local starter, lube skid | 120 VAC coil, 192 VA inrush / 29 VA sealed | 1 NO aux, dry, A600 / P300 | LP-1 |
| M8 | Contactor, 3-pole 30 A | MCC-2 bucket 8H | 120 VAC coil, 230 VA inrush / 27 VA sealed |   | Lube tank heater LH-1, 4.5 kW |
| SST-1 | Soft starter, 300 HP | Own enclosure beside MCC-2 | Run input is 120 VAC from its own CPT | Two relay contacts, dry, 5 A 250 VAC / 30 VDC: up to speed (NO), fault (opens) | Amps output 4-20 mA |
| VFD-1 | Drive, 15 HP | MCC room wall | Run input is 24 VDC from the drive | One relay contact, dry, 2 A 250 VAC / 30 VDC, closed when healthy | Speed ref 4-20 mA |
| ZS-1 | Speed switch, shaft mounted | C-1 tail | 2-wire solid state, 20-250 VAC only, load 5-500 mA, off-state leakage 2.0 mA max | Conducts above 80 % speed |   |
| ZS-2 | Speed switch, shaft mounted | C-2 tail | 2-wire solid state, 20-250 VAC only, load 5-500 mA, off-state leakage 2.0 mA max | Conducts above 80 % speed |   |
| ZS-3 | Speed switch, shaft mounted | C-3 tail | 2-wire solid state, 20-250 VAC only, load 5-500 mA, off-state leakage 2.0 mA max | Conducts above 80 % speed |   |
| ZS-4 | Inductive prox on tail target wheel | C-4 tail | 3-wire, 10-30 VDC, NPN, 200 mA | NO, pulses | 2012 |
| ZS-5 | Inductive prox on tail target wheel | C-5 tail | 3-wire, 10-30 VDC, NPN, 200 mA | NO, pulses | Same part as ZS-4, 2021 |
| LS-2 | Capacitive plug probe | C-2 head chute | 3-wire, 10-30 VDC, NPN, 200 mA | On when plugged | 2012 |
| LS-3 | Capacitive plug probe | Screen oversize chute | 3-wire, 10-30 VDC, NPN, 200 mA | On when plugged | Same part as LS-2, 2022 |
| FS-1 | Paddle flow switch | Lube skid | SPDT, 10 A 120 VAC / 5 A 30 VDC | Closes on flow | Also feeds LPR |
| TS-1 | Bulb thermostat, 60 F | Lube skid | 10 A 120 VAC / 2 A 30 VDC | Closes above 60 F |   |
| TS-2 | Bulb thermostat, 140 F | Lube skid | 10 A 120 VAC / 2 A 30 VDC | Opens above 140 F |   |
| LS-1 | Float switch | Lube skid | 10 A 120 VAC / 2 A 30 VDC | Closed with level OK |   |
| LPR | Relay, plug-in, DPDT | PCP-1 | 120 VAC coil | 10 A | Contact in series with CR6 coil |
| CR6 | Relay, plug-in, DPDT | PCP-1 | 120 VAC coil, 2.8 VA | 10 A | One pole used. Socket and relay good. |
| CR7 | Relay, plug-in, DPDT | PCP-1 | 120 VAC coil, 2.8 VA | 10 A | One pole used. Socket and relay good. |
| PS-1 | Pressure switch | CR-1 hydraulic unit | 10 A 120 VAC / 2 A 30 VDC | Opens on tramp release |   |
| LSL-1 | Level probe with relay | Surge bin | Own supply. Relay 5 A 250 VAC / 30 VDC | Dry NO, closed with material |   |
| MD-1 | Metal detector | C-2 | Own supply. Relay 5 A 250 VAC / 30 VDC | Dry, opens on metal |   |
| HRN-1 | Horn, start warning | Screen tower | 120 VAC, 0.9 A |   |   |
| BCN-1 | LED beacon, amber | Screen tower | 120 VAC, 0.2 A |   | Switch under the lens: STEADY or FLASH. Set to STEADY. |
| SV-1 | Solenoid valve, 1-1/2 in. | Spray manifold | 120 VAC, 60 VA inrush / 22 VA holding |   | Closed when off |
| LT-1 | Ultrasonic level | Surge bin | 2-wire, 4-20 mA |   |   |
| WT-1 | Belt scale integrator | C-4 | 4-20 mA out, self powered, isolated |   |   |
| ESR | Safety relay | PCP-1 | 120 VAC | 3 NO safety + 1 NC, 6 A each, AC-15 3 A |   |
| PSU-1 | Power supply | PCP-1 | 120 VAC in, 24 VDC 5 A |   | Reads 24.1 V at 0.6 A load |

## PCP-1\_redlines\_TParker\_2026-01-06.pdf

[Open the file](inputs/PCP-1_redlines_TParker_2026-01-06.pdf) · PDF, 1.1 MB

```
--- page 1 of 5 ---
Jumper here TB2-20 to TB2-21. Yellow 14 AWG.
Tag on it: "PC-4 flooded, RS 10/22/24"
Left it as found.  TP
TP 1/6/26  walked w/ control power on + locked out

--- page 2 of 5 ---
W-6 and W-7 are crossed at the strip. 17/18 is W-7 = C-3 belt.  19/20 is W-6 = C-2 belt.
Barred each tail pulley over and watched the card light. Sure of it.
TP 1/6/26
rest of this card OK

--- page 3 of 5 ---
ZS-5 is gone from here (see sh 5).
43/44 is now MD-1 metal detector, C-2.
Dry contact, opens on metal. Cable W-22.
Jumper TB1-26 to TB1-30, same tag as sh 2
TP 1/6/26

--- page 4 of 5 ---
ZS-5  C-5 tail, same sensor as ZS-4
TB3-7 (+)  TB3-8 (0V)  W-10    ZS-5    TB3-6  wire 504
LS-3  screen oversize chute plug
TB3-26 (+)  TB3-27 (0V)  W-23    LS-3    TB3-25  wire 506
TP 1/6/26   2 added, not on print

--- page 5 of 5 ---
TP 1/6/26
Checked O:4/0 thru 4/11, OK as drawn.
Ran out of day. Rest is on the field check.
```

## PLT2CRSH\_listing\_2026-01-05.txt

[Open the file](inputs/PLT2CRSH_listing_2026-01-05.txt) · text, 8 KB

```
PROGRAM LISTING
Processor    5/03 (1747-L532)     Program  PLT2CRSH
Uploaded     01/05/2026 14:12     By  E. Cooper
Online edits None                 Forces  None installed

Format: one instruction per entry. BST/NXB/BND = branch start / next / end.

==============================================================================
LAD 2  MAIN   4 rungs
==============================================================================
2:00  JSR 3

2:01  JSR 4

2:02  JSR 5

2:03  END

==============================================================================
LAD 3  SEQUENCE   23 rungs
==============================================================================
      ; Plant run request. Start seals in, stop or any trip drops it.
3:00  BST XIC I:1/0 NXB XIC B3:0/0 BND XIC I:1/1 XIC I:1/4 XIO B3:2/0 OTE B3:0/0

      ; 15 s start warning
3:01  XIC B3:0/0 TON T4:0 1.0 15 0

      ; Horn
3:02  XIC B3:0/0 XIO T4:0/DN OTE O:4/9

      ; Lube pump demand, holds 10 min after stop for cone coast-down
3:03  XIC B3:0/0 TOF T4:1 1.0 600 0

      ; Lube pump LP-1
3:04  XIC T4:1/DN XIC I:2/11 OTE O:4/8

      ; Lube tank heater, on below 60 F with level OK
3:05  XIO I:2/9 XIC I:2/11 OTE O:4/12

      ; C-5 fines stacker, first on
3:06  XIC B3:0/0 XIC T4:0/DN OTE O:4/4

3:07  XIC I:1/9 TON T4:2 1.0 3 0

      ; C-4 3/4 stacker
3:08  XIC B3:0/0 XIC T4:2/DN OTE O:4/3

3:09  XIC I:1/8 TON T4:3 1.0 3 0

      ; SCR-1 screen
3:10  XIC B3:0/0 XIC T4:3/DN OTE O:4/5

3:11  XIC I:1/10 TON T4:4 1.0 8 0

      ; C-1 to screen
3:12  XIC B3:0/0 XIC T4:4/DN OTE O:4/0

3:13  XIC I:1/5 TON T4:5 1.0 4 0

      ; C-3 cone discharge
3:14  XIC B3:0/0 XIC T4:5/DN OTE O:4/2

3:15  XIC I:1/7 TON T4:6 1.0 4 0

      ; CR-1 cone. Needs oil flow, oil warm, not hot.
3:16  XIC B3:0/0 XIC T4:6/DN XIC I:2/8 XIC I:2/9 XIC I:2/10 OTE O:4/6

3:17  XIC I:2/0 TON T4:7 1.0 10 0

      ; C-2 oversize to cone
3:18  XIC B3:0/0 XIC T4:7/DN OTE O:4/1

3:19  XIC I:1/6 TON T4:8 1.0 5 0

      ; FDR-1 feeder. Off in clean-out, off with bin empty, off on amps cutback.
3:20  XIC B3:0/0 XIC T4:8/DN XIC I:1/3 XIC I:2/13 XIO B3:3/7 OTE O:4/7

      ; Dust spray with the feeder
3:21  XIC O:4/7 OTE O:4/11

3:22  END

==============================================================================
LAD 4  TRIPS AND HMI   32 rungs
==============================================================================
      ; C-1 no aux, 3 s
4:00  XIC O:4/0 XIO I:1/5 TON T4:10 1.0 3 0

      ; C-2 no aux, 3 s
4:01  XIC O:4/1 XIO I:1/6 TON T4:11 1.0 3 0

      ; C-3 no aux, 3 s
4:02  XIC O:4/2 XIO I:1/7 TON T4:12 1.0 3 0

      ; C-4 no aux, 3 s
4:03  XIC O:4/3 XIO I:1/8 TON T4:13 1.0 3 0

      ; C-5 no aux, 3 s
4:04  XIC O:4/4 XIO I:1/9 TON T4:14 1.0 3 0

      ; SCR-1 no aux, 3 s
4:05  XIC O:4/5 XIO I:1/10 TON T4:15 1.0 3 0

      ; LP-1 no aux, 3 s
4:06  XIC O:4/8 XIO I:1/11 TON T4:16 1.0 3 0

      ; Starter trip
4:07  BST XIC T4:10/DN NXB XIC T4:11/DN NXB XIC T4:12/DN NXB XIC T4:13/DN NXB XIC T4:14/DN NXB XIC T4:15/DN NXB XIC T4:16/DN BND OTL B3:1/0

      ; C-1 belt not turning
4:08  XIC I:1/5 XIO I:1/12 TON T4:20 1.0 5 0

      ; C-2 belt not turning
4:09  XIC I:1/6 XIO I:1/14 TON T4:21 1.0 5 0

      ; C-3 belt not turning
4:10  XIC I:1/7 XIO I:1/13 TON T4:22 1.0 5 0

      ; C-4 pulse present
4:11  XIC I:3/0 TOF T4:23 1.0 3 0

      ; C-4 belt not turning
4:12  XIC I:1/8 XIO T4:23/DN TON T4:24 1.0 5 0

      ; C-5 pulse present
4:13  XIC I:3/1 TOF T4:25 1.0 3 0

      ; C-5 belt not turning
4:14  XIC I:1/9 XIO T4:25/DN TON T4:26 1.0 5 0

      ; Speed trip
4:15  BST XIC T4:20/DN NXB XIC T4:21/DN NXB XIC T4:22/DN NXB XIC T4:24/DN NXB XIC T4:26/DN BND OTL B3:1/1

      ; Pull cord status, all five
4:16  MVM I:2.0 00F8h N7:10

      ; Any pull cord pulled
4:17  NEQ N7:10 248 OTL B3:1/2

      ; Lube flow lost with cone running
4:18  XIC O:4/6 XIO I:2/8 TON T4:27 1.0 2 0

      ; Lube trip
4:19  BST XIC T4:27/DN NXB XIO I:2/10 NXB XIO I:2/11 BND OTL B3:1/3

      ; Tramp release
4:20  XIO I:2/12 OTL B3:1/4

      ; Metal on C-2
4:21  XIC I:1/6 XIO I:2/14 OTL B3:1/5

      ; Chute plug
4:22  BST XIC I:3/2 NXB XIC I:3/3 BND TON T4:28 1.0 2 0

4:23  XIC T4:28/DN OTL B3:1/6

      ; Soft starter or drive fault
4:24  BST XIO I:2/1 NXB XIO I:2/2 BND OTL B3:1/7

      ; Any trip
4:25  NEQ B3:1 0 OTE B3:2/0

      ; Reset
4:26  XIC I:1/2 XIC I:1/4 CLR B3:1

      ; Beacon flashes on any trip or E-stop down
4:27  BST XIC B3:2/0 NXB XIO I:1/4 BND XIC S:4/6 OTE O:4/10

      ; HMI motor aux word
4:28  MVM I:1.0 07E0h N7:20

      ; HMI lube word
4:29  MVM I:2.0 0F00h N7:21

      ; HMI output word
4:30  MOV O:4.0 N7:22

4:31  END

==============================================================================
LAD 5  ANALOG   11 rungs
==============================================================================
      ; CR-1 amps, 0-500
5:00  SCP I:5.0 3277 16384 0 500 N7:30

      ; Surge bin level, 0-100 %
5:01  SCP I:5.1 3277 16384 0 100 N7:31

      ; C-4 scale, 0-400 TPH
5:02  SCP I:5.2 3277 16384 0 400 N7:32

      ; Loop open, CR-1 amps, below 3.8 mA
5:03  LES I:5.0 3113 OTE B3:3/0

      ; Loop open, bin level, below 3.8 mA
5:04  LES I:5.1 3113 OTE B3:3/1

      ; Loop open, scale, below 3.8 mA
5:05  LES I:5.2 3113 OTE B3:3/2

      ; Cone amps cutback
5:06  GEQ N7:30 340 OTL B3:3/7

5:07  LES N7:30 300 OTU B3:3/7

      ; Feeder speed from HMI setpoint, 0-100 %
5:08  XIC O:4/7 SCP N7:33 0 100 6242 31208 O:6.0

      ; Feeder stopped, park the output at 4 mA
5:09  XIO O:4/7 MOV 6242 O:6.0

5:10  END

==============================================================================
ADDRESS DESCRIPTIONS
==============================================================================
I:1/0     PB-1 SEQUENCE START
I:1/1     PB-2 SEQUENCE STOP
I:1/2     PB-3 FAULT RESET
I:1/3     SEL-1 AUTO / CLEAN-OUT (CLOSED IN AUTO)
I:1/4     ESR E-STOP RELAY HEALTHY
I:1/5     M1 C-1 STARTER AUX
I:1/6     M2 C-2 STARTER AUX
I:1/7     M3 C-3 STARTER AUX
I:1/8     M4 C-4 STARTER AUX
I:1/9     M5 C-5 STARTER AUX
I:1/10    M6 SCR-1 STARTER AUX
I:1/11    M7 LP-1 STARTER AUX
I:1/12    ZS-1 C-1 SPEED SWITCH
I:1/13    ZS-2 C-2 SPEED SWITCH
I:1/14    ZS-3 C-3 SPEED SWITCH
I:2/0     SST-1 CR-1 UP TO SPEED
I:2/1     SST-1 CR-1 SOFT STARTER FAULT (OPENS)
I:2/2     VFD-1 FDR-1 DRIVE HEALTHY
I:2/3     PC-1 C-1 PULL CORD
I:2/4     PC-2 C-2 PULL CORD
I:2/5     PC-3 C-3 PULL CORD
I:2/6     PC-4 C-4 PULL CORD
I:2/7     PC-5 C-5 PULL CORD
I:2/8     FS-1 LUBE OIL FLOW
I:2/9     TS-1 LUBE OIL WARM
I:2/10    TS-2 LUBE OIL HOT (OPENS)
I:2/11    LS-1 LUBE TANK LEVEL OK
I:2/12    PS-1 TRAMP RELEASE (OPENS)
I:2/13    LSL-1 SURGE BIN MATERIAL PRESENT
I:2/14    MD-1 METAL DETECTOR (OPENS)
I:3/0     ZS-4 C-4 SPEED SENSOR
I:3/1     ZS-5 C-5 SPEED SENSOR
I:3/2     LS-2 C-2 HEAD CHUTE PLUG
I:3/3     LS-3 OVERSIZE CHUTE PLUG
O:4/0     M1 C-1 STARTER
O:4/1     M2 C-2 STARTER
O:4/2     M3 C-3 STARTER
O:4/3     M4 C-4 STARTER
O:4/4     M5 C-5 STARTER
O:4/5     M6 SCR-1 STARTER
O:4/6     CR6 CR-1 RUN INTERPOSING
O:4/7     CR7 FDR-1 RUN INTERPOSING
O:4/8     M7 LP-1 STARTER
O:4/9     HRN-1 START WARNING HORN
O:4/10    BCN-1 FAULT BEACON
O:4/11    SV-1 DUST SPRAY SOLENOID
O:4/12    M8 LUBE TANK HEATER
I:5.0     SST-1 AMPS
I:5.1     LT-1 BIN LEVEL
I:5.2     WT-1 SCALE
O:6.0     VFD-1 SPEED REF
N7:10     PULL CORD WORD
N7:20     HMI MOTOR AUX WORD
N7:21     HMI LUBE WORD
N7:22     HMI OUTPUT WORD
N7:30     CR-1 AMPS
N7:31     BIN LEVEL PCT
N7:32     C-4 TPH
N7:33     FEEDER SPEED SETPOINT PCT
B3:0/0    PLANT RUN REQUEST
B3:1      TRIP WORD
B3:2/0    ANY TRIP
B3:3/7    AMPS CUTBACK
S:4       FREE RUNNING CLOCK, 10 MS COUNT
```

## WO-26-0117\_kit\_and\_stores.csv

[Open the file](inputs/WO-26-0117_kit_and_stores.csv) · CSV table, 3 KB

| Source | Stock no. | Description | On hand | Bin | Counted |
|---|---|---|---|---|---|
| KIT | M4-30 | M4 controller, 24 VDC | 1 | Cage | 2026-01-07 |
| KIT | M4-IF4OF2 | Analog module, 4 in / 2 out | 1 | Cage | 2026-01-07 |
| KIT | M4-IQ16 | Input module, 16 pt 24 VDC | 2 | Cage | 2026-01-07 |
| KIT | M4-IA8 | Input module, 8 pt 120 VAC | 1 | Cage | 2026-01-07 |
| KIT | M4-OW8 | Relay output module, 8 pt | 2 | Cage | 2026-01-07 |
| KIT | M4-END | Bus end cap | 1 | Cage | 2026-01-07 |
| KIT | RAIL-35 | DIN rail, 35 mm, 1 m | 2 | Cage | 2026-01-07 |
| KIT | TB-FUSE | Fused terminal, 1/4 x 1-1/4, with LED | 10 | Cage | 2026-01-07 |
| KIT | TB-35 | Terminal, feed-through, 35 A | 40 | Cage | 2026-01-07 |
| SHELF | FU-0.5 | Fuse, 1/2 A, 1/4 x 1-1/4 | 15 | B2-04 | 2026-01-07 |
| SHELF | FU-1 | Fuse, 1 A, 1/4 x 1-1/4 | 22 | B2-05 | 2026-01-07 |
| SHELF | FU-2 | Fuse, 2 A, 1/4 x 1-1/4 | 18 | B2-06 | 2026-01-07 |
| SHELF | FU-3 | Fuse, 3 A, 1/4 x 1-1/4 | 25 | B2-07 | 2026-01-07 |
| SHELF | FU-5 | Fuse, 5 A, 1/4 x 1-1/4 | 9 | B2-08 | 2026-01-07 |
| SHELF | FU-7 | Fuse, 7 A, 1/4 x 1-1/4 | 6 | B2-09 | 2026-01-07 |
| SHELF | FU-10 | Fuse, 10 A, class CC | 8 | B2-12 | 2026-01-07 |
| SHELF | RLY-120 | Relay, plug-in, DPDT, 120 VAC coil | 1 | B3-01 | 2026-01-07 |
| SHELF | RLY-24 | Relay, plug-in, DPDT, 24 VDC coil | 0 | B3-02 | 2026-01-07 |
| SHELF | SKT-8 | Socket, 8-pin, DIN | 2 | B3-03 | 2026-01-07 |
| SHELF | LED-120G | Lamp module, LED, 120 VAC, green | 3 | B3-10 | 2026-01-07 |
| SHELF | LED-24G | Lamp module, LED, 24 VDC, green | 0 | B3-11 | 2026-01-07 |
| SHELF | CB-NO | Contact block, 30 mm, NO | 4 | B3-14 | 2026-01-07 |
| SHELF | CB-NC | Contact block, 30 mm, NC | 5 | B3-15 | 2026-01-07 |
| SHELF | RC-120 | Suppressor, RC, 0.1 uF / 100 ohm, 120 VAC | 14 | B4-02 | 2026-01-07 |
| SHELF | D-4007 | Diode, 1N4007 | 60 | B4-03 | 2026-01-07 |
| SHELF | MOV-150 | Varistor, 150 VAC | 0 | B4-04 | 2026-01-07 |
| SHELF | R-2K2-5 | Resistor, 2.2 kohm, 5 W, wirewound | 12 | B4-11 | 2026-01-07 |
| SHELF | R-10K-5 | Resistor, 10 kohm, 5 W, wirewound | 8 | B4-12 | 2026-01-07 |
| SHELF | R-22K-H | Resistor, 22 kohm, 1/2 W, film | 40 | B4-13 | 2026-01-07 |
| SHELF | R-100K-H | Resistor, 100 kohm, 1/2 W, film | 35 | B4-14 | 2026-01-07 |
| SHELF | R-250-1 | Resistor, 250 ohm, 1 W, 0.1 % | 6 | B4-15 | 2026-01-07 |
| SHELF | MW16-RED | MTW 16 AWG red, ft | 480 | C1 | 2026-01-07 |
| SHELF | MW16-WHT | MTW 16 AWG white, ft | 310 | C1 | 2026-01-07 |
| SHELF | MW16-BLU | MTW 16 AWG blue, ft | 500 | C1 | 2026-01-07 |
| SHELF | MW16-WBL | MTW 16 AWG white / blue stripe, ft | 220 | C1 | 2026-01-07 |
| SHELF | MW16-ORG | MTW 16 AWG orange, ft | 95 | C1 | 2026-01-07 |
| SHELF | MW16-YEL | MTW 16 AWG yellow, ft | 60 | C1 | 2026-01-07 |
| SHELF | MW14-BLK | MTW 14 AWG black, ft | 250 | C1 | 2026-01-07 |
| SHELF | MW14-GRN | MTW 14 AWG green, ft | 180 | C1 | 2026-01-07 |
| SHELF | FER-16 | Ferrule, 16 AWG, bag of 100 | 6 | C2-01 | 2026-01-07 |
| SHELF | SLV-HS | Heat-shrink wire sleeves, printable, roll | 3 | C2-04 | 2026-01-07 |
| SHELF | TB-JMP | Terminal jumper bar, 10 pole, cut to length | 7 | C2-06 | 2026-01-07 |
| SHELF | TB-PART | Terminal partition plate | 12 | C2-07 | 2026-01-07 |
| SHELF | TB-END | Terminal end stop | 16 | C2-08 | 2026-01-07 |
| SHELF | PCS-2 | Pull-cord switch, double ended, 2 NC | 1 | D4-02 | 2026-01-07 |
| SHELF | PRX-NPN | Inductive prox, 3-wire, NPN NO, M30 | 2 | D4-05 | 2026-01-07 |
| SHELF | CBL-14-4 | Tray cable 14/4, ft | 350 | YARD | 2026-01-07 |
