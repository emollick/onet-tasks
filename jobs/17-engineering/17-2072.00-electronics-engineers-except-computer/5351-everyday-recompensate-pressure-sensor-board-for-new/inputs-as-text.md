# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2150-0310\_RevD\_BOM.xlsx

[Open the file](inputs/2150-0310_RevD_BOM.xlsx) · Excel workbook, 7 KB

**Sheet: 2150-0310 Rev D**

| 2150-0310  SENSOR BOARD ASSY, MODEL 2150 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Rev D, released 2023-06-14 (ECR-23-0092).  Schematic 2150-0312 Rev D.  PCB 2150-0311 Rev C. |   |   |   |   |   |   |   |   |   |   |
| Item | Qty | Ref des | KIC P/N | Description | Value | Tol | Package | Mfr | Mfr P/N | Note |
| 1 | 1 | U1 | 62-1140 | Op amp, zero-drift RRIO | OPA333 |   | SOT-23-5 | Texas Instruments | OPA333AIDBVR | Bridge current source |
| 2 | 1 | U3 | 62-1187 | Instrumentation amp, G = 1 + 49.4k/RG | INA826 |   | SOIC-8 | Texas Instruments | INA826AIDR |   |
| 3 | 1 | U4 | 62-1141 | Op amp, dual, zero-drift RRIO | OPA2333 |   | SOIC-8 | Texas Instruments | OPA2333AIDR | Sheet 3 |
| 4 | 1 | U5 | 62-1302 | Digital potentiometer, dual, 1024 pos., NV | AD5235 |   | TSSOP-16 | Analog Devices | AD5235BRUZ25 | Zero and span trim, sheet 3 |
| 5 | 1 | U6 | 62-1020 | LDO regulator, 5.0 V | TPS7A4901 |   | MSOP-8 | Texas Instruments | TPS7A4901DGNR | Sheet 4 |
| 6 | 1 | D1 | 63-0214 | TVS, 33 V unidirectional | SMBJ33A |   | SMB | Littelfuse | SMBJ33A | Sheet 4 |
| 7 | 1 | R1 | 61-3014 | Resistor, thin film, 25 ppm | 30.1k | 0.1% | 0603 |   |   |   |
| 8 | 1 | R2 | 61-1004 | Resistor, thin film, 25 ppm | 10.0k | 0.1% | 0603 |   |   |   |
| 9 | 1 | R4 | 61-1004T | Resistor, thick film, 100 ppm | 10.0k | 1% | 0603 |   |   |   |
| 10 | 1 | R5 | 61-1243 | Resistor, thin film, 25 ppm | 1.24k | 0.1% | 0603 |   |   | Current sense |
| 11 | 1 | R7 | 61-8253 | Resistor, thin film, 25 ppm | 8.25k | 0.1% | 0603 |   |   | Span TC comp. Set for die rev B |
| 12 | 0 | R8A | DNP | Zero TC comp, select at test | DNP |   | 0603 |   |   | Pads only, never fitted to date |
| 13 | 0 | R8B | DNP | Zero TC comp, select at test | DNP |   | 0603 |   |   | Pads only, never fitted to date |
| 14 | 2 | R9, R10 | 61-1003 | Resistor, thin film, 25 ppm | 1.00k | 0.1% | 0603 |   |   | Input filter |
| 15 | 1 | R12 | 61-6812 | Resistor, thin film, 25 ppm | 681 | 0.1% | 0603 |   |   | U3 gain set. Set for die rev B |
| 16 | 4 | R13-R16 | 61-2004 | Resistor, thin film, 25 ppm | 20.0k | 0.1% | 0603 |   |   | Sheet 3 |
| 17 | 1 | R17 | 61-1002T | Resistor, thick film, 100 ppm | 100 | 1% | 0603 |   |   | Output, sheet 3 |
| 18 | 2 | R18, R19 | 61-4754T | Resistor, thick film, 100 ppm | 47.5k | 1% | 0603 |   |   | Sheet 4 |
| 19 | 1 | C1 | 64-0104 | Capacitor, X7R, 25 V | 0.1 uF | 10% | 0603 |   |   |   |
| 20 | 1 | C2 | 64-0103 | Capacitor, C0G, 50 V | 10 nF | 5% | 0603 |   |   |   |
| 21 | 2 | C3, C4 | 64-0102 | Capacitor, C0G, 50 V | 1 nF | 5% | 0603 |   |   |   |
| 22 | 1 | C5 | 64-0103 | Capacitor, C0G, 50 V | 10 nF | 5% | 0603 |   |   |   |
| 23 | 4 | C6-C9 | 64-0104 | Capacitor, X7R, 25 V | 0.1 uF | 10% | 0603 |   |   | Bypass |
| 24 | 2 | C10, C11 | 64-0106 | Capacitor, X7R, 50 V | 10 uF | 10% | 1210 |   |   | Sheet 4 |
| 25 | 1 | J1 | 65-0041 | Header, 4 pos., 1.25 mm |   |   | SMT | Molex | 53261-0471 | Pressure module |
| 26 | 1 | J2 | 65-0063 | Header, 6 pos., 1.25 mm |   |   | SMT | Molex | 53261-0671 | Supply, output, trim bus |
| 27 | 1 |   | 2150-0311 | PCB, sensor board, 4 layer |   |   |   |   |   | Rev C |
| 28 | 0.1 |   | 68-0012 | Conformal coat, acrylic, ml |   |   |   |   |   | After final cal |

