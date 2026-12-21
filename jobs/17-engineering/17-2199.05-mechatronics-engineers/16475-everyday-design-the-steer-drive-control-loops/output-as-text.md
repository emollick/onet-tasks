# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 84-21760\_Control\_Loop\_Diagram.pdf

[Open the file](output/84-21760_Control_Loop_Diagram.pdf) · PDF, 71 KB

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
A
A
B
B
C
C
D
D
SDU-4 STEER DRIVE, RS-35: CONTROL LOOP DIAGRAM
STEER ANGLE LOOP, 500 Hz (2.0 ms)
Delays: sensor 1.0 ms, calculation 2.0 ms, output hold 1.0 ms
SPEED LOOP, 2 kHz (0.5 ms)
Delays: angle difference 0.25 ms, calculation 0.50 ms, output hold 0.25 ms
CURRENT LOOP, 16 kHz (62.5 µs), q axis
Delays: 62.5 µs update, 31.25 µs PWM hold
DRIVE UNIT SDU-4
Physical hardware, signals in continuous time
Steer command
θcmd, °
CAN, 500 kbit/s
node 22, timeout 60 ms
Profile generator
90.0 °/s max
240 °/s²
P4.04, P4.05
θ*, °
+
−
error, °
N · Kv · π/180
N = 120, Kv = 20.00 1/s
= 41.89 (rad/s)/°
P4.01, P4.02
rad/s
+
+
N · Kff · π/180 · dθ*/dt  
Kff = 100.0 %, P4.03
θ*, °
rad/s
rad/s
Speed cmd limit
±210.0 rad/s
P3.16
Measured steer angle θ, ° (14 bit: 0.022° per count)
ω*, rad/s
Motor speed command ω*, rad/s at motor shaft
+
−
rad/s
PI controller
Kpn = 1.640 A/(rad/s)
Tn = 50.0 ms
integrator stops at limit
P3.01, P3.02
A pk
Filter 1: notch
91 Hz, ζ 0.05 / 0.28
on; b0 to a2 in table
P3.04 to P3.09
A pk
Filter 2: notch
107 Hz, ζ 0.07 / 0.40
on; b0 to a2 in table
P3.10 to P3.15
A pk
Current limit
±103.0 A pk
P2.04
iq*, A pk
Current command iq*, A peak of phase current
Δθ / 0.5 ms
0.77 rad/s per count
rad/s
Low-pass, 0.50 ms
first order, P3.03
Measured motor speed ω, rad/s
motor angle
+
−
A pk
PI controller
Kpi = 0.2700 V/A
Kii = 84.4 V/(A·s)
P2.02, P2.03
V pk +
+
Inverter
SVPWM, 16 kHz
max 0.95·Udc/√3
= 15.4 V pk at 28 V
P2.01
Decoupling, back-EMF feedforward: on
R 25.0 mΩ, L 80.0 µH, ψ 6.500 mWb, p = 4
P2.05; P1.01 to P1.04
iq in A pk, ω in rad/s
d axis: same PI and gains, id* = 0
Current measurement
±200 A, 12 bit; filter 15 µs
iq, A pk
Motor BSM-90-20
KT 0.0390 N·m/A pk
Jm 1.98 kg·cm² (motor side)
51.2 A pk continuous
P1.05; τ 38 s, P1.06
Motor encoder
14 bit, on motor shaft
ωm
rad/s
Planetary
20 : 1
η 0.90
Pinion / ring
102 / 17
η 0.96
Drive unit
JL 4.48 kg·m²
mode 96.2 Hz (A)
102.6 Hz (B)
Scrub torque, up to 330 N·m
Steer angle sensor
14 bit absolute, on ring gear, 1.0 ms
θ, °
Overall ratio N = 20 × 102/17 = 120 (P4.01)
Param.
Released value, PS-2417 Rev 1
Unit
Value
Register
P1.01
Pole pairs p
4
4
P1.02
Stator resistance, per phase, 20 °C
mΩ
25.0
2500
P1.03
Stator inductance, per phase
µH
80.0
800
P1.04
Magnet flux linkage ψ, peak
mWb
6.500
6500
P1.05
Motor continuous current
A pk
51.2
512
P1.06
Winding thermal time constant
s
38
38
P2.02
Current loop gain Kpi
V/A
0.2700
2700
P2.03
Current loop integral gain Kii
V/(A·s)
84.4
844
P2.04
Current limit
A pk
103.0
1030
P3.01
Speed loop gain Kpn
A/(rad/s)
1.640
1640
P3.02
Speed loop integral time Tn
ms
50.0
500
P3.03
Speed feedback filter
ms
0.50
50
P3.04
Filter 1 enable
1
1
P3.05
Filter 1 coefficient b0
0.9398852587
252298528
P3.06
Filter 1 coefficient b1
−1.7783992626
−477385417
P3.07
Filter 1 coefficient b2
0.9137484133
245282472
P3.08
Filter 1 coefficient a1
−1.7783992626
−477385417
P3.09
Filter 1 coefficient a2
0.8536336720
229145544
P3.10
Filter 2 enable
1
1
P3.11
Filter 2 coefficient b0
0.9038358219
242621581
P3.12
Filter 2 coefficient b1
−1.6679853313
−447746403
P3.13
Filter 2 coefficient b2
0.8630388975
231670240
P3.14
Filter 2 coefficient a1
−1.6679853313
−447746403
P3.15
Filter 2 coefficient a2
0.7668747231
205856366
P3.16
Speed command limit
rad/s
210.0
2100
P4.01
Overall gear ratio N
120.0
1200
P4.02
Angle loop gain Kv
1/s
20.00
2000
P4.03
Speed feedforward Kff
%
100.0
1000
P4.04
Profile maximum rate
°/s
90.0
900
P4.05
Profile acceleration
°/s²
240
240
Param.
Fixed by Platform or Functional Safety
Value
P1.07
Winding temperature trip
140 °C
P3.17
Overspeed trip, motor shaft
230 rad/s
P4.06, P4.07
Steer angle soft limits
±91°
P4.08, P4.09
Following error trip; delay
6°; 150 ms
P5.03
Command timeout
60 ms
CALCULATED LOOP RESULTS (LC-2417)
Loop and condition
Crossover
Phase margin
Gain margin
CRS-2417 Rev C limit
Current, 80 µH, 20 °C
536 Hz
69.0°
12.8 dB
≥ 500 Hz (R1)
Current, 62 µH, 20 °C (lowest)
690 Hz
64.2°
10.7 dB
≥ 60° (R2)
Speed, A: drive wheel lifted
18.7 Hz
56.4°
13.8 dB
≥ 16 Hz; ≥ 50°; ≥ 10 dB (R3, R4)
Speed, B: laden, 1.0 m/s
18.7 Hz
61.2°
13.7 dB
≥ 16 Hz; ≥ 50°; ≥ 10 dB (R3, R4)
Steer angle, A
3.50 Hz
80.1°
14.6 dB
≥ 60° (R8)
Steer angle, B
3.35 Hz
78.7°
15.6 dB
≥ 60° (R8)
Speed loop gain from 50 Hz up: highest value −10.0 dB, with the mode at 0 and ±6 % (limit −6 dB, R5).
NOTES
1. Currents are peak phase current. Motor values are per phase, star equivalent.
2. Steer angle signals are in degrees at the steer axis. Speeds in the speed loop are
    in rad/s at the motor shaft.
