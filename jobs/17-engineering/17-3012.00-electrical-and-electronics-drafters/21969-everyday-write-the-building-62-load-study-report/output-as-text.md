# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LS-26-04.pdf

[Open the file](output/LS-26-04.pdf) · PDF, 655 KB

```
--- page 1 of 11 ---
Ridgemoor Studios, Facilities Engineering
Page 1 of 11
Ridgemoor Studios, Facilities Engineering
4100 Ridgemoor Ave, Los Angeles, CA
Electrical Load Study Report
Main switchboard MSB-62, Building 62, Scenic Mill
Report number
LS-26-04
Project number
FE-26-031, mill equipment upgrade
Building
62, Scenic Mill
Equipment
MSB-62, 1200 A, 480Y/277 V, 3-phase, 4-wire
Report date
04/16/2026
Submitted for
LADBS, mill equipment permit
Method
2025 California Electrical Code (CEC) 220.87, Exception (30-day recording), per FE-STD-14
Rev 3
Role
Name
Signature
Date
Prepared by
Jean Rojas
Checked by
Jonathan Khoury
Engineer of record
Evelyn Tesfaye
Engineer of record seal

--- page 2 of 11 ---
LS-26-04  Electrical load study, MSB-62, Building 62
Project FE-26-031
Ridgemoor Studios, Facilities Engineering
Page 2 of 11
1. Summary
The new equipment fits on the existing 1200 A board. With everything on load list Rev B
connected, the calculated load on MSB-62 is 1115 A against a rating of 1200 A. 85 A remains.
The load includes 105.0 A of rooftop cooling, which was locked out during the recording and is added by calculation.
No credit is taken for the old dust collector DC-1.
Table 1. Result
Item
Calculated load
Rating
Remaining
Used
MSB-62 (main breaker and bus)
1115 A
1200 A
85 A
93%
Supply transformer T-62
927.1 kVA
1000 kVA
72.9 kVA
93%
Figure 1. The 1200 A on MSB-62 and what is using it
0
200
400
600
800
1000
1200
Current (A)
549 A
The mill today
Busiest 15 minutes in a month of recording:
Thursday, March 19, 9:45 to 10:00 AM.
Rooftop cooling was off the whole time.
105 A
Rooftop cooling
All four units at full load. Off during the recording, so added here.
164 A
Safety margin
The electrical code adds 25% to the two blocks below.
297 A
New equipment
Dust collector 96, router 71, air compressor 52,
bench power and lights 33, booth 3 fan 21,
motor allowance required by code 24
85 A
Left over
Still free with everything below running
1200 A, the most this board is rated to carry
With the new equipment, 1115 A of the 1200 A is used. 85 A is left.
Source: Table 5, lines 1, 2, 4, 12 and 18, rounded to whole amps.

--- page 3 of 11 ---
LS-26-04  Electrical load study, MSB-62, Building 62
Project FE-26-031
Ridgemoor Studios, Facilities Engineering
Page 3 of 11
2. Equipment and recording
MSB-62 feeds all of Building 62. The lot is master metered at Substation A and this building has no meter of its own,
so there is no 12-month demand record. The load was recorded for 31 days instead.
Figure 2. Metering point and new work on MSB-62
Table 2. Recording
Metering point
Main section, load side of main breaker, all 4 legs
Instrument
3-phase power logger S/N PL3-20417, CT set CF-3000-11 (4 flex CTs)
Calibration
08/19/2025, due 08/19/2026. Current for the whole recording.
Start and stop
Mon 03/02/2026 10:30 to Thu 04/02/2026 14:30, local time. 747 h (31.1 days).
Interval
15-minute average. 2,988 records in sequence, none missing.
Install check, 10:58
Logger A 487, B 519, C 477 A. Clamp meter A 491, B 515, C 479 A. Within 1% on every
phase.
Building use
Occupied and in normal use, full machine use. Regular crew 06:00-14:30, Monday to Friday,
per S. Stephens, mill manager.
Installed by
R. Lopez, Electric Shop, work order WO-118842
4.16 kV feeder 4F3
T-62, 1000 kVA
4160 - 480Y/277 V, 3-phase
(4) sets 350 kcmil Cu, 4 x 310 = 1240 A at 75 C
Main breaker, 1200 AF / 1200 AT
LOGGER
PL3-20417
Metering point: main section, load side of main
breaker, all 4 legs. Sees the whole board.
1200 A bus
MSB-62
1
400
DP-HM1
2
225
DP-HM2
3
200
HM3
RTU-1
to 4
4
100
DC-1
5
70
AC-1
6
70
AC-2
7
175
T-62L
LP1-3
8
100
HL1
9
400
NEW DP-HM4
DC-2, CNC-3,
AC-3, MAU-2,
T-62M
10
space
Branch breaker trips in amps. Heavy outline = new work, from load list Rev B.
Source: E-601 Rev 4, field data sheet WO-118842, load list Rev B. Simplified; E-601 in Appendix B governs.

--- page 4 of 11 ---
LS-26-04  Electrical load study, MSB-62, Building 62
Project FE-26-031
Ridgemoor Studios, Facilities Engineering
Page 4 of 11
Unusual items in the record
• Rooftop cooling locked out. All compressors and condenser fans show 0.0 h for the recording. Section 4 adds
them.
• Second shift 14:30-22:30, Monday to Friday, 03/16 to 03/27, and Saturday crews on 03/14, 03/21 and 03/28,
for set build. The phase B peak falls on one of the second-shift days, in the morning, with the regular crew
working.
• Planned shutdown on Sunday 03/15, 07:00-10:30. The board was dead and the logger stayed on battery, so
the 14 zero records are real. They are kept in the averages and do not affect the peak. Without those 3.5 h the
recording still covers 743.5 h (30.98 days) with the board energized.
• Daylight saving time started 03/08. The logger stayed on standard time, so its records after that read 1 h behind
local time. Every time in this report is local time.
• Short peaks. The logger also stored the highest 200 ms value in each interval, up to 888.5 A on phase B. These
are momentary values such as motor starts. Demand is the 15-minute average, so they are not used.
Table 3. CEC 220.87, Exception: conditions and how they are met
Condition
This study
Source
No 1-year demand data
No revenue meter or submeter at this building
E-601, note 1
Continuous recording, 30 days or more,
15-minute demand
31.1 days, 15-minute averages, no gaps
Logger export
Highest loaded phase, based on load at
the start
Phase B, 519 A at install. All three phases were
recorded.
Field data sheet
Building occupied
Regular crew with full machine use, plus second shift
and Saturdays
Field data sheet
Larger of heating or cooling included
Cooling, 105.0 A, added by calculation. Heat is gas
fired and ran during the recording.
M-501, BAS runtime
report
No solar, wind or peak shaving
None present. No battery, generator or load shedding
either.
Field data sheet; E-601,
note 2

--- page 5 of 11 ---
LS-26-04  Electrical load study, MSB-62, Building 62
Project FE-26-031
Ridgemoor Studios, Facilities Engineering
Page 5 of 11
3. Results
Phase B is the highest loaded phase. Its peak is 549.4 A, the average over the 15 minutes from 09:45 to 10:00 on
Thursday 03/19/2026. This is the measured demand used in the calculation.
Table 4. Peak and average by phase
Peak 15-min demand
Interval ending, local
Average, full recording
Phase A (A)
511.7
Wed 03/04/2026 11:30
171.6
Phase B (A)
549.4
Thu 03/19/2026 10:00
183.9
Phase C (A)
487.1
Fri 03/20/2026 09:30
168.2
Neutral (A)
62.5
Fri 03/20/2026 13:00
19.1
Real power (kW)
375.4
Thu 03/19/2026 10:00
126.1
Apparent power (kVA)
429.8
Thu 03/19/2026 10:00
146.2
Figure 3. 15-minute demand, full recording, 03/02/2026 to 04/02/2026
0
200
400
600
800
1000
1200
Current (A)
MSB-62 rating, 1200 A
Phase A
Peak 511.7 A, Wed 03/04/2026
15 min ending 11:30
Planned
shutdown 03/15
0
200
400
600
800
1000
1200
Current (A)
MSB-62 rating, 1200 A
Phase B
Peak 549.4 A, Thu 03/19/2026
15 min ending 10:00
Planned
shutdown 03/15
Mon
03/02
Wed
03/04
Fri
03/06
Sun
03/08
Tue
03/10
Thu
03/12
Sat
03/14
Mon
03/16
Wed
03/18
Fri
03/20
Sun
03/22
Tue
03/24
Thu
03/26
Sat
03/28
Mon
03/30
Wed
04/01
Fri
04/03
Date, local time (tick = midnight at the start of the day)
0
200
400
600
800
1000
1200
Current (A)
MSB-62 rating, 1200 A
Phase C
Peak 487.1 A, Fri 03/20/2026
15 min ending 09:30
Planned
shutdown 03/15
Source: MSB-62_logger_export.csv, logger S/N PL3-20417, 15-minute averages. Each phase has its own panel.

--- page 6 of 11 ---
LS-26-04  Electrical load study, MSB-62, Building 62
Project FE-26-031
Ridgemoor Studios, Facilities Engineering
Page 6 of 11
Figure 4. Peak day, 15-minute demand, Thursday 03/19/2026
Load steps down at the breaks near 09:00 and 12:00 and between shifts. The second shift runs lower than the
regular crew.
Figure 5. Average weekday against average weekend day, phase B
The weekend average is 8 days: 3 Saturdays with a crew and 5 days with no work. It includes the 03/15 shutdown.
00:00
02:00
04:00
06:00
08:00
10:00
12:00
14:00
16:00
18:00
20:00
22:00
24:00
Local time (each point is the end of its 15-minute interval)
0
100
200
300
400
500
600
700
Current (A)
Peak 549.4 A, phase B
Thu 03/19/2026, 15 min ending 10:00
Regular crew 06:00-14:30
Second shift 14:30-22:30
Phase A
Phase B
Phase C
Source: MSB-62_logger_export.csv, logger S/N PL3-20417, 15-minute averages.
00:00
02:00
04:00
06:00
08:00
10:00
12:00
14:00
16:00
18:00
20:00
22:00
24:00
Local time (each point is the end of its 15-minute interval)
0
100
200
300
400
500
600
Phase B current (A)
Average weekday (Mon-Fri)
Average weekend day (Sat-Sun)
Evening load: second shift on
10 of the 24 weekdays
Source: MSB-62_logger_export.csv, logger S/N PL3-20417, 15-minute averages.

--- page 7 of 11 ---
LS-26-04  Electrical load study, MSB-62, Building 62
Project FE-26-031
Ridgemoor Studios, Facilities Engineering
Page 7 of 11
4. Calculation
Method is CEC 220.87, Exception, per FE-STD-14 Section 2. All values are amps at 480 V, three-phase, carried to
one decimal. The live version is in workbook LS-26-04.xlsx, with the same line numbers.
Table 5. Load calculation
Line
Item
Working
Value
Source
1
Measured demand, phase B
549.4 A
Logger, 03/19/2026, 15 min
ending 10:00
2
Seasonal load, rooftop cooling
Table 6
105.0 A
M-501
3
Demand with cooling
1 + 2
654.4 A
4
25% on existing load
3 x 25%
163.6 A
CEC 220.87
5
Existing load
3 + 4
818.0 A
6
DC-2 dust collector, 75 HP
96.0 A
CEC Table 430.250
7
CNC-3 5-axis router
71.0 A
Nameplate, load list Rev B
8
AC-3 air compressor, 40 HP
52.0 A
CEC Table 430.250
9
MAU-2 make-up air fan, 15 HP
21.0 A
CEC Table 430.250
10
T-62M and panel LP4, 27.5 kVA
27,500 / (480 x 1.732)
33.1 A
Load list Rev B
11
25% of largest new motor, DC-2
96 x 25%
24.0 A
CEC 430.24
12
New load
6 to 11
297.1 A
13
Total load on MSB-62
5 + 12
1115.1 A
14
Main breaker trip rating
1200 A
E-601
15
Bus rating
1200 A
E-601
16
Supply conductors at 75 C
4 sets x 310 A
1240 A
E-601, 350 kcmil Cu
17
Governing rating
lowest of 14 to 16
1200 A
FE-STD-14, 2.5
18
Remaining capacity
17 - 13
84.9 A
Reported as 85 A
19
Total load in kVA
13 x 480 x 1.732 / 1000
927.1 kVA
20
Transformer T-62 rating
1000 kVA
E-601
21
Remaining transformer capacity
20 - 19
72.9 kVA
Table 6. Rooftop cooling added (line 2)
Unit
Serves
Compressors
(RLA)
Condenser
fans (FLA)
Cooling
load
Compr.
run
Supply fan
run
Gas heat
run
RTU-1
Mill floor, east
2 x 15.4 A
2 x 1.9 A
34.6 A
0.0 h
386.4 h
61.2 h
RTU-2
Mill floor, west
2 x 15.4 A
2 x 1.9 A
34.6 A
0.0 h
386.2 h
58.7 h
RTU-3
Paint and finishing
2 x 9.7 A
2 x 1.4 A
22.2 A
0.0 h
383.9 h
40.1 h
RTU-4
Offices, drafting loft
2 x 6.1 A
1 x 1.4 A
13.6 A
0.0 h
385.1 h
35.6 h
Total
105.0 A
Sources: ratings from M-501 (06/14/2019). Run hours from the BAS runtime report, 03/02/2026 to 04/03/2026, O. Howard. All units are
taken at full load with no diversity. Supply fans and gas heat ran during the recording, so they are already in line 1 and are not added
again.

--- page 8 of 11 ---
LS-26-04  Electrical load study, MSB-62, Building 62
Project FE-26-031
Ridgemoor Studios, Facilities Engineering
Page 8 of 11
5. Conclusion and conditions
MSB-62 and transformer T-62 can carry the new equipment on load list Rev B. The total is 1115 A on a 1200 A
board, with 85 A remaining. No upgrade of the main breaker, bus, supply conductors or T-62 is needed for load.
This conclusion holds under these conditions:
1. Load list. The new load is load list Rev B, 04/13/2026. If any item changes, or other load is added to MSB-62,
the calculation has to be redone before work starts.
2. New panel DP-HM4. All new loads are on DP-HM4 (400 A), fed by a new 400 A breaker in the space at
MSB-62 circuit 9. The space accepts a 400 A frame at most. The new load of 297.1 A is within 400 A.
3. DC-1 stays in the count. The existing 40 HP dust collector comes out after DC-2 is commissioned. It is left in
the measured load and no credit is taken for it.
4. Conductor ampacity is 310 A per conductor at 75 C as given on E-601. No adjustment for ambient
temperature or conductor count is applied.
5. Scope. This report covers load only. Fault current, breaker coordination and the design of the DP-HM4 feeder
are not part of it.
Documents used
Document
Issue
FE-STD-14, Electrical Load Study Reports
Rev 3, 01/05/2026
E-601, Electrical Single Line Diagram, Building 62
Rev 4, 11/18/2024
M-501, Rooftop Unit Schedule (extract)
Record drawing, 06/14/2019
New load list, FE-26-031
Rev B, 04/13/2026
Field data sheet, WO-118842
04/02/2026
Logger export, MSB-62_logger_export.csv
04/02/2026
BAS equipment runtime report, Building 62
Run 04/06/2026

--- page 9 of 11 ---
LS-26-04  Electrical load study, MSB-62, Building 62
Project FE-26-031
Ridgemoor Studios, Facilities Engineering
Page 9 of 11
Appendix A. Daily maximum 15-minute demand
Each column is its own maximum for the day. Local date and time. The shaded day holds the phase B peak.
Date
Phase A
(A)
Phase B
(A)
Phase C
(A)
Real
power
(kW)
Phase B peak,
interval
ending
Building use
Mon 03/02/2026
485.9
520.9
475.5
359.2
11:00
Regular crew. Recording starts
10:30
Tue 03/03/2026
478.4
513.6
463.8
353.1
09:30
Regular crew
Wed 03/04/2026
511.7
537.8
485.3
370.7
11:30
Regular crew
Thu 03/05/2026
471.2
504.7
454.9
348.8
11:15
Regular crew
Fri 03/06/2026
464.2
504.1
446.8
340.6
11:00
Regular crew
Sat 03/07/2026
35.2
37.0
38.8
25.1
17:45
No work
Sun 03/08/2026
34.9
37.1
38.5
25.0
06:15
No work
Mon 03/09/2026
447.2
481.8
434.7
333.9
10:15
Regular crew
Tue 03/10/2026
458.7
489.8
439.8
339.4
10:45
Regular crew
Wed 03/11/2026
470.8
507.5
454.7
351.4
10:45
Regular crew
Thu 03/12/2026
462.6
491.2
448.2
346.1
06:45
Regular crew
Fri 03/13/2026
462.5
490.2
438.3
338.7
09:45
Regular crew
Sat 03/14/2026
335.8
366.2
329.4
249.2
09:00
Saturday crew
Sun 03/15/2026
34.1
36.5
37.9
24.6
16:30
No work. Planned shutdown
07:00-10:30
Mon 03/16/2026
473.0
502.1
453.5
347.3
10:00
Regular crew and second shift
Tue 03/17/2026
482.0
514.6
463.9
357.3
09:00
Regular crew and second shift
Wed 03/18/2026
473.8
504.5
457.3
349.1
09:45
Regular crew and second shift
Thu 03/19/2026
508.5
549.4
484.6
375.4
10:00
Regular crew and second shift
Fri 03/20/2026
497.4
538.2
487.1
373.1
09:30
Regular crew and second shift
Sat 03/21/2026
357.0
385.3
342.3
261.5
13:00
Saturday crew
Sun 03/22/2026
34.6
36.7
38.3
24.7
19:15
No work
Mon 03/23/2026
441.9
470.1
421.4
328.3
06:45
Regular crew and second shift
Tue 03/24/2026
500.8
536.0
484.6
370.5
09:30
Regular crew and second shift
Wed 03/25/2026
474.2
522.1
458.0
350.9
10:15
Regular crew and second shift
Thu 03/26/2026
460.2
503.5
452.5
344.5
09:30
Regular crew and second shift
Fri 03/27/2026
494.6
524.2
473.2
364.2
09:45
Regular crew and second shift
Sat 03/28/2026
332.9
354.2
321.4
245.7
12:45
Saturday crew
Sun 03/29/2026
36.0
38.1
39.6
25.6
23:00
No work
Mon 03/30/2026
443.6
469.6
422.4
324.7
11:00
Regular crew
Tue 03/31/2026
479.4
513.8
463.0
354.6
09:30
Regular crew
Wed 04/01/2026
473.5
514.2
459.8
354.7
07:30
Regular crew
Thu 04/02/2026
463.8
501.9
444.0
342.4
11:15
Regular crew. Recording stops
14:30
Highest
511.7
549.4
487.1
375.4
Source: MSB-62_logger_export.csv, 15-minute averages.

--- page 10 of 11 ---
LS-26-04  Electrical load study, MSB-62, Building 62
Project FE-26-031
Ridgemoor Studios, Facilities Engineering
Page 10 of 11
Appendix B. Field data sheet and single-line diagram
B-1. Field data sheet, WO-118842
Form FE-F-09 (07/24)  |  Electric Shop
Page 1
LOAD RECORDING - FIELD DATA SHEET
Ridgemoor Studios, Electric Shop, 4100 Ridgemoor Ave, Los Angeles, CA
Work order
WO-118842
Project
FE-26-031
Building
62, Scenic Mill
Electrician
R. Lopez
Equipment
MSB-62, 1200 A, 480Y/277 V
Metering point
Main section, load side of
main breaker, all 4 legs
Logger S/N
PL3-20417
CT set
CF-3000-11, 4 flex, 24 in
Calibration
08/19/2025, due 08/19/2026
Interval
15 min avg
Installed
Mon 03/02/2026, 10:30
Removed
Thu 04/02/2026, 14:30
Logger clock
Standard time all the way
through. Does not spring
forward.
Control power
Logger fed from MSB-62,
internal battery backup
Checks at install, 10:58 (amps)
Phase A
Phase B
Phase C
Neutral
Logger display
487
519
477
45
Clamp meter
491
515
479
46
Phase rotation ABC OK. CT arrows toward load OK. kW positive on all phases.
Site questions
Question
Answer
Solar, wind, battery, or load
shedding on this board?
None
Building occupied and in normal use?
Yes. Per S. Stephens (mill manager): regular mill crew
06:00-14:30 Mon-Fri, full machine use.
Anything out of the ordinary?
Second shift 14:30-22:30 Mon-Fri 03/16 to 03/27 for set
build, stages 9 and 11. Saturday crews 03/14, 03/21,
03/28. No Sunday work.
Heat / cooling
Gas heat. See HVAC Controls (O. Howard) for rooftop unit
runtime.
Log
Date
Local time
Entry
By
03/02
10:30
Logger started. Covers back on 11:20.
RL
03/09
07:15
Weekly check. Recording, memory 24%.
RL
03/15
07:00-10:30
Planned shutdown of MSB-62 for IR scan prep and lug torque. Board
dead, logger stayed on battery. Zeros in the data are real.
RL
03/16
06:50
Weekly check OK after shutdown.
RL
03/23
07:05
Weekly check OK, memory 68%.
RL
03/30
07:10
Weekly check OK.
RL
04/02
14:30
Stopped, downloaded, removed. File MSB-62_logger_export.csv
RL
Signed: R. Lopez     Date: 04/02/2026

--- page 11 of 11 ---
LS-26-04  Electrical load study, MSB-62, Building 62
Project FE-26-031
Ridgemoor Studios, Facilities Engineering
Page 11 of 11
B-2. Single-line diagram, E-601 Rev 4, reduced to fit
4.16 kV FEEDER 4F3 FROM SUBSTATION B
SF-62
5 kV, 600 A FUSED SWITCH
200E FUSES
T-62
1000 kVA, 4160 - 480Y/277 V, 3 PH
DELTA - WYE, 5.75% Z, OIL, 65 C RISE
(4) 4"C, EACH 4#350 KCMIL CU THWN-2 + 1#2 CU SSBJ
310 A PER CONDUCTOR AT 75 C
MAIN, 1200 AF / 1200 AT, 3P
LSIG, ELECTRONIC TRIP
MSB-62
1200 A CU BUS, 480Y/277 V, 3PH, 4W
65 kAIC, NEMA 1, FREESTANDING
1
400/3
DP-HM1
MILL MACHINERY
EAST BAY
2
225/3
DP-HM2
MILL MACHINERY WEST
SPRAY BOOTHS 1-3
3
200/3
HM3
RTU-1, RTU-2
RTU-3, RTU-4
4
100/3
M
DC-1
DUST COLLECTOR
40 HP
5
70/3
M
AC-1
AIR COMPRESSOR
25 HP
6
70/3
M
AC-2
AIR COMPRESSOR
25 HP
7
175/3
LP1-LP3
T-62L
112.5 kVA
480-
208Y/120 V
RECEPT. AND MISC.
8
100/3
HL1
LIGHTING
480Y/277 V
9
SPACE
400 AF MAX
10
SPACE
400 AF MAX
NOTES:
1. NO UTILITY REVENUE METER OR SUBMETER AT THIS BUILDING. LOT IS MASTER METERED AT SUBSTATION A.
2. NO SOLAR, GENERATOR OR BATTERY SOURCE CONNECTED TO MSB-62.
3. BRANCH BREAKERS SHOWN AS TRIP / POLES.
4. GROUNDING ELECTRODE SYSTEM SHOWN ON E-602.
SINGLE LINE DIAGRAM - BUILDING 62
NO SCALE
RIDGEMOOR STUDIOS, FACILITIES ENGINEERING
BUILDING 62, SCENIC MILL
ELECTRICAL SINGLE LINE DIAGRAM
RECORD DRAWING
DRAWN
J. ROJAS
DATE
11/18/2024
REV
4
SHEET
E-601
```

