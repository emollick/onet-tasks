# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BAS\_RTU\_runtime\_Bldg62.csv

[Open the file](inputs/BAS_RTU_runtime_Bldg62.csv) · CSV table, 1 KB

| Report | Equipment runtime totals |   |   |   |
|---|---|---|---|---|
| Building | 62 - Scenic Mill |   |   |   |
| From | 03/02/2026 00:00 |   |   |   |
| To | 04/03/2026 00:00 |   |   |   |
| Run by | O. Howard, HVAC Controls |   |   |   |
| Run date | 04/06/2026 |   |   |   |
| Unit | Point | Runtime (h) | Starts | Remark |
| RTU-1 | Supply fan status | 386.4 | 27 |   |
| RTU-1 | Compressor 1 status | 0.0 | 0 | Cooling locked out thru 04/15 (seasonal) |
| RTU-1 | Compressor 2 status | 0.0 | 0 | Cooling locked out thru 04/15 (seasonal) |
| RTU-1 | Condenser fan status | 0.0 | 0 |   |
| RTU-1 | Gas heat status | 61.2 | 116 |   |
| RTU-2 | Supply fan status | 386.2 | 27 |   |
| RTU-2 | Compressor 1 status | 0.0 | 0 | Cooling locked out thru 04/15 (seasonal) |
| RTU-2 | Compressor 2 status | 0.0 | 0 | Cooling locked out thru 04/15 (seasonal) |
| RTU-2 | Condenser fan status | 0.0 | 0 |   |
| RTU-2 | Gas heat status | 58.7 | 111 |   |
| RTU-3 | Supply fan status | 383.9 | 28 |   |
| RTU-3 | Compressor 1 status | 0.0 | 0 | Cooling locked out thru 04/15 (seasonal) |
| RTU-3 | Compressor 2 status | 0.0 | 0 | Cooling locked out thru 04/15 (seasonal) |
| RTU-3 | Condenser fan status | 0.0 | 0 |   |
| RTU-3 | Gas heat status | 40.1 | 76 |   |
| RTU-4 | Supply fan status | 385.1 | 27 |   |
| RTU-4 | Compressor 1 status | 0.0 | 0 | Cooling locked out thru 04/15 (seasonal) |
| RTU-4 | Compressor 2 status | 0.0 | 0 | Cooling locked out thru 04/15 (seasonal) |
| RTU-4 | Condenser fan status | 0.0 | 0 |   |
| RTU-4 | Gas heat status | 35.6 | 67 |   |

## E-601\_single\_line\_Bldg62.pdf

[Open the file](inputs/E-601_single_line_Bldg62.pdf) · PDF, 6 KB

