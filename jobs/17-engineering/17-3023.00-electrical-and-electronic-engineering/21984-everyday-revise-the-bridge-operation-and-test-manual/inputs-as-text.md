# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CM-25-03\_As-Left\_and\_SAT\_Results.xlsx

[Open the file](inputs/CM-25-03_As-Left_and_SAT_Results.xlsx) · Excel workbook, 14 KB

**Sheet: Summary**

| CM-25-03  As-left settings and site acceptance test |   |
|---|---|
| Item | Entry |
| Bridge | Sabal Cut Causeway Bridge |
| Work orders | WO-25-1188 (install), WO-26-0071 (acceptance test) |
| Test dates | January 27 and 28, 2026 |
| Tested by | R. Reyes, G. Thomas |
| Witnessed by | R. Bell, Controls Engineer. A. Murray for the County. |
| PLC program | SCB\_MAIN v4.1 |
| Result | Passed. No open items. |
| Instruments | Inclinometer DI-06 cal due 08/2026. Clamp ammeter CA-11 cal due 05/2026. Insulation tester IT-03 cal due 06/2026. Stopwatch SW-2. |

**Sheet: Position**

| Span position settings, as left 01/28/26 |   |   |   |   |
|---|---|---|---|---|
| Scaling: 8,192 counts per encoder turn, 10 encoder turns per trunnion turn, 227.56 counts per degree. |   |   |   |   |
| FS and OT are plunger switches. Their rows are the measured trip points. All other rows are PLC values. |   |   |   |   |
| Point | West leaf, deg | East leaf, deg | West counts | East counts |
| Fully seated, FS switch | 0 | 0 | 120417 | 118962 |
| Near closed, start slowdown | 8 | 8 | 122237 | 120782 |
| Near open, start slowdown | 68 | 67.5 | 135891 | 134322 |
| Full open, stop | 74 | 73.5 | 137256 | 135687 |
| Soft overtravel, stop | 75 | 74.5 | 137484 | 135915 |
| Overtravel, OT switch | 76 | 76 | 137711 | 136256 |
| East leaf full open is set at 73.5 deg to keep the counterweight clear of the new cable tray. |   |   |   |   |
| Leaf | Inclinometer, deg | HMI, deg | Difference, deg | Result |
| West | 0 | 0 | 0 | PASS |
| West | 20.1 | 20 | -0.1 | PASS |
| West | 40 | 40.1 | 0.1 | PASS |
| West | 60.1 | 60 | -0.1 | PASS |
| West | 73.9 | 74 | 0.1 | PASS |
| East | 0 | 0 | 0 | PASS |
| East | 20 | 20.1 | 0.1 | PASS |
| East | 40.2 | 40.1 | -0.1 | PASS |
| East | 60 | 60.2 | 0.2 | PASS |
| East | 73.6 | 73.5 | -0.1 | PASS |

**Sheet: Drives**

| Drive settings, as left 01/28/26 |   |   |   |
|---|---|---|---|
| Torvane TX6 drives. The same values are in all four: VFD-W1, VFD-W2, VFD-E1, VFD-E2. |   |   |   |
| Parameter | Name | As left | Unit |
| 02.04 | Maximum frequency | 60 | Hz |
| 02.11 | Creep frequency (15% of full speed) | 9 | Hz |
| 03.01 | Acceleration time, 0 to 60 Hz | 8 | s |
| 03.02 | Deceleration time, 60 to 0 Hz | 6 | s |
| 05.01 | Motor full load current | 49 | A |
| 05.07 | Current limit | 150 | % |
| 06.10 | Seating torque | 35 | % |
| 06.11 | Seating torque hold after FS makes | 3 | s |
| 09.02 | Fault auto-reset attempts | 0 |   |
| 11.01 | Network address W1 / W2 / E1 / E2 | 21 / 22 / 31 / 32 |   |
| Label | DC bus discharge wait after power off (label on drive door) | 15 | min |

**Sheet: Timers**

| Timers in PLC-1, as left 01/28/26 |   |   |   |
|---|---|---|---|
| T-6, T-7 and T-8 are in the transfer switch controller. CM-25-03 did not touch them. |   |   |   |
| No. | Timer | As left, s | Changed by CM-25-03 |
| T-1 | Signals red before gates can lower | 10 | No |
| T-2 | Gate travel timeout | 20 | No |
| T-3 | Lock travel timeout | 12 | Yes |
| T-4 | Brake release timeout | 3 | No |
| T-5 | Span travel timeout | 140 | Yes |
| T-9 | Encoder signal loss | 0.5 | New |
| T-10 | HMI communication loss | 5 | New |
| T-11 | Drive communication loss | 2 | New |

**Sheet: Span runs**

| Span runs, January 27 and 28, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Amperes read at 40 deg, full speed. Opening time is first movement to stop. Closing time is first movement to fully seated. |   |   |   |   |   |   |   |   |
| Clamp ammeter and the HMI Drives screen agreed within 0.3 A on every run. The HMI value is recorded. |   |   |   |   |   |   |   |   |
| Motor | Run | Date | Wind, mph | Opening, A | Closing, A | Opening time, s | Closing time, s | Remark |
| SM-W1 | 1 | 2026-01-27 | 6 | 24.6 | 22.1 | 95.2 | 106.5 |   |
| SM-W1 | 2 | 2026-01-27 | 6 | 24.9 | 22.4 | 94.8 | 106.1 |   |
| SM-W1 | 3 | 2026-01-27 | 7 | 24.3 | 21.8 | 95.4 | 106.8 |   |
| SM-W2 | 1 | 2026-01-27 | 7 | 25.2 | 22.6 | 95.1 | 106.3 |   |
| SM-W2 | 2 | 2026-01-27 | 8 | 25 | 22.9 | 94.9 | 106.6 |   |
| SM-W2 | 3 | 2026-01-27 | 8 | 25.7 | 22.3 | 95.3 | 106 |   |
| SM-E1 | 1 | 2026-01-28 | 5 | 23.8 | 21.4 | 94.6 | 105.7 |   |
| SM-E1 | 2 | 2026-01-28 | 5 | 24.1 | 21.9 | 94.3 | 105.9 |   |
| SM-E1 | 3 | 2026-01-28 | 6 | 23.5 | 21.5 | 94.8 | 106.2 |   |
| SM-E2 | 1 | 2026-01-28 | 9 | 24.4 | 21.9 | 94.5 | 105.6 |   |
| SM-E2 | 2 | 2026-01-28 | 18 | 28.7 | 19.6 | 96.9 | 104.4 | Gust to 18 mph. Not used, run 4 made in its place. |
| SM-E2 | 3 | 2026-01-28 | 8 | 24.8 | 22.3 | 94.2 | 105.8 |   |
| SM-E2 | 4 | 2026-01-28 | 7 | 24 | 22.1 | 94.7 | 106.1 |   |