## LS-26-04.xlsx

[Open the file](output/LS-26-04.xlsx) · Excel workbook, 584 KB

**Sheet: Summary**

| LS-26-04  Electrical load study workbook |   |   |
|---|---|---|
| Ridgemoor Studios, Facilities Engineering. Backs up report LS-26-04 (PDF). |   |   |
| Project | FE-26-031, Bldg 62 mill equipment upgrade |   |
| Building | 62, Scenic Mill |   |
| Equipment | MSB-62, 1200 A, 480Y/277 V, 3-phase, 4-wire |   |
| Method | CEC 220.87, Exception, per FE-STD-14 Rev 3 |   |
| Report date | 04/16/2026 |   |
| Prepared by | Jean Rojas |   |
| Checked by | Jonathan Khoury |   |
| Engineer of record | Evelyn Tesfaye |   |
| Result |   |   |
| New equipment on MSB-62 | FITS | Total load against the lowest of breaker, bus and conductor rating, and against T-62 |
| Total load (A) | 1115 | Calculation, line 13 |
| Rating (A) | 1200 | Calculation, line 17 |
| Remaining capacity (A) | 85 | Calculation, line 18 |
| Percent of rating used | 0.9293 |   |
| Total load (kVA), T-62 is 1000 kVA | 927.1 | Calculation, line 19 |
| Data checks not OK | 0 | Checks tab. Should be 0. |
| Tabs |   |   |
| Calculation | Line by line, same line numbers as report Table 5. Start here to check. |   |
| Cooling | Rooftop cooling load per unit and BAS run hours |   |
| New load | New equipment, amps at 480 V |   |
| Results | Peak and average by phase, with local date and time |   |
| Daily max | Daily maximum demand, report Appendix A |   |
| Profile | Average weekday and weekend day |   |
| Peak day | 15-minute values for the day of the peak |   |
| Charts | Figures 1, 3, 4 and 5. Figure 2 in the report is a diagram and has no data. |   |
| Checks | Record count, gaps, clock, install readings, logger header |   |
| Data | Logger export, 2,988 records, with local time formulas |   |
| Blue = typed input with its source beside it. Black = formula. All time results are local time. |   |   |