3. Filters: y(k) = b0·x(k) + b1·x(k−1) + b2·x(k−2) − a1·y(k−1) − a2·y(k−2).
    Register = value × 2^28. Load coefficients before setting the enable to 1.
4. ζ pairs are numerator / denominator damping of each notch.
5. P3.04 to P3.15 are calculated for 2 kHz. They are not valid at another rate.
6. One parameter set for all trucks. No gain scheduling.
7. P2.04 is bounded by planetary peak torque, 85 N·m. Do not increase.
8. PS-2417 Rev 1 governs if a value here differs.
CORDRAY LIFT TRUCK CORPORATION, CLEVELAND, OHIO
TITLE
Control loop diagram, steer drive unit SDU-4, RS-35
DRAWING NO.
84-21760
REV
1
SHEET
1 OF 1
SIZE
11 × 17
SCALE
NONE
DRAWN / DATE
CHECKED / DATE
APPROVED / DATE
REQUIREMENT
CRS-2417 Rev C
RELATED DOCUMENTS
PS-2417 Rev 1, LC-2417 Rev 1
```

## LC-2417\_Loop\_Calculation.pdf

[Open the file](output/LC-2417_Loop_Calculation.pdf) · PDF, 1.6 MB

```
--- page 1 of 13 ---
Cordray Lift Truck Corporation   |   LC-2417 Rev 1   |   SDU-4 steer drive loop calculation
Page 1
LC-2417   SDU-4 steer drive: current, speed and angle loop calculation
Product
RS-35 stand-up reach truck, SDC-36 controller
Revision / date
1 / 2026-08-24
Requirement
CRS-2417 Rev C
Prepared
Releases
PS-2417 Rev 1; drawing 84-21760
Checked
1  Result
One parameter set meets R1 to R14 of CRS-2417 Rev C by calculation. The speed loop results use the measured
records TL-26-0713-A and -B, not the calculated stiffness. All results below are for the rounded register values in
PS-2417 Rev 1.
ID
Requirement
Result, condition A
Result, condition B
Met
Section
R1
Current loop crossover ≥ 500 Hz
536 Hz at 80 µH, 20 °C
Yes
3
R2
Current loop phase margin ≥ 60°
64.2° lowest, at 62 µH, 20 °C
Yes
3
R3
Speed loop crossover ≥ 16 Hz
18.7 Hz
18.7 Hz
Yes
5.4
R4
Phase margin ≥ 50°, gain margin ≥ 10
dB
56.4°, 13.8 dB
61.2°, 13.7 dB
Yes
5.4
R5
Open-loop gain ≤ −6 dB from 50 Hz up,
mode at 0 and ±6 %
−10.9 dB; worst shift −10.1
dB
−10.9 dB; worst shift −10.0
dB
Yes
5.4
R6
180° move to ±1.0° in ≤ 2.5 s, rate ≤
90°/s
2.28 s, commanded rate 90°/s
Yes
6.4
R7
5° step to ±0.25° in ≤ 0.30 s, overshoot ≤
0.25°
0.235 s, 0.06°
0.234 s, 0.09°
Yes
6.4
R8
Angle loop phase margin ≥ 60°
80.1°
78.7°
Yes
6.3
R9
Steady following error ≤ 1.5° at 90°/s
0.09°
0.09°
Yes
6.4
R10
150 N·m load: ≤ 0.5°, back to ±0.1° in ≤
0.30 s
0.22°, 0.115 s
0.21°, 0.118 s
Yes
6.4
R11
Limit torque ≥ 1.10 × R6 peak torque
4.02 / 3.46 N·m = 1.16
Yes
7.2
R12
Peak ratings at the current limit
Motor 72.8 of 109 A rms; controller 72.8 of 100 A rms;
gearbox 80.3 of 85 N·m
Yes
7.2
R13
RMS torque ≤ 2.2 N·m over the duty
1.68 N·m, no holding current. See note 1
Yes, see
note 1
7.3
R14
Motor voltage at 28 V, 120 °C
9.6 V needed, 15.4 V available (peak, per phase)
Yes
7.4
Points that need a decision or a check on the truck
1. Holding current at rest (R13). CRS-2417 Section 3 assumes no current between moves. The SDC-36
manual extract shows no function that removes it. In the simulation the integrator keeps acting on a residual
angle error of about 0.04° while scrub friction holds the wheel. Current then stays between about ±82 A pk, and
RMS torque over the duty becomes about 2.7 to 2.8 N·m, above 2.2 N·m. R13 is therefore met only if the current
is removed at standstill. See Section 7.3.
2. Planetary reducer, continuous rating. R12 covers peak torque only. Reducer torque during the laden 180°
move is 57 to 64 N·m, against a continuous rating of 45 N·m, for 28 % of the duty. Reducer life for this duty
needs the supplier’s confirmation. See Section 7.2.
3. Stiffness in condition B. The laden record gives 724,000 N·m/rad, 11 % above the calculated value and just
outside its ±10 % band. The design uses the measured value. ME-2417-04 should be updated.

