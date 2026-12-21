# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 4410-100\_RevB\_BOM\_and\_clamp\_parts.xlsx

[Open the file](inputs/4410-100_RevB_BOM_and_clamp_parts.xlsx) · Excel workbook, 8 KB

**Sheet: BOM 4410-100 Rev B**

| 4410-100 Rev B, MCB-4410 main control board: bill of material (extract) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lines for sheets 2 to 7 that touch the power and probe circuits. PLM export 2026-03-16. |   |   |   |   |   |   |   |
| Line | P/N | Description | Qty | Ref des | Package | Unit cost, \$ | Note |
| 4 | 410-31140 | MCU, 32-bit, 12-bit ADC, 64 LQFP | 1 | U1 | LQFP-64 | 3.412 | sht 3, 4 |
| 7 | 410-27715 | Regulator, buck, 24 V in, 5.0 V 1.5 A | 1 | U3 | SOIC-8 EP | 0.684 | sht 2 |
| 8 | 410-27702 | Regulator, LDO, 3.3 V 150 mA, analog rail +3V3A | 1 | U4 | SOT-23-5 | 0.163 | sht 2 |
| 11 | 410-22840 | MOSFET, N-ch, 60 V, logic level, load drivers | 4 | Q1, Q2, Q3, Q4 | DPAK | 0.291 | sht 6 |
| 14 | 410-20410 | Diode, Schottky, 60 V 3 A, load flyback | 4 | D1, D2, D3, D4 | SMB | 0.138 | sht 6 |
| 15 | 410-20518 | TVS, unidirectional, 5.0 V stand-off, 200 W | 6 | D11, D21, D31, D41, D51, D52 | SOD-123FL | 0.112 | D11-D41 probe inputs sht 4; D51, D52 door switch inputs sht 5 |
| 19 | 420-10002 | Resistor, 10.0 kΩ, 1%, 100 ppm/°C | 9 | R11, R21, R31, R41, R55, R56, R71, R72, R73 | 0603 | 0.004 | R11-R41 probe pull-ups sht 4 |
| 20 | 420-10001 | Resistor, 1.00 kΩ, 1%, 100 ppm/°C | 6 | R12, R22, R32, R42, R57, R58 | 0603 | 0.004 | sht 4, 5 |
| 21 | 420-49901 | Resistor, 4.99 kΩ, 1%, 100 ppm/°C | 2 | R63, R64 | 0603 | 0.004 | I2C pull-ups sht 7 |
| 22 | 420-01000 | Resistor, 100 Ω, 1%, 100 ppm/°C | 4 | R1, R2, R3, R4 | 0603 | 0.004 | gate series sht 6 |
| 26 | 430-10401 | Capacitor, 0.1 µF, 50 V, X7R | 21 | C11, C21, C31, C41, C51, C52, C61-C75 | 0603 | 0.009 | sht 2-7 |
| 27 | 430-10501 | Capacitor, 1.0 µF, 16 V, X7R | 3 | C90, C91, C92 | 0603 | 0.014 | sht 2, 4 |
| 29 | 430-47604 | Capacitor, 47 µF, 35 V, aluminum polymer | 2 | C1, C2 | 8x10 SMD | 0.326 | sht 2 |
| 33 | 450-04401 | Header, 4-pin, 2.5 mm, locking, natural | 1 | J5 | THT | 0.118 | hopper harness |
| 34 | 450-04402 | Header, 4-pin, 2.5 mm, locking, blue | 1 | J6 | THT | 0.121 | barrel harness |
| 35 | 450-06410 | Header, 6-pin, 3.96 mm, locking | 1 | J8 | THT | 0.204 | 24 V loads |
| 36 | 450-02415 | Header, 2-pin, 5.08 mm, 10 A | 1 | J1 | THT | 0.187 | 24 VDC in |
| 40 | 4410-PCB | PCB, 2-layer, FR-4, 1 oz, Rev B | 1 | - | - | 3.14 |   |

**Sheet: Clamp parts**

| Approved clamp and small-signal diodes, from Component Engineering (R. Smith), 2026-03-16 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Maximum values from manufacturer data sheets. Leakage is at the stand-off voltage. All four are in stock and approved. |   |   |   |   |   |   |   |   |   |
| P/N | Type | Package | Stand-off voltage, V | Max leakage at 25 °C, µA | Max leakage at 85 °C, µA | Max clamping voltage at 1 A, 8/20 µs, V | IEC 61000-4-2 contact rating | Unit cost, \$ | Note |
| 410-20518 | TVS, unidirectional, 200 W | SOD-123FL | 5 | 400 | not specified | 8.1 | ±30 kV | 0.112 | On Rev B. 400 µA max is at 5.0 V. |
| 410-20533 | TVS, unidirectional, 200 W | SOD-123FL | 12 | 1 | 5 | 15.2 | ±30 kV | 0.112 | Same family as 410-20518. |
| 410-20771 | ESD protection diode, unidirectional | SOD-323 | 5 | 0.05 | 0.2 | 9.8 | ±30 kV | 0.048 | Active, used on MCB-3900. |
| 410-20116 | Dual switching diode, low leakage, for clamping to rails | SOT-23 | 75 | 0.005 | 0.08 | not specified | not rated | 0.039 | 85 °C column shows the 150 °C data-sheet limit. |