## 2150-0312\_RevD\_sht2\_schematic.pdf

[Open the file](inputs/2150-0312_RevD_sht2_schematic.pdf) · PDF, 52 KB

```
KAMARGO INSTRUMENT COMPANY   WATERTOWN, NY
SCHEMATIC, SENSOR BOARD, MODEL 2150: BRIDGE EXCITATION AND INPUT
DWG 2150-0312
REV D
SHEET 2 OF 4
DRAWN  J. KELLY
2023-06-14
ECR-23-0092
+5VA
R1
30.1k 0.1%
R2
10.0k 0.1%
C1
0.1 uF
VX_REF
+
–
U1
OPA333
+5VA
EXC+
C2
10 nF
R4
10.0k
R7
8.25k 0.1%
EXC–
R5
1.24k 0.1%  (bridge current sense)
PRESSURE MODULE 0-150 PSI
A
C
B
D
OUT+
OUT–
J1-1
J1-2
J1-3
J1-4
R8A
DNP
R8B
DNP
R9
1.00k
R10
1.00k
C5
10 nF
C3
1 nF
C4
1 nF
+
–
U3
INA826
+5VA
REF
R12
681 0.1%
RG
RG
VSIG
TO SHT 3
VZERO
FROM SHT 3
NOTES
1.  UNLESS NOTED, RESISTORS 0603 1% AND CAPACITORS 0603. VALUES ARE REV D.
2.  R8A / R8B: ZERO TC COMPENSATION, SELECT AT TEST. FIT ONE OR NEITHER. NOT POPULATED AT REV D.
3.  BRIDGE ARMS A, B, C, D ARE NOMINALLY EQUAL. OUT+ RISES WITH PRESSURE.
4.  VZERO IS SET AT FINAL CAL (U5, U4A). SPAN TRIM IS AFTER U3, SHEET 3.
SUPPLY BYPASS C6-C9 NOT SHOWN.
CONFIDENTIAL. PROPERTY OF KAMARGO INSTRUMENT COMPANY.
```

## CH2-26-118\_2150\_RevC\_die\_data.xlsx

[Open the file](inputs/CH2-26-118_2150_RevC_die_data.xlsx) · Excel workbook, 13 KB

**Sheet: Run info**