--- page 2 of 13 ---
Cordray Lift Truck Corporation   |   LC-2417 Rev 1   |   SDU-4 steer drive loop calculation
Page 2
2  Data and unit conversions
The SDC-36 works with peak phase current and a per-phase, star-equivalent motor model. The motor data sheet
gives RMS current and line-to-line winding values. All currents in this document are A peak unless marked.
Quantity
Source value
Conversion
Value used
Pole pairs p
8 poles
8 / 2
4
Resistance R, 20 °C
50 mΩ line to line
50 / 2
25.0 mΩ per phase
Resistance, 120 °C
0.00393 per °C
25.0 × (1 + 0.00393 × 100)
34.8 mΩ per phase
Inductance L, rated current
0.160 mH line to line
160 / 2
80 µH per phase
Inductance, peak current
0.124 mH line to line
124 / 2
62 µH per phase
Flux linkage ψ from kE
3.33 V rms line to line per 1000
rpm
3.33 × √2 / √3 / (104.72 × 4)
6.49 mWb peak
Flux linkage ψ from kT
0.0552 N·m/A rms
0.0552 / √2 / (1.5 × 4)
6.51 mWb peak
Flux linkage released
Both agree within rounding
6.50 mWb
Torque constant KT
1.5 × p × ψ = 1.5 × 4 × 0.00650
0.0390 N·m/A pk
Continuous current
36.2 A rms
36.2 × √2
51.2 A pk
Overall ratio N
20; 102 / 17 teeth
20 × 6
120
Motor-side inertia Jm
1.45 + 0.38 + 0.15 (× 10−4)
Sum
1.98 × 10−4 kg·m²
Drive unit inertia JL
0.36 + 1.34 + 0.92 + 1.16 + 0.70
Sum
4.48 kg·m² at steer axis
Gear efficiency η
0.90; 0.96
0.90 × 0.96
0.864
3  Current loop (R1, R2)
With decoupling and back-EMF feedforward on (P2.05 = 1), the open loop of each axis is:
Li(s) = (Kpi + Kii/s) · e−s·93.75 µs / [(R + s·L) · (1 + s·15 µs)]
93.75 µs is one PWM period plus the half-period hold. Above the winding corner frequency the crossover is close to
Kpi / (2π·L). Crossover rises by 80/62 when the inductance saturates, so the upper bound on Kpi comes from R2 at
62 µH and the lower bound from R1 at 80 µH.
Kpi = 2π × 537 Hz × 80 µH = 0.270 V/A  (7 % above the R1 limit)
Kii = Kpi × R/L = 0.270 × 0.0250 / 80 µH = 84.4 V/(A·s)  (controller zero on the 20 °C winding pole)
Winding
L, µH
R, mΩ
Crossover, Hz
Phase margin
Gain margin
20 °C, rated current
80
25.0
536
69.0°
12.8 dB
120 °C, rated current
80
34.8
534
71.2°
12.9 dB
20 °C, peak current
62
25.0
690
64.2°
10.7 dB
120 °C, peak current
62
34.8
688
66.4°
10.7 dB
Data sheet tolerance: R −5 %, L −4 %
59.5
23.8
719
62.9°
10.3 dB
Check of the lowest case in the specified range (690 Hz): PI −4.1°, winding −84.7°, delay −23.3°, measurement filter
−3.7°. The sum is −115.8°, which leaves 64.2°.

--- page 3 of 13 ---
Cordray Lift Truck Corporation   |   LC-2417 Rev 1   |   SDU-4 steer drive loop calculation
Page 3
Figure 1. Open current loop for the released gains.
4  Drive train from the frequency response records
Both records give motor speed per ampere peak at the motor shaft, measured outside the controller, so all controller
delays are added in Section 5. A two-inertia model was fitted to gain and phase together, with each point weighted
by its coherence. It is used for three purposes only: to move the mode for R5, to extend the curves above 400 Hz,
and for the time simulations.
ωm/iq = KT / [ Jm·s + bm + Z(s)/N² ]
Z(s) = Zs·ZL / (Zs + ZL),   Zs = k/s + d,   ZL = JL·s + bL
Fitted quantity
Condition A
Condition B
ME-2417-04
Motor-side inertia Jm, kg·m²
1.980 × 10−4
1.979 × 10−4
1.98 × 10−4
Drive unit inertia JL, kg·m²
4.48
4.48
4.48
Stiffness k at steer axis, N·m/rad
636,000
724,000
650,000 ±10 %
Damping d, N·m·s/rad
95
150
Viscous drag, motor side bm, N·m·s/rad
1.6 × 10−4
2.2 × 10−4
Viscous drag, steer axis bL, N·m·s/rad
2.9
61.8
Anti-resonance, undamped
60.0 Hz
64.0 Hz
60.6 Hz
Torsional mode, undamped
96.2 Hz
102.6 Hz
97.2 Hz
Highest measured point
6.8 dB at 96.8 Hz
2.4 dB at 103.5 Hz
Damping ratio of the mode
0.045
0.067
Fit error, RMS
0.06 dB, 0.4°
0.07 dB, 0.5°
The fitted inertias agree with the inertia build-up within 0.1 %, which also confirms the peak-current scaling. The
mode is 6.4 Hz higher in condition B. With the ±6 % shift of R5 the filters must cover 90.4 to 102.0 Hz (A) and 96.5 to
108.8 Hz (B).

