# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PCU-27\_bom.xlsx

[Open the file](output/PCU-27_bom.xlsx) · Excel workbook, 13 KB

**Sheet: BOM**

| PCU-27 bill of materials |   |   |   |   |   |
|---|---|---|---|---|---|
| One unit. For schematic 61-8840-10 issue A and PCU-27\_netlist.csv. Parts from LE-QPL-27 issue 11, all status A. |   |   |   |   |   |
| Designator | Quantity | Part number | Our stock number | Description | Notes |
| J1 | 1 | M23-4P | 51-0004-01 | Panel inlet, 4 way, male, 300 V dc | Panel, wired to the board. |
| XF1 | 1 | FHB-38 | 36-0138-01 | Fuse holder for 10 x 38 mm, board mount, 2 pins, 600 V dc, with strap | Board part. Holds F1. |
| F1 | 1 | FDM-4 | 36-0104-01 | Fuse, 4 A, 400 V dc, 10 kA dc | Fitted in XF1. No board pads. |
| L1 | 1 | CMX-4R7 | L05-4702-01 | Common-mode choke, 2 x 4.7 mH, 3 A |   |
| D1, D2 | 2 | UFX 15E600 | 33-1560-01 | Rectifier, ultrafast, 600 V 15 A |   |
| D3, D4 | 2 | 5.0SMDJ130CA | 35-5013-01 | Transient suppressor, bidirectional, 130 V stand-off, 5000 W |   |
| RS1 | 1 | CSX-20 | R25-S-20 | Current-sense resistor, 20 mohm, 1 %, 2 W, four-terminal |   |
| Q1 | 1 | NLX 90N30L | 32-9030-01 | MOSFET, N, 300 V, 45 mohm, linear-mode | Wall mount. Uses HW1. |
| U1 | 1 | HS4810 | 31-4810-01 | Inrush and surge controller, 9 to 250 V |   |
| U2 | 1 | VS140 | 31-0140-01 | Voltage supervisor, 4 to 140 V, open drain |   |
| U3 | 1 | ARX50-072S24 | 27-1104-02 | Converter, isolated, 25 to 110 V in, 24 V 50 W |   |
| U4 | 1 | OCX 817W | 34-0817-02 | Optocoupler, transistor, 5000 V rms, wide lead |   |
| C1, C11, C17 | 3 | FKX-2U2-450 | 42-0225-45 | Film capacitor, 2.2 µF, 450 V dc |   |
| C2, C12 | 2 | CC1206X | C12-X-10nF | Ceramic capacitor, 10 nF, X7R, 25 V, 10 % |   |
| C3, C4 | 2 | CC1206X | C12-X-22uF | Ceramic capacitor, 22 µF, X7R, 25 V, 10 % |   |
| C5, C6, C7, C8, C9, C10 | 6 | KLW-1500-160 | 41-1500-16 | Aluminum electrolytic, 1500 µF, 160 V, -40 to +105 °C |   |
| C13, C14 | 2 | YCX-4N7 | 42-4720-20 | Safety capacitor, Y2, 4.7 nF, 2000 V rms test |   |
| C15, C16 | 2 | KLR-220-35 | 41-0220-03 | Aluminum electrolytic, 220 µF, 35 V, -55 to +105 °C, 0.04 ohm |   |
| R1 | 1 | RC1206F | R12-F-22 | Chip resistor, 22 ohm, 1 %, 100 ppm, 0.25 W, 200 V |   |
| R2, R3 | 2 | RC1206F | R12-F-90.9k | Chip resistor, 90.9 kohm, 1 %, 100 ppm, 0.25 W, 200 V |   |
| R4 | 1 | RC1206F | R12-F-10.0k | Chip resistor, 10.0 kohm, 1 %, 100 ppm, 0.25 W, 200 V |   |
| R5 | 1 | RC1206F | R12-F-15.0k | Chip resistor, 15.0 kohm, 1 %, 100 ppm, 0.25 W, 200 V |   |
| R6 | 1 | RC1206F | R12-F-200k | Chip resistor, 200 kohm, 1 %, 100 ppm, 0.25 W, 200 V |   |
| R7 | 1 | RT1206B | R12-B-196k | Thin-film resistor, 196 kohm, 0.1 %, 25 ppm, 0.25 W, 200 V |   |
| R8 | 1 | RT1206B | R12-B-2.49k | Thin-film resistor, 2.49 kohm, 0.1 %, 25 ppm, 0.25 W, 200 V |   |
| R9 | 1 | RT1206B | R12-B-298k | Thin-film resistor, 298 kohm, 0.1 %, 25 ppm, 0.25 W, 200 V |   |
| R10 | 1 | RT1206B | R12-B-10.2k | Thin-film resistor, 10.2 kohm, 0.1 %, 25 ppm, 0.25 W, 200 V |   |
| R11, R12, R13 | 3 | RC2512J | R25-J-3.3k | Chip resistor, 3.3 kohm, 5 %, 1 W, 250 V |   |
| J2 | 1 | M12-6S-A | 51-0006-02 | Panel outlet, 6 way, female, A-coded | Panel, wired to the board. |
| PCB1 | 1 | PCB-PCU27 | 53-0027-01 | Bare board, PCU-27, 4 layer, 2 oz outer | Pin 1 is the FRAME hole at (228.4, 5). |
| HW1 | 1 | TCP-264 | 52-0264-01 | Insulating pad, TO-264, 4 kV rms, 0.35 °C/W (under Q1) | Under Q1. No pins, not in the netlist. |
| HW2 | 1 | STR-30 | 52-0030-01 | Capacitor strap, 2 x 3 cans of 30 mm (over C5 to C10) | Over C5 to C10. No pins, not in the netlist. |
| Total parts | 48 |   |   |   |   |
| Chip resistors and ceramics: the QPL stock number is a pattern (R08-F-value). The value is written in ohms with k for kilohms, for example R12-F-90.9k. |   |   |   |   |   |

**Sheet: Order, first sets**