```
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

## FE-26-031\_new\_load\_list\_RevB.xlsx

[Open the file](inputs/FE-26-031_new_load_list_RevB.xlsx) · Excel workbook, 6 KB

**Sheet: New loads**

| RIDGEMOOR STUDIOS - FACILITIES ENGINEERING |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Bldg 62 Scenic Mill - Equipment Upgrade, Project FE-26-031 |   |   |   |   |   |   |   |   |   |   |
| New load list, Rev B, 04/13/2026   By: E. Tesfaye |   |   |   |   |   |   |   |   |   |   |
| Tag | Description | Volts | Ph | HP | FLC, CEC T430.250 (A) | Nameplate FLA (A) | Calc. load (kVA) | Starting | Ckt on DP-HM4 | Remarks |
| DC-2 | Dust collector, baghouse, roof of annex | 480 | 3 | 75 | 96 |   |   | Soft starter | 1 | Replaces DC-1 |
| CNC-3 | 5-axis router, 5 ft x 12 ft table | 480 | 3 |   |   | 71 |   | Integral drives | 3 | Vendor single-point connection, vac pump included |
| AC-3 | Rotary screw air compressor | 480 | 3 | 40 | 52 |   |   | Wye-delta | 5 | Runs with AC-1 and AC-2, not standby |
| MAU-2 | Make-up air fan, spray booth 3 | 480 | 3 | 15 | 21 |   |   | Comb. starter | 7 | Gas-fired heat |
| T-62M | 45 kVA xfmr, 480-208Y/120 V, panel LP4 | 480 | 3 |   |   |   | 27.5 | - | 9 | Bench receptacles and LED task lights, load balanced |
| Notes: |   |   |   |   |   |   |   |   |   |   |
| 1. All new loads feed from new panel DP-HM4 (400 A), on a new 400 A breaker in the SPACE at MSB-62 ckt 9. |   |   |   |   |   |   |   |   |   |   |
| 2. DC-1 (existing 40 HP) comes out after DC-2 is commissioned. Take no credit for it in the load study. |   |   |   |   |   |   |   |   |   |   |
| 3. Spray booth 3 exhaust fan is existing and was running during the recording. |   |   |   |   |   |   |   |   |   |   |
| 4. Rev B: CNC-3 nameplate changed from 64 A to 71 A per vendor submittal 04/09/2026. |   |   |   |   |   |   |   |   |   |   |

## FE-STD-14\_load\_study\_reports.pdf

[Open the file](inputs/FE-STD-14_load_study_reports.pdf) · PDF, 4 KB

```
FE-STD-14 Rev 3  |  Effective 01/05/2026  |  Ridgemoor Studios Facilities Engineering
Page 1
FE-STD-14 Electrical Load Study Reports
Rev 3, 01/05/2026. Approved: A. Mejia, Manager, Facilities Engineering. Rev 3 updates code references to the 2025
California Electrical Code (CEC).
1. Use
1.1  Required when load is added to an existing switchboard, panel or feeder and there is no 12-month demand record
for it. Most lot buildings are not submetered, so this is the usual case.
1.2  Method is CEC 220.87, Exception: 30-day minimum continuous recording, 15-minute demand. Not allowed where
the building has solar, wind or peak shaving; the report has to state that none is present.
2. Calculation
2.1  Measured demand. Highest 15-minute average current on the highest loaded phase during the recording.
2.2  Seasonal load. Add the larger of heating or cooling if it did not run during the recording. Use compressor RLA plus
condenser fan FLA, all units, no diversity. Do not add anything that was already running and measured.
2.3  Existing load = (measured demand + seasonal load) x 125%.
2.4  New load. Three-phase motors at CEC Table 430.250 current; other equipment at nameplate FLA or calculated
kVA. Add 25% of the largest new motor (CEC 430.24). Add all in amps at 480 V, three-phase.
2.5  Total = existing load + new load. Compare with the lowest of main breaker trip rating, bus rating and conductor
ampacity at 75 C. Check the supply transformer kVA as well.
2.6  Carry one decimal through the calculation. Round the total and the remaining capacity to whole amps.
3. Report contents
3.1  Letter size, portrait. Title block data on the cover: report number, project number, building, equipment, date,
prepared by, checked by, engineer of record with blank space for seal.
3.2  Summary on the first page after the cover, or on the cover: the answer, the total, the rating, the remaining capacity.
3.3  Equipment and recording: what was metered and where, instrument and calibration, start and stop, interval,
building use during the recording, anything unusual in the record.
3.4  Results, with charts and a table of peak and average by phase.
3.5  Calculation, laid out line by line with the source of each number.
3.6  Conclusion and conditions.
3.7  Appendix A: daily maximum 15-minute demand, each phase and kW. Appendix B: field data sheet and single-line
diagram.
4. Charts
4.1  As a minimum: (a) 15-minute demand for the full recording, (b) the peak day, (c) average weekday against average
weekend day by time of day.
4.2  Show current from zero. Show the equipment rating on (a). Mark the peak with its value, date and time.
4.3  Show local time. Title, axis titles with units, figure number and data source on every chart.
4.4  Plan check scans in black and white. Phases and series have to be readable without color (line type, weight or
direct label).
5. Workbook
5.1  File the Excel workbook with the report: recorded data, calculation with live formulas, and charts. File name is the
report number.
```

## M-501\_RTU\_schedule.pdf

[Open the file](inputs/M-501_RTU_schedule.pdf) · PDF, 3 KB

```
Extract from sheet M-501, Bldg 62 Scenic Mill, Record drawing 06/14/2019
Page 1
ROOFTOP UNIT SCHEDULE
Building 62, Scenic Mill. Sheet M-501 (extract)
Tag
Serves
Nom.
tons
Volts/Ph
Compr.
qty
RLA
each
LRA
each
Cond.
fan qty
FLA
each
Supply
fan HP
Supply
fan FLA
Gas heat
input
(MBH)
Comb.
blower
FLA
MCA
MOCP
RTU-1
Mill floor, east
20
480/3
2
15.4
110
2
1.9
5
7.6
360
0.6
46.1
60
RTU-2
Mill floor, west
20
480/3
2
15.4
110
2
1.9
5
7.6
360
0.6
46.1
60
RTU-3
Paint and finishing
12.5
480/3
2
9.7
62
2
1.4
3
4.8
224
0.6
29.4
35
RTU-4
Offices and drafting loft
7.5
480/3
2
6.1
41
1
1.4
2
3.4
150
0.6
18.5
20
NOTES:
1. All units fed from panel HM3, MSB-62 ckt 3. Single-point power connection.
2. All currents in amps at 480 V, three-phase, balanced.
3. Supply fans run continuously during occupied hours for code minimum ventilation.
4. Gas-fired heat. No electric resistance heat in this building.
5. Factory economizer on each unit. Cooling enable through BAS.
```

## MSB-62\_field\_data\_sheet.pdf

[Open the file](inputs/MSB-62_field_data_sheet.pdf) · PDF, 4 KB

```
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
```

## MSB-62\_logger\_export.csv

[Open the file](inputs/MSB-62_logger_export.csv) · CSV table, 262 KB

| Session | MSB-62 MAIN |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Logger | 3-phase power logger, S/N PL3-20417, FW 4.12 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Connection | 3-ph 4-wire wye, 3 flex CTs + neutral, 3000 A range |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nominal | 480Y/277 V, 60 Hz |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Interval | 15 min (timestamps = END of interval) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clock | UTC-08:00, DST adjust OFF |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start | 03/02/2026 10:30 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stop | 04/02/2026 13:30 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Records | 2988 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Avg columns | true-RMS average over interval |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Max columns | highest 200 ms RMS value in interval |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Time | IA avg (A) | IB avg (A) | IC avg (A) | IN avg (A) | IA max (A) | IB max (A) | IC max (A) | VAB avg (V) | VBC avg (V) | VCA avg (V) | P total (kW) | S total (kVA) | PF |
| 03/02/2026 | 10:45 | 453.2 | 483.6 | 436.0 | 46.1 | 523.7 | 558.9 | 503.9 | 485.0 | 483.2 | 484.4 | 337.5 | 383.8 | 0.879 |
| 03/02/2026 | 11:00 | 485.9 | 520.9 | 475.5 | 46.1 | 614.7 | 651.2 | 605.4 | 482.9 | 482.1 | 483.1 | 359.2 | 413.1 | 0.870 |
| 03/02/2026 | 11:15 | 457.9 | 493.5 | 446.4 | 45.7 | 507.6 | 547.1 | 494.9 | 483.4 | 482.0 | 482.7 | 342.1 | 389.6 | 0.878 |
| 03/02/2026 | 11:30 | 437.9 | 475.7 | 427.3 | 47.4 | 783.8 | 830.9 | 771.6 | 482.7 | 481.1 | 482.3 | 326.8 | 373.2 | 0.876 |
| 03/02/2026 | 11:45 | 266.7 | 287.0 | 260.1 | 29.7 | 445.1 | 463.9 | 432.3 | 484.5 | 483.2 | 484.1 | 193.2 | 227.4 | 0.850 |
| 03/02/2026 | 12:00 | 267.4 | 287.4 | 258.3 | 31.2 | 287.9 | 309.5 | 278.1 | 484.5 | 483.0 | 484.2 | 194.5 | 227.2 | 0.856 |
| 03/02/2026 | 12:15 | 379.9 | 404.0 | 363.8 | 40.8 | 413.2 | 439.4 | 395.6 | 483.5 | 482.1 | 482.8 | 278.2 | 319.9 | 0.870 |
| 03/02/2026 | 12:30 | 437.8 | 467.9 | 427.6 | 40.6 | 466.3 | 498.4 | 455.5 | 482.6 | 481.4 | 482.0 | 320.0 | 371.0 | 0.862 |
| 03/02/2026 | 12:45 | 460.2 | 489.2 | 440.8 | 46.5 | 490.8 | 521.8 | 470.2 | 483.4 | 481.7 | 482.9 | 336.1 | 387.4 | 0.867 |
| 03/02/2026 | 13:00 | 470.2 | 504.9 | 446.3 | 54.3 | 517.2 | 555.4 | 490.8 | 484.7 | 483.0 | 483.9 | 346.2 | 397.1 | 0.872 |
| 03/02/2026 | 13:15 | 441.9 | 481.9 | 425.6 | 53.6 | 754.8 | 788.8 | 736.7 | 482.5 | 481.5 | 482.5 | 328.5 | 375.6 | 0.874 |
| 03/02/2026 | 13:30 | 423.7 | 455.3 | 415.1 | 39.0 | 766.8 | 817.9 | 751.6 | 484.6 | 482.6 | 483.9 | 310.2 | 361.4 | 0.858 |
| 03/02/2026 | 13:45 | 415.4 | 449.8 | 399.1 | 49.7 | 460.7 | 498.9 | 442.7 | 482.9 | 481.3 | 481.9 | 309.7 | 351.9 | 0.880 |
| 03/02/2026 | 14:00 | 389.2 | 412.5 | 376.9 | 35.8 | 672.7 | 703.7 | 652.5 | 484.6 | 483.5 | 484.5 | 292.9 | 329.5 | 0.889 |
| 03/02/2026 | 14:15 | 315.7 | 338.4 | 302.4 | 36.9 | 342.7 | 367.2 | 328.2 | 484.9 | 483.2 | 484.3 | 233.7 | 267.3 | 0.874 |
| 03/02/2026 | 14:30 | 172.0 | 186.8 | 166.3 | 24.9 | 183.5 | 199.3 | 177.4 | 487.2 | 485.3 | 486.5 | 123.0 | 147.4 | 0.834 |
| 03/02/2026 | 14:45 | 55.0 | 57.7 | 52.4 | 7.7 | 58.8 | 61.7 | 56.0 | 488.5 | 487.7 | 488.0 | 37.9 | 46.5 | 0.814 |
| 03/02/2026 | 15:00 | 47.5 | 51.3 | 45.7 | 7.3 | 53.1 | 57.4 | 51.1 | 488.0 | 486.5 | 487.5 | 32.8 | 40.6 | 0.808 |
| 03/02/2026 | 15:15 | 47.0 | 50.2 | 45.9 | 6.1 | 52.1 | 55.6 | 50.9 | 486.2 | 484.8 | 485.7 | 32.1 | 40.1 | 0.801 |
| 03/02/2026 | 15:30 | 48.1 | 50.4 | 46.3 | 6.5 | 51.1 | 53.5 | 49.2 | 487.2 | 485.7 | 486.8 | 33.3 | 40.7 | 0.819 |
| 03/02/2026 | 15:45 | 45.9 | 49.9 | 45.1 | 7.1 | 49.3 | 53.6 | 48.5 | 485.2 | 483.7 | 484.8 | 31.6 | 39.4 | 0.801 |
| 03/02/2026 | 16:00 | 53.8 | 58.2 | 52.2 | 7.1 | 61.1 | 66.1 | 59.3 | 487.8 | 486.3 | 487.3 | 37.1 | 46.2 | 0.803 |
| 03/02/2026 | 16:15 | 47.1 | 50.6 | 45.1 | 6.9 | 52.2 | 56.1 | 50.0 | 484.6 | 483.6 | 484.0 | 32.2 | 39.9 | 0.806 |
| 03/02/2026 | 16:30 | 53.4 | 57.9 | 52.6 | 6.8 | 58.3 | 63.2 | 57.4 | 488.2 | 486.7 | 487.8 | 37.9 | 46.1 | 0.821 |
| 03/02/2026 | 16:45 | 54.5 | 57.6 | 52.0 | 7.0 | 60.2 | 63.6 | 57.5 | 486.3 | 484.9 | 485.9 | 37.3 | 46.0 | 0.811 |
| 03/02/2026 | 17:00 | 53.7 | 57.9 | 51.4 | 7.4 | 59.7 | 64.3 | 57.1 | 486.9 | 485.6 | 486.0 | 37.1 | 45.8 | 0.810 |
| 03/02/2026 | 17:15 | 53.6 | 58.0 | 51.3 | 8.5 | 59.6 | 64.6 | 57.0 | 486.5 | 485.1 | 486.1 | 37.4 | 45.7 | 0.817 |
| 03/02/2026 | 17:30 | 47.6 | 49.4 | 44.9 | 6.8 | 53.7 | 55.8 | 50.7 | 486.3 | 484.8 | 485.7 | 32.3 | 39.8 | 0.812 |
| 03/02/2026 | 17:45 | 49.2 | 52.7 | 48.2 | 6.3 | 55.2 | 59.0 | 54.1 | 486.2 | 485.2 | 485.9 | 34.3 | 42.1 | 0.815 |
| 03/02/2026 | 18:00 | 48.5 | 51.7 | 46.8 | 6.3 | 53.2 | 56.7 | 51.3 | 488.2 | 486.4 | 487.5 | 33.4 | 41.4 | 0.807 |
| 03/02/2026 | 18:15 | 25.2 | 26.6 | 29.1 | 4.6 | 28.0 | 29.5 | 32.3 | 487.7 | 486.4 | 487.4 | 18.4 | 22.8 | 0.811 |
| 03/02/2026 | 18:30 | 26.4 | 28.2 | 30.5 | 5.5 | 28.9 | 30.8 | 33.3 | 486.4 | 485.5 | 486.1 | 19.2 | 23.9 | 0.805 |
| 03/02/2026 | 18:45 | 26.9 | 29.0 | 31.0 | 4.6 | 28.8 | 31.0 | 33.1 | 486.2 | 485.3 | 486.1 | 19.5 | 24.4 | 0.801 |
| 03/02/2026 | 19:00 | 24.9 | 26.6 | 28.7 | 3.2 | 26.6 | 28.4 | 30.7 | 487.4 | 486.4 | 487.3 | 18.4 | 22.6 | 0.815 |
| 03/02/2026 | 19:15 | 26.0 | 27.7 | 29.6 | 4.9 | 28.9 | 30.8 | 32.9 | 485.6 | 484.4 | 485.1 | 18.8 | 23.3 | 0.808 |
| 03/02/2026 | 19:30 | 27.2 | 28.6 | 30.9 | 5.4 | 31.3 | 32.9 | 35.5 | 485.5 | 484.1 | 485.0 | 19.5 | 24.3 | 0.804 |
| 03/02/2026 | 19:45 | 32.7 | 34.9 | 36.5 | 4.9 | 35.0 | 37.3 | 39.0 | 487.4 | 486.6 | 487.3 | 23.5 | 29.3 | 0.805 |
| 03/02/2026 | 20:00 | 30.3 | 32.4 | 34.0 | 4.9 | 32.2 | 34.4 | 36.2 | 487.6 | 486.5 | 487.1 | 21.9 | 27.2 | 0.806 |
| 03/02/2026 | 20:15 | 25.3 | 27.1 | 29.5 | 4.3 | 28.4 | 30.4 | 33.2 | 486.5 | 485.0 | 486.0 | 18.4 | 23.0 | 0.800 |
| 03/02/2026 | 20:30 | 27.0 | 28.3 | 30.5 | 5.0 | 30.1 | 31.5 | 33.9 | 486.7 | 485.1 | 485.8 | 19.5 | 24.1 | 0.810 |
| 03/02/2026 | 20:45 | 25.7 | 27.8 | 30.0 | 5.7 | 27.9 | 30.2 | 32.7 | 487.0 | 485.5 | 486.4 | 18.9 | 23.4 | 0.808 |
| 03/02/2026 | 21:00 | 25.8 | 27.9 | 30.1 | 4.8 | 27.9 | 30.2 | 32.5 | 487.9 | 486.6 | 487.1 | 19.0 | 23.6 | 0.806 |
| 03/02/2026 | 21:15 | 25.8 | 27.8 | 30.2 | 4.6 | 28.8 | 31.0 | 33.7 | 486.3 | 484.7 | 486.0 | 18.9 | 23.5 | 0.804 |
| 03/02/2026 | 21:30 | 33.8 | 36.6 | 37.4 | 5.4 | 37.3 | 40.4 | 41.3 | 486.6 | 485.3 | 485.7 | 24.1 | 30.2 | 0.797 |
| 03/02/2026 | 21:45 | 27.0 | 28.9 | 30.7 | 4.8 | 28.8 | 30.8 | 32.7 | 486.8 | 485.2 | 486.5 | 19.9 | 24.3 | 0.819 |
| 03/02/2026 | 22:00 | 25.6 | 27.5 | 29.6 | 4.3 | 28.2 | 30.3 | 32.7 | 486.8 | 485.2 | 485.9 | 18.8 | 23.2 | 0.811 |
| 03/02/2026 | 22:15 | 23.4 | 25.3 | 27.5 | 4.6 | 25.7 | 27.8 | 30.3 | 488.1 | 486.7 | 487.6 | 17.5 | 21.4 | 0.818 |
| 03/02/2026 | 22:30 | 32.6 | 35.1 | 36.7 | 4.6 | 36.3 | 39.0 | 40.8 | 485.4 | 483.9 | 484.7 | 23.7 | 29.2 | 0.812 |

… (2,941 more rows in the original file)