## 4410-SCH\_RevB\_sht4\_and\_PCB\_detail.pdf

[Open the file](inputs/4410-SCH_RevB_sht4_and_PCB_detail.pdf) · PDF, 49 KB

```
--- page 1 of 2 ---
KESSLER-ROWE FOODSERVICE EQUIPMENT  Frozen Products Engineering, Rockford IL
PROBE INPUTS, CH1-CH4
4410-SCH
DRN K. JOHNSON   CHK D. WHITFIELD   2026-01-22
REV B
SHEET 4 OF 9
PRB1_SIG
PRB1_RTN
AGND
AGND
D11
410-20518
TVS 5.0 V 200 W
+3V3A
R11
10.0k 1%
R12
1.00k 1%
AGND
C11
0.1 µF 50 V X7R
PRB1_ADC
PA0 / AIN0
CH1
HOPPER L
1
2
PRB2_SIG
PRB2_RTN
AGND
AGND
D21
410-20518
TVS 5.0 V 200 W
+3V3A
R21
10.0k 1%
R22
1.00k 1%
AGND
C21
0.1 µF 50 V X7R
PRB2_ADC
PA1 / AIN1
CH2
HOPPER R
3
4
PRB3_SIG
PRB3_RTN
PGND
AGND
D31
410-20518
TVS 5.0 V 200 W
+3V3A
R31
10.0k 1%
R32
1.00k 1%
AGND
C31
0.1 µF 50 V X7R
PRB3_ADC
PA2 / AIN2
CH3
BARREL L
1
2
PRB4_SIG
PRB4_RTN
PGND
AGND
D41
410-20518
TVS 5.0 V 200 W
+3V3A
R41
10.0k 1%
R42
1.00k 1%
AGND
C41
0.1 µF 50 V X7R
PRB4_ADC
PA3 / AIN3
CH4
BARREL R
3
4
J5
J6
U1
MCU 410-31140
12-bit ADC
+3V3A
VREF+
AGND
C90
1.0 µF
VREF- / VSSA
AGND
VSS
AGND
NOTES
1. ADC is ratiometric: VREF+ and probe
    pull-ups share +3V3A.
2. Probes: 10k NTC, P/N 218-0077, 2-wire,
    isolated from chassis.
3. AGND and PGND join at ST1 only (U1).
4. PGND carries J8 24 VDC load return,
    see sheet 6.
5. J5 = hopper harness. J6 = barrel harness.
Resistors 0603, 1%, 100 ppm/°C unless noted. ADC total unadjusted error ±2 LSB after power-up calibration.

--- page 2 of 2 ---
KESSLER-ROWE FOODSERVICE EQUIPMENT  Frozen Products Engineering, Rockford IL
DETAIL C: J6 / J8 / U1 AREA, TOP COPPER
4410-PCB
DRN K. JOHNSON   CHK D. WHITFIELD   2026-01-22
REV B
SHEET 2 OF 5
DETAIL C   TOP COPPER, J6 / J8 TO U1   (not to scale)
J5 HOPPER
1 PRB1_SIG
2 PRB1_RTN
3 PRB2_SIG
4 PRB2_RTN
J6 BARREL
1 PRB3_SIG
2 PRB3_RTN
3 PRB4_SIG
4 PRB4_RTN
J8 24 V LOADS
1 V1
2 V2
3 K1
4 M3
5 24V_RTN
6 24V_RTN
U1
MCU / ADC
ST1  star point,
AGND to PGND
J1
24 VDC IN
pin 2 = RTN
AGND pour
AGND, 5.0 mm wide
PGND / 24V_RTN, 2.5 mm wide, 1 oz Cu (35 µm finished)
68.0 mm, J6 return tie to ST1
J6-2, J6-4 drop to PGND here
J8-5, J8-6 (all J8 load return current)
Signal traces and vias not shown. Bottom copper under this area is signal routing only.
Area between the J6 row and the U1 pour is open on top and bottom copper.
```

## DVT\_4.2\_static\_accuracy.csv

[Open the file](inputs/DVT_4.2_static_accuracy.csv) · CSV table, 44 KB

