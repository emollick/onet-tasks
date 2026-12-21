# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 4417-BOM-001\_revA.csv

[Open the file](inputs/4417-BOM-001_revA.csv) · CSV table, 2 KB

| Item | RefDes | Qty | Value / Part No | Description | Package | Mfr | Note |
|---|---|---|---|---|---|---|---|
| 1 | U1 | 1 | LM317HVT | Regulator, adjustable, high voltage | TO-220 | TI | Vertical, no heatsink |
| 2 | U2,U3 | 2 | LM2903D | Comparator, dual | SO-8 | onsemi |   |
| 3 | VR1 | 1 | LM4040DIM3-2.5 | Shunt reference 2.5 V 1 % | SOT-23 | TI |   |
| 4 | OK101,OK201,OK301,OK401 | 4 | TLP785(GR) | Optocoupler, transistor output | DIP-4 | Toshiba |   |
| 5 | Q101,Q201,Q301,Q401 | 4 | 2N7002 | MOSFET N-ch | SOT-23 | Nexperia |   |
| 6 | D101,D102,D201,D202,D301,D302,D401,D402 | 8 | BAV99 | Diode, dual series | SOT-23 | Nexperia |   |
| 7 | D1 | 1 | S1M | Rectifier 1 A 1000 V | SMA | Vishay |   |
| 8 | D2 | 1 | SMBJ48A | TVS 48 V unidirectional | SMB | Littelfuse |   |
| 9 | DS1 | 1 | GRN 2.0 V | LED green | T-1 right angle | Kingbright | Front edge |
| 10 | R101,R201,R301,R401 | 4 | 10.0k | Resistor 1 % 0.1 W | 0603 | Yageo |   |
| 11 | R102,R202,R302,R402 | 4 | 150k | Resistor 1 % 0.1 W | 0603 | Yageo |   |
| 12 | R103,R203,R303,R403 | 4 | 4.70k | Resistor 1 % 0.1 W | 0603 | Yageo |   |
| 13 | R104,R204,R304,R404 | 4 | 750 | Resistor 1 % 0.1 W | 0603 | Yageo |   |
| 14 | R1 | 1 | 240 | Resistor 1 % 0.1 W | 0603 | Yageo |   |
| 15 | R2 | 1 | 720 | Resistor 1 % 0.1 W | 0603 | Yageo |   |
| 16 | R3 | 1 | 1.00k | Resistor 1 % 0.1 W | 0603 | Yageo |   |
| 17 | R4 | 1 | 470 | Resistor 1 % 0.1 W | 0603 | Yageo |   |
| 18 | C1 | 1 | 10uF | Capacitor alum electrolytic 100 V 105C | Radial 8 mm | Nichicon |   |
| 19 | C2 | 1 | 0.1uF | Capacitor X7R 100 V | 0805 | Kemet |   |
| 20 | C3 | 1 | 10uF | Capacitor tantalum 16 V | B case | Kemet |   |
| 21 | C4 | 1 | 1uF | Capacitor X7R 25 V | 0603 | Murata |   |
| 22 | C5,C6 | 2 | 0.1uF | Capacitor X7R 50 V | 0603 | Murata |   |
| 23 | C101,C201,C301,C401 | 4 | 4.7nF | Capacitor C0G 50 V | 0603 | Murata |   |
| 24 | TP1,TP2 | 2 | 5000 | Test point loop | TH | Keystone |   |
| 25 | PCB | 1 | 4417-PCB-001 | Board, 2 layer FR-4, gold edge | 22 pos | TBD | Not released |

## 4417-CALC-001\_revA\_design\_calcs.xlsx

[Open the file](inputs/4417-CALC-001_revA_design_calcs.xlsx) · Excel workbook, 11 KB

**Sheet: Calcs**

