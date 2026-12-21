# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## E-4417\_parts\_list\_revC.xlsx

[Open the file](inputs/E-4417_parts_list_revC.xlsx) · Excel workbook, 7 KB

**Sheet: E-4417 PL**

| DARK CANYON LIME CO. - PARTS LIST |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Assembly: Dust Collector Pulse-Jet Sequencer Card, DC-1 / DC-2 / DC-3 |   |   |   |   |   |   |   |
| Drawing: E-4417 |   |   | Rev: C | Date: 06-14-01 |   |   |   |
| Quantities are per card. Schematic E-4417, bare board E-4418. |   |   |   |   |   |   |   |
| Item | Qty | Ref Des | Description | Value / Part No. | Package | Stores No. | Remarks |
| 1 | 11 | R1-R4, R7, R10-R15 | Resistor, metal film, 1/4 W, 1% | 10.0K | Axial | 26-1140 |   |
| 2 | 1 | R5 | Resistor, metal film, 1/4 W, 1% | 210K | Axial | 26-1172 | Sets step interval |
| 3 | 1 | R6 | Resistor, metal film, 1/4 W, 1% | 47.5K | Axial | 26-1158 |   |
| 4 | 1 | R8 | Resistor, metal film, 1/4 W, 1% | 90.9K | Axial | 26-1165 | Sets valve pulse |
| 5 | 1 | R9 | Resistor, metal film, 1/4 W, 1% | 3.16K | Axial | 26-1131 |   |
| 6 | 8 | C1, C2, C9-C14 | Capacitor, ceramic X7R, 50 V, 10% | 0.1 uF | Radial .200 | 26-2010 |   |
| 7 | 1 | C3 | Capacitor, tantalum, 25 V, 10% | 47 uF | Radial .200 | 26-2044 | Low leakage. No aluminum electrolytic. |
| 8 | 3 | C4, C5, C7 | Capacitor, ceramic X7R, 50 V, 10% | 0.01 uF | Radial .200 | 26-2006 |   |
| 9 | 1 | C6 | Capacitor, polyester film, 63 V, 5% | 1.0 uF | Radial .200 | 26-2031 | Film only, see Rev B |
| 10 | 1 | C8 | Capacitor, ceramic X7R, 50 V, 10% | 0.33 uF | Radial .200 | 26-2015 |   |
| 11 | 1 | CR1 | Diode, signal | 1N4148 | DO-35 | 26-3001 |   |
| 12 | 6 | CR2-CR7 | Diode, rectifier, 1 A 400 V | 1N4004 | DO-41 | 26-3004 | Coil suppression |
| 13 | 1 | DS1 | LED, green, T-1 3/4, VF 2.0 V | Green | T-1 3/4 | 26-3050 | Pulse indicator |
| 14 | 6 | Q1-Q6 | Transistor, NPN Darlington, 100 V 5 A | TIP122 | TO-220 | 26-3112 |   |
| 15 | 1 | U1 | IC, quad 2-input NAND, Schmitt | CD4093BE | DIP-14 | 26-4093 |   |
| 16 | 1 | U2 | IC, dual CMOS timer | ICM7556IPDZ | DIP-14 | 26-4556 |   |
| 17 | 1 | U3 | IC, decade counter / decoder | CD4017BE | DIP-16 | 26-4017 |   |
| 18 | 2 | U4, U5 | IC, quad 2-input AND | CD4081BE | DIP-14 | 26-4081 |   |
| 19 | 1 | VR1 | Voltage regulator, +12 V 1 A | LM7812CT | TO-220 | 26-4812 |   |
| 20 | 4 | XU1, XU2, XU4, XU5 | Socket, IC, machined | 14 pin | DIP-14 | 26-5014 |   |
| 21 | 1 | XU3 | Socket, IC, machined | 16 pin | DIP-16 | 26-5016 |   |
| 22 | 1 | F1 | Fuse, 5 x 20 mm, slo-blo | 1 A 250 V | 5 x 20 | 31-0210 |   |
| 23 | 2 | XF1 | Fuse clip, PC mount | 5 x 20 mm |   | 31-0290 | 2 per fuse |
| 24 | 1 | J1 | Terminal block, 5.08 mm, PC mount | 6 pos |   | 31-1106 |   |
| 25 | 1 | J2 | Terminal block, 5.08 mm, PC mount | 10 pos |   | 31-1110 |   |
| 26 | 1 | PCB1 | Printed circuit board, bare | E-4418 Rev C |   | 31-4418 |   |

## E-4417\_revC.dxf

[Open the file](inputs/E-4417_revC.dxf) · CAD drawing (DXF), 143 KB