--- page 4 of 13 ---
Cordray Lift Truck Corporation   |   LC-2417 Rev 1   |   SDU-4 steer drive loop calculation
Page 4
Figure 2. Measured records, fitted model and the curve from the calculated stiffness.
5  Speed loop (R3, R4, R5)
5.1  Open loop
Ln(s) = Kpn·(1 + 1/(s·Tn)) · F1 · F2 · Gi(s) · P(s) · e−s·1.0 ms / (1 + s·P3.03)
P(s) is the measured record. 1.0 ms is the sum of the angle difference (0.25), calculation (0.50) and output hold
(0.25). Gi(s) is the closed current loop of Section 3. F1 and F2 are evaluated as 2 kHz digital filters, with z = esT and
T = 0.5 ms.
5.2  Filters 1 and 2
One narrow notch cannot cover both conditions. Two notches are placed near the ends of the combined 90.4 to
108.8 Hz range. Together they give 19.8 to 22.8 dB of attenuation in that range. Each is prewarped, so that the
digital notch sits at the stated frequency.
F(s) = (s² + 2·ζn·ω0·s + ω0²) / (s² + 2·ζd·ω0·s + ω0²),   K = tan(π·f0/2000),   D = 1 + 2·ζd·K + K²
b0 = (1 + 2·ζn·K + K²)/D,   b1 = a1 = 2·(K² − 1)/D,   b2 = (1 − 2·ζn·K + K²)/D,   a2 = (1 − 2·ζd·K + K²)/D
Filter 1
Register
Filter 2
Register
f0; ζn; ζd
91 Hz; 0.05; 0.28
107 Hz; 0.07; 0.40
K; D
0.143924; 1.101312
0.169676; 1.164531
b0
0.9398852587
252298528
0.9038358219
242621581
b1
−1.7783992626
−477385417
−1.6679853313
−447746403
b2
0.9137484133
245282472
0.8630388975
231670240
a1
−1.7783992626
−477385417
−1.6679853313
−447746403
a2
0.8536336720
229145544
0.7668747231
205856366

--- page 5 of 13 ---
Cordray Lift Truck Corporation   |   LC-2417 Rev 1   |   SDU-4 steer drive loop calculation
Page 5
Signs follow the manual: y(k) = b0·x(k) + b1·x(k−1) + b2·x(k−2) − a1·y(k−1) − a2·y(k−2), so a1 is entered negative.
The poles have radius 0.924 and 0.876, inside the unit circle. Gain at zero frequency is 1.000 for both.
Figure 3. Filters 1 and 2, with the ranges of the mode shaded.
5.3  Gain, integral time and feedback filter
Kpn = 1.640 A/(rad/s). This puts the crossover at 18.7 Hz. The 2.7 Hz above R3 covers the ±5 % torque constant
tolerance and the mode shift. Tn = 50 ms. The PI corner is at 3.2 Hz, about one sixth of the crossover. This costs
9.7° and gives the integral action needed for R10. P3.03 = 0.50 ms. One encoder count in 0.5 ms is 0.77 rad/s, so
some smoothing is needed; with quantized sensors the simulated current ripple at standstill, without friction, is 0.8 A
rms. The filter costs 3.4°.
Contribution at crossover
A, 18.68 Hz: gain
phase
B, 18.74 Hz: gain
phase
Measured drive train
−4.26 dB
−89.7°
−4.26 dB
−84.9°
PI controller
+4.42 dB
−9.7°
+4.42 dB
−9.6°
Delay, 1.0 ms
0.00 dB
−6.7°
0.00 dB
−6.7°
Speed feedback filter, 0.50 ms
−0.01 dB
−3.4°
−0.02 dB
−3.4°
Current loop
0.00 dB
−1.9°
0.00 dB
−1.9°
Filter 1
−0.06 dB
−5.6°
−0.06 dB
−5.6°
Filter 2
−0.08 dB
−6.7°
−0.09 dB
−6.7°
Sum
0.00 dB
−123.6°
0.00 dB
−118.8°
Phase margin
56.4°
61.2°
5.4  Results in both test conditions
For R5 the mode is moved by multiplying the measured record by the ratio of two fitted models. In the moved model
k is scaled by the square of the frequency ratio and d by the ratio, so that damping ratio and inertias stay the same.

--- page 6 of 13 ---
Cordray Lift Truck Corporation   |   LC-2417 Rev 1   |   SDU-4 steer drive loop calculation
Page 6
Case
Crossover
Phase margin
Gain margin
Highest gain from 50
Hz up
A, mode as measured
18.7 Hz
56.4°
13.8 dB
−10.9 dB at 97 Hz
A, mode −6 %
18.6 Hz
56.5°
14.0 dB
−10.1 dB at 85 Hz
A, mode +6 %
18.8 Hz
56.3°
13.7 dB
−10.9 dB at 102 Hz
B, mode as measured
18.7 Hz
61.2°
13.7 dB
−10.9 dB at 147 Hz
B, mode −6 %
18.6 Hz
61.4°
13.9 dB
−11.6 dB at 147 Hz
B, mode +6 %
18.8 Hz
61.0°
13.4 dB
−10.0 dB at 131 Hz
Worst of A and B with KT ±5 % and mode ±6
% together
17.8 Hz
55.6°
13.0 dB
−9.5 dB
Limit
≥ 16 Hz
≥ 50°
≥ 10 dB
≤ −6 dB
The gain margin applies at 206 Hz (A) and 208 Hz (B), the only −180° crossing inside the measured range. A
second crossing near 845 Hz, from the fitted model, has more than 35 dB of margin. The highest gain above 400 Hz
is −22 dB. In condition A the −6 dB limit is reached when the mode is 9 % low; the ±10 % shift of CRS-2417 Rev B
would not be met.
Figure 4. Open speed loop, condition A, drive wheel lifted.