**Sheet: Calculation**

| Load calculation, MSB-62 |   |   |   |   |   |
|---|---|---|---|---|---|
| CEC 220.87, Exception, per FE-STD-14 Rev 3. Line numbers match report Table 5. Blue = typed input with source, black = formula. |   |   |   |   |   |
|   | Constants |   |   |   |   |
|   | System voltage, line to line |   | 480 | V | E-601 |
|   | Factor on existing load |   | 1.25 |   | CEC 220.87, FE-STD-14 2.3 |
| Line | Item | Working | Value | Unit | Source |
| 1 | Measured demand, phase B | highest 15-min average | 549.4 | A | Logger, phase B, 15 min ending 03/19/2026 10:00 local |
| 2 | Seasonal load, rooftop cooling, all units | Cooling tab | 105 | A | M-501; compressors 0.0 h per BAS runtime report |
| 3 | Demand with cooling | line 1 + line 2 | 654.4 | A |   |
| 4 | 25% on existing load | line 3 x 25% | 163.6 | A | CEC 220.87, FE-STD-14 2.3 |
| 5 | Existing load | line 3 + line 4 | 818 | A |   |
| 6 | DC-2 dust collector, 75 HP |   | 96 | A | CEC Table 430.250 |
| 7 | CNC-3 5-axis router |   | 71 | A | Nameplate FLA, load list Rev B |
| 8 | AC-3 air compressor, 40 HP |   | 52 | A | CEC Table 430.250 |
| 9 | MAU-2 make-up air fan, 15 HP |   | 21 | A | CEC Table 430.250 |
| 10 | T-62M transformer and panel LP4, 27.5 kVA | 27,500 / (480 x 1.732) | 33.1 | A | Load list Rev B, calculated kVA |
| 11 | 25% of the largest new motor, DC-2 | 96 x 25% | 24 | A | CEC 430.24 |
| 12 | New load | lines 6 to 11 | 297.1 | A |   |
| 13 | Total load on MSB-62 | line 5 + line 12 | 1115.1 | A |   |
| 14 | Main breaker trip rating |   | 1200 | A | E-601, 1200 AF / 1200 AT |
| 15 | Bus rating |   | 1200 | A | E-601, 1200 A copper bus |
| 16 | Supply conductors at 75 C | 4 sets x 310 A | 1240 | A | E-601, (4) sets 350 kcmil Cu |
| 17 | Governing rating | lowest of 14, 15, 16 | 1200 | A | FE-STD-14 2.5 |
| 18 | Remaining capacity | line 17 - line 13 | 84.9 | A |   |
| 19 | Total load in kVA | line 13 x 480 x 1.732 / 1000 | 927.1 | kVA |   |
| 20 | Transformer T-62 rating |   | 1000 | kVA | E-601 |
| 21 | Remaining transformer capacity | line 20 - line 19 | 72.9 | kVA |   |
|   | Reported in whole amps (FE-STD-14 2.6) |   |   |   |   |
|   | Total load (A) | 1115 |   |   |   |
|   | Rating (A) | 1200 |   |   |   |
|   | Remaining capacity (A) | 85 |   |   |   |
|   | Percent of rating used | 0.9293 |   |   |   |
|   | Percent of transformer used | 0.9271 |   |   |   |
|   | Result | FITS |   |   |   |
| Conductor inputs for line 16 |   |   |   |   |   |
|   | Parallel sets | 4 |   |   |   |
|   | Ampacity per conductor at 75 C (A) | 310 |   |   |   |
| Data for Figure 1 |   |   |   |   |   |
|   | Busiest 15 minutes recorded | 549.4 |   |   |   |
|   | Rooftop cooling | 105 |   |   |   |
|   | 25% margin required by code | 163.6 |   |   |   |
|   | New equipment | 297.1 |   |   |   |
|   | Left over | 84.9 |   |   |   |
|   | Sum, must equal the rating | 1200 |   |   |   |

