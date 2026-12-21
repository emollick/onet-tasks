# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BSM-90-20\_Motor\_Data\_Sheet.pdf

[Open the file](inputs/BSM-90-20_Motor_Data_Sheet.pdf) · PDF, 99 KB

```
--- page 1 of 2 ---
TESSARO MOTORI   |   BSM-90-20   |   Data sheet
DS-BSM90-20-36L   Ed. 07/2025   Data subject to change
1
BSM-90-20 brushless servomotor
Permanent-magnet synchronous motor for battery vehicles. Surface magnets, sinusoidal back-EMF,
star-connected winding, integrated 14-bit single-turn encoder. Winding variant 36L.
Electrical and mechanical data
Quantity
Symbol
Value
Unit
Condition
Nominal supply
Udc
36
V dc
Number of poles
8
Rated speed
nN
3000
rpm
Rated torque
MN
2.0
N·m
S1, winding at 120 °C
Continuous stall torque
M0
2.2
N·m
S1, winding at 120 °C
Peak torque
Mmax
6.0
N·m
10 s max
Rated current
IN
36.2
A rms
Phase current
Peak current
Imax
109
A rms
Phase current, 10 s max
Torque constant
kT
0.0552
N·m/A rms
20 °C, ±5 %, linear to Mmax
within 3 %
Voltage constant
kE
3.33
V rms per 1000
rpm
Line to line, 20 °C
Winding resistance
RUV
50
mΩ
Line to line, 20 °C, at
connector
Winding inductance
LUV
0.160
mH
Line to line, 1 kHz, at IN
Winding inductance, saturated
LUV,max
0.124
mH
Line to line, 1 kHz, at Imax
Saliency
Lq/Ld
1.0
Within 4 %
Rotor inertia
JR
1.45 × 10-4
kg·m²
With encoder magnet
Winding thermal time constant
τW
38
s
Housing thermal time constant
τH
21
min
Mounted on 250 × 250 × 10
mm steel plate
Mass
m
3.4
kg
Insulation class
F
Winding limit 155 °C
Copper temperature coefficient for RUV: 0.00393 per °C, referred to 20 °C.
Torque and speed at 36 V dc

--- page 2 of 2 ---
TESSARO MOTORI   |   BSM-90-20   |   Data sheet
DS-BSM90-20-36L   Ed. 07/2025   Data subject to change
2
Encoder and temperature sensor
Item
Value
Encoder
Magnetic, single turn, 16,384 counts per revolution, SPI
Winding sensor
KTY84-130, between phases U and V
Encoder supply
5 V ±5 %, 45 mA
Connections
Connector
Pin
Signal
Connector
Pin
Signal
X1 power
U
Phase U
X2 signal
4
MOSI
X1 power
V
Phase V
X2 signal
5
MISO
X1 power
W
Phase W
X2 signal
6
CS
X2 signal
1
+5 V
X2 signal
7
KTY +
X2 signal
2
0 V
X2 signal
8
KTY −
X2 signal
3
SCK
X2 signal
Shell
Screen
Positive rotation is clockwise seen from the shaft end with phase sequence U, V, W.
```

## CRS-2417\_RevC\_Steer\_Control\_Requirements.docx

[Open the file](inputs/CRS-2417_RevC_Steer_Control_Requirements.docx) · Word document, 40 KB

| Document  | CRS-2417                                                       |
|-----------|----------------------------------------------------------------|
| Revision  | C, released 2026-08-14                                         |
| Product   | RS-35 stand-up reach truck, 36 V, 3,500 lb (1,590 kg) capacity |
| Subsystem | SDU-4 electric steer drive unit with SDC-36 steer controller   |
| Prepared  | Ann Nguyen, Steering Systems                                   |
| Approved  | George Thibodeaux, Manager, Steering and Motion Controls       |

#### 1 Scope

This specification gives the closed-loop performance required of the SDU-4 steer drive unit. The operator’s steer tiller has no mechanical connection to the drive wheel. The vehicle controller sends a steer angle command over CAN, and the SDC-36 controller drives a permanent-magnet synchronous motor through a planetary reducer and a pinion and ring gear to turn the complete drive unit about its vertical steer axis.

The gains and settings released under this specification form one common parameter set for all RS-35 trucks. Gain scheduling is not used.

#### 2 Reference documents

