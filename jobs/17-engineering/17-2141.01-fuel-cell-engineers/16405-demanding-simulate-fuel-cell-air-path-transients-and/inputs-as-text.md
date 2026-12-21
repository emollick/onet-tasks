# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CC-120-07\_calibration\_candidates.xlsx

[Open the file](inputs/CC-120-07_calibration_candidates.xlsx) · Excel workbook, 9 KB

**Sheet: Index**

| CF-120 air-path calibration candidates - release CC-120-07 |   |   |   |
|---|---|---|---|
| Owner: V. Lawrence, Controls.  Tables frozen 2026-01-12. Structure per CS-0417 rev E. |   |   |   |
| Cal | Cathode pressure strategy | Air strategy | Status |
| CAL\_A | Cathode inlet pressure held at the same absolute value at both barometric breakpoints | Base lambda | Candidate |
| CAL\_B | Cathode inlet pressure reduced at the low-baro breakpoint | Base lambda + 0.05 | Candidate (ran in E-2207) |
| CAL\_C | Low cathode pressure | High lambda, lowest pressure ratio | Candidate |
| Breakpoints: BARO\_HI = 98.6 kPa abs, BARO\_LO = 83.0 kPa abs. Index = rate-limited net power. |   |   |   |

**Sheet: CAL\_A**

| CAL\_A |   |   |   |   |
|---|---|---|---|---|
| PNET\_LIM, kW | N\_SP BARO\_HI, rpm | BPV\_SP BARO\_HI, deg open | N\_SP BARO\_LO, rpm | BPV\_SP BARO\_LO, deg open |
| 10 | 24200 | 27.1 | 41800 | 22 |
| 20 | 33500 | 26 | 48800 | 23.7 |
| 40 | 48300 | 27.4 | 62200 | 27.1 |
| 60 | 61300 | 29.2 | 75300 | 29.9 |
| 80 | 74100 | 31.7 | 89900 | 33.2 |
| 100 | 87400 | 35.2 | 105000 | 37.6 |
| N\_SP at 100 kW / BARO\_LO clipped at the 105,000 rpm setpoint ceiling. |   |   |   |   |

**Sheet: CAL\_B**

| CAL\_B |   |   |   |   |
|---|---|---|---|---|
| PNET\_LIM, kW | N\_SP BARO\_HI, rpm | BPV\_SP BARO\_HI, deg open | N\_SP BARO\_LO, rpm | BPV\_SP BARO\_LO, deg open |
| 10 | 24200 | 27.1 | 28600 | 35.1 |
| 20 | 32800 | 26.6 | 36700 | 33 |
| 40 | 46900 | 28.9 | 51800 | 35.1 |
| 60 | 58700 | 31.5 | 65000 | 37.9 |
| 80 | 70500 | 35 | 80200 | 42.2 |
| 100 | 83600 | 39.3 | 99800 | 48.8 |

**Sheet: CAL\_C**

| CAL\_C |   |   |   |   |
|---|---|---|---|---|
| PNET\_LIM, kW | N\_SP BARO\_HI, rpm | BPV\_SP BARO\_HI, deg open | N\_SP BARO\_LO, rpm | BPV\_SP BARO\_LO, deg open |
| 10 | 23400 | 30.6 | 27900 | 41.1 |
| 20 | 31000 | 31.3 | 35100 | 40.5 |
| 40 | 44400 | 35.3 | 50300 | 45.2 |
| 60 | 56800 | 38.3 | 65000 | 49 |
| 80 | 69600 | 41.8 | 81800 | 54.5 |
| 100 | 83700 | 46.7 | 103400 | 66.2 |

**Sheet: Rates**

| Rate limits - open for this release |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Parameter | Meaning | Unit | Allowed range | Resolution | Run in E-2207 | Proposed (VL, 2026-01-12) |
| PNET\_UP | Net power rise limit | kW/s | 10 - 120 | 5 | 70 | 30 |
| PNET\_DN | Net power fall limit | kW/s | 10 - 120 | 5 | 50 | 50 |
| N\_DN | Compressor speed setpoint fall limit | krpm/s | 5 - 140 | 1 | 30 | 30 |
| BPV\_CL | BPV command closing limit | deg/s | 0.5 - 200 | 0.5 | 6 | 6 |
| N\_UP | Compressor speed setpoint rise limit | krpm/s | fixed |   | 140 | 140 |
| BPV\_OP | BPV command opening limit | deg/s | fixed |   | 200 | 200 |
| Single-valued: no barometric or life scheduling on this sheet. |   |   |   |   |   |   |

## CF-120\_component\_data.xlsx

[Open the file](inputs/CF-120_component_data.xlsx) · Excel workbook, 10 KB

**Sheet: Stack**

| CF-120 stack - model data (release 2025-11-03, J. Porter) |   |   |   |   |
|---|---|---|---|---|
| Item | Value | Unit | Note |   |
| Cells in series | 450 | - |   |   |
| Active area | 300 | cm2 | per cell |   |
| Coolant outlet temperature, rated control | 75 | degC | held at both sites |   |
| Cathode gas volume | 7.6 | L | channels, GDL and outlet header |   |
| Cathode inlet header | 0.43 | L | upstream of active area |   |
| Anode loop gas volume | 9.4 | L | stack anode, ejector loop, water separator |   |
| End of life definition | 20,000 h |   | cell voltage = 0.945 x beginning-of-life value at same conditions, all currents |   |
| Beginning-of-life stack voltage, V, at 75 degC, cathode lambda 2.0, by cathode inlet pressure (kPa abs) |   |   |   |   |
| I, A | 100 | 150 | 200 | 250 |
| 5 | 415 | 423.2 | 429.1 | 433.6 |
| 10 | 404.9 | 413.1 | 419 | 423.5 |
| 20 | 394.1 | 402.3 | 408.1 | 412.7 |
| 35 | 384.3 | 392.5 | 398.4 | 402.9 |
| 50 | 377.3 | 385.5 | 391.3 | 395.8 |
| 75 | 368.1 | 376.3 | 382.1 | 386.7 |
| 100 | 360.5 | 368.7 | 374.6 | 379.1 |
| 150 | 347.6 | 355.8 | 361.6 | 366.1 |
| 200 | 336.2 | 344.4 | 350.2 | 354.7 |
| 250 | 325.5 | 333.7 | 339.5 | 344 |
| 300 | 315.1 | 323.3 | 329.2 | 333.7 |
| 350 | 304.8 | 313 | 318.8 | 323.3 |
| 400 | 294 | 302.2 | 308 | 312.6 |
| 450 | 282.4 | 290.6 | 296.4 | 300.9 |
| 500 | 269 | 277.2 | 283 | 287.5 |
| 540 | 256.1 | 264.3 | 270.1 | 274.6 |
| Lambda correction, mV per cell, added to the table above |   |   |   |   |
| Cathode lambda | dV, mV/cell |   |   |   |
| 1.3 | -26.9 |   |   |   |
| 1.4 | -21.4 |   |   |   |
| 1.5 | -16.7 |   |   |   |
| 1.6 | -12.5 |   |   |   |
| 1.7 | -8.8 |   |   |   |
| 1.8 | -5.6 |   |   |   |
| 2 | 0 |   |   |   |
| 2.25 | 5.6 |   |   |   |
| 2.5 | 10 |   |   |   |
| 3 | 16.7 |   |   |   |
| 4 | 25 |   |   |   |
| 6 | 33.3 |   |   |   |
| Cathode pressure drop, inlet to outlet, at 180 kPa abs inlet (scale by 180/p inlet) |   |   |   |   |
| Flow, g/s | dP, kPa |   |   |   |
| 10 | 0.8 |   |   |   |
| 20 | 1.78 |   |   |   |
| 40 | 3.96 |   |   |   |
| 60 | 6.31 |   |   |   |
| 80 | 8.78 |   |   |   |
| 100 | 11.35 |   |   |   |
| 120 | 14 |   |   |   |
| 140 | 16.72 |   |   |   |
| 160 | 19.49 |   |   |   |