| 4417-CALC-001 Rev A   ASC-2 design calculations |   |   |   |   |
|---|---|---|---|---|
| T. Kowalski   2026-07-06   Schematic 4417-SCH-001 Rev A   Blue = input, black = calculated |   |   |   |   |
| A. Tooth frequency |   |   |   |   |
| Line | Quantity | Value | Unit | Source / working |
| A1 | Wheel diameter | 622 | mm | Average of 660 and 584 |
| A2 | Teeth | 110 |   | IRD 3 |
| A3 | Low speed | 3 | km/h | IRD 5.1 |
| A4 | High speed | 90 | km/h | IRD 5.1 |
| A5 | Frequency, low | 46.9106 | Hz | v / (pi D) x teeth |
| A6 | Frequency, high | 1407.32 | Hz |   |
| B. Input threshold |   |   |   |   |
| Line | Quantity | Value | Unit | Source / working |
| B1 | R101 | 10000 | ohm |   |
| B2 | R102 (feedback) | 150000 | ohm |   |
| B3 | R103 (pull-up) | 4700 | ohm |   |
| B4 | VREF | 2.5 | V | VR1 |
| B5 | Supply | 5 | V |   |
| B6 | U2 output LOW | 0.12 | V | Light load |
| B7 | Rising threshold | 158.667 | mV | (VREF - VOL) x R101 / R102 |
| B8 | Falling threshold | -161.603 | mV | (5 - VREF) x R101 / (R102 + R103) |
| B9 | Smallest signal at low speed | 328.374 | mV pk | IRD 5.2, 7.0 mV/Hz |
| B10 | Signal / threshold | 2.032 |   | Need 1.25. OK |
| B11 | Noise / threshold margin | 1.5867 |   | IRD 5.3, 100 mV. OK |
| C. Input clamp and filter |   |   |   |   |
| Line | Quantity | Value | Unit | Source / working |
| C1 | Largest signal at high speed | 42.2196 | V pk | IRD 5.2, 30 mV/Hz |
| C2 | Clamp voltage, two diodes | 1.3 | V | BAV99 end to end |
| C3 | Peak clamp current | 4.092 | mA | BAV99 is good for 200 mA. OK |
| C4 | C101 | 4.7 | nF |   |
| C5 | Filter corner | 3386.28 | Hz | Above 1.4 kHz. OK |
| D. Speed output |   |   |   |   |
| Line | Quantity | Value | Unit | Source / working |
| D1 | R104 | 750 | ohm |   |
| D2 | LED forward voltage | 1.15 | V | Typical |
| D3 | LED current | 5.0667 | mA | Q101 drop 0.05 V |
| D4 | CTR, GR rank minimum | 1 |   | CDS-4417, 100 % at 5 mA |
| D5 | Collector current available | 5.0667 | mA |   |
| D6 | Receiver pull-up | 3300 | ohm | IRD 6 |
| D7 | Load current | 4.5455 | mA |   |
| D8 | Available / load | 1.1147 |   | Above 1. OK |
| E. Card supply |   |   |   |   |
| Line | Quantity | Value | Unit | Source / working |
| E1 | Fixed load: U2, U3, VR1, DS1, R1/R2 | 16.0913 | mA | 2 x 1.0, 2.5, 6.4, 5.2 |
| E2 | Four LEDs, running, LOW half the time | 10.1333 | mA |   |
| E3 | Four pull-ups, other half | 2.1277 | mA |   |
| E4 | Card current | 28.3523 | mA | IRD 4.4 limit 150 mA. OK |
| E5 | B+ | 37.5 | V | Nominal |
| E6 | U1 dissipation | 0.9016 | W | D1 drop 0.7 V |
| E7 | U1 junction to ambient | 50 | C/W | TO-220, no heatsink |
| E8 | Card air | 70 | C | IRD 4.5 |
| E9 | U1 junction temperature | 115.08 | C | LM317HV is rated 125 C. OK |
| F. Supply protection |   |   |   |   |
| Line | Quantity | Value | Unit | Source / working |
| F1 | D2 standoff | 48 | V | Above 45 V maximum B+. OK |
| F2 | U1 input to output at 45 V | 39.3 | V | LM317HV is rated 60 V. OK |
| F3 | Transient, IRD 4.2 | 100 | V pk | Clamped by D2. OK |
| F4 | Reverse supply | 45 | V | Blocked by D1, 1000 V. OK |

**Sheet: Compliance**

| Compliance with IRD-4417 Rev B (designer) |   |   |   |
|---|---|---|---|
| IRD ref | Subject | Status | Evidence |
| 4.1 | Supply 24 to 45 V | Meets | Bench test 6 |
| 4.2 | 100 V transient | Meets | Calc F3. Not tested, no surge generator |
| 4.3 | Reverse supply | Meets | Calc F4, bench test 8 |
| 4.4 | 150 mA maximum | Meets | Calc E4, bench test 6 |
| 4.5 | -25 to +70 C | Meets | Calc E9, bench tests 1, 4 and 5 |
| 5.1 | One pulse per tooth, 3 to 90 km/h | Meets | Bench tests 2 and 3 |
| 5.2 | Sensor gap range | Meets | Calc B10 and C3, bench tests 2 and 3 |
| 5.3 | Standing noise | Meets | Calc B11, bench test 5 |
| 5.4 | Input load | Meets | R101 |
| 6.1 | Output LOW 1.5 V, leakage | Meets | Calc D8, bench test 4 |
| 6.2 | Polarity | Meets | Bench test 2 |
| 6.3 | LOW 40 to 60 % | Meets | Bench tests 2 and 3 |
| 6.4 | Open with no supply | Meets | LED off |
| 6.5 | Isolation | Meets | Bench test 9 |
| 7 | Pinout | Meets | Schematic sheet 1 |

## 4417-SCH-001\_revA\_schematic.pdf

[Open the file](inputs/4417-SCH-001_revA_schematic.pdf) · PDF, 54 KB

