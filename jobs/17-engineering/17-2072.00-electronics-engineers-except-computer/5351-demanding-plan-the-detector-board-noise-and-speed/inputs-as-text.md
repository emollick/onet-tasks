# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## APL-02\_extract\_parts.xlsx

[Open the file](inputs/APL-02_extract_parts.xlsx) · Excel workbook, 9 KB

**Sheet: Op amps**

| Approved parts list APL-02, extract: single op amps. Issued 2026-01-12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Values at ±5 V and 25 °C unless noted. GBW is the gain-bandwidth product at high gain. Noise is above the 1/f corner. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RBS P/N | Description | Input type | Package | Supply, total V min–max | GBW, MHz | Min stable noise gain | en, nV/√Hz | in, pA/√Hz | Ib typ | Ib max over temp | Input capacitance, CM + diff, pF | Output swing min, 1 kΩ, ±5 V | Iq typ, mA | Status | Stock, pcs |
| U-1098 | Voltage feedback, general purpose | JFET | SOIC-8 | 4.5–24 | 65 | 1 | 9.5 | 0.0006 | 3 pA | 0.6 nA | 6.5 | ±3.7 V | 6.4 | Active | 410 |
| U-1104 | Voltage feedback, wideband, unity stable | JFET | SOIC-8 | 9–12 | 230 | 1 | 7 | 0.0015 | 3 pA | 0.9 nA | 3.5 | ±3.3 V | 13 | Active | 655 |
| U-1121 | Voltage feedback, low noise, decompensated | Bipolar | SOIC-8 | 9–12 | 1750 | 10 | 1.1 | 2.8 | 15 µA | 32 µA | 3.9 | ±3.3 V | 16 | Obsolete, no new use | 0 |
| U-1133 | Voltage feedback, precision low noise | JFET | SOIC-8 | 9–36 | 22 | 1 | 3.2 | 0.0008 | 2 pA | 0.5 nA | 14 | ±3.6 V | 7 | Active | 180 |
| U-1150 | Voltage feedback, ultra low noise | Bipolar | SOIC-8 | 8–36 | 20 | 1 | 0.9 | 1.4 | 90 nA (into pins) | 250 nA | 18 | ±3.4 V | 7.6 | Active | 240 |
| U-1166 | Current feedback, high slew | Bipolar | SOIC-8 | 9–12 | n/a (CFA, 900 MHz at gain 2) | n/a | 1.8 | 18 (inverting) | 12 µA | 40 µA | 1.6 | ±3.5 V | 9.5 | Active | 320 |
| U-1187 | Voltage feedback, wideband, decompensated | JFET | SOIC-8 | 9–12 | 1600 | 7 | 4.8 | 0.0015 | 2 pA | 0.9 nA | 5.2 | ±3.3 V | 14 | Active | 275 |
| U-1192 | Voltage feedback, wideband, decompensated | Bipolar | SOIC-8 | 9–12 | 3900 | 12 | 0.85 | 2.5 | 19 µA (into pins) | 36 µA | 3.7 | ±3.3 V | 18.1 | Active | 300 |
| U-1201 | Voltage feedback, wideband, decompensated | CMOS | SOIC-8 | 3.1–5.25 | 4000 | 10 | 4 | 0.005 | 3 fA | 0.9 pA | 0.6 | n/a at ±5 V | 16.5 | Active | 150 |
| U-1205 | Voltage feedback, SiGe, low noise | Bipolar | DFN-8 2x2 | 2.5–5.25 | 4000 | 10 | 1 | 2.7 | 12 µA | 25 µA | 2 | n/a at ±5 V | 19 | Active | 90 |
| U-1210 | Voltage feedback, wideband, decompensated | JFET | DFN-8 3x3 | 6–13 | 2700 | 7 | 2.2 | 0.003 | 4 pA | 0.3 nA | 2.4 | ±3.6 V | 27.7 | Active | 120 |

**Sheet: Passives**

| APL-02 extract: 0603 and 1206 passives held for DB-4417 |   |   |   |   |
|---|---|---|---|---|
| Series | Case | Values held | Tolerance | Remark |
| Thin film resistor | 0603 | E96, 10.0 Ω to 301 kΩ | 1%, 25 ppm/°C | 0.1 W. Includes 0 Ω link |
| C0G capacitor, RF | 0603 | 0.5, 0.8, 1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2 pF | ±0.1 pF to 4.7 pF, ±0.25 pF above |   |
| C0G capacitor | 0603 | E24, 10 pF to 1.0 nF | 5% (E12 also 2%) | 50 V |
| X7R capacitor | 0603 | 1 nF to 100 nF, E6 | 10% | 50 V |
| X7R capacitor | 1206 | 1.0, 2.2, 4.7, 10 µF | 10% | 25 V. C10 and C15 pads are 1206 |

**Sheet: Detectors**

| APL-02 extract: photodiodes used in head DH-3 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| RBS P/N | Ref | Type | Active area | Cut-off wavelength | Used at | Responsivity at laser line | Reverse voltage, absolute max | Operating temperature |
| PD-3070 | D1 | InGaAs PIN | 3.0 mm dia | 1.70 µm | 1,550 nm | 0.98 A/W | 10 V | –40 to +85 °C |
| PD-2110 | D2 | Extended InGaAs PIN | 1.0 mm dia | 2.2 µm | 2,050 nm | 1.15 A/W | 2.5 V | –40 to +85 °C |

## DB-4417\_RevD\_BOM.xlsx

[Open the file](inputs/DB-4417_RevD_BOM.xlsx) · Excel workbook, 7 KB

**Sheet: BOM Rev D**

