# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PDS-1187\_Rev1\_QT75-48S12\_Preliminary\_data\_sheet.pdf

[Open the file](output/PDS-1187_Rev1_QT75-48S12_Preliminary_data_sheet.pdf) · PDF, 352 KB

```
--- page 1 of 14 ---
QT75-48S12
18 to 75 V input, 12 V / 6.25 A output, 75 W isolated quarter-brick DC-DC converter
PRELIMINARY. This product has been characterized but qualification is not complete. Specifications may change before
production release. Bexley-Thorne Electronics Corporation gives no warranty on the basis of this document. Confirm the
current revision before design release.
1 Description
The QT75-48S12 is an isolated, regulated, single-output converter for 24 V and 48 V battery and telecom buses. It delivers 75 W
from an 18 to 75 V input in the industry-standard quarter-brick footprint. The aluminum baseplate allows conduction cooling in sealed
equipment.
This data sheet describes hardware revision C, the hardware we supply until Rev D replaces it. Section 9 lists its known limitations
and says what Rev D will change. This document replaces ADS-1187 Rev 1.
For the Picacho row controller (4.5 A, 4,700 µF, –30 to +65 °C air, no fan), two design actions are needed:
1. Fit heat sink kit HSK-QB13 or equivalent cooling. Without it the limit at 65 °C is 3.70 A (section 7).
2. Keep the load at or below 3.1 A until the output is in regulation, or reduce the output capacitance to 3,300 µF. Otherwise the
converter may not start below –20 °C (L1).
Section 9.2 goes through your application point by point.
Features
4:1 input range, 18 to 75 V
90.8 % typical efficiency at 48 V, full load
Total output band 11.91 to 12.09 V over line, load and
temperature
2,250 Vdc input-output isolation, basic insulation
Remote On/Off in either logic; remote sense; trim –20 to
+10 %
Under-voltage, overload, over-voltage and over-temperature
protection, all with automatic restart
Baseplate temperature –40 to 100 °C
EN 55032 Class A conducted emissions with the
recommended filter; Class B with an added choke (L4)
57.9 × 36.8 × 12.7 mm, 62 g; RoHS compliant
Applications. Outdoor industrial control, battery-backed equipment, telecom, rail-side electronics.
Figure 1. Simplified application circuit. On/Off switch shown for version N: closed = on.
• 
• 
• 
• 
• 
• 
• 
• 
• 
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 1 of 14

--- page 2 of 14 ---
2 Ordering information
Order code
Description
On/Off logic
QT75-48S12N
Converter with baseplate
Negative: low = on; high or open = off
QT75-48S12P
Converter with baseplate
Positive: high or open = on; low = off
HSK-QB13
Heat sink kit: sink with 12.7 mm fins, thermal pad, four M3 screws
–
3 Absolute maximum ratings
Stress beyond these ratings may cause permanent damage. They are not operating conditions.
Rating
Conditions
Min
Max
Unit
Input voltage, continuous
Vin(+) to Vin(–). No reverse-polarity
protection
–0.3
80
V
Input voltage, transient
100 ms. Module operates through. Verified
at 25 and 100 °C; –40 °C test pending
(section 10)
100
V
On/Off pin voltage
To Vin(–)
–0.3
15
V
Output current
And output power 75 W, including trim-up
6.25
A
Isolation, input to output
60 s
2,250
Vdc
Isolation, input to baseplate and output to baseplate
60 s
1,500
Vdc
Operating baseplate temperature
Center of baseplate
–40
100
°C
Storage temperature
–55
125
°C
Pin soldering temperature
Wave or hand, 10 s
260
°C
Baseplate screw torque
M3, thread engagement 3.0 mm maximum
0.5
N·m
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 2 of 14

--- page 3 of 14 ---
4 Electrical characteristics
Default conditions: VIN = 48 V, IO = 6.25 A, baseplate TB = –40 to 100 °C, 10 µF tantalum + 1 µF ceramic at the output, sense pins
tied at the output pins, Trim open. Typical values are at TB = 25 °C and VIN = 48 V. Exceptions are in the row.
Characteristic
Symbol
Conditions
Min
Typ
Max
Unit
Input
Operating input voltage
VIN
Above 65 V with trim-down see L5
18
48
75
V
Input turn-on threshold
VIN(on)
Input rising
16.6
17.0
17.4
V
Input turn-off threshold
VIN(off)
Input falling
15.4
15.8
16.2
V
Maximum input current
IIN(max)
VIN = 18 V
4.9
A
No-load input current
IIN(nl)
IO = 0
39
46
mA
Off-state input current
IIN(off)
Module off by On/Off
2.6
3.5
mA
Output
Output voltage set point
VO(set)
TB = 25 °C
11.93
12.01
12.08
V
Total output voltage band
VO
VIN 18 to 75 V, IO 0 to 6.25 A, all TB
11.91
12.09
V
Line regulation
ΔVO(line)
VIN 18 to 75 V
3
6
mV
Load regulation
ΔVO(load)
IO 0 to 6.25 A
6
11
mV
Output current
IO
Derate with ambient: section 7. Start-up see 
L1; below 0.5 A see L2
0
6.25
A
Output power
PO
Including trim-up
75
W
Output ripple and noise, full load
VO(rn)
VIN 18 to 75 V, 20 MHz bandwidth, 10 µF
tantalum + 1 µF ceramic at 50 mm. If trimmed
down see L5
78
148
mVpp
Output ripple, light load
VO(rn)
IO < 0.5 A (burst mode); see L2
240
mVpp
External output capacitance, total
CEXT
TB ≥ –20 °C, any load
0
6,800
µF
TB < –20 °C, load ≤ 50 % until VO is in
regulation; see L1
0
6,800
µF
TB < –20 °C, load > 50 % at start-up; see L1
0
3,300
µF
Output voltage trim rangeD
VTRIM
Relative to 12 V. VIN > 65 V: limit trim-down to
–10 %; see L5
–20
+10
%
Efficiency
Efficiency, nominal
η
TB = 25 °C
89.9
90.8
%
Efficiency, full range
η
VIN 18 to 75 V, all TB
86.2
%
Where the numbers come from. Measured on 32 Rev C modules from two lots (31 for the protection rows) at TB = –40, 25 and 100 °C. Typical is the
mean. Minimum and maximum are the mean ± 4 standard deviations at the worst measured condition. They are not yet production test limits. D By
design, not production tested. The CEXT limits come from start-up tests on 8 modules (L1). The light-load ripple and toff rows come from the limitations in
section 9.
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 3 of 14

--- page 4 of 14 ---
4 Electrical characteristics (continued)
Characteristic
Symbol
Conditions
Min
Typ
Max
Unit
Dynamic (VIN 18 to 75 V)
Turn-on delay from input
td(VIN)
Turn-on threshold reached to 10 % of VO
24
32
ms
Turn-on delay from On/Off
td(on)
On command to 10 % of VO, input present;
see L3
6
9
ms
Output rise time
tr
10 to 90 % of VO, resistive load; see L1
10
13
ms
Load transient deviation
ΔVO(tr)
50-75-50 % load, 0.1 A/µs, no CEXT
180
250
mV
Load transient recovery time
trec
As above, to within 1 % of VO
95
145
µs
Switching frequency
fSW
Fixed; burst mode below 0.5 A, see L2. EMC:
see L4
250
270
290
kHz
Protection (all automatic restart)
Current limit inception
IO(lim)
VO at 90 % of set point; see L1
7.2
8.1
8.8
A
Short-circuit average current
IO(sc)
Hiccup mode
1.2
1.5
A
Output over-voltage trip
VO(ov)
At output pins
13.8
14.4
15.0
V
Over-temperature trip
TB(trip)
Baseplate, IO = 3 A
107
112
117
°C
Over-temperature restart
TB(rst)
Baseplate, cooling
100
°C
On/Off input, pin 2, referred to Vin(–)
Logic low voltageD
VIL
0
0.8
V
Logic low currentD
IIL
Sourced by the pin; driver must sink it
0.2
mA
Logic high voltageD
VIH
Or leave open
2.4
15
V
Open-circuit voltageD
VOC
5
V
Driver leakage allowedD
ILK
Open-collector driver, pin high
10
µA
Off period before re-enable
toff
See L3
250
ms
Isolation (basic insulation)
Input to output
VISO
60 s
2,250
Vdc
Input to baseplate; output to baseplate
VISO
60 s
1,500
Vdc
Insulation resistanceD
RISO
500 Vdc
10
MΩ
Input-output capacitanceD
CISO
1,000
pF
General
Operating baseplate temperature
TB
Center of baseplate. Below –20 °C see L1;
hot see L3
–40
100
°C
Calculated MTBFD
Telcordia SR-332, 40 °C, 80 % load, ground
benign
1.62
106 h
Relative humidityD
Non-condensing
5
95
%
Operating altitudeD
3,000
m
D By design, not production tested. Isolation voltages were type-tested on 10 modules. Default conditions are on the previous page.
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 4 of 14

--- page 5 of 14 ---
5 Typical characteristics
TB = 25 °C. Figures 2 and 3 are the average of 8 modules. Figures 4 and 5 are from one module at VIN = 48 V.
Figure 2. Efficiency against load
Figure 3. Power dissipation against load
Figure 4. Turn-on by application of input, full resistive load
Figure 5. Load transient, 50-75-50 % load at 0.1 A/µs, no CEXT
Typical efficiency (%), TB = 25 °C
Output current (A)
0.625
1.25
2.50
3.75
4.69
5.63
6.25
VIN = 18 V
84.8
89.9
91.5
91.1
90.4
89.6
89.1
VIN = 24 V
84.0
89.6
91.7
91.7
91.2
90.6
90.1
VIN = 48 V
78.8
86.7
90.7
91.4
91.4
91.2
91.0
VIN = 75 V
72.0
82.3
88.2
89.8
90.2
90.3
90.2
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 5 of 14

--- page 6 of 14 ---
6 Functional description and application information
Figure 6. Block diagram
The converter runs at a fixed frequency with synchronous rectification. Below about 0.5 A it changes to burst mode (L2). Output
voltage is sensed at the sense pins, compared with the reference, and the error signal is returned to the primary across the isolation
barrier.
6.1 Input side
Capacitor, required: 100 µF, 100 V aluminum electrolytic close to pins 1 and 3, ESR below 0.7 Ω at 100 kHz. It damps the
source impedance. ESR of an electrolytic rises when cold, so check it at your minimum temperature.
Fuse, required: external time-delay, 8 A, rated 100 Vdc or more. The module has no internal fuse.
Reverse polarity: the module is not protected. Add protection if the source can be reversed.
6.2 Output side
Fit 10 µF tantalum + 1 µF ceramic close to the load. The ripple values are measured with these.
Bulk capacitance is optional. The limit is 6,800 µF in total, and 3,300 µF for a start below –20 °C with more than 50 % load (L1).
6.3 On/Off (pin 2)
Drive with an open collector or a logic signal referred to Vin(–); levels are in section 4. For always on, tie pin 2 to pin 3 on version N,
or leave it open on version P. When you switch the module off, keep it off for at least 250 ms (L3).
6.4 Remote sense (pins 5 and 7)
Connect Sense(+) and Sense(–) at the load. If they are not used, connect them to Vo(+) and Vo(–) at the module. Sense
compensation and trim-up together must not raise the voltage at the output pins by more than 10 % (1.2 V).
6.5 Output voltage trim (pin 6)
Leave Trim open for 12 V. With Δ the change in percent of 12 V, and VO = 12 V, in kΩ:
Direction
Resistor
Value (kΩ)
Examples
Down, to –20 %
Trim to Sense(–)
R = 511/Δ – 10.22
–5 %: 92.0 kΩ; –10 %: 40.9 kΩ; –20 %: 15.3 kΩ
Up, to +10 %
Trim to Sense(+)
R = 5.11 · VO · (100 + Δ)/(1.225 · Δ) – 511/Δ – 10.22
+5 %: 939 kΩ; +10 %: 489 kΩ
By design, not production tested. When trimmed up, reduce the current so that output power stays at or below 75 W. Limit trim-down
to 10 % if the input can exceed 65 V (L5).
• 
• 
• 
• 
• 
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 6 of 14

--- page 7 of 14 ---
6.6 Protection
Event
Response
Input under-voltage
Module stops below the turn-off threshold and restarts above the turn-on threshold (hysteresis about 1.2 V typical)
Overload or short
circuit
Output current is limited. If the overload persists the module goes into hiccup and restarts automatically
Output over-voltage
Shutdown on a loop independent of the regulation loop; automatic restart
Over-temperature
Shutdown sensed near the baseplate; automatic restart on cooling, typically at 100 °C. This is a fault protection. Design
for 100 °C or less at the baseplate
6.7 EMC
Figure 7. Recommended input filter. Fuse not shown.
Filter (48 V, full load, 2 modules)
EN 55032 conducted emissions
Recommended filter (LCM1 only)
Meets Class A with 6.2 dB margin. Exceeds Class B by 3.1 dB at 0.81 MHz (L4)
With LCM2 added on the source side
Meets Class B with 4.0 dB margin
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 7 of 14

--- page 8 of 14 ---
7 Thermal information
The limit is the baseplate center, at or below 100 °C. The curves give the highest continuous output current that meets it, measured
in a wind tunnel at VIN = 48 V with airflow along the long axis. Mount the module with its long axis horizontal and the baseplate up. In
a sealed enclosure, ambient means the air inside the enclosure.
Figure 8. Derating, no heat sink
Figure 9. Derating with heat sink kit HSK-QB13
Maximum continuous output current (A), VIN = 48 V
Ambient (°C)
No heat sink
With HSK-QB13
0.2 m/s
1 m/s
2 m/s
0.2 m/s
1 m/s
2 m/s
25 to 35
6.25
6.25
6.25
6.25
6.25
6.25
40
5.90
6.25
6.25
6.25
6.25
6.25
45
5.50
6.25
6.25
6.25
6.25
6.25
50
5.10
6.25
6.25
6.25
6.25
6.25
55
4.65
6.25
6.25
6.25
6.25
6.25
60
4.20
5.95
6.25
6.25
6.25
6.25
65
3.70
5.35
6.25
5.65
6.25
6.25
70
3.10
4.70
6.15
5.00
6.25
6.25
75
2.40
4.00
5.35
4.25
6.25
6.25
80
1.55
3.15
4.40
3.40
5.45
6.25
85
0.20
2.05
3.30
2.30
4.25
5.90
0.2 m/s is natural convection. Full output in natural convection is available to 35 °C without a heat sink and to 60 °C with HSK-QB13.
Estimating baseplate temperature
TB = ambient + Rth × power dissipated. The Rth values below are calculated from the derating data and the measured losses. Use
them for estimates, then confirm by measurement in the final enclosure.
Baseplate to ambient Rth (°C/W)
0.2 m/s
1 m/s
2 m/s
No heat sink
7.6
5.0
3.6
HSK-QB13
4.7
2.8
1.9
Typical loss at TB = 100 °C (W)
18 V
48 V
75 V
3.125 A
4.0
4.0
4.9
4.5 A
6.5
5.7
6.5
6.25 A
10.9
8.6
9.2
Losses at 3.125 and 6.25 A are measured averages of 32 modules; 4.5 A is interpolated. Derating was measured at 48 V only. Near 18 V or 75 V losses
are higher, so allow for it.
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 8 of 14

--- page 9 of 14 ---
8 Outline drawing and pins
Figure 10. Outline, dimensions in mm (inches)
Pin
Name
Function
Pin diameter (mm)
1
Vin(+)
Positive input
1.00
2
On/Off
Remote control, referred to Vin(–)
1.00
3
Vin(–)
Negative input
1.00
4
Vo(–)
Negative output
1.50
5
Sense(–)
Negative remote sense. Connect to Vo(–) if not used
1.00
6
Trim
Output voltage adjust. Leave open for 12 V
1.00
7
Sense(+)
Positive remote sense. Connect to Vo(+) if not used
1.00
8
Vo(+)
Positive output
1.50
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 9 of 14

--- page 10 of 14 ---
9 Known limitations
9.1 Limitations of hardware Rev C
These five limitations apply to all modules supplied before Rev D. Rev D is planned to correct L1 and L3. A change for L5 is being
evaluated but is not committed. L2 and L4 will remain, so keep those workarounds in the production design.
L1  May not start cold at full load into large output capacitance
Open: fix planned in Rev D
Conditions
Baseplate below –20 °C, more than 50 % load, more than 3,300 µF external capacitance. Modules started, of 8 (3
attempts each, 48 V, resistive load): 
Baseplate
Load
1,000 to 3,300 µF
4,700 µF
6,800 µF
–40 °C
100 %
8
5
0
–30 °C
100 %
8
7
2
–40 and –30 °C
50 %
8
8
8
–20, 25 and 100 °C
50 and 100 %
8
8
8
Effect
The module stays in hiccup and the output does not come up. It starts normally once the load or the capacitance is
reduced. No damage.
Action
Below –20 °C baseplate, keep total external capacitance to 3,300 µF, or hold the load to 50 % (3.1 A) or less until the
output is in regulation.
Plan
Rev D: longer start-up current-limit timing. To be verified to 6,800 µF at –40 °C.
L2  Higher output ripple at light load
No fix planned
Conditions
Output current below 0.5 A (8 % load).
Effect
Burst mode. Ripple rises to 240 mVpp maximum at a burst rate of 2 to 9 kHz (full load: 148 mVpp maximum). The
module may make a faint audible noise. The average output stays in regulation.
Action
Keep a minimum load of 0.6 A, or add 470 µF with ESR below 30 mΩ at the output. The capacitor brings ripple below
120 mVpp.
Plan
Retained in Rev D. Moving the threshold would add about 20 mA of no-load input current.
L3  May stay off after a short On/Off off-pulse when hot
Open: fix planned in Rev D
Conditions
Module switched off by On/Off for less than 200 ms and back on. Seen on 3 of 8 modules at 100 °C baseplate, none at
25 °C or –40 °C.
Effect
The output may stay off. It recovers after an off period of 250 ms or longer, or by cycling the input.
Action
Hold the off command for 250 ms or longer.
Plan
Rev D: faster discharge and re-arm.
L4  Class B conducted emissions need a second choke
No fix planned
Conditions
Recommended input filter (figure 7, LCM1 only), 48 V, full load.
Effect
Meets EN 55032 Class A with 6.2 dB margin. Exceeds Class B by 3.1 dB at 0.81 MHz.
Action
For Class B, add a second common-mode choke, 2 × 1.0 mH, on the source side of the recommended filter. Measured
margin is then 4.0 dB.
Plan
No module change.
L5  Higher ripple when trimmed far down at high input voltage
Open: under evaluation
Conditions
Output trimmed down by more than 10 % (below 10.8 V) and input above 65 V. No effect at 65 V and below.
Effect
The module skips pulses. Ripple up to 310 mVpp at full load.
Action
Limit trim-down to 10 % when the input can exceed 65 V.
Plan
Under evaluation for Rev D, not committed.
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 10 of 14

--- page 11 of 14 ---
9.2 Effect on the Picacho row controller
Basis: 48 V nominal battery bus; 12 V at 4.5 A continuous (54 W, 72 % load); 4,700 µF on the output; sealed enclosure, no fan;
inside air –30 to +65 °C. We have assumed that the bus stays within 18 to 65 V, that the output is not trimmed, and that the module
can be at –30 °C when it starts.
Subject
Result
Why
What to do
Cooling at +65 °C
Section 7
Action needed
In natural convection without a heat sink the limit
at 65 °C is 3.70 A. 4.5 A is available only to
about 56 °C; at 65 °C the baseplate would reach
about 108 °C, over the limit and in the over-
temperature trip range.
With HSK-QB13 the limit at 65 °C is 5.65 A. At
4.5 A the baseplate is then about 92 °C, and
4.5 A is available to about 73 °C.
Fit HSK-QB13, or conduct heat from the
baseplate to the enclosure. With typical losses the
path from baseplate to inside air must be 6.1 
°C/W or less; aim for 5 °C/W to leave margin. Air
in a small sealed box can move less than the 0.2
m/s of our test, so measure the baseplate in the
final enclosure at maximum load and
temperature: 100 °C or less.
Starting at –30 °C
L1
Action needed
4,700 µF is above the 3,300 µF limit and 4.5 A is
above the 3.1 A limit. At –30 °C with 4,700 µF, 7
of 8 modules started at full load and 8 of 8 at
50 % load. We have not tested 72 % load, so
starting is not assured. A controller that does not
start stays off until its load is reduced.
Keep 4,700 µF and hold the load to 3.1 A or
less until 12 V is in regulation, for example by
enabling motor drives last; or reduce the total to
3,300 µF. Tests used a resistive load, so keep
constant-power loads off during start-up. Keep
this in the design until Rev D is verified.
Standby load
L2
Check
No effect at 4.5 A. If the controller idles below
0.5 A, ripple can reach 240 mVpp. The 4,700 µF
bank cures this only if its ESR is below 30 mΩ,
also when cold.
Keep at least 0.6 A, or include 470 µF of low-ESR
capacitance. Count it in the L1 total.
Power cycling by
On/Off
L3
Check
With the heat sink the baseplate is about 92 °C
at 65 °C air, close to the 100 °C at which the
fault was seen.
If firmware or a watchdog drives On/Off, make the
off period 250 ms or longer. No effect if On/Off is
strapped on.
Emissions
L4
Check
The recommended filter meets Class A, not
Class B.
Confirm which class your equipment needs.
Reserve space for LCM2 if it is Class B.
Battery bus
Sections 3, 4, 6.1
Check
48 V is mid-range. The module keeps drawing
power down to about 16 V, so it does not protect
a 48 V battery from deep discharge. It has no
reverse-polarity protection. The 100 V, 100 ms
transient test at –40 °C is still to be done.
Provide battery cut-off and reverse protection
elsewhere if needed. Keep the bus at 75 V or
below in operation (absolute maximum 80 V).
Choose an input capacitor with ESR below 0.7 Ω
at –30 °C.
Trim
L5
No effect
Needs both trim below 10.8 V and input above
65 V.
None for an untrimmed 12 V output.
Output current
Section 4
No effect
4.5 A is below the 6.25 A rating and the 7.2 A
minimum current limit. Input current is about
1.2 A at 48 V.
Peaks above 6.25 A are outside the rating.
Hardware revision
Sections 10, 12
Check
Samples before January 2027 are Rev C. Your
June 2027 pilot falls after production release,
which is on Rev D.
Design with the Rev C limits. Repeat the cold-
start and On/Off tests on Rev D samples before
the pilot.
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 11 of 14

--- page 12 of 14 ---
10 Qualification status
Status at 11 September 2026. Qualification is not complete. The tests below are on Rev C. High-temperature operating bias and
temperature-humidity bias results will be carried over to Rev D by similarity, with delta tests on Rev D.
Test
Method or condition
Sample
Status
Result
Electrical characterization
–40, 25, 100 °C baseplate; 18, 48, 75 V
32
Complete
Section 4
Thermal derating
Wind tunnel, 0.2, 1, 2 m/s, with and without
HSK-QB13
3
Complete
Section 7
Dielectric withstand, type test
2,250 Vdc input-output; 1,500 Vdc input-
baseplate and output-baseplate; 60 s
10
Complete
Pass, 10 of 10
Vibration and shock
5 to 500 Hz, 5 g, 3 axes; 50 g, 11 ms half
sine
6
Complete
Pass, 6 of 6
Conducted emissions
EN 55032, 48 V, full load, recommended filter
2
Complete
Class A pass, 6.2 dB margin.
Class B not met (L4)
Input transient
100 V for 100 ms, full load
6
In progress
Pass at 25 and 100 °C. –40 °C
still to be run
Thermal cycling
–40 to 125 °C, 500 cycles
32
In progress
312 cycles, no failures
High-temperature operating bias
100 °C baseplate, 75 V, full load, 1,000 h
32
In progress
504 h, no failures
Temperature-humidity bias
85 °C, 85 % RH, 75 V, 1,000 h
32
Planned
Not started
Safety
IEC/UL 62368-1, basic insulation
–
Submitted
Agency report pending. Not yet
certified
Committed dates: design verification, including the –40 °C input transient, 30 October 2026; safety certification, 18 December 2026;
product qualification, 5 March 2027. The full schedule is in section 12.
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 12 of 14

--- page 13 of 14 ---
11 Changes from Advance Information ADS-1187 Rev 1
ADS-1187 gave design targets. This table lists every published value that differs. Changed figures are in bold; changes for the worse
are in bold under Effect.
Characteristic
ADS-1187 (old)
PDS-1187 (new)
Unit
Effect
Min
Typ
Max
Min
Typ
Max
Input turn-on threshold
16.5
17.0
17.5
16.6
17.0
17.4
V
Tighter
Input turn-off threshold
15.5
16.0
16.5
15.4
15.8
16.2
V
Min is 0.1 V lower; max tighter
Maximum input current, 18 V
–
–
4.8
–
–
4.9
A
Higher by 0.1 A
No-load input current
–
35
50
–
39
46
mA
Typ higher; max lower
Off-state input current
–
2.5
5.0
–
2.6
3.5
mA
Typ higher; max lower
Output voltage set point
11.88
12.00
12.12
11.93
12.01
12.08
V
Tighter
Total output voltage band
11.76
–
12.24
11.91
–
12.09
V
Tighter
Line regulation
–
3
10
–
3
6
mV
Tighter
Load regulation
–
6
15
–
6
11
mV
Tighter
Efficiency, 48 V, full load, 25 °C
–
92.0
–
89.9
90.8
–
%
Lower by 1.2 points; min now
given
Output ripple and noise, full load
–
60
120
–
78
148
mVpp
Higher: max by 28 mVpp
Turn-on delay from input
–
25
30
–
24
32
ms
Max longer by 2 ms
Turn-on delay from On/Off
–
6
10
–
6
9
ms
Tighter
Output rise time
–
10
15
–
10
13
ms
Tighter
Load transient deviation
–
180
220
–
180
250
mV
Max higher by 30 mV
Load transient recovery time
–
100
150
–
95
145
µs
Tighter
Switching frequency
250
275
300
250
270
290
kHz
Tighter; typ 5 kHz lower
Current limit inception
6.9
8.1
9.4
7.2
8.1
8.8
A
Tighter
Over-temperature trip
105
110
118
107
112
117
°C
Tighter; typ 2 °C higher
Statement
ADS-1187 (old)
PDS-1187 (new)
External output capacitance
0 to 6,800 µF at all temperatures
Below –20 °C baseplate and above 50 % load at start-up: 3,300 µF
maximum. Otherwise 6,800 µF (L1)
Heat sink performance
Full output in natural convection to
65 °C with HSK-QB13 (estimate)
Full output to 60 °C; 5.65 A at 65 °C (measured)
Conducted emissions
EN 55032 Class B with external filter
Class A with the recommended filter. Class B needs a second
choke (L4)
Efficiency feature
92 % typical at full load
90.8 % typical at 48 V, full load
Output ripple, light load
Not stated
240 mVpp maximum below 0.5 A (L2)
Trim range
–20 to +10 %
Same range, but –10 % limit when the input exceeds 65 V (L5)
On/Off timing
No restriction stated
Off period 250 ms minimum (L3)
Engineering samples
August 2026
28 September 2026
Production
First quarter 2027
14 May 2027
Unchanged: operating input voltage, output current rating, output over-voltage trip (13.8 / 14.4 / 15.0 V), input-output isolation,
baseplate temperature range, body dimensions, order codes.
New, with no earlier value: absolute maximum ratings, full-range efficiency, short-circuit current, over-temperature restart, On/Off
levels, baseplate isolation, insulation resistance and capacitance, trim resistors, derating curves, MTBF and environmental limits,
outline drawing and pin table.
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 13 of 14

--- page 14 of 14 ---
12 Availability and budgetary price
Committed dates
Milestone
Hardware
Date
Rev C engineering samples available
Rev C
28 September 2026
Design verification complete
Rev C
30 October 2026
Rev D design release (planned to correct L1 and L3)
Rev D
20 November 2026
Safety certification, IEC/UL 62368-1
Rev C / D
18 December 2026
Rev D samples available
Rev D
15 January 2027
Product qualification complete
Rev D
5 March 2027
Pilot lot complete
Rev D
2 April 2027
Production release; volume shipments start
Rev D
14 May 2027
The Production data sheet will be issued at production release. Lead time is 3 weeks from order for samples and 12 weeks from
order for production quantities, with first shipments no earlier than production release.
Budgetary price
USD each, FCA Las Cruces, NM. Valid to 31 December 2026. QT75-48S12N and QT75-48S12P are the same price.
Order code
Quantity per release
Unit price (USD)
Remarks
QT75-48S12N or
QT75-48S12P
1 to 24
148.00
Engineering samples, Rev C or Rev
D
25 to 99
96.50
100 to 499
71.80
Picacho pilot, 300
500 to 999
63.40
1,000 to 2,499
57.90
Picacho monthly release, 1,200
2,500 to 4,999
54.20
5,000 and up
51.60
HSK-QB13
Any
6.85
Heat sink kit: sink, thermal pad, four
M3 screws
Packed in trays of 25. Orders of 100 and up are in multiples of 25.
Your plan at these prices
Release
Modules
Modules (USD)
HSK-QB13, one each (USD)
Total (USD)
Trays
Pilot build, June 2027
300
21,540
2,055
23,595
12
Each monthly release after the pilot
1,200
69,480
8,220
77,700
48
June 2027 is after production release. For shipment on 1 June 2027, order by 9 March 2027.
Your deliveries fall after these prices expire. Ask Sales for a firm quotation.
Prices are budgetary only. A firm quotation is issued by Sales.
Sales contact: Linda Perkins, Product Manager, Isolated Power Modules, Las Cruces Design Center.
linda.perkins@bexleythorne.com
• 
• 
Bexley-Thorne Electronics Corporation
PRELIMINARY
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or
passed on without written consent of Bexley-Thorne Electronics Corporation.
PDS-1187 Rev 1 18 September 2026 Page 14 of 14
```