| Order quantities, first sets |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sets to build |   |   | 20 | Change this cell and the sheet follows. No spares or attrition are included. |   |   |   |
| Our stock number | Part number | Description | Per set | Order quantity | QPL price each, \$ (at 500 units) | Extended, \$ | QPL lead time, weeks |
| 51-0004-01 | M23-4P | Panel inlet, 4 way, male, 300 V dc | 1 | 20 | 24.1 | 482 | 10 |
| 36-0138-01 | FHB-38 | Fuse holder for 10 x 38 mm, board mount, 2 pins, 600 V dc, with strap | 1 | 20 | 3.15 | 63 | 10 |
| 36-0104-01 | FDM-4 | Fuse, 4 A, 400 V dc, 10 kA dc | 1 | 20 | 5.9 | 118 | 10 |
| L05-4702-01 | CMX-4R7 | Common-mode choke, 2 x 4.7 mH, 3 A | 1 | 20 | 4.35 | 87 | 12 |
| 33-1560-01 | UFX 15E600 | Rectifier, ultrafast, 600 V 15 A | 2 | 40 | 1.66 | 66.4 | 6 |
| 35-5013-01 | 5.0SMDJ130CA | Transient suppressor, bidirectional, 130 V stand-off, 5000 W | 2 | 40 | 1.95 | 78 | 8 |
| R25-S-20 | CSX-20 | Current-sense resistor, 20 mohm, 1 %, 2 W, four-terminal | 1 | 20 | 0.86 | 17.2 | 8 |
| 32-9030-01 | NLX 90N30L | MOSFET, N, 300 V, 45 mohm, linear-mode | 1 | 20 | 21.6 | 432 | 16 |
| 31-4810-01 | HS4810 | Inrush and surge controller, 9 to 250 V | 1 | 20 | 6.85 | 137 | 14 |
| 31-0140-01 | VS140 | Voltage supervisor, 4 to 140 V, open drain | 1 | 20 | 1.92 | 38.4 | 9 |
| 27-1104-02 | ARX50-072S24 | Converter, isolated, 25 to 110 V in, 24 V 50 W | 1 | 20 | 121.75 | 2435 | 10 |
| 34-0817-02 | OCX 817W | Optocoupler, transistor, 5000 V rms, wide lead | 1 | 20 | 0.48 | 9.6 | 6 |
| 42-0225-45 | FKX-2U2-450 | Film capacitor, 2.2 µF, 450 V dc | 3 | 60 | 1.28 | 76.8 | 8 |
| C12-X-10nF | CC1206X | Ceramic capacitor, 10 nF, X7R, 25 V, 10 % | 2 | 40 | 0.09 | 3.6 | 6 |
| C12-X-22uF | CC1206X | Ceramic capacitor, 22 µF, X7R, 25 V, 10 % | 2 | 40 | 0.09 | 3.6 | 6 |
| 41-1500-16 | KLW-1500-160 | Aluminum electrolytic, 1500 µF, 160 V, -40 to +105 °C | 6 | 120 | 4.85 | 582 | 12 |
| 42-4720-20 | YCX-4N7 | Safety capacitor, Y2, 4.7 nF, 2000 V rms test | 2 | 40 | 0.27 | 10.8 | 8 |
| 41-0220-03 | KLR-220-35 | Aluminum electrolytic, 220 µF, 35 V, -55 to +105 °C, 0.04 ohm | 2 | 40 | 0.42 | 16.8 | 8 |
| R12-F-22 | RC1206F | Chip resistor, 22 ohm, 1 %, 100 ppm, 0.25 W, 200 V | 1 | 20 | 0.012 | 0.24 | 4 |
| R12-F-90.9k | RC1206F | Chip resistor, 90.9 kohm, 1 %, 100 ppm, 0.25 W, 200 V | 2 | 40 | 0.012 | 0.48 | 4 |
| R12-F-10.0k | RC1206F | Chip resistor, 10.0 kohm, 1 %, 100 ppm, 0.25 W, 200 V | 1 | 20 | 0.012 | 0.24 | 4 |
| R12-F-15.0k | RC1206F | Chip resistor, 15.0 kohm, 1 %, 100 ppm, 0.25 W, 200 V | 1 | 20 | 0.012 | 0.24 | 4 |
| R12-F-200k | RC1206F | Chip resistor, 200 kohm, 1 %, 100 ppm, 0.25 W, 200 V | 1 | 20 | 0.012 | 0.24 | 4 |
| R12-B-196k | RT1206B | Thin-film resistor, 196 kohm, 0.1 %, 25 ppm, 0.25 W, 200 V | 1 | 20 | 0.21 | 4.2 | 8 |
| R12-B-2.49k | RT1206B | Thin-film resistor, 2.49 kohm, 0.1 %, 25 ppm, 0.25 W, 200 V | 1 | 20 | 0.21 | 4.2 | 8 |
| R12-B-298k | RT1206B | Thin-film resistor, 298 kohm, 0.1 %, 25 ppm, 0.25 W, 200 V | 1 | 20 | 0.21 | 4.2 | 8 |
| R12-B-10.2k | RT1206B | Thin-film resistor, 10.2 kohm, 0.1 %, 25 ppm, 0.25 W, 200 V | 1 | 20 | 0.21 | 4.2 | 8 |
| R25-J-3.3k | RC2512J | Chip resistor, 3.3 kohm, 5 %, 1 W, 250 V | 3 | 60 | 0.06 | 3.6 | 4 |
| 51-0006-02 | M12-6S-A | Panel outlet, 6 way, female, A-coded | 1 | 20 | 11.75 | 235 | 8 |
| 53-0027-01 | PCB-PCU27 | Bare board, PCU-27, 4 layer, 2 oz outer | 1 | 20 | 38 | 760 | 5 |
| 52-0264-01 | TCP-264 | Insulating pad, TO-264, 4 kV rms, 0.35 °C/W (under Q1) | 1 | 20 | 0.95 | 19 | 4 |
| 52-0030-01 | STR-30 | Capacitor strap, 2 x 3 cans of 30 mm (over C5 to C10) | 1 | 20 | 2.4 | 48 | 6 |
|   |   | Total |   |   |   | 5741.04 | 16 |
|   |   | Cost of one set |   |   |   | 287.052 |   |
| Prices are the QPL prices at 500 units. Small-quantity prices are not in the QPL. The longest lead time in column H sets the first build date unless the part is in stock. |   |   |   |   |   |   |   |

## PCU-27\_design\_note.pdf

[Open the file](output/PCU-27_design_note.pdf) · PDF, 638 KB