| DB-4417 Rev D   Detector board, 2-channel NIR   Bill of materials |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Released 2021-06-18, ECN 21-076. Qty per board. |   |   |   |   |   |   |
| Item | Ref des | Description | Case | RBS P/N | Qty | Remark |
| 1 | C1 | Capacitor, C0G RF, 4.7 pF | 0603 | CP-1047 | 1 |   |
| 2 | C2 | Capacitor, C0G RF, 1.0 pF | 0603 | CP-1010 | 1 |   |
| 3 | C3, C5 | Capacitor, C0G, 270 pF | 0603 | CP-2271 | 2 |   |
| 4 | C4, C6 | Capacitor, C0G, 56 pF | 0603 | CP-2560 | 2 |   |
| 5 | C10 | Capacitor, X7R, 10 µF, 25 V | 1206 | CP-5106 | 1 |   |
| 6 | C15 | Capacitor, 1206 | 1206 | – | 0 | DNP |
| 7 | C20–C24, C40–C42 | Capacitor, X7R, 100 nF | 0603 | CP-4104 | 8 | Op amp decoupling |
| 8 | C25–C29, C43–C45 | Capacitor, X7R, 10 nF | 0603 | CP-4103 | 8 | Op amp decoupling |
| 9 | C30, C32 | Capacitor, polymer, 22 µF, 25 V | 7343 | CP-6226 | 2 |   |
| 10 | C31, C33 | Capacitor, X7R, 10 µF, 25 V | 1206 | CP-5106 | 2 |   |
| 11 | C50–C57 | Capacitor, X7R, 100 nF | 0603 | CP-4104 | 8 | U5, U6 |
| 12 | C58, C59 | Capacitor, X7R, 10 µF, 25 V | 1206 | CP-5106 | 2 | U5 reference |
| 13 | J1 | Header, 6 way, 2.54 mm, locking | THT | CN-0606 | 1 | Mates W3 P1 |
| 14 | J2 | Header, 3 way, 3.96 mm | THT | CN-0303 | 1 |   |
| 15 | J3 | Header, 20 way, shrouded | THT | CN-2020 | 1 |   |
| 16 | R1 | Resistor, thin film, 22.0 kΩ, 1% | 0603 | RS-2202 | 1 |   |
| 17 | R2 | Resistor, thin film, 100 kΩ, 1% | 0603 | RS-1003 | 1 | Was RS-8252 to Rev C |
| 18 | R10 | Resistor, thin film, 3.01 kΩ, 1% | 0603 | RS-3011 | 1 |   |
| 19 | R11 | Resistor, thin film, 2.00 kΩ, 1% | 0603 | RS-2001 | 1 |   |
| 20 | R12 | Resistor, thin film, 1.00 kΩ, 1% | 0603 | RS-1001 | 1 |   |
| 21 | R15 | Resistor, 0603 | 0603 | – | 0 | DNP |
| 22 | R30–R37 | Resistor, thin film, 33.2 Ω, 1% | 0603 | RS-33R2 | 8 | U5 data lines |
| 23 | RN1, RN2 | Network, 3 x 1.00 kΩ, 0.1% matched | SOIC-8N | RN-3001 | 2 |   |
| 24 | U1, U2, U3, U4 | Op amp, JFET, wideband, unity stable | SOIC-8 | U-1104 | 4 |   |
| 25 | U5 | ADC, 16 bit, 10 MS/s, 2 channel | QFN-48 | U-2060 | 1 |   |
| 26 | U6 | DAC, dual, clamp | SOT-23-8 | U-2210 | 1 |   |
| 27 | U7 | Regulator, LDO, +5 V | SOT-223 | U-3105 | 1 |   |
| 28 | U8 | Regulator, LDO, –5 V | SOT-223 | U-3106 | 1 |   |
| 29 | TP1–TP6 | Test point, loop | THT | TP-0001 | 6 |   |
| 30 | PCB | Board, 4 layer, FR-4, 1.6 mm |   | PC-4417D | 1 |   |
| 31 | – | Conformal coat, acrylic |   | CH-0031 | A/R | Mask J1–J3, TP1–TP6 |

## DB-4417\_RevD\_schematic.pdf

[Open the file](inputs/DB-4417_RevD_schematic.pdf) · PDF, 51 KB

```
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
A
A
B
B
C
C
D
D
E
E
F
F
ROARING BROOK SORTING SYSTEMS, INC.
Scranton, Pennsylvania
DETECTOR BOARD, 2-CHANNEL NIR
SCHEMATIC – ANALOG FRONT END AND ADC
DWG NO.
DB-4417
REV
D
SIZE A3
SHEET 1 OF 1
DRAWN / CHECKED
A. Peterson / M. Gutierrez
REV
ECN
DATE
DESCRIPTION
B
19-044
2019-03-11
ADC changed to 16-bit, 10 MS/s
C
20-131
2020-10-02
R15, C15 pads added (bias 2 provision), not fitted
D
21-076
2021-06-18
R2 was 82.5k. TP5, TP6 added
DETECTOR HEAD DH-3 (REF)
D1
PD-3070  InGaAs 3 mm
D2
PD-2110  ext. InGaAs 1 mm
VB
HARNESS W3
RG-178/U  0.60 m  (REF)
J1
1
2
3
4
5
6
n/c
R12
1.00k
C10
10 µF
TP5
R10
3.01k  1%
+5VA
R11
2.00k 1%
VB2
C15
DNP
R15 DNP
+5VA
A1  (D1 ANODE)
–
+
U1
U-1104
2
3
6
+5VA
–5VA
R1
22.0k  1%
C1
4.7 pF
TP1
RN1A
1.00k
C3
270 pF
RN1C
1.00k
RN1B
1.00k
C4
56 pF
–
+
U3
U-1104
2
3
6
+5VA
–5VA
VCL1  (dark clamp, U6)
TP3
AIN1
A2  (D2 ANODE)
–
+
U2
U-1104
2
3
6
+5VA
–5VA
R2
100k  1%
C2
1.0 pF
TP2
RN2A
1.00k
C5
270 pF
RN2C
1.00k
RN2B
1.00k
C6
56 pF
–
+
U4
U-1104
2
3
6
+5VA
–5VA
VCL2  (dark clamp, U6)
TP4
AIN2
U5
U-2060  ADC
16 bit  10 MS/s  2 ch
span 4.096 V
J3
to scan
FPGA
SUPPLIES
J2-1  +12V
C30
22 µF
U7  +5 V LDO
U-3105
C31
10 µF
+5VA
TP6
J2-3  –12V
C32
22 µF
U8  –5 V LDO
U-3106
C33
10 µF
–5VA
U6
U-2210  clamp DAC, dual
±0.60 V referred to TP1 / TP2
VCL1
VCL2
SPI
NOTES
1. Resistors 0603 thin film, capacitors 0603 C0G unless noted.
2. U1–U4: SOIC-8, standard single op amp pinout. Pin 3 of U1, U2
    ties to the ground plane at the pad.
3. Each op amp decoupled 100 nF + 10 nF per rail (C20–C29, C40–C45),
    not shown.
4. RN1, RN2: matched 3 x 1.00k network, 0.1%, soldered. Filter gain –1.
5. J2-2 is ground. DNP = pads present, part not fitted.
```

## DSR-0812\_RevB\_detector\_requirement.docx

[Open the file](inputs/DSR-0812_RevB_detector_requirement.docx) · Word document, 40 KB

#### Detector Subsystem Requirement: Series 8 Line Rate on Series 7 Detector Hardware

| **Document**      | **DSR-0812 Rev B**                                                      |
|-------------------|-------------------------------------------------------------------------|
| Owner             | Joshua Cole, Systems Engineering                                        |
| Applies to        | Detector board DB-4417 Rev D, harness W3-2206 Rev C, detector head DH-3 |
| Change from Rev A | Section 3 limits for W class and bandwidth. Section 5 rules on rework.  |

##### 1. Purpose

The Series 8 flake sorter scans at 4,400 lines per second. Series 7 scans at 2,800. The laser spot and belt width do not change, so each flake is crossed in less time and the detector channels must respond faster. The higher speed also leaves less light per flake for black and dark grades, which are already the weakest classes in the field.

64 Series 7 machines in service will be upgraded to the same line rate with a field kit. New Series 8 heads will use the same modified board until a new board is designed in 2027. One modification must serve both.

##### 2. Channels and signal levels

Channel 1 looks at the 1,550 nm laser and separates PET from polyolefins. Channel 2 looks at the 2,050 nm laser and separates nylon and multilayer flake from PET by the amide combination band. Both lasers are amplitude steady within a scan. Photocurrents below are the average over the flake at the present laser power. Photocurrent is proportional to laser power.

| **Class** | **Reference target**       | **Channel 1 at 30 mW** | **Channel 2 at 12 mW** |
|-----------|----------------------------|------------------------|------------------------|
| K         | Black flake, carbon filled | 2.6 µA                 | 0.96 µA                |
| N         | Natural PET flake          | 21.5 µA                | 4.9 µA                 |
| W         | White flake, TiO₂ filled   | 87 µA                  | 19.2 µA                |

