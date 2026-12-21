# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BOM-40-1184\_RevA\_draft.xlsx

[Open the file](inputs/BOM-40-1184_RevA_draft.xlsx) · Excel workbook, 7 KB

**Sheet: BOM**

| Campostella Weighing &amp; Controls, Inc. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BOM no. |   | BOM-40-1184 |   |   |   |   |   |   |   |   |   |
| Assembly |   | LPT-40 load pin transmitter board |   |   |   |   |   |   |   |   |   |
| Schematic |   | SCH-40-1184, sheets 1 and 2 |   |   |   |   |   |   |   |   |   |
| Revision |   | A (draft) |   |   |   |   |   |   |   |   |   |
| Date |   | 12 May 2026 |   |   |   |   |   |   |   |   |   |
| Item | Sheet | Ref des | Qty per board | CPN | Description | Value | Tolerance / rating | Package | Manufacturer | Mfr part no. | Remarks |
| 1 | 2 | TB201 | 1 | 71-0203 | Terminal block, 5.08 mm | 3-way | 13.5 A, 26-14 AWG | MKDS 1,5 | Phoenix Contact | 1715734 | 24 V supply in |
| 2 | 2 | F201 | 1 | 61-0102 | PTC resettable fuse | 0.5 A hold | 60 V | 2920 | Bourns | MF-SM050-2 |   |
| 3 | 2 | D201 | 1 | 41-0131 | TVS, unidirectional | SMBJ33A | 33 V standoff, 600 W | SMB | Littelfuse | SMBJ33A |   |
| 4 | 2 | D202 | 1 | 41-0111 | Diode, Schottky | SS16 | 60 V, 1 A | SMA | Vishay | SS16-E3/61T |   |
| 5 | 2 | D203 | 1 | 41-0162 | LED, green | LTST-C170KGKT | Vf 2.0 V typ, 20 mA | 0805 | Lite-On | LTST-C170KGKT | 12 V on |
| 6 | 2 | C201 | 1 | 35-0204 | Cap, aluminium, 105 °C | 47 µF | 20 %, 63 V | 8 x 11.5 radial | Panasonic | EEU-FC1J470 |   |
| 7 | 2 | C202 | 1 | 31-0145 | Cap, X7R | 100 nF | 10 %, 100 V | 1206 | Murata | GRM319R72A104KA01D |   |
| 8 | 2 | C203, C206 | 2 | 31-0152 | Cap, X7R | 10 µF | 10 %, 25 V | 1210 | Murata | GRM32DR71E106KA12L |   |
| 9 | 2 | C204 | 1 | 31-0144 | Cap, X7R | 100 nF | 10 %, 50 V | 0805 | Murata | GRM21BR71H104KA01L |   |
| 10 | 2 | C205 | 1 | 31-0148 | Cap, X7R | 1 µF | 10 %, 25 V | 0805 | Murata | GRM21BR71E105KA99L |   |
| 11 | 2 | C207 | 1 | 31-0130 | Cap, X7R | 1 nF, safety | 10 %, 2 kV | 1808 | Johanson | 202R29W102KV4E | 0 V to chassis |
| 12 | 2 | R201 | 1 | RB-9093 | Res, thin film | 909 kΩ | 0.1 %, 25 ppm/°C, 0.125 W | 0805 | Panasonic | ERA-6AEB9093V |   |
| 13 | 2 | R202 | 1 | RB-1003 | Res, thin film | 100 kΩ | 0.1 %, 25 ppm/°C, 0.125 W | 0805 | Panasonic | ERA-6AEB1003V |   |
| 14 | 2 | R203 | 1 | RF-4751 | Res, thick film | 4.75 kΩ | 1 %, 100 ppm/°C, 0.125 W | 0805 | Panasonic | ERJ-6ENF4751V |   |
| 15 | 2 | U201 | 1 | 53-0131 | LDO, 60 V, adjustable | TPS7A1601 | 100 mA | MSOP-8 PowerPAD | TI | TPS7A1601DGNR |   |
| 16 | 2 | U202 | 1 | 53-0133 | LDO, 5.0 V | MCP1703A-5.0 | 250 mA, 16 V in, 2 % | SOT-223 | Microchip | MCP1703A-5002E/DB |   |
| 17 | 2 | TP201, TP202, TP203 | 3 | 73-0201 | Test point, red | Miniature loop | — | TH 1.0 mm | Keystone | 5000 | +24P, +12VA, +5VA |
| 18 | 2 | TP204 | 1 | 73-0202 | Test point, black | Miniature loop | — | TH 1.0 mm | Keystone | 5001 | 0VA |

## CDS-031\_component\_data\_summary.pdf

[Open the file](inputs/CDS-031_component_data_summary.pdf) · PDF, 49 KB