| **Document**                | **Title**                                                                   |
|-----------------------------|-----------------------------------------------------------------------------|
| ME-2417-04                  | SDU-4 drive train data                                                      |
| BSM-90-20                   | Tessaro Motori steer motor data sheet                                       |
| SDC36-PM-E, sections 4 to 8 | Norvane SDC-36 parameter manual (extract)                                   |
| TL-26-0713-A and -B         | SDU-4 frequency response records                                            |
| PS-2417                     | RS-35 steer controller parameter sheet                                      |
| FS-2417-02                  | Functional safety parameters, steer system (fixed values appear in PS-2417) |

#### 3 Operating conditions

| **Item**                        | **Value**                                                                                                                |
|---------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| Voltage at controller terminals | 36 V nominal, 28 V minimum, 42 V maximum                                                                                 |
| Steer motor winding temperature | 20 °C to 120 °C for control design                                                                                       |
| Steer travel                    | ±90° from straight ahead; soft limits at ±91°                                                                            |
| Worst steering load             | Truck laden and standing still on brushed concrete. Scrub torque per ME-2417-04, treated as constant and opposing motion |
| Duty for motor heating          | 7 full 180° moves per minute, laden and standing still, continuous. Motor at rest between moves with no holding current  |
| Small-signal conditions         | A: drive wheel lifted. B: laden, rolling at 1.0 m/s. One frequency response record is supplied for each                  |

#### 4 Performance requirements

##### 4.1 Current loop

| **ID** | **Requirement**                                                                                                                |
|--------|--------------------------------------------------------------------------------------------------------------------------------|
| R1     | Open-loop crossover at least 500 Hz at the rated-current inductance and 20 °C.                                                 |
| R2     | Phase margin at least 60° over the full range of winding temperature and over the inductance range from rated to peak current. |

##### 4.2 Speed loop

R3 to R5 apply to conditions A and B, with all controller delays and filters included.

| **ID** | **Requirement**                                                                                                                                                                                                                                                            |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R3     | Open-loop crossover at least 16 Hz.                                                                                                                                                                                                                                        |
| R4     | Phase margin at least 50° and gain margin at least 10 dB.                                                                                                                                                                                                                  |
| R5     | The first torsional mode shall be gain stabilized. Open-loop gain shall be −6 dB or lower at every frequency from 50 Hz up. This shall hold with the torsional mode at its measured frequency and with the mode moved 6 % up or down, which covers unit-to-unit variation. |

##### 4.3 Steer angle loop

R6 to R10 are measured at the steer axis with the profile generator active. R7, R9 and R10 apply to conditions A and B.

| **ID** | **Requirement**                                                                                                                                                                                         |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R6     | A 180° move, laden and standing still at 28 V, shall be complete to within ±1.0° no more than 2.5 s after the command. Commanded steer rate shall not exceed 90°/s.                                     |
| R7     | A 5° step command shall settle to within ±0.25° in no more than 0.30 s from the command, with overshoot no greater than 0.25°.                                                                          |
| R8     | Phase margin of the angle loop at least 60°.                                                                                                                                                            |
| R9     | Following error no greater than 1.5° once steady at the maximum commanded rate.                                                                                                                         |
| R10    | A step load of 150 N·m at the steer axis while holding angle shall deflect the drive unit no more than 0.5°. The angle shall return to within ±0.1° in no more than 0.30 s with the load still applied. |

##### 4.4 Torque, current and voltage

| **ID** | **Requirement**                                                                                                                                                |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R11    | Current limit shall give at least 10 % more motor torque than the calculated peak needed for the R6 move.                                                      |
| R12    | At the current limit, motor, controller and gearbox peak ratings shall not be exceeded. Gearbox torque shall be calculated with no credit for friction losses. |
| R13    | RMS motor torque over the Section 3 duty shall not exceed the continuous stall torque of the motor.                                                            |
| R14    | Motor voltage needed at the peak point of the R6 move shall be within the voltage available at 28 V, with the winding at 120 °C.                               |

#### 5 Verification

For parameter release, R1 to R14 are verified by calculation. R3 to R5 use the measured frequency response records. R6, R7, R9 and R10 may be calculated or simulated with the drive train as two inertias joined by a spring and damper. Backlash is not included at this stage. Confirmation on truck P3 follows release and is covered by test request TR-26-118.

#### 6 Revision history