For the new line rate the Channel 1 laser is set to 45 mW and the Channel 2 laser to 15 mW. Both are at their eye-safety class limit at these settings and cannot go higher.

Gloss and edge glint can raise the peak current to 150% of the W class average. These peaks must pass without limiting anywhere in the analog chain, because a limited channel takes several pixels to recover.

##### 3. Performance limits

SNR is 20 log₁₀ of mean signal current over total rms noise at the ADC output, full output bandwidth, all noise sources included, light on.

| **Parameter**                           | **Channel 1** | **Channel 2** | **Source**                                            |
|-----------------------------------------|---------------|---------------|-------------------------------------------------------|
| Bandwidth, –3 dB, detector to ADC input | ≥ 2.0 MHz     | ≥ 1.4 MHz     | Pixel time at 4,400 lines/s. Channel 2 spot is larger |
| Step overshoot at ADC input             | ≤ 8%          | ≤ 8%          | Edge artefacts in classifier                          |
| Attenuation at 8 MHz, relative to DC    | ≥ 24 dB       | ≥ 24 dB       | Aliasing at 10 MS/s                                   |
| SNR, K class                            | ≥ 50 dB       | ≥ 44.5 dB     | Classifier study CS-25-19                             |
| SNR, N class                            | ≥ 64 dB       | ≥ 57 dB       | Classifier study CS-25-19                             |
| SNR, W class                            | ≥ 72 dB       | ≥ 66 dB       | Series 7 measured plus margin, Product Management     |

Predicted SNR must clear each limit by at least 1 dB. Predictions use typical op amp values, the average photodiode of the September 2025 lot and the design temperature of section 4.

CS-25-19 also gives the smallest step in reflected signal that the classifier has to resolve inside each class, at five times rms noise:

| **Class** | **Channel 1** | **Channel 2** |
|-----------|---------------|---------------|
| K         | 1.6%          | 3.0%          |
| N         | 0.35%         | 0.75%         |
| W         | 0.40%         | 0.35%         |

##### 4. Environment

Design temperature for the detectors and the board is the highest head temperature logged on the Series 7 fleet in the third quarter of 2025, plus 4 °C for the added laser power. Lowest start temperature is 0 °C.

##### 5. Interfaces that stay as they are

| **Item**                       | **Limit**                                                                                                   |
|--------------------------------|-------------------------------------------------------------------------------------------------------------|
| Analog rails                   | +5VA and –5VA from U7 and U8, 100 mA each. +12 V and –12 V arrive at J2                                     |
| Filter gain                    | –1, fixed by RN1 and RN2                                                                                    |
| ADC                            | 16 bit, 10 MS/s, span 4.096 V, light signal is negative at TP1 and TP2                                      |
| Dark clamp U6                  | Removes up to ±0.60 V of dark offset referred to TP1 and TP2. Beyond this the channel reports a clamp fault |
| Lasers, photodiodes, scan FPGA | No change                                                                                                   |

DC limits (dark clamp and peak signal) are checked with the highest op amp bias current over temperature and the highest dark current unit in the September 2025 lot, at the design temperature.

Rework rules for the field kit:

- Parts from approved list APL-02 only, fitted to the existing pads. No adapter boards, stacked parts or lifted leads.

- Not more than two track cuts and two wire links on the board.

- A replacement harness is allowed. The head cover may be opened and TB1 rewired.

- The rework has to be the same on every machine. No select-on-test parts.

## Notebook\_EL-57\_pp41-46.pdf

[Open the file](inputs/Notebook_EL-57_pp41-46.pdf) · PDF, 43 KB

```
--- page 1 of 6 ---
Roaring Brook Sorting Systems   Laboratory notebook EL-57
p. 41
14 Oct 2025   Baseline, DB-4417 Rev D SN 1182 with head DH-3 SN 0907
Production harness W3 drawn from stock. Lasers off, head covered, 25 C.
VB measured at TP5: 1.996 V.
Output noise density at TP1 and TP2 recorded with harness and with J1
unplugged. File noise_spectra_2025-10-14.csv.
Pulsed LED on each detector, step at ADC input:
   ch 1   -3 dB 1.38 MHz   overshoot 12%
   ch 2   -3 dB 1.36 MHz   overshoot 16%
Dark level at TP1   0.000 V
Dark level at TP2  -0.153 V
ADC and filter noise. RN1-A and RN2-A lifted from TP1, TP2 and tied to
ground:
   ch 1   110 uV rms        ch 2   109 uV rms
Swapped C3/C4 for 150 pF/33 pF on ch 1 and repeated: 111 uV. So this is
nearly all ADC, the filter corner does not matter. 270/56 refitted.
Signed  M. Gutierrez   14 Oct 2025

--- page 2 of 6 ---
Roaring Brook Sorting Systems   Laboratory notebook EL-57
p. 42
15 Oct 2025   Strays
U1 and U2 off the board (second sample, SN 1190), LCR meter at 1 MHz.
   pin 2 to ground, J1 unplugged    14 pF   (both channels within 0.5)
   pin 2 to pin 6, R and C removed  0.15 pF
Op amp input capacitance comes on top of the 14 pF.
Signed  M. Gutierrez   15 Oct 2025

--- page 3 of 6 ---
Roaring Brook Sorting Systems   Laboratory notebook EL-57
p. 43
21 Oct 2025   Noise against signal
Spot parked on the target, scan mirror stopped, belt off. ADC record
65,536 samples, mean and rms, three runs each. Present laser settings
30 mW and 12 mW. File noise_vs_signal_2025-10-21.csv. Voltages are the
magnitude at the ADC input after dark subtraction.
Looked at each laser's own monitor photodiode on the spectrum analyzer.
Relative intensity noise is flat from 50 kHz to 6 MHz on both lasers, and
the same dBc/Hz at 30 mW and 45 mW (ch 1) and at 12 and 15 mW (ch 2).
Monitor path is not calibrated so no absolute figure from this. Take it
from the target data.
The monitor photodiode signals go to the laser driver only. They are not
brought to DB-4417.
Signed  M. Gutierrez   21 Oct 2025

--- page 4 of 6 ---
Roaring Brook Sorting Systems   Laboratory notebook EL-57
p. 44
4 Nov 2025   Trial A: U-1187 in U1
SN 1182. U1 changed from U-1104 to U-1187. Nothing else changed.
K-ref target, 30 mW:
   before   38.3 dB
   after    42.5 dB
   bandwidth after  1.10 MHz
Stable, no ringing. Good result for one part. Would recommend U-1187
for both channels.
Signed  M. Gutierrez   4 Nov 2025

--- page 5 of 6 ---
Roaring Brook Sorting Systems   Laboratory notebook EL-57
p. 45
11 Nov 2025   Trial B: U-1192 in U2
Wanted to see whether the low noise bipolar part does any better. Used
channel 2 since channel 1 still had the U-1187 in it.
U2 changed from U-1104 to U-1192. Nothing else changed.
   TP2 dark level   +1.75 V
   clamp fault at once, channel reads garbage
Removed. U-1104 refitted.
Conclusion: input bias current rules out bipolar op amps for photodiode
work. Not worth another try. Stay with FET input.
Signed  M. Gutierrez   11 Nov 2025

--- page 6 of 6 ---
Roaring Brook Sorting Systems   Laboratory notebook EL-57
p. 46
18 Nov 2025   Rails
At the board, machine S7-0214 running, Hazleton.
   +12 V at J2     62 mV pk-pk, triangular, 340 kHz (cabinet switcher)
   -12 V at J2     48 mV pk-pk, 340 kHz
   +5VA            < 10 uV rms, 100 Hz to 10 MHz, nothing visible at 340 kHz
   -5VA            < 10 uV rms
   +5VA current    79 mA
   -5VA current    74 mA
Scope with 1 ft ground spring. +5VA into the spectrum analyzer.
Signed  M. Gutierrez   18 Nov 2025
```