--- page 7 of 13 ---
Cordray Lift Truck Corporation   |   LC-2417 Rev 1   |   SDU-4 steer drive loop calculation
Page 7
Figure 5. Open speed loop, condition B, laden and rolling at 1.0 m/s.
Independent check. The loop was also calculated as an exact sampled system (2 kHz sampling, sample hold and
the difference quotient in place of the summed delays). It gives 57.9° and 15.0 dB in condition A, 62.3° and 14.9 dB
in condition B. The delay model above is the more conservative of the two. In the time simulation the loop becomes
unstable when Kpn is raised by between 15 and 16 dB, which agrees.
6  Steer angle loop and motion profile (R6 to R10)
6.1  Profile
The maximum rate is the 90°/s allowed by R6. Acceleration is a compromise: R6 and R7 set the minimum, and
motor and gearbox torque (Section 7) set the maximum. 240°/s² meets the times with margin and lets R11 and R12
both hold over the ±5 % torque constant tolerance.
180° move:  180/90 + 90/240 = 2.375 s total; within 1.0° after 2.375 − √(2 × 1.0/240) = 2.284 s
5° move (triangular, peak √(5 × 240) = 34.6°/s):  2 × √(5/240) = 0.289 s total; within 0.25° after 0.289 − √(2 ×
0.25/240) = 0.243 s

--- page 8 of 13 ---
Cordray Lift Truck Corporation   |   LC-2417 Rev 1   |   SDU-4 steer drive loop calculation
Page 8
6.2  Gain, feedforward and speed limit
Kv = 20 s−1, Kff = 100 %. Without feedforward the following error would be 90/Kv, and R9 would need Kv ≥ 60 s−1,
which is too fast for this speed loop. With Kff = 100 % the rate-dependent term (1 − Kff)·90/Kv is zero. Kv then only
has to give R8 and R10. For R10 a proportional-only estimate is T/(J·ωc·Kv) = 150/(7.33 × 117 × 20) = 0.0087 rad =
0.50°; the speed integrator reduces this to about 0.2° in the simulation.
P3.16 = 210 rad/s. Motor speed at 90°/s is 1.571 × 120 = 188.5 rad/s. The remaining 21.5 rad/s is room for
correction. The limit is 20 rad/s below the overspeed trip of 230 rad/s. Highest simulated motor speed is 194 rad/s.
6.3  Stability (R8)
Lθ(s) = Kv/s · [ωm/ω*] · (d·s + k)/(JL·s² + (d + bL)·s + k) · e−s·4.0 ms
4.0 ms is the sensor (1.0), calculation (2.0) and output hold (1.0). Ratio N cancels. The crossover is 3.50 Hz (A) and
3.35 Hz (B), with phase margins of 80.1° and 78.7° and gain margins of 14.6 and 15.6 dB.
Figure 6. Open steer angle loop. The legend gives crossover, phase margin and gain margin.
6.4  Time responses (R6, R7, R9, R10)
The responses are simulated with the released register values, as described in Appendix A. Time zero is the arrival
of the command in the SDC-36. CAN transmission time is not included.

--- page 9 of 13 ---
Cordray Lift Truck Corporation   |   LC-2417 Rev 1   |   SDU-4 steer drive loop calculation
Page 9
Figure 7. R7: 5° step. Enlarged end of move and motor current at right.
R7. The angle stays within ±0.25° from 0.235 s (A) and 0.234 s (B), 65 ms inside the limit. Overshoot is 0.06° and
0.09°. With KT ±5 % or the mode ±6 % the time does not change by more than 1 ms and overshoot stays below
0.10°.
Figure 8. R10: 150 N·m load step at the steer axis. Solid: no gear losses. Dotted: gear efficiency 0.864 applied.

--- page 10 of 13 ---
Cordray Lift Truck Corporation   |   LC-2417 Rev 1   |   SDU-4 steer drive loop calculation
Page 10
R10. Peak deflection is 0.22° (A) and 0.21° (B). The angle is back within ±0.1° after 0.115 s and 0.118 s. With gear
losses the return takes 0.142 s and 0.146 s, still inside 0.30 s. The steady current of 32.1 A equals 150/(120 ×
0.0390).
Figure 9. R6: 180° move, laden and standing still, 330 N·m scrub torque.
R6. The angle is within ±1.0° from 2.28 s and overshoot is 0.04°. The soft limits at ±91° are not reached. As the
wheel breaks away, the current is at the 103 A limit for 9 ms. The largest following error is 0.61° at that point, against
the 6° trip. The time does not change with KT 5 % low.
R9. Steady following error at 90°/s is 0.09° in both conditions. The drive unit leads the profile by the 1.0 ms sensor
delay: 90°/s × 1.0 ms = 0.09°.
7  Torque, current and voltage (R11 to R14)
7.1  Motor torque for the R6 move
α = 240°/s² = 4.189 rad/s². The friction opposes motion in every phase. Motor-side inertia is ahead of the gear
losses.