| **Rev** | **Date**   | **Change**                                                                               | **By**    |
|---------|------------|------------------------------------------------------------------------------------------|-----------|
| A       | 2026-03-06 | First issue                                                                              | A. Nguyen |
| B       | 2026-05-22 | Scrub torque raised after tire compound change; R10 added                                | A. Nguyen |
| C       | 2026-08-14 | Frequency response records TL-26-0713 referenced; R5 mode shift changed from 10 % to 6 % | A. Nguyen |

## FRF\_SDU4\_A\_lifted.csv

[Open the file](inputs/FRF_SDU4_A_lifted.csv) · CSV table, 11 KB

| # Cordray Lift Truck Corporation - Euclid Test Laboratory |   |   |   |
|---|---|---|---|
| # Record: TL-26-0713-A |   |   |   |
| # Test: steer drive unit frequency response | steer motor current to steer motor speed |   |   |
| # Unit under test: SDU-4 s/n P3-002 | truck RS-35 prototype P3 |   |   |
| # Condition: A - drive wheel lifted clear of floor | steer angle near 0 deg |   |   |
| # Operator: J. Hernandez   Analyzer: 2-ch DSA | swept sine | 64 averages per point |   |
| # Excitation: 4 A pk |   |   |   |
| # Bias: 3 A | reversing slowly to take up gear backlash |   |   |
| # Input: iq | A (peak of phase current) | from lab current probes and encoder angle |   |
| # Output: motor shaft speed | rad/s | from lab reference encoder on the motor shaft |   |
| # Measured outside the SDC-36 controller. No controller delay | filter or current-loop lag is included. |   |   |
| # Magnitude: dB re 1 (rad/s)/A   Phase: deg |   |   |   |
| # Date: 2026-08-11 |   |   |   |
| freq\_hz | mag\_db | phase\_deg | coherence |
| 1.000 | 21.522 | -82.74 | 0.9655 |
| 1.017 | 21.296 | -83.77 | 0.9658 |
| 1.034 | 21.495 | -84.46 | 0.9656 |
| 1.051 | 21.307 | -84.20 | 0.9665 |
| 1.069 | 20.901 | -82.52 | 0.9679 |
| 1.087 | 21.098 | -84.10 | 0.9680 |
| 1.105 | 20.834 | -83.94 | 0.9685 |
| 1.124 | 20.842 | -84.41 | 0.9696 |
| 1.143 | 20.566 | -84.20 | 0.9693 |
| 1.162 | 20.495 | -84.13 | 0.9708 |
| 1.182 | 20.273 | -84.61 | 0.9710 |
| 1.202 | 19.959 | -84.82 | 0.9714 |
| 1.222 | 19.913 | -85.45 | 0.9721 |
| 1.242 | 19.715 | -85.58 | 0.9725 |
| 1.263 | 19.765 | -84.60 | 0.9728 |
| 1.284 | 19.388 | -84.40 | 0.9731 |
| 1.306 | 19.178 | -84.36 | 0.9746 |
| 1.328 | 19.310 | -85.15 | 0.9747 |
| 1.350 | 19.223 | -85.94 | 0.9751 |
| 1.373 | 19.109 | -84.85 | 0.9763 |
| 1.396 | 18.922 | -84.95 | 0.9773 |
| 1.420 | 18.466 | -86.68 | 0.9764 |
| 1.444 | 18.422 | -84.97 | 0.9780 |
| 1.468 | 18.297 | -85.21 | 0.9785 |
| 1.493 | 18.211 | -84.46 | 0.9781 |
| 1.518 | 17.825 | -86.62 | 0.9791 |
| 1.543 | 17.928 | -86.79 | 0.9798 |
| 1.569 | 17.815 | -85.36 | 0.9798 |
| 1.596 | 17.536 | -87.24 | 0.9815 |
| 1.623 | 17.504 | -86.58 | 0.9810 |
| 1.650 | 17.472 | -86.87 | 0.9820 |
| 1.678 | 17.208 | -86.87 | 0.9829 |
| 1.706 | 17.168 | -87.54 | 0.9825 |
| 1.735 | 17.017 | -86.47 | 0.9826 |
| 1.764 | 16.810 | -85.75 | 0.9841 |
| 1.793 | 16.667 | -86.15 | 0.9839 |
| 1.824 | 16.445 | -86.21 | 0.9849 |
| 1.854 | 16.458 | -86.77 | 0.9846 |
| 1.886 | 16.147 | -85.71 | 0.9851 |
| 1.917 | 15.986 | -86.35 | 0.9863 |
| 1.949 | 15.971 | -86.08 | 0.9858 |
| 1.982 | 15.695 | -87.69 | 0.9865 |
| 2.016 | 15.651 | -86.62 | 0.9868 |
| 2.050 | 15.561 | -87.54 | 0.9870 |
| 2.084 | 15.332 | -86.73 | 0.9880 |
| 2.119 | 15.190 | -86.87 | 0.9879 |