| timestamp | board\_sn | channel | chamber\_set\_C | chamber\_act\_C | r\_set\_ohm | t\_nom\_C | v3v3a\_V | adc\_avg | t\_rpt\_C | remark |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03-09 10:42:08 | DVT-B-0101 | CH1 | 25 | 25.0 | 97005 | -20 | 3.3057 | 3709.1 | -19.8 |   |
| 2026-03-09 10:42:21 | DVT-B-0101 | CH1 | 25 | 25.0 | 55303 | -10 | 3.3031 | 3466.7 | -9.93 |   |
| 2026-03-09 10:42:33 | DVT-B-0101 | CH1 | 25 | 25.0 | 47050 | -7 | 3.3034 | 3377.0 | -6.97 |   |
| 2026-03-09 10:42:46 | DVT-B-0101 | CH1 | 25 | 25.2 | 32650 | 0 | 3.3033 | 3136.3 | -0.02 |   |
| 2026-03-09 10:42:58 | DVT-B-0101 | CH1 | 25 | 25.0 | 26687 | 4 | 3.3029 | 2981.5 | 3.95 |   |
| 2026-03-09 10:43:11 | DVT-B-0101 | CH1 | 25 | 25.2 | 10000 | 25 | 3.3052 | 2052.4 | 24.9 |   |
| 2026-03-09 10:43:23 | DVT-B-0101 | CH1 | 25 | 25.0 | 3601 | 50 | 3.3047 | 1087.3 | 49.91 |   |
| 2026-03-09 10:43:36 | DVT-B-0101 | CH1 | 25 | 25.3 | 2011 | 66 | 3.3036 | 688.1 | 65.88 |   |
| 2026-03-09 10:43:48 | DVT-B-0101 | CH2 | 25 | 25.1 | 97005 | -20 | 3.3044 | 3707.2 | -19.7 |   |
| 2026-03-09 10:44:01 | DVT-B-0101 | CH2 | 25 | 25.2 | 55303 | -10 | 3.3036 | 3464.5 | -9.85 |   |
| 2026-03-09 10:44:14 | DVT-B-0101 | CH2 | 25 | 25.3 | 47050 | -7 | 3.3035 | 3374.5 | -6.89 |   |
| 2026-03-09 10:44:25 | DVT-B-0101 | CH2 | 25 | 25.0 | 32650 | 0 | 3.3035 | 3132.6 | 0.08 |   |
| 2026-03-09 10:44:36 | DVT-B-0101 | CH2 | 25 | 25.0 | 26687 | 4 | 3.3049 | 2976.9 | 4.06 |   |
| 2026-03-09 10:44:48 | DVT-B-0101 | CH2 | 25 | 25.1 | 10000 | 25 | 3.3042 | 2047.1 | 25.02 |   |
| 2026-03-09 10:45:00 | DVT-B-0101 | CH2 | 25 | 25.0 | 3601 | 50 | 3.3031 | 1083.4 | 50.04 |   |
| 2026-03-09 10:45:11 | DVT-B-0101 | CH2 | 25 | 25.1 | 2011 | 66 | 3.304 | 684.9 | 66.04 |   |
| 2026-03-09 10:45:23 | DVT-B-0101 | CH3 | 25 | 25.1 | 97005 | -20 | 3.3042 | 3706.4 | -19.66 |   |
| 2026-03-09 10:45:36 | DVT-B-0101 | CH3 | 25 | 25.0 | 55303 | -10 | 3.3034 | 3463.1 | -9.8 |   |
| 2026-03-09 10:45:49 | DVT-B-0101 | CH3 | 25 | 25.2 | 47050 | -7 | 3.304 | 3373.0 | -6.84 |   |
| 2026-03-09 10:46:01 | DVT-B-0101 | CH3 | 25 | 25.0 | 32650 | 0 | 3.3036 | 3131.2 | 0.12 |   |
| 2026-03-09 10:46:13 | DVT-B-0101 | CH3 | 25 | 25.0 | 26687 | 4 | 3.304 | 2975.5 | 4.1 |   |
| 2026-03-09 10:46:25 | DVT-B-0101 | CH3 | 25 | 25.1 | 10000 | 25 | 3.3025 | 2044.4 | 25.08 |   |
| 2026-03-09 10:46:37 | DVT-B-0101 | CH3 | 25 | 25.0 | 3601 | 50 | 3.3034 | 1081.7 | 50.09 |   |
| 2026-03-09 10:46:50 | DVT-B-0101 | CH3 | 25 | 25.0 | 2011 | 66 | 3.3051 | 683.9 | 66.09 |   |
| 2026-03-09 10:47:03 | DVT-B-0101 | CH4 | 25 | 24.9 | 97005 | -20 | 3.3033 | 3707.7 | -19.73 |   |
| 2026-03-09 10:47:16 | DVT-B-0101 | CH4 | 25 | 25.0 | 55303 | -10 | 3.3041 | 3464.1 | -9.84 |   |
| 2026-03-09 10:47:28 | DVT-B-0101 | CH4 | 25 | 25.0 | 47050 | -7 | 3.3032 | 3373.4 | -6.85 |   |
| 2026-03-09 10:47:40 | DVT-B-0101 | CH4 | 25 | 25.0 | 32650 | 0 | 3.3031 | 3132.4 | 0.09 |   |
| 2026-03-09 10:47:53 | DVT-B-0101 | CH4 | 25 | 25.1 | 26687 | 4 | 3.3046 | 2976.3 | 4.08 |   |
| 2026-03-09 10:48:04 | DVT-B-0101 | CH4 | 25 | 25.1 | 10000 | 25 | 3.3033 | 2046.1 | 25.04 |   |
| 2026-03-09 10:48:15 | DVT-B-0101 | CH4 | 25 | 25.1 | 3601 | 50 | 3.3044 | 1082.7 | 50.06 |   |
| 2026-03-09 10:48:28 | DVT-B-0101 | CH4 | 25 | 25.1 | 2011 | 66 | 3.3041 | 684.5 | 66.06 |   |
| 2026-03-09 10:49:25 | DVT-B-0102 | CH1 | 25 | 25.0 | 97005 | -20 | 3.2968 | 3709.3 | -19.81 |   |
| 2026-03-09 10:49:36 | DVT-B-0102 | CH1 | 25 | 25.3 | 55303 | -10 | 3.2972 | 3466.0 | -9.9 |   |
| 2026-03-09 10:49:49 | DVT-B-0102 | CH1 | 25 | 25.0 | 47050 | -7 | 3.2973 | 3375.6 | -6.92 |   |
| 2026-03-09 10:50:01 | DVT-B-0102 | CH1 | 25 | 25.1 | 32650 | 0 | 3.297 | 3134.2 | 0.04 |   |
| 2026-03-09 10:50:14 | DVT-B-0102 | CH1 | 25 | 24.9 | 26687 | 4 | 3.297 | 2978.7 | 4.02 |   |
| 2026-03-09 10:50:27 | DVT-B-0102 | CH1 | 25 | 25.1 | 10000 | 25 | 3.2967 | 2048.4 | 24.99 |   |
| 2026-03-09 10:50:39 | DVT-B-0102 | CH1 | 25 | 25.0 | 3601 | 50 | 3.2972 | 1084.8 | 49.99 |   |
| 2026-03-09 10:50:52 | DVT-B-0102 | CH1 | 25 | 25.1 | 2011 | 66 | 3.2967 | 686.3 | 65.97 |   |
| 2026-03-09 10:51:03 | DVT-B-0102 | CH2 | 25 | 25.3 | 97005 | -20 | 3.2969 | 3706.5 | -19.67 |   |
| 2026-03-09 10:51:15 | DVT-B-0102 | CH2 | 25 | 25.1 | 55303 | -10 | 3.2974 | 3462.4 | -9.78 |   |
| 2026-03-09 10:51:28 | DVT-B-0102 | CH2 | 25 | 24.9 | 47050 | -7 | 3.296 | 3371.7 | -6.8 |   |
| 2026-03-09 10:51:39 | DVT-B-0102 | CH2 | 25 | 25.3 | 32650 | 0 | 3.2979 | 3129.6 | 0.16 |   |
| 2026-03-09 10:51:50 | DVT-B-0102 | CH2 | 25 | 25.0 | 26687 | 4 | 3.2968 | 2973.5 | 4.15 |   |
| 2026-03-09 10:52:03 | DVT-B-0102 | CH2 | 25 | 25.1 | 10000 | 25 | 3.2979 | 2042.5 | 25.12 |   |
| 2026-03-09 10:52:14 | DVT-B-0102 | CH2 | 25 | 25.3 | 3601 | 50 | 3.2973 | 1080.0 | 50.15 |   |
| 2026-03-09 10:52:25 | DVT-B-0102 | CH2 | 25 | 25.1 | 2011 | 66 | 3.297 | 682.8 | 66.15 |   |
| 2026-03-09 10:52:37 | DVT-B-0102 | CH3 | 25 | 25.2 | 97005 | -20 | 3.2973 | 3709.0 | -19.79 |   |
| 2026-03-09 10:52:49 | DVT-B-0102 | CH3 | 25 | 25.2 | 55303 | -10 | 3.2968 | 3466.8 | -9.93 |   |
| 2026-03-09 10:53:02 | DVT-B-0102 | CH3 | 25 | 24.9 | 47050 | -7 | 3.2962 | 3376.0 | -6.94 |   |
| 2026-03-09 10:53:13 | DVT-B-0102 | CH3 | 25 | 25.1 | 32650 | 0 | 3.2976 | 3135.5 | 0.0 |   |
| 2026-03-09 10:53:25 | DVT-B-0102 | CH3 | 25 | 25.1 | 26687 | 4 | 3.2977 | 2979.5 | 4.0 |   |
| 2026-03-09 10:53:38 | DVT-B-0102 | CH3 | 25 | 25.2 | 10000 | 25 | 3.2968 | 2050.0 | 24.96 |   |
| 2026-03-09 10:53:49 | DVT-B-0102 | CH3 | 25 | 25.2 | 3601 | 50 | 3.2967 | 1085.9 | 49.95 |   |
| 2026-03-09 10:54:00 | DVT-B-0102 | CH3 | 25 | 25.3 | 2011 | 66 | 3.2966 | 687.3 | 65.92 |   |
| 2026-03-09 10:54:13 | DVT-B-0102 | CH4 | 25 | 25.1 | 97005 | -20 | 3.297 | 3708.2 | -19.75 |   |
| 2026-03-09 10:54:24 | DVT-B-0102 | CH4 | 25 | 25.0 | 55303 | -10 | 3.2975 | 3464.2 | -9.84 |   |
| 2026-03-09 10:54:35 | DVT-B-0102 | CH4 | 25 | 24.9 | 47050 | -7 | 3.2963 | 3373.4 | -6.85 |   |