```
--- page 1 of 8 ---
ALLEGHENY & TIDEWATER RAILWAY, Locomotive Electronics
PCU-27 design note. Drawing 61-8840-10 issue A
Page 1
PCU-27 design note
Design evidence to SES-410 Rev G, section 6. Circuit: drawing 61-8840-10 issue A. For design review, Monday 19
October 2026.
Prepared by
Checked by
Approved by
 
 
 
The unit meets SES-410 Rev G and KRS-ICD-0619 issue 4 by calculation, with the exceptions on this page. It rides
through 17 of the 18 survey events with the recorder at 27.6 W. The bus never falls below 37.47 V, and PWR_GOOD
opens no higher than 36.99 V. From the lowest level at which PWR_GOOD can open, the 24 V output stays in limits
for 108.2 ms. The limit is 100 ms.
1  Requirements not met, and points not closed
Not met: survey event 16 (AT 6318). The battery had three open cells and held about 20 V for 2.89 s. The engine
did not start and the battery was condemned, so I do not count this as a start. PWR_GOOD opens 0.12 s after the
voltage falls and the recorder gets its full 100 ms (bus 25.68 V or more at 100 ms, limit 25.0 V). Consequence: one
clean shutdown, about 95 s of video lost. To ride through it would take about 205 000 µF, or 137 cans. Zone A holds
six.
Not closed on paper. The data book does not give the figure needed. None of these changes the board unless the
check fails.
Point
What is known
What closes it
A
Output ripple, limit 240
mV p-p
No ripple figure for U3 in the data book. Estimate: 83 mV if
the ripple current is as large as 4.17 A p-p (section 9)
Measure on the first unit at -40, 25 and 70
°C. A cold ESR figure for KLR-220-35 from
Kelmar
B
U1 pins PG and UV
PG must pull U3 ON/OFF below 0.8 V at 1.0 mA; no
low-level voltage is given. UV sees up to 11.6 V for the fast
surge; no pin maximum is given
Halden data sheet: VOL of PG at 1 mA,
maximum voltage on UV
C
U1 current limit, speed
of response between 50
and 150 mV
Only the 150 mV comparator has a time (1 µs). After a 10
ms interruption the input can exceed 3.5 A until the limit
loop acts (section 5)
Halden data sheet, then a scope check on
the first unit
D
Conducted emission
D4 across L1 is an addition to the filter in the data book. It
is needed for clause 3.5 (section 8). Its capacitance is not
given
Emission scan with D4 fitted, then removed
E
Q1 insulation distance
The size of pad TCP-264 is not given. 8 mm is needed
round its edge
Otis to confirm the pad overhang and an
insulated clip
F
Reverse polarity, U1 pin
1
D1 can leak 0.4 mA backwards. D2 carries it. The drop of
D2 at that current is not given; U1 allows 0.3 V
Measure at -90 V, 70 °C
G
Pin marking of L1 and
RS1
The data book does not say which ends of L1 are the
starts, or which sense pin of RS1 is beside pin 1. I took 1
and 3 as starts, and 3 beside 1
Tollan and Corvane outline drawings,
before board release
H
Insulation resistance; life
of C15 and C16
No insulation figure for C13, C14, U4 or HW1. No life
figure for KLR-220-35
Insulation test at 500 V dc on each unit;
Kelmar life figure at 85 °C

--- page 2 of 8 ---
ALLEGHENY & TIDEWATER RAILWAY, Locomotive Electronics
PCU-27 design note. Drawing 61-8840-10 issue A
Page 2
2  Result against every requirement
All results are at the worst combination of input, load, temperature, tolerance and age. "Share" is result divided by
limit. For a minimum limit it is limit divided by result, so 100 % is always the edge.
Clause
Requirement
Worst-case result
Limit
Share
Sect.
SES 3.1
Full performance and cold
start, 45 to 90 V
Lowest bus 43.7 V at 45 V in; PWR_GOOD
closes at 38.8 V at most
Bus above 38.8 V
89 %
4, 5
SES 3.1
Ripple 5 V p-p, 30 to 400
Hz
U1 timer peaks at 0.77 V
Trips at 1.21 V min
63 %
6
SES 3.1
Interruption 10 ms, each
second
Bus falls to 41.96 V
36.99 V
88 %
5
SES 3.1
Reversed, -90 V for 5 min
0.4 mA flows; D1 sees 192 V; fuse stays
whole
480 V on D1
40 %
8
SES 1.2,
3.2
Cranking, survey, 17 starts
Lowest bus 37.47 V (event 13)
36.99 V
99 %
4
SES 3.2
Cranking, Table 2
Lowest bus 42.71 V
36.99 V
87 %
4
SES 3.3
Long surge 125 V, 1 s
Bus 102.2 V max; Q1 at 68 % of derated safe
area; no time-out (0.86 V)
110 V; 100 %; 1.21 V
93 %; 68 %;
71 %
7
SES 3.4
Fast surge pole to pole, 1
kV
215.7 V at U1 pin 1
224 V (80 % of 280 V)
96 %
8
SES 3.5
Fast surge pole to frame, 2
kV
2.02 kV on U3 insulation; 2.22 kV if L1
saturates
2.25 kV
90 %; 99 %
8
SES 3.6
Input current after 1 ms
2.73 A
3.5 A
78 %
5
SES 3.7
DC fuse, 3 000 A, L/R 5 ms FDM-4: 400 V dc, 10 kA, L/R 10 ms
3 000 A
30 %
8
SES 4.2
Insulation to frame, 10
Mohm
U3 above 1 Gohm. Y capacitors, U4 and pad
HW1 have no figure in the data book; together
they must exceed 10.1 Mohm. Point H
10 Mohm
-
8
SES 4.3
1 500 V rms, 1 min
Lowest rated part: U3, 1 500 V rms; C13, C14
2 000 V
1 500 V rms
100 %
8
SES 4.4
Capacitance to frame
9.4 nF; 11.3 nF if +20 %
22 nF
51 %
8
SES 4.5
8 mm supply to frame
U4 8.0 mm; C13, C14 10 mm pitch
8 mm
100 %
10
SES 2.4
Life 65 000 h
C5 to C10 above 90 000 h at 85 °C, 90 V
(data book)
65 000 h
72 %
4
ICD 2
24 V at the recorder
23.43 to 24.48 V
21.6 to 26.4 V
92 %; 93 %
9
ICD 2
Rack power to 24 V valid
3.44 s
5.0 s
69 %
5
ICD 2
Ripple and noise
Not closed, point A
240 mV p-p
-
9
ICD 3
PWR_GOOD low
0.30 V
0.4 V
75 %
9
ICD 3
PWR_GOOD high; leakage 2.92 V at the 20 µA limit; PCU leaks 2.6 µA
2.3 V; 20 µA
79 %; 13 %
9
ICD 3.1
24 V held after
PWR_GOOD opens
108.2 ms; bus 25.73 V at 100 ms
100 ms; 25.0 V
92 %; 97 %
4
3  The circuit, and what was rejected
The supply passes fuse F1, choke L1 and suppressor D3 to the series rectifier D1. U1 and Q1 then charge the bus
capacitors C5 to C10 at a limited current, and stop the bus at about 100 V in a long surge. D1 keeps the bus charge
from running back into the battery in a crank or a short. U3 makes isolated 24 V from the bus. U2 watches the bus and
drives PWR_GOOD through U4.
Choice
Used
Rejected, and why
Converter U3
ARX50-072S24:
works from 25 to 110
V
-048S24 can turn off at 43 V. Event 13 takes the bus to 37.47 V, so it would reset. -036S24
stops at 75 V continuous; the supply runs to 90 V. ARU20 gives 20 W, the load is 27.6 W,
and it may not be paralleled. NBX60 is not isolated. The recorder joins 24V RTN to its case
(ICD section 5), so NBX60 would tie battery negative to the carbody and trip the ground
relay
Where
PWR_GOOD is
sensed
On the bus
Sensing the rack voltage reports a fault at every start: all 18 records go below 36 V. The bus
level is also a direct measure of the energy left for shutdown

--- page 3 of 8 ---
ALLEGHENY & TIDEWATER RAILWAY, Locomotive Electronics
PCU-27 design note. Drawing 61-8840-10 issue A
Page 3
Choice
Used
Rejected, and why
Reverse block D1
UFX 15E600
NPX 40P25 conducts both ways when on, so the bus would discharge into the sagging
battery. SBX 10H200 and UFX 15E300 would see 318 V in a negative fast surge; their 80 %
limits are 160 and 240 V
Pass device Q1
NLX 90N30L
In the long surge, against the 1 s curve derated to 85 °C: NLX 68 %, NPX 88N30P 184 %,
SJX 47N60 591 %, NTX 86N25T over 1 900 %
Suppressor D3
5.0SMDJ130CA
110CA can break down at 113.3 V at -40 °C, inside the 125 V surge, with 0.1 ohm behind it.
150CA clamps at 256.8 V; U1 is limited to 224 V
Bus capacitors
6 x KLW-1500-160
2200 µF 160 V is 50 mm tall, zone A allows 43. 100 V types are limited to 80 V. KSG 1800
stops at -25 °C. 6 x 1000 µF takes event 13 to 32.96 V, below the PWR_GOOD level
Sense resistor
RS1
20 mohm
15 mohm allows 3.64 A, the limit is 3.5 A. 25 mohm gives the same lowest bus, but longer
recharge (0.38 s in limit, not 0.09 s, in event 11)
Coupler U4
OCX 817W
356S has 5.0 mm creepage and 139D 4.9 mm; 8 mm is needed. 139D also drops 1.0 V, the
limit is 0.4 V
Fuse F1
FDM-4
FQB-5 is 60 V dc. FSM-5 breaks 100 A, 3 000 A is needed. FDM-1 opens in about 0.2 s at
2.5 A
Output
suppressor
None
SMDJ28A clamps at 45.4 V; the recorder allows 26.4 V. It would not protect, and could fail
short
4  Bus storage, PWR_GOOD level, cranking and shutdown
Figures used
Quantity
Worst-case value
Where it comes from
Recorder load
27.6 W; then 8.0 W from 15 ms after
PWR_GOOD opens
ICD 2.1: 9.5 + 3.2 + 6.4 + 3.5 + 5.0. ICD 3.1
Converter output
27.71 W
27.6 W plus 0.10 W in the cable (section 9)
Converter efficiency
0.85 at 25 V to 0.89 at 74 V (28 W); 0.78
to 0.79 (8 W)
Data book 1, minimum over temperature, interpolated
Bus capacitance,
smallest
4 608 µF
6 x 1500 x 0.8 tolerance x 0.8 end of life x 0.8 at -40 °C (data book
6)
Bus capacitance,
largest
11 556 µF
6 x 1500 x 1.2 tolerance x 1.07 hot
Bus ESR at -40 °C
0.173 ohm
0.13 x 8 / 6
D1 drop
1.10 V
1.05 V at 2 A and -40 °C, plus 0.05 V for 2.3 A
Series resistance
0.255 ohm
L1 0.090, RS1 0.020, Q1 0.0945 (45 mohm x 2.1), F1 0.050
(assumed, no figure given)
Recharge current limit
2.277 to 2.727 A
50 mV ±8 % over 20 mohm ±1 %
Other loads on the bus
LED string: (bus - 1.0 V) / 9.405 kohm;
dividers 120 kohm; ICs 3 mA
3 x 3.3 kohm less 5 %; R7 to R10; U1 and U2 supply currents
rounded up
Survey reading
Reduced by 0.25 %
Accuracy in LE-TR-26-014 section 2
PWR_GOOD level
R9 and R10 set the falling level: 1.200 x (1 + 298/10.2) = 36.26 V. U2 is ±1.5 %. Each resistor is ±0.26 % (0.1 % plus
25 ppm over 65 °C). The level is therefore 35.53 to 36.99 V. It has to sit in a window:
• Above 35.01 V, or the bus reaches 25.0 V before the shutdown ends. Margin 0.52 V.
• Below 37.47 V, the lowest bus in any survey start, or PWR_GOOD opens falsely. Margin 0.48 V.
The window is 2.46 V wide and the tolerance takes 1.46 V of it. The level is set in the middle. With 1 % resistors the
tolerance would take 3.4 V and would not fit.
Shutdown, by hand
At 35.53 V the capacitor itself is at 35.53 + 0.90 A x 0.173 ohm = 35.69 V. Energy needed: 27.71/0.868 x 16.2 ms +
8.0/0.783 x 85 ms + 0.01 J = 0.517 + 0.868 + 0.010 = 1.395 J. The 16.2 ms is the 15 ms in the ICD plus 1.2 ms
allowed for U2, C12 and U4 to act. Energy held above 25.0 V: ½ x 4 608 µF x (35.69² - 25.07²) = 1.487 J. The
time-step run gives 25.73 V at 100 ms, and 25.0 V at 108.2 ms. Once PWR_GOOD has opened this holds whether
the source is open, shorted or sagging.

--- page 4 of 8 ---
ALLEGHENY & TIDEWATER RAILWAY, Locomotive Electronics
PCU-27 design note. Drawing 61-8840-10 issue A
Page 4
Cranking, from the survey waveforms
Model: one capacitor with ESR, fed from the recorded voltage through the diode drop and resistance above.
Constant-power load of 27.71 W throughout. I = (Vrack - 1.10 - Vc + IL x ESR) / (0.255 + ESR), held between 0 and
2.277 A. Here IL is the load on the bus. dVc/dt = (I - IL) / C. Bus = Vc + (I - IL) x ESR. Forward Euler, 10 µs step,
straight line between the 2 ms samples. A 5 µs step moves no minimum by more than 1 mV. All 75 297 samples were
used. C5 to C10 are at their -40 °C end-of-life value in every run, though the coldest record was at -22 °C.
Event
Model
Rack
min V
Bus min V at, s
Margin
V
Timer
V
Event
Model
Rack
min V
Bus min V at, s
Margin
V
Timer
V
1
GP38-2
33.58
46.29
0.810
9.30
0.21
11
SD40-2
25.87
38.02
3.508
1.03
0.45
2
GP38-2
35.49
47.02
0.800
10.03
0.19
12
SD40-2
27.32
37.82
2.457
0.83
0.46
3
SD40-2
30.93
44.73
0.822
7.73
0.29
13
GP38-2
27.45
37.47
3.976
0.48
0.49
4
SD40-2
28.25
43.11
1.252
6.12
0.34
14
GP38-2
30.87
39.97
1.812
2.98
0.44
5
ES44AC
24.89
45.94
0.759
8.95
0.24
15
SD70M
25.20
44.76
0.810
7.77
0.28
6
ES44AC
23.09
44.87
0.792
7.88
0.29
16
SD40-2
19.93
sect. 1
0.727
opens
-
7
C44-9W
21.06
43.29
0.798
6.30
0.35
17
ES44AC
28.82
47.93
0.782
10.94
0.17
8
C44-9W
22.47
42.95
0.815
5.96
0.36
18
SD70M
30.38
46.90
0.790
9.91
0.22
9
C44-9W
18.51
42.51
0.730
5.52
0.38
Table
2
SES-410 24.00
42.71
0.768
5.72
0.00
10
SD70M
26.08
44.40
0.824
7.41
0.31
Margin is the lowest bus less 36.99 V. "Timer" is the U1 timer with 11 556 µF on the bus, the worst case for it; U1 trips at 1.2125 V or
more.
Figure 1. Rack voltage as recorded, and the bus from the model. Below 25 V the model keeps the converter running; the real one
stops.
The summary table in the survey report does not show what sets the design. The deepest drop is event 9 (18.51 V),
and it leaves 5.5 V of margin. Event 13 governs. Its engine hung on compression 3.93 s into the record. The rack
stayed below 37 V for 48 ms, after 3.3 s of cranking had kept the bus from refilling above 47.5 V.

--- page 5 of 8 ---
ALLEGHENY & TIDEWATER RAILWAY, Locomotive Electronics
PCU-27 design note. Drawing 61-8840-10 issue A
Page 5
Figure 2. Left: event 13, the governing start. Right: shutdown from the lowest PWR_GOOD level.
Sensitivity of event 13. Twice the cold ESR: 37.39 V. An extra 0.5 ohm of wiring beyond what the survey saw: 37.28
V. The margin is used up at an extra 0.98 ohm. Capacitance at -22 °C (5 190 µF): 38.54 V. New parts at room
temperature: 39.1 V.
5  Start, inrush and recovery
Start. R5 = 15.0 kohm gives 7.5 mV ±15 % across RS1, so the start current is 0.310 to 0.443 A. U1 pin 9 holds U3 off
until the bus is charged; without this U3 would take about 1.2 A at 27 V and the start would never finish. Longest start,
90 V with 11 556 µF: 20 ms wait + 3.38 s charge + 40 ms converter = 3.44 s, against 5.0 s in the ICD and the 8 s limit
in U1. Q1 carries at most 40 W, 15 % of its dc safe area.
Input current. In service U1 limits at 50 mV ±8 %: at most 54 mV / 19.8 mohm = 2.73 A, 78 % of 3.5 A. C1 charges
within the first millisecond. After a 10 ms interruption at 45 V the bus is 1.8 V low and the loop is as low as 0.27 ohm,
so the current could reach 6.7 A for as long as the limit loop takes to act. The fast comparator stops anything above
7.5 A nominal within 1 µs. This is point C.
Interruption, 10 ms at 0 V every second, shorted source. D1 blocks. Lowest bus 41.96 V at 45 V in, 71.75 V at 74 V,
87.94 V at 90 V. At 45 V the margin to a false PWR_GOOD is 4.97 V. Recharge is in current limit for at most 4.9 ms in
each second.
Undervoltage. R2, R3 and R4 make U1 restart once the bus falls below 21.9 V nominal, 20.8 to 23.0 V. This is under
the 25.0 V the shutdown needs. The restart level is 25.2 V at most, so it always starts from 45 V.
6  The U1 fault timer, and why R6 is there
U1 counts time in current limit and turns everything off when its timer reaches 1.25 V. It only forgets 200 ms after the
last limiting ends. Engine ripple defeats this. D1 lets the bus charge only near each ripple peak, and the current
reaches the limit on every cycle. The timer then climbs for as long as the engine runs.
Supply, 5 V p-p ripple
Share of time in limit
With C3, C4 only
With R6 fitted
74 V, 9 000 µF, 100 Hz
17 %
Shuts down after 20 s
settles at 0.41 V
45 V, 11 556 µF, 400 Hz
30 %
Shuts down after 12 s
settles at 0.72 V
Upper bound, any ripple: load current / limit =
0.714 / 2.277 A
31.4 %
-
0.77 V, trip 1.2125 V
R6 (200 kohm) drains the timer. The bound is 12 µA x 0.314 x 203.3 kohm = 0.77 V. U1 still trips if it stays in limit: 8
µA x 196.7 kohm = 1.57 V, above the 1.2875 V highest trip level. C3 and C4 hold at least 2 x 22 x 0.9 x 0.85 = 33.7
µF. The worst start reaches 0.49 V (event 13). A long surge on top of full ripple reaches 0.86 V.
What this does not do. With a steady short on the bus the timer takes 5 to 16 s to trip, and Q1 would fail first at up to
245 W. F1 then clears the battery current. SES-410 does not ask for this case. I state it so nobody counts on the timer
to save Q1.
7  Long surge, 125 V for 1.0 s
R7 and R8 stop the bus at 1.250 x (1 + 196/2.49) = 99.6 V, 97.2 to 102.2 V with tolerance. That is above the highest
running voltage (90 V + 2.5 V of ripple), so U1 does not regulate in normal service. It is below the 110 V continuous
limit of U3. Both parts of the surge load Q1:

--- page 6 of 8 ---
ALLEGHENY & TIDEWATER RAILWAY, Locomotive Electronics
PCU-27 design note. Drawing 61-8840-10 issue A
Page 6
• Recharge. From 45 V the bus climbs at the current limit. Worst case 2.73 A into 11 556 µF: 0.27 s. Q1 starts at 80
V and 213 W, 45.8 J in all.
• Hold. For the rest of the second Q1 drops 27 V at the load current, 10 W.
Figure 3. Long surge from 45 V, highest current limit, largest bus capacitance. 10 µs step.
Current is compared with the 1 s curve at each instant, scaled by (150 - TC)/125. Case temperature starts at 85 °C
and rises to 101 °C through the 0.35 °C/W pad. The highest share is 67.5 %, 10 ms into the surge, at 80 V. This
assumes 2 J/°C of heat capacity in the tab; the data book has no figure. The result stays inside the safe area down to
0.5 J/°C, which is 1.3 g of copper. From 74 V the share is 36 %. Recovery from a flat bus to 90 V is 53 %. The five
surges are one minute apart, so Q1 averages under 1 W. F1 carries 2.73 A for 0.27 s; it is rated to carry 3.5 A for 2 s.
8  Fast surges, reverse polarity, insulation and fuse
Pole to pole (3.4). D3 at 85 °C: VBR max 159 x 1.066 = 169.5 V, slope (209 - 159)/24 x 1.066 = 2.22 ohm. I add the 1
000 V to a 90 V supply: current (1090 - 169.5)/(42 + 2.22) = 20.8 A, 16 % of the 128 A rating (limit 80 %). Clamp
voltage 215.7 V. Breakdown at -40 °C is 133.7 V or more, so D3 does not conduct in the 125 V surge.
• U1 pin 1: 215.7 of 280 V = 77 %. Q1, bus empty during start-up: 215.7 of 300 V = 72 %. Both limits are 80 %.
• D1, negative surge with the bus at its highest: 215.7 + 102.2 = 317.9 of 600 V = 53 %.
• Q1 turns off within 1 µs and the bus carries the load. At 45 V in, the bus lasts 39 ms before PWR_GOOD would
open. The surge is over in about 0.1 ms.
• D3 is after L1. If it were before, the leakage of L1 would ring with C1 above the clamp voltage.
Pole to frame (3.5). The data book filter (L1, and 4.7 nF from each pole to CASE) is a resonant circuit, 4.7 mH with
9.4 nF. A 2 kV surge through it rings to 3.43 kV on U3, which is tested at 2.25 kV. D4 across one winding of L1 stops
the ringing. With D4 the peak is 2.02 kV, with the pole already 90 V from frame. If L1 saturates, the worst inductance
is 0.05 mH and the peak is 2.22 kV. Model: 1.2/50 wave, 42 ohm, 0.5 µF, L1 from 0.02 to 4.7 mH, 7.5 to 11.3 nF, 1 ns
step. D4 carries up to 17.5 A, 14 % of its rating. It joins two points on the same pole, so it is not a suppressor to frame.
I used the same part as D3: a lower-voltage part of the same size fitted in the wrong place would conduct in the long
surge.
Reversed polarity. D3 stands off 130 V. D1 blocks 90 V, plus at most 102 V left on the bus. Its leakage is 0.4 mA at
most. Without D2 that current could charge the bus to about -26 V in 5 minutes (0.4 mA x 300 s / 4 608 µF). D2 takes
it instead.
Insulation. U3 1 500 V rms, U4 5 000, C13 and C14 2 000, pad HW1 4 000. No part joins a supply pole to frame
except C13 and C14: 9.4 nF. Fuse. F1 carries 1.25 A rms at 45 V with ripple, 31 % of 4 A (limit 60 %). Rating 400 V
dc and 10 kA at L/R 10 ms, against 90 V and 3 000 A at 5 ms.
9  Output and PWR_GOOD
24 V at the recorder. U3 gives 23.52 to 24.48 V. The cable is 3 m of 18 AWG, two cores each way: 20.95 mohm/m x
1.20 at 70 °C x 3 m = 75 mohm for the loop. At 1.18 A this loses 0.09 V. Lowest voltage 23.43 V, limit 21.6 V. U3 runs
at 55 % of 50 W. Capacitance on its output is 350 to 930 µF with the recorder, inside the 100 to 2 200 µF it needs. No
ceramic is fitted on 24 V: the only type on the QPL is 25 V, which is 15 V after derating.
Ripple (point A). The largest ripple current a converter of this kind can have at full load without stopping between
cycles is twice its output: 2 x 2.08 A = 4.17 A p-p. Through C15 and C16 in parallel (20 mohm) that is 83 mV. This is

--- page 7 of 8 ---
ALLEGHENY & TIDEWATER RAILWAY, Locomotive Electronics
PCU-27 design note. Drawing 61-8840-10 issue A
Page 7
an estimate, not evidence. The ESR could rise 2.9 times before it reached 240 mV.
PWR_GOOD low. The recorder pulls up with at most (3.465 - 0.3)/9.5 kohm = 0.333 mA. The LED gets at least
(35.53 - 1.4 - 0.5)/10.4 kohm = 3.23 mA. Lowest CTR is 80 % x 0.70 = 56 %, and a third of that gives 0.604 mA. This
is 1.81 times the need, so U4 may lose 44 % of its CTR with age and still hold 0.30 V. High. Leakage 1 µA in U4, plus
1 µA from U2 through the LED at 160 %: 2.6 µA. A broken wire or a dead PCU also reads as failing.
10  Fit on the board, 61-8840-02 issue B
Figure 4. Trial placement of the large parts, to scale. It shows that they fit; it is not the layout. R, C2, C3, C4 and C12 go in zone B.
• Zone A: six 30 mm cans at 2 mm spacing take 94 x 62 mm of 96 x 64 mm. Height 40 + 2 = 42 mm of 45.
• Zones B and C: the tallest parts are XF1, L1, C1, C11 and C17. 19 + 2 = 21 mm of 22. U3 is 14.7 mm.
• C13 and C14 must cross the 8 mm barrier. The drawing note names only the converter and coupler. 10 mm pitch
leaves 8 mm with pads up to 2 mm. Otis to agree.
• Heat inside at full load is about 5.5 W: U3 3.8, D1 0.8, LED string up to 0.9, the rest 0.6 W (not all at one supply
voltage). Clause 2.2 assumes 10 W.

--- page 8 of 8 ---
ALLEGHENY & TIDEWATER RAILWAY, Locomotive Electronics
PCU-27 design note. Drawing 61-8840-10 issue A
Page 8
11  Stress on every part, SES-410 Table 3
Resistor ratings are at 70 °C. I scaled them to 82 % at 85 °C, on a straight line to zero at 155 °C (assumed).
Part
Why this value
Highest stress
Rating
Share
Limit
F1, XF1
Section 3
1.25 A rms
4 A
31 %
60 %
L1
Data book filter
1.25 A rms; 2.73 A for under 1 s
at a time
3 A
42 %; 91 %
100 %
D1
Reverse block
317.9 V
600 V
53 %
80 %
D2
Same type as D1
215.7 V
600 V
36 %
80 %
D3; D4
Section 8
20.8 A; 17.5 A, 8/20 µs
128 A
16 %; 14 %
80 %
Q1
Section 7
215.7 V; 67.5 % of derated safe
area
300 V
72 %; 68 %
80 %; 100
%
U1 pin 1
Section 8
215.7 V
280 V
77 %
80 %
U2 pins 1, 6
Highest bus
102.2 V
140 V
73 %
80 %
U3
Section 3
102.2 V; 27.7 W
110 V; 50 W
93 %; 55 %
100 %
U4 LED
R11 to R13
10.8 mA at 102.2 V; 9.5 mA at 90
V
50 mA
22 %; 19 %
50 %
C1, C11
2.2 µF: C11 is the data book
minimum, C1 slows the surge at
U1
92.5 V
450 V
21 %
60 %
C17
High-frequency bypass at J2
24.5 V
450 V
5 %
60 %
C5 to C10
Section 4
92.5 V
160 V
58 %
80 %
C2; C12
10 nF: 95 µs and 99 µs filters
4.8 V; 3.1 V
25 V
19 %; 12 %
60 %
C3, C4
Section 6
0.77 V
25 V
3 %
60 %
C13, C14
Data book filter
1 500 V rms test
2 000 V rms
75 %
100 %
C15, C16
Holds above 100 µF at U3 with no
recorder
24.5 V
35 V
70 %
80 %
RS1
Section 3
1.25 A rms: 0.03 W
2 W x 0.82
2 %
50 %
R1
U1 asks for 10 to 47 ohm
Gate current only, 60 µA
0.205 W
under 1 %
50 %
R2, R3
Section 5. Two in series for the fast
surge
102 V peak; 20 mW
200 V; 0.205 W
51 %; 10 %
80 %; 50 %
R4, R5, R6
Sections 5 and 6
Under 11.7 V; under 3 mW
200 V; 0.205 W
6 %; 2 %
80 %; 50 %
R7
Section 7
100.9 V; 40 mW at 90 V
200 V; 0.205 W
50 %; 20 %
80 %; 50 %
R9
Section 4
98.8 V; 25 mW at 90 V
200 V; 0.205 W
49 %; 12 %
80 %; 50 %
R8, R10
Sections 7 and 4
Under 3.5 V; under 1 mW
200 V; 0.205 W
2 %; 1 %
80 %; 50 %
R11 to R13
9.9 kohm in all: above 3 mA at
35.53 V. Three share the heat
34 V; 0.281 W at 90 V
250 V; 0.82 W
14 %; 34 %
80 %; 50 %
```