## PD\_characterization\_2025-09.xlsx

[Open the file](inputs/PD_characterization_2025-09.xlsx) · Excel workbook, 12 KB

**Sheet: Conditions**

| Photodiode incoming characterization, lots 2508 (PD-3070) and 2511 (PD-2110) |   |
|---|---|
| Operator | M. Graham |
| Dates | 2025-09-22 to 2025-09-25 |
| C-V | LCR meter, 1 MHz, 50 mV, 25 °C, dark. Fixture capacitance zeroed. Figures are the packaged diode alone, no cable. |
| I-V | Source meter, dark, guarded fixture, oven at 25, 35 and 45 °C. Oven limit 45 °C with this fixture. |
| Bias | Reverse bias in volts |
| PD-3070 maximum rating | Reverse voltage 10 V |
| PD-2110 maximum rating | Reverse voltage 2.5 V, reverse current 1 mA |
| Remark | 2110-2511-006 cracked window, returned. 2110-2511-009 is within vendor limit for dark current, keep in stock. |

**Sheet: CV\_PD-3070**

| CV PD-3070   capacitance, pF, 25 °C |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Reverse bias, V | 3070-2508-011 | 3070-2508-012 | 3070-2508-014 | 3070-2508-015 | 3070-2508-017 | 3070-2508-018 | 3070-2508-021 | 3070-2508-022 |
| 0 | 968 | 1036 | 1009 | 991 | 1029 | 1025 | 997 | 1019 |
| 0.5 | 729 | 782 | 759 | 747 | 776 | 770 | 753 | 762 |
| 1 | 613 | 661 | 641 | 627 | 656 | 649 | 633 | 646 |
| 2 | 462 | 495 | 481 | 471 | 490 | 484 | 474 | 485 |
| 3 | 390 | 415 | 407 | 400 | 414 | 408 | 400 | 406 |
| 5 | 311 | 330 | 322 | 315 | 328 | 326 | 319 | 325 |
| 7 | 263 | 285 | 274 | 270 | 280 | 278 | 274 | 279 |
| 8 | 251 | 271 | 262 | 256 | 267 | 265 | 259 | 267 |
| 9 | 244 | 262 | 255 | 250 | 261 | 257 | 252 | 256 |
| 10 | 242 | 261 | 252 | 247 | 258 | 256 | 250 | 255 |

**Sheet: CV\_PD-2110**

| CV PD-2110   capacitance, pF, 25 °C |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Reverse bias, V | 2110-2511-003 | 2110-2511-004 | 2110-2511-005 | 2110-2511-007 | 2110-2511-009 | 2110-2511-010 | 2110-2511-012 | 2110-2511-013 |
| 0 | 105.3 | 101.7 | 106.6 | 104 | 100.6 | 106.8 | 103.3 | 104.7 |
| 0.25 | 83.5 | 81.2 | 85.1 | 83.1 | 80.5 | 85.8 | 82.4 | 83.2 |
| 0.5 | 71.1 | 69.1 | 72.3 | 70.6 | 67.9 | 72.5 | 69.9 | 70.2 |
| 0.75 | 62.8 | 61.2 | 63.5 | 62.6 | 60.3 | 64.7 | 62.2 | 62.8 |
| 1 | 57.9 | 56 | 57.9 | 56.8 | 55.4 | 59.2 | 56.4 | 57.1 |
| 1.5 | 51.1 | 49.5 | 51.7 | 50.2 | 49 | 52.2 | 50.1 | 50.6 |
| 2 | 46.8 | 45.4 | 47.4 | 46.2 | 45 | 48 | 45.9 | 46.2 |

**Sheet: IV\_PD-3070**

| IV PD-3070   dark current, nA |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Oven, °C | Reverse bias, V | 3070-2508-011 | 3070-2508-012 | 3070-2508-014 | 3070-2508-015 | 3070-2508-017 | 3070-2508-018 | 3070-2508-021 | 3070-2508-022 |
| 25 | 0.5 | 0.9 | 1.2 | 1.1 | 1.4 | 1 | 1.2 | 1.3 | 0.8 |
| 25 | 1 | 1.2 | 1.7 | 1.4 | 2 | 1.3 | 1.6 | 1.8 | 1 |
| 25 | 2 | 1.8 | 2.5 | 2.1 | 2.8 | 2 | 2.2 | 2.6 | 1.6 |
| 25 | 3 | 2.4 | 3.3 | 2.9 | 4 | 2.7 | 3.1 | 3.7 | 2.1 |
| 25 | 5 | 3.7 | 5 | 4.4 | 5.9 | 4 | 4.8 | 5.5 | 3.2 |
| 25 | 7 | 5.6 | 7.8 | 6.7 | 9.2 | 6.2 | 7.2 | 8.4 | 4.9 |
| 25 | 8 | 7.5 | 10.3 | 9.1 | 12.5 | 8.6 | 10 | 11.4 | 6.7 |
| 25 | 9 | 11.1 | 15.2 | 13.4 | 18.5 | 12.5 | 14.7 | 16.9 | 9.9 |
| 25 | 10 | 19.1 | 26.2 | 22.7 | 31 | 21.5 | 25 | 29.6 | 16.6 |
| 35 | 0.5 | 1.8 | 2.4 | 2.1 | 2.9 | 2 | 2.3 | 2.6 | 1.5 |
| 35 | 1 | 2.4 | 3.3 | 2.9 | 3.8 | 2.6 | 3.2 | 3.6 | 2.1 |
| 35 | 2 | 3.6 | 4.7 | 4.2 | 5.8 | 4 | 4.6 | 5.2 | 3.1 |
| 35 | 3 | 4.8 | 6.6 | 5.7 | 7.8 | 5.4 | 6.3 | 7.2 | 4.2 |
| 35 | 5 | 7.4 | 10.1 | 8.9 | 12 | 8.2 | 9.6 | 11 | 6.4 |
| 35 | 7 | 11.4 | 15.5 | 13.3 | 18.4 | 12.7 | 14.5 | 16.6 | 9.7 |
| 35 | 8 | 15.4 | 20.8 | 18.2 | 25.1 | 17 | 19.8 | 23.4 | 13.5 |
| 35 | 9 | 22.2 | 30.9 | 27.2 | 36.2 | 25.1 | 29.8 | 33.3 | 19.9 |
| 35 | 10 | 39 | 53.7 | 45.8 | 63.1 | 43.4 | 50.6 | 58.1 | 33.2 |
| 45 | 0.5 | 3.4 | 4.8 | 4.1 | 5.9 | 3.9 | 4.6 | 5.4 | 3.1 |
| 45 | 1 | 4.9 | 6.6 | 5.7 | 7.9 | 5.4 | 6.3 | 7.1 | 4.2 |
| 45 | 2 | 7.1 | 9.7 | 8.3 | 11.5 | 7.9 | 9.1 | 10.6 | 6.2 |
| 45 | 3 | 9.6 | 13.4 | 11.3 | 15.7 | 10.8 | 12.4 | 14.4 | 8.3 |
| 45 | 5 | 14.5 | 20 | 17.7 | 24 | 16.5 | 19 | 22.2 | 13 |
| 45 | 7 | 22.5 | 30.4 | 27.1 | 36.2 | 25.3 | 29.4 | 33.5 | 19.4 |
| 45 | 8 | 30.1 | 41.9 | 36.2 | 49.8 | 33.7 | 39.7 | 44.8 | 26.6 |
| 45 | 9 | 44.7 | 61.9 | 52.2 | 73.2 | 49.1 | 59.8 | 68.1 | 39.4 |
| 45 | 10 | 75.4 | 104.5 | 91.3 | 126.3 | 88.1 | 100.6 | 117.6 | 67.9 |