```
--- page 1 of 2 ---
TACONY TRANSIT ELECTRONICS, INC.
Philadelphia, PA
ASC-2 AXLE SPEED CONDITIONER CARD
POWER SUPPLY, REFERENCE, CARD EDGE
DWG NO.
4417-SCH-001
DRAWN
T. Kowalski  2026-07-02
CHECKED
REV / SHEET
A   /   1 of 2
J1  22-POSITION CARD EDGE
1
BPLUS
2
BPLUS
3
B-
4
B-
5
CHASSIS
6
CH1_SNS+
7
CH1_SNS-
8
CH2_SNS+
9
CH2_SNS-
10
CH3_SNS+
11
CH3_SNS-
12
CH4_SNS+
13
CH4_SNS-
14
N/C
15
SPD_OUT1
16
SPD_OUT2
17
SPD_OUT3
18
SPD_OUT4
19
COM_L
20
COM_L
21
KEY
22
CHASSIS
CARD SUPPLY
BPLUS
D1
S1M
B-
D2
SMBJ48A
+
C1
10uF 100V
B-
C2
0.1uF 100V
B-
U1
LM317HVT (TO-220)
IN
OUT
ADJ
R1
240
R2
720
B-
+
C3
10uF 16V
B-
R4
470
DS1
GRN
B-
CARD PWR
TP1
+5V
MIDPOINT REFERENCE
+5V
R3
1.00k
B-
VR1
LM4040DIM3-2.5
C4
1uF 25V
B-
VREF_2V5
TP2
COMPARATOR SUPPLY PINS
U2
LM2903D
8
4
+5V
B-
C5
0.1uF
U3
LM2903D
8
4
+5V
B-
C6
0.1uF
NOTES
1. Resistors 1 % 0603 unless the parts list says otherwise. Ceramics X7R except C101-C401 (C0G).
2. U1 stands vertical, free air, no heatsink (card pitch).
3. CHASSIS pins tie to front panel bracket only. COM_L and B- are separate on this card.

--- page 2 of 2 ---
TACONY TRANSIT ELECTRONICS, INC.
Philadelphia, PA
ASC-2 AXLE SPEED CONDITIONER CARD
SPEED CHANNEL 1 (TYPICAL OF 4)
DWG NO.
4417-SCH-001
DRAWN
T. Kowalski  2026-07-02
CHECKED
REV / SHEET
A   /   2 of 2
CHANNEL 1 SHOWN. CHANNELS 2, 3, 4 IDENTICAL. SEE TABLE FOR REFERENCE DESIGNATORS.
CH1_SNS+
J1-6
R101
10.0k
CH1_SNS-
J1-7
VREF_2V5
D101
BAV99
D102
BAV99
C101
4.7nF C0G
A1
+
–
U2A
LM2903D
3
2
1
VREF_2V5
R102
150k
R103
4.70k
+5V
B-
Q101
2N7002
OK101
TLP785(GR)
R104
750
+5V
1
2
4
3
SPD_OUT1
J1-15
COM_L
J1-19, 20
CH
SNS+ / SNS-
SERIES R
FEEDBACK
PULL-UP
LED R
FILTER C
CLAMPS
COMP.
FET
OPTO
OUTPUT
1
J1-6 / J1-7
R101
R102
R103
R104
C101
D101, D102
U2A
Q101
OK101
SPD_OUT1  J1-15
2
J1-8 / J1-9
R201
R202
R203
R204
C201
D201, D202
U2B
Q201
OK201
SPD_OUT2  J1-16
3
J1-10 / J1-11
R301
R302
R303
R304
C301
D301, D302
U3A
Q301
OK301
SPD_OUT3  J1-17
4
J1-12 / J1-13
R401
R402
R403
R404
C401
D401, D402
U3B
Q401
OK401
SPD_OUT4  J1-18
NOTES
1. Each BAV99 is wired end to end (both diodes in series). D101 conducts on positive input, D102 on negative.
2. SPD_OUTn is open collector. Pull-ups are on the receiving cards.
3. Dashed line through OK101 is the isolation barrier: B- side on the left, COM_L side on the right.
```

## 4417-TR-001\_bench\_test.xlsx

[Open the file](inputs/4417-TR-001_bench_test.xlsx) · Excel workbook, 16 KB

**Sheet: Setup**

| 4417-TR-001   ASC-2 prototype bench test |   |
|---|---|
| Article | Prototype P-01, hand wired to 4417-SCH-001 Rev A with the parts list parts |
| Tested by | H. Murray, 2026-07-07 to 2026-07-09 |
| Witness | T. Kowalski |
| Test plan | Frequencies and levels from 4417-CALC-001 (T. Kowalski) |
| Fixture | FX-31 breakout box, wired to the J1 table on schematic sheet 1 |
| Signal source | Function generator and bridge amplifier, 50 ohm, up to 50 V peak. No sensor coil in circuit |
| Output load | One 3.3 kohm resistor per channel to a 15.0 V bench supply |
| Chamber runs | -25 and +70 C: card powered with 5.00 V from a bench supply at TP1, B+ open. The chamber harness has no B+ lead. 20 min soak before readings |
| Room runs | 24 C, B+ from bench supply at J1-1 and J1-2, 37.5 V unless noted |
| Instruments | Scope TTE-0118 (cal due 2026-11), DMM TTE-0093 (cal due 2027-01), counter TTE-0071 (cal due 2026-10), thermocouple meter TTE-0126 (cal due 2026-09) |