**Sheet: Locks**

| Span lock strokes, January 28, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Nameplate, both actuators: 2 hp, 460 V, 3.4 A. Time is button to light. |   |   |   |   |   |
| Lock | Move | Stroke 1, s | Stroke 2, s | Stroke 3, s | Motor current, A |
| SL-N | Draw | 6.6 | 6.5 | 6.6 | 2.7 |
| SL-N | Drive | 6.9 | 7 | 6.8 | 2.9 |
| SL-S | Draw | 6.7 | 6.8 | 6.7 | 2.8 |
| SL-S | Drive | 7.1 | 7 | 7.2 | 3 |

**Sheet: Insulation**

| Insulation resistance, January 27, 2026 |   |   |
|---|---|---|
| 500 V DC for 1 minute, leads to ground, motor and cable together. Readings as taken, not corrected for temperature. |   |   |
| New motor leads were pulled for all six motors. |   |   |
| Motor | Reading, MΩ | Winding or frame temperature, °C |
| SM-W1 | 620 | 27 |
| SM-W2 | 545 | 27 |
| SM-E1 | 480 | 29 |
| SM-E2 | 810 | 28 |
| SL-N | 1150 | 25 |
| SL-S | 1080 | 25 |

**Sheet: Function checks**

| Function checks, January 28, 2026 |   |   |   |
|---|---|---|---|
| No. | Check | Result | Remark |
| 1 | Emergency stop at 10 deg, both leaves. Stopped, brakes set in 1.6 s (W), 1.7 s (E) | PASS |   |
| 2 | I-1 to I-7, action refused with the condition missing | PASS |   |
| 3 | I-8, encoder W then E unplugged at 30 deg. Leaf stopped under control, brakes set, A121 / A122 shown | PASS |   |
| 4 | I-9, motor change asked for while leaf moving. Refused | PASS |   |
| 5 | BK-4 to WEST then EAST, encoder unplugged. Hold to run only, creep speed, 5 deg up and 5 deg down in 34 s each way | PASS |   |
| 6 | Slowdown starts at near open and near closed, both leaves | PASS |   |
| 7 | FS switches make with HMI at 0.0 deg (W), 0.1 deg (E) | PASS |   |
| 8 | OT switches tripped by hand. Drive enable dropped both leaves | PASS |   |
| 9 | Soft overtravel set to 20 deg for test. Both leaves stopped. Set back to 75.0 / 74.5 | PASS |   |
| 10 | Lock S drawn proximity switch | PASS | Gap was too wide, 0.35 in. Set to 0.20 in. and retested. |
| 11 | Lock hand lever to HAND stops the motor, both locks | PASS |   |
| 12 | Generator run, one full opening | PASS |   |
| 13 | HMI cable unplugged during an opening. Leaves finished the move, A005 shown, pushbuttons still work | PASS |   |
| 14 | Drive network cable unplugged, W then E. Leaf stopped, A066 / A067 shown | PASS |   |

## CM-25-03\_Completion\_Summary.pdf

[Open the file](inputs/CM-25-03_Completion_Summary.pdf) · PDF, 48 KB