**Sheet: IV\_PD-2110**

| IV PD-2110   dark current, µA |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Oven, °C | Reverse bias, V | 2110-2511-003 | 2110-2511-004 | 2110-2511-005 | 2110-2511-007 | 2110-2511-009 | 2110-2511-010 | 2110-2511-012 | 2110-2511-013 |
| 25 | 0.25 | 0.093 | 0.108 | 0.123 | 0.103 | 0.156 | 0.122 | 0.102 | 0.111 |
| 25 | 0.5 | 0.173 | 0.195 | 0.228 | 0.189 | 0.282 | 0.219 | 0.183 | 0.207 |
| 25 | 0.75 | 0.286 | 0.328 | 0.367 | 0.305 | 0.47 | 0.357 | 0.302 | 0.332 |
| 25 | 1 | 0.412 | 0.465 | 0.532 | 0.454 | 0.682 | 0.526 | 0.436 | 0.485 |
| 25 | 1.5 | 0.753 | 0.857 | 1.007 | 0.822 | 1.246 | 0.965 | 0.798 | 0.904 |
| 25 | 2 | 1.273 | 1.477 | 1.679 | 1.409 | 2.1 | 1.624 | 1.367 | 1.52 |
| 35 | 0.25 | 0.19 | 0.219 | 0.244 | 0.202 | 0.311 | 0.239 | 0.203 | 0.225 |
| 35 | 0.5 | 0.342 | 0.402 | 0.458 | 0.379 | 0.559 | 0.434 | 0.372 | 0.41 |
| 35 | 0.75 | 0.571 | 0.654 | 0.743 | 0.631 | 0.937 | 0.702 | 0.614 | 0.69 |
| 35 | 1 | 0.808 | 0.935 | 1.06 | 0.899 | 1.34 | 1.031 | 0.88 | 0.97 |
| 35 | 1.5 | 1.515 | 1.77 | 1.99 | 1.691 | 2.498 | 1.906 | 1.613 | 1.817 |
| 35 | 2 | 2.515 | 2.923 | 3.287 | 2.767 | 4.129 | 3.142 | 2.712 | 2.997 |
| 45 | 0.25 | 0.381 | 0.441 | 0.497 | 0.409 | 0.614 | 0.477 | 0.42 | 0.447 |
| 45 | 0.5 | 0.69 | 0.789 | 0.91 | 0.739 | 1.134 | 0.877 | 0.753 | 0.81 |
| 45 | 0.75 | 1.156 | 1.314 | 1.485 | 1.252 | 1.873 | 1.419 | 1.183 | 1.352 |
| 45 | 1 | 1.63 | 1.877 | 2.137 | 1.84 | 2.742 | 2.034 | 1.784 | 1.936 |
| 45 | 1.5 | 3.009 | 3.539 | 3.94 | 3.369 | 4.961 | 3.883 | 3.308 | 3.608 |
| 45 | 2 | 5.039 | 5.876 | 6.644 | 5.56 | 8.441 | 6.473 | 5.509 | 6.095 |

## RE\_Detector\_noise\_on\_the\_upgrade\_kit.eml

[Open the file](inputs/RE_Detector_noise_on_the_upgrade_kit.eml) · email, 3 KB

```
From: Malia Graham <m.graham@roaringbrooksorting.com>
To: Brenda Chavez <b.chavez@roaringbrooksorting.com>
Cc: Caleb Andrews <c.andrews@roaringbrooksorting.com>, Piotr Garcia <p.garcia@roaringbrooksorting.com>, Katherine Wheeler <k.wheeler@roaringbrooksorting.com>, Minh Gutierrez <m.gutierrez@roaringbrooksorting.com>
Date: Thu, 05 Feb 2026 16:42:10 -0500
Subject: RE: RE: Detector noise on the upgrade kit

Brenda,

My vote is U-1187 in both U1 and U2. Minh already has it running in channel 1 and it bought over 4 dB without touching anything else. At the same time take VB off the 5 V divider and run it at 10 V from the +12 V. The PD-3070 is rated for 10 V and its capacitance nearly halves from where we sit now. One op amp, one bias voltage, one kit.

When the modified boards come to me I will run them the same way as always. Pull J1, record the noise floor, plug the harness back in, record again, then shutter, K, N and W targets. If somebody can tell me what I should be reading before I start, all the better.

Malia Graham
Bench and Validation, Detection


-----Original Message-----
From: Katherine Wheeler
Sent: Thursday, February 5, 2026 1:15 PM
To: Brenda Chavez; Piotr Garcia; Caleb Andrews
Cc: Malia Graham; Minh Gutierrez
Subject: RE: Detector noise on the upgrade kit

One thing from the mechanical side. The board only sits in the cabinet because the old head bracket shook the J3 connector loose. The stiffened bracket (K-3391) fixes that. We have 80 on the shelf, and it puts the board back beside the head. The shortest W3 that can be dressed there with strain relief is 0.45 m. Fitting it adds about 40 minutes per machine, so I would only do it if it buys something in both channels or you cannot get there without it.

Board temperature beside the head is the same as the head, within a degree.

Katherine Wheeler
Mechanical Engineering


-----Original Message-----
From: Piotr Garcia
Sent: Wednesday, February 4, 2026 5:31 PM
To: Brenda Chavez; Caleb Andrews
Cc: Malia Graham; Katherine Wheeler; Minh Gutierrez
Subject: RE: Detector noise on the upgrade kit

From where my techs stand, black flake is a small signal, so give us a bigger one. Change R1 from 22k to 47k and we get twice the volts for a ten cent part. We did the same on channel 2 in 2021, 82.5k to 100k, and black got a little better.

Separate subject, but since detectors are on the table: channel 2 clamp faults. Modesto and Hazleton both see them most hot afternoons, nothing overnight. It clears by itself. Log for the quarter is in the folder.

Piotr Garcia
Field Service


-----Original Message-----
From: Caleb Andrews
Sent: Wednesday, February 4, 2026 9:08 AM
To: Brenda Chavez; Piotr Garcia
Cc: Malia Graham; Katherine Wheeler; Minh Gutierrez
Subject: Detector noise on the upgrade kit

All,

The vendor will sell us both photodiodes on a thermoelectric cooler in the same can outline, held at -10 C, for $410 a head plus a driver. Noise is heat, the heads run at 50 C in summer, and channel 2 is plainly unhappy when it is hot. I think we cool both channels, put it in the kit price and stop arguing about op amps.

I also need all three classes to hit the numbers in DSR-0812. White is in there because Toledo asked for it.

Caleb Andrews
Product Management, Flake
```