**Sheet: 1 Threshold**

| Test 1. Input threshold, slow triangle at SNS+ / SNS- |   |   |   |   |
|---|---|---|---|---|
| Air C | Channel | Rising mV | Falling mV | Result |
| -25 | 1 | 156 | -163.5 | Pass |
| -25 | 2 | 159.3 | -159.1 | Pass |
| -25 | 3 | 154.9 | -163.7 | Pass |
| -25 | 4 | 160 | -157.8 | Pass |
| 24 | 1 | 157.8 | -163.5 | Pass |
| 24 | 2 | 159.8 | -161.2 | Pass |
| 24 | 3 | 155.2 | -165.3 | Pass |
| 24 | 4 | 161.6 | -159.9 | Pass |
| 70 | 1 | 158.8 | -165.4 | Pass |
| 70 | 2 | 161.8 | -161.8 | Pass |
| 70 | 3 | 157.9 | -167.2 | Pass |
| 70 | 4 | 162.8 | -161.2 | Pass |

**Sheet: 2 Sweep low**

| Test 2. Pulse count, largest gap level (7.0 mV pk per Hz), 60 s each, 24 C |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Scope check, each channel: output LOW while SNS+ is positive. |   |   |   |   |   |   |   |   |
| Channel | Input Hz | Input V pk | Pulses sent | Pulses counted | Missed | Extra | LOW % | Result |
| 1 | 45 | 0.315 | 2700 | 2700 | 0 | 0 | 50.5 | Pass |
| 1 | 60 | 0.42 | 3600 | 3600 | 0 | 0 | 50.8 | Pass |
| 1 | 100 | 0.7 | 6000 | 6000 | 0 | 0 | 50.5 | Pass |
| 1 | 200 | 1.4 | 12000 | 12000 | 0 | 0 | 50.4 | Pass |
| 1 | 500 | 3.5 | 30000 | 30000 | 0 | 0 | 52.2 | Pass |
| 1 | 1000 | 7 | 60000 | 60000 | 0 | 0 | 53.6 | Pass |
| 1 | 1400 | 9.8 | 84000 | 84000 | 0 | 0 | 55.5 | Pass |
| 2 | 45 | 0.315 | 2700 | 2700 | 0 | 0 | 50.2 | Pass |
| 2 | 60 | 0.42 | 3600 | 3600 | 0 | 0 | 50.2 | Pass |
| 2 | 100 | 0.7 | 6000 | 6000 | 0 | 0 | 50.6 | Pass |
| 2 | 200 | 1.4 | 12000 | 12000 | 0 | 0 | 50.9 | Pass |
| 2 | 500 | 3.5 | 30000 | 30000 | 0 | 0 | 51.6 | Pass |
| 2 | 1000 | 7 | 60000 | 60000 | 0 | 0 | 53.8 | Pass |
| 2 | 1400 | 9.8 | 84000 | 84000 | 0 | 0 | 55.5 | Pass |
| 3 | 45 | 0.315 | 2700 | 2700 | 0 | 0 | 50.8 | Pass |
| 3 | 60 | 0.42 | 3600 | 3600 | 0 | 0 | 50.5 | Pass |
| 3 | 100 | 0.7 | 6000 | 6000 | 0 | 0 | 50.7 | Pass |
| 3 | 200 | 1.4 | 12000 | 12000 | 0 | 0 | 50.7 | Pass |
| 3 | 500 | 3.5 | 30000 | 30000 | 0 | 0 | 52 | Pass |
| 3 | 1000 | 7 | 60000 | 60000 | 0 | 0 | 53.7 | Pass |
| 3 | 1400 | 9.8 | 84000 | 84000 | 0 | 0 | 55.6 | Pass |
| 4 | 45 | 0.315 | 2700 | 2700 | 0 | 0 | 50.4 | Pass |
| 4 | 60 | 0.42 | 3600 | 3600 | 0 | 0 | 50 | Pass |
| 4 | 100 | 0.7 | 6000 | 6000 | 0 | 0 | 50.3 | Pass |
| 4 | 200 | 1.4 | 12000 | 12000 | 0 | 0 | 50.7 | Pass |
| 4 | 500 | 3.5 | 30000 | 30000 | 0 | 0 | 52.1 | Pass |
| 4 | 1000 | 7 | 60000 | 60000 | 0 | 0 | 53.7 | Pass |
| 4 | 1400 | 9.8 | 84000 | 84000 | 0 | 0 | 55.5 | Pass |

