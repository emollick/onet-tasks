# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CERT-0917\_schedule.pdf

[Open the file](inputs/CERT-0917_schedule.pdf) · PDF, 4 KB

```
Tellridge Measurement Systems, Product Assurance   |   CERT-0917 Issue 4   |   Controlled copy
Page 1
CERT-0917: Schedule of Controlled Components
UFX4 intrinsically safe transducer outputs, board 4471. Issue 4, 14 August 2026. Owner: Astrid Robinson, Product
Assurance.
1 Purpose
The transducer outputs are certified for Class I, Division 1, Groups C and D, T4. The items below are part of the
certified design. A change outside the limits in this schedule needs a certificate amendment. Current turnaround at
the test laboratory is 14 to 16 weeks.
2 Output parameters, each transducer output
Parameter
Value
Uo
13.1 V
Io
193 mA
Connected transducer and harness
UT-25 or UT-26 with up to 10 m of harness at 110 pF/m
3 Controlled components, each channel
Ref
Component
Limit
R9
68 Ω ±1 % wirewound, infallible
No change of value, type or spacing
D7, D8
Clamp pair, 13 V
No change of type. Two fitted
F1
Encapsulated fuse, 80 mA
No change
C21, C22
Transmit and receive coupling capacitors,
100 V minimum
Any value or dielectric, provided C21 + C22 plus clamp
capacitance is not more than 36 nF, each capacitor taken at
nominal plus tolerance. Both count, because both connect to
the clamp node through U5 under fault
T1
Isolated supply transformer
No change
PCB
Creepage and clearance around R9, D7, D8
and J3
No change to layout inside the hatched area on DWG-4471
sheet 5
4 Components not controlled
R14 and R17 are not safety components. Their values may be changed without reference to Product Assurance,
provided the 0805 footprint is kept. U4, U5 and U6 may be replaced with the same part number only.
5 Records
Issue
Date
Change
1
09-Feb-2026
First issue
2
20-Apr-2026
F1 changed from 100 mA to 80 mA
3
02-Jun-2026
Harness length raised from 5 m to 10 m
4
14-Aug-2026
C21 and C22 moved from fixed values to a combined limit
```

## DWG-4471\_sheets\_3\_7.pdf