```
--- page 1 of 3 ---
CM-25-03 Completion Summary   02/02/26
Page 1
Biscayne Movable Bridge Services, Inc.
CM-25-03 Completion Summary
Sabal Cut Causeway Bridge: span position, drives, span locks and desk display
Written by Ravi Bell, Controls Engineer. February 2, 2026. Work orders WO-25-1188 (installation, complete
January 26) and WO-26-0071 (acceptance test, passed January 28).
This is how the bridge is built and how it runs since January 26. Setting values are in the as-left workbook
and alarm settings are in the alarm export.
1. What came out and what went in
System
Removed
Installed
Span position
Rotary cam limit switches RCLS-W and
RCLS-E. Dial transmitters and position dials
PD-W and PD-E.
Absolute encoders ENC-W and ENC-E, one on
each trunnion shaft, 10 to 1 gear coupling. An
absolute encoder keeps its position through a
power loss.
Span drives
Four Halden 440V drives. Selector switches
SS-W and SS-E.
Four Torvane TX6 drives, tags as before, VFD-W1,
W2, E1, E2. They talk to the PLC over the bridge
network. New motor leads.
Span locks
Two 3 hp gearmotors with crank arms and
lever limit switches.
Two 2 hp self-contained lock actuators, SL-N and
SL-S. Inductive proximity switches for drawn and
driven. New motor leads.
Desk
Alarm display AD-1.
HMI-1, a 15 in. touchscreen. Bypass keyswitch
BK-4, three positions: WEST, OFF, EAST.
PLC
Program v3.5.
Program SCB_MAIN v4.1.
Not changed: span motors, brakes, braking resistors, FS and OT plunger switches, all desk pushbuttons
and indicator lights, the leaf switch, the emergency stop circuit, keys BK-1 to BK-3, gates, signals,
generator, transfer switch, PLC processor and remote racks. The painted marks on the racks stay and are
kept up.
2. How it works now
Position. The PLC reads the angle of each leaf all the time, to 0.1°. Near closed, near open and full open
are now numbers in the program. There is also a soft overtravel stop just above full open. FS still proves the
leaf is down. OT is still wired straight into the drive enable and does not depend on the PLC or the encoder.
HMI-1. Five screens. Overview shows signals, gates, locks and leaves. Span shows each leaf angle in
large figures and an encoder status tile, green when healthy. Drives shows motor in use, speed, output
current, fault code, and the MOTOR SELECT and FAULT RESET buttons. Locks shows drawn and driven
for each lock and the last stroke time. Alarms lists all active alarms, with ACK and history. The pushbuttons
do not go through the HMI. If the HMI goes dark the bridge still runs from the pushbuttons and desk lights.
Before an opening the tender should see both encoder tiles green and both leaves at 0.0° (up to 0.3°
either way is fine).
Choosing the motor. MOTOR SELECT on the Drives screen, one button per leaf. The PLC takes it only
when that leaf is stopped and its brakes are set (interlock I-9, no bypass). Motor 1 in odd months and motor
2 in even months, as before.
Drive labels. The new drives have a larger DC bus. The label on the door gives 15 minutes. Use that
wherever we tell people how long to wait. The 50 V check does not change.

--- page 2 of 3 ---
CM-25-03 Completion Summary   02/02/26
Page 2
3. When something fails
Drive fault, A061 to A064. The leaf stops and its brakes set. The tender writes down the code from the
Drives screen, presses FAULT RESET one time and tries the move again. If it faults again, choose the
other motor on the Drives screen, finish the move and call. Nobody has to go to the motor control room. The
one-reset rule stays.
Drive communication lost, A066 and A067. Both drives on that leaf drop off the network. The leaf stops
and its brakes set. Changing motors does not help. Hold traffic and call. The electrician checks the network
switch in that MCR, then the cables and the drive network cards.
Encoder fault, A121 and A122. The PLC loses the signal or sees a jump that cannot be real. The leaf
slows to a stop and its brakes set. It will not move again without BK-4 (interlock I-8: moving a leaf needs a
healthy encoder on that leaf). To finish the move:
1. Hold traffic. Call the on-call electrician and get approval for the key, the same as for any bypass.
2. Put a second person with a radio on the pier walkway where they can read the painted marks on that
leaf. Keep the radio open the whole time.
3. Turn BK-4 to the failed leaf. Alarm A131 shows as a reminder. Set the leaf switch to the same leaf.
4. Hold SPAN LOWER or SPAN RAISE. In this mode the button must be held, and the leaf moves at
creep speed only. Let go and the leaf stops.
5. Going down, hold until FULLY SEATED comes on. The FS switch stops the leaf. Going up, let go when
the second person calls 70°. Only the OT switch is above that.
6. Turn BK-4 to OFF, return the key and log it. Do not start another opening until the encoder is repaired.
The span travel timer is off while BK-4 is on. From full open to seated at creep speed takes a little over 8
minutes, so warn the dispatcher about traffic.
Encoder and seated switch disagree, A123 and A124. FS is made but the angle is more than 1.0° from
zero, or the other way around. The locks will not drive. The tender holds traffic and calls. The second
person looks at the shoes. BK-3 can be used to drive the locks if the leaf is seen to be down. The electrician
checks the FS switch first, then the encoder coupling, then the zero.
Soft overtravel, A125 and A126. The leaf went past full open and the PLC stopped it. Press SPAN
LOWER. Afterwards the electrician checks brakes and the full open setting.
Leaf angles differ, A127. The leaves are more than 5.0° apart while moving together. Both keep moving.
The tender watches and lets them finish. The electrician compares speed, current and brakes on the two
leaves.
Lock switches disagree, A045 and A046. Drawn and driven show at the same time. Do not raise the
span. The electrician checks the proximity switch gap (0.20 in.), the target and the connector.
HMI communication lost, A005. Finish the opening from the pushbuttons, then call. The alarm is in the
history when the screen comes back.
4. Moving a lock by hand
The safety rules and the disconnects (DS-SLN, DS-SLS in the west MCR) are as before. At the actuator,
pull the hand lever from MOTOR to HAND. That opens a switch that keeps the motor from starting. Take
the crank from the clip on the cover and fit it in the socket on the end of the actuator. Crank the bar over.
The desk light and the Locks screen still show drawn and driven, because the proximity switches have their
own supply. Remove the crank, put it in its clip and push the lever back to MOTOR before the disconnect is
closed.

--- page 3 of 3 ---
CM-25-03 Completion Summary   02/02/26
Page 3
5. Tests from now on
Test
How
Pass
How often
Span position
(replaces the cam
test)
Digital inclinometer on the leaf girder. One leaf at
a time. Compare with the Span screen at seated
and at full open. Watch the angle where
slowdown starts each way. See that FS makes
with the leaf on its shoes.
HMI within 0.5° of the
inclinometer at both
points. Slowdown and
full open within 0.5° of
the settings. HMI 0.0° ±
0.3° when FS makes.
Monthly
Interlock I-9
Press MOTOR SELECT while the leaf is moving.
Refused
Monthly
Interlock I-8 and
BK-4
Disconnect the encoder plug at the remote rack
with the leaf seated. SPAN RAISE must be
refused. Turn BK-4 to that leaf, go up 5° and
back down at creep. Reconnect, clear the alarm.
Refused without the key.
With the key, hold to run
only, about 33 s each
way.
Every 6
months, with
the insulation
test. Record on
the work order.
Span locks
As before, three strokes each. Look at proximity
switches and targets in place of the levers. Pull
the hand lever to HAND and press LOCKS
DRAW.
8 s or less. Current not
above nameplate. Motor
does not start in HAND.
Monthly
Motor current and
time
As before, against new baselines worked out
from the acceptance runs by the rule already in
the manual.
Same bands
Monthly
Insulation
As before, against new baselines from the
acceptance readings, corrected by the formula
already in the manual.
Same limits
March and
September
6. Drawings and vendor manuals
Number
Title
Rev
SCB-E-101
Single line diagram, 480 V
5
SCB-E-104
Span drive power and control
5
SCB-E-107
Span lock power and control
3
SCB-E-109
Span position and limit switches
2
SCB-E-112
PLC-1 input and output list
7
VM-031
Torvane TX6 drive, vendor manual
A
VM-032
Absolute encoder, vendor manual
A
VM-033
Lock actuator, vendor manual
A
VM-034
HMI-1 touchscreen, vendor manual
A
VM-014, VM-017 and VM-021 are withdrawn. VM-026, SWP-03 and SWP-11 stay as they are.
```

## PLC-1\_alarm\_export\_v4.1\_2026-01-28.csv

[Open the file](inputs/PLC-1_alarm_export_v4.1_2026-01-28.csv) · CSV table, 2 KB