**Sheet: 3 Sweep high**

| Test 3. Pulse count, smallest gap level (30 mV pk per Hz), 60 s each, 24 C |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Channel | Input Hz | Input V pk | Pulses sent | Pulses counted | Missed | Extra | LOW % | Result |
| 1 | 45 | 1.35 | 2700 | 2700 | 0 | 0 | 50.2 | Pass |
| 1 | 60 | 1.8 | 3600 | 3600 | 0 | 0 | 50.4 | Pass |
| 1 | 100 | 3 | 6000 | 6000 | 0 | 0 | 50.6 | Pass |
| 1 | 200 | 6 | 12000 | 12000 | 0 | 0 | 50.8 | Pass |
| 1 | 500 | 15 | 30000 | 30000 | 0 | 0 | 51.7 | Pass |
| 1 | 1000 | 30 | 60000 | 60000 | 0 | 0 | 53.7 | Pass |
| 1 | 1400 | 42 | 84000 | 84000 | 0 | 0 | 55.1 | Pass |
| 2 | 45 | 1.35 | 2700 | 2700 | 0 | 0 | 49.9 | Pass |
| 2 | 60 | 1.8 | 3600 | 3600 | 0 | 0 | 50.5 | Pass |
| 2 | 100 | 3 | 6000 | 6000 | 0 | 0 | 50.5 | Pass |
| 2 | 200 | 6 | 12000 | 12000 | 0 | 0 | 50.9 | Pass |
| 2 | 500 | 15 | 30000 | 30000 | 0 | 0 | 51.9 | Pass |
| 2 | 1000 | 30 | 60000 | 60000 | 0 | 0 | 53.6 | Pass |
| 2 | 1400 | 42 | 84000 | 84000 | 0 | 0 | 55.4 | Pass |
| 3 | 45 | 1.35 | 2700 | 2700 | 0 | 0 | 50.5 | Pass |
| 3 | 60 | 1.8 | 3600 | 3600 | 0 | 0 | 50.2 | Pass |
| 3 | 100 | 3 | 6000 | 6000 | 0 | 0 | 50.5 | Pass |
| 3 | 200 | 6 | 12000 | 12000 | 0 | 0 | 50.8 | Pass |
| 3 | 500 | 15 | 30000 | 30000 | 0 | 0 | 51.8 | Pass |
| 3 | 1000 | 30 | 60000 | 60000 | 0 | 0 | 53.6 | Pass |
| 3 | 1400 | 42 | 84000 | 84000 | 0 | 0 | 55.1 | Pass |
| 4 | 45 | 1.35 | 2700 | 2700 | 0 | 0 | 50.3 | Pass |
| 4 | 60 | 1.8 | 3600 | 3600 | 0 | 0 | 50.4 | Pass |
| 4 | 100 | 3 | 6000 | 6000 | 0 | 0 | 50.7 | Pass |
| 4 | 200 | 6 | 12000 | 12000 | 0 | 0 | 50.5 | Pass |
| 4 | 500 | 15 | 30000 | 30000 | 0 | 0 | 52.1 | Pass |
| 4 | 1000 | 30 | 60000 | 60000 | 0 | 0 | 53.8 | Pass |
| 4 | 1400 | 42 | 84000 | 84000 | 0 | 0 | 55.1 | Pass |

**Sheet: 4 Output LOW**

| Test 4. Output LOW voltage and open leakage, one 3.3 kohm load to 15.0 V |   |   |   |   |
|---|---|---|---|---|
| Air C | Channel | LOW V | Leakage uA at 15 V | Result |
| -25 | 1 | 0.166 | &lt;0.1 | Pass |
| -25 | 2 | 0.168 | &lt;0.1 | Pass |
| -25 | 3 | 0.161 | &lt;0.1 | Pass |
| -25 | 4 | 0.169 | &lt;0.1 | Pass |
| 24 | 1 | 0.151 | &lt;0.1 | Pass |
| 24 | 2 | 0.155 | &lt;0.1 | Pass |
| 24 | 3 | 0.149 | &lt;0.1 | Pass |
| 24 | 4 | 0.165 | &lt;0.1 | Pass |
| 70 | 1 | 0.176 | 0.7 | Pass |
| 70 | 2 | 0.189 | 1.3 | Pass |
| 70 | 3 | 0.205 | 0.7 | Pass |
| 70 | 4 | 0.19 | 0.7 | Pass |

**Sheet: 5 Noise**