**Sheet: Cooling**

| Seasonal load: rooftop cooling |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FE-STD-14, 2.2: compressor RLA plus condenser fan FLA, all units, no diversity. Amps at 480 V, three-phase. Report Table 6. |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Serves | Compr. qty | RLA each (A) | Cond. fan qty | FLA each (A) | Cooling load (A) | Compr. 1 run (h) | Compr. 2 run (h) | Cond. fan run (h) | Supply fan run (h) | Gas heat run (h) |
| RTU-1 | Mill floor, east | 2 | 15.4 | 2 | 1.9 | 34.6 | 0 | 0 | 0 | 386.4 | 61.2 |
| RTU-2 | Mill floor, west | 2 | 15.4 | 2 | 1.9 | 34.6 | 0 | 0 | 0 | 386.2 | 58.7 |
| RTU-3 | Paint and finishing | 2 | 9.7 | 2 | 1.4 | 22.2 | 0 | 0 | 0 | 383.9 | 40.1 |
| RTU-4 | Offices and drafting loft | 2 | 6.1 | 1 | 1.4 | 13.6 | 0 | 0 | 0 | 385.1 | 35.6 |
| Total, cooling load |   |   |   |   |   | 105 |   |   |   |   |   |
| Sources: columns C to F from M-501 (06/14/2019). Columns H to L from the BAS runtime report, 03/02/2026 00:00 to 04/03/2026 00:00 (O. Howard, run 04/06/2026). |   |   |   |   |   |   |   |   |   |   |   |
| Compressors and condenser fans show 0.0 h for the whole recording, so none of this load is in the measured peak. |   |   |   |   |   |   |   |   |   |   |   |
| Supply fans are not added. They ran and were measured. Heat is gas fired, ran during the recording, and has no electric resistance elements. It is not added either. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: New load**

| New load, all in amps at 480 V, three-phase |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: New load list, Rev B, 04/13/2026. FE-STD-14, 2.4. Report Table 5, lines 6 to 12. |   |   |   |   |   |   |   |   |
| Tag | Description | HP | Motor FLC, T430.250 (A) | Nameplate FLA (A) | Calc. load (kVA) | Load used (A) | Motor FLC for 430.24 (A) | Basis |
| DC-2 | Dust collector, baghouse, roof of annex | 75 | 96 |   |   | 96 | 96 | CEC Table 430.250, 75 HP, 460 V column |
| CNC-3 | 5-axis router, 5 ft x 12 ft table |   |   | 71 |   | 71 | 0 | Nameplate, vendor submittal 04/09/2026 |
| AC-3 | Rotary screw air compressor | 40 | 52 |   |   | 52 | 52 | CEC Table 430.250, 40 HP, 460 V column |
| MAU-2 | Make-up air fan, spray booth 3 | 15 | 21 |   |   | 21 | 21 | CEC Table 430.250, 15 HP, 460 V column |
| T-62M | 45 kVA transformer, panel LP4 |   |   |   | 27.5 | 33.1 | 0 | kVA x 1000 / (480 x 1.732) |
| Subtotal, new equipment |   |   |   |   |   | 273.1 |   |   |
| 25% of the largest new motor (CEC 430.24) |   |   |   |   |   | 24 |   |   |
| Total new load |   |   |   |   |   | 297.1 |   |   |
| DC-1 (existing 40 HP) comes out after DC-2 is commissioned. No credit is taken for it (load list note 2). Spray booth 3 exhaust fan is existing and was running during the recording (note 3). |   |   |   |   |   |   |   |   |

**Sheet: Results**

| Peak and average by phase |   |   |   |   |   |
|---|---|---|---|---|---|
| 15-minute averages, all 2,988 intervals. Local time. Report Table 4. |   |   |   |   |   |
| Quantity | Peak 15-min | Interval start, local | Interval end, local | Average, full recording | Highest 200 ms value (not used as demand) |
| Phase A (A) | 511.7 | 2026-03-04 11:15 | 2026-03-04 11:30 | 171.632 | 865.7 |
| Phase B (A) | 549.4 | 2026-03-19 09:45 | 2026-03-19 10:00 | 183.922 | 888.5 |
| Phase C (A) | 487.1 | 2026-03-20 09:15 | 2026-03-20 09:30 | 168.216 | 845.7 |
| Neutral (A) | 62.5 | 2026-03-20 12:45 | 2026-03-20 13:00 | 19.1089 | not recorded |
| Real power (kW) | 375.4 | 2026-03-19 09:45 | 2026-03-19 10:00 | 126.073 | not recorded |
| Apparent power (kVA) | 429.8 | 2026-03-19 09:45 | 2026-03-19 10:00 | 146.205 | not recorded |
| Highest loaded phase | Phase B (A) |   |   |   |   |
| Measured demand (A) | 549.4 |   |   |   |   |
| End of peak interval, local | 2026-03-19 10:00 |   |   |   |   |
| Date of peak | 2026-03-19 |   |   |   |   |
| Averages include the 3.5 h planned shutdown on 03/15/2026 (14 zero intervals, real zeros per the field sheet). |   |   |   |   |   |

**Sheet: Daily max**

