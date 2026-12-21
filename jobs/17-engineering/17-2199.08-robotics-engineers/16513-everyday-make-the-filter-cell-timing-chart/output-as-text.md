# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EC-2614-TC-01\_timing\_chart\_revA.pdf

[Open the file](output/EC-2614-TC-01_timing_chart_revA.pdf) · PDF, 60 KB

```
EC-2614  TIMING CHART
One steady-state cycle, good parts, all stations loaded.   Cycle time 18.93 s
Stn Device
Description
High / low
ROBOT
RB1
6-axis robot, LR Mate 200iD/7L
GR1
Gripper 1: body in, tested assy out
GR2
Gripper 2: untested assy to ST40
ST10 BODY INFEED
RDY10
ST10 ready for robot
ZC10
Robot clear of ST10
CY11
Separator pin
PE13
Body passing separator
PE12
Body at end stop
CY12
Locator
ST20 CAP FEED
CY21
Cap shuttle
PX22
Cap in shuttle
CY25
Cap P&P, horizontal
CY26
Cap P&P, vertical
GR27
Cap P&P gripper
ST30 CAP + TORQUE
RDY30
ST30 ready for robot
ZC30
Robot clear of ST30
PX32
Body seated in nest
CY31
Body clamp
CY35
Nutrunner slide
NR36
DC nutrunner, cap drive
ST40 LEAK TEST
RDY40
ST40 ready for robot
ZC40
Robot clear of ST40
PX44
Assembly in nest
CY41
Hold-down
CY42
Seal plug, inlet
CY43
Seal plug, outlet
LT45
Pressure decay leak tester, program 03
ST50
SH51
Enclosure shutter
LM50
Fiber laser marker
ST60 OUT
RDY60
ST60 ready for robot
ZC60
Robot clear of ST60
CV60
Outfeed belt, one index
1. Time zero is R1, GR1 starts to close on the body at P10. Time in seconds. A line still running at cycle end picks up at the left edge (LT45 STABILIZE).
ELDER CREEK AUTOMATION   Sacramento, CA
2. Line low = home state in the device list, high = the other state (named at left). Ramps are strokes. Sensors and bits: low = off, high = on. RB1: high = moving. Blue = actuators, green = sensors, orange = RDY / ZC bits.
TIMING CHART - FILTER HOUSING ASSY & LEAK TEST CELL
3. Small gray numbers are event numbers in the event list, EC-2614-TC-01 workbook. LT45 phase 13.15 to 13.35 is COUPLING WAIT.
Customer: Cache Slough Irrigation Products
Dwg: EC-2614-TC-01
4. From EC-2614-SO-01 rev C, EC-2614-DL-01 rev B, robot sim export 5/13/2026, leak tester program 03 printout 5/12/2026. Reject cycle not charted.
Job: EC-2614     Drawn: L. Carter     Date: 5/18/2026
Rev A  First issue     Sht 1 of 1
moving
stopped
closed
open
closed
open
on
off
on
off
ret, down
ext, up
on
off
on
off
ext
ret
ret, at track
ext, at pick
on
off
ext, ST30
ret, ST20
ext, down
ret, up
open
closed
on
off
on
off
on
off
ext, clamped
ret
ext, down
ret, up
running
stopped
on
off
on
off
on
off
ext, down
ret, up
ext
ret
ext
ret
testing
idle
ext, open
ret, closed
marking
idle
on
off
on
off
running
stopped
18.93 = 0.00
18.93
0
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
11
12
13
14
15
16
17
18
0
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
11
12
13
14
15
16
17
18
35
18
85
72
70
 
STABILIZE
 
DUMP
TEST
STABILIZE
FILL
waits for RDY40
2.47 s
R28 down to P10
R27 A60 to A10
R26 up to A60
R24 down to P60
R23 P50 to A60
R21 A40 to P50
R20 up to A40
R17 down to P40
R16 swap to GR2
R16 up to A40
R14 down to P40
R13 A30 to A40
R12 up to A30
R9 down to P30
R8 swap to GR1
R8 up to A30
R5 down to P30
R4 A10 to A30
R3 up to A10
86
76
34
12
88
83
80
78
74
66
62
58
57
55
51
31
28
24
23
20
14
7
3
1
84
81
77
89
82
73
75
71
69
42
68
41
67
46
59
56
64
50
65
49
47
61
40
27
17
25
21
29
13
63
30
43
36
45
39
37
33
38
32
53
44
54
48
19
2
16
4
10
9
11
8
87
5
22
6
60
15
79
52
26
```

## EC-2614-TC-01\_timing\_chart\_revA.xlsx

[Open the file](output/EC-2614-TC-01_timing_chart_revA.xlsx) · Excel workbook, 56 KB

**Sheet: Timing Chart**