## PCU-27\_netlist.csv

[Open the file](output/PCU-27_netlist.csv) · CSV table, 2 KB

| net | refdes | pin |
|---|---|---|
| SUP\_BATT\_P | F1 | 1 |
| SUP\_BATT\_P | J1 | 1 |
| SUP\_BATT\_P | XF1 | 1 |
| SUP\_BATT\_N | J1 | 2 |
| SUP\_BATT\_N | L1 | 3 |
| SUP\_FUSED | D4 | 1 |
| SUP\_FUSED | F1 | 2 |
| SUP\_FUSED | L1 | 1 |
| SUP\_FUSED | XF1 | 2 |
| SUP\_FILT\_P | D1 | 1 |
| SUP\_FILT\_P | D3 | 1 |
| SUP\_FILT\_P | D4 | 2 |
| SUP\_FILT\_P | L1 | 2 |
| SUP\_RTN | C1 | 2 |
| SUP\_RTN | C2 | 2 |
| SUP\_RTN | C3 | 2 |
| SUP\_RTN | C4 | 2 |
| SUP\_RTN | C5 | 2 |
| SUP\_RTN | C6 | 2 |
| SUP\_RTN | C7 | 2 |
| SUP\_RTN | C8 | 2 |
| SUP\_RTN | C9 | 2 |
| SUP\_RTN | C10 | 2 |
| SUP\_RTN | C11 | 2 |
| SUP\_RTN | C12 | 2 |
| SUP\_RTN | C14 | 1 |
| SUP\_RTN | D2 | 1 |
| SUP\_RTN | D3 | 2 |
| SUP\_RTN | L1 | 4 |
| SUP\_RTN | R4 | 2 |
| SUP\_RTN | R5 | 2 |
| SUP\_RTN | R6 | 2 |
| SUP\_RTN | R8 | 2 |
| SUP\_RTN | R10 | 2 |
| SUP\_RTN | U1 | 12 |
| SUP\_RTN | U2 | 2 |
| SUP\_RTN | U3 | 2 |
| SUP\_VIN | C1 | 1 |
| SUP\_VIN | D1 | 2 |
| SUP\_VIN | D2 | 2 |
| SUP\_VIN | R2 | 1 |
| SUP\_VIN | RS1 | 1 |
| SUP\_KELVIN\_P | RS1 | 3 |
| SUP\_KELVIN\_P | U1 | 1 |
| SUP\_KELVIN\_N | RS1 | 4 |
| SUP\_KELVIN\_N | U1 | 3 |
| SUP\_DRAIN | Q1 | 2 |
| SUP\_DRAIN | RS1 | 2 |
| SUP\_GATE | Q1 | 1 |
| SUP\_GATE | R1 | 1 |
| SUP\_GATE\_DRV | R1 | 2 |
| SUP\_GATE\_DRV | U1 | 5 |
| SUP\_BUS | C5 | 1 |
| SUP\_BUS | C6 | 1 |
| SUP\_BUS | C7 | 1 |
| SUP\_BUS | C8 | 1 |
| SUP\_BUS | C9 | 1 |
| SUP\_BUS | C10 | 1 |
| SUP\_BUS | C11 | 1 |