| Test 5. Standing noise, 100 mV pk band limited noise 100 Hz to 20 kHz, 10 min |   |   |   |
|---|---|---|---|
| Air C | Channel | Output transitions | Result |
| -25 | 1 | 0 | Pass |
| -25 | 2 | 0 | Pass |
| -25 | 3 | 0 | Pass |
| -25 | 4 | 0 | Pass |
| 24 | 1 | 0 | Pass |
| 24 | 2 | 0 | Pass |
| 24 | 3 | 0 | Pass |
| 24 | 4 | 0 | Pass |
| 70 | 1 | 0 | Pass |
| 70 | 2 | 0 | Pass |
| 70 | 3 | 0 | Pass |
| 70 | 4 | 0 | Pass |

**Sheet: 6 Supply current**

| Test 6. Card current and +5 V rail, 24 C (readings taken within 30 s of switch on) |   |   |   |   |
|---|---|---|---|---|
| B+ V | State | Card mA | +5V rail V | Result |
| 24 | All channels running, 1000 Hz | 27.6 | 5.04 | Pass |
| 24 | Inputs held at +1 V, all outputs LOW | 35.5 | 5.04 | Pass |
| 24 | Inputs held at -1 V, all outputs open | 19.4 | 5.04 | Pass |
| 37.5 | All channels running, 1000 Hz | 27.9 | 5.04 | Pass |
| 37.5 | Inputs held at +1 V, all outputs LOW | 35.8 | 5.04 | Pass |
| 37.5 | Inputs held at -1 V, all outputs open | 19.7 | 5.04 | Pass |
| 45 | All channels running, 1000 Hz | 28.1 | 5.04 | Pass |
| 45 | Inputs held at +1 V, all outputs LOW | 36 | 5.04 | Pass |
| 45 | Inputs held at -1 V, all outputs open | 19.9 | 5.04 | Pass |

**Sheet: 7 U1 temperature**

| Test 7. U1 tab temperature, B+ 37.5 V, 24 C room, all channels running at 1000 Hz, card 27.9 mA |   |
|---|---|
| Minutes | Tab C |
| 0 | 24.1 |
| 2 | 35.5 |
| 5 | 47.4 |
| 10 | 57.2 |
| 15 | 61.8 |
| 20 | 63.5 |
| 30 | 65 |
| 40 | 64.9 |

**Sheet: 8 Reverse**

| Test 8. Reversed supply at J1, 24 C |   |   |   |   |
|---|---|---|---|---|
| Applied V | Time | Current uA | Works after | Result |
| -45 | 30 min | 0.4 | Yes | Pass |

**Sheet: 9 Isolation**

| Test 9. Hipot, pins 15 to 20 tied, to all other pins tied |   |   |   |
|---|---|---|---|
| V rms | Time s | Leakage uA | Result |
| 1500 | 60 | 3.2 | Pass |

## CDS-4417\_component\_data.pdf

[Open the file](inputs/CDS-4417_component_data.pdf) · PDF, 4 KB

```
CDS-4417   2026-07-01   Tacony Transit Electronics, Inc.
Page 1
CDS-4417 Component Data Summary, ASC-2 Card
Key limits copied from the manufacturers' data sheets for the parts on 4417-SCH-001. Compiled by J. Henderson,
Purchasing and Components, 2026-07-01. Use these figures for design and review on this job.
Part
Used as
Data for design use
LM317HVT
Adjustable regulator, TO-220
U1
Input to output differential: 60 V absolute maximum
Operating junction temperature: 0 to +125 °C
Reference voltage: 1.20 min, 1.25 typ, 1.30 V max
Adjust pin current: 50 uA typ, 100 uA max
Minimum load: 3.5 mA typ, 12 mA max
Thermal resistance, TO-220: junction to case 4 °C/W; junction to ambient, no
heatsink, 50 °C/W
LM2903D
Dual comparator, SO-8
U2, U3
Supply 2 to 36 V. Operating ambient -40 to +125 °C
Input offset voltage: 7 mV max at 25 °C, 15 mV max over temperature
Input bias current: 250 nA max at 25 °C, 500 nA max over temperature
Input common mode: 0 to VCC - 2.0 V over temperature. Output is correct if
one input stays in this range
Output LOW: 400 mV max at 4 mA sink, 25 °C
Supply current, both halves, no load, VCC = 5 V: 1.0 mA max
LM4040DIM3-2.5
Shunt reference, SOT-23
VR1
2.500 V ±1 %. Operating ambient -40 to +85 °C. Reverse current 65 uA min, 15
mA max
TLP785(GR)
Optocoupler, DIP-4
OK101 to OK401
Current transfer ratio at IF = 5 mA, VCE = 5 V, 25 °C: 100 % min, 300 % max
LED forward voltage at 10 mA: 1.0 min, 1.15 typ, 1.3 V max
Collector-emitter voltage 80 V max. Collector current 50 mA max
Collector dark current at 85 °C: 50 uA max
Switching, saturated (VCC 5 V, RL 1.9 kohm, IF 16 mA), typ: on 2 us, storage
25 us, off 40 us
Isolation 5000 V rms, 1 min. Operating -55 to +110 °C
2N7002
N-channel MOSFET,
SOT-23
Q101 to Q401
VDS 60 V max. Gate threshold 2.5 V max. RDS(on) 7.5 ohm max at VGS = 5
V. Junction to +150 °C
BAV99
Dual series diode, SOT-23
D101 to D402
VR 75 V. Forward current 200 mA max. VF per diode 0.715 V max at 1 mA,
0.855 V max at 10 mA
SMBJ48A
TVS diode, SMB
D2
Standoff 48 V. Breakdown 53.3 to 58.9 V at 1 mA. Clamping voltage 77.4 V
max at 7.8 A (10/1000 us). 600 W peak pulse power
S1M
Rectifier, SMA
D1
VRRM 1000 V. IF 1 A. IFSM 30 A. VF 0.7 V typ at 50 mA, 1.1 V max at 1 A
Thick film chip resistor
All R
0603: 0.100 W. 0805: 0.125 W. 1206: 0.250 W. 2010: 0.75 W. Full rating to 70
°C ambient. ±1 %
```