| EC-2614  TIMING CHART |   |   |   | One steady-state cycle, good parts, all stations loaded.   Cycle time 18.93 s |   |   |
|---|---|---|---|---|---|---|
| Stn | Device | Description | High / low |   |   |   |
| ROBOT | RB1 | 6-axis robot, LR Mate 200iD/7L | moving<br>stopped |   |   |   |
|   | GR1 | Gripper 1: body in, tested assy out | closed<br>open |   |   |   |
|   | GR2 | Gripper 2: untested assy to ST40 | closed<br>open |   |   |   |
| ST10 BODY INFEED | RDY10 | ST10 ready for robot | on<br>off |   |   |   |
|   | ZC10 | Robot clear of ST10 | on<br>off |   |   |   |
|   | CY11 | Separator pin | ret, down<br>ext, up |   |   |   |
|   | PE13 | Body passing separator | on<br>off |   |   |   |
|   | PE12 | Body at end stop | on<br>off |   |   |   |
|   | CY12 | Locator | ext<br>ret |   |   |   |
| ST20 CAP FEED | CY21 | Cap shuttle | ret, at track<br>ext, at pick |   |   |   |
|   | PX22 | Cap in shuttle | on<br>off |   |   |   |
|   | CY25 | Cap P&amp;P, horizontal | ext, ST30<br>ret, ST20 |   |   |   |
|   | CY26 | Cap P&amp;P, vertical | ext, down<br>ret, up |   |   |   |
|   | GR27 | Cap P&amp;P gripper | open<br>closed |   |   |   |
| ST30 CAP + TORQUE | RDY30 | ST30 ready for robot | on<br>off |   |   |   |
|   | ZC30 | Robot clear of ST30 | on<br>off |   |   |   |
|   | PX32 | Body seated in nest | on<br>off |   |   |   |
|   | CY31 | Body clamp | ext, clamped<br>ret |   |   |   |
|   | CY35 | Nutrunner slide | ext, down<br>ret, up |   |   |   |
|   | NR36 | DC nutrunner, cap drive | running<br>stopped |   |   |   |
| ST40 LEAK TEST | RDY40 | ST40 ready for robot | on<br>off |   |   |   |
|   | ZC40 | Robot clear of ST40 | on<br>off |   |   |   |
|   | PX44 | Assembly in nest | on<br>off |   |   |   |
|   | CY41 | Hold-down | ext, down<br>ret, up |   |   |   |
|   | CY42 | Seal plug, inlet | ext<br>ret |   |   |   |
|   | CY43 | Seal plug, outlet | ext<br>ret |   |   |   |
|   | LT45 | Pressure decay leak tester, program 03 | testing<br>idle |   |   |   |
| ST50 | SH51 | Enclosure shutter | ext, open<br>ret, closed |   |   |   |
|   | LM50 | Fiber laser marker | marking<br>idle |   |   |   |
| ST60 OUT | RDY60 | ST60 ready for robot | on<br>off |   |   |   |
|   | ZC60 | Robot clear of ST60 | on<br>off |   |   |   |
|   | CV60 | Outfeed belt, one index | running<br>stopped |   |   |   |
| 1. Time zero is R1, GR1 starts to close on the body at P10. Time in seconds. A line still running at cycle end picks up at the left edge (LT45 STABILIZE). |   |   |   |   | ELDER CREEK AUTOMATION   Sacramento, CA |   |
| 2. Line low = home state in the device list, high = the other state (named at left). Ramps are strokes. Sensors and bits: low = off, high = on. RB1: high = moving. Blue = actuators, green = sensors, orange = RDY / ZC bits. |   |   |   |   | TIMING CHART - FILTER HOUSING ASSY &amp; LEAK TEST CELL |   |
| 3. Small gray numbers are event numbers in the event list, EC-2614-TC-01 workbook. LT45 phase 13.15 to 13.35 is COUPLING WAIT. |   |   |   |   | Customer: Cache Slough Irrigation Products | Dwg: EC-2614-TC-01 |
| 4. From EC-2614-SO-01 rev C, EC-2614-DL-01 rev B, robot sim export 5/13/2026, leak tester program 03 printout 5/12/2026. Reject cycle not charted. |   |   |   |   | Job: EC-2614     Drawn: L. Carter     Date: 5/18/2026 | Rev A  First issue     Sht 1 of 1 |

(1 chart on this sheet)

**Sheet: Event List**