… (314 more rows in the original file)

## FRF\_SDU4\_B\_laden\_rolling.csv

[Open the file](inputs/FRF_SDU4_B_laden_rolling.csv) · CSV table, 11 KB

| # Cordray Lift Truck Corporation - Euclid Test Laboratory |   |   |   |
|---|---|---|---|
| # Record: TL-26-0713-B |   |   |   |
| # Test: steer drive unit frequency response | steer motor current to steer motor speed |   |   |
| # Unit under test: SDU-4 s/n P3-002 | truck RS-35 prototype P3 |   |   |
| # Condition: B - truck laden 1 | 590 kg at 600 mm load center | rolling at 1.0 m/s on brushed concrete |   |
| # Operator: J. Hernandez   Analyzer: 2-ch DSA | swept sine | 64 averages per point |   |
| # Excitation: 12 A pk |   |   |   |
| # Bias: none | rolling |   |   |
| # Input: iq | A (peak of phase current) | from lab current probes and encoder angle |   |
| # Output: motor shaft speed | rad/s | from lab reference encoder on the motor shaft |   |
| # Measured outside the SDC-36 controller. No controller delay | filter or current-loop lag is included. |   |   |
| # Magnitude: dB re 1 (rad/s)/A   Phase: deg |   |   |   |
| # Date: 2026-08-12 |   |   |   |
| # Note: coherence below about 2 Hz is reduced by tire scrub |   |   |   |
| freq\_hz | mag\_db | phase\_deg | coherence |
| 1.000 | 16.875 | -34.91 | 0.9249 |
| 1.017 | 16.799 | -37.18 | 0.9262 |
| 1.034 | 17.077 | -34.52 | 0.9280 |
| 1.051 | 16.705 | -38.70 | 0.9296 |
| 1.069 | 16.963 | -37.33 | 0.9313 |
| 1.087 | 16.722 | -36.31 | 0.9322 |
| 1.105 | 17.117 | -38.80 | 0.9334 |
| 1.124 | 16.583 | -36.74 | 0.9353 |
| 1.143 | 16.536 | -36.41 | 0.9366 |
| 1.162 | 16.456 | -37.31 | 0.9365 |
| 1.182 | 16.447 | -39.30 | 0.9384 |
| 1.202 | 16.814 | -39.09 | 0.9403 |
| 1.222 | 16.199 | -41.44 | 0.9413 |
| 1.242 | 16.067 | -40.76 | 0.9417 |
| 1.263 | 16.133 | -41.17 | 0.9431 |
| 1.284 | 16.230 | -42.09 | 0.9444 |
| 1.306 | 15.856 | -42.50 | 0.9464 |
| 1.328 | 16.113 | -43.41 | 0.9475 |
| 1.350 | 16.039 | -45.93 | 0.9484 |
| 1.373 | 15.803 | -43.66 | 0.9506 |
| 1.396 | 15.717 | -44.23 | 0.9510 |
| 1.420 | 15.551 | -42.78 | 0.9527 |
| 1.444 | 15.566 | -44.76 | 0.9530 |
| 1.468 | 15.406 | -45.95 | 0.9553 |
| 1.493 | 15.665 | -45.56 | 0.9556 |
| 1.518 | 15.648 | -46.32 | 0.9565 |
| 1.543 | 15.263 | -47.47 | 0.9585 |
| 1.569 | 15.222 | -48.32 | 0.9587 |
| 1.596 | 14.843 | -49.92 | 0.9598 |
| 1.623 | 14.983 | -48.76 | 0.9622 |
| 1.650 | 15.032 | -47.73 | 0.9623 |
| 1.678 | 14.936 | -51.63 | 0.9644 |
| 1.706 | 14.829 | -51.21 | 0.9647 |
| 1.735 | 14.844 | -50.05 | 0.9658 |
| 1.764 | 14.649 | -51.05 | 0.9672 |
| 1.793 | 14.495 | -51.30 | 0.9680 |
| 1.824 | 14.676 | -53.85 | 0.9683 |
| 1.854 | 14.104 | -53.13 | 0.9700 |
| 1.886 | 14.118 | -52.64 | 0.9712 |
| 1.917 | 14.083 | -53.02 | 0.9713 |
| 1.949 | 13.992 | -53.73 | 0.9726 |
| 1.982 | 13.891 | -55.18 | 0.9730 |
| 2.016 | 13.863 | -54.45 | 0.9747 |
| 2.050 | 13.706 | -56.30 | 0.9755 |
| 2.084 | 13.688 | -56.53 | 0.9756 |