**Sheet: Humidifier**

| Membrane humidifier HM-40 (supplier data, received 2025-09-16) |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Note |
| Dry-side gas volume | 3.6 | L |   |
| Wet-side gas volume | 4.2 | L |   |
| Dry-to-wet leakage, new | 2.5 | % of dry-side inlet flow | by-passes the stack to the wet-side outlet |
| Dry-to-wet leakage, 20,000 h | 4.5 | % of dry-side inlet flow | as above |
| Gas temperature, dry-side outlet | 75 | degC |   |
| Dry flow, g/s | Dry-side outlet dew point, degC |   |   |
| 10 | 64 |   |   |
| 20 | 63.2 |   |   |
| 40 | 61.8 |   |   |
| 70 | 60.1 |   |   |
| 100 | 58.6 |   |   |
| 130 | 57.2 |   |   |
| 160 | 56 |   |   |
| Pressure drops at 180 kPa abs inlet (scale by 180/p inlet) |   |   |   |
| Flow, g/s | Dry side, kPa | Wet side and exhaust pipe to BPV, kPa |   |
| 10 | 0.25 | 0.1 |   |
| 20 | 0.58 | 0.31 |   |
| 40 | 1.34 | 0.95 |   |
| 60 | 2.18 | 1.81 |   |
| 80 | 3.07 | 2.87 |   |
| 100 | 4.02 | 4.11 |   |
| 120 | 5 | 5.5 |   |
| 140 | 6.02 | 7.04 |   |
| 160 | 7.06 | 8.71 |   |

**Sheet: Charge cooler**

| Charge air cooler CAC-7 |   |   |
|---|---|---|
| Item | Value | Unit |
| Gas volume | 2.9 | L |
| Gas outlet temperature, all flows | 78 | degC |
| Pressure drop at 180 kPa abs inlet (scale by 180/p inlet) |   |   |
| Flow, g/s | dP, kPa |   |
| 10 | 0.05 |   |
| 20 | 0.17 |   |
| 40 | 0.58 |   |
| 60 | 1.21 |   |
| 80 | 2.02 |   |
| 100 | 3.02 |   |
| 120 | 4.2 |   |
| 140 | 5.54 |   |
| 160 | 7.05 |   |

**Sheet: BPV**

| Back-pressure valve BV-60, effective flow area (discharge coefficient included) |   |   |
|---|---|---|
| Position, deg open | Effective area, mm2 | Flow bench, air, 2025-07-30. Discharges to ambient. |
| 0 | 4 | Actuator: first order, 50 ms, after command slew limit. |
| 5 | 14 |   |
| 10 | 36 |   |
| 15 | 72 |   |
| 20 | 120 |   |
| 25 | 178 |   |
| 30 | 245 |   |
| 35 | 320 |   |
| 40 | 402 |   |
| 45 | 488 |   |
| 50 | 574 |   |
| 60 | 735 |   |
| 70 | 862 |   |
| 80 | 940 |   |
| 90 | 968 |   |

## CS-0417\_revE\_airpath\_control.docx

[Open the file](inputs/CS-0417_revE_airpath_control.docx) · Word document, 37 KB

#### CS-0417 rev E: CF-120 air-path control, functional specification

Owner: Virginia Lawrence, Controls. Issued 2025-11-24. Applies to engine software 4.2 and later. Execution period 10 ms for all blocks; treat as continuous for simulation unless noted.

##### 1. Net power rate limiter

PNET_LIM follows PNET_REQ, rising no faster than PNET_UP and falling no faster than PNET_DN. The boost converter draws whatever stack current is needed for delivered net power to equal PNET_LIM at every instant, including while the compressor is accelerating or braking.

##### 2. Schedules

N_SP and BPV_SP are looked up from the active calibration table against PNET_LIM (linear interpolation, end values held). The two barometric columns are interpolated linearly between BARO_LO and BARO_HI on measured ambient pressure, end values held. There is no flow feedback; AFM_01 is used for diagnostics only.

##### 3. Compressor speed

The scheduled speed passes through a rate limiter (N_UP rising, N_DN falling) to give N_CMD. Motor torque is set by a PI controller:

T = Kp (N_CMD - N) + integral of Ki (N_CMD - N) dt, Kp = 0.12 N m per krpm, Ki = 0.60 N m per krpm per s

T is clipped to the motor limits in 40-1187-DS section 2 (motoring torque curve, 22 kW DC cap, 0.30 N m braking). The integrator is held while the output is clipped, unless the error would bring it off the clip.

##### 4. Back-pressure valve

The scheduled position passes through a rate limiter (BPV_OP opening, BPV_CL closing). The actuator then follows as a first-order lag of 50 ms.

##### 5. Anode pressure

The hydrogen injector holds anode pressure 20 kPa above measured cathode inlet pressure. Injector molar flow = hydrogen consumption + 0.05 mol/s per kPa x (cathode inlet pressure + 20 - anode pressure), clipped to 0 ... 2.2 mol/s. The purge valve is inhibited while PNET_LIM is falling and for 5 s after; the anode loop has no other outlet.

##### 6. Parameters

| **Block** | **Parameter**                 | **Status**                                 |
|-----------|-------------------------------|--------------------------------------------|
| 1         | PNET_UP, PNET_DN              | Calibration, sheet "Rates"                 |
| 2         | N_SP, BPV_SP tables           | Calibration, CAL_A / CAL_B / CAL_C, frozen |
| 3         | N_DN                          | Calibration, sheet "Rates"                 |
| 3         | N_UP = 140 krpm/s, Kp, Ki     | Fixed                                      |
| 4         | BPV_CL                        | Calibration, sheet "Rates"                 |
| 4         | BPV_OP = 200 deg/s, 50 ms lag | Fixed                                      |
| 5         | 20 kPa bias, injector gain    | Fixed                                      |

##### 7. Revision history