| ALM\_NO | TAG | MESSAGE | CLASS | SETPOINT | UNITS | DELAY\_S | LATCH | ENABLED | GROUP |
|---|---|---|---|---|---|---|---|---|---|
| A001 | ESTOP\_ACT | EMERGENCY STOP PRESSED | F |   |   | 0 | 1 | 1 | GEN |
| A002 | CTRL\_PWR | CONTROL POWER LOST | F |   |   | 0 | 1 | 1 | GEN |
| A003 | PLC\_BATT | PLC BATTERY LOW | W |   |   | 0 | 0 | 1 | GEN |
| A004 | RIO\_COMM | REMOTE I/O COMM LOST | F | 2 | s | 2 | 1 | 1 | GEN |
| A005 | HMI\_COMM | HMI COMM LOST | W | 5 | s | 5 | 0 | 1 | GEN |
| A010 | UTIL\_LOST | UTILITY LOST, ON GENERATOR | W |   |   | 0 | 0 | 1 | PWR |
| A011 | GEN\_FTS | GENERATOR FAILED TO START | F | 10 | s | 10 | 1 | 1 | PWR |
| A012 | GEN\_FUEL | GENERATOR FUEL LOW | W | 50 | % | 30 | 0 | 1 | PWR |
| A021 | G1\_TMO | GATE G1 TIMEOUT | F | 20 | s | 20 | 1 | 1 | GATE |
| A022 | G2\_TMO | GATE G2 TIMEOUT | F | 20 | s | 20 | 1 | 1 | GATE |
| A023 | G3\_TMO | GATE G3 TIMEOUT | F | 20 | s | 20 | 1 | 1 | GATE |
| A024 | G4\_TMO | GATE G4 TIMEOUT | F | 20 | s | 20 | 1 | 1 | GATE |
| A025 | SPARE\_25 | SPARE |   |   |   | 0 | 0 | 0 | GATE |
| A030 | SIG\_FLT | TRAFFIC SIGNAL FAULT | W |   |   | 0 | 1 | 1 | GATE |
| A041 | SLN\_DRW\_TMO | LOCK N DRAW TIMEOUT | F | 12 | s | 12 | 1 | 1 | LOCK |
| A042 | SLN\_DRV\_TMO | LOCK N DRIVE TIMEOUT | F | 12 | s | 12 | 1 | 1 | LOCK |
| A043 | SLS\_DRW\_TMO | LOCK S DRAW TIMEOUT | F | 12 | s | 12 | 1 | 1 | LOCK |
| A044 | SLS\_DRV\_TMO | LOCK S DRIVE TIMEOUT | F | 12 | s | 12 | 1 | 1 | LOCK |
| A045 | SLN\_PX\_DIS | LOCK N SWITCHES DISAGREE | F | 1 | s | 1 | 1 | 1 | LOCK |
| A046 | SLS\_PX\_DIS | LOCK S SWITCHES DISAGREE | F | 1 | s | 1 | 1 | 1 | LOCK |
| A051 | BRW\_NREL | BRAKE W NOT RELEASED | F | 3 | s | 3 | 1 | 1 | BRK |
| A052 | BRE\_NREL | BRAKE E NOT RELEASED | F | 3 | s | 3 | 1 | 1 | BRK |
| A053 | BRW\_NSET | BRAKE W NOT SET | F | 3 | s | 3 | 1 | 1 | BRK |
| A054 | BRE\_NSET | BRAKE E NOT SET | F | 3 | s | 3 | 1 | 1 | BRK |
| A061 | VFD\_W1\_FLT | DRIVE W1 FAULT | F |   |   | 0 | 1 | 1 | DRV |
| A062 | VFD\_W2\_FLT | DRIVE W2 FAULT | F |   |   | 0 | 1 | 1 | DRV |
| A063 | VFD\_E1\_FLT | DRIVE E1 FAULT | F |   |   | 0 | 1 | 1 | DRV |
| A064 | VFD\_E2\_FLT | DRIVE E2 FAULT | F |   |   | 0 | 1 | 1 | DRV |
| A066 | VFDW\_COMM | DRIVE W COMM LOST | F | 2 | s | 2 | 1 | 1 | DRV |
| A067 | VFDE\_COMM | DRIVE E COMM LOST | F | 2 | s | 2 | 1 | 1 | DRV |
| A071 | SPW\_TMO | SPAN W TRAVEL TIMEOUT | F | 140 | s | 140 | 1 | 1 | SPAN |
| A072 | SPE\_TMO | SPAN E TRAVEL TIMEOUT | F | 140 | s | 140 | 1 | 1 | SPAN |
| A084 | SPW\_OT | SPAN W OVERTRAVEL | F | 76 | deg | 0 | 1 | 1 | SPAN |
| A085 | SPE\_OT | SPAN E OVERTRAVEL | F | 76 | deg | 0 | 1 | 1 | SPAN |
| A090 | BK\_ON | BYPASS KEY ON | E |   |   | 0 | 0 | 1 | GEN |
| A091 | NAV\_OUT | NAVIGATION LIGHT OUT | W |   |   | 0 | 0 | 1 | NAV |
| A092 | WIND\_HI | HIGH WIND | W | 35 | mph | 60 | 0 | 1 | NAV |
| A121 | ENCW\_FLT | ENCODER W FAULT | F | 0.5 | s | 0.5 | 1 | 1 | SPAN |
| A122 | ENCE\_FLT | ENCODER E FAULT | F | 0.5 | s | 0.5 | 1 | 1 | SPAN |
| A123 | ENCW\_FS\_DIS | ENCODER W / SEATED SWITCH DISAGREE | F | 1.0 | deg | 1 | 1 | 1 | SPAN |
| A124 | ENCE\_FS\_DIS | ENCODER E / SEATED SWITCH DISAGREE | F | 1.0 | deg | 1 | 1 | 1 | SPAN |
| A125 | SPW\_SOT | SPAN W SOFT OVERTRAVEL | F | 75.0 | deg | 0 | 1 | 1 | SPAN |
| A126 | SPE\_SOT | SPAN E SOFT OVERTRAVEL | F | 74.5 | deg | 0 | 1 | 1 | SPAN |
| A127 | LEAF\_DIFF | LEAF ANGLES DIFFER | W | 5.0 | deg | 2 | 0 | 1 | SPAN |
| A131 | ENC\_BYP\_ON | ENCODER BYPASS ON | E |   |   | 0 | 0 | 1 | SPAN |
| A140 | SPARE\_140 | SPARE |   |   |   | 0 | 0 | 0 | SPAN |
| A141 | SPARE\_141 | SPARE |   |   |   | 0 | 0 | 0 | SPAN |

## RE\_OTM-01\_markups\_from\_the\_floor.eml

[Open the file](inputs/RE_OTM-01_markups_from_the_floor.eml) · email, 2 KB