… (315 more rows in the original file)

## ME-2417-04\_SDU4\_Drive\_Train\_Data.xlsx

[Open the file](inputs/ME-2417-04_SDU4_Drive_Train_Data.xlsx) · Excel workbook, 9 KB

**Sheet: Drive train**

| ME-2417-04  SDU-4 drive train data |   |   |   |
|---|---|---|---|
| RS-35 steer drive unit. Rev 04, 2026-07-30. Prepared: A. Nguyen |   |   |   |
| Item | Value | Unit | Source / remark |
| Planetary reducer ratio | 20 |   | Catalog, two stage |
| Steer pinion teeth | 17 |   |   |
| Ring gear teeth | 102 |   | Fixed to drive unit |
| Overall ratio, motor to steer axis | 120 |   |   |
| Planetary efficiency | 0.9 |   | At full load |
| Pinion / ring gear mesh efficiency | 0.96 |   |   |
| Planetary peak output torque, T2B | 85 | N·m | Catalog limit, 1,000 starts per hour max |
| Planetary rated output torque, T2N | 45 | N·m | Catalog, continuous duty at 100 rpm output |
| Scrub torque at steer axis, laden, standing still | 330 | N·m | Test lab TL-26-0602, brushed concrete, drive wheel load 2,150 kg, new tire |
| Scrub torque at steer axis, unladen, standing still | 215 | N·m | TL-26-0602, drive wheel load 1,480 kg |
| Torsional stiffness at steer axis, motor shaft held | 650000 | N·m/rad | Calculated, ±10 %. Planetary, pinion shaft and tooth mesh |
| Backlash at steer axis | 0.12 | deg | Assembly check, P3-002 |
| Steer angle sensor | 14 bit absolute |   | On ring gear, so it reads true drive unit angle |

**Sheet: Inertia**

| Inertia build-up |   |   |
|---|---|---|
| Motor side, at motor shaft | Inertia, kg·m² | Remark |
| Steer motor rotor with encoder magnet | 0.0001 | Data sheet BSM-90-20 |
| Planetary reducer, at input | 0 | Catalog |
| Pinion and output stage, referred to motor shaft | 0 | CAD, divided by 20² |
| Total motor side | 0.0002 |   |
| Rotating drive unit, about steer axis | Inertia, kg·m² | Remark |
| Traction motor | 0.36 | 48 kg, CAD |
| Gear case and axle | 1.34 | 52 kg, CAD |
| Drive wheel and tire, 343 x 135 | 0.92 | 36 kg, CAD, includes offset from steer axis |
| Ring gear and slewing bearing inner race | 1.16 | 29 kg, CAD |
| Brake, brackets and cable guide | 0.7 | 12 kg, CAD |
| Total drive unit | 4.48 |   |

## PS-2417\_Parameter\_Sheet\_DRAFT.xlsx

[Open the file](inputs/PS-2417_Parameter_Sheet_DRAFT.xlsx) · Excel workbook, 10 KB

**Sheet: PS-2417**