| Event list |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| EC-2614-TC-01  rev A  5/18/2026   Job EC-2614   Filter Housing Assembly &amp; Leak Test Cell   Cache Slough Irrigation Products |   |   |   |   |   |   |   |   |
| One steady-state cycle, good parts, all stations loaded. Time zero = R1, GR1 starts to close at P10. Seconds. Start and end are on the chart clock. |   |   |   |   |   |   |   |   |
| Cycle time (s) |   | 18.93 |   |   |   |   |   |   |
| Event no. | Device | Action | What starts it | Start | Duration | End | SO-01 step | Note |
| 1 | GR1 | Closes on body at P10 | RB1 at P10 (time zero) | 0 | 0.25 | 0.25 | R1 |   |
| 2 | CY12 | Retracts | GR1 closed | 0.25 | 0.25 | 0.5 | R2 |   |
| 3 | RB1 | Lifts to A10 with body | CY12 retracted | 0.5 | 0.46 | 0.96 | R3 |   |
| 4 | PE12 | Goes off | RB1 starts to lift body (R3) | 0.5 | 0 | 0.5 | Sec. 5 |   |
| 5 | ZC10 | Comes on | RB1 back at A10 | 0.96 | 0 | 0.96 | Sec. 3 |   |
| 6 | RDY10 | Goes off | ZC10 on | 0.96 | 0 | 0.96 | Sec. 3 |   |
| 7 | RB1 | Moves A10 to A30, GR2 comes round | RB1 at A10 | 0.96 | 1.12 | 2.08 | R4 |   |
| 8 | CY11 | Retracts, pin drops | ZC10 on after the pick | 0.96 | 0.2 | 1.16 | 10.1 |   |
| 9 | PE13 | Comes on, body passing | 0.10 s after CY11 retracted | 1.26 | 0 | 1.26 | 10.2 |   |
| 10 | PE13 | Goes off, body past | PE13 on for 0.40 s | 1.66 | 0 | 1.66 | 10.2 |   |
| 11 | CY11 | Extends, pin up | PE13 off | 1.66 | 0.2 | 1.86 | 10.3 |   |
| 12 | RB1 | At A30, asks for zone, gets grant | RB1 at A30 (RDY30 already on) | 2.08 | 0.1 | 2.18 | R5 |   |
| 13 | ZC30 | Goes off | ST30 grant: 0.10 s after RB1 at A30 with RDY30 on | 2.18 | 0 | 2.18 | Sec. 3 |   |
| 14 | RB1 | Down to P30, GR2 empty | ST30 grant | 2.18 | 0.48 | 2.66 | R5 |   |
| 15 | GR2 | Closes on capped assembly | RB1 at P30 | 2.66 | 0.25 | 2.91 | R6 |   |
| 16 | PE12 | Comes on, body at end stop | 1.60 s after CY11 retracted | 2.76 | 0 | 2.76 | 10.4 |   |
| 17 | CY31 | Retracts, unclamps | GR2 closed | 2.91 | 0.3 | 3.21 | R7 |   |
| 18 | LT45 | TEST, PASS/FAIL set at end | Stabilize done | 2.92 | 3.5 | 6.42 | 40.3 |   |
| 19 | CY12 | Extends on body | PE12 on for 0.20 s | 2.96 | 0.3 | 3.26 | 10.5 |   |
| 20 | RB1 | Up to A30 with assembly | CY31 retracted | 3.21 | 0.44 | 3.65 | R8 |   |
| 21 | PX32 | Goes off | RB1 starts to lift assembly (R8) | 3.21 | 0 | 3.21 | Sec. 5 |   |
| 22 | RDY10 | Comes on | CY12 extended on a body | 3.26 | 0 | 3.26 | Sec. 3 |   |
| 23 | RB1 | Swaps GR2 to GR1 at A30 | RB1 at A30 | 3.65 | 0.62 | 4.27 | R8 |   |
| 24 | RB1 | Down to P30 with body | Swap done | 4.27 | 0.52 | 4.79 | R9 |   |
| 25 | PX32 | Comes on, body in nest | RB1 at P30 | 4.79 | 0 | 4.79 | R10 |   |
| 26 | GR1 | Opens, body in ST30 nest | RB1 at P30 | 4.79 | 0.2 | 4.99 | R10 |   |
| 27 | CY31 | Extends, clamps | GR1 open | 4.99 | 0.3 | 5.29 | R11 |   |
| 28 | RB1 | Up to A30, empty | GR1 open | 4.99 | 0.42 | 5.41 | R12 |   |
| 29 | ZC30 | Comes on | RB1 back at A30 with GR1 empty | 5.41 | 0 | 5.41 | Sec. 3 |   |
| 30 | RDY30 | Goes off | ZC30 on | 5.41 | 0 | 5.41 | Sec. 3 |   |
| 31 | RB1 | Moves A30 to A40, on GR1 | RB1 at A30 | 5.41 | 0.94 | 6.35 | R13 |   |
| 32 | CY25 | Extends over ST30 with cap | ZC30 on and CY31 extended | 5.41 | 0.65 | 6.06 | 20.1 |   |
| 33 | CY26 | Extends, cap down to body | CY25 extended | 6.06 | 0.4 | 6.46 | 20.2 |   |
| 34 | RB1 | At A40, waits for zone, gets grant | RB1 at A40; grant is 0.10 s after RDY40 on | 6.35 | 2.57 | 8.92 | R14 |   |
| 35 | LT45 | DUMP, end of cycle set at end | Test done | 6.42 | 1.5 | 7.92 | 40.3 |   |
| 36 | GR27 | Opens, cap placed | CY26 extended | 6.46 | 0.2 | 6.66 | 20.2 |   |
| 37 | CY26 | Retracts, up | GR27 open | 6.66 | 0.4 | 7.06 | 20.2 |   |
| 38 | CY25 | Retracts to ST20 | CY26 retracted | 7.06 | 0.65 | 7.71 | 20.2 |   |
| 39 | CY26 | Extends, down to next cap | CY25 retracted | 7.71 | 0.4 | 8.11 | 20.3 |   |
| 40 | CY35 | Extends, nutrunner down | CY25 retracted after placing cap | 7.71 | 0.7 | 8.41 | 30.1 |   |
| 41 | CY42 | Retracts | LT45 end of cycle | 7.92 | 0.3 | 8.22 | 40.4 |   |
| 42 | CY43 | Retracts | LT45 end of cycle | 7.92 | 0.4 | 8.32 | 40.4 |   |
| 43 | GR27 | Closes on next cap | CY26 extended | 8.11 | 0.2 | 8.31 | 20.3 |   |
| 44 | PX22 | Goes off | CY26 starts up with cap (20.3) | 8.31 | 0 | 8.31 | Sec. 5 |   |
| 45 | CY26 | Retracts, up with cap, P&amp;P waits | GR27 closed | 8.31 | 0.4 | 8.71 | 20.3 |   |
| 46 | CY41 | Retracts, hold-down up | CY42 and CY43 both retracted | 8.32 | 0.5 | 8.82 | 40.5 |   |
| 47 | NR36 | Runs to OK | CY35 extended | 8.41 | 3.1 | 11.51 | 30.2 |   |
| 48 | CY21 | Retracts to track | CY26 up with cap | 8.71 | 0.35 | 9.06 | 20.4 |   |
| 49 | RDY40 | Comes on | LT45 end of cycle, CY42/43 retracted, CY41 retracted | 8.82 | 0 | 8.82 | Sec. 3 |   |
| 50 | ZC40 | Goes off | ST40 grant: 0.10 s after RDY40 on | 8.92 | 0 | 8.92 | Sec. 3 |   |
| 51 | RB1 | Down to P40, GR1 empty | ST40 grant | 8.92 | 0.56 | 9.48 | R14 |   |
| 52 | GR1 | Closes on tested assembly | RB1 at P40 | 9.48 | 0.25 | 9.73 | R15 |   |
| 53 | PX22 | Comes on, cap in shuttle | 0.50 s after CY21 retracted | 9.56 | 0 | 9.56 | 20.5 |   |
| 54 | CY21 | Extends to pick position | PX22 on | 9.56 | 0.35 | 9.91 | 20.6 |   |
| 55 | RB1 | Up to A40 with tested assembly | GR1 closed | 9.73 | 0.52 | 10.25 | R16 |   |