```
From: Russell Reyes <rreyes@bmbs-miami.com>
To: Tiffany Peters <tpeters@bmbs-miami.com>
Cc: Ravi Bell <rbell@bmbs-miami.com>
Date: Fri, 06 Feb 2026 15:22:10 -0500
Subject: RE: OTM-01 markups from the floor

Tiffany,

Here is what Guadalupe and I had penciled in the desk copy and the MCR copies. Section numbers are Rev 3.

2.6  The painted marks are still there and still good. Leave that paragraph.

2.7 and 5.6  Key box now holds four keys. Same box, same numbered seals.

4.2 and 4.3  With the new actuators the lock lights come on in about 7 seconds, so say 7. The pushbutton order has not changed at all.

5.1 and everywhere else it shows up  The after-hours number changed in October. It is 305-555-0177 now. 0142 goes nowhere.

5.5  I counted the hand crank on both locks. 85 turns for a full stroke. Same directions as before, counterclockwise draws. The lever is stiff, push it all the way to the stop.

6.4  For the inclinometer, use the machined pad on the north girder of each leaf, just channel-side of the trunnion. Zero it there with the leaf seated, then raise.

6.5  Nobody needs the clamp-on for this one any more. Read the amps off the Drives screen.

6.6  Still use the clamp-on at the starter for the lock motors. Actuator amps are not on the HMI.

6.7  On the lock actuators, unplug the proximity switch connector before you put 500 V on the leads. Plug it back and check the light after.

App. A  Please keep it to one page, it lives on a clipboard. Drop the dial row. Put in a seated and a full open row for HMI against inclinometer, with room to write both numbers.

App. C  Guadalupe Hicks is Lead Bridge Tender now, same phone as Brittany had. Brittany Bryant runs dispatch on weekdays, 305-555-0140. She should go on the list. Everybody else is the same.

The wind limit, the cooldown time, the UPS, the LED lights and the G3 arm all changed since Rev 3 too. They are in the work order list.

Russell
305-555-0123
```

## SCB-FIG-2-1\_Rev3\_Control\_Block\_Diagram.png

[Open the file](inputs/SCB-FIG-2-1_Rev3_Control_Block_Diagram.png) · picture, 141 KB

Picture, 1444 x 950 pixels (141 KB).

## SCB-FIG-2-2\_Rev3\_Span\_Position\_Points.png

[Open the file](inputs/SCB-FIG-2-2_Rev3_Span_Position_Points.png) · picture, 136 KB

Picture, 1444 x 874 pixels (136 KB).

## SCB-OTM-01\_Rev3\_Operation\_and\_Test\_Manual.docx

[Open the file](inputs/SCB-OTM-01_Rev3_Operation_and_Test_Manual.docx) · Word document, 303 KB

Biscayne Movable Bridge Services, Inc.

Miami, Florida

**Sabal Cut Causeway Bridge**

Operation and Test Manual

**Document SCB-OTM-01**

**Revision 3**

June 14, 2022

Sign-off

| **Role**         | **Name**                               | **Signature** | **Date** |
|------------------|----------------------------------------|---------------|----------|
| Prepared by      | R. Reyes, Senior Electrical Technician | signed        | 06/13/22 |
| Technical check  | R. Bell, Controls Engineer             | signed        | 06/14/22 |
| Approved for use | T. Peters, Bridge Operations Manager   | signed        | 06/14/22 |

Controlled copies: control house desk, west motor control room, east motor control room, shop library.

**Revision history**

| **Rev** | **Date** | **What changed**                                                                    | **Sections**                  |
|---------|----------|-------------------------------------------------------------------------------------|-------------------------------|
| 0       | 03/10/14 | First issue after electrical rehabilitation.                                        | All                           |
| 1       | 09/22/16 | Interlock bypass rules added. Contacts updated.                                     | 5.6, App. C                   |
| 2       | 05/07/19 | Alarm display AD-1 added. Generator test changed from no load to building load.     | 2.7, 6.8, 7                   |
| 3       | 06/14/22 | Motor SM-E2 replaced, new baselines. Wind limit added. Test form reissued as Rev C. | 5.7, 6.5, 6.7, App. A, App. B |

**Contents**

1 About this manual 3

1.1 Purpose 3

1.2 Related documents 3

1.3 Warnings, cautions and notes 3

1.4 Revising this manual 3

1.5 Abbreviations 4

2 System description 5

2.1 The bridge 5

2.2 Power 5

2.3 Span drives 5

2.4 Brakes 6

2.5 Span locks 6

2.6 Span position 6

2.7 PLC and control desk 7

2.8 Traffic signals and gates 7

2.9 Navigation lights, horn and radio 7

3 Settings 8

3.1 Span position 8

3.2 Span drives 8

3.3 Timers 8

3.4 Interlocks 9

4 Normal operation 10

4.1 Before every opening 10

4.2 Opening 10

4.3 Closing 10

4.4 If an opening is missed or cut short 10

4.5 Bridge log 10

5 Abnormal and emergency operation 11

5.1 Emergency stop 11

5.2 Loss of utility power 11

5.3 Drive fault and changing motors 11

5.4 Loss of span position 11

5.5 Moving a span lock by hand 11

5.6 Bypassing an interlock 12

5.7 High wind and hurricanes 12

6 Tests 13

6.1 Test schedule 13

6.2 Before you test 13

6.3 Emergency stop and interlocks 13

6.4 Span position switches 13

6.5 Motor current and run time 13

6.6 Span locks 14

6.7 Insulation resistance 14

6.8 Generator and transfer switch 15

7 Alarms 16

Appendix A Monthly test form 17

Appendix B System change and test log 18

Appendix C Contacts 18

#### 1 About this manual

##### 1.1 Purpose

This manual tells bridge tenders how to run the Sabal Cut Causeway Bridge and tells electrical technicians how to test it. It covers the electrical and control equipment. Structural inspection, lubrication and painting are covered elsewhere.

Sections 4, 5 and 7 are written for the tender on shift. Sections 3 and 6 are written for the electrical technician. Both should know Section 2.

##### 1.2 Related documents

Table 1-1 Related documents

| **Number** | **Title**                                | **Rev** |
|------------|------------------------------------------|---------|
| SCB-E-101  | Single line diagram, 480 V               | 4       |
| SCB-E-104  | Span drive power and control             | 4       |
| SCB-E-107  | Span lock power and control              | 2       |
| SCB-E-109  | Span position and limit switches         | 1       |
| SCB-E-112  | PLC-1 input and output list              | 6       |
| VM-014     | Halden 440V drive, vendor manual         | B       |
| VM-017     | Rotary cam limit switch, vendor manual   | A       |
| VM-021     | Lock gearmotor, vendor manual            | A       |
| VM-026     | Automatic transfer switch, vendor manual | C       |
| SWP-03     | Lockout and tagout                       | 7       |
| SWP-11     | Work over water                          | 3       |