--- page 11 of 13 ---
Cordray Lift Truck Corporation   |   LC-2417 Rev 1   |   SDU-4 steer drive loop calculation
Page 11
Accelerating:  T = (330 + 4.48·α)/(120 × 0.864) + 1.98 × 10−4 × 120·α = 3.3639 + 0.0995 = 3.463 N·m  (88.8 A
pk)
Constant rate:  T = 330/103.68 = 3.183 N·m  (81.6 A pk)
Decelerating:  T = (330 − 4.48·α)/103.68 − 0.0995 = 2.902 N·m
7.2  Current limit (R11, R12)
Lower bound, R11:  1.10 × 3.463 / 0.0390 = 97.7 A pk
Upper bound, gearbox 85 N·m at the planetary output, no friction credit:  85 / 20 / 0.0390 = 109.0 A pk
Other bounds:  controller 100 A rms = 141 A pk; motor 109 A rms = 154 A pk, 6.0 N·m
At P2.04 = 103.0 A pk
KT −5 %
KT nominal
KT +5 %
Limit
Motor torque, N·m
3.82
4.02
4.22
6.0
Ratio to R6 peak torque
1.10
1.16
1.22
≥ 1.10
Planetary output torque, N·m
76.3
80.3
84.4
≤ 85
Motor and controller current, A rms
72.8
72.8
72.8
≤ 109; ≤ 100
The gearbox controls the upper bound. The limit must not be raised above 103 A to gain steering torque, because a
motor with high torque constant would then exceed 85 N·m. The data sheet gives no temperature coefficient for the
torque constant, so magnet heating is not included.
The R6 peak is the profile torque above. The breakaway transient in Figure 9 would briefly ask for about 110 A if it
were not limited; the limit holds it for 9 ms with no effect on R6.
Outside CRS-2417. At constant rate the planetary output torque is 330/(6 × 0.96) = 57.3 N·m, or 63.7 N·m with no
friction credit, at 90 rpm. Its continuous rating is 45 N·m at 100 rpm. The load is present for 2.375 s in every 8.57 s.
The 420 starts per hour are inside the catalog limit of 1,000.
7.3  Motor heating (R13)
Seven moves per minute give a cycle of 8.571 s: 0.375 s accelerating, 1.625 s at constant rate, 0.375 s decelerating
and 6.196 s at rest.
Trms = √[(0.375 × 3.463² + 1.625 × 3.183² + 0.375 × 2.902²)/8.571] = 1.68 N·m, 76 % of the 2.2 N·m stall torque
Figure 10. Simulated motor current after the 180° move, with the drive left enabled. Scrub modeled as constant (Coulomb)
friction.
Holding current. The result above uses the Section 3 duty, with no current at rest. Figure 10 shows what the control
structure in the manual extract does if the drive stays enabled. Scrub friction holds the wheel a few hundredths of a
degree from the target, the speed integrator keeps moving, and current remains until the wheel breaks away again
at about 82 A. RMS torque over the 8.57 s cycle is then 2.7 N·m, or 2.8 N·m with quantized sensors. No choice of
Kpn, Tn or Kv removes this effect. It needs a standstill function: a dead band on the angle error, integrator reset, or
disabling the drive between moves. The motor thermal model (P1.05, P1.06) and the 140 °C trip protect the motor,

--- page 12 of 13 ---
Cordray Lift Truck Corporation   |   LC-2417 Rev 1   |   SDU-4 steer drive loop calculation
Page 12
but a trip would stop steering.
Check on truck P3: record iq for at least 10 s after a laden 180° move, before any repeated-duty test.
7.4  Motor voltage (R14)
The peak point is the end of acceleration: 88.8 A pk, 188.5 rad/s, electrical frequency ωe = 754 rad/s, with R at 120
°C and L at 80 µH.
q axis:  ωe·ψ + R·i = 4.90 + 3.09 = 7.99 V;   d axis:  ωe·L·i = 5.36 V
Needed: √(7.99² + 5.36²) = 9.6 V peak per phase;   available: 0.95 × 28/√3 = 15.4 V
At the full current limit of 103 A and the same speed the motor needs 10.5 V, so the limit can be reached at 28 V.
8  Released values
These are the 30 rows set by Steering and Motion Controls in PS-2417 Rev 1. Register value = engineering value ×
scale, rounded. All are inside the minimum and maximum of the manual.
No.
Parameter
Value
Register
No.
Parameter
Value
Register
P1.01
Pole pairs
4
4
P3.07
Filter 1 b2
0.9137484133
245282472
P1.02
Resistance per phase,
mΩ
25.0
2500
P3.08
Filter 1 a1
−1.7783992626
−477385417
P1.03
Inductance per phase,
µH
80.0
800
P3.09
Filter 1 a2
0.8536336720
229145544
P1.04
Flux linkage, mWb
6.500
6500
P3.10
Filter 2 enable
1
1
P1.05
Continuous current, A pk
51.2
512
P3.11
Filter 2 b0
0.9038358219
242621581
P1.06
Winding time constant, s
38
38
P3.12
Filter 2 b1
−1.6679853313
−447746403
P2.02
Kpi, V/A
0.2700
2700
P3.13
Filter 2 b2
0.8630388975
231670240
P2.03
Kii, V/(A·s)
84.4
844
P3.14
Filter 2 a1
−1.6679853313
−447746403
P2.04
Current limit, A pk
103.0
1030
P3.15
Filter 2 a2
0.7668747231
205856366
P3.01
Kpn, A/(rad/s)
1.640
1640
P3.16
Speed command limit,
rad/s
210.0
2100
P3.02
Tn, ms
50.0
500
P4.01
Gear ratio
120.0
1200
P3.03
Feedback filter, ms
0.50
50
P4.02
Kv, 1/s
20.00
2000
P3.04
Filter 1 enable
1
1
P4.03
Kff, %
100.0
1000
P3.05
Filter 1 b0
0.9398852587
252298528
P4.04
Maximum rate, °/s
90.0
900
P3.06
Filter 1 b1
−1.7783992626
−477385417
P4.05
Acceleration, °/s²
240
240
Appendix A  Time simulation
•  Drive train. Jm·dωm/dt = KT·iq − bm·ωm − Ts/N and JL·dωL/dt = Ts − bL·ωL − Tload, with Ts = k·(θm/N − θ) +
d·(ωm/N − ωL). Values are the fitted ones of Section 4. Step 7.8 µs.
•  R6 only. Condition A stiffness, bL = 0, 330 N·m constant friction that also holds the wheel at rest, and gear
efficiency 0.864 between Ts/N and the motor. With condition B stiffness the time is the same within 1 ms.
•  Current loop, 16 kHz. PI on the filtered current (15 µs), output applied one period later and held; winding 25
mΩ and 80 µH. Back-EMF taken as fully decoupled.
•  Speed loop, 2 kHz. Speed = angle change / 0.5 ms, first-order filter 0.50 ms, PI, filter 1, filter 2, ±103 A limit,
output one cycle later. The integrator stops at the limit as in the manual, Section 7.
•  Angle loop, 500 Hz. Profile, sensor value 1.0 ms old, Kv and Kff as in the manual, Section 8, ±210 rad/s limit,
output one 2.0 ms cycle later.