… (34 more rows in the original file)

**Sheet: Cycle Time**

| Cycle time |   |   |   |   |   |
|---|---|---|---|---|---|
| EC-2614-TC-01  rev A  5/18/2026   Job EC-2614   Filter Housing Assembly &amp; Leak Test Cell   Cache Slough Irrigation Products |   |   |   |   |   |
| Cycle time, R1 to R1 (s) |   | 18.93 |   |   |   |
| Good parts per hour |   | 190.174 |   |   |   |
| ST40 loop (s) |   | 18.93 |   |   |   |
| Robot loop, no waiting (s) |   | 16.46 |   |   |   |
| Robot waits at A40 for RDY40 (s) |   | 2.47 |   |   |   |
| Pace is set by |   | ST40 leak test |   |   |   |
| ST40 loop: one leak test to the next |   |   | Robot loop: R1 to R1 with no waiting |   |   |
| Step | What | Time (s) | Step | What | Time (s) |
| R14 | ZC40 grant after RDY40 | 0.1 | R1 | GR1 close | 0.25 |
| R14 | RB1 down to P40, empty | 0.56 | R2 | CY12 retract | 0.25 |
| R15 | GR1 closes on tested assembly | 0.25 | R3 | P10 to A10, with body | 0.46 |
| R16 | RB1 up to A40 | 0.52 | R4 | A10 to A30 | 1.12 |
| R16 | Swap GR1 to GR2 | 0.62 | R5 | Zone grant, after arrival or RDY on | 0.1 |
| R17 | RB1 down with untested assembly | 0.6 | R5 | A30 to P30, GR2 empty | 0.48 |
| R18 | GR2 opens | 0.2 | R6 | GR2 close | 0.25 |
| R20 | RB1 up to A40, ZC40 on | 0.48 | R7 | CY31 retract (unclamp) | 0.3 |
| 40.1 | CY41 hold-down extends | 0.55 | R8 | P30 to A30, with assembly | 0.44 |
| 40.2 | CY42/43 seal plugs extend (slower of the two) | 0.45 | R8 | swap GR2 to GR1 at A30 | 0.62 |
| 40.3 | LT45 coupling wait | 0.2 | R9 | A30 to P30, with body | 0.52 |
| 40.3 | LT45 fill | 4 | R10 | GR1 open | 0.2 |
| 40.3 | LT45 stabilize | 4.5 | R12 | P30 to A30 | 0.42 |
| 40.3 | LT45 test | 3.5 | R13 | A30 to A40 | 0.94 |
| 40.3 | LT45 dump | 1.5 | R14 | Zone grant, after arrival or RDY on | 0.1 |
| 40.4 | CY42/43 retract (slower of the two) | 0.4 | R14 | A40 to P40, GR1 empty | 0.56 |
| 40.5 | CY41 retracts, RDY40 on | 0.5 | R15 | GR1 close | 0.25 |
|   | Total | 18.93 | R16 | P40 to A40, with tested assembly | 0.52 |
|   |   |   | R16 | swap GR1 to GR2 at A40 | 0.62 |
|   |   |   | R17 | A40 to P40, with untested assembly | 0.6 |
|   |   |   | R18 | GR2 open | 0.2 |
|   |   |   | R20 | P40 to A40 | 0.48 |
|   |   |   | R21 | A40 to P50 | 1.06 |
|   |   |   | R22 | SH51 extend (open) | 0.25 |
|   |   |   | R22 | LM50 trigger to done | 1.65 |
|   |   |   | R23 | P50 to A60 | 0.84 |
|   |   |   | R24 | Zone grant, after arrival or RDY on | 0.1 |
|   |   |   | R24 | A60 to P60 | 0.46 |
|   |   |   | R25 | GR1 open | 0.2 |
|   |   |   | R26 | P60 to A60 | 0.4 |
|   |   |   | R27 | A60 to A10 | 1.24 |
|   |   |   | R28 | Zone grant, after arrival or RDY on | 0.1 |
|   |   |   | R28 | A10 to P10 | 0.48 |
|   |   |   |   | Total | 16.46 |
| Checks |   |   |   |   |   |
| Robot chain closes on the cycle time |   | OK |   |   |   |
| ST40 grant is 0.10 s after RDY40, or later |   | OK |   |   |   |
| RDY10 is on before RB1 reaches A10 |   | OK |   |   |   |
| RDY30 is on before RB1 reaches A30 in the next cycle |   | OK |   |   |   |
| RDY60 is on before cycle end |   | OK |   |   |   |
| Cap is in the shuttle before the P&amp;P comes back for it |   | OK |   |   |   |
| LT45 end of cycle falls after R1 |   | OK |   |   |   |
| Chart axis (19 s) covers the cycle |   | OK |   |   |   |

**Sheet: Lines**