```
--- page 1 of 4 ---
CDS-031 Issue 4    Campostella Weighing & Controls, Inc.
Page 1
CAMPOSTELLA WEIGHING & CONTROLS, INC.
CDS-031 Component Data Summary: Analog and Output Parts
Issue 4, 3 March 2026. Components Engineering, G. Lawrence.
These are the house design limits for parts on the Preferred Parts List. Use them for worst-case calculations. They are
taken from the manufacturers' data sheets and in some cases derated, so a limit here may be tighter than the one printed
by the manufacturer. Unless stated, limits apply from −40 °C to +85 °C.
INA333A   CPN 51-0142. Zero-drift instrumentation amplifier, VSSOP-8
Pin
1
2
3
4
5
6
7
8
Name
RG
VIN−
VIN+
V−
REF
VOUT
V+
RG
Parameter
Condition
Design limit
Supply, V+ to V−
1.8 V to 5.5 V
Supply current
75 µA max
Gain equation
RG in Ω
G = 1 + 100 000 / RG
Gain range
1 to 1000
Gain error, excluding RG
G = 10 to 100 / 1000
±0.25 % / ±0.5 % max
Gain drift, excluding RG
G > 1
±50 ppm/°C max
Gain non-linearity
G = 1 to 1000
10 ppm of span max
Input offset voltage
Referred to input
±(25 + 75/G) µV max
Offset drift
Referred to input
±(0.1 + 0.5/G) µV/°C max
Input bias current
±200 pA max
Input common-mode range
(V−) + 0.1 V to (V+) − 0.1 V
Common-mode rejection
G = 100 and above, DC to 60 Hz
100 dB min
Output swing
10 kΩ load
50 mV from either rail
Noise, referred to input
0.1 Hz to 10 Hz
1 µV p-p typ
Bandwidth, −3 dB
G = 100 / 1000
3.5 kHz / 350 Hz
REF must be driven from less than 5 Ω. Input pins: limit fault current to 10 mA.
INA826A   CPN 51-0141. 36 V instrumentation amplifier, SO-8
Pin
1
2
3
4
5
6
7
8
Name
−IN
RG
RG
+IN
−VS
REF
VOUT
+VS
Parameter
Condition
Design limit
Supply, +VS to −VS
3 V to 36 V
Supply current
300 µA max
Gain equation
RG in Ω
G = 1 + 49 400 / RG
Gain error, excluding RG
G = 10 and above
±0.15 % max
Gain drift, excluding RG
G > 1
±35 ppm/°C max
Input offset voltage
Referred to input
±(150 + 700/G) µV max
Offset drift
Referred to input
±(2 + 10/G) µV/°C max
Input bias current
65 nA max
Output swing
10 kΩ load
(−VS) + 0.1 V to (+VS) − 0.15 V
Noise, referred to input
0.1 Hz to 10 Hz
0.5 µV p-p typ

--- page 2 of 4 ---
CDS-031 Issue 4    Campostella Weighing & Controls, Inc.
Page 2
OPA197 / OPA2197 / OPA4197   CPN 51-0121 / 51-0122 / 51-0123. Precision rail-to-rail op-amp, SO-8, SO-8,
SO-14
Parameter
Condition
Design limit
Pins, OPA197
2 −IN, 3 +IN, 4 V−, 6 OUT, 7 V+;
1, 5, 8 no connection
Pins, OPA2197
1 OUT A, 2 −IN A, 3 +IN A, 4 V−,
5 +IN B, 6 −IN B, 7 OUT B, 8 V+
Pins, OPA4197
1/2/3 A, 7/6/5 B, 8/9/10 C,
14/13/12 D (OUT/−IN/+IN); 4 V+,
11 V−
Supply, V+ to V−
4.5 V to 36 V; 40 V absolute max
Supply current
Per amplifier
1.5 mA max
Input offset voltage
±250 µV max
Offset drift
±2.5 µV/°C max
Input bias current
Up to +85 °C
±1 nA max
Input range
V− to V+
Output swing
2 kΩ load
0.5 V from either rail
Output swing
No load
25 mV from either rail
Output current
Continuous, 2 V from rail
±30 mA
Gain-bandwidth product
10 MHz
Capacitive load
Unity gain, direct
1 nF max; above this isolate with
10 Ω to 50 Ω
Connect unused amplifiers as followers with the input at a voltage inside the supply range.
REF5050A   CPN 53-0101. 5.000 V series reference, SO-8
Pin
1
2
3
4
5
6
7
8
Name
DNC
VIN
TEMP
GND
TRIM/NR
VOUT
NC
DNC
Parameter
Condition
Design limit
Output voltage
+25 °C
5.000 V ±0.1 %
Temperature drift
8 ppm/°C max
Input voltage
5.2 V to 18 V
Supply current
1.2 mA max
Output current
±10 mA max
Load regulation
50 ppm/mA max
Output capacitor
VOUT to GND
1 µF to 50 µF, total ESR 1 Ω to
1.5 Ω
Input capacitor
VIN to GND
1 µF min
A ceramic output capacitor needs a 1.2 Ω series resistor (21-0101). TRIM/NR may take 1 µF to GND to lower noise, or be left open.

--- page 3 of 4 ---
CDS-031 Issue 4    Campostella Weighing & Controls, Inc.
Page 3
XTR111A   CPN 55-0104. Current output driver with external P-channel MOSFET, VSSOP-10 PowerPAD
Pin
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
Name
VSP
IS
VG
REGS
REGF
VIN
SET
EF
OD
GND
Parameter
Condition
Design limit
Supply, VSP
8 V to 36 V; 44 V absolute max
Supply current
Output at 0 mA
1 mA max
Transfer function
RSET from SET to GND
IOUT = 10 × VIN / RSET
Output current range
Linear
0.1 mA to 25 mA
Output current limit
RSET shorted
36 mA max
Input voltage, VIN
0 V to 12 V, and at least 2.5 V
below VSP
Input resistance, VIN
30 MΩ min
Offset voltage, VIN to SET
±1.5 mV max
Offset drift
±10 µV/°C max
Span error, excluding RSET
±0.1 % max
Span drift, excluding RSET
±15 ppm/°C max
Non-linearity
0.1 mA to 25 mA
0.02 % of 20 mA max
Highest voltage at MOSFET drain
Up to 25 mA
VSP − 2 V
Gate drive, VG
0 V to 16 V below VSP, clamped
Error flag, EF
Open drain, low = error
Sink 2 mA max at 0.8 V
Output disable, OD
Internal pull-up
Low = output on
IS connects to the MOSFET source, VG to the gate. The drain is the current output.
EF goes low when the output cannot hold the set current (open loop or too little headroom) or the chip is over temperature.
Output network used on LPT-20: 15 Ω in series with the drain, then a series diode, with 10 nF from the terminal side to GND.
REGS and REGF are the sense and force pins of a spare 3 V to 15 V regulator. Tie them together if the regulator is not used; they then
sit at 3.0 V.
Decouple VSP with 100 nF, 100 V at the pin. Solder the PowerPAD to GND.
P-channel MOSFETs   CPN 43-0131 / 43-0134. BSS84 and NTF2955
Parameter
BSS84, SOT-23
NTF2955, SOT-223
Pins
1 G, 2 S, 3 D
1 G, 2 D, 3 S, tab D
Drain-source voltage, max
−50 V
−60 V
Gate-source voltage, max
±20 V
±20 V
On resistance
10 Ω max at VGS = −5 V
0.2 Ω max at VGS = −10 V
Thermal resistance, junction to air
500 °C/W
65 °C/W on 1 in² copper; 150
°C/W on minimum pad
Junction temperature, design limit
125 °C
150 °C

--- page 4 of 4 ---
CDS-031 Issue 4    Campostella Weighing & Controls, Inc.
Page 4
Diodes and transient suppressors   CPN 41-0102 to 41-0142. Limits used in protection design
Part
Parameter
Design limit
SMBJ33A
Standoff / breakdown / clamp at 11.3 A
33 V / 36.7 V to 40.6 V / 53.3 V
PESD12VL1BA
Standoff / breakdown
±12 V / 14.2 V min
PESD12VL1BA leakage
6 V, +70 °C, CWC lot sample
10 nA max
PESD5V0S1BA leakage
5 V, +70 °C, CWC lot sample
1 µA max
S1D
Forward drop, 25 mA, −20 °C
0.9 V max
S1D
Reverse voltage
200 V
1N4148W
Forward drop, 25 mA, −20 °C
1.0 V max
SS16
Forward drop, 100 mA
0.5 V max
```