| KAMARGO INSTRUMENT COMPANY  -  Product Test Lab |   |
|---|---|
| Characterization run | CH2-26-118 |
| Product | Model 2150 line-pressure transmitter, 0-150 psi gauge, ratiometric 0.5-4.5 V |
| Devices | 12 pilot pressure modules, TMS PX33 die rev C (bare module on J1 pigtail, NO sensor board) |
| Work order | WO 51877 |
| Run by | J. Matthews, Product Test Lab |
| Dates | Mon 16 Nov 2026 - Fri 20 Nov 2026 |
| Chamber | CH-2 (Thermotron), cal due 14 May 2027 |
| Excitation | 1.000 mA DC constant current, J1-1 to J1-4, Keithley 2450, asset 4417. Bridge by itself, nothing in parallel with it. |
| Rb | Bridge input resistance J1-1 to J1-4 in ohm, 4-wire, outputs open, 0 psi |
| Vout | Differential output J1-2 (OUT+) minus J1-3 (OUT-) in mV, 34461A, 10 PLC, avg of 8 |
| Pressure | 0 / 75 / 150 psig, Fluke 7250, all modules on a common manifold |
| Sequence | 25 (reference) &gt; -40 &gt; -20 &gt; 0 &gt; 25 (return) &gt; 50 &gt; 70 &gt; 85 C, 90 min soak at each |
| T actual | RTD on the module header, not chamber air |
| Run notes | S/N 26-11404, -11408 and -11413 failed helium leak before the run and were scrapped. They are not in the data. |
|   | 26-11407 at -20 C: Kelvin clip on J1-1 was off for the first reading. Re-clipped and re-read before moving on. First reading is marked VOID and the good one is the row right below it. |
|   | 26-11412: pigtail is 4 in. longer than the rest. Rb is 4-wire so no effect. |
|   | Second 25 C soak is there for thermal hysteresis only. Use the first one as the reference, same as always. |

**Sheet: Data**