… (549 more rows in the original file)

## DVT\_4.3\_load\_interaction.csv

[Open the file](inputs/DVT_4.3_load_interaction.csv) · CSV table, 12 KB

| timestamp | board\_sn | load\_state | i\_24v\_rtn\_A | channel | r\_set\_ohm | t\_nom\_C | v3v3a\_V | adc\_avg | t\_rpt\_C |
|---|---|---|---|---|---|---|---|---|---|
| 2026-03-12 09:18:03 | DVT-B-0101 | L0 | 0.00 | CH1 | 47050 | -7 | 3.3041 | 3377.5 | -6.98 |
| 2026-03-12 09:18:14 | DVT-B-0101 | L0 | 0.00 | CH1 | 26687 | 4 | 3.3039 | 2981.2 | 3.96 |
| 2026-03-12 09:18:27 | DVT-B-0101 | L0 | 0.00 | CH1 | 2011 | 66 | 3.3046 | 688.0 | 65.89 |
| 2026-03-12 09:18:39 | DVT-B-0101 | L0 | 0.00 | CH2 | 47050 | -7 | 3.3038 | 3373.7 | -6.86 |
| 2026-03-12 09:18:52 | DVT-B-0101 | L0 | 0.00 | CH2 | 26687 | 4 | 3.3039 | 2976.9 | 4.06 |
| 2026-03-12 09:19:04 | DVT-B-0101 | L0 | 0.00 | CH2 | 2011 | 66 | 3.3045 | 685.0 | 66.04 |
| 2026-03-12 09:19:16 | DVT-B-0101 | L0 | 0.00 | CH3 | 47050 | -7 | 3.3028 | 3373.1 | -6.84 |
| 2026-03-12 09:19:29 | DVT-B-0101 | L0 | 0.00 | CH3 | 26687 | 4 | 3.3044 | 2975.7 | 4.09 |
| 2026-03-12 09:19:41 | DVT-B-0101 | L0 | 0.00 | CH3 | 2011 | 66 | 3.3036 | 683.6 | 66.11 |
| 2026-03-12 09:19:54 | DVT-B-0101 | L0 | 0.00 | CH4 | 47050 | -7 | 3.3044 | 3373.6 | -6.86 |
| 2026-03-12 09:20:07 | DVT-B-0101 | L0 | 0.00 | CH4 | 26687 | 4 | 3.3036 | 2976.0 | 4.09 |
| 2026-03-12 09:20:20 | DVT-B-0101 | L0 | 0.00 | CH4 | 2011 | 66 | 3.3036 | 684.3 | 66.07 |
| 2026-03-12 09:21:32 | DVT-B-0101 | L1 | 0.41 | CH1 | 47050 | -7 | 3.305 | 3377.5 | -6.98 |
| 2026-03-12 09:21:44 | DVT-B-0101 | L1 | 0.40 | CH1 | 26687 | 4 | 3.304 | 2981.6 | 3.95 |
| 2026-03-12 09:21:56 | DVT-B-0101 | L1 | 0.41 | CH1 | 2011 | 66 | 3.3048 | 687.9 | 65.89 |
| 2026-03-12 09:22:08 | DVT-B-0101 | L1 | 0.41 | CH2 | 47050 | -7 | 3.304 | 3374.1 | -6.88 |
| 2026-03-12 09:22:21 | DVT-B-0101 | L1 | 0.42 | CH2 | 26687 | 4 | 3.3034 | 2977.0 | 4.06 |
| 2026-03-12 09:22:32 | DVT-B-0101 | L1 | 0.41 | CH2 | 2011 | 66 | 3.3032 | 685.3 | 66.02 |
| 2026-03-12 09:22:44 | DVT-B-0101 | L1 | 0.40 | CH3 | 47050 | -7 | 3.3044 | 3374.0 | -6.87 |
| 2026-03-12 09:22:55 | DVT-B-0101 | L1 | 0.41 | CH3 | 26687 | 4 | 3.3032 | 2977.7 | 4.05 |
| 2026-03-12 09:23:08 | DVT-B-0101 | L1 | 0.42 | CH3 | 2011 | 66 | 3.3045 | 689.4 | 65.82 |
| 2026-03-12 09:23:21 | DVT-B-0101 | L1 | 0.42 | CH4 | 47050 | -7 | 3.3035 | 3375.0 | -6.9 |
| 2026-03-12 09:23:33 | DVT-B-0101 | L1 | 0.41 | CH4 | 26687 | 4 | 3.3046 | 2978.4 | 4.03 |
| 2026-03-12 09:23:46 | DVT-B-0101 | L1 | 0.40 | CH4 | 2011 | 66 | 3.3038 | 690.2 | 65.78 |
| 2026-03-12 09:24:58 | DVT-B-0101 | L2 | 0.83 | CH1 | 47050 | -7 | 3.3043 | 3377.3 | -6.98 |
| 2026-03-12 09:25:11 | DVT-B-0101 | L2 | 0.83 | CH1 | 26687 | 4 | 3.3043 | 2981.2 | 3.96 |
| 2026-03-12 09:25:24 | DVT-B-0101 | L2 | 0.82 | CH1 | 2011 | 66 | 3.3042 | 688.0 | 65.89 |
| 2026-03-12 09:25:35 | DVT-B-0101 | L2 | 0.83 | CH2 | 47050 | -7 | 3.3037 | 3374.0 | -6.87 |
| 2026-03-12 09:25:48 | DVT-B-0101 | L2 | 0.83 | CH2 | 26687 | 4 | 3.3046 | 2976.5 | 4.07 |
| 2026-03-12 09:26:00 | DVT-B-0101 | L2 | 0.82 | CH2 | 2011 | 66 | 3.3043 | 684.4 | 66.07 |
| 2026-03-12 09:26:12 | DVT-B-0101 | L2 | 0.82 | CH3 | 47050 | -7 | 3.3046 | 3375.7 | -6.93 |
| 2026-03-12 09:26:24 | DVT-B-0101 | L2 | 0.84 | CH3 | 26687 | 4 | 3.3045 | 2978.9 | 4.02 |
| 2026-03-12 09:26:35 | DVT-B-0101 | L2 | 0.84 | CH3 | 2011 | 66 | 3.3035 | 695.4 | 65.52 |
| 2026-03-12 09:26:46 | DVT-B-0101 | L2 | 0.83 | CH4 | 47050 | -7 | 3.3047 | 3376.4 | -6.95 |
| 2026-03-12 09:26:58 | DVT-B-0101 | L2 | 0.83 | CH4 | 26687 | 4 | 3.3034 | 2980.2 | 3.98 |
| 2026-03-12 09:27:09 | DVT-B-0101 | L2 | 0.83 | CH4 | 2011 | 66 | 3.303 | 696.1 | 65.48 |
| 2026-03-12 09:28:21 | DVT-B-0101 | L3 | 1.01 | CH1 | 47050 | -7 | 3.3038 | 3377.2 | -6.97 |
| 2026-03-12 09:28:32 | DVT-B-0101 | L3 | 1.02 | CH1 | 26687 | 4 | 3.3037 | 2981.4 | 3.95 |
| 2026-03-12 09:28:45 | DVT-B-0101 | L3 | 1.01 | CH1 | 2011 | 66 | 3.3036 | 688.2 | 65.88 |
| 2026-03-12 09:28:57 | DVT-B-0101 | L3 | 1.02 | CH2 | 47050 | -7 | 3.3047 | 3373.6 | -6.86 |
| 2026-03-12 09:29:08 | DVT-B-0101 | L3 | 1.01 | CH2 | 26687 | 4 | 3.3038 | 2976.8 | 4.07 |
| 2026-03-12 09:29:21 | DVT-B-0101 | L3 | 1.02 | CH2 | 2011 | 66 | 3.3043 | 685.4 | 66.02 |
| 2026-03-12 09:29:34 | DVT-B-0101 | L3 | 1.01 | CH3 | 47050 | -7 | 3.3047 | 3376.0 | -6.94 |
| 2026-03-12 09:29:46 | DVT-B-0101 | L3 | 1.01 | CH3 | 26687 | 4 | 3.3036 | 2979.9 | 3.99 |
| 2026-03-12 09:29:58 | DVT-B-0101 | L3 | 1.02 | CH3 | 2011 | 66 | 3.304 | 698.1 | 65.38 |
| 2026-03-12 09:30:10 | DVT-B-0101 | L3 | 1.02 | CH4 | 47050 | -7 | 3.3024 | 3377.0 | -6.97 |
| 2026-03-12 09:30:21 | DVT-B-0101 | L3 | 1.02 | CH4 | 26687 | 4 | 3.3045 | 2981.1 | 3.96 |
| 2026-03-12 09:30:32 | DVT-B-0101 | L3 | 1.02 | CH4 | 2011 | 66 | 3.3043 | 699.2 | 65.33 |
| 2026-03-12 09:31:45 | DVT-B-0101 | L4 | 1.94 | CH1 | 47050 | -7 | 3.3036 | 3377.5 | -6.98 |
| 2026-03-12 09:31:56 | DVT-B-0101 | L4 | 1.93 | CH1 | 26687 | 4 | 3.3042 | 2981.1 | 3.96 |
| 2026-03-12 09:32:07 | DVT-B-0101 | L4 | 1.93 | CH1 | 2011 | 66 | 3.3039 | 687.6 | 65.91 |
| 2026-03-12 09:32:20 | DVT-B-0101 | L4 | 1.93 | CH2 | 47050 | -7 | 3.303 | 3374.0 | -6.87 |
| 2026-03-12 09:32:32 | DVT-B-0101 | L4 | 1.94 | CH2 | 26687 | 4 | 3.3034 | 2977.2 | 4.06 |
| 2026-03-12 09:32:44 | DVT-B-0101 | L4 | 1.93 | CH2 | 2011 | 66 | 3.3048 | 684.5 | 66.06 |
| 2026-03-12 09:32:56 | DVT-B-0101 | L4 | 1.93 | CH3 | 47050 | -7 | 3.3042 | 3378.9 | -7.03 |
| 2026-03-12 09:33:08 | DVT-B-0101 | L4 | 1.93 | CH3 | 26687 | 4 | 3.3052 | 2984.2 | 3.88 |
| 2026-03-12 09:33:19 | DVT-B-0101 | L4 | 1.92 | CH3 | 2011 | 66 | 3.3041 | 710.9 | 64.76 |
| 2026-03-12 09:33:30 | DVT-B-0101 | L4 | 1.93 | CH4 | 47050 | -7 | 3.3043 | 3379.3 | -7.04 |
| 2026-03-12 09:33:41 | DVT-B-0101 | L4 | 1.93 | CH4 | 26687 | 4 | 3.3038 | 2985.1 | 3.86 |