```
Drawing with 442 objects on the layers 0, Defpoints, BORDER, TITLE, SYMBOL, WIRE, REFDES, PIN, NOTES
Text in the drawing:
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
+24 VDC IN
J1
0 V
J1
2
GND

AT U1
AT U2
AT U3
AT U4
AT U5
DP SWITCH
J1
FAN RUN
J1
RUN
SPARE
J1
SPARE
SPARE
J1
STEP
PULSE
RESET
J2
V1 - ROW 1 VALVE
J2
V2 - ROW 2 VALVE
J2
V3 - ROW 3 VALVE
J2
V4 - ROW 4 VALVE
J2
V5 - ROW 5 VALVE
J2
V6 - ROW 6 VALVE
SPARE
J2
SPARE
SPARE
J2
SPARE
J2
+24V VALVE COMMON
J2
SPARE
PULSE
IC POWER PINS
IC
TYPE
+12V
GND
U1
CD4093B
14
7
U2
ICM7556
14
7
U3
CD4017B
16
8
U4
CD4081B
14
7
U5
CD4081B
14
7
NOTES:
1. RESISTORS 1/4W 1% METAL FILM, OHMS. CAPACITORS IN MICROFARADS.
2. STEP INTERVAL = 0.693 (R5 + 2 R6) C3 = 9.9 SEC NOM. SIX ROWS = 60 SEC PER CLEANING CYCLE.
3. VALVE PULSE = 1.1 R8 C6 = 100 MSEC NOM.
4. DP SWITCH: 24V = HIGH DP. FAN RUN: 24V = FAN RUNNING. CLEANING RUNS WHEN BOTH ARE AT 24V.
5. VALVE COILS 24 VDC, 6 W. ONE VALVE ON AT A TIME.
6. COUNTER STEPS ON RISING EDGE OF STEP. VALVE PULSE STARTS ON FALLING EDGE.
DARK CANYON LIME CO.
RAPID CITY, SOUTH DAKOTA
DUST COLLECTOR PULSE-JET SEQUENCER CARD
SCHEMATIC DIAGRAM
KILN BAGHOUSE DC-1, DC-2, DC-3
DRAWN
K. FOWLER
DATE
08-21-14
CHECKED

SIZE
D
DWG NO.
E-4417
SHEET
1 OF 1
REV
C
REDRAWN FROM PRINT
REV
DESCRIPTION
DATE
BY
A
ISSUED FOR BUILD
03-11-98
MM
B
C6 TO FILM TYPE; ADDED CR1
10-02-98
MM
C
R5 WAS 187K; ADDED C4, C7
06-14-01
MM
-
REDRAWN IN CAD FROM REV C PRINT, NO CHANGE
08-21-14
KF
```

## E-4417\_revC\_print\_scan.pdf

[Open the file](inputs/E-4417_revC_print_scan.pdf) · PDF, 587 KB

1 drawn or scanned page (587 KB).

## EC\_26-003.docx

[Open the file](inputs/EC_26-003.docx) · Word document, 38 KB

#### Dark Canyon Lime Co. - Engineering Change EC 26-003

| Drawing      | E-4417, Dust Collector Pulse-Jet Sequencer Card       |
|--------------|-------------------------------------------------------|
| From / to    | Rev C to Rev D                                        |
| Date         | January 12, 2026                                      |
| Requested by | Alan Kaplan, Plant Electrical Engineer                |
| Approved     | Monique Alvarado, Maintenance Superintendent, 1-12-26 |

##### Reason

All three baghouses are being extended from six filter rows to eight, with larger pilot valves on all rows. DC-3 goes first, in the March kiln outage. Stores is also down to its last CD4000 parts and is standardizing on 5 V 74HC logic. All three will carry the same Rev D card.

##### Changes

1.  Logic supply goes from +12 V to +5 V. Everything now on +12 V moves to +5 V. The 24 V input, fuse F1 and the valve common stay as they are.

2.  Change the ICs per the table below. Same reference designators, DIP packages, sockets stay. Show the correct pin numbers for the new parts.

3.  Add rows 7 and 8, same circuit as rows 1 to 6. V7 goes to J2-8 and V8 to J2-9. Counter recycles after row 8.

4.  Full cleaning cycle to be 120 seconds for the eight rows. Valve pulse to be 150 ms. Keep C3, C6 and R6. Change R5 and R8 only.

5.  Add a MAN CLEAN input on J1-5 (24 V = clean). Card runs when DP SWITCH and FAN RUN are both high, or when MAN CLEAN is high by itself. Same input network as the other two. Do it with the gates already in U1. No added IC.

6.  Reset the input dividers for 5 V logic, using the figures below. Lower leg stays 10.0K on all inputs.

7.  Reset the base resistors and the LED resistor, using the figures below.

| **Ref** | **Now**     | **Change to** |
|---------|-------------|---------------|
| U1      | CD4093BE    | SN74HC132N    |
| U2      | ICM7556IPDZ | No change     |
| U3      | CD4017BE    | CD74HC4017E   |
| U4, U5  | CD4081BE    | SN74HC08N     |
| VR1     | LM7812CT    | LM7805CT      |

##### Design figures