| S/N | Step | T set (C) | T actual (C) | Rb (ohm) | Vout 0 psi (mV) | Vout 75 psi (mV) | Vout 150 psi (mV) | Date | Remark |
|---|---|---|---|---|---|---|---|---|---|
| 26-11402 | 1 | 25 | 24.9 | 3373.5 | 2.1 | 31.861 | 61.488 | 2026-11-16 | reference |
| 26-11402 | 2 | -40 | -40.1 | 2858 | 1.589 | 30.584 | 59.453 | 2026-11-17 |   |
| 26-11402 | 3 | -20 | -20 | 2998 | 1.725 | 30.863 | 59.871 | 2026-11-17 |   |
| 26-11402 | 4 | 0 | -0.2 | 3153.3 | 1.877 | 31.242 | 60.48 | 2026-11-18 |   |
| 26-11402 | 5 | 25 | 25 | 3374.9 | 2.075 | 31.832 | 61.459 | 2026-11-18 | return to 25, hysteresis only |
| 26-11402 | 6 | 50 | 49.8 | 3618 | 2.354 | 32.6 | 62.714 | 2026-11-19 |   |
| 26-11402 | 7 | 70 | 70.1 | 3835.2 | 2.588 | 33.288 | 63.854 | 2026-11-19 |   |
| 26-11402 | 8 | 85 | 84.9 | 4005.3 | 2.774 | 33.835 | 64.761 | 2026-11-20 |   |
| 26-11403 | 1 | 25 | 24.8 | 3252.6 | -1.4 | 29.981 | 61.201 | 2026-11-16 | reference |
| 26-11403 | 2 | -40 | -40 | 2754 | -1.062 | 29.628 | 60.165 | 2026-11-17 |   |
| 26-11403 | 3 | -20 | -19.9 | 2891.6 | -1.155 | 29.664 | 60.327 | 2026-11-17 |   |
| 26-11403 | 4 | 0 | 0 | 3042.2 | -1.256 | 29.769 | 60.637 | 2026-11-18 |   |
| 26-11403 | 5 | 25 | 24.8 | 3252.6 | -1.398 | 29.975 | 61.188 | 2026-11-18 | return to 25, hysteresis only |
| 26-11403 | 6 | 50 | 49.9 | 3488.2 | -1.565 | 30.262 | 61.925 | 2026-11-19 |   |
| 26-11403 | 7 | 70 | 70.2 | 3696.7 | -1.716 | 30.528 | 62.608 | 2026-11-19 |   |
| 26-11403 | 8 | 85 | 85 | 3858.7 | -1.838 | 30.738 | 63.151 | 2026-11-20 |   |
| 26-11405 | 1 | 25 | 25.1 | 3261.3 | 3.9 | 36.546 | 69.024 | 2026-11-16 | reference |
| 26-11405 | 2 | -40 | -39.8 | 2761.2 | 3.175 | 35.036 | 66.735 | 2026-11-17 |   |
| 26-11405 | 3 | -20 | -20.1 | 2895.6 | 3.372 | 35.377 | 67.219 | 2026-11-17 |   |
| 26-11405 | 4 | 0 | 0.1 | 3049.6 | 3.593 | 35.835 | 67.914 | 2026-11-18 |   |
| 26-11405 | 5 | 25 | 25.1 | 3261.7 | 3.915 | 36.557 | 69.035 | 2026-11-18 | return to 25, hysteresis only |
| 26-11405 | 6 | 50 | 49.9 | 3494.7 | 4.243 | 37.383 | 70.353 | 2026-11-19 |   |
| 26-11405 | 7 | 70 | 70.1 | 3703.5 | 4.555 | 38.162 | 71.596 | 2026-11-19 |   |
| 26-11405 | 8 | 85 | 84.8 | 3863.8 | 4.796 | 38.772 | 72.574 | 2026-11-20 |   |
| 26-11406 | 1 | 25 | 24.8 | 3340.5 | -2.6 | 29.96 | 62.373 | 2026-11-16 | reference |
| 26-11406 | 2 | -40 | -39.8 | 2823.5 | -2.813 | 28.875 | 60.42 | 2026-11-17 |   |
| 26-11406 | 3 | -20 | -19.8 | 2967 | -2.755 | 29.122 | 60.858 | 2026-11-17 |   |
| 26-11406 | 4 | 0 | -0.2 | 3122.1 | -2.694 | 29.447 | 61.445 | 2026-11-18 |   |
| 26-11406 | 5 | 25 | 24.8 | 3340.5 | -2.606 | 29.949 | 62.362 | 2026-11-18 | return to 25, hysteresis only |
| 26-11406 | 6 | 50 | 49.8 | 3582.9 | -2.487 | 30.575 | 63.489 | 2026-11-19 |   |
| 26-11406 | 7 | 70 | 69.9 | 3794.3 | -2.377 | 31.136 | 64.498 | 2026-11-19 |   |
| 26-11406 | 8 | 85 | 85 | 3963.8 | -2.282 | 31.596 | 65.32 | 2026-11-20 |   |
| 26-11407 | 1 | 25 | 24.8 | 3199.9 | -3.298 | 27.797 | 58.778 | 2026-11-16 | reference |
| 26-11407 | 2 | -40 | -39.8 | 2707.9 | -2.675 | 27.647 | 57.853 | 2026-11-17 |   |
| 26-11407 | 3 | -20 | -20.2 | 4871.6 | -9.412 | -2.207 | 3.885 | 2026-11-17 | VOID - clip off J1-1, see next row |
| 26-11407 | 3 | -20 | -20.2 | 2839.9 | -2.841 | 27.631 | 57.99 | 2026-11-17 | repeat, good |
| 26-11407 | 4 | 0 | 0.2 | 2993.2 | -3.032 | 27.681 | 58.275 | 2026-11-18 |   |
| 26-11407 | 5 | 25 | 24.9 | 3200.2 | -3.29 | 27.808 | 58.79 | 2026-11-18 | return to 25, hysteresis only |
| 26-11407 | 6 | 50 | 50 | 3434.6 | -3.603 | 27.97 | 59.423 | 2026-11-19 |   |
| 26-11407 | 7 | 70 | 70 | 3638 | -3.871 | 28.132 | 60.01 | 2026-11-19 |   |
| 26-11407 | 8 | 85 | 85 | 3801.6 | -4.088 | 28.258 | 60.486 | 2026-11-20 |   |
| 26-11409 | 1 | 25 | 24.8 | 3336.5 | 0.796 | 31.64 | 62.364 | 2026-11-16 | reference |
| 26-11409 | 2 | -40 | -39.8 | 2826.3 | 0.404 | 30.475 | 60.438 | 2026-11-17 |   |
| 26-11409 | 3 | -20 | -19.9 | 2965.3 | 0.511 | 30.728 | 60.834 | 2026-11-17 |   |
| 26-11409 | 4 | 0 | 0.2 | 3122.3 | 0.631 | 31.081 | 61.422 | 2026-11-18 |   |
| 26-11409 | 5 | 25 | 25.1 | 3338.8 | 0.802 | 31.64 | 62.37 | 2026-11-18 | return to 25, hysteresis only |
| 26-11409 | 6 | 50 | 50.1 | 3582 | 0.997 | 32.332 | 63.551 | 2026-11-19 |   |
| 26-11409 | 7 | 70 | 69.8 | 3791.5 | 1.171 | 32.95 | 64.614 | 2026-11-19 |   |
| 26-11409 | 8 | 85 | 85 | 3963.6 | 1.322 | 33.473 | 65.508 | 2026-11-20 |   |
| 26-11410 | 1 | 25 | 24.9 | 3266.8 | 1.198 | 32.863 | 64.392 | 2026-11-16 | reference |
| 26-11410 | 2 | -40 | -40.2 | 2765.3 | 1.164 | 32.112 | 62.93 | 2026-11-17 |   |
| 26-11410 | 3 | -20 | -19.9 | 2903.2 | 1.175 | 32.243 | 63.178 | 2026-11-17 |   |
| 26-11410 | 4 | 0 | 0.1 | 3055.4 | 1.187 | 32.47 | 63.618 | 2026-11-18 |   |
| 26-11410 | 5 | 25 | 24.9 | 3266.3 | 1.205 | 32.866 | 64.393 | 2026-11-18 | return to 25, hysteresis only |
| 26-11410 | 6 | 50 | 49.8 | 3503.2 | 1.204 | 33.36 | 65.387 | 2026-11-19 |   |
| 26-11410 | 7 | 70 | 70.2 | 3714.9 | 1.204 | 33.836 | 66.333 | 2026-11-19 |   |
| 26-11410 | 8 | 85 | 85 | 3880.4 | 1.197 | 34.215 | 67.098 | 2026-11-20 |   |
| 26-11411 | 1 | 25 | 25.1 | 3397.8 | 2.899 | 34.844 | 66.632 | 2026-11-16 | reference |
| 26-11411 | 2 | -40 | -39.9 | 2873 | 3.077 | 34.246 | 65.262 | 2026-11-17 |   |