## W3-2206\_RevC\_harness.pdf

[Open the file](inputs/W3-2206_RevC_harness.pdf) · PDF, 37 KB

```
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
A
A
B
B
C
C
D
D
E
E
F
F
ROARING BROOK SORTING SYSTEMS, INC.
Scranton, Pennsylvania
HARNESS W3, DETECTOR HEAD TO BOARD
WIRING AND ASSEMBLY
DWG NO.
W3-2206
REV
C
SIZE A3
SHEET 1 OF 1
DRAWN / CHECKED
A. Peterson / K. Wheeler
REV
ECN
DATE
DESCRIPTION
A
18-210
2018-11-05
Release, 0.60 m
B
21-090
2021-08-24
Connector P1 crimp contact changed
C
23-118
2023-05-16
Length was 0.60 m. Board moved from head bracket to cabinet, see ECN
DETECTOR HEAD DH-3
Terminal strip TB1 (inside cover, 4 screws)
A1
SH1
A2
SH2
K1
K2
D1
PD-3070
D2
PD-2110
LK1
P1 (mates J1)
1
2
3
4
5
6
W3-1  RG-178/U centre
screen
W3-2  RG-178/U centre
screen
W3-3  24 AWG PTFE, red   (VB)
W3-4  24 AWG PTFE, white   (spare, taped back at head end)
1.40 m  ±0.02
NOTES
1. RG-178/U: 50 ohm, 96 pF/m nominal. Minimum bend radius 12 mm static.
2. Screens are terminated at both ends. TB1 SH1 and SH2 are isolated from the head casting.
3. LK1: tinned bus link, K1 to K2, soldered.
4. W3-4 brought out at P1-6 for future use. No connection on DB-4417 Rev D.
5. Sleeve in 6 mm PET braid. Tie at 100 mm.
6. Continuity and 100 V insulation test, 100%, with D1 and D2 not connected.
PARTS
ITEM
DESCRIPTION
QTY
RBS P/N
1
Cable, coaxial, RG-178/U
2.80 m
CB-0178
2
Wire, 24 AWG PTFE, red
1.45 m
WR-2402
3
Wire, 24 AWG PTFE, white
1.45 m
WR-2409
4
Connector, 6 way, 2.54 mm, locking
1
CN-0612
5
Sleeve, braid, PET, 6 mm
1.35 m
SL-0006
6
Link, tinned copper, 1 mm
1
LK-0010
```

## fleet\_head\_log\_2025-Q3.csv

[Open the file](inputs/fleet_head_log_2025-Q3.csv) · CSV table, 87 KB

| logged\_at | site | machine | ambient\_C | head\_C | CH1\_peak\_V\_TP1 | CH2\_dark\_V\_TP2 | CH2\_clamp\_fault\_min | note |
|---|---|---|---|---|---|---|---|---|
| 2025-07-01 06:05 | Hazleton PA | S7-0214 | 20.5 | 37.8 | -2.48 | -0.364 | 0 |   |
| 2025-07-01 14:02 | Hazleton PA | S7-0214 | 29.5 | 46.0 | -2.79 | -0.626 | 90 |   |
| 2025-07-01 22:06 | Hazleton PA | S7-0214 | 24.7 | 41.2 | -2.71 | -0.444 | 0 |   |
| 2025-07-01 06:10 | Hazleton PA | S7-0219 | 21.3 | 85.0 | 0.00 | 0.000 | 0 | power-up |
| 2025-07-01 14:00 | Hazleton PA | S7-0219 | 30.1 | 46.4 | -2.76 | -0.727 | 198 |   |
| 2025-07-01 22:01 | Hazleton PA | S7-0219 | 26.2 | 43.6 | -2.43 | -0.594 | 0 |   |
| 2025-07-01 06:13 | Reading PA | S7-0231 | 23.6 | 39.5 | -2.15 | -0.359 | 0 |   |
| 2025-07-01 14:08 | Reading PA | S7-0231 | 32.2 | 49.0 | -2.83 | -0.686 | 147 |   |
| 2025-07-01 22:01 | Reading PA | S7-0231 | 26.7 | 44.3 | -2.78 | -0.502 | 0 |   |
| 2025-07-01 06:05 | Modesto CA | S7-0188 | 22.1 | 39.4 | -2.66 | -0.413 | 0 |   |
| 2025-07-01 14:09 | Modesto CA | S7-0188 | 30.2 | 46.9 | -2.34 | -0.688 | 168 |   |
| 2025-07-01 22:00 | Modesto CA | S7-0188 | 25.1 | 40.7 | -2.15 | -0.449 | 0 |   |
| 2025-07-01 06:14 | Modesto CA | S7-0190 | 22.4 | 39.1 | -2.72 | -0.449 | 0 |   |
| 2025-07-01 14:08 | Modesto CA | S7-0190 | 29.7 | 47.0 | -2.71 | -0.785 | 245 |   |
| 2025-07-01 22:03 | Modesto CA | S7-0190 | 26.3 | 43.6 | -2.64 | -0.621 | 89 |   |
| 2025-07-01 06:00 | Toledo OH | S7-0240 | 19.7 | 36.3 | -2.16 | -0.301 | 0 |   |
| 2025-07-01 14:01 | Toledo OH | S7-0240 | 27.8 | 44.8 | -2.80 | -0.551 | 0 |   |
| 2025-07-01 22:06 | Toledo OH | S7-0240 | 23.5 | 40.1 | -2.59 | -0.396 | 0 |   |
| 2025-07-02 06:06 | Hazleton PA | S7-0214 | 18.7 | 36.0 | -2.54 | -0.323 | 0 |   |
| 2025-07-02 14:01 | Hazleton PA | S7-0214 | 26.8 | 42.7 | -2.16 | -0.501 | 0 |   |
| 2025-07-02 22:03 | Hazleton PA | S7-0214 | 22.3 | 39.3 | -2.29 | -0.395 | 0 |   |
| 2025-07-02 06:01 | Hazleton PA | S7-0219 | 19.0 | 36.3 | -2.39 | -0.362 | 0 |   |
| 2025-07-02 14:08 | Hazleton PA | S7-0219 | 28.1 | 45.6 | -2.44 | -0.684 | 162 |   |
| 2025-07-02 22:06 | Hazleton PA | S7-0219 | 23.0 | 39.9 | -2.22 | -0.461 | 0 |   |
| 2025-07-02 06:00 | Reading PA | S7-0231 | 22.6 | 39.5 | -2.59 | -0.363 | 0 |   |
| 2025-07-02 14:13 | Reading PA | S7-0231 | 31.0 | 47.3 | -2.20 | -0.610 | 58 |   |
| 2025-07-02 22:09 | Reading PA | S7-0231 | 26.7 | 43.8 | -2.61 | -0.480 | 0 |   |
| 2025-07-02 06:01 | Modesto CA | S7-0188 | 21.1 | 37.9 | -2.30 | -0.372 | 0 |   |
| 2025-07-02 14:03 | Modesto CA | S7-0188 | 30.4 | 47.1 | -2.19 | -0.703 | 155 |   |
| 2025-07-02 22:10 | Modesto CA | S7-0188 | 26.8 | 45.0 | -2.80 | -0.608 | 78 |   |
| 2025-07-02 06:10 | Modesto CA | S7-0190 | 22.6 | 38.1 | -2.65 | -0.433 | 0 |   |
| 2025-07-02 14:09 | Modesto CA | S7-0190 | 31.9 | 48.3 | -2.53 | -0.859 | 354 |   |
| 2025-07-02 22:00 | Modesto CA | S7-0190 | 26.9 | 44.5 | -2.47 | -0.655 | 129 |   |
| 2025-07-02 06:09 | Toledo OH | S7-0240 | 17.7 | 35.8 | -2.25 | -0.294 | 0 |   |
| 2025-07-02 14:09 | Toledo OH | S7-0240 | 26.1 | 43.1 | -2.62 | -0.491 | 0 |   |
| 2025-07-02 22:06 | Toledo OH | S7-0240 | 22.0 | 38.0 | -2.76 | -0.343 | 0 |   |
| 2025-07-03 06:00 | Hazleton PA | S7-0214 | 21.7 | 39.3 | -2.81 | -0.400 | 0 |   |
| 2025-07-03 14:03 | Hazleton PA | S7-0214 | 30.5 | 47.3 | -2.45 | -0.694 | 166 | head window cleaned |
| 2025-07-03 22:00 | Hazleton PA | S7-0214 | 26.2 | 42.8 | -2.77 | -0.502 | 0 |   |
| 2025-07-03 06:08 | Hazleton PA | S7-0219 | 23.0 | 39.7 | -2.15 | -0.453 | 0 |   |
| 2025-07-03 14:13 | Hazleton PA | S7-0219 | 30.9 | 49.1 | -2.83 | -0.879 | 368 |   |
| 2025-07-03 22:02 | Hazleton PA | S7-0219 | 26.0 | 42.5 | -2.73 | -0.552 | 0 |   |
| 2025-07-03 06:04 | Reading PA | S7-0231 | 22.6 | 39.6 | -2.35 | -0.359 | 0 |   |
| 2025-07-03 14:06 | Reading PA | S7-0231 | 30.3 | 46.9 | -2.78 | -0.593 | 0 |   |
| 2025-07-03 22:02 | Reading PA | S7-0231 | 25.9 | 43.3 | -2.26 | -0.466 | 0 |   |
| 2025-07-03 06:08 | Modesto CA | S7-0188 | 20.8 | 37.6 | -2.80 | -0.361 | 0 |   |
| 2025-07-03 14:01 | Modesto CA | S7-0188 | 28.8 | 46.7 | -2.23 | -0.683 | 166 |   |
| 2025-07-03 22:09 | Modesto CA | S7-0188 | 24.6 | 41.6 | -2.47 | -0.484 | 0 |   |
| 2025-07-03 06:04 | Modesto CA | S7-0190 | 21.1 | 37.9 | -2.40 | -0.422 | 0 |   |
| 2025-07-03 14:08 | Modesto CA | S7-0190 | 29.1 | 45.8 | -2.53 | -0.716 | 194 |   |
| 2025-07-03 22:13 | Modesto CA | S7-0190 | 25.2 | 42.4 | -2.50 | -0.567 | 0 |   |
| 2025-07-03 06:10 | Toledo OH | S7-0240 | 14.1 | 29.9 | -2.71 | -0.197 | 0 |   |
| 2025-07-03 14:02 | Toledo OH | S7-0240 | 22.6 | 39.5 | -2.21 | -0.382 | 0 |   |
| 2025-07-03 22:01 | Toledo OH | S7-0240 | 18.3 | 34.6 | -2.36 | -0.261 | 0 |   |
| 2025-07-04 06:09 | Hazleton PA | S7-0214 | 23.6 | 41.4 | -2.73 | -0.456 | 0 |   |
| 2025-07-04 14:09 | Hazleton PA | S7-0214 | 31.8 | 48.6 | -2.34 | -0.751 | 227 |   |
| 2025-07-04 22:10 | Hazleton PA | S7-0214 | 27.0 | 44.0 | -2.28 | -0.547 | 0 |   |
| 2025-07-04 06:03 | Hazleton PA | S7-0219 | 24.8 | 43.3 | -2.28 | -0.570 | 0 |   |
| 2025-07-04 14:05 | Hazleton PA | S7-0219 | 33.1 | 49.2 | -2.61 | -0.876 | 364 |   |