… (121 more rows in the original file)

## DVT\_bench\_notes\_probe\_inputs.docx

[Open the file](inputs/DVT_bench_notes_probe_inputs.docx) · Word document, 38 KB

#### MCB-4410 Rev B DVT: bench notes, probe inputs (tests 4.2, 4.3)

W. Powell, Engineering Lab, bay 6. Tests run 9 to 13 March 2026. Plan DVP-4410 Rev 2. Data files: DVT_4.2_static_accuracy.csv, DVT_4.3_load_interaction.csv.

##### Setup

- Boards: six Rev B, DVT-B-0101 to -0106, firmware 2.3. These six are the only Rev B boards built.

- Probes unplugged. Decade box and relay mux at the J5/J6 pins in place of each probe. Box set to the ERS 6.3.7 resistances, 0.02 %, lead resistance nulled out.

- Board sits in the chamber, box and instruments outside. Chamber air stands in for control-box air.

- adc_avg = mean of 256 samples off the debug port. t_rpt_C = what the firmware reports. v3v3a_V = DMM on +3V3A at R11.

- 4.2: all 24 V loads off, 1 hour soak at each chamber temperature.

- 4.3: chamber at 25 °C, boards 0101, 0103, 0105. Real valves, contactor and agitator from the demo freezer on J8. Current is the total J8 return, clamp meter on the two return wires together.