| **Rev** | **Date**   | **Change**                                                         |
|---------|------------|--------------------------------------------------------------------|
| C       | 2025-06-12 | Barometric columns added                                           |
| D       | 2025-09-30 | Purge inhibit on falling power                                     |
| E       | 2025-11-24 | Air flow feedback trim removed (sensor too slow for transient use) |

## DWG\_CV40-2210\_sheet3\_air\_loop.pdf

[Open the file](inputs/DWG_CV40-2210_sheet3_air_loop.pdf) · PDF, 4 KB

```
CV40-2210 sheet 3 rev D   Dunmoor Flow Technologies
Page 1
Coach installation: CF-120 cathode air loop (Palisade 40-ft, roof bay)
FILTER
AF-3
COMPRESSOR
EC125
SILENCER
RS-2
COOLER
CAC-7
HUMIDIFIER
HM-40 dry
STACK
CF-120
L1
L2
L3
L4
L5
HUMIDIFIER
HM-40 wet
BPV
BV-60
EXHAUST
tail pipe, open
L6
L7
L8
Line
From / to
Bore ID, mm
Centerline length,
mm
Material
Remarks
L1
Filter AF-3 to compressor inlet
80
410
EPDM
L2
Compressor outlet to silencer RS-2
60
350
Stainless 321
hot side
L3
Silencer RS-2 to charge cooler
60
620
FVMQ / aramid hose
two 90° bends, centerline included
L4
Charge cooler to humidifier, dry in
60
410
Silicone hose
L5
Humidifier dry out to stack inlet
60
980
Silicone / aluminum
routed around HV junction box
L6
Stack outlet to humidifier, wet in
60
520
Silicone hose
L7
Humidifier wet out to BPV
60
400
Aluminum
drain boss at low point
L8
BPV to tail pipe
80
900
Stainless 304
open to ambient
Silencer RS-2: reactive, 2.6 L internal gas volume, pressure loss under 0.3 kPa at 140 g/s. Fitted to coach builds only.
Drawing
Sheet
Rev
Drawn
Checked
Date
Scale
CV40-2210
3 of 5
D
J. Soto
P. McDonald
2025-12-18
NTS
```

## E-2207\_engine\_cell.csv

[Open the file](inputs/E-2207_engine_cell.csv) · CSV table, 299 KB