… (1,327 more rows in the original file)

## noise\_spectra\_2025-10-14.csv

[Open the file](inputs/noise_spectra_2025-10-14.csv) · CSV table, 7 KB

| # DB-4417 Rev D SN 1182 | head DH-3 SN 0907 | 14 Oct 2025 | M. Gutierrez |   |
|---|---|---|---|---|
| # Output noise density at TP1 and TP2 | nV/rtHz. Lasers off | head covered | 25 C. Analyzer input noise 2.5 nV/rtHz | not subtracted |
| # harness = production W3 from stock fitted; open = J1 unplugged |   |   |   |   |
| freq\_Hz | TP1\_harness | TP1\_open | TP2\_harness | TP2\_open |
| 10000 | 20.9 | 19.4 | 81.2 | 40.1 |
| 10353 | 20.5 | 20.4 | 81.1 | 40.4 |
| 10719 | 22.2 | 21.2 | 78.2 | 42.8 |
| 11097 | 21.9 | 20.3 | 84.6 | 42.6 |
| 11489 | 20.5 | 20.4 | 81.1 | 39.8 |
| 11895 | 21.2 | 20.0 | 82.3 | 41.2 |
| 12315 | 22.6 | 20.9 | 77.2 | 40.0 |
| 12750 | 21.3 | 19.9 | 82.7 | 40.8 |
| 13200 | 22.5 | 20.9 | 80.8 | 42.9 |
| 13667 | 22.6 | 20.7 | 79.9 | 40.3 |
| 14149 | 22.4 | 20.1 | 83.3 | 41.2 |
| 14649 | 22.4 | 20.9 | 85.8 | 42.0 |
| 15166 | 23.3 | 21.2 | 82.6 | 40.7 |
| 15702 | 22.6 | 20.4 | 83.4 | 41.3 |
| 16256 | 22.1 | 20.8 | 81.1 | 41.3 |
| 16831 | 24.2 | 20.7 | 81.3 | 42.7 |
| 17425 | 23.1 | 20.5 | 85.9 | 41.9 |
| 18040 | 22.5 | 20.8 | 84.0 | 41.1 |
| 18677 | 23.0 | 19.6 | 81.9 | 40.9 |
| 19337 | 23.1 | 21.0 | 81.5 | 41.5 |
| 20020 | 23.4 | 19.7 | 82.7 | 42.6 |
| 20727 | 24.2 | 20.3 | 84.5 | 42.0 |
| 21459 | 23.1 | 21.8 | 82.0 | 41.4 |
| 22217 | 23.8 | 19.8 | 81.4 | 40.6 |
| 23002 | 24.5 | 21.3 | 82.1 | 41.8 |
| 23814 | 25.3 | 19.7 | 81.3 | 42.6 |
| 24655 | 25.4 | 20.6 | 81.4 | 39.7 |
| 25526 | 26.0 | 20.6 | 87.0 | 41.8 |
| 26427 | 25.7 | 19.6 | 83.5 | 42.8 |
| 27360 | 26.6 | 20.6 | 85.3 | 41.7 |
| 28327 | 27.8 | 21.0 | 88.2 | 41.4 |
| 29327 | 27.1 | 20.2 | 84.6 | 40.1 |
| 30363 | 26.5 | 20.1 | 85.8 | 38.1 |
| 31435 | 28.9 | 20.2 | 88.5 | 39.6 |
| 32545 | 28.0 | 20.6 | 85.0 | 41.6 |
| 33695 | 28.8 | 19.9 | 84.7 | 41.9 |
| 34885 | 29.5 | 19.5 | 91.7 | 41.5 |
| 36117 | 30.1 | 21.0 | 88.5 | 41.8 |
| 37392 | 30.3 | 20.4 | 89.5 | 42.1 |
| 38713 | 31.3 | 21.0 | 87.9 | 41.0 |
| 40080 | 31.3 | 19.7 | 86.5 | 42.5 |
| 41496 | 33.2 | 20.2 | 88.5 | 42.1 |
| 42961 | 32.5 | 20.5 | 88.7 | 43.1 |
| 44478 | 34.0 | 20.0 | 94.7 | 43.8 |
| 46049 | 35.0 | 20.1 | 92.0 | 41.5 |
| 47675 | 37.1 | 20.8 | 93.9 | 41.6 |
| 49359 | 35.6 | 20.9 | 92.2 | 41.6 |
| 51102 | 37.3 | 20.3 | 95.4 | 39.8 |
| 52907 | 39.0 | 20.6 | 90.9 | 41.3 |
| 54776 | 41.1 | 20.8 | 97.4 | 41.3 |
| 56710 | 40.1 | 20.6 | 97.7 | 40.6 |
| 58713 | 41.5 | 20.6 | 94.9 | 42.6 |
| 60786 | 41.8 | 21.0 | 96.3 | 41.6 |
| 62933 | 44.4 | 20.1 | 99.1 | 42.0 |
| 65156 | 41.9 | 20.0 | 99.4 | 41.0 |
| 67457 | 45.5 | 20.5 | 99.2 | 42.8 |