| **4.3 load state** | **On**         | **Nominal return current** |
|--------------------|----------------|----------------------------|
| L0                 | none           | 0                          |
| L1                 | V1             | 0.41 A                     |
| L2                 | V1, V2         | 0.83 A                     |
| L3                 | V1, V2, K1     | 1.02 A                     |
| L4                 | V1, V2, K1, M3 | 1.93 A                     |

##### Build record

All six from the January proto run, AOI clean except: DVT-B-0104, R21 tombstoned at reflow, hand-replaced at the bench 2/18 from the lab resistor drawer. DVT-B-0106, flux residue at J1, cleaned.

##### Daily

**Mon 3/9:** 4.2 at 25 °C, all six. No trouble.

**Tue 3/10:** 4.2 at 60 °C. Script got started early, chamber was only about 47 °C. Stopped after 0101, let it soak, ran 0102 to 0106 then 0101 again. First 0101 pass is still in the file with a remark on each row. Don't use it. Cold end is way off on every board in the good data, all reading warm.

**Wed 3/11:** 4.2 at 5 °C, all six. Looks fine apart from 0104 CH2, which has been off all week.

**Thu 3/12:** 4.3. Barrel channels move when the loads come on, hoppers don't. Swapped the J5 and J6 mux plugs on 0103 to make sure it wasn't my fixture. It stayed with J6.