| Lines on the chart |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| EC-2614-TC-01  rev A  5/18/2026   Job EC-2614   Filter Housing Assembly &amp; Leak Test Cell   Cache Slough Irrigation Products |   |   |   |   |   |   |
| Low is the home state in the device list, or off. RB1 is never at HOME in the cycle, so its line shows moving and stopped. |   |   |   |   |   |   |
| Stn | Device | Type | Description | High | Low | State at time zero |
| ROBOT | RB1 | Robot | 6-axis robot, LR Mate 200iD/7L | moving | stopped | stopped at P10 |
| ROBOT | GR1 | Actuator | Gripper 1: body in, tested assy out | closed | open | open |
| ROBOT | GR2 | Actuator | Gripper 2: untested assy to ST40 | closed | open | open |
| ST10 | RDY10 | Zone bit | ST10 ready for robot | on | off | on |
| ST10 | ZC10 | Zone bit | Robot clear of ST10 | on | off | off |
| ST10 | CY11 | Actuator | Separator pin | ret, down | ext, up | ext, up |
| ST10 | PE13 | Sensor | Body passing separator | on | off | off |
| ST10 | PE12 | Sensor | Body at end stop | on | off | on |
| ST10 | CY12 | Actuator | Locator | ext | ret | ext |
| ST20 | CY21 | Actuator | Cap shuttle | ret, at track | ext, at pick | ext, at pick |
| ST20 | PX22 | Sensor | Cap in shuttle | on | off | on |
| ST20 | CY25 | Actuator | Cap P&amp;P, horizontal | ext, ST30 | ret, ST20 | ret, ST20 |
| ST20 | CY26 | Actuator | Cap P&amp;P, vertical | ext, down | ret, up | ret, up |
| ST20 | GR27 | Actuator | Cap P&amp;P gripper | open | closed | closed |
| ST30 | RDY30 | Zone bit | ST30 ready for robot | on | off | on |
| ST30 | ZC30 | Zone bit | Robot clear of ST30 | on | off | on |
| ST30 | PX32 | Sensor | Body seated in nest | on | off | on |
| ST30 | CY31 | Actuator | Body clamp | ext, clamped | ret | ext, clamped |
| ST30 | CY35 | Actuator | Nutrunner slide | ext, down | ret, up | ret, up |
| ST30 | NR36 | Motor / laser | DC nutrunner, cap drive | running | stopped | stopped |
| ST40 | RDY40 | Zone bit | ST40 ready for robot | on | off | off |
| ST40 | ZC40 | Zone bit | Robot clear of ST40 | on | off | on |
| ST40 | PX44 | Sensor | Assembly in nest | on | off | on |
| ST40 | CY41 | Actuator | Hold-down | ext, down | ret, up | ext, down |
| ST40 | CY42 | Actuator | Seal plug, inlet | ext | ret | ext |
| ST40 | CY43 | Actuator | Seal plug, outlet | ext | ret | ext |
| ST40 | LT45 | Leak tester | Pressure decay leak tester, program 03 | testing | idle | testing (STABILIZE) |
| ST50 | SH51 | Actuator | Enclosure shutter | ext, open | ret, closed | ret, closed |
| ST50 | LM50 | Motor / laser | Fiber laser marker | marking | idle | idle |
| ST60 | RDY60 | Zone bit | ST60 ready for robot | on | off | on |
| ST60 | ZC60 | Zone bit | Robot clear of ST60 | on | off | on |
| ST60 | CV60 | Motor / laser | Outfeed belt, one index | running | stopped | stopped |
| Not charted |   |   |   |   |   |   |
| CV10 |   |   | Runs all the time in auto |   |   |   |
| FB20, PX23 |   |   | Bowl on/off from track level, not tied to the cycle |   |   |   |
| PE10 |   |   | Low level message only |   |   |   |
| PE61 |   |   | Only changes when the outfeed is backed up |   |   |   |
| CT70, PE71 |   |   | Reject cycle |   |   |   |
| CY46 |   |   | Deleted, device list rev B |   |   |   |
| PLC1, HMI1, ES1-3, GS1-2, SL1, MV1, SV00, PS01 |   |   | No change of state in the auto cycle |   |   |   |
| PASS, CLMPOFF, SHTR, INPOS50 |   |   | Robot bits outside SO-01 section 6 (RDY and ZC only) |   |   |   |
| Notes for the PLC program |   |   |   |   |   |   |
| PASS/FAIL comes from LT45 at 6.42 and the robot reads it at 12.15 (R21). It has to hold until then. LT45 starts the next test at 13.15. |   |   |   |   |   |   |
| LT45 is idle from 7.92 to 13.15. The auto zero every 50 cycles has to fit in that gap. Its length is not on the printout. |   |   |   |   |   |   |
| ZC goes off at the grant and the robot starts down at the same time. ZC comes on when the move back to the approach point is finished. |   |   |   |   |   |   |
| Bits and sensors are listed with a duration of 0.00. CY42 and CY43 share SV42; LT45 waits for the slower one, CY43. |   |   |   |   |   |   |

**Sheet: Times**