##### 1.3 Warnings, cautions and notes

- **Warning**: a person can be hurt or killed.

- **Caution**: equipment can be damaged.

- **Note**: something that helps the work go right.

A warning or caution always comes before the step it applies to.

##### 1.4 Revising this manual

- Revision 0 up in whole numbers. The revision and date appear on the cover and in the footer of every page.

- Add a line to the revision history that says what changed and lists the sections.

- Mark each changed or new paragraph with a bar in the left margin. For a table or figure, put the bar beside its title. Take out the bars left from the revision before.

- Remove text that no longer applies. Do not strike it through.

- Keep section numbers as they are, because the test form and the work orders refer to them. A new subject goes at the end of its section.

- Alarm numbers, interlock numbers and timer numbers are never used twice. Take retired ones out of the table and leave the gap.

- When the contents of form SCB-F-12 change, the form takes the next letter. It must print on one page.

##### 1.5 Abbreviations

| **Short form** | **Meaning**                  | **Short form** | **Meaning**                       |
|----------------|------------------------------|----------------|-----------------------------------|
| ATS            | Automatic transfer switch    | MCR            | Motor control room (one per pier) |
| BK             | Bypass keyswitch             | OT             | Open overtravel plunger switch    |
| FS             | Fully seated plunger switch  | PLC            | Programmable logic controller     |
| LOTO           | Lockout and tagout           | RCLS           | Rotary cam limit switch           |
| MB, MCB        | Motor brake, machinery brake | VFD            | Variable frequency drive          |

#### 2 System description

##### 2.1 The bridge

The Sabal Cut Causeway Bridge is a double-leaf trunnion bascule. The road runs east and west. The navigation channel runs north and south. The two leaves are called West and East, and they meet at mid-channel, where two span locks tie them together. The control house stands on the west pier. Each pier has a motor control room (MCR) below road level.

##### 2.2 Power

The bridge takes 480 V, three-phase utility service at the west pier. A 150 kW diesel generator and an automatic transfer switch (ATS) carry the whole bridge if the utility fails. The ATS starts the generator on its own, transfers the load within 10 seconds, and returns to the utility after the utility has been good for 30 minutes. After retransfer the generator runs unloaded for 10 minutes to cool, then stops.

##### 2.3 Span drives

Each leaf has two 40 hp, 460 V, 1,175 rpm span motors on a common gearbox. One motor moves the leaf while the other turns with it, unpowered. The motors take turns: motor 1 in odd months, motor 2 in even months.

Each motor has its own Halden 440V drive in the MCR on that pier. The motor in use is chosen at selector switch SS-W in the west MCR and SS-E in the east MCR. Braking energy from a closing leaf goes to resistor banks on the MCR roof.

| **WARNING.** The drives hold a dangerous voltage after power is removed. Wait 5 minutes after opening the drive disconnect, then prove the DC bus dead with a meter before touching any terminal. |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

Figure 2-1 Control system block diagram

(picture)

##### 2.4 Brakes

Each motor has a spring-set motor brake (MB-W1, MB-W2, MB-E1, MB-E2) and each gearbox has a machinery brake (MCB-W, MCB-E). The brakes release when the drive has proved torque and set when the leaf stops or power fails. Each brake has a switch for released and a switch for set. All brakes on a leaf must show released before the leaf moves.

##### 2.5 Span locks

Two lock bars, SL-N and SL-S, are carried on the tip of the west leaf and slide into sockets on the east leaf. Each bar is moved by a 3 hp gearmotor through a crank arm. Lever-arm limit switches show drawn and driven. A normal stroke takes about 9 seconds. Each lock has a hand crank for use when the motor will not run (Section 5.5). Taking the crank from its clip opens a switch that stops the lock motor from starting.

##### 2.6 Span position

A rotary cam limit switch on each trunnion shaft (RCLS-W and RCLS-E) tells the PLC where the leaf is. Each cam closes a contact at one angle. The near closed and near open cams slow the leaf to creep speed, and the full open cam stops it. The PLC knows only which cam was passed last. It does not know the angle between cams.

A transmitter on the same shaft turns the position dials PD-W and PD-E on the control desk. The dials are for the tender to look at and have no control function.

Two plunger switches on each leaf are separate from the cams. The fully seated switch (FS) proves the leaf is down on its live load shoes. The open overtravel switch (OT) is at 76° and is wired straight into the drive enable circuit. Figure 2-2 shows the points and Table 3-1 gives the settings.

Figure 2-2 Span position points

(picture)

Degree marks are painted on each rack at every 10° and at full open, with a pointer on the pier. They can be read from the pier walkway.

##### 2.7 PLC and control desk

PLC-1 in the control house runs the bridge. It reads remote racks RIO-W and RIO-E over the bridge network. The program in service is SCB_MAIN v3.4. A 1.5 kVA uninterruptible supply (UPS) carries the PLC, the desk and the radio for about 20 minutes.

The control desk has these controls:

- Pushbuttons for signals, gates (LOWER, RAISE), locks (DRAW, DRIVE), and span (RAISE, LOWER, STOP). Each is pressed once. The span buttons move both leaves together unless the leaf switch is turned to WEST or EAST.

- The EMERGENCY STOP mushroom button.

- Indicator lights for gates, locks, brakes and fully seated.

- Position dials PD-W and PD-E.

- Alarm display AD-1, a text display that shows one alarm at a time with an ACK button.

- Bypass keyswitches BK-1 (gates), BK-2 (locks) and BK-3 (fully seated). The keys hang in the sealed key box. See Section 5.6.

##### 2.8 Traffic signals and gates

Traffic signals TS-1 (west approach) and TS-2 (east approach) hold road traffic. Four gates close the road: G1 and G2 on the west approach, G3 and G4 on the east approach. All four gates have 32 ft aluminum arms with red lights. A gate arm that is struck will break at the shear bolts.

##### 2.9 Navigation lights, horn and radio

Red channel lights show on the leaf tips when the leaves are down. They change to green when both leaves are fully open. The fender lights are red and are on from dusk to dawn. All navigation lights use 60 W rough-service incandescent lamps in pairs, so one failed lamp does not darken a light. The air horn is worked from the desk. The marine radio stays on VHF channel 9, with channel 16 for distress.

#### 3 Settings