## DR-07\_revF\_design\_review\_form.xlsx

[Open the file](inputs/DR-07_revF_design_review_form.xlsx) · Excel workbook, 10 KB

**Sheet: Cover**

| Form DR-07 Rev F   Design Review Record |   |   |   |
|---|---|---|---|
| Tacony Transit Electronics, Inc. |   |   |   |
| Project no. |   | Assembly |   |
| Designer |   | Reviewer |   |
| Review date |   | Build being released |   |
| Documents reviewed |   |   |   |
| Document no. | Title | Rev | Date or note |
| Disposition (pick one) |   |   |   |
| Reasons for disposition |   |   |   |
| Comment classes |   |   |   |
| A   Must be closed before any board is ordered. |   |   |   |
| B   Must be closed before production release. Pilot cards may be built. |   |   |   |
| C   Correct the paperwork or note for information. Does not hold a build. |   |   |   |

**Sheet: Requirements**

| One line for each requirement in the governing specification |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ref | Requirement (short) | Designer's figure | Reviewer's figure | Limit | Finding | Basis, and comment no. if any |

**Sheet: Comments**

| Review comments |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| No. | Document and location | Comment | Class | What closes it | Designer response | Closed (initial, date) |

**Sheet: Check calcs**

| Reviewer's check calculations |   |   |   |   |
|---|---|---|---|---|
| Item | Quantity | Value | Unit | Working and source |

## EDR-012\_revD\_derating\_rules.docx

[Open the file](inputs/EDR-012_revD_derating_rules.docx) · Word document, 37 KB

#### EDR-012 Rev D: Design Derating and Review Rules

Tacony Transit Electronics, Inc. Owner: G. Parker, Quality Effective 2025-02-10

##### 1. Scope

Applies to every circuit TTE designs for use on a rail vehicle. The designer applies these rules. The reviewer checks against them.

##### 2. Worst case

- Check each limit at the worst combination of supply voltage, load, logic state and card air temperature that the requirements allow. Nominal figures are for information only.

- Use data sheet minimum or maximum values, whichever is worse. Do not use typical values where a limit is given.

- Include the source resistance of whatever drives the circuit.

##### 3. Derating limits

| Item                                   | Limit                                                                                                                                                   |
|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| Resistor power                         | 50 % of rating at maximum card air temperature                                                                                                          |
| Ceramic and tantalum capacitor voltage | 50 % of rating, continuous                                                                                                                              |
| Aluminum electrolytic voltage          | 80 % of rating, continuous                                                                                                                              |
| Semiconductor junction temperature     | 110 °C, or the data sheet maximum less 15 °C, whichever is lower                                                                                        |
| Semiconductor voltage, continuous      | 80 % of absolute maximum                                                                                                                                |
| Semiconductor voltage, transient       | Absolute maximum may not be exceeded at any time. Where a TVS protects the part, use the highest clamping voltage the TVS can show at the surge current |
| TVS standoff voltage                   | At or above the maximum continuous supply                                                                                                               |
| Optocoupler output current             | Minimum CTR at the actual LED current, x 0.7 for temperature, x 0.7 for LED aging. The result must be at or above the worst case load current           |
| Comparator and logic thresholds        | Minimum signal at least 1.25 x the worst case threshold. Specified noise must stay below the lowest threshold                                           |
| Operating temperature                  | Data sheet range covers the full card air temperature range                                                                                             |

##### 4. Test evidence

Bench results from a prototype show that one article works with the parts fitted to it. They support the worst case calculation but do not replace it. Record the conditions of each test, and say where they differ from the requirement.

##### 5. Design review

A design is reviewed by an engineer who did not work on it, before any board order. The reviewer works out the governing figures independently, records the result on form DR-07, and picks one disposition. Any open Class A comment means the design is held.

## IRD-4417\_revB\_interface\_requirements.pdf