… (68 more rows in the original file)

## PCU-27\_schematic.pdf

[Open the file](output/PCU-27_schematic.pdf) · PDF, 84 KB

```
--- page 1 of 3 ---
ALLEGHENY & TIDEWATER RAILWAY
Locomotive Electronics Design, Norfolk VA
TITLE
Supply input, inrush and surge control, bus storage
UNIT
PCU-27 power conditioning unit
DRAWING No.
61-8840-10
ISSUE
A
SHEET
1 of 3
SIZE
17 x 11
DRAWN / DATE
CHECKED / DATE
APPROVED
DATE
PCU-27   61-8840-10 issue A   Supply input, inrush and surge control, bus storage
BATT+
1
BATT-
2
n.c.
3
FRAME
4
J1
M23-4P
300 V dc
SUP_BATT_P
1
2
F1  FDM-4
4 A, 400 V dc, 10 kA dc
in holder XF1  FHB-38
600 V dc; same pin numbers
SUP_FUSED
1
2
3
4
L1
CMX-4R7
2 x 4.7 mH, 3 A
dots: start of winding
A = 1-2, B = 3-4
1
2
D4
5.0SMDJ130CA
130 V stand-off, bidir.
SUP_BATT_N
SUP_FILT_P
1
2
D3
5.0SMDJ130CA
130 V stand-off, bidir.
1 A
2 K
D1
UFX 15E600
600 V, 15 A
SUP_VIN
SUP_RTN
1 A
2 KD2
UFX 15E600
600 V, 15 A
1
2
C1
2.2 µF
450 V dc film
1
2
R2
90.9 kΩ 1 %
1
2
R3
90.9 kΩ 1 %
SUP_UV_MID
1
2
R4
10.0 kΩ 1 %
SUP_UV
1
2
C2
10 nF
25 V X7R
1
2
3
4
RS1
20 mΩ, 1 %
2 W, 4-terminal
VIN
1
SNS
3
GATE
5
OUT
6
UV
14
FB
8
PG
9
TMR
10
SS
11
GND
12
NC
2
NC
4
NC
7
NC
13
NC
15
NC
16
U1
HS4810
inrush and surge controller, 9 to 250 V
SUP_KELVIN_P
SUP_KELVIN_N
SUP_DRAIN
2 D (tab)
3 S
1 G
Q1
NLX 90N30L
300 V, linear-mode
wall mount on pad HW1
1
2
R1
22 Ω 1 %
SUP_GATE
SUP_GATE_DRV
SUP_BUS
1
2
R7
196 kΩ 0.1 %
SUP_FB
1
2
R8
2.49 kΩ 0.1 %
SUP_CONV_EN
to sheet 2
1
2
R5
15.0 kΩ 1 %
SUP_SS
1
2
C3
22 µF
25 V X7R
SUP_TMR
1
2
C4
22 µF
25 V X7R
1
2
R6
200 kΩ 1 %
+
1
2
C5
+
1
2
C6
+
1
2
C7
+
1
2
C8
+
1
2
C9
+
1
2
C10
C5 to C10
each KLW-1500-160
1500 µF, 160 V; total 9000 µF
strap HW2 over all six
to sh. 2
to sh. 2
FRAME
J1 pin 4 wire goes to the
FRAME hole PCB1 pin 1 (see sheet 3, note 5)
NOTES, SHEET 1
1.  Net names on wires are the names in PCU-27_netlist.csv. A dot is a connection; wires which cross without a dot are not connected.
2.  SUP_ nets are on the 74 V supply side. OUT_ nets and FRAME are on the output and frame side. Keep 8 mm between the two groups.
3.  SUP_RTN is the local return after L1. It is not the same net as SUP_BATT_N, OUT_24V_RTN or FRAME.
4.  Run SUP_KELVIN_P and SUP_KELVIN_N as a pair direct from RS1 pins 3 and 4 to U1 pins 1 and 3. Join them to nothing else.
      RS1 pin 3 is the sense pin beside current pin 1; pin 4 is the sense pin beside current pin 2.
5.  D3 sits across SUP_FILT_P and SUP_RTN, after L1, with the shortest loop to D1, C1 and U1 pin 12.
6.  D4 is across winding A of L1. It is not connected to FRAME.
7.  R6 is needed: it stops U1 timing out on engine ripple (design note section 6). Do not leave it out.
8.  Red cross: pin left open, listed on net NC.

--- page 2 of 3 ---
ALLEGHENY & TIDEWATER RAILWAY
Locomotive Electronics Design, Norfolk VA
TITLE
Bus monitor, PWR_GOOD, converter and output
UNIT
PCU-27 power conditioning unit
DRAWING No.
61-8840-10
ISSUE
A
SHEET
2 of 3
SIZE
17 x 11
DRAWN / DATE
CHECKED / DATE
APPROVED
DATE
PCU-27   61-8840-10 issue A   Bus monitor, PWR_GOOD, converter and output
SUP_BUS
SUP_RTN
from sheet 1
from sheet 1
1
2
R9
298 kΩ 0.1 %
1
2
R10
10.2 kΩ 0.1 %
SUP_BUS_SENSE
1
2
C12
10 nF
25 V X7R
SENSE
3
VDD
6
GND
2
PFO
1
CT
4
NC
5
U2
VS140
4 to 140 V
1
2
R11
3.3 kΩ 5 %
1 W, 250 V
1
2
R12
3.3 kΩ 5 %
1 W, 250 V
1
2
R13
3.3 kΩ 5 %
1 W, 250 V
SUP_LED_1
SUP_LED_2
SUP_LED_A
SUP_LED_K
A
1
K
2
C
4
E
3
U4
OCX 817W
5000 V rms, 8 mm
+VIN
1
ON/OFF
3
-VIN
2
+VOUT
4
TRIM
6
-VOUT
5
CASE
7
U3
ARX50-072S24
25 to 110 V in, 24 V 50 W
isolated, baseplate to wall
SUP_CONV_EN
from sheet 1, U1 pin 9
1
2
C11
2.2 µF
450 V dc film
within 15 mm of
U3 pins 1 and 2
1
2
1
2
C13   4.7 nF Y2
C14   4.7 nF Y2
2000 V rms test
2000 V rms test
FRAME
OUT_24V
OUT_24V_RTN
+
1
2
C15
220 µF
35 V, 0.04 Ω
+
1
2
C16
220 µF
35 V, 0.04 Ω
1
2
C17
2.2 µF
450 V dc film
24V
1
24V
2
24V RTN
3
24V RTN
4
PWR_GOOD
5
SHIELD
6
J2
M12-6S-A
6 way, A-coded
OUT_PWR_GOOD
OUT_24V_RTN
PCB1 pin 1
FRAME hole (228.4, 5)
1
also J1 pin 4, sheet 1
SUPPLY SIDE
OUTPUT AND FRAME SIDE
8 mm barrier
NOTES, SHEET 2
1.  OUT_24V_RTN is not joined to FRAME inside the PCU. The LDVR-6 joins them (KRS-ICD-0619, section 5).
2.  PWR_GOOD: U4 on = line low = power good. Bus below 35.53 to 36.99 V = U2 off = U4 off = line open = power failing.
3.  U3 pin 3 (ON/OFF) is held low by U1 pin 9 until the bus is charged. U3 pin 6 (TRIM) open gives 24.0 V.
4.  C13 and C14 cross the barrier. Leads are at 10 mm pitch; keep 8 mm between their pads.
5.  U2 pin 4 (CT) open gives 20 µs response.
6.  C15 and C16: pin 1 is positive. C17 goes at the J2 wire pads.
7.  J1 and J2 are panel connectors wired to board pads. Pad numbers are the connector pin numbers.

--- page 3 of 3 ---
ALLEGHENY & TIDEWATER RAILWAY
Locomotive Electronics Design, Norfolk VA
TITLE
Parts table and notes for layout
UNIT
PCU-27 power conditioning unit
DRAWING No.
61-8840-10
ISSUE
A
SHEET
3 of 3
SIZE
17 x 11
DRAWN / DATE
CHECKED / DATE
APPROVED
DATE
PCU-27   61-8840-10 issue A   Parts table and notes for layout
Designator
Part number
Our stock no.
Value or type
Rating
Package or size
Polarity / pin 1
J1
M23-4P
51-0004-01
M23-4P
300 V dc
Panel
1 BATT+, 2 BATT-, 3 n.c., 4 FRAME
XF1
FHB-38
36-0138-01
FHB-38
600 V dc
59 x 17 x 19 mm
1 supply, 2 load
F1
FDM-4
36-0104-01
FDM-4
4 A, 400 V dc, 10 kA dc
10 x 38 mm, in XF1
clips into XF1, no pads
L1
CMX-4R7
L05-4702-01
CMX-4R7
2 x 4.7 mH, 3 A
28 x 22 x 19 mm
1-2 winding A, 3-4 winding B
D1, D2
UFX 15E600
33-1560-01
UFX 15E600
600 V, 15 A
TO-263
1 anode, 2 cathode (tab)
D3, D4
5.0SMDJ130CA
35-5013-01
5.0SMDJ130CA
130 V stand-off, bidir.
DO-214AB
either way round
RS1
CSX-20
R25-S-20
20 mΩ, 1 %
2 W, 4-terminal
2512
1, 2 current; 3, 4 sense
Q1
NLX 90N30L
32-9030-01
NLX 90N30L
300 V, linear-mode
TO-264
1 G, 2 D (tab), 3 S
U1
HS4810
31-4810-01
HS4810
9 to 250 V
SO-16W HV
data book section 2
U2
VS140
31-0140-01
VS140
4 to 140 V
SOT-23-6
data book section 3
U3
ARX50-072S24
27-1104-02
ARX50-072S24
25-110 V in, 24 V 50 W
Half brick
data book section 1
U4
OCX 817W
34-0817-02
OCX 817W
5000 V rms, 8 mm
DIP-4 wide
1 A, 2 K, 3 E, 4 C
C1, C11, C17
FKX-2U2-450
42-0225-45
2.2 µF
450 V dc film
26.5 x 11 x 19 mm
C2, C12
CC1206X
C12-X-10nF
10 nF
25 V X7R
1206
C3, C4
CC1206X
C12-X-22uF
22 µF
25 V X7R
1206
C5 to C10
KLW-1500-160
41-1500-16
1500 µF
160 V
Snap-in, 30 x 40 mm
1 positive, 2 negative
C13, C14
YCX-4N7
42-4720-20
4.7 nF Y2
2000 V rms test
Disc, 10 mm pitch
C15, C16
KLR-220-35
41-0220-03
220 µF
35 V, 0.04 Ω
Radial, 10 x 16 mm
1 positive, 2 negative
R1
RC1206F
R12-F-22
22 Ω 1 %
0.25 W, 200 V
1206
R2, R3
RC1206F
R12-F-90.9k
90.9 kΩ 1 %
0.25 W, 200 V
1206
R4
RC1206F
R12-F-10.0k
10.0 kΩ 1 %
0.25 W, 200 V
1206
R5
RC1206F
R12-F-15.0k
15.0 kΩ 1 %
0.25 W, 200 V
1206
R6
RC1206F
R12-F-200k
200 kΩ 1 %
0.25 W, 200 V
1206
R7
RT1206B
R12-B-196k
196 kΩ 0.1 %
0.25 W, 200 V
1206
R8
RT1206B
R12-B-2.49k
2.49 kΩ 0.1 %
0.25 W, 200 V
1206
R9
RT1206B
R12-B-298k
298 kΩ 0.1 %
0.25 W, 200 V
1206
R10
RT1206B
R12-B-10.2k
10.2 kΩ 0.1 %
0.25 W, 200 V
1206
R11, R12, R13
RC2512J
R25-J-3.3k
3.3 kΩ 5 %
1 W, 250 V
2512
J2
M12-6S-A
51-0006-02
M12-6S-A
6 way, A-coded
Panel
1, 2 24V; 3, 4 RTN; 5 PWR_GOOD; 6 SHIELD
PCB1
PCB-PCU27
53-0027-01
PCB-PCU27
4 layer, 2 oz outer
233.4 x 160 mm
1 = FRAME hole at (228.4, 5)
HW1
TCP-264
52-0264-01
TCP-264
4 kV rms
TO-264
no electrical pin
HW2
STR-30
52-0030-01
STR-30
2 x 3 cans, 30 mm
2 x 3 cans
no electrical pin
NOTES FOR LAYOUT
1.  Net classes for the 8 mm rule (SES-410 clause 4.5):
      class SUPPLY = every net which starts SUP_
      class OUTPUT = every net which starts OUT_, and FRAME
      8 mm on the board and through air between the two classes.
2.  Parts across the barrier at x = 166 to 174: U3, U4, C13, C14.
3.  Zone A (45 high): C5 to C10, 2 rows of 3, 32 mm pitch, strap
      HW2. Nothing else fits. No solder-side parts under them.
4.  Wall strip: Q1 only, on pad HW1. Its tab is SUP_DRAIN and the
      wall is FRAME. Use an insulated clip. Keep 8 mm over the surface
      from tab and leads to the wall, round the edge of the pad.
5.  FRAME meets the housing at hole (228.4, 5) only. Run the J1
      pin 4 wire to this hole, not to a pad on the supply side.
6.  Fuse F1 is in the netlist so the circuit is complete. It has no
      pads of its own. Place XF1 only.
7.  C1 across SUP_VIN and SUP_RTN beside D1 and RS1.
      C11 within 15 mm of U3 pins 1 and 2.
8.  High current (2.73 A for up to 1 s, 1.25 A rms continuous): nets
      SUP_BATT_P, SUP_BATT_N, SUP_FUSED, SUP_FILT_P, SUP_VIN,
      SUP_DRAIN, SUP_BUS, SUP_RTN. Surge loop J1-L1-D3: 21 A, 50 µs.
9.  R9, R10, C12 beside U2. R7, R8 beside U1. R2, R3, R4, C2 beside U1.
      Keep SUP_BUS_SENSE, SUP_FB, SUP_UV and SUP_TMR off the U3 area.
10. D1: 0.8 W continuous. R11, R12, R13: 0.28 W each. Give copper.
11. Over 15 g or over 25 mm tall (SES-410 clause 2.3): C5 to C10 are
      strapped by HW2, F1 by the strap on XF1. Bond L1. U3 is screwed
      to the wall. Q1 is clamped.
12. Heights on the component side with 2 mm stand-off: C5 to C10 42;
      XF1, L1, C1, C11, C17 21; C15, C16 18; U3 14.7.
```