These are the settings the equipment is left at. Do not change one without a work order approved by the Controls Engineer.

##### 3.1 Span position

Table 3-1 Span position settings

| **Point**    | **Device**        | **West leaf** | **East leaf** | **What happens**                                    |
|--------------|-------------------|---------------|---------------|-----------------------------------------------------|
| Fully seated | FS plunger switch | 0°            | 0°            | Proves the leaf is down. Allows the locks to drive. |
| Near closed  | RCLS cam 2        | 6°            | 6°            | Closing: leaf slows to creep speed.                 |
| Near open    | RCLS cam 4        | 66°           | 66°           | Opening: leaf slows to creep speed.                 |
| Full open    | RCLS cam 5        | 74°           | 74°           | Leaf stops and brakes set. Channel lights go green. |
| Overtravel   | OT plunger switch | 76°           | 76°           | Drops the drive enable. Brakes set.                 |

Cams 1, 3 and 6 are spare. Cam setting tolerance is ±1°.

##### 3.2 Span drives

Table 3-2 Drive settings, all four drives

| **Setting**                                 | **Value**                                                    |
|---------------------------------------------|--------------------------------------------------------------|
| Full speed                                  | 60.0 Hz, 1,175 rpm at the motor, 1.0° per second at the leaf |
| Creep speed                                 | 20% of full speed (12.0 Hz)                                  |
| Acceleration time, zero to full speed       | 5.0 s                                                        |
| Deceleration time, full speed to zero       | 5.0 s                                                        |
| Motor full load current                     | 49.0 A                                                       |
| Current limit                               | 150%                                                         |
| Seating torque, held after FS makes         | 50% for 2 s                                                  |
| DC bus discharge wait                       | 5 minutes                                                    |
| Nominal opening time, start to full open    | 99 s                                                         |
| Nominal closing time, start to fully seated | 91 s                                                         |

Nominal times are the average of the acceptance runs for both leaves, to the whole second.

##### 3.3 Timers

Table 3-3 Timers

| **No.** | **Timer**                            | **Setting** | **Where set** |
|---------|--------------------------------------|-------------|---------------|
| T-1     | Signals red before gates can lower   | 10 s        | PLC           |
| T-2     | Gate travel timeout                  | 20 s        | PLC           |
| T-3     | Lock travel timeout                  | 15 s        | PLC           |
| T-4     | Brake release timeout                | 3 s         | PLC           |
| T-5     | Span travel timeout                  | 130 s       | PLC           |
| T-6     | Utility failure to generator on load | 10 s        | ATS           |
| T-7     | Utility good before return           | 30 min      | ATS           |
| T-8     | Generator cooldown                   | 10 min      | ATS           |

##### 3.4 Interlocks

Table 3-4 Interlocks

| **No.** | **This action**  | **Needs**                        | **Bypass** |
|---------|------------------|----------------------------------|------------|
| I-1     | Lower gates      | Signals red for the T-1 time     | None       |
| I-2     | Draw locks       | All four gates down              | BK-1       |
| I-3     | Raise span       | Both locks drawn                 | BK-2       |
| I-4     | Move a leaf      | All brakes on that leaf released | None       |
| I-5     | Drive locks      | Both leaves fully seated         | BK-3       |
| I-6     | Raise gates      | Both locks driven                | BK-2       |
| I-7     | Signals to green | All four gates up                | BK-1       |

#### 4 Normal operation

##### 4.1 Before every opening

1.  Look at alarm display AD-1. If it shows a fault, go to Section 7 before you go further.

2.  Check that position dials PD-W and PD-E both read 0°.

3.  Check the wind reading. See Section 5.7 for limits.

4.  Answer the vessel on VHF channel 9 and confirm its height and direction.

5.  Look at the road and both walkways on the cameras and from the window.

| **WARNING.** Do not start an opening until you have seen that the walkways on both leaves are clear. People stop on the leaves to fish and take pictures. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------|

##### 4.2 Opening

1.  Press **SIGNALS RED**. The flashers start. Wait for the 10-second timer.

2.  When traffic has stopped, press **GATES LOWER**. Watch each arm down. All four GATE DOWN lights come on.

3.  Look again at both leaves and walkways.

4.  Press **LOCKS DRAW**. The LOCK DRAWN lights come on in about 9 seconds.

5.  Sound the horn, one long and one short.

6.  Press **SPAN RAISE**. The brakes release and both leaves start up.

7.  Watch the position dials. The leaves slow at 66° and stop at 74°. A normal opening takes about 99 seconds.

8.  Check that the channel lights are green, then tell the vessel it can pass.

To hold the leaves at any angle, press **SPAN STOP**. Press **SPAN RAISE** or **SPAN LOWER** to go on.

##### 4.3 Closing

| **WARNING.** Keep your eyes on the channel while the leaves come down. Stop the span at once if a vessel moves back toward the opening. |
|-----------------------------------------------------------------------------------------------------------------------------------------|

1.  See that the vessel and anything in tow are clear of both leaves.

2.  Sound the horn, one long and one short.

3.  Press **SPAN LOWER**.

4.  Watch the position dials. The leaves slow at 6° and creep down to the shoes. A normal closing takes about 91 seconds.

5.  Check that both FULLY SEATED lights are on.

6.  Press **LOCKS DRIVE**. The LOCK DRIVEN lights come on in about 9 seconds.

7.  Press **GATES RAISE**. Watch each arm up.

8.  Press **SIGNALS GREEN**.

##### 4.4 If an opening is missed or cut short

If a leaf stops and no alarm shows, press **SPAN STOP**, wait 5 seconds and try once more. If it stops again, hold traffic, leave the gates down and call the on-call electrician.

##### 4.5 Bridge log

Write every opening in the bridge log: date, time gates down, time gates up, vessel name, wind, and tender initials. Write every alarm with its number and what you did. At shift change the two tenders read the open alarms together and both initial the log.

#### 5 Abnormal and emergency operation

##### 5.1 Emergency stop

Press EMERGENCY STOP if a person, vehicle or vessel is in danger. Both leaves stop and all brakes set. The gates and signals stay as they are.

1.  Keep road traffic stopped and warn vessels on VHF channel 9.

2.  Clear the danger.

3.  Pull the button out. Press **ACK** on alarm display AD-1.

4.  Go on with SPAN RAISE or SPAN LOWER.

If someone is hurt, call 911 first, then the BMBS after-hours line at 305-555-0142.

##### 5.2 Loss of utility power