| PS-2417  Steer controller parameter sheet |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Truck | RS-35 stand-up reach truck |   |   | Revision |   |   |   | DRAFT (release as Rev 1) |   |   |   |
| Controller | Norvane SDC-36, firmware 4.12 |   |   | Prepared / date |   |   |   |   |   |   |   |
| Steer motor | Tessaro BSM-90-20 |   |   | Checked / date |   |   |   |   |   |   |   |
| Drive unit | SDU-4 |   |   | Loaded on truck P3 / date |   |   |   |   |   |   |   |
| Yellow rows: set by Steering Controls. Grey rows: fixed by Platform (PL) or Functional Safety (FS), do not change. Register value = engineering value x scale, rounded to a whole number. |   |   |   |   |   |   |   |   |   |   |   |
| Param. | Description | Unit | Type | Scale | Min | Max | Factory default | Set by | Engineering value | Register value | Basis |
| 1  Motor model |   |   |   |   |   |   |   |   |   |   |   |
| P1.01 | Pole pairs |   | U16 | 1 | 1 | 20 | 3 | SC |   |   |   |
| P1.02 | Stator resistance, per phase, 20 °C | mΩ | U16 | 100 | 1 | 600 | 50 | SC |   |   |   |
| P1.03 | Stator inductance, per phase, rated current | µH | U16 | 10 | 5 | 6000 | 200 | SC |   |   |   |
| P1.04 | Magnet flux linkage, peak, per phase | mWb | U16 | 1000 | 1 | 60 | 10 | SC |   |   |   |
| P1.05 | Motor continuous current | A pk | U16 | 10 | 1 | 200 | 30 | SC |   |   |   |
| P1.06 | Winding thermal time constant | s | U16 | 1 | 5 | 600 | 60 | SC |   |   |   |
| P1.07 | Winding temperature trip | °C | U16 | 1 | 80 | 180 | 140 | PL | 140 | 140 | Platform standard SP-110 |
| 2  Current loop |   |   |   |   |   |   |   |   |   |   |   |
| P2.01 | PWM and current loop frequency | kHz | U16 | 1 | 8 | 16 | 16 | PL | 16 | 16 | Platform standard SP-110 |
| P2.02 | Current loop proportional gain Kpi | V/A | U16 | 10000 | 0.001 | 6 | 0.5 | SC |   |   |   |
| P2.03 | Current loop integral gain Kii | V/(A·s) | U16 | 10 | 0 | 6000 | 100 | SC |   |   |   |
| P2.04 | Current limit | A pk | U16 | 10 | 1 | 170 | 40 | SC |   |   |   |
| P2.05 | Decoupling and back-EMF feedforward | 0/1 | U16 | 1 | 0 | 1 | 1 | PL | 1 | 1 | Platform standard SP-110 |
| 3  Speed loop |   |   |   |   |   |   |   |   |   |   |   |
| P3.01 | Speed loop proportional gain Kpn | A/(rad/s) | U16 | 1000 | 0 | 60 | 0.2 | SC |   |   |   |
| P3.02 | Speed loop integral time Tn | ms | U16 | 10 | 1 | 6000 | 100 | SC |   |   |   |
| P3.03 | Speed feedback filter time constant | ms | U16 | 100 | 0.2 | 20 | 1 | SC |   |   |   |
| P3.04 | Filter 1 enable | 0/1 | U16 | 1 | 0 | 1 | 0 | SC |   |   |   |
| P3.05 | Filter 1 coefficient b0 |   | I32 | 2^28 | -4 | 3.99 | 1 | SC |   |   |   |
| P3.06 | Filter 1 coefficient b1 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC |   |   |   |
| P3.07 | Filter 1 coefficient b2 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC |   |   |   |
| P3.08 | Filter 1 coefficient a1 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC |   |   |   |
| P3.09 | Filter 1 coefficient a2 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC |   |   |   |
| P3.10 | Filter 2 enable | 0/1 | U16 | 1 | 0 | 1 | 0 | SC |   |   |   |
| P3.11 | Filter 2 coefficient b0 |   | I32 | 2^28 | -4 | 3.99 | 1 | SC |   |   |   |
| P3.12 | Filter 2 coefficient b1 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC |   |   |   |
| P3.13 | Filter 2 coefficient b2 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC |   |   |   |
| P3.14 | Filter 2 coefficient a1 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC |   |   |   |
| P3.15 | Filter 2 coefficient a2 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC |   |   |   |
| P3.16 | Speed command limit, motor shaft | rad/s | U16 | 10 | 10 | 600 | 150 | SC |   |   |   |
| P3.17 | Overspeed trip, motor shaft | rad/s | U16 | 10 | 10 | 650 | 600 | FS | 230 | 2300 | FS-2417-02 |
| 4  Steer angle loop |   |   |   |   |   |   |   |   |   |   |   |
| P4.01 | Overall gear ratio |   | U16 | 10 | 1 | 500 | 100 | SC |   |   |   |
| P4.02 | Angle loop gain Kv | 1/s | U16 | 100 | 0.1 | 200 | 5 | SC |   |   |   |
| P4.03 | Speed feedforward Kff | % | U16 | 10 | 0 | 120 | 0 | SC |   |   |   |
| P4.04 | Profile maximum rate, steer axis | °/s | U16 | 10 | 1 | 200 | 45 | SC |   |   |   |
| P4.05 | Profile acceleration, steer axis | °/s² | U16 | 1 | 10 | 5000 | 150 | SC |   |   |   |
| P4.06 | Soft limit, positive | ° | I16 | 10 | -180 | 180 | 90 | PL | 91 | 910 | Platform standard SP-110 |
| P4.07 | Soft limit, negative | ° | I16 | 10 | -180 | 180 | -90 | PL | -91 | -910 | Platform standard SP-110 |
| P4.08 | Following error trip | ° | U16 | 100 | 0.1 | 45 | 10 | FS | 6 | 600 | FS-2417-02 |
| P4.09 | Following error trip delay | ms | U16 | 1 | 10 | 1000 | 200 | FS | 150 | 150 | FS-2417-02 |
| 5  Communication |   |   |   |   |   |   |   |   |   |   |   |
| P5.01 | CAN node |   | U16 | 1 | 1 | 127 | 1 | PL | 22 | 22 | Platform standard SP-110 |
| P5.02 | CAN bit rate | kbit/s | U16 | 1 | 125 | 1000 | 250 | PL | 500 | 500 | Platform standard SP-110 |
| P5.03 | Command timeout | ms | U16 | 1 | 10 | 500 | 100 | FS | 60 | 60 | FS-2417-02 |