[Open the file](inputs/IRD-4417_revB_interface_requirements.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
IRD-4417 Rev B   Tacony Transit Electronics, Inc.
Page 1
IRD-4417 Rev B
Interface Requirements, Axle Speed Conditioner Card (ASC-2)
Customer
Tri-County Light Rail Authority (TCLRA), Vehicle Engineering
Vehicle
Series 100 light rail vehicle, cars 101 to 126. One card per car, card cage slot A5
Replaces
Legacy card 17FB-208-B (hybrid no longer made)
Prepared / agreed
T. Perkins, Tacony Transit Electronics / W. Peters, TCLRA
Date
2026-05-18
1. Purpose
This document lists what the replacement card must do in the existing card cage. Nothing else in the car changes:
the sensors, harness, backplane and receiving cards all stay.
2. Background
The legacy card turns the signals from four passive axle speed sensors into logic pulses. The propulsion logic and
the wheel slip card both count those pulses. As the hybrids age, their input threshold drifts up and one or more
axles drop out at low speed. The wheel slip card then sees one axle "stopped" and cuts traction. TCLRA logged 61
of these events between January and April 2026, all below 8 km/h, on 14 cars. The new card must remove the
low-speed dropouts without counting inverter noise when the car is standing.
3. Legacy arrangement
Each sensor is a two-wire variable reluctance pickup facing a 110-tooth ring on the axle. The coil floats from the
truck frame. It reaches the card on a shielded twisted pair whose shield ends at the card cage, not on the card.
Speed outputs go across the backplane to slots A4 and A7.
4. Supply and environment
Ref
Requirement
4.1
Operate continuously from car battery supply B+, 37.5 VDC nominal, 24 to 45 VDC.
4.2
Survive without damage a transient on B+ of 100 V peak (total voltage, not added to battery), 1 ms long, from a 5 ohm
source. A reset is allowed.
4.3
Survive reversed B+ / B- at 45 V with no time limit.
4.4
Draw no more than 150 mA from B+ at any voltage in 4.1.
4.5
Meet every requirement with card cage air at -25 to +70 °C. The cage has no fan and gives natural convection only.
5. Sensor inputs (four channels)
Ref
Requirement
5.1
Give one output pulse per tooth, none missed and none extra, at any car speed from 3 to 90 km/h. Wheel diameter is
660 mm new and 584 mm at the condemning limit.
5.2
Meet 5.1 over the full range of sensor gap. Open-circuit sensor output is proportional to tooth frequency: 7.0 mV peak
per Hz at the largest gap, 30 mV peak per Hz at the smallest gap. Coil: 860 ohm ±15 % over temperature, 0.35 H.
5.3
Give no output transitions with the car standing and 100 mV peak of inverter noise across the sensor pair.
5.4
Present at least 5 kohm to the sensor at any signal level.

--- page 2 of 2 ---
IRD-4417 Rev B   Tacony Transit Electronics, Inc.
Page 2
6. Speed outputs (four channels)
Ref
Requirement
6.1
Open collector to COM_L. Each output drives both receivers at the same time (table below). Output LOW must be 1.5 V
or less at the card pin with both receivers connected. Leakage when open must be 100 uA or less.
6.2
Output is LOW while SNS+ is positive with respect to SNS-.
6.3
Output LOW for 40 to 60 % of each period over the range in 5.1.
6.4
All outputs open when the card has no supply.
6.5
Outputs and COM_L isolated from B+, B- and the sensor pins: 1500 V rms, 60 s.
Receiver
Slot
Input circuit, each channel
Propulsion logic card
A4
3.3 kohm ±5 % pull-up to the +15 V logic rail, then a 4000-series CMOS input
Wheel slip card
A7
3.3 kohm ±5 % pull-up to the +15 V logic rail, then a 4000-series CMOS input
The +15 V logic rail is 15 V ±5 %. Its return is COM_L.
7. Card edge pinout (22 position)
Slot A5 backplane wiring. Taken from drawing 17FB-900 and buzzed out on car 104, 2026-05-12. The card must
match it pin for pin.
Pin
Function
Pin
Function
1
B+
12
CH4 SNS+
2
B+
13
CH4 SNS-
3
B-
14
Not used
4
B-
15
Speed output, axle 1 (CH1)
5
Chassis
16
Speed output, axle 2 (CH2)
6
CH1 SNS+
17
Speed output, axle 4 (CH4)
7
CH1 SNS-
18
Speed output, axle 3 (CH3)
8
CH2 SNS+
19
COM_L
9
CH2 SNS-
20
COM_L
10
CH3 SNS+
21
Key (no contact)
11
CH3 SNS-
22
Chassis
8. Revision record
Rev
Date
Change
A
2026-04-27
First issue
B
2026-05-18
Pinout confirmed on car 104. Sensor output limits added from TCLRA gap survey. Section 4.2 source
impedance added.
```