## DRM-0417\_design\_review\_minutes.docx

[Open the file](inputs/DRM-0417_design_review_minutes.docx) · Word document, 37 KB

#### DRM-0417 LPT-40 Design Review Minutes

Campostella Weighing & Controls, Inc., Norfolk, VA  
Friday 8 May 2026, 10:00, Conference Room 2

Present: Rebecca Miller (Engineering Manager, chair), Joshua Drummond (Electronics), Samantha Lane (Design Check), Gerald Lawrence (Components), Juan Perez (PCB Layout), Sven Perry (Test), Martha Baker (Product Manager)  
Minutes: J. Drummond

##### 1. Architecture

The block diagram in ES-1184 Rev B was accepted. The power block is reused from the LPT-20 without change. Excitation is an absolute 5.000 V, since the output is an absolute current.

##### 2. Decisions

| **No.** | **Decision**                                                                                                                                                                                                                                                                       |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D1      | Span and zero are set with 25-turn trimmers, reached from above with the lid off. Each turns over a range that covers the limits in 3.3 without leaving so much spare travel that setting is coarse.                                                                               |
| D2      | Fixed resistors in the gain, zero reference and current-setting paths are thin film, 0.1 %.                                                                                                                                                                                        |
| D3      | Filter capacitors are C0G or film.                                                                                                                                                                                                                                                 |
| D4      | The PLC reads anything at or below 3.0 mA or at or above 23.0 mA as a broken wire. Either direction is acceptable to the customer.                                                                                                                                                 |
| D5      | Sheet 1 is drawn to match sheet 2: size B, same border and title block, net names +24P, +12VA, +5VA and 0VA as they stand. Reference designators start at 101. IC pin numbers, values and tolerances are shown. Anything J. Perez needs for layout goes in the notes on the sheet. |
| D6      | The BOM covers the whole board, both sheets, in the existing BOM-40-1184 file. Sheet 1 lines are added below those for sheet 2, one line per part number.                                                                                                                          |

##### 3. Calculation note

S. Lane checks the design from the calculation note. She asked that it go through ES-1184 clause by clause and show the equation, the parts chosen, the worst-case result and the margin. It carries number CN-40-1184. The note covers sheet 1 only; the power block was checked for the LPT-20.

##### 4. Actions