| # Dunmoor Flow Technologies - Engine Cell 2 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Run: E-2207   Date: 2025-12-11   Operator: R. Gibson |   |   |   |   |   |   |   |   |   |   |   |   |
| # Engine: CF-120 S/N 0014  (stack 61 h)   Compressor: EC125 S/N 2509-031 |   |   |   |   |   |   |   |   |   |   |   |   |
| # Baro 98.44 kPa abs   Cell air 23.1 degC   RH 44 % |   |   |   |   |   |   |   |   |   |   |   |   |
| # All pressures gauge. LAMBDA\_CALC computed online from AFM\_01 and I\_STACK |   |   |   |   |   |   |   |   |   |   |   |   |
| T\_S | PNET\_REQ\_KW | PNET\_KW | I\_STACK\_A | V\_STACK\_V | N\_COMP\_RPM | BPV\_POS\_DEG | AFM\_01\_SLPM | P\_DIS\_KPAG | P\_CA\_IN\_KPAG | P\_AN\_IN\_KPAG | P\_COMP\_DC\_KW | LAMBDA\_CALC |
| 0.00 | 10.0 | 10.02 | 35.5 | 393.0 | 24233 | 27.18 | 795 | 10.5 | 9.3 | 29.6 | 0.30 | 2.989 |
| 0.02 | 10.0 | 10.04 | 35.6 | 393.1 | 24238 | 27.10 | 795 | 10.4 | 9.6 | 29.4 | 0.28 | 2.984 |
| 0.04 | 10.0 | 9.92 | 35.2 | 393.0 | 24256 | 27.21 | 805 | 10.4 | 9.6 | 29.5 | 0.37 | 3.059 |
| 0.06 | 10.0 | 10.02 | 35.5 | 393.1 | 24244 | 27.26 | 797 | 10.3 | 9.5 | 29.5 | 0.19 | 2.998 |
| 0.08 | 10.0 | 9.96 | 35.7 | 393.1 | 24201 | 27.21 | 804 | 10.5 | 9.6 | 29.5 | 0.31 | 3.009 |
| 0.10 | 10.0 | 9.95 | 35.4 | 393.3 | 24267 | 27.17 | 804 | 10.6 | 9.4 | 29.5 | 0.20 | 3.032 |
| 0.12 | 10.0 | 10.03 | 35.7 | 393.1 | 24193 | 27.16 | 806 | 10.4 | 9.3 | 29.5 | 0.32 | 3.016 |
| 0.14 | 10.0 | 10.02 | 35.4 | 393.2 | 24263 | 27.19 | 811 | 10.6 | 9.6 | 29.3 | 0.33 | 3.062 |
| 0.16 | 10.0 | 10.05 | 35.9 | 392.9 | 24209 | 27.15 | 805 | 10.5 | 9.1 | 29.5 | 0.33 | 2.993 |
| 0.18 | 10.0 | 10.00 | 35.7 | 393.0 | 24248 | 27.20 | 809 | 10.3 | 9.6 | 29.5 | 0.32 | 3.024 |
| 0.20 | 10.0 | 10.02 | 35.6 | 393.2 | 24278 | 27.22 | 812 | 10.6 | 9.6 | 29.4 | 0.28 | 3.053 |
| 0.22 | 10.0 | 10.03 | 35.4 | 393.2 | 24238 | 27.19 | 818 | 10.5 | 9.4 | 29.5 | 0.27 | 3.085 |
| 0.24 | 10.0 | 9.95 | 35.9 | 393.1 | 24237 | 27.22 | 816 | 10.5 | 9.5 | 29.4 | 0.32 | 3.039 |
| 0.26 | 10.0 | 9.94 | 35.4 | 393.2 | 24292 | 27.14 | 819 | 10.6 | 9.6 | 29.5 | 0.31 | 3.091 |
| 0.28 | 10.0 | 10.07 | 36.0 | 392.9 | 24254 | 27.24 | 813 | 10.8 | 9.7 | 29.7 | 0.25 | 3.022 |
| 0.30 | 10.0 | 10.03 | 35.7 | 393.1 | 24234 | 27.21 | 816 | 10.9 | 9.4 | 29.6 | 0.26 | 3.050 |
| 0.32 | 10.0 | 9.93 | 35.6 | 393.2 | 24265 | 27.19 | 822 | 10.6 | 9.4 | 29.3 | 0.22 | 3.082 |
| 0.34 | 10.0 | 10.02 | 35.6 | 393.3 | 24232 | 27.19 | 819 | 10.6 | 9.4 | 29.5 | 0.17 | 3.074 |
| 0.36 | 10.0 | 9.97 | 35.2 | 393.1 | 24263 | 27.23 | 822 | 10.5 | 9.4 | 29.6 | 0.21 | 3.117 |
| 0.38 | 10.0 | 9.97 | 35.6 | 393.1 | 24232 | 27.12 | 824 | 10.7 | 9.6 | 29.5 | 0.23 | 3.096 |
| 0.40 | 10.0 | 9.93 | 35.7 | 393.0 | 24284 | 27.17 | 818 | 10.5 | 9.3 | 29.4 | 0.21 | 3.064 |
| 0.42 | 10.0 | 9.98 | 35.6 | 393.0 | 24239 | 27.19 | 821 | 10.4 | 9.6 | 29.4 | 0.22 | 3.078 |
| 0.44 | 10.0 | 10.03 | 35.3 | 393.5 | 24245 | 27.22 | 825 | 10.4 | 9.5 | 29.3 | 0.29 | 3.122 |
| 0.46 | 10.0 | 9.98 | 35.5 | 393.0 | 24229 | 27.21 | 822 | 10.6 | 9.6 | 29.5 | 0.26 | 3.096 |
| 0.48 | 10.0 | 10.07 | 35.6 | 393.3 | 24218 | 27.14 | 824 | 10.6 | 9.6 | 29.4 | 0.27 | 3.090 |
| 0.50 | 10.0 | 9.95 | 35.5 | 393.1 | 24313 | 27.13 | 827 | 10.6 | 9.3 | 29.6 | 0.23 | 3.112 |
| 0.52 | 10.0 | 10.06 | 35.4 | 393.1 | 24254 | 27.21 | 826 | 10.5 | 9.7 | 29.3 | 0.24 | 3.115 |
| 0.54 | 10.0 | 10.00 | 35.9 | 392.9 | 24300 | 27.19 | 827 | 10.3 | 9.5 | 29.7 | 0.32 | 3.078 |
| 0.56 | 10.0 | 10.00 | 35.7 | 392.9 | 24246 | 27.15 | 829 | 10.5 | 9.4 | 29.5 | 0.32 | 3.100 |
| 0.58 | 10.0 | 9.97 | 35.6 | 392.6 | 24202 | 27.13 | 832 | 10.6 | 9.5 | 29.5 | 0.24 | 3.125 |
| 0.60 | 10.0 | 10.00 | 35.8 | 393.3 | 24269 | 27.17 | 833 | 10.6 | 9.3 | 29.4 | 0.18 | 3.108 |
| 0.62 | 10.0 | 10.03 | 35.7 | 393.0 | 24204 | 27.19 | 829 | 10.4 | 9.3 | 29.6 | 0.30 | 3.106 |
| 0.64 | 10.0 | 10.04 | 36.0 | 393.3 | 24236 | 27.21 | 828 | 10.6 | 9.6 | 29.4 | 0.29 | 3.070 |
| 0.66 | 10.0 | 9.98 | 35.8 | 392.6 | 24220 | 27.16 | 833 | 10.4 | 9.5 | 29.6 | 0.24 | 3.112 |
| 0.68 | 10.0 | 10.02 | 36.1 | 393.2 | 24257 | 27.16 | 832 | 10.5 | 9.5 | 29.4 | 0.31 | 3.083 |
| 0.70 | 10.0 | 10.01 | 35.8 | 393.3 | 24219 | 27.12 | 832 | 10.5 | 9.6 | 29.4 | 0.14 | 3.104 |
| 0.72 | 10.0 | 10.07 | 35.7 | 392.5 | 24286 | 27.27 | 829 | 10.7 | 9.4 | 29.3 | 0.32 | 3.102 |
| 0.74 | 10.0 | 9.98 | 35.9 | 393.5 | 24241 | 27.18 | 834 | 10.6 | 9.3 | 29.5 | 0.29 | 3.104 |
| 0.76 | 10.0 | 9.95 | 35.3 | 393.3 | 24226 | 27.26 | 834 | 10.4 | 9.5 | 29.6 | 0.28 | 3.157 |
| 0.78 | 10.0 | 9.96 | 35.8 | 393.1 | 24254 | 27.15 | 828 | 10.6 | 9.3 | 29.5 | 0.22 | 3.093 |
| 0.80 | 10.0 | 10.12 | 35.7 | 393.0 | 24261 | 27.17 | 835 | 10.8 | 9.6 | 29.5 | 0.32 | 3.126 |
| 0.82 | 10.0 | 10.05 | 36.0 | 392.9 | 24223 | 27.16 | 833 | 10.6 | 9.4 | 29.4 | 0.28 | 3.094 |
| 0.84 | 10.0 | 10.00 | 35.5 | 392.6 | 24250 | 27.22 | 831 | 10.4 | 9.4 | 29.6 | 0.18 | 3.130 |
| 0.86 | 10.0 | 10.00 | 35.5 | 392.6 | 24217 | 27.22 | 830 | 10.7 | 9.3 | 29.7 | 0.24 | 3.118 |
| 0.88 | 10.0 | 10.09 | 35.7 | 393.2 | 24267 | 27.17 | 833 | 10.5 | 9.5 | 29.5 | 0.20 | 3.119 |
| 0.90 | 10.0 | 10.04 | 35.3 | 393.3 | 24255 | 27.20 | 834 | 10.4 | 9.6 | 29.3 | 0.24 | 3.159 |
| 0.92 | 10.0 | 9.99 | 36.1 | 393.2 | 24244 | 27.14 | 833 | 10.5 | 9.4 | 29.6 | 0.23 | 3.086 |
| 0.94 | 10.0 | 9.96 | 35.6 | 393.0 | 24238 | 27.14 | 831 | 10.5 | 9.4 | 29.6 | 0.19 | 3.119 |
| 0.96 | 10.0 | 9.98 | 36.0 | 393.3 | 24318 | 27.18 | 831 | 10.7 | 9.5 | 29.4 | 0.26 | 3.089 |
| 0.98 | 10.0 | 9.99 | 35.7 | 393.2 | 24203 | 27.15 | 836 | 10.7 | 9.4 | 29.4 | 0.24 | 3.132 |
| 1.00 | 10.0 | 9.96 | 35.5 | 393.4 | 24223 | 27.23 | 835 | 10.6 | 9.5 | 29.6 | 0.31 | 3.145 |
| 1.02 | 10.0 | 10.07 | 35.5 | 393.0 | 24210 | 27.24 | 836 | 10.3 | 9.5 | 29.4 | 0.32 | 3.143 |
| 1.04 | 10.0 | 9.92 | 36.1 | 393.2 | 24242 | 27.14 | 837 | 10.6 | 9.3 | 29.4 | 0.30 | 3.100 |
| 1.06 | 10.0 | 9.96 | 35.2 | 393.4 | 24192 | 27.17 | 837 | 10.6 | 9.4 | 29.5 | 0.28 | 3.178 |

… (4,147 more rows in the original file)

## EC125\_compressor\_map\_rev4.csv

[Open the file](inputs/EC125_compressor_map_rev4.csv) · CSV table, 3 KB