… (38 more rows in the original file)

## ECR-26-0187\_form\_QF-418.docx

[Open the file](inputs/ECR-26-0187_form_QF-418.docx) · Word document, 38 KB

**KAMARGO INSTRUMENT COMPANY**

**ENGINEERING CHANGE REQUEST**

| **ECR no.**      | ECR-26-0187                    | **Date submitted** |                         |
|------------------|--------------------------------|--------------------|-------------------------|
| **Product**      | Model 2150                     | **Originator**     | Electronics Engineering |
| **Requested by** | M. Okafor, Product Engineering | **Ticket**         | ENG-30418               |
| **Board date**   | Thu 17 December 2026           | **Priority**       | Routine                 |

##### 1. Documents and assemblies affected

| **Number** | **Title** | **Rev from** | **Rev to** |
|------------|-----------|--------------|------------|
|            |           |              |            |
|            |           |              |            |
|            |           |              |            |

##### 2. Reason for change

|     |
|-----|

##### 3. Description of change

|     |
|-----|

##### 4. From / to

*One line for each component position. Document Control marks up the BOM and schematic from this table.*

| **Ref des** | **From: KIC P/N, value** | **To: KIC P/N, value** | **Function / remark** |
|-------------|--------------------------|------------------------|-----------------------|
|             |                          |                        |                       |
|             |                          |                        |                       |
|             |                          |                        |                       |
|             |                          |                        |                       |

##### 5. Performance, as released and as proposed

*Worst case against the governing specification.*

| **Parameter** | **Limit** | **As released** | **As proposed** | **Pass / fail** |
|---------------|-----------|-----------------|-----------------|-----------------|
|               |           |                 |                 |                 |
|               |           |                 |                 |                 |
|               |           |                 |                 |                 |
|               |           |                 |                 |                 |
|               |           |                 |                 |                 |
|               |           |                 |                 |                 |

##### 6. Effect on manufacturing and test

*Include any new selection rule or work instruction the floor needs.*

|     |
|-----|

##### 7. Interchangeability and stock disposition

*Form, fit, function. What happens to boards and parts already built.*

|     |
|-----|

##### 8. Verification plan

*What will be tested, on which units, and what has to be true to release.*

|     |
|-----|

##### 9. Risks and open items

|     |
|-----|

##### 10. Change board approval

*Completed at the board. Leave blank.*

| **Function**              | **Name**  | **Decision** | **Signature / date** |
|---------------------------|-----------|--------------|----------------------|
| Board chair               | C. Carr   |              |                      |
| Manufacturing Engineering | W. Tucker |              |                      |
| Quality                   | E. Nelson |              |                      |
| Document Control          | J. Kelly  |              |                      |