[Open the file](inputs/DWG-4471_sheets_3_7.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
UFX4 FRONT END, ONE CHANNEL
Tellridge Measurement Systems, Houston, TX
Drawn J. Wallace   Chk A. Robinson   22-Oct-2026
DWG-4471  Rev C
Sheet 3 of 9
U4
±12 V half bridge
from transmit logic
R14
22 Ω, 1 %
C21
22 nF X7R
U5A
transmit pole
U5B
receive pole
C22
10 nF C0G
U6
AGC amplifier
to ADC
R17
10 kΩ, 1 %
RX
CL
D7, D8
clamp
R9
68 Ω infallible
J3
harness
UT-26
One of eight identical channels. Suffix U upstream, D downstream where a path is shown.
NOTES
1. Values shown are build A.
2. U5A closed and U5B open in transmit. U5A open and U5B closed in receive.
3. U4 output is held low between bursts and during receive.
4. R9, D7, D8, C21 and C22: see CERT-0917.
5. Received signal is specified at node RX, across R17.

--- page 2 of 2 ---
Path
L, mm
X, mm
Harness up, m
Harness down, m
A
189.0
113.8
0.9
2.4
B
288.5
184.2
1.1
2.6
C
288.5
184.2
1.3
2.8
D
189.0
113.8
1.5
3.0
8 INCH BODY, PATHS AND HARNESS
Tellridge Measurement Systems, Houston, TX
Drawn J. Wallace   Chk A. Robinson   22-Oct-2026
DWG-4471  Rev C
Sheet 7 of 9
Section A-A, looking downstream
A
B
C
D
Bore 7.625 in (193.7 mm). Chords at 0.809 R and 0.309 R.
Plan on path B
FLOW +
upstream
transducer
downstream
transducer
45°
X
L is face to face and includes the port recesses.
Path table, serial 0001 and prototype P1
Harness: screened twisted pair 22 AWG, 110 pF/m, P/N 480-0221.
Electronics head sits over the upstream ports.
Same transducer type at both ends of every path. Screen earthed at J3 only.
```

## FL-26-118\_cold\_soak.pdf

[Open the file](inputs/FL-26-118_cold_soak.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Tellridge Measurement Systems, Flow Laboratory, Houston   |   FL-26-118   |   30-Oct-2026
Page 1
FL-26-118: UFX4 prototype, zero-flow temperature soak and receive
level
Floyd Riley, Flow Laboratory. 30 October 2026. To: Mary Hunt. Copy: Mei Mason, Michelle Lewis, John Watkins.
1 Summary
The 8 inch prototype spool was blinded and soaked in the walk-in chamber from -40 to +60 °C. Path B zero moved
-26.1 ns between +20 and -40 °C and +13.1 ns between +20 and +60 °C. I interchanged the two transducers and
ran it again. The drift kept the same sign. Since it did not follow the transducers, I conclude that it belongs to the
spool, and that the cause is thermal convection in the blinded gas. I recommend insulating the end flanges and
repeating the soak before anyone changes the electronics.
2 Set-up
Item
Detail
Meter
UFX4 prototype P1, 8 inch Sch 80, blinded, nitrogen at 200 psig
Electronics
Board 4471-01, build A, firmware 4.5 (timing identical to 4.6)
Path used
B. Harness to DWG-4471 sheet 7
Transducers
UT-25-P03 and UT-25-P07
Zero offset register
Set to 0 for the whole test
Soak
6 h to temperature, then 1 h mean. Thermocouples top and bottom of the bore
Chamber
Walk-in 2, ±0.5 °C
3 Run 1: P03 upstream, P07 downstream (19 to 22 October)
Chamber, °C
SOS, m/s
dT, ns (1 h mean)
Std dev, ns
Change from 20 °C,
ns
Change as velocity,
mm/s
-40
312
-154.7
0.4
-26.1
-6.9
-10
332
-140.3
0.3
-11.7
-3.5
20
351
-128.6
0.3
0
0
40
362
-121.7
0.3
+6.9
+2.5
60
373
-115.5
0.4
+13.1
+4.9
4 Run 2: P07 upstream, P03 downstream (23 to 26 October)
Chamber, °C
SOS, m/s
dT, ns (1 h mean)
Std dev, ns
Change from 20 °C,
ns
Change as velocity,
mm/s
-40
312
-58.0
0.4
-10.8
-2.9
-10
332
-54.4
0.3
-7.2
-2.2
20
351
-47.2
0.3
0
0
40
362
-40.2
0.3
+7.0
+2.5
60
373
-35.5
0.4
+11.7
+4.4
The harness was not moved between runs. Only the transducers were exchanged.

--- page 2 of 2 ---
Tellridge Measurement Systems, Flow Laboratory, Houston   |   FL-26-118   |   30-Oct-2026
Page 2
5 Long soak at -40 °C, run 1 arrangement (27 October)
Hours after reaching -40 °C
Top minus bottom of bore, °C
dT, ns
1
0.9
-155.1
6
0.2
-154.7
18
less than 0.1
-153.9
6 Receive level
Peak signal across R17 at +20 °C on the natural gas loop (reference gas). The P03/P07 pair was moved from path
to path so that the path is the only variable. The loop could not be taken below 150 psig on the day.
Pressure, psig
Path A, mV
Path B, mV
Path C, mV
Path D, mV
150
3.14
2.02
2.04
2.97
300
5.96
3.88
3.87
5.62
600
11.89
7.53
7.52
10.96
1000
19.13
12.34
12.52
18.30
Acoustic transfer across the path, after the response of the transducers is taken out, was constant within 3 % from
-40 to +60 °C at fixed pressure (FL-26-104).
7 Open items
Flange insulation kit on order, due 20 November. Chamber 2 is booked by the 12 inch program from 16 to 27
November.
```

## LR-2611-07\_sweeps.csv

[Open the file](inputs/LR-2611-07_sweeps.csv) · CSV table, 762 KB

| # KEYWAVE ZA-4400 IMPEDANCE ANALYZER  EXPORT v3.2 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Operator: J WATKINS   Station: XDCR LAB 2   Job: LR-2611-07 |   |   |   |   |   |   |
| # Level 500 mV rms | linear sweep | 201 pts | 80.0-180.0 kHz | averaging 16 |   |   |
| # OPEN/SHORT/LOAD performed at analyzer BNC 02-Nov-2026 07:10. Fixture: pressure pot PP-3 | N2 at 300 psig | lead RG-178B/U 2.0 m |   |   |   |   |
| # Port extension: OFF |   |   |   |   |   |   |
| # Columns: serial | seq | step | pot\_temp\_C | freq\_Hz | Zmag\_ohm | Zphase\_deg |
| # BLOCK UT-25-P03 seq 1 02-Nov-2026 08:05 |   |   |   |   |   |   |
| UT-25-P03 | 1 | START | 20.1 | 80000 | 1261.34 | -89.455 |
| UT-25-P03 | 1 | START | 20.1 | 80500 | 1251.60 | -89.360 |
| UT-25-P03 | 1 | START | 20.1 | 81000 | 1236.33 | -89.336 |
| UT-25-P03 | 1 | START | 20.1 | 81500 | 1226.88 | -89.343 |
| UT-25-P03 | 1 | START | 20.1 | 82000 | 1221.60 | -89.278 |
| UT-25-P03 | 1 | START | 20.1 | 82500 | 1209.99 | -89.281 |
| UT-25-P03 | 1 | START | 20.1 | 83000 | 1199.30 | -89.329 |
| UT-25-P03 | 1 | START | 20.1 | 83500 | 1190.05 | -89.274 |
| UT-25-P03 | 1 | START | 20.1 | 84000 | 1180.09 | -89.168 |
| UT-25-P03 | 1 | START | 20.1 | 84500 | 1176.23 | -89.106 |
| UT-25-P03 | 1 | START | 20.1 | 85000 | 1162.89 | -89.274 |
| UT-25-P03 | 1 | START | 20.1 | 85500 | 1154.36 | -89.218 |
| UT-25-P03 | 1 | START | 20.1 | 86000 | 1143.96 | -89.225 |
| UT-25-P03 | 1 | START | 20.1 | 86500 | 1136.06 | -89.257 |
| UT-25-P03 | 1 | START | 20.1 | 87000 | 1129.09 | -89.061 |
| UT-25-P03 | 1 | START | 20.1 | 87500 | 1118.77 | -89.101 |
| UT-25-P03 | 1 | START | 20.1 | 88000 | 1109.00 | -89.057 |
| UT-25-P03 | 1 | START | 20.1 | 88500 | 1100.18 | -89.109 |
| UT-25-P03 | 1 | START | 20.1 | 89000 | 1091.04 | -88.900 |
| UT-25-P03 | 1 | START | 20.1 | 89500 | 1083.17 | -88.990 |
| UT-25-P03 | 1 | START | 20.1 | 90000 | 1073.36 | -88.935 |
| UT-25-P03 | 1 | START | 20.1 | 90500 | 1066.36 | -88.993 |
| UT-25-P03 | 1 | START | 20.1 | 91000 | 1057.44 | -88.934 |
| UT-25-P03 | 1 | START | 20.1 | 91500 | 1044.43 | -88.842 |
| UT-25-P03 | 1 | START | 20.1 | 92000 | 1039.73 | -88.859 |
| UT-25-P03 | 1 | START | 20.1 | 92500 | 1032.63 | -88.806 |
| UT-25-P03 | 1 | START | 20.1 | 93000 | 1023.99 | -88.683 |
| UT-25-P03 | 1 | START | 20.1 | 93500 | 1012.88 | -88.819 |
| UT-25-P03 | 1 | START | 20.1 | 94000 | 1004.66 | -88.679 |
| UT-25-P03 | 1 | START | 20.1 | 94500 | 995.40 | -88.772 |
| UT-25-P03 | 1 | START | 20.1 | 95000 | 987.97 | -88.622 |
| UT-25-P03 | 1 | START | 20.1 | 95500 | 982.73 | -88.587 |
| UT-25-P03 | 1 | START | 20.1 | 96000 | 969.16 | -88.521 |
| UT-25-P03 | 1 | START | 20.1 | 96500 | 962.91 | -88.542 |
| UT-25-P03 | 1 | START | 20.1 | 97000 | 955.08 | -88.446 |
| UT-25-P03 | 1 | START | 20.1 | 97500 | 946.93 | -88.456 |
| UT-25-P03 | 1 | START | 20.1 | 98000 | 938.41 | -88.258 |
| UT-25-P03 | 1 | START | 20.1 | 98500 | 928.36 | -88.226 |
| UT-25-P03 | 1 | START | 20.1 | 99000 | 920.47 | -88.158 |
| UT-25-P03 | 1 | START | 20.1 | 99500 | 913.94 | -88.146 |
| UT-25-P03 | 1 | START | 20.1 | 100000 | 902.83 | -87.992 |
| UT-25-P03 | 1 | START | 20.1 | 100500 | 894.00 | -88.044 |
| UT-25-P03 | 1 | START | 20.1 | 101000 | 886.81 | -88.009 |
| UT-25-P03 | 1 | START | 20.1 | 101500 | 878.41 | -87.920 |
| UT-25-P03 | 1 | START | 20.1 | 102000 | 868.74 | -87.755 |
| UT-25-P03 | 1 | START | 20.1 | 102500 | 857.24 | -87.737 |
| UT-25-P03 | 1 | START | 20.1 | 103000 | 852.06 | -87.534 |
| UT-25-P03 | 1 | START | 20.1 | 103500 | 841.00 | -87.572 |
| UT-25-P03 | 1 | START | 20.1 | 104000 | 832.98 | -87.412 |
| UT-25-P03 | 1 | START | 20.1 | 104500 | 823.97 | -87.325 |
| UT-25-P03 | 1 | START | 20.1 | 105000 | 816.19 | -87.219 |
| UT-25-P03 | 1 | START | 20.1 | 105500 | 805.51 | -87.004 |
| UT-25-P03 | 1 | START | 20.1 | 106000 | 795.93 | -86.950 |

… (16,953 more rows in the original file)

## LR-2611-07\_transducer\_report.docx

[Open the file](inputs/LR-2611-07_transducer_report.docx) · Word document, 38 KB

**LR-2611-07: UT-26 transducers for UFX4 serial 0001, impedance sweeps and pairing**

Prepared by John Watkins, Transducer Laboratory. Copy: Mary Hunt, Keoni Nichols, Floyd Riley.

#### 1 What was done

Twelve UT-26 units (lot 26-31) and the two UT-25 units from the prototype spool were swept for impedance in pressure pot PP-3, in nitrogen at 300 psig. Each unit went through +20 (START), -40, -10, +40, +60 and +20 °C (RETURN), in that order, with a 6 hour soak at each step before sweeping. The same units stayed in the pot for the whole sequence. Raw data: LR-2611-07_sweeps.csv.

#### 2 Set-up

| **Item**          | **Detail**                                                                                      |
|-------------------|-------------------------------------------------------------------------------------------------|
| Analyzer          | Keywave ZA-4400, S/N 20417, cal due 14-Mar-2027                                                 |
| Sweep             | 80 to 180 kHz in 500 Hz steps, 500 mV rms                                                       |
| Compensation      | Open, short and load at the analyzer BNC                                                        |
| Lead to the units | RG-178B/U, 2.0 m, 95 pF/m; same lead for all units and all steps                                |
| Temperature       | Pot thermocouple, ±0.3 °C                                                                       |
| Pressure effect   | Checked on UT-25-P03, 100 to 1000 psig: motional resistance moved less than 1 %. Not corrected. |

UT-26-0422 at +40 °C was stopped at 98 kHz to reseat the pot door seal and then run again. Both blocks are in the file.

#### 3 Acceptance to TP-114

TP-114 accepts on the 20 °C START sweep: series resonance 124.0 to 126.5 kHz, Q 13 to 20, no second resonance within 8 kHz. The other temperature steps are recorded for the engineering file and have no limits in TP-114 Rev 6.

| **Serial** | **Series resonance, kHz** | **Q** | **Result**               |
|------------|---------------------------|-------|--------------------------|
| UT-26-0412 | 124.92                    | 16.5  | Accept                   |
| UT-26-0413 | 125.06                    | 17.4  | Accept                   |
| UT-26-0415 | 125.48                    | 18.1  | Accept                   |
| UT-26-0416 | 124.55                    | 15.8  | Accept                   |
| UT-26-0418 | 125.71                    | 17.0  | Accept                   |
| UT-26-0421 | 124.60                    | 17.8  | Accept                   |
| UT-26-0422 | 125.40                    | 15.6  | Accept                   |
| UT-26-0424 | 125.02                    | 16.9  | Accept                   |
| UT-26-0426 | 125.78                    | 18.4  | Accept                   |
| UT-26-0429 | 125.10                    | 16.4  | Accept                   |
| UT-26-0430 | 124.88                    | 17.2  | Accept                   |
| UT-26-0433 | 125.66                    | 17.6  | Accept                   |
| UT-25-P03  | 125.33                    | 17.5  | Prototype, for reference |
| UT-25-P07  | 125.12                    | 16.0  | Prototype, for reference |

#### 4 Pairing

TP-114 section 4 pairs units whose 20 °C series resonances are within 100 Hz. Proposed for serial 0001:

| **Path** | **Upstream** | **Downstream** | **Difference, Hz** |
|----------|--------------|----------------|--------------------|
| A        | UT-26-0413   | UT-26-0429     | 41                 |
| B        | UT-26-0412   | UT-26-0430     | 38                 |
| C        | UT-26-0416   | UT-26-0421     | 50                 |
| D        | UT-26-0418   | UT-26-0433     | 50                 |

Spares: UT-26-0415, 0422, 0424, 0426. All twelve units are in stores, location X-14, tagged by serial. No more units from this lot until February.

## SPEC-310\_RevD\_UFX4.docx

[Open the file](inputs/SPEC-310_RevD_UFX4.docx) · Word document, 39 KB

**UFX4 Four-Path Ultrasonic Gas Flow Meter**

Product Performance Specification, SPEC-310 Rev D

| **Rev** | **Date**    | **Change**                                                                  | **By**     |
|---------|-------------|-----------------------------------------------------------------------------|------------|
| A       | 12-Jan-2026 | First issue                                                                 | M. Lewis   |
| B       | 30-Mar-2026 | Ambient lower limit moved from -25 to -40 °C (Bakken and Alberta customers) | M. Lewis   |
| C       | 06-Jul-2026 | Section 6 power and comms added                                             | J. Wallace |
| D       | 18-Sep-2026 | 5.4 added (field replacement); 5.3 reworded; Table 2 recalculated           | M. Lewis   |

#### 1 Scope

This specification sets performance for the UFX4 meter electronics, transducers and firmware in 6 to 24 inch bodies. Serial 0001 is an 8 inch, Schedule 80 body. The same front-end board is used in every size and every channel.

"Shall" marks a requirement. "Should" marks a goal. Where the two cannot be met together, the requirement governs, and any goal that is missed is reported to Product Management with the amount of the shortfall.

#### 2 Reference documents

- AGA Report No. 9, Measurement of Gas by Multipath Ultrasonic Meters

- AGA Report No. 10, Speed of Sound in Natural Gas and Other Related Hydrocarbon Gases

- CERT-0917, Schedule of Controlled Components, UFX4 intrinsically safe outputs

- TP-114, Transducer Acceptance and Pairing

- DWG-4471, UFX4 front-end schematic, path geometry and harness

#### 3 Environment

| **Item**                                 | **Requirement**                                                              |
|------------------------------------------|------------------------------------------------------------------------------|
| 3.1 Ambient, electronics and transducers | -40 to +60 °C operating, transducers and electronics at the same temperature |
| 3.2 Storage                              | -45 to +70 °C                                                                |
| 3.3 Humidity                             | 5 to 95 % RH, non-condensing                                                 |
| 3.4 Vibration                            | IEC 60068-2-6, 10 to 150 Hz, 1 g                                             |
| 3.5 Enclosure                            | NEMA 4X / IP66                                                               |
| 3.6 EMC                                  | IEC 61326-1, industrial                                                      |

#### 4 Operating range

| **Item**          | **Requirement**                                                                         |
|-------------------|-----------------------------------------------------------------------------------------|
| 4.1 Line pressure | 100 to 1480 psig                                                                        |
| 4.2 Gas velocity  | -100 to +100 ft/s                                                                       |
| 4.3 Gas           | Pipeline-quality natural gas, 0.56 to 0.65 relative density                             |
| 4.4 Update        | Velocity sampled at least once per second; 24 firings per direction per path per update |
| 4.5 Turndown      | 100:1                                                                                   |

Table 2. Speed of sound for converting timing error to velocity error (reference gas, 100 psig). Use these figures for every compliance calculation in section 5.

| **Temperature, °C** | **-40** | **-10** | **20** | **40** | **60** |
|---------------------|---------|---------|--------|--------|--------|
| Speed of sound, m/s | 385     | 409     | 431    | 445    | 458    |

#### 5 Measurement performance

##### 5.1 Zero setting

Each path shall be zeroed once, at dry calibration, at 20 °C with the meter blinded and filled with nitrogen. The firmware holds one zero offset per path. It is not corrected for temperature.

##### 5.2 Zero stability with temperature

After dry calibration, electronics and transducers together shall use no more than one quarter of the AGA Report No. 9 zero-flow limit for an individual path, on every path, at any temperature in 3.1.

##### 5.3 Received signal

At the lowest line pressure in 4.1 and any temperature in 3.1, the peak received signal across R17 shall exceed the detection floor of 250 µV. It should exceed that floor by at least 6 dB. The upper limit at 1480 psig is 60 mV peak (AGC minimum gain).

##### 5.4 Transducer replacement in the field

Any single transducer may be replaced on site with any accepted unit from stock, without re-zeroing the meter. After the change the path zero-flow reading shall remain inside the full AGA Report No. 9 zero-flow limit for an individual path, at any temperature in 3.1. This applies to either end of any path.

##### 5.5 Component tolerance

5.2 and 5.4 shall be met by at least 99 % of production boards, shown by Monte Carlo analysis using the tolerances in the front-end options sheet. 5.3 is assessed at nominal values.

##### 5.6 Path-to-path speed of sound

The spread between paths shall comply with AGA Report No. 9 at zero flow. Verified at dry calibration.

##### 5.7 Accuracy after flow calibration

±0.1 % of reading from 0.1 qmax to qmax; ±0.2 % from qt to 0.1 qmax. Repeatability 0.05 % above qt.

#### 6 Power, outputs and communications

| **Item**                     | **Requirement**                                        |
|------------------------------|--------------------------------------------------------|
| 6.1 Supply                   | 10.5 to 36 V DC, 11 W maximum                          |
| 6.2 Frequency outputs        | 2 isolated, 0 to 5 kHz, forward and reverse            |
| 6.3 Serial                   | 2 x RS-485, Modbus RTU and ASCII, 1200 to 115 200 baud |
| 6.4 Ethernet                 | 10/100BASE-T, Modbus TCP                               |
| 6.5 Event log                | 3000 events, sealed, per API MPMS 21.1                 |
| 6.6 Firmware for serial 0001 | 4.6, frozen 23-Oct-2026                                |

#### 7 Verification

| **Clause**         | **Method**                                              | **Owner**         |
|--------------------|---------------------------------------------------------|-------------------|
| 5.2, 5.3, 5.4, 5.5 | Simulation before board order; oven test on serial 0001 | Electronics       |
| 5.6, 5.7           | Dry calibration and flow calibration                    | Flow Laboratory   |
| 3.4, 3.5, 3.6      | Type test                                               | Product Assurance |
| 6                  | Bench test, first five boards                           | Electronics       |

## UFX4\_DR2\_frontend.cir

[Open the file](inputs/UFX4_DR2_frontend.cir) · CIR file, 2 KB

```
* UFX4 FRONT END - DR2 SIMULATION - BUILD A
* File UFX4_DR2_frontend.cir   J. Wallace   11-Aug-2026
* One firing: upstream channel transmits, downstream channel receives.
* Refs per DWG-4471 sheet 3. Suffix U = upstream channel, D = downstream.
* Time of flight left out (same both ways), so the arrival starts at t=0.
*
.param R14=22 C21=22n R17=10k C22=10n
.param RDRV=4 RONT=16 RONR=45 COFFT=12p COFFR=8p
.param CIN=68p CCL=330p R9=68
* Harness: 200 pF each end until the drawing is issued
.param CHU=200p CHD=200p
* Transducer: nominal UT-26 at 20 C, same model at both ends
.param C0=1.1n RM=425 LM=9.1992m CM=176.227p
* Acoustic hop: received force is proportional to the motional current of
* the sender. KHOP set for an inner path, 100 psig.
.param KHOP=0.134
*
* ---- burst, 4 cycles at 125 kHz
VDRVU srcu 0 PWL(
+ 0 0 0.1u 12 4u 12 4.1u -12
+ 8u -12 8.1u 12 12u 12 12.1u -12
+ 16u -12 16.1u 12 20u 12 20.1u -12
+ 24u -12 24.1u 12 28u 12 28.1u -12
+ 32u -12 32.1u 0 )
*
* ---- upstream channel, transmitting (U5A closed, U5B open)
RDRVU srcu u1 {RDRV}
R14U  u1 u2 {R14}
C21U  u2 u3 {C21}
RU5AU u3 ux {RONT}
CU5BU ux u5 {COFFR}
C22U  u5 rxu {C22}
R17U  rxu 0 {R17}
CINU  rxu 0 {CIN}
CCLU  ux 0 {CCL}
R9U   ux tu {R9}
CHARU tu 0 {CHU}
* transducer, upstream
C0U   tu 0 {C0}
RMU   tu mu1 {RM}
LMU   mu1 mu2 {LM}
CMU   mu2 mu3 {CM}
VSENU mu3 0 0
*
* ---- downstream channel, receiving (U5A open, U5B closed)
RDRVD 0 d1 {RDRV}
R14D  d1 d2 {R14}
C21D  d2 d3 {C21}
CU5AD d3 dx {COFFT}
RU5BD dx d5 {RONR}
C22D  d5 rxd {C22}
R17D  rxd 0 {R17}
CIND  rxd 0 {CIN}
CCLD  dx 0 {CCL}
R9D   dx td {R9}
CHARD td 0 {CHD}
* transducer, downstream, with received force in the motional arm
C0D   td 0 {C0}
RMD   td md1 {RM}
LMD   md1 md2 {LM}
CMD   md2 md3 {CM}
HHOPD md3 0 VSENU {KHOP}
*
* Bleeds so every node has a DC path
RB1 u3 0 1G
RB2 u5 0 1G
RB3 mu2 0 1G
RB4 d3 0 1G
RB5 d5 0 1G
RB6 md2 0 1G
RB7 ux 0 1G
RB8 dx 0 1G
*
.tran 20n 400u 0 20n
.options reltol=1e-5
.meas tran RXPK MAX V(rxd)
.end
*
* DR2 NOTE (14-Aug-2026): second run made with the two ends exchanged and
* the records correlated. dT = 0.000 ns at -40, 20 and 60 C.
* RXPK 1.48 mV at 100 psig.
```

## UFX4\_FE\_options\_R3.xlsx

[Open the file](inputs/UFX4_FE_options_R3.xlsx) · Excel workbook, 9 KB

**Sheet: FE BOM**

| UFX4 front end, one channel (board 4471-02, 8 channels). Build A as fitted on prototype |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ref | Description | Value | Tolerance | Tellridge P/N | Function | Open to change? |
| U4 | MOSFET half-bridge driver, ±12 V rails | output resistance, see Switches |   | 611-0442 | Transmit drive | No |
| R14 | Thick film 0805 | 22 Ω | 1 % | 210-0220 | Transmit series resistor | Yes |
| C21 | X7R 0805 100 V | 22 nF | 10 % | 225-2230 | Transmit coupling | Yes |
| U5A | HV analog switch, transmit pole | see Switches |   | 611-0518 | Closed in transmit, open in receive | No |
| U5B | HV analog switch, receive pole | see Switches |   | 611-0518 | Open in transmit, closed in receive | No |
| C22 | C0G 0805 100 V | 10 nF | 5 % | 225-1035 | Receive coupling | Yes |
| R17 | Thick film 0805 | 10 kΩ | 1 % | 210-1002 | Receiver termination, at U6 input | Yes |
| U6 | AGC amplifier, high impedance input | 68 pF to ground incl. layout |   | 611-0377 | Receiver | No |
| D7, D8 | Clamp to ground, both polarities | 330 pF total at working bias |   | 305-0120 | Intrinsic safety clamp | No (CERT-0917) |
| R9 | Wirewound, infallible | 68 Ω | 1 % | 219-0680 | Intrinsic safety limiting resistor | No (CERT-0917) |
| J3 | Transducer connector |   |   | 440-0093 | To harness | No |

**Sheet: Approved options**

| Parts approved and in stock for R14, R17, C21, C22 (Maria Howard, Supply Chain, 04-Nov-2026) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Type | Value | Tolerance | Dielectric / rating | P/N | On hand | Note |
| Resistor 0805 | 22 Ω | 1 % | 0.25 W | 210-0220 | 9400 |   |
| Resistor 0805 | 47 Ω | 1 % | 0.25 W | 210-0470 | 5100 |   |
| Resistor 0805 | 100 Ω | 1 % | 0.25 W | 210-1000 | 18200 |   |
| Resistor 0805 | 150 Ω | 1 % | 0.25 W | 210-1500 | 7700 |   |
| Resistor 0805 | 220 Ω | 1 % | 0.25 W | 210-2200 | 11800 |   |
| Resistor 0805 | 330 Ω | 1 % | 0.25 W | 210-3300 | 8800 |   |
| Resistor 0805 | 390 Ω | 1 % | 0.25 W | 210-3900 | 4600 |   |
| Resistor 0805 | 470 Ω | 1 % | 0.25 W | 210-4700 | 12900 |   |
| Resistor 0805 | 560 Ω | 1 % | 0.25 W | 210-5600 | 4100 |   |
| Resistor 0805 | 680 Ω | 1 % | 0.25 W | 210-6800 | 6900 |   |
| Resistor 0805 | 820 Ω | 1 % | 0.25 W | 210-8200 | 5200 |   |
| Resistor 0805 | 1.0 kΩ | 1 % | 0.25 W | 210-1001 | 21000 |   |
| Resistor 0805 | 1.2 kΩ | 1 % | 0.25 W | 210-1201 | 6300 |   |
| Resistor 0805 | 1.5 kΩ | 1 % | 0.25 W | 210-1501 | 7200 |   |
| Resistor 0805 | 2.2 kΩ | 1 % | 0.25 W | 210-2201 | 9900 |   |
| Resistor 0805 | 4.7 kΩ | 1 % | 0.25 W | 210-4701 | 13400 |   |
| Resistor 0805 | 10 kΩ | 1 % | 0.25 W | 210-1002 | 22500 |   |
| Capacitor 0805 | 4.7 nF | 5 % | C0G, 100 V | 225-4725 | 3900 |   |
| Capacitor 0805 | 10 nF | 5 % | C0G, 100 V | 225-1035 | 8200 |   |
| Capacitor 0805 | 15 nF | 5 % | C0G, 100 V | 225-1535 | 4400 |   |
| Capacitor 0805 | 22 nF | 10 % | X7R, 100 V | 225-2230 | 15100 | No C0G in 0805 at this value |
| Capacitor 0805 | 47 nF | 10 % | X7R, 100 V | 225-4730 | 12700 |   |
| Capacitor 0805 | 100 nF | 10 % | X7R, 50 V | 225-1040 | 31000 |   |

**Sheet: Switches**

| Driver and switch data (from vendor sheets, ±12 V rails) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Device | Parameter | Min | Typ | Max | Unit | Condition / note |
| U4 | Output resistance, high or low side | 3 | 4 | 5 | Ω | Output held low between bursts. Channel to channel in one package: within 0.1 Ω of mean |
| U5A | On resistance, transmit pole | 13 | 16 | 20 | Ω | 25 °C. Channel to channel in one package: within 0.25 Ω of mean |
| U5A | On resistance, transmit pole |   | 12.4 |   | Ω | -40 °C |
| U5A | On resistance, transmit pole |   | 19.4 |   | Ω | +85 °C |
| U5B | On resistance, receive pole | 36 | 45 | 56 | Ω | 25 °C. Channel to channel in one package: within 0.5 Ω of mean |
| U5B | On resistance, receive pole |   | 34.8 |   | Ω | -40 °C |
| U5B | On resistance, receive pole |   | 54.5 |   | Ω | +85 °C |
| U5A | Off capacitance, transmit pole |   | 12 |   | pF | Across the open contact |
| U5B | Off capacitance, receive pole |   | 8 |   | pF | Across the open contact |
| U4, U5 | Package assignment |   |   |   |   | Both ends of a path share one U4 and one U5 package |

## UFX4\_fw46\_timing.eml

[Open the file](inputs/UFX4_fw46_timing.eml) · email, 2 KB

```
From: Mei Mason <mei.mason@tellridgemeasurement.com>
To: Keoni Nichols <keoni.nichols@tellridgemeasurement.com>
Cc: Mary Hunt <mary.hunt@tellridgemeasurement.com>
Date: Thu, 05 Nov 2026 09:26:14 -0600
Subject: UFX4 fw 4.6 - how timing works, for your sim

Keoni,

You asked what the firmware does with the two waveforms. This is 4.6 as
frozen on 23 October. It stays frozen for serial 0001.

Transmit
- 4 cycles of square wave at 125.000 kHz, +12 V then -12 V, starting
  high, 100 ns edges. Same burst at every temperature and on every path.
- Upstream and downstream firings alternate. One end's channel
  transmits while the other end's channel receives.

Timing
- We take the direct arrival in each direction, whole burst including
  the tail (gate is 400 us from first arrival).
- dT is the lag at the peak of the cross-correlation between the
  upstream record and the downstream record, interpolated between
  samples. We do not time one zero crossing and we do not use the phase
  at 125 kHz.
- dT = t_up - t_dn. t_up is the trip against positive flow, so the
  downstream transducer transmits and the upstream one receives.

Velocity on a path
- v = L^2 / (2 X) * (t_up - t_dn) / (t_up * t_dn)
  L is the face-to-face path length and X the axial distance, both on
  DWG-4471 sheet 7. At zero flow t_up and t_dn are both L/c for this
  purpose.

Zero offset
- One number per path in ns, range +/-999.9, loaded at dry cal. It is
  subtracted from dT before the velocity calculation.

Averaging cuts random jitter: 24 firings each way per update. It does
nothing for a fixed offset.

If you send me a deck I will run it here against the 4.6 correlator, so
please make it one I can run as is. Transfer of the record is easy if
you call the receive nodes something obvious.

Mei
```