| # EC125 compressor stage - performance map | rev 4 | 2025-08-22 (E. Kelley) |   |   |
|---|---|---|---|---|
| # Corrected to 298.15 K and 100.0 kPa abs at compressor inlet flange. PR total-to-total | efficiency isentropic total-to-total | adiabatic |   |   |
| # Point 1 of each line is the surge point. Flow uncertainty +/-2.0 % | PR +/-0.5 % |   |   |   |
| N\_CORR\_RPM | POINT | W\_CORR\_GPS | PR\_TT | ETA\_IS |
| 20000 | 1 | 7.9 | 1.072 | 0.678 |
| 20000 | 2 | 11.6 | 1.070 | 0.705 |
| 20000 | 3 | 15.3 | 1.068 | 0.727 |
| 20000 | 4 | 19.8 | 1.064 | 0.741 |
| 20000 | 5 | 24.6 | 1.059 | 0.744 |
| 20000 | 6 | 29.4 | 1.050 | 0.731 |
| 20000 | 7 | 33.8 | 1.040 | 0.707 |
| 20000 | 8 | 38.3 | 1.028 | 0.665 |
| 20000 | 9 | 42.0 | 1.015 | 0.612 |
| 20000 | 10 | 44.9 | 1.004 | 0.558 |
| 30000 | 1 | 15.8 | 1.165 | 0.686 |
| 30000 | 2 | 20.8 | 1.161 | 0.712 |
| 30000 | 3 | 25.9 | 1.156 | 0.733 |
| 30000 | 4 | 32.0 | 1.148 | 0.750 |
| 30000 | 5 | 38.6 | 1.134 | 0.749 |
| 30000 | 6 | 45.2 | 1.116 | 0.734 |
| 30000 | 7 | 51.3 | 1.093 | 0.714 |
| 30000 | 8 | 57.4 | 1.064 | 0.671 |
| 30000 | 9 | 62.5 | 1.035 | 0.616 |
| 30000 | 10 | 66.6 | 1.008 | 0.562 |
| 40000 | 1 | 25.7 | 1.298 | 0.690 |
| 40000 | 2 | 31.9 | 1.291 | 0.720 |
| 40000 | 3 | 38.2 | 1.282 | 0.739 |
| 40000 | 4 | 45.6 | 1.267 | 0.752 |
| 40000 | 5 | 53.7 | 1.242 | 0.755 |
| 40000 | 6 | 61.8 | 1.208 | 0.744 |
| 40000 | 7 | 69.3 | 1.167 | 0.717 |
| 40000 | 8 | 76.8 | 1.115 | 0.678 |
| 40000 | 9 | 83.0 | 1.063 | 0.621 |
| 40000 | 10 | 88.0 | 1.015 | 0.567 |
| 50000 | 1 | 37.5 | 1.471 | 0.694 |
| 50000 | 2 | 44.7 | 1.460 | 0.724 |
| 50000 | 3 | 51.9 | 1.446 | 0.744 |
| 50000 | 4 | 60.5 | 1.421 | 0.757 |
| 50000 | 5 | 69.8 | 1.383 | 0.757 |
| 50000 | 6 | 79.1 | 1.329 | 0.746 |
| 50000 | 7 | 87.7 | 1.264 | 0.722 |
| 50000 | 8 | 96.3 | 1.182 | 0.681 |
| 50000 | 9 | 103.5 | 1.099 | 0.627 |
| 50000 | 10 | 109.2 | 1.024 | 0.570 |
| 60000 | 1 | 51.2 | 1.684 | 0.700 |
| 60000 | 2 | 59.1 | 1.669 | 0.728 |
| 60000 | 3 | 67.0 | 1.648 | 0.744 |
| 60000 | 4 | 76.5 | 1.612 | 0.760 |
| 60000 | 5 | 86.8 | 1.556 | 0.760 |
| 60000 | 6 | 97.1 | 1.478 | 0.750 |
| 60000 | 7 | 106.6 | 1.384 | 0.727 |
| 60000 | 8 | 116.1 | 1.264 | 0.683 |
| 60000 | 9 | 124.0 | 1.144 | 0.630 |
| 60000 | 10 | 130.4 | 1.034 | 0.574 |
| 70000 | 1 | 66.5 | 1.939 | 0.702 |
| 70000 | 2 | 75.0 | 1.917 | 0.727 |
| 70000 | 3 | 83.5 | 1.889 | 0.750 |
| 70000 | 4 | 93.7 | 1.840 | 0.760 |
| 70000 | 5 | 104.7 | 1.763 | 0.763 |
| 70000 | 6 | 115.8 | 1.656 | 0.750 |

… (44 more rows in the original file)

## EC125\_datasheet.pdf

[Open the file](inputs/EC125_datasheet.pdf) · PDF, 4 KB

```
40-1187-DS rev 6   Dunmoor Flow Technologies
Page 1
Dunmoor Flow Technologies
EC125 electric centrifugal compressor: engineering data
sheet 40-1187-DS rev 6
Prepared: E. Kelley, Turbomachinery. 2025-09-04. Single stage, air bearings, direct-drive permanent magnet motor,
liquid-cooled housing and inverter.
1. Mechanical
Item
Value
Note
Maximum continuous speed
105,000 rpm
Overspeed trip
110,000 rpm
Rotating inertia
3.6e-5 kg m2
balance assembly 40-1187-02: wheel, shaft, thrust
disc (1)
Bearing and windage loss
included in stage efficiency
Maximum discharge temperature
175 °C
housing limit
(1) As weighed on the balance stand before fitting magnet sleeve 40-1187-05.
2. Motor torque limit
Speed, rpm
0
60,000
70,000
80,000
90,000
100,000
110,000
Torque, N m
2.4
2.4
2.4
2.3
2.1
1.9
1.7
The controller also caps torque so that inverter DC input does not exceed 22 kW. Braking torque is limited to 0.30 N m
at all speeds.
3. Motor and inverter efficiency, combined
Speed, rpm
0
20,000
40,000
60,000
80,000
100,000
110,000
Efficiency
0.700
0.800
0.870
0.900
0.920
0.925
0.925
Same value used for motoring (DC input = shaft / efficiency) and braking (DC return = shaft x efficiency).
4. Inlet
Item
Value
Air filter and inlet duct loss
1.6 kPa at 120 g/s, 98.6 kPa abs, 25 °C; proportional to flow squared / density
5. Aerodynamic map
See EC125_compressor_map_rev4.csv. Speed lines 20,000 to 108,000 rpm corrected. The surge line was taken on
Gas Stand 4 as the last steady point before discharge pressure oscillation, with the standard stand discharge pipe
fitted. The map is not valid to the left of the surge line.
```

## PCC-ICD-0093\_RevC\_air\_system.pdf