| **Action**                                                            | **Owner**   | **Due**      |
|-----------------------------------------------------------------------|-------------|--------------|
| Issue sheet 2 and start the BOM                                       | J. Drummond | 12 May, done |
| Sheet 1, BOM and calculation note to S. Lane                          | Electronics | 20 May       |
| Independent check, results to the review                              | S. Lane     | 21 May       |
| Board outline and terminal positions                                  | J. Perez    | 22 May       |
| Draft test procedure, using the shunt calibration value from the note | S. Perry    | 29 May       |

Next review: Thursday 21 May 2026, 14:00.

## ES-1184\_LPT-40\_requirements\_RevB.pdf

[Open the file](inputs/ES-1184_LPT-40_requirements_RevB.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
ES-1184 Rev B    Campostella Weighing & Controls, Inc.
Page 1
CAMPOSTELLA WEIGHING & CONTROLS, INC.
ES-1184 LPT-40 Load Pin Transmitter: Electronics Requirements
Revision
Date
Change
Issued by
A
14 April 2026
First issue
J. Drummond
B
4 May 2026
Shunt calibration and open-lead behavior added. Loop load raised to
500 Ω at customer request.
J. Drummond
1. Product
The LPT-40 turns the signal from one hoist-sheave load pin into a 4-20 mA signal for a crane PLC. It sits in a sealed box
on the trolley, within 6 m of the pin. The first order is for Wexcombe Marine Terminals, 12 rubber-tired gantry cranes with
two pins each, one transmitter per pin.
The board is all analog. The schematic has two sheets: sheet 1, signal channel; sheet 2, power block reused from the
LPT-20.
LPT-40 board, sheet 1
Load pin
LP50-200-S
Terminals,
TVS, RF filter
Instrumentation
amplifier
Low-pass
filter
V to I
converter
Output
network
Crane PLC
4-20 mA in
5.000 V
reference
Excitation
buffer
Zero ref.
(trim)
Span trim
Shunt cal
Power block, sheet 2:  +24P   +12VA   +5VA   0VA
Figure 1. Block diagram.
2. Reference documents
Document
Title
HS-LP50 Rev 7
Halvorsen load pin data sheet and batch 26-B117 calibration summary
PPL-2026-04
Preferred Parts List
CDS-031 Issue 4
Component Data Summary
SCH-40-1184 sheet 2
Power block schematic
DRM-0417
Design review minutes, 8 May 2026
3. Requirements
Span means 16 mA. Rated load means 200 kN. Limits are worst case over part tolerances and supply range at +20 °C
unless the clause says otherwise.
3.1 Load pin interface
Clause
Requirement
3.1.1
Load pin: Halvorsen LP50-200-S, four-wire, any piece within its data sheet limits.
3.1.2
Excitation: 5.000 V ± 0.2 % at the board terminals, derived from a precision reference. The source shall have at least 25 %
current margin with one pin connected.
3.1.3
Terminals in this order: EXC+, SIG+, SIG−, EXC−, SHIELD. The shield connects to 0VA.

--- page 2 of 2 ---
ES-1184 Rev B    Campostella Weighing & Controls, Inc.
Page 2
3.2 Output
Clause
Requirement
3.2.1
4.00 mA at zero load and 20.00 mA at rated load after adjustment, sourced from the board to a PLC input returned to 0VA.
3.2.2
Linear to 110 % of rated load (21.6 mA).
3.2.3
Clauses 3.2.1 and 3.2.2 hold for any total loop resistance from 0 to 500 Ω at any supply voltage in range.
3.2.4
No damage with the output terminal open, shorted to 0 V, or connected to the crane 24 V supply, for any length of time at
+70 °C.
3.2.5
Non-linearity of the electronics: 0.05 % of span maximum.
3.3 Adjustment
Clause
Requirement
3.3.1
Span trim shall bring any pin within data sheet limits to 20.00 mA at rated load, with board tolerances at their worst.
3.3.2
Zero trim shall bring any pin within data sheet limits to 4.00 mA at zero load, with board offsets at their worst.
3.4 Frequency response
Clause
Requirement
3.4.1
Second-order low-pass, −3 dB at 10 Hz ± 1 Hz including capacitor and resistor tolerance.
3.4.2
At least 35 dB down at 120 Hz.
3.4.3
Overshoot on a load step: 1.5 % maximum, so that the PLC overload trip is not set off early.
3.5 Temperature
Clause
Requirement
3.5.1
Operating range inside the box: −20 °C to +70 °C.
3.5.2
Change in output at rated load, from its +20 °C value: 0.5 % of span maximum, taken as the root sum square of the
maximum drifts of the parts. The pin's own drift is excluded.
3.6 Fault behavior
Clause
Requirement
3.6.1
Either signal lead open (SIG+ or SIG−): output at or below 3.0 mA, or at or above 23.0 mA.
3.6.2
A red LED on the board lights when the output loop is open.
3.6.3
An open excitation lead need not be detected on the board. The PLC checks for it by comparing the two pins on each crane.
3.7 Shunt calibration
Clause
Requirement
3.7.1
A momentary pushbutton on the board connects a fixed resistor across one bridge arm to raise the output. With a nominal
pin it shall represent 75 % to 85 % of rated load. The expected output in mA with a nominal pin is to be stated for the test
procedure.
3.8 Protection of field terminals
Clause
Requirement
3.8.1
EXC+, SIG+, SIG− and the current output each have a transient suppressor to 0VA at the terminal.
3.8.2
The signal inputs have RC filtering, differential and common mode, against the crane's 450 MHz radio remote control.
4. Construction
Clause
Requirement
4.1
Parts of status A from the Preferred Parts List.
4.2
Test points for excitation, amplifier output, filter output and zero reference, plus one for 0 V.
4.3
Passive parts 0805 or larger.
4.4
Every supply pin decoupled. Unused amplifiers terminated.
```

## HS-LP50\_load\_pin\_data\_sheet.pdf

[Open the file](inputs/HS-LP50_load_pin_data_sheet.pdf) · PDF, 45 KB

```
--- page 1 of 2 ---
Halvorsen Load Sensing    HS-LP50 Rev 7
Page 1
HALVORSEN LOAD SENSING
LP50 Series Load Pin, Data Sheet HS-LP50 Rev 7
Stainless load-measuring pin for hoist sheaves and rope anchors. Full strain gauge bridge, passive mV/V output.
Type LP50-200-S
Parameter
Value
Unit
Rated load
200
kN
Safe overload
150
% of rated load
Rated output
1.5 ± 10 %
mV/V
Zero balance
± 2
% of rated output
Combined error
± 0.5
% of rated output
Temperature effect on zero
± 0.02
% of rated output / °C
Temperature effect on output
± 0.02
% / °C
Input resistance
350 ± 5
Ω
Output resistance
350 ± 5
Ω
Bridge
Full, four active 350 Ω arms
Excitation, recommended
5
V DC
Excitation, maximum
15
V DC
Insulation resistance
5 min, at 50 V
GΩ
Compensated temperature range
−20 to +70
°C
Protection
IP67
Cable
6 m, 4 x 0.34 mm² PUR, braided shield
Electrical connection
Red    EXC+
Green    SIG+
White    SIG−
Black    EXC−
Braid    Shield, open at pin end
SIG+ goes positive with respect to SIG− under load in the marked direction.

--- page 2 of 2 ---
Halvorsen Load Sensing    HS-LP50 Rev 7
Page 2
Calibration Summary, Batch 26-B117
Customer: Campostella Weighing & Controls, Inc., PO 41886. Type LP50-200-S, 24 pieces. Calibrated at 200 kN, 5 V
excitation, 23 °C, 14 to 17 April 2026.
Serial
Rated
output
mV/V
Zero
balance
mV/V
Input
Ω
Output
Ω
Serial
Rated
output
mV/V
Zero
balance
mV/V
Input
Ω
Output
Ω
26-4417
1.4965
+0.0024
348.3
353.2
26-4429
1.4969
+0.0285
353.6
348.8
26-4418
1.5274
−0.0023
347.0
348.9
26-4430
1.5884
+0.0211
348.3
350.2
26-4419
1.5726
−0.0029
353.2
347.4
26-4431
1.5129
+0.0012
346.3
347.5
26-4420
1.5236
+0.0011
351.0
349.7
26-4432
1.4850
−0.0048
352.4
351.6
26-4421
1.6021
+0.0079
346.9
353.3
26-4433
1.4262
−0.0008
346.2
349.9
26-4422
1.4367
+0.0159
350.1
352.3
26-4434
1.5816
−0.0084
353.2
349.6
26-4423
1.5736
+0.0218
352.7
348.7
26-4435
1.5527
+0.0027
353.7
351.2
26-4424
1.5441
+0.0153
347.8
347.6
26-4436
1.4438
+0.0072
348.7
351.9
26-4425
1.4413
−0.0088
349.7
353.4
26-4437
1.4083
+0.0091
347.9
349.4
26-4426
1.5767
+0.0227
347.7
349.5
26-4438
1.4922
+0.0216
349.8
348.7
26-4427
1.4111
−0.0154
350.7
347.1
26-4439
1.4604
+0.0069
353.6
346.8
26-4428
1.5188
−0.0089
346.9
352.4
26-4440
1.4401
−0.0208
352.8
348.7
All pieces are within data sheet limits. Individual certificates travel with the pins.
```

## PPL-2026-04\_preferred\_parts.xlsx

[Open the file](inputs/PPL-2026-04_preferred_parts.xlsx) · Excel workbook, 15 KB

**Sheet: Parts**

| Campostella Weighing &amp; Controls, Inc.  \|  Preferred Parts List PPL-2026-04 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Issued 1 April 2026 by Components Engineering (G. Lawrence). Fixed resistors in E24/E96 values are on the second tab. |   |   |   |   |   |   |   |   |   |   |   |
| CPN | Category | Description | Value / type | Tolerance / rating | Package | Manufacturer | Mfr part no. | Status | Stock 1 Apr | Std cost USD | Remarks |
| 21-0101 | Resistor, fixed | Res, thick film | 1.2 Ω | 1 %, 200 ppm/°C, 0.125 W | 0805 | Panasonic | ERJ-6RQF1R2V | A | 410 | 0.06 |   |
| 21-0114 | Resistor, fixed | Res, thick film | 0 Ω jumper | 2 A | 0805 | Panasonic | ERJ-6GEY0R00V | A | 4800 | 0.01 |   |
| 21-0140 | Resistor, fixed | Res, thick film | 15 Ω | 1 %, 100 ppm/°C, 0.75 W | 2010 | Panasonic | ERJ-12SF15R0U | A | 260 | 0.14 |   |
| 21-0141 | Resistor, fixed | Res, thick film | 49.9 Ω | 1 %, 100 ppm/°C, 0.75 W | 2010 | Panasonic | ERJ-12SF49R9U | A | 190 | 0.14 |   |
| 21-0160 | Resistor, fixed | Res, thick film, high value | 10 MΩ | 5 %, 200 ppm/°C, 0.125 W | 0805 | Stackpole | HMC0805JT10M0 | A | 300 | 0.11 |   |
| 21-0162 | Resistor, fixed | Res, thick film, high value | 22 MΩ | 5 %, 200 ppm/°C, 0.125 W | 0805 | Stackpole | HMC0805JT22M0 | A | 145 | 0.13 |   |
| 21-0170 | Resistor, fixed | Res, wirewound | 1 Ω | 1 %, 3 W | Axial | Vishay | RS02B1R000FE12 | B | 22 | 0.94 | LPT-12 spares only |
| 23-0011 | Resistor, trimmer | Trimmer, cermet, 25-turn, top adjust | 100 Ω | 10 %, 100 ppm/°C, 0.5 W | 3296W | Bourns | 3296W-1-101LF | A | 84 | 1.38 |   |
| 23-0012 | Resistor, trimmer | Trimmer, cermet, 25-turn, top adjust | 200 Ω | 10 %, 100 ppm/°C, 0.5 W | 3296W | Bourns | 3296W-1-201LF | A | 61 | 1.38 |   |
| 23-0013 | Resistor, trimmer | Trimmer, cermet, 25-turn, top adjust | 500 Ω | 10 %, 100 ppm/°C, 0.5 W | 3296W | Bourns | 3296W-1-501LF | A | 118 | 1.38 |   |
| 23-0014 | Resistor, trimmer | Trimmer, cermet, 25-turn, top adjust | 1 kΩ | 10 %, 100 ppm/°C, 0.5 W | 3296W | Bourns | 3296W-1-102LF | A | 203 | 1.38 |   |
| 23-0015 | Resistor, trimmer | Trimmer, cermet, 25-turn, top adjust | 2 kΩ | 10 %, 100 ppm/°C, 0.5 W | 3296W | Bourns | 3296W-1-202LF | A | 75 | 1.38 |   |
| 23-0016 | Resistor, trimmer | Trimmer, cermet, 25-turn, top adjust | 5 kΩ | 10 %, 100 ppm/°C, 0.5 W | 3296W | Bourns | 3296W-1-502LF | A | 140 | 1.38 |   |
| 23-0017 | Resistor, trimmer | Trimmer, cermet, 25-turn, top adjust | 10 kΩ | 10 %, 100 ppm/°C, 0.5 W | 3296W | Bourns | 3296W-1-103LF | A | 166 | 1.38 |   |
| 23-0018 | Resistor, trimmer | Trimmer, cermet, 25-turn, top adjust | 20 kΩ | 10 %, 100 ppm/°C, 0.5 W | 3296W | Bourns | 3296W-1-203LF | A | 38 | 1.38 |   |
| 23-0031 | Resistor, trimmer | Trimmer, cermet, 11-turn, SMD | 1 kΩ | 10 %, 100 ppm/°C, 0.25 W | 3224W | Bourns | 3224W-1-102E | B | 12 | 2.65 | Hard to reach with gland plate fitted |
| 23-0040 | Resistor, trimmer | Trimmer, carbon, single turn | 10 kΩ | 30 % | 6 mm | Piher | PT6KV-103A2020 | O | 0 | 0.22 | Do not use. Drift, ECN 2217 |
| 31-0101 | Capacitor, ceramic | Cap, C0G | 100 pF | 5 %, 50 V | 0805 | Murata | GRM2165C1H101JA01D | A | 1900 | 0.03 |   |
| 31-0104 | Capacitor, ceramic | Cap, C0G | 1 nF | 5 %, 50 V | 0805 | Murata | GRM2165C1H102JA01D | A | 2200 | 0.04 |   |
| 31-0107 | Capacitor, ceramic | Cap, C0G | 10 nF | 5 %, 50 V | 0805 | Murata | GRM2195C1H103JA01D | A | 1450 | 0.09 |   |
| 31-0108 | Capacitor, ceramic | Cap, C0G | 22 nF | 5 %, 50 V | 1206 | Murata | GRM3195C1H223JA01D | A | 600 | 0.16 |   |
| 31-0109 | Capacitor, ceramic | Cap, C0G | 47 nF | 5 %, 50 V | 1206 | Murata | GRM31M5C1H473JA01L | A | 540 | 0.24 |   |
| 31-0110 | Capacitor, ceramic | Cap, C0G | 100 nF | 5 %, 50 V | 1206 | Murata | GRM31C5C1H104JA01L | A | 720 | 0.31 |   |
| 31-0130 | Capacitor, ceramic | Cap, X7R | 1 nF, safety | 10 %, 2 kV | 1808 | Johanson | 202R29W102KV4E | A | 330 | 0.36 | Chassis coupling |
| 31-0141 | Capacitor, ceramic | Cap, X7R | 10 nF | 10 %, 100 V | 0805 | Murata | GRM21BR72A103KA01L | A | 1700 | 0.03 |   |
| 31-0144 | Capacitor, ceramic | Cap, X7R | 100 nF | 10 %, 50 V | 0805 | Murata | GRM21BR71H104KA01L | A | 6200 | 0.02 |   |
| 31-0145 | Capacitor, ceramic | Cap, X7R | 100 nF | 10 %, 100 V | 1206 | Murata | GRM319R72A104KA01D | A | 900 | 0.07 |   |
| 31-0148 | Capacitor, ceramic | Cap, X7R | 1 µF | 10 %, 25 V | 0805 | Murata | GRM21BR71E105KA99L | A | 3100 | 0.06 |   |
| 31-0152 | Capacitor, ceramic | Cap, X7R | 10 µF | 10 %, 25 V | 1210 | Murata | GRM32DR71E106KA12L | A | 860 | 0.41 |   |
| 31-0160 | Capacitor, ceramic | Cap, Y5V | 1 µF | +80/-20 %, 16 V | 0805 | Various | (generic) | O | 40 | 0.02 | Do not use in new designs |
| 33-0101 | Capacitor, film | Cap, polyester film | 100 nF | 5 %, 63 V | 5 mm radial | WIMA | MKS2C031001A00JSSD | A | 410 | 0.17 |   |
| 33-0102 | Capacitor, film | Cap, polyester film | 220 nF | 5 %, 63 V | 5 mm radial | WIMA | MKS2C032201A00JSSD | A | 265 | 0.2 |   |
| 33-0103 | Capacitor, film | Cap, polyester film | 470 nF | 5 %, 63 V | 5 mm radial | WIMA | MKS2C034701B00JSSD | A | 180 | 0.26 |   |
| 35-0204 | Capacitor, electrolytic / tantalum | Cap, aluminium, 105 °C | 47 µF | 20 %, 63 V | 8 x 11.5 radial | Panasonic | EEU-FC1J470 | A | 420 | 0.28 |   |
| 35-0206 | Capacitor, electrolytic / tantalum | Cap, aluminium, 105 °C | 220 µF | 20 %, 50 V | 10 x 16 radial | Panasonic | EEU-FC1H221 | A | 95 | 0.46 |   |
| 35-0221 | Capacitor, electrolytic / tantalum | Cap, tantalum | 10 µF | 10 %, 16 V | B case | KYOCERA AVX | TPSB106K016R0800 | A | 310 | 0.52 | ESR 0.8 Ω |
| 35-0224 | Capacitor, electrolytic / tantalum | Cap, tantalum | 10 µF | 10 %, 35 V | D case | KYOCERA AVX | TPSD106K035R0300 | B | 64 | 1.1 |   |
| 37-0011 | Ferrite / inductor | Ferrite bead | 220 Ω at 100 MHz | 2 A | 0805 | Murata | BLM21PG221SN1D | A | 1250 | 0.05 |   |
| 37-0012 | Ferrite / inductor | Ferrite bead | 600 Ω at 100 MHz | 0.5 A | 0805 | Murata | BLM21AG601SN1D | A | 980 | 0.05 |   |
| 37-0030 | Ferrite / inductor | Inductor, shielded | 33 µH | 1.1 A | 7.3 mm | Bourns | SRR7032-330M | B | 40 | 0.71 | LPT-60 only |
| 41-0102 | Diode / LED | Diode, switching | 1N4148W | 100 V, 150 mA | SOD-123 | Diodes Inc. | 1N4148W-7-F | A | 2800 | 0.03 |   |
| 41-0105 | Diode / LED | Diode, rectifier | S1D | 200 V, 1 A | SMA | Diodes Inc. | S1D-13-F | A | 760 | 0.07 |   |
| 41-0111 | Diode / LED | Diode, Schottky | SS16 | 60 V, 1 A | SMA | Vishay | SS16-E3/61T | A | 690 | 0.12 |   |
| 41-0114 | Diode / LED | Diode, Schottky dual series | BAT54S | 30 V, 200 mA | SOT-23 | Diodes Inc. | BAT54S-7-F | A | 530 | 0.06 |   |
| 41-0116 | Diode / LED | Diode, low leakage dual series | BAV199 | 75 V, 5 nA | SOT-23 | Diodes Inc. | BAV199-7-F | A | 210 | 0.08 |   |
| 41-0131 | Diode / LED | TVS, unidirectional | SMBJ33A | 33 V standoff, 600 W | SMB | Littelfuse | SMBJ33A | A | 880 | 0.17 |   |
| 41-0132 | Diode / LED | TVS, unidirectional | SMBJ24A | 24 V standoff, 600 W | SMB | Littelfuse | SMBJ24A | B | 130 | 0.17 | Not for 24 V bus, standoff too low |
| 41-0141 | Diode / LED | ESD diode, bidirectional | PESD12VL1BA | 12 V standoff | SOD-323 | Nexperia | PESD12VL1BA,115 | A | 1640 | 0.07 | See CDS-031 |
| 41-0142 | Diode / LED | ESD diode, bidirectional | PESD5V0S1BA | 5 V standoff | SOD-323 | Nexperia | PESD5V0S1BA,115 | A | 900 | 0.07 |   |
| 41-0161 | Diode / LED | LED, red | LTST-C170KRKT | Vf 2.0 V typ, 20 mA | 0805 | Lite-On | LTST-C170KRKT | A | 1100 | 0.06 | Bright enough at 1.5 mA |
| 41-0162 | Diode / LED | LED, green | LTST-C170KGKT | Vf 2.0 V typ, 20 mA | 0805 | Lite-On | LTST-C170KGKT | A | 1320 | 0.06 |   |
| 41-0170 | Diode / LED | Zener | BZX84C5V1 | 5.1 V, 5 % | SOT-23 | onsemi | BZX84C5V1LT1G | A | 400 | 0.04 |   |
| 43-0101 | Transistor | NPN, small signal | MMBT3904 | 40 V, 200 mA | SOT-23 | onsemi | MMBT3904LT1G | A | 1900 | 0.02 |   |
| 43-0102 | Transistor | PNP, small signal | MMBT3906 | 40 V, 200 mA | SOT-23 | onsemi | MMBT3906LT1G | A | 1750 | 0.02 |   |
| 43-0120 | Transistor | MOSFET, N-ch | 2N7002 | 60 V, 115 mA | SOT-23 | onsemi | 2N7002LT1G | A | 2400 | 0.03 |   |
| 43-0131 | Transistor | MOSFET, P-ch | BSS84 | 50 V, 130 mA | SOT-23 | onsemi | BSS84LT1G | A | 680 | 0.06 | See CDS-031 |
| 43-0134 | Transistor | MOSFET, P-ch | NTF2955 | 60 V, 1.7 A | SOT-223 | onsemi | NTF2955T1G | A | 225 | 0.48 | See CDS-031 |

… (35 more rows in the original file)

**Sheet: Resistor families**

| Fixed resistor families. Any E24 or E96 value in range may be called up without a new-part request. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| xxxx = three significant figures plus number of zeros. |   |   |   |   |   |   |   |   |
| CPN form | Description | Package | Manufacturer | Mfr part no. form | Range | Example | Status | Remarks |
| RB-xxxx | Res, thin film, 0.1 %, 25 ppm/°C, 0.125 W | 0805 | Panasonic | ERA-6AEBxxxxV | 100 Ω to 1 MΩ | RB-2001 = 2.00 kΩ = ERA-6AEB2001V | A | Factory sells E24 values under a 3-digit code (2.00 kΩ = ERA-6AEB202V). Purchasing converts. |
| RA-xxxx | Res, thin film, 0.1 %, 10 ppm/°C, 0.125 W | 0805 | Susumu | RG2012N-xxxx-B-T5 | 100 Ω to 100 kΩ | RA-4990 = 499 Ω = RG2012N-4990-B-T5 | A | As above for E24 values. Use where the drift budget needs it. |
| RF-xxxx | Res, thick film, 1 %, 100 ppm/°C, 0.125 W | 0805 | Panasonic | ERJ-6ENFxxxxV | 10 Ω to 1 MΩ | RF-1002 = 10.0 kΩ = ERJ-6ENF1002V | A | Below 100 Ω the code is written 49R9. |

**Sheet: Status codes**

| Status | Meaning |
|---|---|
| A | Preferred. Use freely in new designs. |
| B | Restricted. Existing products, or new use with Components Engineering approval. |
| O | Obsolete or barred. Not for new designs. |

## SCH-40-1184\_sheet2\_power\_RevA.pdf

[Open the file](inputs/SCH-40-1184_sheet2_power_RevA.pdf) · PDF, 40 KB

```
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
POWER BLOCK
Carried over unchanged from LPT-20, SCH-20-0962 Rev D sheet 2
TB201
1
+24V IN
2
0V
3
PE
24 VDC supply
F201
PTC 0.5 A 60 V
D201
SMBJ33A
D202
SS16
+
C201
47 µF 63 V
C202
100 nF 100 V
+24P
Sh 1
TP201
U201
TPS7A1601
IN
8
EN
5
OUT
1
FB
2
GND, PAD
4
PG 3, NC 6, DELAY 7:
no connection
R201
909 kΩ 0.1 %
R202
100 kΩ 0.1 %
C203
10 µF 25 V
C204
100 nF
+12VA
Sh 1
TP202
0VA
TP204
R203
4.75 kΩ
D203
green
C207
1 nF 2 kV
U202
MCP1703A-5.0
IN
1
OUT
3
GND
2, tab
C205
1 µF 25 V
C206
10 µF 25 V
0VA
TP203
+5VA
Sh 1
RAILS TO SHEET 1
Net
Voltage
Available
+24P
17.2 V to 31.5 V; 40 V peak for 2 ms on surge
100 mA
+12VA
12.0 V ± 2 %
40 mA
+5VA
5.0 V ± 2 %
20 mA
0VA
Signal and supply return
NOTES
1. Surge peak on +24P measured on LPT-20, test report TR-0932.
2. Input voltage at TB201 18 V to 32 V.
3. Reference designators on this sheet run from 201.  Sheet 1 runs from 101.
4. D203 lit when +12VA is up.
CAMPOSTELLA WEIGHING & CONTROLS, INC.   NORFOLK, VA
LPT-40 LOAD PIN TRANSMITTER: POWER BLOCK
DRAWING NO.
SCH-40-1184
SPECIFICATION
ES-1184 Rev B
SHEET
2 of 2
DRAWN
J. Drummond
CHECKED
S. Lane
DATE
12 May 2026
SIZE / REV
B / A
```