**Fri 3/13:** Had the chamber until noon, so went back to 60 °C with 0103 and lifted D31 off the board (CH3 clamp). Loads off. Reran CH3, table below. D31 is back on now. Nothing tried yet for the 4.3 problem.

##### 0103 CH3, D31 lifted, chamber 60 °C, loads off, 3/13

| **t_nom (°C)** | **R set (Ω)** | **adc_avg** | **t_rpt (°C)** |
|----------------|---------------|-------------|----------------|
| -20            | 97,005        | 3714.2      | -20.05         |
| -10            | 55,303        | 3469.0      | -10.01         |
| -7             | 47,050        | 3378.3      | -7.01          |
| 0              | 32,650        | 3136.4      | -0.02          |
| 4              | 26,687        | 2979.9      | 3.99           |
| 25             | 10,000        | 2048.0      | 25.00          |
| 66             | 2,011         | 686.1       | 65.98          |

##### What's free

All six boards stay with me. Chamber is open again from Mon 3/23. If somebody wants a cut and jumper done on a board for a retest, send me a sketch and I can do it the same day.

## ERS-4410\_Rev4\_sec6.3\_probe\_inputs.pdf

[Open the file](inputs/ERS-4410_Rev4_sec6.3_probe_inputs.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
KESSLER-ROWE FOODSERVICE EQUIPMENT
ERS-4410  Rev 4  2025-11-14
Extract: section 6.3 only. Full document in PLM.
Page 31
Engineering Requirements Specification: MCB-4410 Main Control Board
Used on: KR-780 twin-flavor heat-treat soft-serve freezer (115/208-230 V, 60 Hz)
6.3 Temperature probe inputs
6.3.1 Channels
Channel
Connector
Measures
Normal working range
CH1 Hopper L
J5
Mix hopper, left
2 to 5 °C; 66 to 68 °C in heat treat
CH2 Hopper R
J5
Mix hopper, right
2 to 5 °C; 66 to 68 °C in heat treat
CH3 Barrel L
J6
Freezing cylinder wall, left
-20 to -5 °C; 66 to 70 °C in heat treat
CH4 Barrel R
J6
Freezing cylinder wall, right
-20 to -5 °C; 66 to 70 °C in heat treat
6.3.2 Accuracy
With the probe replaced by its nominal resistance, the temperature reported by each channel shall be within the limits
below. The limits cover the control board alone. Probe tolerance is budgeted separately (6.2).
Simulated temperature
Limit on reported error
-20 to +10 °C
±0.5 °C
above +10 to +70 °C
±0.8 °C
6.3.3 Conditions
6.3.2 applies at any control-box air temperature from 5 to 60 °C and with any combination of the 24 VDC loads in
6.3.4 energized. Heat treat runs with all four loads on.
6.3.4 24 VDC loads on J8
Ref
Load
Nominal current
V1
Hot gas valve
0.41 A
V2
Liquid line valve
0.42 A
K1
Compressor contactor coil
0.19 A
M3
Mix agitator motor
0.91 A
6.3.5 Input protection
Each probe signal line shall have a clamp at the connector that meets all of the following:
a) stand-off voltage 3.6 V or higher;
b) clamping voltage 12 V or lower at 1 A (8/20 µs);
c) rated by its data sheet to IEC 61000-4-2, ±8 kV contact or better.
6.3.6 Probe and self-heating
Probe P/N 218-0077 is a 10 kΩ (25 °C) NTC, dissipation constant 3.0 mW/°C installed. Self-heating caused by the
input circuit shall not exceed 0.1 °C at any probe temperature.
6.3.7 Conversion
The ADC is 12-bit and ratiometric to the pull-up supply. Firmware converts the averaged count to temperature as
follows, with the pull-up fixed at 10 000 Ω:
x = count / 4096
R = 10 000 · x / (1 - x)
1/T = A + B·ln(R) + C·(ln R)³, T in kelvin
A = 1.129148 × 10-3, B = 2.34125 × 10-4, C = 8.76741 × 10-8

