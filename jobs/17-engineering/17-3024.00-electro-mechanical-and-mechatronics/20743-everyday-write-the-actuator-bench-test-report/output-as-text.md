# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 25-1183-TR\_Test\_Report\_Shoal\_Fork.pdf

[Open the file](output/25-1183-TR_Test_Report_Shoal_Fork.pdf) · PDF, 546 KB

```
--- page 1 of 10 ---
5840 Leeds Trafficway, Kansas City, MO 64129   816-555-0142
Actuator bench test report
Report no.
25-1183-TR
Report date
January 20, 2026
Customer
Shoal Fork Water District
Customer PO
SF-2025-0417
Contact
Lorraine Harper, Operations Superintendent
Work order
25-1183, received 12/5/2025
Job
Rebuild and bench test, four multi-turn electric 
actuators
Test procedure
TP-07 Rev D (March 3, 2025)
Test dates
January 12 to 16, 2026
Rebuild / bench
T. Tucker / N. McCoy
Which ones can go back in
Three of the four are ready for Tuesday, February 3: MOV-101, MOV-103 and MOV-210. MOV-102 is staying in our 
shop with a position signal problem and will not be ready by then.
Valve
Location
Serial no.
Put back Feb. 3?
Status
MOV-101
High Service PS, Pump 1 discharge
BK2-08817
YES
Released, green tag. Passed every test; one 
alarm wire fixed and rechecked.
MOV-102
High Service PS, Pump 2 discharge
BK2-08818
NO
HOLD tag. Position signal out of limits. 
Passed everything else.
MOV-103
High Service PS, Pump 3 discharge
BK2-08819
YES
Released, green tag. Passed every test; 
motor rotation corrected and rechecked.
MOV-210
Clearwell No. 2 inlet
BK3-04126
YES
Released, green tag. Passed every test; 
open torque switch reset and retested.
MOV-102: what is wrong, what is left, and when
What is wrong
The 4 to 20 mA position signal reads low around three-quarters open. With the valve at 75%, the signal says 
about 73.6%. The limit is 1.0% of span and it is off by up to 1.4%. The transmitter track is worn at that spot. 
We reset zero and span on January 16; that brought both ends in, but adjustment cannot fix the worn spot.
What is left
Fit and set a new transmitter (BK-PT-38, on order), then repeat the limit switch test (5.5) and the position 
test (5.7). About half a day of work.
When
The supplier promised the part for Monday, February 9 (as of January 16). If it arrives that day and the 
repeats pass, the actuator should be ready February 9 or 10. It will need its own crew and lift date; please 
wait to book that until we confirm it has passed.
The other choice
TP-07 also lets a unit go out with an open failure if the customer accepts it in writing. The motor, torque 
switches and limit switches all passed, so only the percent-open reading is affected. The transmitter would 
still need replacing later.
Before the first powered run
The bench proved each actuator on our power and against a brake, not on your valve. After mounting, hand-crank to 
mid-travel, jog to confirm that OPEN opens the valve on your supply, then confirm the open and closed stops on the 
valve itself.
Report No.  25-1183-TR
WO 25-1183  Shoal Fork Water District
Page 1 of 10

--- page 2 of 10 ---
5840 Leeds Trafficway, Kansas City, MO 64129   816-555-0142
What failed the first time, and the one stopped run
Valve
Test
First result
Cause and correction
Repeat
MOV-101
5.8, check 6
Torque alarm
FAIL 1/12. Motor stopped on torque 
trip, but the alarm contact did not 
reach the terminal block.
Loose wire at terminal TB2-14. 
Retightened.
Pass, 1/12
MOV-102
5.7
Position signal
FAIL 1/13. 75% point low by 0.29 mA 
opening and 0.26 mA closing. Limit 
0.16 mA.
Worn transmitter track. Zero and 
span reset 1/16. New transmitter on 
order.
FAIL 1/16. Still low by 
0.22 and 0.20 mA. 
Open.
MOV-103
5.8, check 4
Rotation
FAIL 1/14. First jog ran CLOSE on an 
OPEN command.
Rewound motor leads T1 and T3 
swapped. Reversed at the contactor 
before any stroke or torque run.
Pass, 1/14
MOV-210
5.6
Open torque
FAIL 1/15. Average 366.7 ft-lbf, 14.6% 
over the 320 setting. Limit 10%.
Open torque dial too high at 3.5. 
Moved to 3.0.
Pass, 1/16. Average 
321.0 ft-lbf, 0.3% over.
Stopped run, MOV-101, January 12. Opening run S-01 was stopped at 14.6 turns because the cooling water valve on 
our test brake was shut and the load would not come up. This was our bench, not the actuator. The water was opened, 
the brake cooled, and the stroke was run again in full as S-02.
How the results were figured
Insulation is corrected to 40 C on the basis that resistance halves for each 10 C rise. The reading taken is shown beside the 
corrected figure.
Unbalance (winding resistance and current) is the largest difference from the average, divided by the average.
Stroke time runs from motor on to motor off in the 5-per-second log, so it is good to about 0.2 s. Nominal is turns divided by 
36 rpm. Current and load are averaged from 2 s after motor on to 2 s before motor off.
Torque is the average of three test trips. The conditioning trip before each set is shown but not used.
Position error is the reading minus the ideal signal (4 mA closed, 20 mA open), as a percent of the 16 mA span.
Instruments
ID
Instrument
Make / model
Serial
Used for
Calibrated
Due
Cert. no.
TB-1a
TB-1 torque transducer
Interface 5330
118204
5.4, 5.6
6/17/2025
6/17/2026
MC-25-2291
TB-1b
TB-1 turns encoder
in-house, 1024 ppr
LJ-01
5.4, 5.5
6/17/2025
6/17/2026
MC-25-2292
TB-1c
TB-1 current, volts logger
DATAQ DI-4108
58A2C1
5.4
6/18/2025
6/18/2026
MC-25-2293
E-108
Insulation tester
Megger MIT515
101774902
5.3
8/21/2025
8/21/2026
MC-25-2876
E-112
Low resistance ohmmeter
Megger DLRO10
6111-083
5.2
8/21/2025
8/21/2026
MC-25-2877
E-115
Multimeter
Fluke 87V
41230177
5.8
10/7/2025
10/7/2026
MC-25-3302
E-121
Loop calibrator
Fluke 789
36650092
5.7
10/8/2025
10/8/2026
MC-25-3305
E-124
Thermometer, type K
Fluke 52 II
29911806
Temperatures
10/8/2025
10/8/2026
MC-25-3306
E-126
Humidity meter
Extech 445815
H204417
Humidity
5/20/2025
5/20/2026
MC-25-1987
All instruments were inside their calibration dates on every test day.
Signatures
Tested by
Nathan McCoy
Signature
Date
Reviewed by
Deborah Freeman, Shop 
Manager
Signature
Date
Report No.  25-1183-TR
WO 25-1183  Shoal Fork Water District
Page 2 of 10

--- page 3 of 10 ---
5840 Leeds Trafficway, Kansas City, MO 64129   816-555-0142
MOV-101   High Service PS, Pump 1 discharge
RELEASED, green tag. Ready to put back in. All tests passed, one of them after a correction (below).
Valve
12 in gate, NRS, resilient seat
Actuator
Brandt-Keel MT-2, S/N BK2-08817
Motor
2.0 hp, 460 V, 3 ph, 60 Hz, 1725 rpm, 3.4 A full load
Output
36 rpm, 300 ft-lbf rated
Turns
38, closed to open
Torque settings
Close 180, open 225 ft-lbf
Stops on
Limit both ends, torque as backup
Position signal
4 to 20 mA, 20 = open
Tested
January 12, 2026
Conditions
18 C, 34% RH on 1/12/2026
Procedure
TP-07 Rev D
Customer / WO
Shoal Fork Water District / 25-1183
As found and work done
As found, 12/8 to 
12/9/2025
Input shaft seal leaking, oil low and dark. Contactor tips pitted. Insulation 38 megohm at 17 C (7.7 at 40 C). 
Torque trips, one each way: close 142 ft-lbf (-21% from setting), open 191 ft-lbf (-15%).
Work done
Stripped and cleaned. New seals, bearings, gaskets and oil. Motor cleaned, dipped and baked. New reversing 
contactor. Torque switch spring pack cleaned and reset. Finished 12/19/2025.
Failures, corrections and repeats
First failure
Check 6 (5.8), 1/12. On a torque trip the motor stopped, but the alarm contact did not reach the terminal 
block. Wire loose at TB2-14. Retightened and rechecked the same day: passed.
Stopped run
S-01, 1/12. Opening stroke stopped by the tester at 14.6 turns, average load 38 ft-lbf against the 100 set. The 
cooling water valve on our test brake was shut. Not an actuator fault. Reading not valid and not used; full 
stroke rerun as S-02.
Readings against limits
5.1 to 5.3  Visual, winding resistance, insulation
Test
Reading
Value
Limit
Result
5.1 Visual and mechanical
Oil and leaks, gaskets and plugs, declutch, 
nameplate
All OK
All satisfactory
Pass
5.2 Winding resistance
T1-T2 7.18, T2-T3 7.22, T3-T1 7.15 ohm
Unbalance 0.5%
2.0% max
Pass
5.3 Insulation to frame
860 megohm at 18 C winding, 500 VDC, 1 min
187 megohm at 40 C
100 megohm min
Pass
5.4  Loaded stroke, brake set at 100 ft-lbf
Measured
Opening, S-02
Closing, S-03
Limit
Result
Stroke time
62.0 s (-2.1%)
61.8 s (-2.4%)
57.0 to 69.7 s (nominal 63.3)
Pass
Average current
2.99 A
2.95 A
3.4 A max
Pass
Phases A / B / C
2.98 / 3.05 / 2.94 A
2.93 / 3.01 / 2.90 A
For information
Current unbalance
2.0%
2.2%
5% max
Pass
Average load
99.9 ft-lbf
100.2 ft-lbf
95 to 105 ft-lbf, or run not valid
Pass
Supply, line to line
476 V
476 V
For information
5.5  Limit switches, stop position in turns
End
Stop 1
Stop 2
Stop 3
Farthest off
Limit
Spread
Limit
Result
Open (turn 38)
37.93
37.95
37.92
0.08
0.25 max
0.03
0.10 max
Pass
Closed (turn 0)
0.04
0.02
0.05
0.05
0.25 max
0.03
0.10 max
Pass
Report No.  25-1183-TR
MOV-101   Binder tab 14
Page 3 of 10

--- page 4 of 10 ---
5840 Leeds Trafficway, Kansas City, MO 64129   816-555-0142
5.6  Torque switches, peak ft-lbf
Direction, dial
Cond.
Trip 1
Trip 2
Trip 3
Average
Limit (setting ±10%)
Worst vs. avg.
Result
Close, 2.0
187
171
179
176
175.3 (-2.6%)
162 to 198 (180)
2.5% (5% max)
Pass
Open, 2.5
236
229
233
227
229.7 (+2.1%)
202.5 to 247.5 (225)
1.5% (5% max)
Pass
5.7  Position signal, mA
Travel
Turns
Ideal
Limit (±1.0% of span)
Going open
Error
Going closed
Error
Result
0%
0
4.00
3.84 to 4.16
4.02
+0.1%
4.03
+0.2%
Pass
25%
9.5
8.00
7.84 to 8.16
8.03
+0.2%
8.05
+0.3%
Pass
50%
19
12.00
11.84 to 12.16
12.05
+0.3%
12.08
+0.5%
Pass
75%
28.5
16.00
15.84 to 16.16
16.04
+0.3%
16.06
+0.4%
Pass
100%
38
20.00
19.84 to 20.16
19.98
-0.1%
same reading
Pass
5.8  Function checks with remote station simulator
Check
Reading
Limit
Result
1. Selector Local / Off / Remote
Correct
Correct
Pass
2. Local OPEN, CLOSE, STOP
Correct
Correct
Pass
3. Remote OPEN, CLOSE, STOP (24 VDC)
Correct
Correct
Pass
4. Rotation matches command
Correct
Correct
Pass
5. End-of-travel contacts, open and closed
Correct
Correct
Pass
6. Torque trip stops motor, alarm contact changes state
Failed first try 1/12, corrected, correct 
on recheck same day
Correct
Pass on repeat
7. Loss of one phase: no start, fault contact opens
Correct
Correct
Pass
8. Space heater at 120 V
0.21 A
0.18 to 0.24 A
Pass
Instruments (calibration due). TB-1a (6/17/2026), TB-1b (6/17/2026), TB-1c (6/18/2026), E-108 (8/21/2026), E-112 (8/21/2026), E-115 
(10/7/2026), E-121 (10/8/2026), E-124 (10/8/2026), E-126 (5/20/2026). Full list and signatures are on page 2 of report 25-1183-TR.
Report No.  25-1183-TR
MOV-101   Binder tab 14
Page 4 of 10

--- page 5 of 10 ---
5840 Leeds Trafficway, Kansas City, MO 64129   816-555-0142
MOV-102   High Service PS, Pump 2 discharge
ON HOLD, not released. Position signal (5.7) is out of limits at 75% open. All other tests passed.
Valve
12 in gate, NRS, resilient seat
Actuator
Brandt-Keel MT-2, S/N BK2-08818
Motor
2.0 hp, 460 V, 3 ph, 60 Hz, 1725 rpm, 3.4 A full load
Output
36 rpm, 300 ft-lbf rated
Turns
38, closed to open
Torque settings
Close 180, open 225 ft-lbf
Stops on
Limit both ends, torque as backup
Position signal
4 to 20 mA, 20 = open
Tested
January 13, 2026; position signal repeated January 16
Conditions
19 C, 31% RH on 1/13/2026. Not recorded 
for 1/16.
Procedure
TP-07 Rev D
Customer / WO
Shoal Fork Water District / 25-1183
As found and work done
As found, 12/8 to 
12/9/2025
Oil dark. Worm shaft bearing rough. Position signal present. Insulation 52 megohm at 17 C (10.6 at 40 C). 
Torque trips, one each way: close 151 ft-lbf (-16% from setting), open 187 ft-lbf (-17%).
Work done
Stripped and cleaned. New seals, worm shaft bearings, gaskets and oil. Motor cleaned, dipped and baked. 
Torque switch reset. Original position transmitter cleaned and reused. Finished 12/23/2025.
Failures, corrections and repeats
First failure
Position signal (5.7), 1/13. Low around three-quarters travel in both directions, over the limit at the 75% 
point. The stroke logs from the same day show the same dip, over the limit from roughly 55% to 90% open.
Correction tried
1/16. Zero and span reset, all points read again. Both ends came in. The 75% point still fails in both 
directions. The transmitter track is worn there and adjustment will not fix it.
Left to do
Fit and set new transmitter BK-PT-38, promised for February 9. Repeat 5.5 and 5.7 (TP-07 table 6). About half 
a day. Both repeats must pass before release.
Readings against limits
5.1 to 5.3  Visual, winding resistance, insulation
Test
Reading
Value
Limit
Result
5.1 Visual and mechanical
Oil and leaks, gaskets and plugs, declutch, 
nameplate
All OK
All satisfactory
Pass
5.2 Winding resistance
T1-T2 7.24, T2-T3 7.20, T3-T1 7.27 ohm
Unbalance 0.5%
2.0% max
Pass
5.3 Insulation to frame
1,240 megohm at 19 C winding, 500 VDC, 1 min
289 megohm at 40 C
100 megohm min
Pass
5.4  Loaded stroke, brake set at 100 ft-lbf
Measured
Opening, S-04
Closing, S-05
Limit
Result
Stroke time
62.2 s (-1.8%)
62.0 s (-2.1%)
57.0 to 69.7 s (nominal 63.3)
Pass
Average current
3.01 A
2.96 A
3.4 A max
Pass
Phases A / B / C
3.04 / 2.96 / 3.02 A
2.99 / 2.92 / 2.98 A
For information
Current unbalance
1.5%
1.5%
5% max
Pass
Average load
100.1 ft-lbf
100.0 ft-lbf
95 to 105 ft-lbf, or run not valid
Pass
Supply, line to line
476 V
476 V
For information
5.5  Limit switches, stop position in turns
End
Stop 1
Stop 2
Stop 3
Farthest off
Limit
Spread
Limit
Result
Open (turn 38)
37.97
37.94
37.96
0.06
0.25 max
0.03
0.10 max
Pass
Closed (turn 0)
0.03
0.06
0.04
0.06
0.25 max
0.03
0.10 max
Pass
Report No.  25-1183-TR
MOV-102   Binder tab 15
Page 5 of 10

--- page 6 of 10 ---
5840 Leeds Trafficway, Kansas City, MO 64129   816-555-0142
5.6  Torque switches, peak ft-lbf
Direction, dial
Cond.
Trip 1
Trip 2
Trip 3
Average
Limit (setting ±10%)
Worst vs. avg.
Result
Close, 2.0
179
184
186
182
184.0 (+2.2%)
162 to 198 (180)
1.1% (5% max)
Pass
Open, 2.5
214
219
216
221
218.7 (-2.8%)
202.5 to 247.5 (225)
1.2% (5% max)
Pass
5.7  Position signal, mA
First test, 1/13
Travel
Turns
Ideal
Limit (±1.0% of span)
Going open
Error
Going closed
Error
Result
0%
0
4.00
3.84 to 4.16
4.05
+0.3%
4.06
+0.4%
Pass
25%
9.5
8.00
7.84 to 8.16
7.98
-0.1%
8.00
0.0%
Pass
50%
19
12.00
11.84 to 12.16
11.86
-0.9%
11.89
-0.7%
Pass
75%
28.5
16.00
15.84 to 16.16
15.71
-1.8%
15.74
-1.6%
FAIL
100%
38
20.00
19.84 to 20.16
19.90
-0.6%
same reading
Pass
Repeat after zero and span reset, 1/16
Travel
Turns
Ideal
Limit (±1.0% of span)
Going open
Error
Going closed
Error
Result
0%
0
4.00
3.84 to 4.16
4.01
+0.1%
4.02
+0.1%
Pass
25%
9.5
8.00
7.84 to 8.16
7.97
-0.2%
7.99
-0.1%
Pass
50%
19
12.00
11.84 to 12.16
11.91
-0.6%
11.93
-0.4%
Pass
75%
28.5
16.00
15.84 to 16.16
15.78
-1.4%
15.80
-1.3%
FAIL
100%
38
20.00
19.84 to 20.16
19.99
-0.1%
same reading
Pass
5.8  Function checks with remote station simulator
Check
Reading
Limit
Result
1. Selector Local / Off / Remote
Correct
Correct
Pass
2. Local OPEN, CLOSE, STOP
Correct
Correct
Pass
3. Remote OPEN, CLOSE, STOP (24 VDC)
Correct
Correct
Pass
4. Rotation matches command
Correct
Correct
Pass
5. End-of-travel contacts, open and closed
Correct
Correct
Pass
6. Torque trip stops motor, alarm contact changes state
Correct
Correct
Pass
7. Loss of one phase: no start, fault contact opens
Correct
Correct
Pass
8. Space heater at 120 V
0.20 A
0.18 to 0.24 A
Pass
Instruments (calibration due). TB-1a (6/17/2026), TB-1b (6/17/2026), TB-1c (6/18/2026), E-108 (8/21/2026), E-112 (8/21/2026), E-115 
(10/7/2026), E-121 (10/8/2026), E-124 (10/8/2026), E-126 (5/20/2026). Full list and signatures are on page 2 of report 25-1183-TR.
Report No.  25-1183-TR
MOV-102   Binder tab 15
Page 6 of 10

--- page 7 of 10 ---
5840 Leeds Trafficway, Kansas City, MO 64129   816-555-0142
MOV-103   High Service PS, Pump 3 discharge
RELEASED, green tag. Ready to put back in. All tests passed, one of them after a correction (below).
Valve
12 in gate, NRS, resilient seat
Actuator
Brandt-Keel MT-2, S/N BK2-08819
Motor
2.0 hp, 460 V, 3 ph, 60 Hz, 1725 rpm, 3.4 A full load
Output
36 rpm, 300 ft-lbf rated
Turns
38, closed to open
Torque settings
Close 180, open 225 ft-lbf
Stops on
Limit both ends, torque as backup
Position signal
4 to 20 mA, 20 = open
Tested
January 14, 2026
Conditions
18 C, 36% RH on 1/14/2026
Procedure
TP-07 Rev D
Customer / WO
Shoal Fork Water District / 25-1183
As found and work done
As found, 12/8 to 
12/9/2025
Flooded in the pump room in the December 2 main break. Silt in control compartment, windings wet, limit 
switch gears corroded. Insulation 0.3 megohm at 17 C (less than 0.1 at 40 C). Torque trips not run, motor 
wet.
Work done
Stripped and cleaned. Motor rewound and baked, new motor bearings. New limit switch gear set, torque 
switch, position transmitter, control wiring, contactor and space heater. New seals, bearings, gaskets and oil. 
Finished 1/13/2026.
Failures, corrections and repeats
First failure
Check 4, rotation (5.8), 1/14. The first jog ran CLOSE on an OPEN command. Rewound motor leads T1 and T3 
were swapped. Reversed at the contactor and rechecked before any stroke or torque run: passed.
Readings against limits
5.1 to 5.3  Visual, winding resistance, insulation
Test
Reading
Value
Limit
Result
5.1 Visual and mechanical
Oil and leaks, gaskets and plugs, declutch, 
nameplate
All OK
All satisfactory
Pass
5.2 Winding resistance
T1-T2 6.98, T2-T3 7.01, T3-T1 7.00 ohm
Unbalance 0.2%
2.0% max
Pass
5.3 Insulation to frame
5,600 megohm at 26 C winding, 500 VDC, 1 min
2,120 megohm at 40 C
100 megohm min
Pass
5.4  Loaded stroke, brake set at 100 ft-lbf
Measured
Opening, S-06
Closing, S-07
Limit
Result
Stroke time
61.8 s (-2.4%)
61.6 s (-2.7%)
57.0 to 69.7 s (nominal 63.3)
Pass
Average current
2.88 A
2.85 A
3.4 A max
Pass
Phases A / B / C
2.87 / 2.90 / 2.88 A
2.84 / 2.86 / 2.85 A
For information
Current unbalance
0.6%
0.4%
5% max
Pass
Average load
100.1 ft-lbf
100.1 ft-lbf
95 to 105 ft-lbf, or run not valid
Pass
Supply, line to line
476 V
476 V
For information
5.5  Limit switches, stop position in turns
End
Stop 1
Stop 2
Stop 3
Farthest off
Limit
Spread
Limit
Result
Open (turn 38)
38.04
38.01
38.03
0.04
0.25 max
0.03
0.10 max
Pass
Closed (turn 0)
0.02
0.03
0.01
0.03
0.25 max
0.02
0.10 max
Pass
Report No.  25-1183-TR
MOV-103   Binder tab 16
Page 7 of 10

--- page 8 of 10 ---
5840 Leeds Trafficway, Kansas City, MO 64129   816-555-0142
5.6  Torque switches, peak ft-lbf
Direction, dial
Cond.
Trip 1
Trip 2
Trip 3
Average
Limit (setting ±10%)
Worst vs. avg.
Result
Close, 2.0
176
181
178
183
180.7 (+0.4%)
162 to 198 (180)
1.5% (5% max)
Pass
Open, 2.5
222
226
231
228
228.3 (+1.5%)
202.5 to 247.5 (225)
1.2% (5% max)
Pass
5.7  Position signal, mA
Travel
Turns
Ideal
Limit (±1.0% of span)
Going open
Error
Going closed
Error
Result
0%
0
4.00
3.84 to 4.16
4.00
0.0%
4.01
+0.1%
Pass
25%
9.5
8.00
7.84 to 8.16
8.02
+0.1%
8.04
+0.3%
Pass
50%
19
12.00
11.84 to 12.16
12.03
+0.2%
12.05
+0.3%
Pass
75%
28.5
16.00
15.84 to 16.16
16.03
+0.2%
16.04
+0.3%
Pass
100%
38
20.00
19.84 to 20.16
20.01
+0.1%
same reading
Pass
5.8  Function checks with remote station simulator
Check
Reading
Limit
Result
1. Selector Local / Off / Remote
Correct
Correct
Pass
2. Local OPEN, CLOSE, STOP
Correct
Correct
Pass
3. Remote OPEN, CLOSE, STOP (24 VDC)
Correct
Correct
Pass
4. Rotation matches command
Failed first try 1/14, corrected, correct 
on recheck same day
Correct
Pass on repeat
5. End-of-travel contacts, open and closed
Correct
Correct
Pass
6. Torque trip stops motor, alarm contact changes state
Correct
Correct
Pass
7. Loss of one phase: no start, fault contact opens
Correct
Correct
Pass
8. Space heater at 120 V
0.21 A
0.18 to 0.24 A
Pass
Instruments (calibration due). TB-1a (6/17/2026), TB-1b (6/17/2026), TB-1c (6/18/2026), E-108 (8/21/2026), E-112 (8/21/2026), E-115 
(10/7/2026), E-121 (10/8/2026), E-124 (10/8/2026), E-126 (5/20/2026). Full list and signatures are on page 2 of report 25-1183-TR.
Report No.  25-1183-TR
MOV-103   Binder tab 16
Page 8 of 10

--- page 9 of 10 ---
5840 Leeds Trafficway, Kansas City, MO 64129   816-555-0142
MOV-210   Clearwell No. 2 inlet
RELEASED, green tag. Ready to put back in. All tests passed, one of them after a correction (below).
Valve
16 in gate, NRS, resilient seat
Actuator
Brandt-Keel MT-3, S/N BK3-04126
Motor
3.0 hp, 460 V, 3 ph, 60 Hz, 1725 rpm, 4.8 A full load
Output
36 rpm, 450 ft-lbf rated
Turns
50, closed to open
Torque settings
Close 260, open 320 ft-lbf
Stops on
Limit both ends, torque as backup
Position signal
4 to 20 mA, 20 = open
Tested
January 15, 2026; open torque trips repeated January 
16
Conditions
17 C, 29% RH on 1/15/2026. Not recorded 
for 1/16.
Procedure
TP-07 Rev D
Customer / WO
Shoal Fork Water District / 25-1183
As found and work done
As found, 12/8 to 
12/9/2025
Torque trips well over setting. Spring pack stiff with old grease. Cover gasket split. Insulation 44 megohm at 
17 C (8.9 at 40 C). Torque trips, one each way: close 338 ft-lbf (+30% from setting), open 402 ft-lbf (+26%).
Work done
Stripped and cleaned. New seals, gaskets and oil. Motor cleaned, dipped and baked. New torque spring pack. 
Limit switches reset. Finished 1/7/2026.
Failures, corrections and repeats
First failure
Open torque switch (5.6), 1/15. At dial 3.5 all three trips were over the limit, average 366.7 ft-lbf against a 
320 setting. Dial moved to 3.0 and the open trips repeated 1/16: passed, average 321.0 ft-lbf. The close side 
was not touched, so it was not repeated.
Readings against limits
5.1 to 5.3  Visual, winding resistance, insulation
Test
Reading
Value
Limit
Result
5.1 Visual and mechanical
Oil and leaks, gaskets and plugs, declutch, 
nameplate
All OK
All satisfactory
Pass
5.2 Winding resistance
T1-T2 4.31, T2-T3 4.36, T3-T1 4.33 ohm
Unbalance 0.6%
2.0% max
Pass
5.3 Insulation to frame
740 megohm at 18 C winding, 500 VDC, 1 min
161 megohm at 40 C
100 megohm min
Pass
5.4  Loaded stroke, brake set at 150 ft-lbf
Measured
Opening, S-08
Closing, S-09
Limit
Result
Stroke time
82.2 s (-1.4%)
82.0 s (-1.6%)
75.0 to 91.7 s (nominal 83.3)
Pass
Average current
4.29 A
4.23 A
4.8 A max
Pass
Phases A / B / C
4.21 / 4.38 / 4.27 A
4.15 / 4.31 / 4.22 A
For information
Current unbalance
2.2%
2.0%
5% max
Pass
Average load
150.1 ft-lbf
150.1 ft-lbf
142.5 to 157.5 ft-lbf, or run not 
valid
Pass
Supply, line to line
476 V
476 V
For information
5.5  Limit switches, stop position in turns
End
Stop 1
Stop 2
Stop 3
Farthest off
Limit
Spread
Limit
Result
Open (turn 50)
49.91
49.95
49.93
0.09
0.25 max
0.04
0.10 max
Pass
Closed (turn 0)
0.06
0.09
0.07
0.09
0.25 max
0.03
0.10 max
Pass
Report No.  25-1183-TR
MOV-210   Binder tab 22
Page 9 of 10

--- page 10 of 10 ---
5840 Leeds Trafficway, Kansas City, MO 64129   816-555-0142
5.6  Torque switches, peak ft-lbf
Direction, dial
Cond.
Trip 1
Trip 2
Trip 3
Average
Limit (setting ±10%)
Worst vs. avg.
Result
Close, 2.5
259
266
271
268
268.3 (+3.2%)
234 to 286 (260)
1.0% (5% max)
Pass
Open, 3.5 (1/15 first)
374
366
371
363
366.7 (+14.6%)
288 to 352 (320)
1.2% (5% max)
FAIL
Open, 3.0 (1/16 repeat)
329
318
324
321
321.0 (+0.3%)
288 to 352 (320)
0.9% (5% max)
Pass
5.7  Position signal, mA
Travel
Turns
Ideal
Limit (±1.0% of span)
Going open
Error
Going closed
Error
Result
0%
0
4.00
3.84 to 4.16
4.03
+0.2%
4.05
+0.3%
Pass
25%
12.5
8.00
7.84 to 8.16
7.96
-0.3%
7.99
-0.1%
Pass
50%
25
12.00
11.84 to 12.16
11.95
-0.3%
11.98
-0.1%
Pass
75%
37.5
16.00
15.84 to 16.16
15.94
-0.4%
15.97
-0.2%
Pass
100%
50
20.00
19.84 to 20.16
19.95
-0.3%
same reading
Pass
5.8  Function checks with remote station simulator
Check
Reading
Limit
Result
1. Selector Local / Off / Remote
Correct
Correct
Pass
2. Local OPEN, CLOSE, STOP
Correct
Correct
Pass
3. Remote OPEN, CLOSE, STOP (24 VDC)
Correct
Correct
Pass
4. Rotation matches command
Correct
Correct
Pass
5. End-of-travel contacts, open and closed
Correct
Correct
Pass
6. Torque trip stops motor, alarm contact changes state
Correct
Correct
Pass
7. Loss of one phase: no start, fault contact opens
Correct
Correct
Pass
8. Space heater at 120 V
0.22 A
0.18 to 0.24 A
Pass
Instruments (calibration due). TB-1a (6/17/2026), TB-1b (6/17/2026), TB-1c (6/18/2026), E-108 (8/21/2026), E-112 (8/21/2026), E-115 
(10/7/2026), E-121 (10/8/2026), E-124 (10/8/2026), E-126 (5/20/2026). Full list and signatures are on page 2 of report 25-1183-TR.
Report No.  25-1183-TR
MOV-210   Binder tab 22
Page 10 of 10
```