The brakes set and the leaves stop where they are. The generator starts and takes the load within 10 seconds. Alarm A010 shows. Press **ACK**, then go on with the opening or closing. Finish the opening under way. Do not start another until you have looked at the fuel level.

If the generator does not start, alarm A011 shows. Hold traffic and call the on-call electrician. The PLC, desk and radio stay up on the UPS for about 20 minutes.

When the utility has been good for 30 minutes the ATS returns the load. The generator runs on for 10 minutes to cool. This is normal.

##### 5.3 Drive fault and changing motors

A drive fault (A061 to A064) stops the leaf and sets its brakes.

1.  Hold traffic. Press **SPAN STOP**.

2.  Go to the MCR on the pier with the fault. Write down the code on the drive keypad.

3.  Press **STOP/RESET** on the keypad one time.

4.  Go back to the desk and try the move again.

5.  If the fault comes back, turn selector switch SS-W or SS-E in the MCR to the other motor. The leaf must be stopped with its brakes set.

6.  Finish the move with the other motor and call the on-call electrician.


… (the rest is in the original file)

## SCB\_work\_orders\_2022-06\_to\_2026-02.csv

[Open the file](inputs/SCB_work_orders_2022-06_to_2026-02.csv) · CSV table, 3 KB

| WO\_NO | OPENED | COMPLETED | TYPE | EQUIPMENT | DESCRIPTION | BY | HOURS |
|---|---|---|---|---|---|---|---|
| WO-22-0466 | 06/28/22 | 06/28/22 | PM | SCB-F-12 | Monthly test, June. All pass. | R. Reyes | 5.0 |
| WO-22-0702 | 09/12/22 | 09/13/22 | PM | Motors | Insulation resistance test, span and lock motors. All above limits. | R. Reyes | 7.5 |
| WO-22-0739 | 09/26/22 | 09/30/22 | STORM | Bridge | Storm lockdown and restart. Breakers tripped and reset per Section 5.7. | R. Reyes | 14.0 |
| WO-22-0915 | 11/30/22 | 12/02/22 | REPAIR | Gate G1 | GATE DOWN limit switch failed. Replaced with same part. | G. Thomas | 3.0 |
| WO-23-0118 | 02/13/23 | 03/09/23 | PROJECT | Navigation lights | All incandescent channel and fender light fixtures replaced with sealed LED units, 120 V. Each unit has two LED circuits. No lamps to change, replace the whole unit. Lamp-out relay re-ranged. | G. Thomas | 31.0 |
| WO-23-0290 | 04/18/23 | 04/18/23 | PM | PLC-1 | PLC battery replaced, program backed up. | G. Thomas | 1.5 |
| WO-23-0412 | 05/30/23 | 06/06/23 | CHANGE | ATS | Generator cooldown reset from 10 min to 5 min at the ATS controller, as the generator maker advises for this size. Tested on transfer. | R. Reyes | 2.0 |
| WO-23-0655 | 08/22/23 | 08/22/23 | REPAIR | Air horn | Solenoid cleaned, horn tested. | R. Reyes | 1.0 |
| WO-23-0877 | 10/16/23 | 11/14/23 | CHANGE | UPS | 1.5 kVA UPS replaced with 3 kVA unit. Load test: PLC, desk and radio ran 46 min. Use 45 min. | G. Thomas | 6.0 |
| WO-24-0041 | 01/17/24 | 01/18/24 | REPAIR | MCB-E | Released switch adjusted after A052. Retest OK. | R. Reyes | 2.5 |
| WO-24-0277 | 04/02/24 | 04/11/24 | CHANGE | Gate G3 | Arm struck by truck. 32 ft aluminum arm no longer stocked. Fitted 32 ft fiberglass arm with LED lights, counterweight reset, travel time 11 s. G1, G2 and G4 stay aluminum. | R. Reyes | 9.0 |
| WO-24-0388 | 05/21/24 | 05/21/24 | PM | SCB-F-12 | Monthly test, May. All pass. | R. Reyes | 5.0 |
| WO-24-0603 | 08/06/24 | 08/07/24 | REPAIR | Marine radio | VHF base radio failed. Replaced with same model. | G. Thomas | 1.5 |
| WO-24-0719 | 09/17/24 | 09/18/24 | PM | Motors | Insulation resistance test, span and lock motors. All above limits. | R. Reyes | 7.0 |
| WO-24-0866 | 11/12/24 | 11/12/24 | REPAIR | Cameras | East walkway camera lens cleaned and re-aimed. | G. Thomas | 1.0 |
| WO-25-0093 | 02/04/25 | 02/20/25 | CHANGE | Wind alarm A092 | Wind alarm and no-opening limit lowered from 40 to 35 mph, held for 60 s, at the County's request. PLC program v3.5. | R. Bell | 3.5 |
| WO-25-0214 | 03/25/25 | 03/26/25 | PM | Motors | Insulation resistance test, span and lock motors. All above limits. | R. Reyes | 7.0 |
| WO-25-0371 | 05/20/25 | 05/20/25 | PM | Generator | Annual service: oil, filters, coolant, belts. By vendor. | R. Reyes | 4.0 |
| WO-25-0540 | 07/15/25 | 07/16/25 | REPAIR | RCLS-E | Cam 4 slipping again. Reset to 66. Third time since 2023. See CM-25-03. | R. Reyes | 4.5 |
| WO-25-0698 | 09/09/25 | 09/10/25 | PM | Motors | Insulation resistance test, span and lock motors. All above limits. | R. Reyes | 7.0 |
| WO-25-1102 | 12/16/25 | 12/16/25 | PM | SCB-F-12 | Monthly test, December. All pass. Last one on cam switches. | R. Reyes | 5.0 |
| WO-25-1188 | 11/10/25 | 01/26/26 | PROJECT | CM-25-03 | Install span position encoders, four span drives, two lock actuators, HMI-1 and bypass key BK-4. PLC program v4.1. See CM-25-03 completion summary. | R. Bell / R. Reyes | 412.0 |
| WO-26-0071 | 01/12/26 | 01/28/26 | TEST | CM-25-03 | Site acceptance test, 2 days. Passed. New baselines taken. Results in CM-25-03 as-left workbook. | R. Reyes / G. Thomas | 34.0 |
| WO-26-0140 | 02/03/26 | 02/04/26 | REPAIR | Gate G4 | Arm light cable chafed. Cable replaced, same part. | R. Reyes | 2.0 |