**Sheet: Revisions**

| Rev | Date | Change | By |
|---|---|---|---|
| DRAFT | 2026-08-17 | Form issued for RS-35. Platform and functional safety values entered. | E. Berry |

## SDC-36\_Parameter\_Manual\_Extract.pdf

[Open the file](inputs/SDC-36_Parameter_Manual_Extract.pdf) · PDF, 108 KB

```
--- page 1 of 3 ---
NORVANE DRIVES   |   SDC-36   |   Parameter manual
SDC36-PM-E   Issue 9   2026-02
1
SDC-36 steer drive controller
Parameter manual SDC36-PM-E, firmware 4.x. Extract: sections 4 to 8.
4 Ratings used for setup
Quantity
Value
Supply range
20 to 48 V dc
Continuous output current
60 A rms per phase
Peak output current
100 A rms per phase for 30 s
PWM and current loop frequency
16 kHz
Available phase voltage, peak
0.95 × Udc / √3 (space-vector modulation, dead time allowed for)
Current measurement
±200 A full scale, 12 bit
5 Control structure
The controller closes three nested loops: motor current at 16 kHz, motor speed at 2 kHz and steer angle at 500
Hz. Figure 5-1 shows the signal path with the parameters that act on each block. N is the overall gear ratio
P4.01.
Figure 5-1 Cascade structure
All motor currents in the controller are peak values of the phase current (amplitude-invariant transform). The
motor model is per phase, star equivalent. With this convention motor torque is 1.5 × pole pairs × flux linkage
× iq. The d-axis current command is zero.
6 Current loop
The d and q axes use the same PI controller in parallel form:
u = Kpi · e + Kii · ∫ e dt     (e in A peak, u in V peak per phase)
With decoupling and back-EMF feedforward on (P2.05 = 1), each axis sees only the resistance and inductance
of one phase.
Delay in the current loop
Value
Sampling, calculation and update, one PWM period
62.5 µs
PWM hold, half a period
31.25 µs
Current measurement filter, first-order time constant
15 µs
7 Speed loop
The speed controller is a PI controller in standard form. Speed error is in rad/s at the motor shaft and the output
is in A peak:
i = Kpn · ( e + (1/Tn) · ∫ e dt )
The integrator stops when the output is at the current limit and the error would drive it further in. Motor speed
is the encoder angle change over one 0.5 ms cycle, followed by a first-order filter with time constant P3.03.

--- page 2 of 3 ---
NORVANE DRIVES   |   SDC-36   |   Parameter manual
SDC36-PM-E   Issue 9   2026-02
2
Delay in the speed loop
Value
Speed from angle difference
0.25 ms
Calculation and transfer to the current loop
0.50 ms
Output hold
0.25 ms
Speed feedback filter
First order, P3.03
Current loop
Closed-loop response as set in section 6
7.1 Filters 1 and 2
Two second-order digital filters act in series on the speed controller output. Both run at 2 kHz. Each is entered
as five coefficients:
y(k) = b0·x(k) + b1·x(k−1) + b2·x(k−2) − a1·y(k−1) − a2·y(k−2)
Coefficients are signed 32-bit integers with 1.0 = 228. A filter that is not enabled passes its input unchanged,
and its coefficients are ignored. The controller checks stability when the filter is enabled and rejects a set with
a pole on or outside the unit circle.
7.2 Speed command limit
P3.16 limits the total speed command to the speed controller. Set it above the motor speed at the profile
maximum rate, with room for correction, and below the overspeed trip P3.17.
8 Steer angle loop
The angle controller is proportional. The speed command to the motor is
ω* = N · ( Kv · (θ* − θ) + Kff · dθ*/dt )
where θ* comes from the profile generator and θ from the steer angle sensor. The profile is trapezoidal in
speed. For moves too short to reach P4.04 it is triangular. P4.04 and P4.05 apply to every command.
Delay in the angle loop
Value
Steer angle sensor
1.0 ms
Calculation and transfer to the speed loop
2.0 ms
Output hold
1.0 ms
8.1 Parameter list
Register value = engineering value × scale, rounded to the nearest whole number. U16 is unsigned 16 bit, I16
signed 16 bit and I32 signed 32 bit.
No.
Description
Unit
Type
Scale
Min
Max
Default
P1.01
Pole pairs
U16
1
1
20
3
P1.02
Stator resistance, per phase, 20 °C
mΩ
U16
100
1
600
50
P1.03
Stator inductance, per phase, rated current
µH
U16
10
5
6000
200
P1.04
Magnet flux linkage, peak, per phase
mWb
U16
1000
1
60
10
P1.05
Motor continuous current
A pk
U16
10
1
200
30
P1.06
Winding thermal time constant
s
U16
1
5
600
60
P1.07
Winding temperature trip
°C
U16
1
80
180
140
P2.01
PWM and current loop frequency
kHz
U16
1
8
16
16
P2.02
Current loop proportional gain Kpi
V/A
U16
10000
0.001
6
0.5
P2.03
Current loop integral gain Kii
V/(A·s)
U16
10
0
6000
100
P2.04
Current limit
A pk
U16
10
1
170
40
P2.05
Decoupling and back-EMF feedforward
0/1
U16
1
0
1
1
P3.01
Speed loop proportional gain Kpn
A/(rad/s)
U16
1000
0
60
0.2
P3.02
Speed loop integral time Tn
ms
U16
10
1
6000
100
P3.03
Speed feedback filter time constant
ms
U16
100
0.2
20
1
P3.04
Filter 1 enable
0/1
U16
1
0
1
0
P3.05
Filter 1 coefficient b0
I32
228
-4
3.99
1

--- page 3 of 3 ---
NORVANE DRIVES   |   SDC-36   |   Parameter manual
SDC36-PM-E   Issue 9   2026-02
3
No.
Description
Unit
Type
Scale
Min
Max
Default
P3.06
Filter 1 coefficient b1
I32
228
-4
3.99
0
P3.07
Filter 1 coefficient b2
I32
228
-4
3.99
0
P3.08
Filter 1 coefficient a1
I32
228
-4
3.99
0
P3.09
Filter 1 coefficient a2
I32
228
-4
3.99
0
P3.10
Filter 2 enable
0/1
U16
1
0
1
0
P3.11
Filter 2 coefficient b0
I32
228
-4
3.99
1
P3.12
Filter 2 coefficient b1
I32
228
-4
3.99
0
P3.13
Filter 2 coefficient b2
I32
228
-4
3.99
0
P3.14
Filter 2 coefficient a1
I32
228
-4
3.99
0
P3.15
Filter 2 coefficient a2
I32
228
-4
3.99
0
P3.16
Speed command limit, motor shaft
rad/s
U16
10
10
600
150
P3.17
Overspeed trip, motor shaft
rad/s
U16
10
10
650
600
P4.01
Overall gear ratio
U16
10
1
500
100
P4.02
Angle loop gain Kv
1/s
U16
100
0.1
200
5
P4.03
Speed feedforward Kff
%
U16
10
0
120
0
P4.04
Profile maximum rate, steer axis
°/s
U16
10
1
200
45
P4.05
Profile acceleration, steer axis
°/s²
U16
1
10
5000
150
P4.06
Soft limit, positive
°
I16
10
-180
180
90
P4.07
Soft limit, negative
°
I16
10
-180
180
-90
P4.08
Following error trip
°
U16
100
0.1
45
10
P4.09
Following error trip delay
ms
U16
1
10
1000
200
P5.01
CAN node
U16
1
1
127
1
P5.02
CAN bit rate
kbit/s
U16
1
125
1000
250
P5.03
Command timeout
ms
U16
1
10
500
100
```