… (164 more rows in the original file)

## noise\_vs\_signal\_2025-10-21.csv

[Open the file](inputs/noise_vs_signal_2025-10-21.csv) · CSV table, 2 KB

| channel | laser\_mW | target | run | mean\_V | noise\_uV\_rms | samples |
|---|---|---|---|---|---|---|
| 1 | 30 | shutter | 1 | -0.00001 | 689.9 | 65536 |
| 1 | 30 | shutter | 2 | -0.00001 | 691.8 | 65536 |
| 1 | 30 | shutter | 3 | -0.00002 | 695.1 | 65536 |
| 1 | 30 | K-ref | 1 | 0.05721 | 692.2 | 65536 |
| 1 | 30 | K-ref | 2 | 0.05717 | 696.8 | 65536 |
| 1 | 30 | K-ref | 3 | 0.05707 | 695.5 | 65536 |
| 1 | 30 | grey08 | 1 | 0.15985 | 699.4 | 65536 |
| 1 | 30 | grey08 | 2 | 0.15869 | 697.8 | 65536 |
| 1 | 30 | grey08 | 3 | 0.15906 | 688.0 | 65536 |
| 1 | 30 | grey15 | 1 | 0.29073 | 696.4 | 65536 |
| 1 | 30 | grey15 | 2 | 0.29115 | 697.7 | 65536 |
| 1 | 30 | grey15 | 3 | 0.29087 | 692.2 | 65536 |
| 1 | 30 | N-ref | 1 | 0.47251 | 702.7 | 65536 |
| 1 | 30 | N-ref | 2 | 0.47331 | 700.3 | 65536 |
| 1 | 30 | N-ref | 3 | 0.47304 | 706.3 | 65536 |
| 1 | 30 | grey35 | 1 | 0.68979 | 720.2 | 65536 |
| 1 | 30 | grey35 | 2 | 0.68882 | 716.0 | 65536 |
| 1 | 30 | grey35 | 3 | 0.68838 | 714.7 | 65536 |
| 1 | 30 | grey50 | 1 | 0.97583 | 733.3 | 65536 |
| 1 | 30 | grey50 | 2 | 0.97458 | 727.1 | 65536 |
| 1 | 30 | grey50 | 3 | 0.97455 | 726.0 | 65536 |
| 1 | 30 | grey75 | 1 | 1.45262 | 762.4 | 65536 |
| 1 | 30 | grey75 | 2 | 1.45571 | 773.1 | 65536 |
| 1 | 30 | grey75 | 3 | 1.45377 | 768.5 | 65536 |
| 1 | 30 | W-ref | 1 | 1.91242 | 831.2 | 65536 |
| 1 | 30 | W-ref | 2 | 1.91238 | 824.8 | 65536 |
| 1 | 30 | W-ref | 3 | 1.91232 | 812.4 | 65536 |
| 2 | 12 | shutter | 1 | -0.00002 | 948.7 | 65536 |
| 2 | 12 | shutter | 2 | -0.00001 | 946.1 | 65536 |
| 2 | 12 | shutter | 3 | -0.00000 | 946.4 | 65536 |
| 2 | 12 | K-ref | 1 | 0.09587 | 949.5 | 65536 |
| 2 | 12 | K-ref | 2 | 0.09602 | 952.8 | 65536 |
| 2 | 12 | K-ref | 3 | 0.09631 | 951.5 | 65536 |
| 2 | 12 | grey08 | 1 | 0.15958 | 964.2 | 65536 |
| 2 | 12 | grey08 | 2 | 0.15916 | 950.4 | 65536 |
| 2 | 12 | grey08 | 3 | 0.15944 | 957.7 | 65536 |
| 2 | 12 | grey15 | 1 | 0.29219 | 959.5 | 65536 |
| 2 | 12 | grey15 | 2 | 0.29191 | 960.1 | 65536 |
| 2 | 12 | grey15 | 3 | 0.29166 | 955.9 | 65536 |
| 2 | 12 | N-ref | 1 | 0.48952 | 967.8 | 65536 |
| 2 | 12 | N-ref | 2 | 0.48992 | 971.4 | 65536 |
| 2 | 12 | N-ref | 3 | 0.49070 | 963.2 | 65536 |
| 2 | 12 | grey35 | 1 | 0.69066 | 977.8 | 65536 |
| 2 | 12 | grey35 | 2 | 0.69023 | 988.7 | 65536 |
| 2 | 12 | grey35 | 3 | 0.69163 | 977.9 | 65536 |
| 2 | 12 | grey50 | 1 | 0.97825 | 997.9 | 65536 |
| 2 | 12 | grey50 | 2 | 0.97959 | 990.4 | 65536 |
| 2 | 12 | grey50 | 3 | 0.97720 | 996.7 | 65536 |
| 2 | 12 | grey75 | 1 | 1.46144 | 1032.2 | 65536 |
| 2 | 12 | grey75 | 2 | 1.45689 | 1025.7 | 65536 |
| 2 | 12 | grey75 | 3 | 1.45851 | 1027.6 | 65536 |
| 2 | 12 | W-ref | 1 | 1.92021 | 1063.6 | 65536 |
| 2 | 12 | W-ref | 2 | 1.91936 | 1065.8 | 65536 |
| 2 | 12 | W-ref | 3 | 1.91688 | 1071.0 | 65536 |