| Times used |   |   |   |
|---|---|---|---|
| EC-2614-TC-01  rev A  5/18/2026   Job EC-2614   Filter Housing Assembly &amp; Leak Test Cell   Cache Slough Irrigation Products |   |   |   |
| Seconds. Blue cells are the inputs. Change one and the cycle time, event list and chart follow. |   |   |   |
| Group | What | Time (s) | Source |
| ROBOT | GR1 close | 0.25 | DL-01 rev B, GR1 |
| ROBOT | GR1 open | 0.2 | DL-01 rev B, GR1 |
| ROBOT | GR2 close | 0.25 | DL-01 rev B, GR2 |
| ROBOT | GR2 open | 0.2 | DL-01 rev B, GR2 |
| ROBOT | R3  P10 to A10, with body | 0.46 | sim 5/13, PICK10 line 9 |
| ROBOT | R4  A10 to A30 | 1.12 | sim 5/13, XFER30 line 2 |
| ROBOT | R5  A30 to P30, GR2 empty | 0.48 | sim 5/13, XFER30 line 5 |
| ROBOT | R8  P30 to A30, with assembly | 0.44 | sim 5/13, XFER30 line 10 |
| ROBOT | R8  swap GR2 to GR1 at A30 | 0.62 | sim 5/13, XFER30 line 11 |
| ROBOT | R9  A30 to P30, with body | 0.52 | sim 5/13, XFER30 line 13 |
| ROBOT | R12  P30 to A30 | 0.42 | sim 5/13, XFER30 line 17 |
| ROBOT | R13  A30 to A40 | 0.94 | sim 5/13, XFER40 line 2 |
| ROBOT | R14  A40 to P40, GR1 empty | 0.56 | sim 5/13, XFER40 line 5 |
| ROBOT | R16  P40 to A40, with tested assembly | 0.52 | sim 5/13, XFER40 line 9 |
| ROBOT | R16  swap GR1 to GR2 at A40 | 0.62 | sim 5/13, XFER40 line 10 |
| ROBOT | R17  A40 to P40, with untested assembly | 0.6 | sim 5/13, XFER40 line 12 |
| ROBOT | R20  P40 to A40 | 0.48 | sim 5/13, XFER40 line 16 |
| ROBOT | R21  A40 to P50 | 1.06 | sim 5/13, MARK50 line 2 |
| ROBOT | R23  P50 to A60 | 0.84 | sim 5/13, DROP60 line 2 |
| ROBOT | R24  A60 to P60 | 0.46 | sim 5/13, DROP60 line 5 |
| ROBOT | R26  P60 to A60 | 0.4 | sim 5/13, DROP60 line 9 |
| ROBOT | R27  A60 to A10 | 1.24 | sim 5/13, DROP60 line 10 |
| ROBOT | R28  A10 to P10 | 0.48 | sim 5/13, PICK10 line 4 |
| ROBOT | Zone grant, after arrival or RDY on | 0.1 | SO-01 rev C, section 3 |
| ST10 | CY11 extend (pin up) | 0.2 | DL-01 rev B, CY11 |
| ST10 | CY11 retract (pin down) | 0.2 | DL-01 rev B, CY11 |
| ST10 | Pin down to PE13 on | 0.1 | SO-01 rev C, step 10.2 |
| ST10 | PE13 stays on | 0.4 | SO-01 rev C, step 10.2 |
| ST10 | Pin down to PE12 on | 1.6 | SO-01 rev C, step 10.4 |
| ST10 | PE12 on before CY12 extends | 0.2 | SO-01 rev C, step 10.5 |
| ST10 | CY12 extend | 0.3 | DL-01 rev B, CY12 |
| ST10 | CY12 retract | 0.25 | DL-01 rev B, CY12 |
| ST20 | CY21 extend (to pick) | 0.35 | DL-01 rev B, CY21 |
| ST20 | CY21 retract (to track) | 0.35 | DL-01 rev B, CY21 |
| ST20 | CY21 back to PX22 on | 0.5 | SO-01 rev C, step 20.5 |
| ST20 | CY25 extend (to ST30) | 0.65 | DL-01 rev B, CY25 |
| ST20 | CY25 retract (to ST20) | 0.65 | DL-01 rev B, CY25 |
| ST20 | CY26 extend (down) | 0.4 | DL-01 rev B, CY26 |
| ST20 | CY26 retract (up) | 0.4 | DL-01 rev B, CY26 |
| ST20 | GR27 close | 0.2 | DL-01 rev B, GR27 |
| ST20 | GR27 open | 0.2 | DL-01 rev B, GR27 |
| ST30 | CY31 extend (clamp) | 0.3 | DL-01 rev B, CY31 |
| ST30 | CY31 retract (unclamp) | 0.3 | DL-01 rev B, CY31 |
| ST30 | CY35 extend (down) | 0.7 | DL-01 rev B, CY35 |
| ST30 | CY35 retract (up) | 0.6 | DL-01 rev B, CY35 |
| ST30 | NR36 start to OK | 3.1 | DL-01 rev B, NR36 |
| ST40 | CY41 extend (down) | 0.55 | DL-01 rev B, CY41 |
| ST40 | CY41 retract (up) | 0.5 | DL-01 rev B, CY41 |
| ST40 | CY42 extend | 0.35 | DL-01 rev B, CY42 |
| ST40 | CY42 retract | 0.3 | DL-01 rev B, CY42 |
| ST40 | CY43 extend | 0.45 | DL-01 rev B, CY43 |
| ST40 | CY43 retract | 0.4 | DL-01 rev B, CY43 |
| ST40 | LT45 coupling wait | 0.2 | LT45 program 03, 5/12 |
| ST40 | LT45 fill | 4 | LT45 program 03, 5/12 |
| ST40 | LT45 stabilize | 4.5 | LT45 program 03, 5/12 |
| ST40 | LT45 test | 3.5 | LT45 program 03, 5/12 |

… (5 more rows in the original file)

**Sheet: Calc**