--- page 2 of 2 ---
KESSLER-ROWE FOODSERVICE EQUIPMENT
ERS-4410  Rev 4  2025-11-14
Extract: section 6.3 only. Full document in PLM.
Page 32
Nominal probe resistance used for test:
°C
-20
-10
-7
0
4
25
50
66
Ω
97,005
55,303
47,050
32,650
26,687
10,000
3,601
2,011
6.3.8 Design margin
Any change to the probe input circuit shall be shown to meet 6.3.2 by a worst-case calculation at the limits of 6.3.3.
Add the magnitudes of: pull-up tolerance, pull-up drift from 25 °C, ADC total unadjusted error, clamp leakage at its
data-sheet maximum, and any remaining ground offset.
```

## F-ENG-118\_ECR\_form.docx

[Open the file](inputs/F-ENG-118_ECR_form.docx) · Word document, 38 KB

**KESSLER-ROWE FOODSERVICE EQUIPMENT**

**Engineering Change Request**

Form F-ENG-118 Rev 7. Submit to Change Control (Judith King). One ECR per assembly; list as many change items as needed. Enlarge any box.

| **ECR no.**                      | (Change Control) | **Date submitted**             |     |
|----------------------------------|------------------|--------------------------------|-----|
| **Originator**                   |                  | **Department**                 |     |
| **Assembly / description**       |                  | **Current rev → proposed rev** |     |
| **Source (ticket, test report)** |                  | **Change board date**          |     |

##### 1. Problem

| *What fails, against which requirement, on which units, under what conditions. Give the size of the failure.* |
|---------------------------------------------------------------------------------------------------------------|

##### 2. Root cause and evidence

| *For each problem: the cause, and the test results that show it. Refer to attachments for data and plots.* |
|------------------------------------------------------------------------------------------------------------|

##### 3. Proposed changes

*One line per change. Be specific enough for drafting and layout to work from.*

| **Item** | **Ref des / location** | **From** | **To** | **Document affected** |
|----------|------------------------|----------|--------|-----------------------|
|          |                        |          |        |                       |
|          |                        |          |        |                       |
|          |                        |          |        |                       |
|          |                        |          |        |                       |

##### 4. Alternatives considered

| *What else was looked at and why it was not chosen.* |
|------------------------------------------------------|

##### 5. Expected result

*Requirement by requirement.*

| **Requirement** | **Limit** | **Measured, current rev** | **Predicted, proposed rev** |
|-----------------|-----------|---------------------------|-----------------------------|
|                 |           |                           |                             |
|                 |           |                           |                             |
|                 |           |                           |                             |
|                 |           |                           |                             |

##### 6. Impact

| **Area**                  | **Affected? (Y/N)** | **Details** |
|---------------------------|---------------------|-------------|
| Schematic                 |                     |             |
| PCB layout                |                     |             |
| Bill of material          |                     |             |
| Unit material cost (± \$) |                     |             |
| Firmware                  |                     |             |
| Harness / connectors      |                     |             |
| Existing boards           |                     |             |

##### 7. Verification

*Tests to be run before or after release, with pass limits.*

| **Test** | **Units / conditions** | **Pass limit** |
|----------|------------------------|----------------|
|          |                        |                |
|          |                        |                |
|          |                        |                |
|          |                        |                |

##### 8. Attachments

| *List file names.* |
|--------------------|

##### 9. Approval (change board only)

| **Role**              | **Name** | **Decision** | **Date** |
|-----------------------|----------|--------------|----------|
| Controls Engineering  |          |              |          |
| PCB Layout            |          |              |          |
| Component Engineering |          |              |          |
| Change Control        |          |              |          |