[Open the file](inputs/PCC-ICD-0093_RevC_air_system.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
PCC-ICD-0093 Rev C   Palisade Coach Corporation - supplied in confidence
Page 1
Palisade Coach Corporation
PCC-ICD-0093 Rev C: CF-120 engine air system,
interface and performance requirements
Issued 2025-12-02. Approved: I. Perkins, Powertrain Integration. Supplier: Dunmoor Flow Technologies, Charlotte, NC.
Supersedes Rev B (2025-08-14).
1. Scope
This document covers the cathode air path of the CF-120 engine from air filter inlet to exhaust outlet, as installed in the
Palisade 40-ft coach: electric compressor, charge air cooler, membrane humidifier, stack cathode, back-pressure valve
(BPV) and their control. The engine is coupled to the coach high-voltage bus through a boost converter. A traction
battery carries the difference between driver demand and engine net power.
2. Operating sites and life
Site
Elevation
Design ambient
Relative humidity
Fixed auxiliaries
Charlotte depot
230 m
25 °C
50 %
3.4 kW
Aurora, CO depot
1,650 m
35 °C
20 %
5.2 kW
2.1 Fixed auxiliaries are coolant pump, radiator fans and hydrogen recirculation. The compressor inverter is not
included in them.
2.2 One calibration file is loaded at both depots and stays in the engine for its life. All requirements in sections 4 and 5
apply at both sites, from beginning of life to 20,000 h.
3. Definitions
Net power: boost converter output (stack gross electrical power x 0.975) less compressor inverter DC input less fixed
auxiliaries. The converter current loop holds delivered net power at the rate-limited request; its dynamics may be
neglected.
Cathode lambda: oxygen entering the stack cathode divided by oxygen consumed by the stack current at the same
instant.
Surge margin: (W - Wsurge) / W x 100 %, where W is corrected compressor flow and Wsurge is corrected surge-line flow
at the same pressure ratio, at the same instant.
Response time: time for delivered net power to pass from 10 % to 90 % of a step request between 10 kW and 100 kW.
Cathode outlet RH: from a steady water balance on the cathode (vapor in with the humidified air plus all product
water), at cathode outlet pressure and coolant outlet temperature. Values above 100 % mean liquid water.
4. Limits
No.
Quantity
Limit
Applies
4.1
Cathode lambda
not below 1.60
at every instant
4.2
Surge margin
not below 10 %
at every instant, steady and transient
4.3
Compressor shaft speed
not above 105,000 rpm
steady; 108,000 rpm transient
4.4
Compressor discharge temperature
not above 160 °C
longer than 30 s
4.5
Compressor inverter DC input
not above 22 kW
at every instant
4.6
Anode pressure minus cathode inlet pressure
5 to 35 kPa
at every instant
4.7
Cathode outlet RH
not below 90 %
net power of 80 kW or more, held
longer than 60 s

--- page 2 of 2 ---
PCC-ICD-0093 Rev C   Palisade Coach Corporation - supplied in confidence
Page 2
5. Response
No.
Quantity
Requirement
5.1
Response time, rising
1.0 s or less
5.2
Response time, falling (traction battery at upper charge limit)
1.0 s or less
6. Precedence and deviations
6.1 Section 4 limits are conditions of the stack and compressor warranties. Palisade will not accept a deviation from
them.
6.2 A deviation from section 5 may be requested. The request shall state the value that can be met, the site and life
condition that sets it, and the reason.
6.3 Where compliance is shown by simulation, the supplier shall state how well the model reproduces test data and
how that error compares with each reported margin.
7. Duty
7.1 Compliance is shown on the Route 9 worst-case segment supplied as a 10 Hz net power request (file
PCC_duty_route9_10Hz.csv) and on the 10-100-10 kW step of section 3.
8. Revision history
Rev
Date
Change
A
2025-05-20
First issue
B
2025-08-14
Aurora site added
C
2025-12-02
4.7 added after stack supplier review; 4.6 upper limit changed from 40 to 35 kPa
```

## PCC\_duty\_route9\_10Hz.csv

[Open the file](inputs/PCC_duty_route9_10Hz.csv) · CSV table, 100 KB

| # Palisade Coach - CF-120 net power request | Route 9 worst-case segment | 10 Hz | logged 2025-10-02 coach 4417 |
|---|---|---|---|
| # PNET\_REQ = request to engine before engine-side rate limiting |   |   |   |
| T\_S | PNET\_REQ\_KW | VCU\_MODE |   |
| 0.0 | 10.0 | IDLE |   |
| 0.1 | 10.0 | IDLE |   |
| 0.2 | 10.0 | IDLE |   |
| 0.3 | 10.0 | IDLE |   |
| 0.4 | 10.0 | IDLE |   |
| 0.5 | 10.0 | IDLE |   |
| 0.6 | 10.0 | IDLE |   |
| 0.7 | 10.0 | IDLE |   |
| 0.8 | 10.0 | IDLE |   |
| 0.9 | 10.0 | IDLE |   |
| 1.0 | 10.0 | IDLE |   |
| 1.1 | 10.0 | IDLE |   |
| 1.2 | 10.0 | IDLE |   |
| 1.3 | 10.0 | IDLE |   |
| 1.4 | 10.0 | IDLE |   |
| 1.5 | 10.0 | IDLE |   |
| 1.6 | 10.0 | IDLE |   |
| 1.7 | 10.0 | IDLE |   |
| 1.8 | 10.0 | IDLE |   |
| 1.9 | 10.0 | IDLE |   |
| 2.0 | 10.0 | IDLE |   |
| 2.1 | 10.0 | IDLE |   |
| 2.2 | 10.0 | IDLE |   |
| 2.3 | 10.0 | IDLE |   |
| 2.4 | 10.0 | IDLE |   |
| 2.5 | 10.0 | IDLE |   |
| 2.6 | 10.0 | IDLE |   |
| 2.7 | 10.0 | IDLE |   |
| 2.8 | 10.0 | IDLE |   |
| 2.9 | 10.0 | IDLE |   |
| 3.0 | 10.0 | IDLE |   |
| 3.1 | 10.0 | IDLE |   |
| 3.2 | 10.0 | IDLE |   |
| 3.3 | 10.0 | IDLE |   |
| 3.4 | 10.0 | IDLE |   |
| 3.5 | 10.0 | IDLE |   |
| 3.6 | 10.0 | IDLE |   |
| 3.7 | 10.0 | IDLE |   |
| 3.8 | 10.0 | IDLE |   |
| 3.9 | 10.0 | IDLE |   |
| 4.0 | 10.0 | IDLE |   |
| 4.1 | 10.0 | IDLE |   |
| 4.2 | 10.0 | IDLE |   |
| 4.3 | 10.0 | IDLE |   |
| 4.4 | 10.0 | IDLE |   |
| 4.5 | 10.0 | IDLE |   |
| 4.6 | 10.0 | IDLE |   |
| 4.7 | 10.0 | IDLE |   |
| 4.8 | 10.0 | IDLE |   |
| 4.9 | 10.0 | IDLE |   |
| 5.0 | 10.0 | IDLE |   |
| 5.1 | 10.0 | IDLE |   |
| 5.2 | 10.0 | IDLE |   |
| 5.3 | 10.0 | IDLE |   |
| 5.4 | 10.0 | IDLE |   |
| 5.5 | 10.0 | IDLE |   |
| 5.6 | 10.0 | IDLE |   |

… (5,744 more rows in the original file)

## R-0611\_gas\_stand.csv

[Open the file](inputs/R-0611_gas_stand.csv) · CSV table, 179 KB

| # Dunmoor Flow Technologies - Gas Stand 4 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # Run: R-0611   Date: 2025-11-18   Operator: R. Gibson / J. Soto |   |   |   |   |   |   |   |
| # UUT: EC125 S/N 2509-031 (production rotor)   Baro 98.71 kPa abs   Inlet air 22.2 degC |   |   |   |   |   |   |   |
| # Speed setpoint steps; inverter gate-off coast 29.00-31.50 s (N\_SET = OFF) |   |   |   |   |   |   |   |
| # Pressures gauge. Outlet orifice plate fixed for whole run |   |   |   |   |   |   |   |
| T\_S | N\_SET\_RPM | N\_COMP\_RPM | TQ\_MOT\_NM | AFM\_01\_SLPM | P\_IN\_KPAG | P\_DIS\_KPAG | T\_DIS\_C |
| 0.00 | 40000 | 40023 | 0.290 | 3380 | -0.61 | 13.0 | 38.4 |
| 0.01 | 40000 | 40009 | 0.303 | 3384 | -0.58 | 13.0 | 38.0 |
| 0.02 | 40000 | 39978 | 0.301 | 3362 | -0.54 | 13.2 | 38.3 |
| 0.03 | 40000 | 40007 | 0.279 | 3377 | -0.58 | 13.2 | 38.4 |
| 0.04 | 40000 | 40027 | 0.296 | 3389 | -0.56 | 13.0 | 38.5 |
| 0.05 | 40000 | 39989 | 0.282 | 3396 | -0.58 | 12.9 | 38.5 |
| 0.06 | 40000 | 39993 | 0.272 | 3365 | -0.61 | 13.2 | 38.6 |
| 0.07 | 40000 | 39993 | 0.273 | 3376 | -0.58 | 13.1 | 38.4 |
| 0.08 | 40000 | 39982 | 0.275 | 3373 | -0.58 | 13.0 | 38.3 |
| 0.09 | 40000 | 40005 | 0.282 | 3369 | -0.57 | 13.2 | 38.3 |
| 0.10 | 40000 | 40002 | 0.288 | 3366 | -0.57 | 13.3 | 38.4 |
| 0.11 | 40000 | 39991 | 0.278 | 3378 | -0.63 | 13.0 | 38.3 |
| 0.12 | 40000 | 39992 | 0.280 | 3387 | -0.60 | 13.3 | 38.4 |
| 0.13 | 40000 | 39998 | 0.280 | 3361 | -0.60 | 13.2 | 38.4 |
| 0.14 | 40000 | 40002 | 0.269 | 3387 | -0.60 | 13.0 | 38.1 |
| 0.15 | 40000 | 39995 | 0.281 | 3384 | -0.56 | 13.0 | 38.3 |
| 0.16 | 40000 | 40011 | 0.289 | 3362 | -0.58 | 13.1 | 38.4 |
| 0.17 | 40000 | 40004 | 0.255 | 3392 | -0.56 | 13.0 | 38.3 |
| 0.18 | 40000 | 40004 | 0.274 | 3383 | -0.61 | 13.4 | 38.7 |
| 0.19 | 40000 | 40008 | 0.276 | 3381 | -0.56 | 12.9 | 38.3 |
| 0.20 | 40000 | 39979 | 0.275 | 3366 | -0.61 | 13.4 | 38.1 |
| 0.21 | 40000 | 40014 | 0.265 | 3397 | -0.62 | 13.0 | 38.3 |
| 0.22 | 40000 | 39994 | 0.261 | 3366 | -0.60 | 13.3 | 38.4 |
| 0.23 | 40000 | 39983 | 0.291 | 3387 | -0.53 | 13.3 | 38.2 |
| 0.24 | 40000 | 39991 | 0.300 | 3357 | -0.60 | 13.0 | 38.4 |
| 0.25 | 40000 | 39981 | 0.298 | 3393 | -0.62 | 13.0 | 38.6 |
| 0.26 | 40000 | 39976 | 0.281 | 3382 | -0.62 | 13.1 | 38.4 |
| 0.27 | 40000 | 39999 | 0.273 | 3361 | -0.50 | 13.0 | 38.4 |
| 0.28 | 40000 | 40000 | 0.283 | 3368 | -0.66 | 13.1 | 38.3 |
| 0.29 | 40000 | 40032 | 0.277 | 3369 | -0.58 | 13.1 | 38.5 |
| 0.30 | 40000 | 39998 | 0.270 | 3379 | -0.50 | 13.1 | 38.5 |
| 0.31 | 40000 | 39996 | 0.278 | 3373 | -0.57 | 13.1 | 38.3 |
| 0.32 | 40000 | 40007 | 0.275 | 3392 | -0.61 | 12.9 | 38.3 |
| 0.33 | 40000 | 39966 | 0.277 | 3380 | -0.55 | 13.0 | 38.3 |
| 0.34 | 40000 | 40014 | 0.265 | 3389 | -0.57 | 13.0 | 38.5 |
| 0.35 | 40000 | 39995 | 0.280 | 3389 | -0.59 | 13.2 | 38.2 |
| 0.36 | 40000 | 40044 | 0.280 | 3373 | -0.60 | 13.0 | 38.7 |
| 0.37 | 40000 | 39995 | 0.295 | 3391 | -0.61 | 12.9 | 38.2 |
| 0.38 | 40000 | 39992 | 0.281 | 3372 | -0.60 | 13.1 | 38.6 |
| 0.39 | 40000 | 39971 | 0.288 | 3379 | -0.60 | 13.0 | 38.5 |
| 0.40 | 40000 | 40021 | 0.308 | 3375 | -0.63 | 13.0 | 38.4 |
| 0.41 | 40000 | 39989 | 0.271 | 3382 | -0.59 | 12.8 | 38.4 |
| 0.42 | 40000 | 39987 | 0.286 | 3388 | -0.60 | 13.4 | 38.6 |
| 0.43 | 40000 | 40007 | 0.267 | 3384 | -0.60 | 13.2 | 38.5 |
| 0.44 | 40000 | 39993 | 0.272 | 3378 | -0.53 | 13.1 | 38.3 |
| 0.45 | 40000 | 39955 | 0.282 | 3372 | -0.59 | 13.1 | 38.6 |
| 0.46 | 40000 | 40056 | 0.278 | 3372 | -0.62 | 13.0 | 38.3 |
| 0.47 | 40000 | 39978 | 0.291 | 3383 | -0.60 | 13.1 | 38.2 |
| 0.48 | 40000 | 40001 | 0.294 | 3368 | -0.60 | 13.1 | 38.9 |
| 0.49 | 40000 | 40031 | 0.286 | 3374 | -0.60 | 13.1 | 38.4 |
| 0.50 | 40000 | 40004 | 0.266 | 3370 | -0.61 | 13.0 | 38.5 |
| 0.51 | 40000 | 40026 | 0.288 | 3370 | -0.59 | 12.9 | 38.4 |
| 0.52 | 40000 | 40024 | 0.302 | 3379 | -0.58 | 13.2 | 38.6 |
| 0.53 | 40000 | 39969 | 0.280 | 3374 | -0.60 | 13.2 | 38.3 |

… (3,946 more rows in the original file)

## RE\_CF-120\_rates\_CC-120-07.eml

[Open the file](inputs/RE_CF-120_rates_CC-120-07.eml) · email, 2 KB

```
From: Virginia Lawrence <virginia.lawrence@dunmoorflow.com>
To: Astrid Greene <astrid.greene@dunmoorflow.com>
Cc: Jeanette Baker <jeanette.baker@dunmoorflow.com>, Emeka Kelley <emeka.kelley@dunmoorflow.com>
Date: Tue, 13 Jan 2026 08:47:12 -0500
Subject: RE: CF-120 air path - rates for release CC-120-07

Astrid,

Tables are frozen as of yesterday. For the four rates I have put these on the sheet:

  PNET_UP 30 kW/s, PNET_DN 50 kW/s, N_DN 30 krpm/s, BPV_CL 6 deg/s

How I got there. The cell ran 70 kW/s up and LAMBDA_CALC went to 1.55 with the
limit at 1.60, so 70 is out. Scaling the dip gives about 30. The falling-side
numbers are what we ran in E-2207. I worked the surge margin from that record
against the rev 4 map and the lowest point on the 100-10 tip-out was about 14 %,
so I left them alone. If anyone wants more room on tip-out I would bring N_DN
down to 10 so the compressor keeps flowing while the load comes off.

No preference from me between B and C. A is the best for stack voltage.

Virginia

-----Original Message-----
From: Emeka Kelley <emeka.kelley@dunmoorflow.com>
Sent: Monday, January 12, 2026 4:31 PM
To: Virginia Lawrence; Astrid Greene
Cc: Jeanette Baker
Subject: RE: CF-120 air path - rates for release CC-120-07

From the compressor side C is the easy one. It sits furthest from the surge
line everywhere I looked and has air to spare on the way up. Speed at Aurora
is high but inside 105. I would take C and close this out.

Emeka

-----Original Message-----
From: Jeanette Baker <jeanette.baker@dunmoorflow.com>
Sent: Monday, January 12, 2026 2:06 PM
To: Virginia Lawrence; Emeka Kelley; Astrid Greene
Subject: CF-120 air path - rates for release CC-120-07

All,

Isabella Perkins at Palisade wants one calibration file for the first
14 coaches, 8 to Charlotte and 6 to Aurora. She has had our one-second
commitment in her program plan since October, so if we are going to miss it
anywhere she wants the number from us before the 23 January review, with the
reason. She will ask for the model runs behind it.

Jeanette
```

## TR-2231\_test\_record.docx

[Open the file](inputs/TR-2231_test_record.docx) · Word document, 38 KB

#### TR-2231: EC125 / CF-120 air-path test record

Prepared by Ronald Gibson, Test Operations, 2025-12-16. Covers gas stand run R-0611 (2025-11-18) and engine cell run E-2207 (2025-12-11). Raw logs are filed as R-0611_gas_stand.csv (100 Hz) and E-2207_engine_cell.csv (50 Hz). Same compressor, S/N 2509-031, in both runs.

##### 1. Configuration

###### R-0611, Gas Stand 4

Compressor with stand filter (same loss as AF-3), hot discharge, no cooler and no stack. Discharge pipe 60 mm ID x 1,250 mm, then flow-conditioning section of 1.07 L, then fixed orifice plate to room. Plate effective area 430 mm2. Speed steps 40-75-95-55-85 krpm, inverter gate off from 85 krpm for 2.5 s, restart to 40 krpm.

###### E-2207, Engine Cell 2

Complete CF-120 engine, stack at 61 h. CAC-7, HM-40 and BV-60 fitted. Air loop close-coupled on the cell frame with cell pipework:

| **Cell line** | **From / to**                | **Bore ID, mm** | **Length, mm** |
|---------------|------------------------------|-----------------|----------------|
| C1            | Compressor outlet to CAC-7   | 60              | 220            |
| C2            | CAC-7 to HM-40 dry in        | 60              | 240            |
| C3            | HM-40 dry out to stack       | 60              | 340            |
| C4            | Stack outlet to HM-40 wet in | 60              | 210            |
| C5            | HM-40 wet out to BV-60       | 60              | 140            |

Calibration CAL_B with PNET_UP 70, PNET_DN 50, N_DN 30, BPV_CL 6. Requests: 10-100-10-60-100-10 kW. Cell auxiliaries 3.4 kW. Coolant outlet 75 degC throughout.

##### 2. Instruments

| **Channel**             | **Type**                        | **Range**        | **Accuracy** | **63 % response** | **Remarks**                 |
|-------------------------|---------------------------------|------------------|--------------|-------------------|-----------------------------|
| N_COMP_RPM              | Motor resolver                  | 0-120,000 rpm    | +/-50 rpm    | \< 2 ms           |                             |
| TQ_MOT_NM               | Inverter estimate               | +/-3 N m         | +/-2 % rdg   | \< 2 ms           | stand only                  |
| AFM_01_SLPM             | Thermal mass flow, filter inlet | 0-9,000 slpm     | +/-1.5 % rdg | 0.35 s            | slpm at 0 degC, 101.325 kPa |
| P_DIS, P_CA_IN, P_AN_IN | Piezoresistive, gauge           | 0-250 kPag       | +/-0.3 kPa   | 10 ms             | zeroed to room before run   |
| T_DIS_C                 | Type K, 3 mm sheath             | 0-250 degC       | +/-1.5 degC  | 1.6 s             | stand only                  |
| I_STACK, V_STACK        | Cell DAQ                        | 0-600 A, 0-500 V | +/-0.3 %     | \< 5 ms           |                             |
| BPV_POS_DEG             | Actuator encoder                | 0-90 deg         | +/-0.2 deg   | \< 5 ms           |                             |
| P_COMP_DC_KW            | Inverter DC link                | 0-30 kW          | +/-1 %       | \< 5 ms           |                             |

##### 3. Observations

- R-0611: no events. Inlet depression and discharge pressure repeat the rev 4 map within 1 % at steady points.

- E-2207: no surge heard or logged on either tip-out. Anode-cathode pressure difference stayed under 24 kPa.

- E-2207: LAMBDA_CALC is the online channel computed from AFM_01 and I_STACK. Lowest value 1.55, at the end of the 10-100 kW rise at t = 9.3 s. Online alarm is set at 1.60 and tripped three times.

- E-2207: cell voltages on the CVM stayed within 14 mV of each other through all three rises.