| Event calculation, step order |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| EC-2614-TC-01  rev A  5/18/2026   Job EC-2614   Filter Housing Assembly &amp; Leak Test Cell   Cache Slough Irrigation Products |   |   |   |   |   |   |   |   |   |   |
| Start (clock) runs on from R1 without folding. Start (chart) and End (chart) are folded back to the 0.00 to cycle-end window. Event List reads from here. |   |   |   |   |   |   |   |   |   |   |
| Key | Device | Step | Action | Starts when | Start (clock) | Duration | End (clock) | Start (chart) | End (chart) | Event no. |
| gr1c1 | GR1 | R1 | Closes on body at P10 | RB1 at P10 (time zero) | 0 | 0.25 | 0.25 | 0 | 0.25 | 1 |
| cy12r | CY12 | R2 | Retracts | GR1 closed | 0.25 | 0.25 | 0.5 | 0.25 | 0.5 | 2 |
| r3 | RB1 | R3 | Lifts to A10 with body | CY12 retracted | 0.5 | 0.46 | 0.96 | 0.5 | 0.96 | 3 |
| pe12f | PE12 | Sec. 5 | Goes off | RB1 starts to lift body (R3) | 0.5 | 0 | 0.5 | 0.5 | 0.5 | 4 |
| zc10n | ZC10 | Sec. 3 | Comes on | RB1 back at A10 | 0.96 | 0 | 0.96 | 0.96 | 0.96 | 5 |
| rdy10f | RDY10 | Sec. 3 | Goes off | ZC10 on | 0.96 | 0 | 0.96 | 0.96 | 0.96 | 6 |
| r4 | RB1 | R4 | Moves A10 to A30, GR2 comes round | RB1 at A10 | 0.96 | 1.12 | 2.08 | 0.96 | 2.08 | 7 |
| cy11r | CY11 | 10.1 | Retracts, pin drops | ZC10 on after the pick | 0.96 | 0.2 | 1.16 | 0.96 | 1.16 | 8 |
| pe13n | PE13 | 10.2 | Comes on, body passing | 0.10 s after CY11 retracted | 1.26 | 0 | 1.26 | 1.26 | 1.26 | 9 |
| pe13f | PE13 | 10.2 | Goes off, body past | PE13 on for 0.40 s | 1.66 | 0 | 1.66 | 1.66 | 1.66 | 10 |
| cy11e | CY11 | 10.3 | Extends, pin up | PE13 off | 1.66 | 0.2 | 1.86 | 1.66 | 1.86 | 11 |
| g30 | RB1 | R5 | At A30, asks for zone, gets grant | RB1 at A30 (RDY30 already on) | 2.08 | 0.1 | 2.18 | 2.08 | 2.18 | 12 |
| zc30f | ZC30 | Sec. 3 | Goes off | ST30 grant: 0.10 s after RB1 at A30 with RDY30 on | 2.18 | 0 | 2.18 | 2.18 | 2.18 | 13 |
| r5 | RB1 | R5 | Down to P30, GR2 empty | ST30 grant | 2.18 | 0.48 | 2.66 | 2.18 | 2.66 | 14 |
| gr2c | GR2 | R6 | Closes on capped assembly | RB1 at P30 | 2.66 | 0.25 | 2.91 | 2.66 | 2.91 | 15 |
| pe12n | PE12 | 10.4 | Comes on, body at end stop | 1.60 s after CY11 retracted | 2.76 | 0 | 2.76 | 2.76 | 2.76 | 16 |
| cy31r | CY31 | R7 | Retracts, unclamps | GR2 closed | 2.91 | 0.3 | 3.21 | 2.91 | 3.21 | 17 |
| cy12e | CY12 | 10.5 | Extends on body | PE12 on for 0.20 s | 2.96 | 0.3 | 3.26 | 2.96 | 3.26 | 19 |
| r8a | RB1 | R8 | Up to A30 with assembly | CY31 retracted | 3.21 | 0.44 | 3.65 | 3.21 | 3.65 | 20 |
| px32f | PX32 | Sec. 5 | Goes off | RB1 starts to lift assembly (R8) | 3.21 | 0 | 3.21 | 3.21 | 3.21 | 21 |
| rdy10n | RDY10 | Sec. 3 | Comes on | CY12 extended on a body | 3.26 | 0 | 3.26 | 3.26 | 3.26 | 22 |
| r8b | RB1 | R8 | Swaps GR2 to GR1 at A30 | RB1 at A30 | 3.65 | 0.62 | 4.27 | 3.65 | 4.27 | 23 |
| r9 | RB1 | R9 | Down to P30 with body | Swap done | 4.27 | 0.52 | 4.79 | 4.27 | 4.79 | 24 |
| px32n | PX32 | R10 | Comes on, body in nest | RB1 at P30 | 4.79 | 0 | 4.79 | 4.79 | 4.79 | 25 |
| gr1o1 | GR1 | R10 | Opens, body in ST30 nest | RB1 at P30 | 4.79 | 0.2 | 4.99 | 4.79 | 4.99 | 26 |
| cy31e | CY31 | R11 | Extends, clamps | GR1 open | 4.99 | 0.3 | 5.29 | 4.99 | 5.29 | 27 |
| r12 | RB1 | R12 | Up to A30, empty | GR1 open | 4.99 | 0.42 | 5.41 | 4.99 | 5.41 | 28 |
| zc30n | ZC30 | Sec. 3 | Comes on | RB1 back at A30 with GR1 empty | 5.41 | 0 | 5.41 | 5.41 | 5.41 | 29 |
| rdy30f | RDY30 | Sec. 3 | Goes off | ZC30 on | 5.41 | 0 | 5.41 | 5.41 | 5.41 | 30 |
| r13 | RB1 | R13 | Moves A30 to A40, on GR1 | RB1 at A30 | 5.41 | 0.94 | 6.35 | 5.41 | 6.35 | 31 |
| cy25e | CY25 | 20.1 | Extends over ST30 with cap | ZC30 on and CY31 extended | 5.41 | 0.65 | 6.06 | 5.41 | 6.06 | 32 |
| cy26e1 | CY26 | 20.2 | Extends, cap down to body | CY25 extended | 6.06 | 0.4 | 6.46 | 6.06 | 6.46 | 33 |
| wait | RB1 | R14 | At A40, waits for zone, gets grant | RB1 at A40; grant is 0.10 s after RDY40 on | 6.35 | 2.57 | 8.92 | 6.35 | 8.92 | 34 |
| gr27o | GR27 | 20.2 | Opens, cap placed | CY26 extended | 6.46 | 0.2 | 6.66 | 6.46 | 6.66 | 36 |
| cy26r1 | CY26 | 20.2 | Retracts, up | GR27 open | 6.66 | 0.4 | 7.06 | 6.66 | 7.06 | 37 |
| cy25r | CY25 | 20.2 | Retracts to ST20 | CY26 retracted | 7.06 | 0.65 | 7.71 | 7.06 | 7.71 | 38 |
| cy26e2 | CY26 | 20.3 | Extends, down to next cap | CY25 retracted | 7.71 | 0.4 | 8.11 | 7.71 | 8.11 | 39 |
| cy35e | CY35 | 30.1 | Extends, nutrunner down | CY25 retracted after placing cap | 7.71 | 0.7 | 8.41 | 7.71 | 8.41 | 40 |
| gr27c | GR27 | 20.3 | Closes on next cap | CY26 extended | 8.11 | 0.2 | 8.31 | 8.11 | 8.31 | 43 |
| px22f | PX22 | Sec. 5 | Goes off | CY26 starts up with cap (20.3) | 8.31 | 0 | 8.31 | 8.31 | 8.31 | 44 |
| cy26r2 | CY26 | 20.3 | Retracts, up with cap, P&amp;P waits | GR27 closed | 8.31 | 0.4 | 8.71 | 8.31 | 8.71 | 45 |
| nr36 | NR36 | 30.2 | Runs to OK | CY35 extended | 8.41 | 3.1 | 11.51 | 8.41 | 11.51 | 47 |
| cy21r | CY21 | 20.4 | Retracts to track | CY26 up with cap | 8.71 | 0.35 | 9.06 | 8.71 | 9.06 | 48 |
| zc40f | ZC40 | Sec. 3 | Goes off | ST40 grant: 0.10 s after RDY40 on | 8.92 | 0 | 8.92 | 8.92 | 8.92 | 50 |
| r14 | RB1 | R14 | Down to P40, GR1 empty | ST40 grant | 8.92 | 0.56 | 9.48 | 8.92 | 9.48 | 51 |
| gr1c2 | GR1 | R15 | Closes on tested assembly | RB1 at P40 | 9.48 | 0.25 | 9.73 | 9.48 | 9.73 | 52 |
| px22n | PX22 | 20.5 | Comes on, cap in shuttle | 0.50 s after CY21 retracted | 9.56 | 0 | 9.56 | 9.56 | 9.56 | 53 |
| cy21e | CY21 | 20.6 | Extends to pick position | PX22 on | 9.56 | 0.35 | 9.91 | 9.56 | 9.91 | 54 |
| r16a | RB1 | R16 | Up to A40 with tested assembly | GR1 closed | 9.73 | 0.52 | 10.25 | 9.73 | 10.25 | 55 |
| px44f | PX44 | Sec. 5 | Goes off | RB1 starts to lift tested assembly (R16) | 9.73 | 0 | 9.73 | 9.73 | 9.73 | 56 |
| r16b | RB1 | R16 | Swaps GR1 to GR2 at A40 | RB1 at A40 | 10.25 | 0.62 | 10.87 | 10.25 | 10.87 | 57 |
| r17 | RB1 | R17 | Down to P40 with untested assembly | Swap done | 10.87 | 0.6 | 11.47 | 10.87 | 11.47 | 58 |
| px44n | PX44 | R18 | Comes on, assembly in nest | RB1 at P40 | 11.47 | 0 | 11.47 | 11.47 | 11.47 | 59 |
| gr2o | GR2 | R18 | Opens, assembly in ST40 nest | RB1 at P40 | 11.47 | 0.2 | 11.67 | 11.47 | 11.67 | 60 |
| cy35r | CY35 | 30.3 | Retracts, nutrunner up | NR36 OK | 11.51 | 0.6 | 12.11 | 11.51 | 12.11 | 61 |
| r20 | RB1 | R20 | Up to A40, GR2 empty | GR2 open | 11.67 | 0.48 | 12.15 | 11.67 | 12.15 | 62 |