| Daily maximum 15-minute demand |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Report Appendix A. Local date and time. Each column is its own maximum for the day. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Phase A (A) | Phase B (A) | Phase C (A) | Real power (kW) | Phase B peak, interval ending | Building use | First data row | Intervals | Chart helper: rating line, date | Rating (A) | Peak label |
| 2026-03-02 | 2026-03-02 | 485.9 | 520.9 | 475.5 | 359.2 | 11:00:00 | Regular crew. Recording starts 10:30 | 1 | 54 | 2026-03-02 | 1200 | 511.7 A, 03/04/2026, 15 min ending 11:30 |
| 2026-03-03 | 2026-03-03 | 478.4 | 513.6 | 463.8 | 353.1 | 9:30:00 | Regular crew | 55 | 96 | 2026-04-03 | 1200 | 549.4 A, 03/19/2026, 15 min ending 10:00 |
| 2026-03-04 | 2026-03-04 | 511.7 | 537.8 | 485.3 | 370.7 | 11:30:00 | Regular crew | 151 | 96 |   |   | 487.1 A, 03/20/2026, 15 min ending 09:30 |
| 2026-03-05 | 2026-03-05 | 471.2 | 504.7 | 454.9 | 348.8 | 11:15:00 | Regular crew | 247 | 96 |   |   |   |
| 2026-03-06 | 2026-03-06 | 464.2 | 504.1 | 446.8 | 340.6 | 11:00:00 | Regular crew | 343 | 96 |   |   |   |
| 2026-03-07 | 2026-03-07 | 35.2 | 37 | 38.8 | 25.1 | 17:45:00 | No work | 439 | 96 |   |   |   |
| 2026-03-08 | 2026-03-08 | 34.9 | 37.1 | 38.5 | 25 | 6:15:00 | No work | 535 | 92 |   |   |   |
| 2026-03-09 | 2026-03-09 | 447.2 | 481.8 | 434.7 | 333.9 | 10:15:00 | Regular crew | 627 | 96 |   |   |   |
| 2026-03-10 | 2026-03-10 | 458.7 | 489.8 | 439.8 | 339.4 | 10:45:00 | Regular crew | 723 | 96 |   |   |   |
| 2026-03-11 | 2026-03-11 | 470.8 | 507.5 | 454.7 | 351.4 | 10:45:00 | Regular crew | 819 | 96 |   |   |   |
| 2026-03-12 | 2026-03-12 | 462.6 | 491.2 | 448.2 | 346.1 | 6:45:00 | Regular crew | 915 | 96 |   |   |   |
| 2026-03-13 | 2026-03-13 | 462.5 | 490.2 | 438.3 | 338.7 | 9:45:00 | Regular crew | 1011 | 96 |   |   |   |
| 2026-03-14 | 2026-03-14 | 335.8 | 366.2 | 329.4 | 249.2 | 9:00:00 | Saturday crew | 1107 | 96 |   |   |   |
| 2026-03-15 | 2026-03-15 | 34.1 | 36.5 | 37.9 | 24.6 | 16:30:00 | No work. Planned shutdown 07:00-10:30 | 1203 | 96 |   |   |   |
| 2026-03-16 | 2026-03-16 | 473 | 502.1 | 453.5 | 347.3 | 10:00:00 | Regular crew and second shift | 1299 | 96 |   |   |   |
| 2026-03-17 | 2026-03-17 | 482 | 514.6 | 463.9 | 357.3 | 9:00:00 | Regular crew and second shift | 1395 | 96 |   |   |   |
| 2026-03-18 | 2026-03-18 | 473.8 | 504.5 | 457.3 | 349.1 | 9:45:00 | Regular crew and second shift | 1491 | 96 |   |   |   |
| 2026-03-19 | 2026-03-19 | 508.5 | 549.4 | 484.6 | 375.4 | 10:00:00 | Regular crew and second shift | 1587 | 96 |   |   |   |
| 2026-03-20 | 2026-03-20 | 497.4 | 538.2 | 487.1 | 373.1 | 9:30:00 | Regular crew and second shift | 1683 | 96 |   |   |   |
| 2026-03-21 | 2026-03-21 | 357 | 385.3 | 342.3 | 261.5 | 13:00:00 | Saturday crew | 1779 | 96 |   |   |   |
| 2026-03-22 | 2026-03-22 | 34.6 | 36.7 | 38.3 | 24.7 | 19:15:00 | No work | 1875 | 96 |   |   |   |
| 2026-03-23 | 2026-03-23 | 441.9 | 470.1 | 421.4 | 328.3 | 6:45:00 | Regular crew and second shift | 1971 | 96 |   |   |   |
| 2026-03-24 | 2026-03-24 | 500.8 | 536 | 484.6 | 370.5 | 9:30:00 | Regular crew and second shift | 2067 | 96 |   |   |   |
| 2026-03-25 | 2026-03-25 | 474.2 | 522.1 | 458 | 350.9 | 10:15:00 | Regular crew and second shift | 2163 | 96 |   |   |   |
| 2026-03-26 | 2026-03-26 | 460.2 | 503.5 | 452.5 | 344.5 | 9:30:00 | Regular crew and second shift | 2259 | 96 |   |   |   |
| 2026-03-27 | 2026-03-27 | 494.6 | 524.2 | 473.2 | 364.2 | 9:45:00 | Regular crew and second shift | 2355 | 96 |   |   |   |
| 2026-03-28 | 2026-03-28 | 332.9 | 354.2 | 321.4 | 245.7 | 12:45:00 | Saturday crew | 2451 | 96 |   |   |   |
| 2026-03-29 | 2026-03-29 | 36 | 38.1 | 39.6 | 25.6 | 23:00:00 | No work | 2547 | 96 |   |   |   |
| 2026-03-30 | 2026-03-30 | 443.6 | 469.6 | 422.4 | 324.7 | 11:00:00 | Regular crew | 2643 | 96 |   |   |   |
| 2026-03-31 | 2026-03-31 | 479.4 | 513.8 | 463 | 354.6 | 9:30:00 | Regular crew | 2739 | 96 |   |   |   |
| 2026-04-01 | 2026-04-01 | 473.5 | 514.2 | 459.8 | 354.7 | 7:30:00 | Regular crew | 2835 | 96 |   |   |   |
| 2026-04-02 | 2026-04-02 | 463.8 | 501.9 | 444 | 342.4 | 11:15:00 | Regular crew. Recording stops 14:30 | 2931 | 58 |   |   |   |
| Max |   | 511.7 | 549.4 | 487.1 | 375.4 |   |   |   |   |   |   |   |

**Sheet: Profile**

| Average weekday against average weekend day |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Average of every recorded interval in each 15-minute slot, local time. Amps. Report Figure 5 uses phase B. |   |   |   |   |   |   |   |   |
| Slot | Interval ending | Weekday A | Weekday B | Weekday C | Weekend A | Weekend B | Weekend C | Days in average (wkday / wkend) |
| 1 | 0:15:00 | 30.7739 | 33 | 34.7522 | 25.8375 | 27.8125 | 30.0875 | 23 / 8 |
| 2 | 0:30:00 | 29.5522 | 31.7304 | 33.5826 | 30.175 | 32.2875 | 34.225 | 23 / 8 |
| 3 | 0:45:00 | 30.4652 | 32.6043 | 34.3565 | 26.6875 | 28.5875 | 30.525 | 23 / 8 |
| 4 | 1:00:00 | 30.4783 | 32.5043 | 34.2565 | 26.3625 | 28.35 | 30.5125 | 23 / 8 |
| 5 | 1:15:00 | 29.4826 | 31.6913 | 33.5 | 28.2125 | 30.175 | 32.15 | 23 / 8 |
| 6 | 1:30:00 | 31.213 | 33.4435 | 35.1739 | 28.9 | 31 | 32.925 | 23 / 8 |
| 7 | 1:45:00 | 30.9217 | 33.1261 | 34.8261 | 27.525 | 29.5625 | 31.5625 | 23 / 8 |
| 8 | 2:00:00 | 32.4348 | 34.6783 | 36.2435 | 26.7375 | 28.7625 | 30.775 | 23 / 8 |
| 9 | 2:15:00 | 31.4043 | 33.6348 | 35.3261 | 27.6286 | 29.9 | 31.6714 | 23 / 7 |
| 10 | 2:30:00 | 30.6609 | 32.8435 | 34.5696 | 28.0714 | 29.9857 | 31.9571 | 23 / 7 |
| 11 | 2:45:00 | 30.587 | 32.8609 | 34.5652 | 25.4429 | 27.2857 | 29.7 | 23 / 7 |
| 12 | 3:00:00 | 30.7609 | 32.9391 | 34.587 | 27.5714 | 29.5571 | 31.7571 | 23 / 7 |
| 13 | 3:15:00 | 30.4826 | 32.6696 | 34.3826 | 28.175 | 30.2375 | 32.0375 | 23 / 8 |
| 14 | 3:30:00 | 30.1826 | 32.387 | 34.2043 | 26.2625 | 28.3 | 30.5 | 23 / 8 |
| 15 | 3:45:00 | 30.5913 | 32.7217 | 34.4043 | 26.4375 | 28.55 | 30.6625 | 23 / 8 |
| 16 | 4:00:00 | 31.7913 | 33.987 | 35.5435 | 27.6375 | 29.5 | 31.6375 | 23 / 8 |
| 17 | 4:15:00 | 31.1478 | 33.3696 | 35.0217 | 28.5625 | 30.775 | 32.5 | 23 / 8 |
| 18 | 4:30:00 | 31.287 | 33.4609 | 35.2391 | 29.6875 | 31.875 | 33.6625 | 23 / 8 |
| 19 | 4:45:00 | 30.8 | 32.9913 | 34.7174 | 28.9 | 31 | 32.7125 | 23 / 8 |
| 20 | 5:00:00 | 31.2739 | 33.4913 | 35.1261 | 27.425 | 29.3 | 31.05 | 23 / 8 |
| 21 | 5:15:00 | 52.1609 | 55.8304 | 55.2435 | 28.925 | 30.85 | 32.8375 | 23 / 8 |
| 22 | 5:30:00 | 53.2174 | 57.0043 | 56.2826 | 26.325 | 28.45 | 30.475 | 23 / 8 |
| 23 | 5:45:00 | 53.4174 | 57.013 | 56.5304 | 27.2375 | 28.95 | 31.075 | 23 / 8 |
| 24 | 6:00:00 | 169.752 | 181.709 | 168.3 | 28.6375 | 30.6 | 32.5375 | 23 / 8 |
| 25 | 6:15:00 | 300.957 | 322.03 | 290.248 | 64.8625 | 69.525 | 64.475 | 23 / 8 |
| 26 | 6:30:00 | 387.822 | 414.196 | 373.356 | 114.95 | 122.625 | 112.3 | 23 / 8 |
| 27 | 6:45:00 | 432.261 | 464.309 | 417.283 | 136.075 | 145.088 | 133.975 | 23 / 8 |
| 28 | 7:00:00 | 434.248 | 465.209 | 418.522 | 139.387 | 148.887 | 136.875 | 23 / 8 |
| 29 | 7:15:00 | 434.478 | 465.948 | 418.257 | 135.262 | 143.262 | 131.988 | 23 / 8 |
| 30 | 7:30:00 | 430.717 | 460.543 | 414.822 | 133.35 | 143.137 | 129.65 | 23 / 8 |
| 31 | 7:45:00 | 427.413 | 458.939 | 413.083 | 135.338 | 144.713 | 131.8 | 23 / 8 |
| 32 | 8:00:00 | 428.043 | 458.817 | 411.648 | 134.525 | 144.213 | 130.637 | 23 / 8 |
| 33 | 8:15:00 | 422.748 | 452.787 | 407.139 | 136.025 | 144.363 | 131.05 | 23 / 8 |
| 34 | 8:30:00 | 430.344 | 460.165 | 413.909 | 132.075 | 140.463 | 128.162 | 23 / 8 |
| 35 | 8:45:00 | 427.87 | 458.691 | 411.904 | 136.312 | 146.05 | 132.45 | 23 / 8 |
| 36 | 9:00:00 | 433.991 | 464.144 | 417.543 | 132.012 | 142.875 | 130.162 | 23 / 8 |
| 37 | 9:15:00 | 334.943 | 358.204 | 321.322 | 133.188 | 141.938 | 129.887 | 23 / 8 |
| 38 | 9:30:00 | 448.844 | 482.804 | 434.443 | 133.275 | 142.137 | 130 | 23 / 8 |
| 39 | 9:45:00 | 453.335 | 486.626 | 436.644 | 134.65 | 142.725 | 130.825 | 23 / 8 |
| 40 | 10:00:00 | 452.648 | 484.391 | 435.37 | 130.412 | 140.238 | 127.675 | 23 / 8 |
| 41 | 10:15:00 | 450.248 | 484.713 | 435.648 | 129.6 | 138.537 | 128.15 | 23 / 8 |
| 42 | 10:30:00 | 445.391 | 476.961 | 427.765 | 132.238 | 141.05 | 130.463 | 23 / 8 |
| 43 | 10:45:00 | 446.892 | 477.012 | 430.417 | 138.075 | 146.012 | 135.213 | 24 / 8 |
| 44 | 11:00:00 | 446.858 | 478.829 | 431.017 | 138.688 | 148.438 | 136.463 | 24 / 8 |
| 45 | 11:15:00 | 444.688 | 477.358 | 428.475 | 114.6 | 123.35 | 113.438 | 24 / 8 |
| 46 | 11:30:00 | 441.658 | 473.408 | 425.488 | 115.2 | 124.025 | 114.987 | 24 / 8 |
| 47 | 11:45:00 | 277.262 | 297.337 | 266.7 | 135.113 | 144.75 | 133.35 | 24 / 8 |
| 48 | 12:00:00 | 278.879 | 298.846 | 269.533 | 135.262 | 144.6 | 133.55 | 24 / 8 |
| 49 | 12:15:00 | 376.321 | 404.417 | 363.983 | 134.887 | 145.438 | 133.7 | 24 / 8 |
| 50 | 12:30:00 | 431.062 | 462.35 | 416.446 | 136.037 | 146.75 | 134.8 | 24 / 8 |
| 51 | 12:45:00 | 432.442 | 463.658 | 417.383 | 140.775 | 151.012 | 137.938 | 24 / 8 |
| 52 | 13:00:00 | 429.163 | 461.208 | 413.275 | 143.725 | 154.35 | 139.45 | 24 / 8 |
| 53 | 13:15:00 | 432.246 | 463.646 | 416.429 | 116.35 | 125.838 | 115.125 | 24 / 8 |
| 54 | 13:30:00 | 430.188 | 460.417 | 415.675 | 63.125 | 68.1 | 63.8375 | 24 / 8 |
| 55 | 13:45:00 | 428.154 | 459.729 | 413.6 | 27.6125 | 29.375 | 28.925 | 24 / 8 |
| 56 | 14:00:00 | 387.971 | 416.133 | 375.212 | 28.875 | 31.025 | 30.175 | 24 / 8 |
| 57 | 14:15:00 | 303.663 | 325.846 | 292.696 | 25.6 | 27.3 | 27 | 24 / 8 |