--- page 13 of 13 ---
Cordray Lift Truck Corporation   |   LC-2417 Rev 1   |   SDU-4 steer drive loop calculation
Page 13
•  Not included. Backlash (0.12° at the steer axis, excluded by CRS-2417 Section 5), CAN delay, and sensor
quantization except where stated.
Appendix B  Speed loop check points
Measured values are single points from the records. “Controller” is everything in Ln except the measured drive train,
and is the same for both conditions. Phase is given between −180° and +180°.
Frequency,
Hz
Controller
A measured
A open loop
B measured
B open loop
1.982
9.83 dB, −60.6°
15.70 dB, −87.7°
25.53 dB, −148.3°
13.89 dB, −55.2°
23.72 dB, −115.8°
4.964
5.78 dB, −39.0°
7.71 dB, −88.8°
13.50 dB, −127.8°
7.40 dB, −74.5°
13.18 dB, −113.6°
10.005
4.67 dB, −30.5°
1.57 dB, −88.9°
6.25 dB, −119.4°
1.52 dB, −81.8°
6.20 dB, −112.3°
18.553
4.26 dB, −33.8°
−4.16 dB, −89.7°
0.11 dB, −123.5°
−4.15 dB, −84.8°
0.12 dB, −118.6°
49.665
2.65 dB, −74.8°
−19.43 dB, −84.7°
−16.78 dB, −159.5°
−17.70 dB, −80.8°
−15.05 dB, −155.6°
96.822
−17.65 dB, −65.8°
6.76 dB, −10.8°
−10.88 dB, −76.6°
−0.51 dB, 31.9°
−18.15 dB, −33.9°
103.506
−17.30 dB, −44.4°
1.97 dB, −60.8°
−15.32 dB, −105.2°
2.45 dB, −13.0°
−14.85 dB, −57.4°
139.776
−2.51 dB, −22.9°
−9.23 dB, −85.2°
−11.75 dB, −108.2°
−8.52 dB, −80.4°
−11.03 dB, −103.4°
205.181
1.17 dB, −91.5°
−14.96 dB, −87.6°
−13.79 dB, −179.1°
−14.74 dB, −86.0°
−13.57 dB, −177.5°
400.000
−0.65 dB, 138.9°
−21.78 dB, −89.5°
−22.42 dB, 49.4°
−21.70 dB, −88.7°
−22.35 dB, 50.2°
```

## PS-2417\_Parameter\_Sheet\_Rev1.xlsx

[Open the file](output/PS-2417_Parameter_Sheet_Rev1.xlsx) · Excel workbook, 11 KB

**Sheet: PS-2417**

| PS-2417  Steer controller parameter sheet |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Truck | RS-35 stand-up reach truck |   |   | Revision |   |   |   | Rev 1 |   |   |   |
| Controller | Norvane SDC-36, firmware 4.12 |   |   | Prepared / date |   |   |   |   |   |   |   |
| Steer motor | Tessaro BSM-90-20 |   |   | Checked / date |   |   |   |   |   |   |   |
| Drive unit | SDU-4 |   |   | Loaded on truck P3 / date |   |   |   |   |   |   |   |
| Yellow rows: set by Steering Controls. Grey rows: fixed by Platform (PL) or Functional Safety (FS), do not change. Register value = engineering value x scale, rounded to a whole number. |   |   |   |   |   |   |   |   |   |   |   |
| Param. | Description | Unit | Type | Scale | Min | Max | Factory default | Set by | Engineering value | Register value | Basis |
| 1  Motor model |   |   |   |   |   |   |   |   |   |   |   |
| P1.01 | Pole pairs |   | U16 | 1 | 1 | 20 | 3 | SC | 4 | 4 | 8 poles / 2 (BSM-90-20). LC-2417 §2 |
| P1.02 | Stator resistance, per phase, 20 °C | mΩ | U16 | 100 | 1 | 600 | 50 | SC | 25 | 2500 | R line to line 50 mΩ / 2, 20 °C. LC-2417 §2 |
| P1.03 | Stator inductance, per phase, rated current | µH | U16 | 10 | 5 | 6000 | 200 | SC | 80 | 800 | L line to line 0.160 mH / 2, at rated current. LC-2417 §2 |
| P1.04 | Magnet flux linkage, peak, per phase | mWb | U16 | 1000 | 1 | 60 | 10 | SC | 6.5 | 6500 | From kE 3.33 V/1000 rpm and kT 0.0552 N·m/A rms; both give 6.50. LC-2417 §2 |
| P1.05 | Motor continuous current | A pk | U16 | 10 | 1 | 200 | 30 | SC | 51.2 | 512 | Rated current 36.2 A rms x √2. LC-2417 §2 |
| P1.06 | Winding thermal time constant | s | U16 | 1 | 5 | 600 | 60 | SC | 38 | 38 | Data sheet winding time constant (not the 21 min housing value) |
| P1.07 | Winding temperature trip | °C | U16 | 1 | 80 | 180 | 140 | PL | 140 | 140 | Platform standard SP-110 |
| 2  Current loop |   |   |   |   |   |   |   |   |   |   |   |
| P2.01 | PWM and current loop frequency | kHz | U16 | 1 | 8 | 16 | 16 | PL | 16 | 16 | Platform standard SP-110 |
| P2.02 | Current loop proportional gain Kpi | V/A | U16 | 10000 | 0.001 | 6 | 0.5 | SC | 0.27 | 2700 | 536 Hz crossover at 80 µH, 20 °C (R1, R2). LC-2417 §3 |
| P2.03 | Current loop integral gain Kii | V/(A·s) | U16 | 10 | 0 | 6000 | 100 | SC | 84.4 | 844 | Kpi x R/L, 20 °C: cancels the winding pole. LC-2417 §3 |
| P2.04 | Current limit | A pk | U16 | 10 | 1 | 170 | 40 | SC | 103 | 1030 | Window 97.7 to 109 A pk: R6 torque + 10 % to gearbox 85 N·m (R11, R12). LC-2417 §7 |
| P2.05 | Decoupling and back-EMF feedforward | 0/1 | U16 | 1 | 0 | 1 | 1 | PL | 1 | 1 | Platform standard SP-110 |
| 3  Speed loop |   |   |   |   |   |   |   |   |   |   |   |
| P3.01 | Speed loop proportional gain Kpn | A/(rad/s) | U16 | 1000 | 0 | 60 | 0.2 | SC | 1.64 | 1640 | 18.7 Hz crossover on TL-26-0713-A and -B (R3). LC-2417 §5 |
| P3.02 | Speed loop integral time Tn | ms | U16 | 10 | 1 | 6000 | 100 | SC | 50 | 500 | Integral lag 9.7° at crossover; keeps R4 margin, meets R10. LC-2417 §5 |
| P3.03 | Speed feedback filter time constant | ms | U16 | 100 | 0.2 | 20 | 1 | SC | 0.5 | 50 | Limits encoder ripple for 3.4° lag at crossover. LC-2417 §5 |
| P3.04 | Filter 1 enable | 0/1 | U16 | 1 | 0 | 1 | 0 | SC | 1 | 1 | On. Load P3.05 to P3.09 before enabling |
| P3.05 | Filter 1 coefficient b0 |   | I32 | 2^28 | -4 | 3.99 | 1 | SC | 0.9399 | 252298528 | Notch 91 Hz, ζ 0.05 / 0.28, 2 kHz, prewarped (R5). LC-2417 §5 |
| P3.06 | Filter 1 coefficient b1 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC | -1.7784 | -477385417 | As P3.05 |
| P3.07 | Filter 1 coefficient b2 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC | 0.9137 | 245282472 | As P3.05 |
| P3.08 | Filter 1 coefficient a1 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC | -1.7784 | -477385417 | As P3.05 |
| P3.09 | Filter 1 coefficient a2 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC | 0.8536 | 229145544 | As P3.05 |
| P3.10 | Filter 2 enable | 0/1 | U16 | 1 | 0 | 1 | 0 | SC | 1 | 1 | On. Load P3.11 to P3.15 before enabling |
| P3.11 | Filter 2 coefficient b0 |   | I32 | 2^28 | -4 | 3.99 | 1 | SC | 0.9038 | 242621581 | Notch 107 Hz, ζ 0.07 / 0.40, 2 kHz, prewarped (R5). LC-2417 §5 |
| P3.12 | Filter 2 coefficient b1 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC | -1.668 | -447746403 | As P3.11 |
| P3.13 | Filter 2 coefficient b2 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC | 0.863 | 231670240 | As P3.11 |
| P3.14 | Filter 2 coefficient a1 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC | -1.668 | -447746403 | As P3.11 |
| P3.15 | Filter 2 coefficient a2 |   | I32 | 2^28 | -4 | 3.99 | 0 | SC | 0.7669 | 205856366 | As P3.11 |
| P3.16 | Speed command limit, motor shaft | rad/s | U16 | 10 | 10 | 600 | 150 | SC | 210 | 2100 | Profile needs 188.5 rad/s; trip P3.17 is 230 rad/s. LC-2417 §6 |
| P3.17 | Overspeed trip, motor shaft | rad/s | U16 | 10 | 10 | 650 | 600 | FS | 230 | 2300 | FS-2417-02 |
| 4  Steer angle loop |   |   |   |   |   |   |   |   |   |   |   |
| P4.01 | Overall gear ratio |   | U16 | 10 | 1 | 500 | 100 | SC | 120 | 1200 | 20 x 102/17 (ME-2417-04) |
| P4.02 | Angle loop gain Kv | 1/s | U16 | 100 | 0.1 | 200 | 5 | SC | 20 | 2000 | Phase margin 78.7° or more (R8); meets R7 and R10. LC-2417 §6 |
| P4.03 | Speed feedforward Kff | % | U16 | 10 | 0 | 120 | 0 | SC | 100 | 1000 | Removes rate-dependent following error (R9). LC-2417 §6 |
| P4.04 | Profile maximum rate, steer axis | °/s | U16 | 10 | 1 | 200 | 45 | SC | 90 | 900 | R6 maximum rate |
| P4.05 | Profile acceleration, steer axis | °/s² | U16 | 1 | 10 | 5000 | 150 | SC | 240 | 240 | R6 in 2.28 s and R7 in 0.24 s with least motor torque. LC-2417 §6 |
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
| 1 | 2026-08-24 | All yellow rows completed for parameter release. Basis: LC-2417. Platform and functional safety rows unchanged. |   |