… (33 more rows in the original file)

**Sheet: Chart Data**

| Chart data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EC-2614-TC-01  rev A  5/18/2026   Job EC-2614   Filter Housing Assembly &amp; Leak Test Cell   Cache Slough Irrigation Products |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Points behind the chart, all from Calc. y is the line height on the sheet in points. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RB1 t | RB1 y | GR1 t | GR1 y | GR2 t | GR2 y | RDY10 t | RDY10 y | ZC10 t | ZC10 y | CY11 t | CY11 y | PE13 t | PE13 y | PE12 t | PE12 y |
| 0 | 547 | 0 | 529.25 | 0 | 512 | 0 | 505 | 0 | 477.5 | 0 | 460.25 | 0 | 443 | 0 | 436 |
| 0.5 | 547 | 0 | 529.25 | 2.66 | 512 | 0.96 | 505 | 0.96 | 477.5 | 0.96 | 460.25 | 1.26 | 443 | 0.5 | 436 |
| 0.5 | 611.75 | 0.25 | 539.5 | 2.91 | 522.25 | 0.96 | 494.75 | 0.96 | 487.75 | 1.16 | 470.5 | 1.26 | 453.25 | 0.5 | 425.75 |
| 0.96 | 611.75 | 4.79 | 539.5 | 11.47 | 522.25 | 3.26 | 494.75 | 18.45 | 487.75 | 1.66 | 470.5 | 1.66 | 453.25 | 2.76 | 425.75 |
| 0.96 | 547 | 4.99 | 529.25 | 11.67 | 512 | 3.26 | 505 | 18.45 | 477.5 | 1.86 | 460.25 | 1.66 | 443 | 2.76 | 436 |
| 0.96 | 547 | 9.48 | 529.25 | 18.93 | 512 | 18.93 | 505 | 18.93 | 477.5 | 18.93 | 460.25 | 18.93 | 443 | 18.93 | 436 |
| 0.96 | 611.75 | 9.73 | 539.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.08 | 611.75 | 16.51 | 539.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.08 | 547 | 16.71 | 529.25 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.18 | 547 | 18.93 | 529.25 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.18 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.66 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.66 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.21 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.21 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.65 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.65 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.65 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.65 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.27 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.27 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.27 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.27 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.79 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.79 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.99 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.99 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5.41 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5.41 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5.41 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5.41 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6.35 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6.35 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8.92 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8.92 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9.48 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9.48 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9.73 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9.73 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10.25 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10.25 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10.25 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10.25 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10.87 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10.87 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10.87 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10.87 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11.47 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11.47 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11.67 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11.67 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12.15 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12.15 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12.15 | 547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12.15 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13.21 | 611.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (22 more rows and more columns in the original file)