… (39 more rows in the original file)

**Sheet: Peak day**

| Peak day, 15-minute demand |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Day shown: 03/19/2026, local time. Report Figure 4. |   |   |   |   |   |   |   |
| Slot | Interval ending | Phase A (A) | Phase B (A) | Phase C (A) | Real power (kW) | Data row | Chart helper: peak marker (#N/A = not plotted) |
| 1 | 0:15:00 | 29.9 | 31.7 | 33.7 | 21.6 | 1587 | #N/A |
| 2 | 0:30:00 | 27.4 | 29.8 | 31.6 | 20.1 | 1588 | #N/A |
| 3 | 0:45:00 | 27.7 | 29.9 | 31.6 | 20 | 1589 | #N/A |
| 4 | 1:00:00 | 28.8 | 30.7 | 32.7 | 20.7 | 1590 | #N/A |
| 5 | 1:15:00 | 28.1 | 30.1 | 32.3 | 20.7 | 1591 | #N/A |
| 6 | 1:30:00 | 30.9 | 32.7 | 34.8 | 22.6 | 1592 | #N/A |
| 7 | 1:45:00 | 36.9 | 39.6 | 39.7 | 26.5 | 1593 | #N/A |
| 8 | 2:00:00 | 36.3 | 38.7 | 40 | 26.1 | 1594 | #N/A |
| 9 | 2:15:00 | 35.2 | 37.7 | 38.9 | 25.4 | 1595 | #N/A |
| 10 | 2:30:00 | 27.8 | 29.5 | 31.6 | 20.2 | 1596 | #N/A |
| 11 | 2:45:00 | 27.5 | 30.5 | 31.7 | 20.1 | 1597 | #N/A |
| 12 | 3:00:00 | 28.8 | 30.6 | 32.9 | 21 | 1598 | #N/A |
| 13 | 3:15:00 | 36.2 | 39.2 | 40.6 | 26.3 | 1599 | #N/A |
| 14 | 3:30:00 | 29.5 | 32.2 | 33.5 | 21.6 | 1600 | #N/A |
| 15 | 3:45:00 | 26.9 | 29.1 | 30.9 | 19.6 | 1601 | #N/A |
| 16 | 4:00:00 | 27.4 | 29.2 | 31.6 | 19.9 | 1602 | #N/A |
| 17 | 4:15:00 | 29.5 | 31.3 | 33.4 | 21.2 | 1603 | #N/A |
| 18 | 4:30:00 | 37.4 | 39.9 | 41.5 | 26.9 | 1604 | #N/A |
| 19 | 4:45:00 | 28.1 | 29.8 | 31.8 | 20.2 | 1605 | #N/A |
| 20 | 5:00:00 | 28.2 | 30.4 | 32.2 | 20.4 | 1606 | #N/A |
| 21 | 5:15:00 | 58.7 | 64.3 | 61 | 42 | 1607 | #N/A |
| 22 | 5:30:00 | 49.9 | 53.5 | 54 | 35.5 | 1608 | #N/A |
| 23 | 5:45:00 | 58.6 | 61.3 | 60.8 | 41.5 | 1609 | #N/A |
| 24 | 6:00:00 | 170.9 | 180 | 166.9 | 119.5 | 1610 | #N/A |
| 25 | 6:15:00 | 320.1 | 344.3 | 312.5 | 234.2 | 1611 | #N/A |
| 26 | 6:30:00 | 406.5 | 432.1 | 394.5 | 300.5 | 1612 | #N/A |
| 27 | 6:45:00 | 451.3 | 473.8 | 428.2 | 328.9 | 1613 | #N/A |
| 28 | 7:00:00 | 472.6 | 504.9 | 459.2 | 352.3 | 1614 | #N/A |
| 29 | 7:15:00 | 449.8 | 484 | 429 | 332.8 | 1615 | #N/A |
| 30 | 7:30:00 | 434.9 | 465.4 | 424.6 | 325.7 | 1616 | #N/A |
| 31 | 7:45:00 | 461.9 | 489 | 442 | 339.9 | 1617 | #N/A |
| 32 | 8:00:00 | 475.5 | 498.8 | 454 | 350.6 | 1618 | #N/A |
| 33 | 8:15:00 | 480.3 | 500.4 | 449.3 | 347.8 | 1619 | #N/A |
| 34 | 8:30:00 | 461.4 | 488.1 | 441.3 | 338.8 | 1620 | #N/A |
| 35 | 8:45:00 | 448.2 | 482.8 | 430.4 | 331.8 | 1621 | #N/A |
| 36 | 9:00:00 | 452.3 | 495.4 | 433.5 | 343.1 | 1622 | #N/A |
| 37 | 9:15:00 | 354.1 | 371.8 | 337.4 | 255.5 | 1623 | #N/A |
| 38 | 9:30:00 | 461.4 | 496 | 442.5 | 343.8 | 1624 | #N/A |
| 39 | 9:45:00 | 480.9 | 522.6 | 465.5 | 355.1 | 1625 | #N/A |
| 40 | 10:00:00 | 508.5 | 549.4 | 484.6 | 375.4 | 1626 | 549.4 |
| 41 | 10:15:00 | 497.9 | 538.9 | 480.5 | 365.4 | 1627 | #N/A |
| 42 | 10:30:00 | 482.4 | 519.9 | 469.7 | 354.2 | 1628 | #N/A |
| 43 | 10:45:00 | 477.5 | 510.6 | 456.5 | 349.3 | 1629 | #N/A |
| 44 | 11:00:00 | 464.6 | 493 | 439 | 334.8 | 1630 | #N/A |
| 45 | 11:15:00 | 464.6 | 500.5 | 441.3 | 343.7 | 1631 | #N/A |
| 46 | 11:30:00 | 466.7 | 496.6 | 451.7 | 341.3 | 1632 | #N/A |
| 47 | 11:45:00 | 287.6 | 303.3 | 277.6 | 207.8 | 1633 | #N/A |
| 48 | 12:00:00 | 277.9 | 305.5 | 269.4 | 204.1 | 1634 | #N/A |
| 49 | 12:15:00 | 392 | 428.4 | 378.4 | 293.3 | 1635 | #N/A |
| 50 | 12:30:00 | 446.6 | 478 | 427 | 332.7 | 1636 | #N/A |
| 51 | 12:45:00 | 444.8 | 479.5 | 434.4 | 333.5 | 1637 | #N/A |
| 52 | 13:00:00 | 440.8 | 478.3 | 430.2 | 330.1 | 1638 | #N/A |
| 53 | 13:15:00 | 423.8 | 452.4 | 407.7 | 315.5 | 1639 | #N/A |
| 54 | 13:30:00 | 443.5 | 475.2 | 430.5 | 329.3 | 1640 | #N/A |
| 55 | 13:45:00 | 462.7 | 487.9 | 445.5 | 340.9 | 1641 | #N/A |
| 56 | 14:00:00 | 392.8 | 417.7 | 375 | 289.1 | 1642 | #N/A |
| 57 | 14:15:00 | 296.1 | 316.6 | 291.4 | 216.2 | 1643 | #N/A |

… (39 more rows in the original file)

**Sheet: Charts**

- Charts
- Source: Calculation tab, lines 1, 2, 4, 12 and 18.
- Source: Data tab, MSB-62\_logger\_export.csv, S/N PL3-20417.
- Source: Peak day tab, from MSB-62\_logger\_export.csv.

(6 charts on this sheet)

**Sheet: Checks**

| Recording details and data checks |   |   |   |   |   |
|---|---|---|---|---|---|
|   | Clock |   |   |   |   |
|   | Logger clock | UTC-08:00, no DST |   |   |   |
|   | Daylight saving time starts | 2026-03-08 02:00 |   |   |   |
|   | Check | Found | Expected | Result | Note |
| 1 | Number of records | 2988 | 2988 | OK | Logger export header |
| 2 | Steps that are not 15 minutes (gaps or repeats) | 0 | 0 | OK | Continuous recording |
| 3 | Recording start, local | 2026-03-02 10:30 | 2026-03-02 10:30 | OK | Logger start 10:30, before daylight saving |
| 4 | Recording stop, local | 2026-04-02 14:30 | 2026-04-02 14:30 | OK | Field sheet: removed 14:30. Export header says 13:30, which is standard time. |
| 5 | First dead interval starts, local | 2026-03-15 07:00 | 2026-03-15 07:00 | OK | Field sheet: shutdown 07:00-10:30. Confirms the clock shift. |
| 6 | Zero intervals x 0.25 h | 3.5 | 3.5 | OK | Shutdown length per field sheet |
| 7 | Highest phase at install, 15 min ending 11:00 | Phase B (A) | Phase B (A) | OK | CEC 220.87 Exc.: highest loaded phase at the start |
| 8 | kVA against V x I, largest difference | 0.0933 | &lt; 0.5 | OK | Under 0.5 kVA: current, voltage and kVA columns agree |
| 9 | Figure 1 blocks add up to the rating | 1200 | 1200 | OK |   |
|   | Logger against clamp meter at install, 10:58 |   |   |   |   |
|   | Leg | Logger (A) | Clamp meter (A) | Difference | Source |
|   | Phase A | 487 | 491 | -0.0081 | Field data sheet |
|   | Phase B | 519 | 515 | 0.0078 | Field data sheet |
|   | Phase C | 477 | 479 | -0.0042 | Field data sheet |
|   | Neutral | 45 | 46 | -0.0217 | Field data sheet |
|   | Logger export header, as recorded |   |   |   |   |
|   | Session | MSB-62 MAIN |   |   |   |
|   | Logger | 3-phase power logger, S/N PL3-20417, FW 4.12 |   |   |   |
|   | Connection | 3-ph 4-wire wye, 3 flex CTs + neutral, 3000 A range |   |   |   |
|   | Nominal | 480Y/277 V, 60 Hz |   |   |   |
|   | Interval | 15 min (timestamps = END of interval) |   |   |   |
|   | Clock | UTC-08:00, DST adjust OFF |   |   |   |
|   | Start | 03/02/2026 10:30 |   |   |   |
|   | Stop | 04/02/2026 13:30 |   |   |   |
|   | Records | 2988 |   |   |   |
|   | Avg columns | true-RMS average over interval |   |   |   |
|   | Max columns | highest 200 ms RMS value in interval |   |   |   |

**Sheet: Data**

| Recorded data, MSB-62 main |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns B to P are the logger export, unchanged (logger clock = UTC-08:00 all the way through, timestamp = END of interval). Columns Q to V are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Local time = logger time before 03/08/2026 02:00, logger time + 1 h after (daylight saving). Source: MSB-62\_logger\_export.csv |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rec. | Date | Time | IA avg (A) | IB avg (A) | IC avg (A) | IN avg (A) | IA max (A) | IB max (A) | IC max (A) | VAB avg (V) | VBC avg (V) | VCA avg (V) | P total (kW) | S total (kVA) | PF |
| 1 | 2026-03-02 | 10:45 | 453.2 | 483.6 | 436 | 46.1 | 523.7 | 558.9 | 503.9 | 485 | 483.2 | 484.4 | 337.5 | 383.8 | 0.879 |
| 2 | 2026-03-02 | 11:00 | 485.9 | 520.9 | 475.5 | 46.1 | 614.7 | 651.2 | 605.4 | 482.9 | 482.1 | 483.1 | 359.2 | 413.1 | 0.87 |
| 3 | 2026-03-02 | 11:15 | 457.9 | 493.5 | 446.4 | 45.7 | 507.6 | 547.1 | 494.9 | 483.4 | 482 | 482.7 | 342.1 | 389.6 | 0.878 |
| 4 | 2026-03-02 | 11:30 | 437.9 | 475.7 | 427.3 | 47.4 | 783.8 | 830.9 | 771.6 | 482.7 | 481.1 | 482.3 | 326.8 | 373.2 | 0.876 |
| 5 | 2026-03-02 | 11:45 | 266.7 | 287 | 260.1 | 29.7 | 445.1 | 463.9 | 432.3 | 484.5 | 483.2 | 484.1 | 193.2 | 227.4 | 0.85 |
| 6 | 2026-03-02 | 12:00 | 267.4 | 287.4 | 258.3 | 31.2 | 287.9 | 309.5 | 278.1 | 484.5 | 483 | 484.2 | 194.5 | 227.2 | 0.856 |
| 7 | 2026-03-02 | 12:15 | 379.9 | 404 | 363.8 | 40.8 | 413.2 | 439.4 | 395.6 | 483.5 | 482.1 | 482.8 | 278.2 | 319.9 | 0.87 |
| 8 | 2026-03-02 | 12:30 | 437.8 | 467.9 | 427.6 | 40.6 | 466.3 | 498.4 | 455.5 | 482.6 | 481.4 | 482 | 320 | 371 | 0.862 |
| 9 | 2026-03-02 | 12:45 | 460.2 | 489.2 | 440.8 | 46.5 | 490.8 | 521.8 | 470.2 | 483.4 | 481.7 | 482.9 | 336.1 | 387.4 | 0.867 |
| 10 | 2026-03-02 | 13:00 | 470.2 | 504.9 | 446.3 | 54.3 | 517.2 | 555.4 | 490.8 | 484.7 | 483 | 483.9 | 346.2 | 397.1 | 0.872 |
| 11 | 2026-03-02 | 13:15 | 441.9 | 481.9 | 425.6 | 53.6 | 754.8 | 788.8 | 736.7 | 482.5 | 481.5 | 482.5 | 328.5 | 375.6 | 0.874 |
| 12 | 2026-03-02 | 13:30 | 423.7 | 455.3 | 415.1 | 39 | 766.8 | 817.9 | 751.6 | 484.6 | 482.6 | 483.9 | 310.2 | 361.4 | 0.858 |
| 13 | 2026-03-02 | 13:45 | 415.4 | 449.8 | 399.1 | 49.7 | 460.7 | 498.9 | 442.7 | 482.9 | 481.3 | 481.9 | 309.7 | 351.9 | 0.88 |
| 14 | 2026-03-02 | 14:00 | 389.2 | 412.5 | 376.9 | 35.8 | 672.7 | 703.7 | 652.5 | 484.6 | 483.5 | 484.5 | 292.9 | 329.5 | 0.889 |
| 15 | 2026-03-02 | 14:15 | 315.7 | 338.4 | 302.4 | 36.9 | 342.7 | 367.2 | 328.2 | 484.9 | 483.2 | 484.3 | 233.7 | 267.3 | 0.874 |
| 16 | 2026-03-02 | 14:30 | 172 | 186.8 | 166.3 | 24.9 | 183.5 | 199.3 | 177.4 | 487.2 | 485.3 | 486.5 | 123 | 147.4 | 0.834 |
| 17 | 2026-03-02 | 14:45 | 55 | 57.7 | 52.4 | 7.7 | 58.8 | 61.7 | 56 | 488.5 | 487.7 | 488 | 37.9 | 46.5 | 0.814 |
| 18 | 2026-03-02 | 15:00 | 47.5 | 51.3 | 45.7 | 7.3 | 53.1 | 57.4 | 51.1 | 488 | 486.5 | 487.5 | 32.8 | 40.6 | 0.808 |
| 19 | 2026-03-02 | 15:15 | 47 | 50.2 | 45.9 | 6.1 | 52.1 | 55.6 | 50.9 | 486.2 | 484.8 | 485.7 | 32.1 | 40.1 | 0.801 |
| 20 | 2026-03-02 | 15:30 | 48.1 | 50.4 | 46.3 | 6.5 | 51.1 | 53.5 | 49.2 | 487.2 | 485.7 | 486.8 | 33.3 | 40.7 | 0.819 |
| 21 | 2026-03-02 | 15:45 | 45.9 | 49.9 | 45.1 | 7.1 | 49.3 | 53.6 | 48.5 | 485.2 | 483.7 | 484.8 | 31.6 | 39.4 | 0.801 |
| 22 | 2026-03-02 | 16:00 | 53.8 | 58.2 | 52.2 | 7.1 | 61.1 | 66.1 | 59.3 | 487.8 | 486.3 | 487.3 | 37.1 | 46.2 | 0.803 |
| 23 | 2026-03-02 | 16:15 | 47.1 | 50.6 | 45.1 | 6.9 | 52.2 | 56.1 | 50 | 484.6 | 483.6 | 484 | 32.2 | 39.9 | 0.806 |
| 24 | 2026-03-02 | 16:30 | 53.4 | 57.9 | 52.6 | 6.8 | 58.3 | 63.2 | 57.4 | 488.2 | 486.7 | 487.8 | 37.9 | 46.1 | 0.821 |
| 25 | 2026-03-02 | 16:45 | 54.5 | 57.6 | 52 | 7 | 60.2 | 63.6 | 57.5 | 486.3 | 484.9 | 485.9 | 37.3 | 46 | 0.811 |
| 26 | 2026-03-02 | 17:00 | 53.7 | 57.9 | 51.4 | 7.4 | 59.7 | 64.3 | 57.1 | 486.9 | 485.6 | 486 | 37.1 | 45.8 | 0.81 |
| 27 | 2026-03-02 | 17:15 | 53.6 | 58 | 51.3 | 8.5 | 59.6 | 64.6 | 57 | 486.5 | 485.1 | 486.1 | 37.4 | 45.7 | 0.817 |
| 28 | 2026-03-02 | 17:30 | 47.6 | 49.4 | 44.9 | 6.8 | 53.7 | 55.8 | 50.7 | 486.3 | 484.8 | 485.7 | 32.3 | 39.8 | 0.812 |
| 29 | 2026-03-02 | 17:45 | 49.2 | 52.7 | 48.2 | 6.3 | 55.2 | 59 | 54.1 | 486.2 | 485.2 | 485.9 | 34.3 | 42.1 | 0.815 |
| 30 | 2026-03-02 | 18:00 | 48.5 | 51.7 | 46.8 | 6.3 | 53.2 | 56.7 | 51.3 | 488.2 | 486.4 | 487.5 | 33.4 | 41.4 | 0.807 |
| 31 | 2026-03-02 | 18:15 | 25.2 | 26.6 | 29.1 | 4.6 | 28 | 29.5 | 32.3 | 487.7 | 486.4 | 487.4 | 18.4 | 22.8 | 0.811 |
| 32 | 2026-03-02 | 18:30 | 26.4 | 28.2 | 30.5 | 5.5 | 28.9 | 30.8 | 33.3 | 486.4 | 485.5 | 486.1 | 19.2 | 23.9 | 0.805 |
| 33 | 2026-03-02 | 18:45 | 26.9 | 29 | 31 | 4.6 | 28.8 | 31 | 33.1 | 486.2 | 485.3 | 486.1 | 19.5 | 24.4 | 0.801 |
| 34 | 2026-03-02 | 19:00 | 24.9 | 26.6 | 28.7 | 3.2 | 26.6 | 28.4 | 30.7 | 487.4 | 486.4 | 487.3 | 18.4 | 22.6 | 0.815 |
| 35 | 2026-03-02 | 19:15 | 26 | 27.7 | 29.6 | 4.9 | 28.9 | 30.8 | 32.9 | 485.6 | 484.4 | 485.1 | 18.8 | 23.3 | 0.808 |
| 36 | 2026-03-02 | 19:30 | 27.2 | 28.6 | 30.9 | 5.4 | 31.3 | 32.9 | 35.5 | 485.5 | 484.1 | 485 | 19.5 | 24.3 | 0.804 |
| 37 | 2026-03-02 | 19:45 | 32.7 | 34.9 | 36.5 | 4.9 | 35 | 37.3 | 39 | 487.4 | 486.6 | 487.3 | 23.5 | 29.3 | 0.805 |
| 38 | 2026-03-02 | 20:00 | 30.3 | 32.4 | 34 | 4.9 | 32.2 | 34.4 | 36.2 | 487.6 | 486.5 | 487.1 | 21.9 | 27.2 | 0.806 |
| 39 | 2026-03-02 | 20:15 | 25.3 | 27.1 | 29.5 | 4.3 | 28.4 | 30.4 | 33.2 | 486.5 | 485 | 486 | 18.4 | 23 | 0.8 |
| 40 | 2026-03-02 | 20:30 | 27 | 28.3 | 30.5 | 5 | 30.1 | 31.5 | 33.9 | 486.7 | 485.1 | 485.8 | 19.5 | 24.1 | 0.81 |
| 41 | 2026-03-02 | 20:45 | 25.7 | 27.8 | 30 | 5.7 | 27.9 | 30.2 | 32.7 | 487 | 485.5 | 486.4 | 18.9 | 23.4 | 0.808 |
| 42 | 2026-03-02 | 21:00 | 25.8 | 27.9 | 30.1 | 4.8 | 27.9 | 30.2 | 32.5 | 487.9 | 486.6 | 487.1 | 19 | 23.6 | 0.806 |
| 43 | 2026-03-02 | 21:15 | 25.8 | 27.8 | 30.2 | 4.6 | 28.8 | 31 | 33.7 | 486.3 | 484.7 | 486 | 18.9 | 23.5 | 0.804 |
| 44 | 2026-03-02 | 21:30 | 33.8 | 36.6 | 37.4 | 5.4 | 37.3 | 40.4 | 41.3 | 486.6 | 485.3 | 485.7 | 24.1 | 30.2 | 0.797 |
| 45 | 2026-03-02 | 21:45 | 27 | 28.9 | 30.7 | 4.8 | 28.8 | 30.8 | 32.7 | 486.8 | 485.2 | 486.5 | 19.9 | 24.3 | 0.819 |
| 46 | 2026-03-02 | 22:00 | 25.6 | 27.5 | 29.6 | 4.3 | 28.2 | 30.3 | 32.7 | 486.8 | 485.2 | 485.9 | 18.8 | 23.2 | 0.811 |
| 47 | 2026-03-02 | 22:15 | 23.4 | 25.3 | 27.5 | 4.6 | 25.7 | 27.8 | 30.3 | 488.1 | 486.7 | 487.6 | 17.5 | 21.4 | 0.818 |
| 48 | 2026-03-02 | 22:30 | 32.6 | 35.1 | 36.7 | 4.6 | 36.3 | 39 | 40.8 | 485.4 | 483.9 | 484.7 | 23.7 | 29.2 | 0.812 |
| 49 | 2026-03-02 | 22:45 | 32.9 | 35.6 | 36.9 | 4 | 35.7 | 38.6 | 40.1 | 486.9 | 485.6 | 486.6 | 23.8 | 29.6 | 0.804 |
| 50 | 2026-03-02 | 23:00 | 25.2 | 27 | 29.6 | 5.5 | 27.9 | 29.9 | 32.7 | 487.1 | 485.9 | 486.6 | 18.6 | 23 | 0.811 |
| 51 | 2026-03-02 | 23:15 | 24.7 | 26.3 | 28.2 | 4.6 | 28.6 | 30.4 | 32.6 | 486.3 | 484.7 | 486 | 18 | 22.2 | 0.81 |
| 52 | 2026-03-02 | 23:30 | 31.5 | 33.6 | 35.3 | 3.7 | 33.7 | 35.9 | 37.7 | 484.9 | 483.6 | 484.4 | 22.5 | 28 | 0.802 |
| 53 | 2026-03-02 | 23:45 | 25.9 | 27.7 | 30.4 | 5.8 | 29 | 31 | 33.9 | 486.3 | 484.8 | 485.9 | 18.8 | 23.6 | 0.797 |
| 54 | 2026-03-03 | 00:00 | 26.6 | 28.8 | 31 | 4.3 | 29.3 | 31.8 | 34.1 | 486.6 | 485.2 | 486.1 | 19.5 | 24.2 | 0.806 |
| 55 | 2026-03-03 | 00:15 | 28.9 | 30.9 | 33 | 4.4 | 31.4 | 33.7 | 35.9 | 487.9 | 486.5 | 486.8 | 20.7 | 26.1 | 0.793 |
| 56 | 2026-03-03 | 00:30 | 35.6 | 38 | 39.3 | 4.5 | 39.5 | 42.3 | 43.7 | 488.1 | 486.5 | 487.3 | 25.9 | 31.8 | 0.815 |

… (2,932 more rows and more columns in the original file)