| **Item**               | **Use**                                                                                          |
|------------------------|--------------------------------------------------------------------------------------------------|
| Input dividers         | 4.5 V at the gate with 24.0 V at the terminal. Must not go over 5.0 V with the supply at 26.4 V. |
| Valve coils (all rows) | 24 VDC, 10 W. One valve on at a time.                                                            |
| Q1 and up, base drive  | Forced gain (Ic/Ib) of 250 at rated coil current. Gate output high 4.3 V, TIP122 VBE 1.4 V.      |
| DS1                    | 3 mA. LED drop 2.0 V, gate output low 0.2 V.                                                     |
| Timing                 | Interval = 0.693 (R5 + 2 R6) C3. Pulse = 1.1 R8 C6.                                              |
| Resistor values        | Nearest E96, 1%, 1/4 W metal film.                                                               |

##### Drawing and parts list

- Do not renumber existing parts. New parts take the next free numbers.

- Put a table of the changed values on the sheet: part, calculated value, standard value used, and what the circuit does with that value (volts, mA, seconds).

- Bring the notes and the IC power table up to date.

- Rev D entry: EC 26-003, plus each correction made to the CAD file where it did not match the Rev C print.

- Parts list to Rev D to match. Leave Stores No. blank for anything new. Stores will assign it.

- Bare board E-4418 also goes to Rev D. Layout is a separate order and will be done from this schematic.

## device\_data\_sheet.pdf

[Open the file](inputs/device_data_sheet.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
DEVICE DATA - SEQUENCER CARD E-4417
Dark Canyon Lime Co., E&I shop. Condensed from manufacturer data sheets. DIP packages, top view.
Page 1 of 2
CD4093B
Quad 2-in NAND, Schmitt
1
14
1A
VDD
2
13
1B
4B
3
12
1Y
4A
4
11
2Y
4Y
5
10
2A
3Y
6
9
2B
3B
7
8
VSS
3A
74HC132
Quad 2-in NAND, Schmitt
1
14
1A
VCC
2
13
1B
4B
3
12
1Y
4A
4
11
2A
4Y
5
10
2B
3B
6
9
2Y
3A
7
8
GND
3Y
CD4081B
Quad 2-in AND
1
14
1A
VDD
2
13
1B
4B
3
12
1Y
4A
4
11
2Y
4Y
5
10
2A
3Y
6
9
2B
3B
7
8
VSS
3A
74HC08
Quad 2-in AND
1
14
1A
VCC
2
13
1B
4B
3
12
1Y
4A
4
11
2A
4Y
5
10
2B
3B
6
9
2Y
3A
7
8
GND
3Y
CD4017B
Decade counter, 10 decoded outputs
1
16
Q5
VDD
2
15
Q1
RST
3
14
Q0
CLK
4
13
Q2
CKI
5
12
Q6
CO
6
11
Q7
Q9
7
10
Q3
Q4
8
9
VSS
Q8
74HC4017
Decade counter, 10 decoded outputs
1
16
Q5
VCC
2
15
Q1
RST
3
14
Q0
CLK
4
13
Q2
CKI
5
12
Q6
CO
6
11
Q7
Q9
7
10
Q3
Q4
8
9
GND
Q8
4017: advances on rising edge of CLK with CKI low. RST high forces Q0 high, asynchronous. One Q output high at a time. CO = carry out.
CKI is also shown as clock enable (active low), RST as MR, in some data sheets.

--- page 2 of 2 ---
DEVICE DATA - SEQUENCER CARD E-4417
Dark Canyon Lime Co., E&I shop. Condensed from manufacturer data sheets. DIP packages, top view.
Page 2 of 2
ICM7556
Dual CMOS timer
1
14
DIS1
V+
2
13
THR1
DIS2
3
12
CV1
THR2
4
11
/RST1
CV2
5
10
OUT1
/RST2
6
9
TRG1
OUT2
7
8
V-
TRG2
Device
Supply range
Output drive at this supply
Input levels
CD4000B series
3 to 18 V
approx. 3 mA at 10 to 12 V
VIH 70%, VIL 30% of VDD
74HC08, 74HC4017
2 to 6 V
4 mA at 4.5 V
VIH 3.15 V, VIL 1.35 V at 4.5 V
74HC132
2 to 6 V
4 mA at 4.5 V
VT+ 1.55 to 3.15 V, VT- 0.9 to 2.45 V at 4.5 V
ICM7556
2 to 18 V
drives CMOS and 74HC inputs
trigger 1/3 V+, threshold 2/3 V+
Device
Pins
Notes
LM7805CT / LM7812CT
1 IN, 2 GND, 3 OUT
TO-220. Input 35 V max.
TIP122
1 B, 2 C, 3 E
TO-220. NPN Darlington, 100 V, 5 A. hFE 1000 min at 3 A.
1N4004 / 1N4148
Band = cathode
74HC inputs must not be left open and must stay between GND and VCC.
```