## ES-2150-07\_RevE\_thermal\_spec.pdf

[Open the file](inputs/ES-2150-07_RevE_thermal_spec.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
ES-2150-07 Rev E    Kamargo Instrument Company    Uncontrolled when printed
Page 1
KAMARGO INSTRUMENT COMPANY
Engineering Specification ES-2150-07, Rev E
Model 2150 sensor board: thermal performance and trim limits
Issued
2 December 2026
Owner
Product Engineering, M. Okafor
Applies to
2150-0310 sensor board with pressure module
2150-0140 (TMS PX33 die rev C)
Supersedes
Rev D, 9 May 2023
1. Definitions
All errors are for the pressure module plus the resistor network on the sensor board, by individual unit. The
reference is the first 25 °C soak. The return soak at 25 °C is used for thermal hysteresis and is not part of these
errors.
Z(T) and S(T) are the bridge zero and the 0-150 psi span at J1-2/J1-3, in mV, with the module on the board and
powered by the U1 current source. S(T) is the 150 psi reading minus the 0 psi reading at the same temperature.
Thermal span error (%) = 100 × [S(T) − S(25)] / S(25)
Thermal zero error (% FS) = 100 × [Z(T) − Z(25)] / S(25)
Calculate at the chamber points −40, −20, 0, 25, 50, 70 and 85 °C.
2. Limits
Parameter
Rev D (die rev B)
Rev E (die rev C)
Operating range
−10 to +70 °C
−40 to +85 °C
Thermal span error, every unit
±1.0 %
±1.0 %
Thermal zero error, every unit
±1.0 % FS
±0.30 % FS
Thermal hysteresis at 25 °C, zero
±0.10 % FS
±0.10 % FS
The amplifiers, references and trim stage have their own drift allowance (ES-2150-08) and are not charged against
these limits.
3. Circuit limits
Item
Limit
Analog supply, +5VA
5.000 V nominal. Excitation and output are both ratiometric to it.
U1 output (EXC+ to ground)
4.70 V max at any temperature, with +5VA at 5.000 V
Output after trim
0.500 V at 0 psi, 4.500 V at 150 psi (4.000 V span)
Span trim (after U3, sheet 3)
×0.90 to ×1.10, nominal ×1.00. The pilot lot should sit centered on ×1.00.
Zero trim (VZERO into U3 REF)
Takes out up to ±8 mV of bridge zero at 25 °C, referred to J1-2/J1-3. A fixed
offset, does not vary with temperature.
4. Compensation resistors
R7 (span TC) and R12 (U3 gain) are one value each for every board, placed by the SMT line. Use 0.1 %, 25
ppm/°C thin film from the approved list.
R8A / R8B (zero TC) are selected for each unit and soldered by hand at final cal from kit SK-7. Fit one position only,
with one resistor. Leave both open where a unit is better without.
5. Production test
Every production module goes through fixture TF-2150-3 before it meets its board. The fixture logs Rb and Vout at
0 and 150 psi at three temperatures, 25, −40 and 85 °C, with 1.000 mA constant current into the bare bridge. This is

--- page 2 of 2 ---
ES-2150-07 Rev E    Kamargo Instrument Company    Uncontrolled when printed
Page 2
the same hookup as the lab characterization runs.
6. Revision history
Rev
Date
Change
C
11 Mar 2019
Trim limits added.
D
9 May 2023
Die rev B values. Release for 2150-0310 Rev D.
E
2 Dec 2026
Die rev C. Range opened to −40 to +85 °C for outdoor service. Thermal zero tightened to
±0.30 % FS. Section 5 added.
```

## Tamsen\_PCN-2026-014\_PX33\_revC.pdf

[Open the file](inputs/Tamsen_PCN-2026-014_PX33_revC.pdf) · PDF, 4 KB

```
PCN-2026-014    Tamsen Microsystems
Page 1
TAMSEN MICROSYSTEMS
Product Change Notice PCN-2026-014
Date of notice
9 March 2026
Customer
Kamargo Instrument Company, Watertown, NY. Attn: C. Warren, Purchasing
Part affected
PX33 silicon piezoresistive pressure die, 150 psi gauge (your P/N 2150-0140)
Change
Die rev B to die rev C. Wafer line moves from 4 in. to 6 in., new boron implant, new passivation.
Classification
Major. Form and fit unchanged. Electrical parameters change, see table.
Last order, rev B
30 June 2026
First ship, rev C
1 September 2026
Reason for change
The 4 in. line closes in Q3 2026. The rev C implant and passivation give lower long-term zero drift and extend the
rated range down to −40 °C.
Electrical characteristics at 25 °C, 1.000 mA, unless noted
Parameter
Rev B typ
Rev C typ
Rev C min / max
Unit
Bridge resistance
3300
3300
3150 / 3450
ohm
Full-scale span, 150 psi
75
62
57 / 67
mV
Zero output
0
0
−6 / +6
mV
TC of bridge resistance (TCR) at 25 °C
+2800
+2750
+2650 / +2850
ppm/°C
TC of sensitivity (TCS) at 25 °C, constant
voltage
−2000
−2200
−2300 / −2100
ppm/°C
TC of zero, uncompensated
±15
±15
−20 / +20
µV/°C
Linearity, best straight line
0.15
0.10
− / 0.20
% FS
Long-term zero drift, 1000 h at 85 °C
0.20
0.08
− / 0.15
% FS
Rated operating temperature
−20 to +85
−40 to +125
°C
Excitation current, absolute max
2.0
2.0
mA
Isolation, bridge to substrate
50
50
20 / −
Mohm
TCR and TCS are the slopes at 25 °C. Both have curvature over a wide range, and customers who compensate
below 0 °C should characterize their own packaged parts.
Customers with external span compensation set for rev B should review it before they build with rev C.
Questions: your Tamsen sales engineer, quoting PCN-2026-014.
```

## approved\_resistors\_0603.csv

[Open the file](inputs/approved_resistors_0603.csv) · CSV table, 17 KB

| KIC\_PN | Family | Value\_ohm | Tol\_pct | TCR\_ppm\_C | Package | On\_hand | Note |
|---|---|---|---|---|---|---|---|
| 61-1002 | THIN FILM E96 | 100 | 0.1 | 25 | 0603 | 1973 |   |
| 61-1022 | THIN FILM E96 | 102 | 0.1 | 25 | 0603 | 885 |   |
| 61-1052 | THIN FILM E96 | 105 | 0.1 | 25 | 0603 | 3962 |   |
| 61-1072 | THIN FILM E96 | 107 | 0.1 | 25 | 0603 | 0 |   |
| 61-1102 | THIN FILM E96 | 110 | 0.1 | 25 | 0603 | 202 |   |
| 61-1132 | THIN FILM E96 | 113 | 0.1 | 25 | 0603 | 4540 |   |
| 61-1152 | THIN FILM E96 | 115 | 0.1 | 25 | 0603 | 522 |   |
| 61-1182 | THIN FILM E96 | 118 | 0.1 | 25 | 0603 | 4302 |   |
| 61-1212 | THIN FILM E96 | 121 | 0.1 | 25 | 0603 | 2991 |   |
| 61-1242 | THIN FILM E96 | 124 | 0.1 | 25 | 0603 | 0 |   |
| 61-1272 | THIN FILM E96 | 127 | 0.1 | 25 | 0603 | 2184 |   |
| 61-1302 | THIN FILM E96 | 130 | 0.1 | 25 | 0603 | 250 |   |
| 61-1332 | THIN FILM E96 | 133 | 0.1 | 25 | 0603 | 2266 |   |
| 61-1372 | THIN FILM E96 | 137 | 0.1 | 25 | 0603 | 1390 |   |
| 61-1402 | THIN FILM E96 | 140 | 0.1 | 25 | 0603 | 2412 |   |
| 61-1432 | THIN FILM E96 | 143 | 0.1 | 25 | 0603 | 750 |   |
| 61-1472 | THIN FILM E96 | 147 | 0.1 | 25 | 0603 | 2804 |   |
| 61-1502 | THIN FILM E96 | 150 | 0.1 | 25 | 0603 | 4184 |   |
| 61-1542 | THIN FILM E96 | 154 | 0.1 | 25 | 0603 | 1496 |   |
| 61-1582 | THIN FILM E96 | 158 | 0.1 | 25 | 0603 | 3919 |   |
| 61-1622 | THIN FILM E96 | 162 | 0.1 | 25 | 0603 | 771 |   |
| 61-1652 | THIN FILM E96 | 165 | 0.1 | 25 | 0603 | 0 |   |
| 61-1692 | THIN FILM E96 | 169 | 0.1 | 25 | 0603 | 2431 |   |
| 61-1742 | THIN FILM E96 | 174 | 0.1 | 25 | 0603 | 2593 |   |
| 61-1782 | THIN FILM E96 | 178 | 0.1 | 25 | 0603 | 1638 |   |
| 61-1822 | THIN FILM E96 | 182 | 0.1 | 25 | 0603 | 3511 |   |
| 61-1872 | THIN FILM E96 | 187 | 0.1 | 25 | 0603 | 2400 |   |
| 61-1912 | THIN FILM E96 | 191 | 0.1 | 25 | 0603 | 3737 |   |
| 61-1962 | THIN FILM E96 | 196 | 0.1 | 25 | 0603 | 1950 |   |
| 61-2002 | THIN FILM E96 | 200 | 0.1 | 25 | 0603 | 0 |   |
| 61-2052 | THIN FILM E96 | 205 | 0.1 | 25 | 0603 | 0 |   |
| 61-2102 | THIN FILM E96 | 210 | 0.1 | 25 | 0603 | 3830 |   |
| 61-2152 | THIN FILM E96 | 215 | 0.1 | 25 | 0603 | 4290 |   |
| 61-2212 | THIN FILM E96 | 221 | 0.1 | 25 | 0603 | 3900 |   |
| 61-2262 | THIN FILM E96 | 226 | 0.1 | 25 | 0603 | 1228 |   |
| 61-2322 | THIN FILM E96 | 232 | 0.1 | 25 | 0603 | 584 |   |
| 61-2372 | THIN FILM E96 | 237 | 0.1 | 25 | 0603 | 1700 |   |
| 61-2432 | THIN FILM E96 | 243 | 0.1 | 25 | 0603 | 2303 |   |
| 61-2492 | THIN FILM E96 | 249 | 0.1 | 25 | 0603 | 2954 |   |
| 61-2552 | THIN FILM E96 | 255 | 0.1 | 25 | 0603 | 4863 |   |
| 61-2612 | THIN FILM E96 | 261 | 0.1 | 25 | 0603 | 4615 |   |
| 61-2672 | THIN FILM E96 | 267 | 0.1 | 25 | 0603 | 0 |   |
| 61-2742 | THIN FILM E96 | 274 | 0.1 | 25 | 0603 | 544 |   |
| 61-2802 | THIN FILM E96 | 280 | 0.1 | 25 | 0603 | 2313 |   |
| 61-2872 | THIN FILM E96 | 287 | 0.1 | 25 | 0603 | 0 |   |
| 61-2942 | THIN FILM E96 | 294 | 0.1 | 25 | 0603 | 2752 |   |
| 61-3012 | THIN FILM E96 | 301 | 0.1 | 25 | 0603 | 2423 |   |
| 61-3092 | THIN FILM E96 | 309 | 0.1 | 25 | 0603 | 0 |   |
| 61-3162 | THIN FILM E96 | 316 | 0.1 | 25 | 0603 | 0 |   |
| 61-3242 | THIN FILM E96 | 324 | 0.1 | 25 | 0603 | 2380 |   |
| 61-3322 | THIN FILM E96 | 332 | 0.1 | 25 | 0603 | 188 |   |
| 61-3402 | THIN FILM E96 | 340 | 0.1 | 25 | 0603 | 2407 |   |
| 61-3482 | THIN FILM E96 | 348 | 0.1 | 25 | 0603 | 1292 |   |
| 61-3572 | THIN FILM E96 | 357 | 0.1 | 25 | 0603 | 676 |   |
| 61-3652 | THIN FILM E96 | 365 | 0.1 | 25 | 0603 | 1608 |   |
| 61-3742 | THIN FILM E96 | 374 | 0.1 | 25 | 0603 | 2432 |   |
| 61-3832 | THIN FILM E96 | 383 | 0.1 | 25 | 0603 | 2088 |   |
| 61-3922 | THIN FILM E96 | 392 | 0.1 | 25 | 0603 | 4945 |   |
| 61-4022 | THIN FILM E96 | 402 | 0.1 | 25 | 0603 | 2754 |   |

… (278 more rows in the original file)
