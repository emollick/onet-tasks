# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LR-26-07.pdf

[Open the file](output/LR-26-07.pdf) · PDF, 175 KB

```
--- page 1 of 11 ---
DEEP FORK WATER UTILITIES TRUST
LR-26-07  Rev A   PRELIMINARY
Substation SS-2, Bluestem Ridge WTP. Data: LR-26-07_data.xlsx. Plates LR-26-07-1 to 6 follow the text.
Page 1 of 5
Load Report LR-26-07
Substation SS-2, Bluestem Ridge Water Treatment Plant. Present load and Package 3 loads.
June 12, 2026. From Drafting and Records. For Pamela Contreras, Capital Projects. Engineer of record: Frances Wang, P.E.
PRELIMINARY: not yet signed by the engineer of record.
Three of the seven Package 3 loads can go on SS-2 on their dates: the centrifuge and its polymer skid on
October 1, 2026, and the electric heaters on November 2, 2026. The other four cannot until transformer
T-2B has cooling fans and its main breaker has been reset. With that done, all seven fit: 1,954 of 2,000 kVA.
kVA measures the size of an electrical load. SS-2 has two transformers, T-2A and T-2B. Each feeds one half of the
substation, called a bus. The Trust requires either one to be able to carry both buses alone, because a replacement takes
30 to 50 weeks. T-2A has fans and can carry 2,000 kVA. T-2B has no fans and can carry 1,500. The smaller number is the
limit today.
1. What is SS-2 carrying now?
Table 1. Highest 15-minute load, June 1, 2025 to May 31, 2026
Summer kVA
Date and time
Winter kVA
Date and time
Bus A
621
Aug 3, 2025, 16:00
528
Mar 21, 2026, 08:15
Bus B
471
Aug 9, 2025, 16:30
416
Jan 25, 2026, 07:15
Substation SS-2
1,073
Aug 7, 2025, 17:00
919
Jan 24, 2026, 07:00
Times are local and mark the end of the 15 minutes. The buses peak at different times, so they do not add to the substation figure.
These are loads, not raw meter readings. The main meters read low for most of the year (Section 4). Source:
PMS_SS-2_mains_15min.csv (M-2A, M-2B), PMS_MCC-24_main_15min.csv (M-24), PV_portal_export_BRWTP.csv (PVM-1).
2. Which Package 3 loads can SS-2 take on their dates?
Table 2. Package 3 loads against the 1,500 kVA limit of today
Load
In-service date
Adds, kVA
SS-2 total by
then, kVA
Can SS-2 take it on that date?
Centrifuge, CF-2
Oct 1, 2026
108
1,458
Yes
Polymer skid, PF-2
Oct 1, 2026
9
1,458
Yes
Electric heaters, EUH-1 to 8
Nov 2, 2026
200
1,466
Yes
Truck chargers, EVC-1 to 8
Nov 16, 2026
154
1,620
No. Needs fans and breaker reset
Scour blowers, BL-3 and BL-4
Feb 1, 2027
152
1,772
No. Needs fans and breaker reset
UV reactors, UV-1 to 3
May 3, 2027
148
1,954
No. Needs fans and breaker reset
UV room cooling, ACU-5 and 6
May 3, 2027
42
1,954
No. Needs fans and breaker reset
The total is the highest load of the year plus the 25 percent the electrical code requires, plus the new loads that can run together. It is the
higher of the hot-weather and the hard-cold case. The heaters and the UV cooling never run together. After the heaters, only 34 kVA is
left, so nothing else should be added before the fans.
3. What has to be in place first, and by when?
Table 3. Work to be done before the last four loads
What
By when
Cooling fans and fan control on T-2B (raises it from 1,500 to
2,000 kVA)
Nov 16, 2026 to keep the truck charger date. Feb 1, 2027 to keep
the blower date. May 3, 2027 is the last day possible: the ODEQ
consent order fixes the UV date.
T-2B main breaker, 52-2B, raised from 2,000 to 2,400 amps,
after a coordination check and a new arc flash label
Same dates as the fans. The engineer sets the value.
Engineer of record signs this report (Section 8, items 1 to 5)
Before money and dates are committed on June 18, 2026.
For June 18. Once the engineer has signed, fund the fans first. UV and its cooling alone would pass today's limit (Table 9),
so the fans are needed whatever happens to the other loads. The folder holds no price or delivery time for them. Get a
written delivery date before fixing the charger and blower dates. If the fans run late, hold the chargers, then the blowers.
Buy the optional controller with the chargers. The calculation fits without it, but the meter year was mild. In a dry year like
2022 the calculated load would pass 2,000 kVA unless the controller keeps the 154 kVA of chargers off during the
afternoon peak (Section 8, item 3).

--- page 2 of 11 ---
DEEP FORK WATER UTILITIES TRUST
LR-26-07  Rev A   PRELIMINARY
Substation SS-2, Bluestem Ridge WTP. Data: LR-26-07_data.xlsx. Plates LR-26-07-1 to 6 follow the text.
Page 2 of 5
4. How the numbers were made
Maximum demand comes from the 15-minute averages of the two main breaker meters, M-2A (52-2A, Bus A) and M-2B
(52-2B, Bus B), in PMS_SS-2_mains_15min.csv. Those meters do not show the whole load, and for part of the year M-2B
was wrong. Table 4 lists each condition and what was done. The readings as received are kept unchanged in the data file.
Every 15-minute value is worked out there as
Bus A = M-2A + solar output.   Bus B = M-2B x correction + MCC-24 when fed from SS-1.   Substation = kW and kVAR
of both buses added, then converted to kVA (EDC-06, 6.4).
Table 4. Conditions in the records and what was done
Condition and source
When (local)
What was done
Effect
Solar hides load. PVA-1 feeds Bus A
at 52-2A5, so M-2A reads load less
solar. PV_portal_export_BRWTP.csv,
meter PVM-1; E-201.
All year, daylight
Solar kW added back to M-2A. No kVAR: the
inverters run at unity power factor. No credit
for solar. It is off at night and trips when the
bus loses voltage.
230 kW at the
summer maximum
MCC-24 (raw water) was fed from
SS-1. Shop log 7/2 and 9/12/2025.
PMS_MCC-24_main_15min.csv, meter
M-24.
Jul 2, 2025, 08:50 to
Sep 12, 2025, 14:10
M-24 kW and kVAR added to Bus B. SS-2 is
its normal source.
164 kW and 100
kVAR at the summer
maximum
M-2B phase C current lead reversed
after the Oct 14 test. Shop log
10/14/2025 and 4/9/2026.
Oct 14, 2025, 14:40
to Apr 9, 2026, 11:50
The meter counted phase C backward, so
kW and kVAR read about 36 percent of true.
The amps are good. Each reading was
multiplied by (Ia + Ib + Ic) / (Ia + Ib - Ic),
about 2.81. Corrected kVA agrees with kVA
from amps and volts within 1 percent in
every interval.
Bus B at the winter
maximum: 123 kW
as read, 350 kW
corrected
One transformer on both buses for
maintenance. Shop log 10/6, 10/9/2025,
4/6, 4/9/2026.
Oct 6, 07:30 to Oct 9,
15:30. Apr 6, 07:40 to
Apr 9, 16:20
Used for the substation total only. One meter
reads both buses, so no bus value is taken.
T-2B carried up to
880 kVA and T-2A
916 kVA alone,
metered
M-2B off for test. Reads zero. Bus B
was not off. Shop log 10/14/2025.
Oct 14, 2025, 08:15
to 14:45
26 intervals left out. Not filled.
None on the
maxima. October
demand is well
below the summer
Monitoring server down. All meters.
Shop log 4/18/2026.
Apr 18, 23:30 to Apr
20, 2026, 10:15
139 intervals left out. Not filled.
None likely. Plant
flow was about 30
MGD, against 48.2
on the maximum
day
Three clocks. Main meters and M-24
run on CST all year. The solar portal
uses UTC. The log uses plant time.
All year
All put on local prevailing time. An interval
belongs to the hour and day in which it
starts.
Times are 1 hour
later than the meter
export in summer
Table 5. How the substation maxima are built up
Summer maximum
Winter maximum
15 minutes ending
Aug 7, 2025, 17:00
Jan 24, 2026, 07:00
M-2A as read, kW / kVAR
310 / 270
464 / 231
PVM-1 solar, kW / kVAR
230 / 0
0 / 0
M-2B as read, kW / kVAR
245 / 131
123 / 69
M-2B correction factor
1.0000
2.8455
M-24 added, kW / kVAR
164 / 100
0 / 0
Substation, kW / kVAR
949 / 501
814 / 427
Substation, kVA
1,073
919
Sum of the mains as read, kVA
685
659
Read straight from the mains, the summer maximum would have been 946 kVA on Sep 14, 2025, 19:15 and the winter
maximum 662 kVA. Both are too low.

--- page 3 of 11 ---
DEEP FORK WATER UTILITIES TRUST
LR-26-07  Rev A   PRELIMINARY
Substation SS-2, Bluestem Ridge WTP. Data: LR-26-07_data.xlsx. Plates LR-26-07-1 to 6 follow the text.
Page 3 of 5
What the plates show
Plate 1. Daily maxima by bus and total. Plate 2. The load is steady: 1,022 kVA at the 1 percent point, 928 at 10 percent,
818 at 50 percent. Plate 3. Summer demand is highest from 14:00 to 18:00, the hours in which the trucks would plug in.
Winter demand is highest from 06:00 to 08:00. Plate 4. Highest phase current is 707 A at 52-2A and 560 A at 52-2B.
Unbalance is at most 1.7 percent and 3.8 percent. Plate 5. Daily maximum kVA = 10.42 x MGD + 573.2. Plate 6.
Calculated load and capacity.
5. Capacity
Firm rule (EDC-06, 6.2). With one transformer out and the tie closed, the other carries the calculated load of both buses
within its rating, for as long as the outage lasts. Short-time overload is not used. Solar and generator GEN-1 add nothing
(GEN-1 serves SS-3 only; EDC-06, 6.9).
T-2A is 2,000 kVA. It is class AA/FA, with six fan motors and panel FCP-2A (equipment records, sheet 1). The shop log
shows both fan stages running on every test since June 24, 2025.
T-2B is 1,500 kVA, not 2,000. The nameplate and one-line E-201 read 1500/2000, but the class is AA/FFA, which means
built to take fans later. The fan motor and fan panel fields on sheet 2 are blank, and a blank means no such item at survey.
The shop log has no fan test for T-2B, and 52-2B is set at 2,000 A against 2,400 A on 52-2A.
6. Calculated load
Existing load is the maximum demand times 1.25, under NEC 2023 section 220.87 and EDC-06, 6.4. The 1.25 is applied
once. The words "do not add a further allowance for continuous duty" in 6.4 are taken to bar a second factor, not this one.
New load is input kVA from Carol Austin's list, CP-2519 Rev C, added arithmetically. Where loads cannot run together and
the block is automatic, only the largest combination is entered (6.5).
Table 6. Package 3 loads as entered
Load
Installed
Entered
kVA
each
kVA
entered
Bus
Why
P3-1 Centrifuge, CF-2
1
1
108
108
B
Runs any hour, all year. Nothing
comes off.
P3-7 Polymer skid, PF-2
1
1
9
9
B
Runs with CF-2.
P3-2 Electric heaters, EUH-1 to 8
8
8
25
200
A
All eight in hard cold. Hardwired
thermostat locks them out above 50
F. Hard-cold case only.
P3-3 Truck chargers, EVC-1 to 8
8
8
19.2
154
A
All eight can charge at once and
start on plug-in. No controller in the
purchase, so no reduction.
P3-4 Scour blowers, BL-3 and BL-4
2
1
152
152
B
One duty, one standby. PLC and
hardwired interlock.
P3-5 UV reactors, UV-1 to 3
3
2
74
148
A
Two duty, one standby. PLC holds
the count to two (Section 8, item 4).
P3-6 UV room cooling, ACU-5 and 6
2
2
21
42
A
Both run. Thermostat locks them
out below 55 F. Hot-weather case
only.
The 1,039 kVA connected total on the load list is not used. It counts standby units and loads that lock each other out.
Table 7. Firm check by date: both buses on one transformer, kVA
Added
In service
Hot,
added
Hot,
total
Cold,
added
Cold,
total
Higher
case, % of
1,500
Higher
case, % of
2,000
Fits
today?
Existing load, 1.25 x maximum
demand
1,341
1,149
89%
67%
Yes
Centrifuge, polymer skid
Oct 1, 2026
117
1,458
117
1,266
97%
73%
Yes
Electric heaters
Nov 2, 2026
0
1,458
200
1,466
98%
73%
Yes
Truck chargers
Nov 16, 2026
154
1,612
154
1,620
108%
81%
No
Scour blower
Feb 1, 2027
152
1,764
152
1,772
118%
89%
No
UV reactors, UV cooling
May 3, 2027
190
1,954
148
1,920
130%
98%
No
Demand is rounded to a whole kVA, then multiplied by 1.25 and rounded. Hot case: 1,073 x 1.25 = 1,341. Cold case: 919 x 1.25 = 1,149.
The 919 kVA is also the highest demand on any day with a low under 50 F, so it holds for every hour in which the heaters could run.

--- page 4 of 11 ---
DEEP FORK WATER UTILITIES TRUST
LR-26-07  Rev A   PRELIMINARY
Substation SS-2, Bluestem Ridge WTP. Data: LR-26-07_data.xlsx. Plates LR-26-07-1 to 6 follow the text.
Page 4 of 5
Table 8. Each bus on its own transformer, tie open, all seven loads, kVA (EDC-06, 6.3)
Maximum
demand
x 1.25
New load
Total
Limit
Percent
Bus A, hot weather
621
776
344
1,120
1,500
75%
Bus A, hard cold
528
660
502
1,162
1,500
77%
Bus B, hot weather
471
589
269
858
1,500
57%
Bus B, hard cold
416
520
269
789
1,500
53%
Normal operation is not the limit. One transformer out is.
Table 9. What if (hot weather, kVA)
Case
Existing
New load
Total
Limit
Percent
Fits?
All seven loads, meter year. The calculation
1,341
613
1,954
2,000
98%
Yes
Chargers held off until 21:00 by a panel controller
1,341
459
1,800
2,000
90%
Yes
All three UV reactors running
1,341
687
2,028
2,000
101%
No
Dry year like 2022
1,490
613
2,103
2,000
105%
No
Dry year, chargers held off until 21:00
1,490
459
1,949
2,000
97%
Yes
Dry year, highest demand without the 1.25 factor
1,192
613
1,805
2,000
90%
Yes
UV and its cooling only, no other new load, no fans on T-2B
1,341
190
1,531
1,500
102%
No
7. What was assumed
•
"Summer" is May to September and "winter" is November to March, as in DS-17. April and October were checked.
Neither sets a maximum.
•
The reversed-lead correction takes the three phase voltages as equal and the power factor as the same on each phase.
The 1 percent agreement with amps and volts supports this.
•
The fans are taken to bring T-2B to its 2,000 kVA nameplate figure. The maker has not confirmed it.
•
Moving MCC-24 to SS-1 is not counted as relief. The selector is manual, which EDC-06, 6.5 does not accept, and there
is no load report for SS-1 in the folder.
•
The export starts at 01:00 local on June 1, 2025. That one hour is missing. One hour of June 1, 2026 is left out.
8. For the engineer of record to settle
1. T-2B fans. Confirm with the maker that serial TD-141902-A carries 2,000 kVA with a fan kit, and what the kit must
include (motors, control panel, 120 V supply, contacts on the winding monitor). Fitting it takes T-2B out of service. T-2A
alone can carry the load for that time.
2. 52-2B setting. At 2,000 A it passes 1,663 kVA, so fans alone do not give 2,000. The highest calculated load is 1,954
kVA, or 2,350 A. A setting of 2,400 A passes 1,995 kVA and matches 52-2A and the tie. EDC-06, 6.6 calls for a
coordination check and a new arc flash label first. Until then, 2,000 A is above the 1,804 A that T-2B can carry without
fans.
3. Is the meter year a fair basis? It was mild: 48.2 MGD maximum day and 1 day at 100 F, against 59.4 MGD and 41
days in 2022 (BRWTP_daily_flow_and_max_day.xlsx). The first summer with new load is 2027. The Plate 5 trend gives
1,192 kVA at 59.4 MGD, which is past the data. With 1.25 applied, all seven loads come to 2,103 kVA, over 2,000.
Without it, 1,805. The calculation uses the meter year because NEC 220.87 asks for one year of metered demand. A
charger controller brings the dry-year figure to 1,949.
4. UV count. Two reactors are entered because the PLC holds the count to two. If a PLC is not enough under 6.5, three
reactors give 2,028 kVA, over 2,000. A hardwired interlock would settle it.
5. Heaters on November 2. The total is 1,466 of 1,500 kVA, 34 to spare. Basin 3 drives were locked out from Nov 18,
2025 to Mar 2, 2026, which covers the winter maximum. No step shows in M-2B on either date, and the folder does not
give the drive sizes. More than 27 kVA of missing winter demand would use up the room.
6. Chargers before the fans? Not recommended. A controller holding them off until 21:00 leaves 73 kVA on the coldest
nights, or 657 kWh by 06:00. The trucks need 600 kWh before charging losses. It also relies on a time-of-day reading of
220.87 that EDC-06 does not address.
7. Not checked here. Voltage at the motor control centers with one transformer at full load (6.7). Harmonics from the CF-2
drive, UV ballasts and chargers (6.8). Breaker spaces: Bus A has three spares for four new loads, and Bus B has two
for CF-2, PF-2 and two blowers. The load list gives no feeders.

--- page 5 of 11 ---
DEEP FORK WATER UTILITIES TRUST
LR-26-07  Rev A   PRELIMINARY
Substation SS-2, Bluestem Ridge WTP. Data: LR-26-07_data.xlsx. Plates LR-26-07-1 to 6 follow the text.
Page 5 of 5
9. Not in the folder
Table 10. Missing records and what was done
Missing
What was done
Price and delivery time for a T-2B fan kit
Dates in Table 3 are worked back from the in-service dates. No order-by
date is given.
Coordination study, trip unit steps, arc flash study
Setting of 2,400 A is shown as a need, not a decision.
Meter readings, Apr 18 to 20, 2026 (all) and Oct 14,
2025 (M-2B)
Left out and marked on Plate 1. Not estimated. The log gives 22:30 for the
April stop. That matches the meter clock, 23:30 local.
Amps by phase for MCC-24 (M-24 logs kW and kVAR
only)
Plate 4 shows M-2B amps as read. The August bars are without MCC-24,
and the plate says so.
Hourly outdoor temperature
Daily highs and lows used for the hard-cold case.
SS-1 load; drawings E-202, E-214, E-231; plant
emergency plan
Not needed for the result. No credit taken for anything on them.
10. Tracing a number
In LR-26-07_data.xlsx, each plate has a sheet with the values as plotted. Beside each maximum is its time and, for Plate 1
and Table 1, its row number on sheet Calc. The same row number on sheets R1 and R2 is the meter reading, and it is also
the line number in the csv file as exported. Example: the summer maximum, 1,073 kVA, is row 6,502. Table 5 shows the
readings in that row. The load tables are live formulas: change an entry on sheet Inputs, Table 6 or R6 and the results
follow.
CHECKED
DATE
APPROVED,
engineer of record
DATE

--- page 6 of 11 ---
DEEP FORK WATER UTILITIES TRUST
Engineering Division, Drafting and Records
Oklahoma City, Oklahoma
BORDER DS-17-B  REV 2
PLATE TITLE
FACILITY / REPORT
DRAWN
DATE
CHECKED
APPROVED
PLATE NO.
STATUS
REV
DAILY MAXIMUM DEMAND
BLUESTEM RIDGE WTP, SS-2.  REPORT LR-26-07
CY
6/12/2026
LR-26-07-1
PRELIMINARY
A
SS-2 carried at most 1,073 kVA in summer and 919 kVA in winter, both under the 1,500 kVA that its smaller transformer, T-2B, can
carry alone.
15-minute interval, June 1, 2025 to May 31, 2026, local prevailing time. Times are the end of the interval.
Source: M-2A and M-2B (PMS_SS-2_mains_15min.csv), M-24 (PMS_MCC-24_main_15min.csv), PVM-1 (PV_portal_export_BRWTP.csv).
0
200
400
600
800
1,000
1,200
1,400
1,600
1,800
2,000
2,200
kVA, 15-minute demand
2,000 kVA   T-2A rating with its fans running
1,500 kVA   T-2B rating, no fans. Limit today with one transformer out
Jun 2025
Jul
Aug
Sep
Oct
Nov
Dec
Jan 2026
Feb
Mar
Apr
May
Summer maximum 1,073 on Aug 7, 2025, 17:00
Winter maximum 919 on Jan 24, 2026, 07:00
Summer 621 on Aug 3, 2025, 16:00
Winter 528 on Mar 21, 2026, 08:15
Summer 471 on Aug 9, 2025, 16:30
Winter 416 on Jan 25, 2026, 07:15
SUBSTATION TOTAL
BUS A
BUS B
Bus A, Bus B and the total peak on different days, so the bus maxima do not add to the total. Bus B outside the gray and black bars below is a straight M-2B reading.
NOT STRAIGHT METER READINGS. Bars show the days and what was done.
Bus A and total, all year: solar output (PVM-1) added to M-2A
Bus B and total: MCC-24 was on SS-1. M-24 added
No readings 4/18 to 4/20
Bus B and total: M-2B current lead reversed. kW and kVAR corrected
4/6 to 4/9 *
10/6 to 10/9 *
* One transformer carried both buses. The total is good. There is no bus split, so the bus lines break. 10/14: M-2B test, part day.

--- page 7 of 11 ---
DEEP FORK WATER UTILITIES TRUST
Engineering Division, Drafting and Records
Oklahoma City, Oklahoma
BORDER DS-17-B  REV 2
PLATE TITLE
FACILITY / REPORT
DRAWN
DATE
CHECKED
APPROVED
PLATE NO.
STATUS
REV
LOAD DURATION
BLUESTEM RIDGE WTP, SS-2.  REPORT LR-26-07
CY
6/12/2026
LR-26-07-2
PRELIMINARY
A
SS-2 runs at a steady load: it carries 818 kVA or more half of the year and passes 1,022 kVA only 1 percent of the time.
15-minute interval, June 1, 2025 to May 31, 2026, local prevailing time. Times are the end of the interval.
Source: M-2A and M-2B (PMS_SS-2_mains_15min.csv), M-24 (PMS_MCC-24_main_15min.csv), PVM-1 (PV_portal_export_BRWTP.csv).
Percent is of the 34,871 intervals with a total. 165 intervals (0.5 percent) have none and are not filled.
Calculated values, all year: M-2A plus PVM-1; M-2B corrected for a reversed current lead, 10/14/2025 to 4/6/2026; M-24 added, 7/2 to 9/12/2025. See Plate 1.
0
200
400
600
800
1,000
1,200
1,400
1,600
1,800
2,000
2,200
kVA, 15-minute demand
2,000 kVA   T-2A rating with its fans running
1,500 kVA   T-2B rating, no fans. Limit today with one transformer out
0
10
20
30
40
50
60
70
80
90
100
Percent of the year that the load is at or above the curve
1 percent point: 1,022 kVA (about 87 hours a year at or above)
10 percent point: 928 kVA
50 percent point: 818 kVA
Highest: 1,073 kVA, Aug 7, 2025, 17:00
Lowest: 690 kVA
SUBSTATION TOTAL

--- page 8 of 11 ---
DEEP FORK WATER UTILITIES TRUST
Engineering Division, Drafting and Records
Oklahoma City, Oklahoma
BORDER DS-17-B  REV 2
PLATE TITLE
FACILITY / REPORT
DRAWN
DATE
CHECKED
APPROVED
PLATE NO.
STATUS
REV
DEMAND BY TIME OF DAY
BLUESTEM RIDGE WTP, SS-2.  REPORT LR-26-07
CY
6/12/2026
LR-26-07-3
PRELIMINARY
A
Summer demand is highest from 14:00 to 18:00, the same hours in which the trucks come back and plug in, and winter demand is
highest from 06:00 to 08:00.
15-minute interval, June 1, 2025 to May 31, 2026, local prevailing time. Times are the end of the interval.
Source: M-2A and M-2B (PMS_SS-2_mains_15min.csv), M-24 (PMS_MCC-24_main_15min.csv), PVM-1 (PV_portal_export_BRWTP.csv).
Each step is one clock hour. Highest is the top 15-minute kVA in that hour in the season. Average is the mean of all. April and October are in neither season.
Calculated values: M-2A plus PVM-1; M-2B corrected for a reversed current lead, 10/14/2025 to 4/6/2026; M-24 added, 7/2 to 9/12/2025. See Plate 1.
0
200
400
600
800
1,000
1,200
1,400
1,600
1,800
2,000
2,200
kVA, 15-minute demand
2,000 kVA  T-2A, fans running
1,500 kVA  T-2B, no fans. Limit today, one transformer out
00
02
04
06
08
10
12
14
16
18
20
22
24
Hour of the day, local
SUMMER, May to September
Trucks plug in, 15:30 to 17:00
Highest 1,073, Aug 7, 2025, 17:00
HIGHEST
AVERAGE, top hour 16:00, 969 kVA
2,000 kVA  T-2A, fans running
1,500 kVA  T-2B, no fans. Limit today, one transformer out
00
02
04
06
08
10
12
14
16
18
20
22
24
Hour of the day, local
WINTER, November to March
Trucks plug in, 15:30 to 17:00
Highest 919, Jan 24, 2026, 07:00
HIGHEST
AVERAGE, top hour 07:00, 839 kVA

--- page 9 of 11 ---
DEEP FORK WATER UTILITIES TRUST
Engineering Division, Drafting and Records
Oklahoma City, Oklahoma
BORDER DS-17-B  REV 2
PLATE TITLE
FACILITY / REPORT
DRAWN
DATE
CHECKED
APPROVED
PLATE NO.
STATUS
REV
PHASE CURRENT, TIE OPEN
BLUESTEM RIDGE WTP, SS-2.  REPORT LR-26-07
CY
6/12/2026
LR-26-07-4
PRELIMINARY
A
The three phases stay within 4 percent of even at both mains, and the highest current, 707 A at 52-2A and 560 A at 52-2B, is under a
third of each breaker's setting.
Source: M-2A and M-2B phase amps (PMS_SS-2_mains_15min.csv). 15-minute interval, June 1, 2025 to May 31, 2026.
Percent unbalance is the largest departure from the average of the three bars, divided by that average.
Left out: tie closed 10/6 to 10/9/2025 and 4/6 to 4/9/2026, M-2B test 10/14/2025, no readings 4/18 to 4/20/2026. Each bar is that phase's own highest reading in the month.
All amps are straight meter readings, as carried by each main breaker. The solar array lowers the 52-2A amps in daylight. Amps were not affected by the reversed current lead on M-2B.
0
200
400
600
800
Amps
MAIN 52-2A (METER M-2A), BUS A.  Trip setting 2,400 A
643
A
640
B
632
C
Jun 2025
1.0%
705
A
707
B
688
C
Jul
1.7%
707
A
703
B
697
C
Aug
0.8%
692
A
691
B
674
C
Sep
1.7%
628
A
624
B
620
C
Oct
0.6%
615
A
614
B
603
C
Nov
1.3%
618
A
614
B
602
C
Dec
1.5%
631
A
631
B
617
C
Jan 2026
1.5%
607
A
605
B
595
C
Feb
1.2%
621
A
612
B
607
C
Mar
1.2%
604
A
612
B
598
C
Apr
1.2%
637
A
636
B
624
C
May
1.3%
Unbalance
0
200
400
600
800
Amps
MAIN 52-2B (METER M-2B), BUS B.  Trip setting 2,000 A
551
A
528
B
513
C
Jun 2025
3.8%
545
A
527
B
508
C
Jul
3.5%
358
A
347
B
335
C
Aug
3.4%
560
A
540
B
524
C
Sep
3.4%
513
A
497
B
480
C
Oct
3.4%
487
A
472
B
454
C
Nov
3.6%
487
A
468
B
454
C
Dec
3.7%
518
A
500
B
482
C
Jan 2026
3.6%
481
A
463
B
447
C
Feb
3.7%
489
A
471
B
457
C
Mar
3.5%
497
A
479
B
463
C
Apr
3.6%
529
A
513
B
500
C
May
2.9%
Unbalance
MCC-24 was on SS-1 from 7/2 to 9/12/2025. Its current is not in the August bars.
Without MCC-24

--- page 10 of 11 ---
DEEP FORK WATER UTILITIES TRUST
Engineering Division, Drafting and Records
Oklahoma City, Oklahoma
BORDER DS-17-B  REV 2
PLATE TITLE
FACILITY / REPORT
DRAWN
DATE
CHECKED
APPROVED
PLATE NO.
STATUS
REV
DEMAND AND PLANT FLOW
BLUESTEM RIDGE WTP, SS-2.  REPORT LR-26-07
CY
6/12/2026
LR-26-07-5
PRELIMINARY
A
Demand rises about 10 kVA for each added MGD, so a dry year like 2022 would put the summer maximum near 1,192 kVA, 119 kVA
above the meter year.
Finished water: FIT-801/802 (BRWTP_daily_flow_and_max_day.xlsx). One point a day, from 15-minute intervals, June 1, 2025 to May 31, 2026.
Source: M-2A and M-2B (PMS_SS-2_mains_15min.csv), M-24 (PMS_MCC-24_main_15min.csv), PVM-1 (PV_portal_export_BRWTP.csv).
364 days. No readings on 4/19/2026. Readings for part of the day only on 10/14/2025, 4/18/2026 and 4/20/2026. Trend is a least-squares line through all days shown.
kVA values are calculated: M-2A plus PVM-1; M-2B corrected for a reversed current lead, 10/14/2025 to 4/6/2026; M-24 added, 7/2 to 9/12/2025. See Plate 1.
0
200
400
600
800
1,000
1,200
1,400
1,600
Daily maximum substation demand, kVA
20
25
30
35
40
45
50
55
60
65
Finished water, million gallons a day (MGD). Axis starts at 20
1,500 kVA   T-2B rating, no fans. Limit today with one transformer out
2022 maximum day, 59.4 MGD:
trend gives 1,192 kVA
Dashed: past the readings.
An estimate, not a measurement.
Trend:  kVA = 10.42 x MGD + 573.2     (R squared 0.92)
Aug 7, 2025: 1,073 kVA at 48.2 MGD
SUMMER, solid dots
WINTER, open circles. Heaters lift the coldest days
APRIL, OCTOBER, crosses

--- page 11 of 11 ---
DEEP FORK WATER UTILITIES TRUST
Engineering Division, Drafting and Records
Oklahoma City, Oklahoma
BORDER DS-17-B  REV 2
PLATE TITLE
FACILITY / REPORT
DRAWN
DATE
CHECKED
APPROVED
PLATE NO.
STATUS
REV
CALCULATED LOAD AND CAPACITY
BLUESTEM RIDGE WTP, SS-2.  REPORT LR-26-07
CY
6/12/2026
LR-26-07-6
PRELIMINARY
A
SS-2 can take the centrifuge, its polymer skid and the electric heaters on their dates, but the truck chargers, blowers, UV and UV
cooling must wait until transformer T-2B has cooling fans and its main breaker is reset.
Source: M-2A, M-2B, M-24 and PVM-1, 15-minute intervals, June 1, 2025 to May 31, 2026. Load list CP-2519 Package 3 Rev C. SS-2 equipment records. EDC-06 Section 6.
Highest load, meter year, is not a straight meter reading. It is M-2A plus solar output, plus M-2B (corrected in winter), plus MCC-24 when it was fed from SS-1. See Plate 1.
0
200
400
600
800
1,000
1,200
1,400
1,600
1,800
2,000
2,200
kVA (size of the electrical load)
Highest load, meter year:  1,073
Aug 7, 2025, 17:00
Code margin, 25 percent:  268
Centrifuge and skid, Oct 1, 2026:  117
Truck chargers, Nov 16, 2026:  154
Scour blower, Feb 1, 2027:  152
UV reactors, May 3, 2027:  148
Total, all loads: 1,954
HOT WEATHER
Electric heaters are locked off
Highest load, meter year:  919
Jan 24, 2026, 07:00
Code margin, 25 percent:  230
Centrifuge and skid, Oct 1, 2026:  117
Electric heaters, Nov 2, 2026:  200
Truck chargers, Nov 16, 2026:  154
Scour blower, Feb 1, 2027:  152
UV reactors, May 3, 2027:  148
Total, all loads: 1,920
HARD COLD
UV cooling is locked off
UV cooling, May 3, 2027:  42
White blocks fit today. Hatched blocks must wait for the fans and the breaker reset.
2,000: CAPACITY WITH FANS ON T-2B
and its main breaker 52-2B reset. All seven fit, with 46 to spare.
1,500: CAPACITY TODAY
One transformer must carry everything if the other
fails. A new one takes 30 to 50 weeks. The smaller
one, T-2B, has no fans and can carry 1,500.
CAN SS-2 TAKE IT ON ITS DATE?
Centrifuge, CF-2
Oct 1, 2026
YES
Polymer skid, PF-2
Oct 1, 2026
YES
Electric heaters, EUH-1 to 8
Nov 2, 2026
YES
Truck chargers, EVC-1 to 8
Nov 16, 2026
NO, needs fans
Scour blowers, BL-3, BL-4
Feb 1, 2027
NO, needs fans
UV reactors, UV-1 to 3
May 3, 2027
NO, needs fans
UV cooling, ACU-5, ACU-6
May 3, 2027
NO, needs fans
WHAT HAS TO BE IN PLACE FIRST
1. Cooling fans on T-2B.
2. Breaker 52-2B raised from 2,000 A to 2,400 A, after the
    engineer's coordination check and a new arc flash label.
By Nov 16, 2026 for the truck chargers.
By Feb 1, 2027 for the blowers.
By May 3, 2027 for UV, a date fixed by the ODEQ order.
```

## LR-26-07\_data.xlsx

[Open the file](output/LR-26-07_data.xlsx) · Excel workbook, 10.3 MB

**Sheet: Contents**

| LR-26-07  Data file. Substation SS-2, Bluestem Ridge WTP |   |
|---|---|
| PRELIMINARY until signed by the engineer of record. Meter year June 1, 2025 to May 31, 2026. |   |
| Sheet | What it holds |
| Table 1 | Report Table 1. Seasonal maxima by bus and substation, with the Calc row for each. |
| Table 2 | Report Table 2. The seven loads, dates and answers. |
| Tables 5-9 | Report Tables 5 to 9. Build-up of the maxima, loads as entered, firm check, bus check, what-ifs, breaker and charger checks. (Report Tables 3, 4 and 10 are text.) |
| Plate 1 | Daily maxima as plotted, with the readings behind each one. |
| Plate 2 | Load duration, 1,001 points as plotted. |
| Plate 3 | Average and highest by hour, as plotted. |
| Plate 4 | Monthly highest amps by phase, as plotted. |
| Plate 5 | Daily kVA and flow, as plotted, and the trend line. |
| Plate 6 | Stack blocks as plotted. |
| Inputs | Ratings, the 1.25 factor, event windows, clocks and case codes, each with its source. |
| Calc | Calculated 15-minute load. One row for each meter reading. |
| R1 SS-2 mains | As received: PMS\_SS-2\_mains\_15min.csv (M-2A, M-2B). Meter clock, CST. |
| R2 MCC-24 | As received: PMS\_MCC-24\_main\_15min.csv (M-24). Meter clock, CST. |
| R3 PV portal | As received: PV\_portal\_export\_BRWTP.csv (PVM-1). UTC. |
| R4 Daily flow | As received: BRWTP\_daily\_flow\_and\_max\_day.xlsx, sheet Daily. |
| R5 Shop log | As received: BRWTP\_electrical\_shop\_log.xlsx. |
| R6 Load list | As received: CP-2519\_P3\_load\_list\_RevC.xlsx. |
| R7 Max day history | As received: BRWTP\_daily\_flow\_and\_max\_day.xlsx, sheet Max day history. |
| To trace a number | 1. Find the value on the sheet for its plate. The time and the Calc row are beside it (Plates 3 and 4 give the time). |
|   | 2. Go to that row on Calc. The columns show each part of the sum and the case code. |
|   | 3. The same row number on R1 SS-2 mains and R2 MCC-24 is the meter reading. It is also the line number in the csv file. The PVM-1 formula in Calc column K points at its row on R3 PV portal. |
|   | Example. Plate 1, substation 1,073 kVA on 2025-08-07 at 17:00: Calc row 6502. R1 row 6502: M-2A 310 kW, 270 kVAR; M-2B 245 kW, 131 kVAR. R3 row 3636: PVM-1 230.3 kW. R2 row 6502: M-24 164 kW, 100 kVAR (MCC-24 was on SS-1). |
|   | kW 949.3, kVAR 501, kVA 1073.4. |

**Sheet: Table 1**

| Table 1. Maximum demand, June 1, 2025 to May 31, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Highest 15-minute load in each season. Rounded values go into the load tables. Change nothing here: all cells are formulas on Calc. |   |   |   |   |   |   |   |   |   |
|   | Calc column | Summer kVA, unrounded | Summer kVA | 15 min ending, local | Calc row | Winter kVA, unrounded | Winter kVA | 15 min ending, local | Calc row |
| Bus A | R | 620.52 | 621 | 2025-08-03 16:00 | 6114 | 528.13 | 528 | 2026-03-21 08:15 | 28163 |
| Bus B | S | 471.208 | 471 | 2025-08-09 16:30 | 6692 | 415.877 | 416 | 2026-01-25 07:15 | 22883 |
| Substation SS-2 | T | 1073.39 | 1073 | 2025-08-07 17:00 | 6502 | 919.359 | 919 | 2026-01-24 07:00 | 22786 |
| For comparison: mains as read | U | 945.765 | 946 | 2025-09-14 19:15 | 10159 | 662.325 | 662 | 2026-01-26 07:30 | 22980 |
| Bus maxima are for the tie open. Bus A, Bus B and substation maxima fall at different times, so the buses do not add to the substation. |   |   |   |   |   |   |   |   |   |

**Sheet: Table 2**

| Table 2. Package 3 loads: can SS-2 take them on their dates? |   |   |   |   |   |
|---|---|---|---|---|---|
| Live formulas on Tables 5-9. |   |   |   |   |   |
| Load | In service | kVA entered | SS-2 total with it, kVA | Fits 1,500 kVA today? | Fits 2,000 kVA after the fans are fitted? |
| Centrifuge, CF-2 | 2026-10-01 | 108 | 1458 | Yes | Yes |
| Polymer skid, PF-2 | 2026-10-01 | 9 | 1458 | Yes | Yes |
| Electric unit heaters, EUH-1 to 8 | 2026-11-02 | 200 | 1466 | Yes | Yes |
| Truck (EV) chargers, EVC-1 to 8 | 2026-11-16 | 154 | 1620 | No | Yes |
| Air scour blowers, BL-3, BL-4 | 2027-02-01 | 152 | 1772 | No | Yes |
| UV reactors, UV-1 to 3 | 2027-05-03 | 148 | 1954 | No | Yes |
| UV room cooling, ACU-5, ACU-6 | 2027-05-03 | 42 | 1954 | No | Yes |

**Sheet: Tables 5-9**

| Tables 5 to 9. Build-up of the maxima and load calculation |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Live formulas. Each demand is rounded to a whole kVA, then multiplied by 1.25 and rounded. Each new load is rounded to a whole kVA. Whole numbers then add exactly. |   |   |   |   |   |   |   |   |   |
| Table 5. How the substation maxima are built up |   |   |   |   |   |   |   |   |   |
|   | Summer maximum | Winter maximum | Highest sum of mains as read |   |   |   |   |   |   |
| Calc row | 6502 | 22786 | 10159 |   |   |   |   |   |   |
| 15 min ending, local | 2025-08-07 17:00 | 2026-01-24 07:00 | 2025-09-14 19:15 |   |   |   |   |   |   |
| M-2A, kW as read | 310 | 464 | 494 |   |   |   |   |   |   |
| M-2A, kVAR as read | 270 | 231 | 256 |   |   |   |   |   |   |
| PVM-1, kW | 230.3 | 0 | 8.8 |   |   |   |   |   |   |
| M-2B, kW as read | 245 | 123 | 340 |   |   |   |   |   |   |
| M-2B, kVAR as read | 131 | 69 | 190 |   |   |   |   |   |   |
| M-2B factor, reversed CT | 1 | 2.8455 | 1 |   |   |   |   |   |   |
| M-24, kW added (MCC-24 on SS-1) | 164 | 0 | 0 |   |   |   |   |   |   |
| M-24, kVAR added | 100 | 0 | 0 |   |   |   |   |   |   |
| Substation, kW | 949.3 | 814.002 | 842.8 |   |   |   |   |   |   |
| Substation, kVAR | 501 | 427.343 | 446 |   |   |   |   |   |   |
| Substation, kVA | 1073 | 919 | 954 |   |   |   |   |   |   |
| Mains as read, kVA | 685 | 659 | 946 |   |   |   |   |   |   |
| Table 6. Package 3 loads as entered |   |   |   |   |   |   |   |   |   |
| Load | Installed | Can run together | Input kVA, each | Connected kVA | Entered kVA | Bus | In service | Enters hot weather (1) / hard cold (2) / both (3) | Reason for the number entered |
| P3-1  Centrifuge, CF-2 | 1 | 1 | 108 | 108 | 108 | B | 2026-10-01 | 3 | Runs any hour. |
| P3-7  Polymer skid, PF-2 | 1 | 1 | 9 | 9 | 9 | B | 2026-10-01 | 3 | Runs with CF-2. |
| P3-2  Electric unit heaters, EUH-1 to 8 | 8 | 8 | 25 | 200 | 200 | A | 2026-11-02 | 2 | All eight run. Hardwired thermostat locks them out above 50 F. |
| P3-3  Truck (EV) chargers, EVC-1 to 8 | 8 | 8 | 19.2 | 153.6 | 154 | A | 2026-11-16 | 3 | All eight can charge at once, starting on plug-in. No controller in the purchase. |
| P3-4  Air scour blowers, BL-3, BL-4 | 2 | 1 | 152 | 304 | 152 | B | 2027-02-01 | 3 | Second blower is locked out by PLC and hardwired interlock. |
| P3-5  UV reactors, UV-1 to 3 | 3 | 2 | 74 | 222 | 148 | A | 2027-05-03 | 3 | PLC holds the running count to two. Engineer to accept (report Section 8). |
| P3-6  UV room cooling, ACU-5, ACU-6 | 2 | 2 | 21 | 42 | 42 | A | 2027-05-03 | 1 | Both run. Thermostat locks them out below 55 F. |
| Total connected, not used |   |   |   | 1038.6 |   |   |   |   |   |
| Table 7. Firm check: whole substation on one transformer |   |   |   |   |   |   |   |   |   |
| After each in-service date | In service | Hot weather, added kVA | Hot weather, total kVA | Hard cold, added kVA | Hard cold, total kVA | Governing kVA | Percent of 1,500 kVA | Percent of 2,000 kVA | Fits today, at 1,500 kVA? |
| Existing load, maximum demand x 1.25 |   |   | 1341 |   | 1149 | 1341 | 0.894 | 0.6705 | Yes |
| + centrifuge, polymer skid | 2026-10-01 | 117 | 1458 | 117 | 1266 | 1458 | 0.972 | 0.729 | Yes |
| + electric unit heaters | 2026-11-02 | 0 | 1458 | 200 | 1466 | 1466 | 0.9773 | 0.733 | Yes |
| + truck (EV) chargers | 2026-11-16 | 154 | 1612 | 154 | 1620 | 1620 | 1.08 | 0.81 | No |
| + air scour blower | 2027-02-01 | 152 | 1764 | 152 | 1772 | 1772 | 1.1813 | 0.886 | No |
| + UV reactors, UV room cooling | 2027-05-03 | 190 | 1954 | 148 | 1920 | 1954 | 1.3027 | 0.977 | No |
| Table 8. Each bus on its own transformer, tie open, all seven loads |   |   |   |   |   |   |   |   |   |
|   | Maximum demand | x 1.25 | New load | Total kVA | Limit kVA | Percent |   |   |   |
| Bus A, hot weather | 621 | 776 | 344 | 1120 | 1500 | 0.7467 |   |   |   |
| Bus A, hard cold | 528 | 660 | 502 | 1162 | 1500 | 0.7747 |   |   |   |
| Bus B, hot weather | 471 | 589 | 269 | 858 | 1500 | 0.572 |   |   |   |
| Bus B, hard cold | 416 | 520 | 269 | 789 | 1500 | 0.526 |   |   |   |
| Table 9. What if |   |   |   |   |   |   |   |   |   |
|   | Existing x 1.25 | New load | Total kVA | Limit kVA | Percent |   |   |   |   |
| All seven, meter year (the calculation) | 1341 | 613 | 1954 | 2000 | 0.977 |   |   |   |   |
| All seven, chargers off until 21:00 by a panel controller | 1341 | 459 | 1800 | 2000 | 0.9 |   |   |   |   |
| All seven, all three UV reactors running | 1341 | 687 | 2028 | 2000 | 1.014 |   |   |   |   |
| All seven, dry year like 2022 (trend, Plate 5) | 1490 | 613 | 2103 | 2000 | 1.0515 |   |   |   |   |
| Same dry year, chargers off until 21:00 | 1490 | 459 | 1949 | 2000 | 0.9745 |   |   |   |   |
| Same dry year, highest demand with no 1.25 factor | 1192 | 613 | 1805 | 2000 | 0.9025 |   |   |   |   |
| UV and its cooling only, nothing else new | 1341 | 190 | 1531 | 1500 | 1.0207 |   |   |   |   |
| Breaker and charger checks quoted in the text |   |   |   |   |   |   |   |   |   |
| kVA that 52-2B passes at its present pickup | 1663 |   |   |   |   |   |   |   |   |
| kVA that 2,400 A passes | 1995 |   |   |   |   |   |   |   |   |
| Amps at the highest calculated load, 480 V | 2350 |   |   |   |   |   |   |   |   |
| Amps at 2,000 kVA, 480 V | 2406 |   |   |   |   |   |   |   |   |
| Highest substation kVA 21:00 to 06:00, days with a low under 50 F | 888 |   |   |   |   |   |   |   |   |
| Room at night, hard cold, before fans (1,500 less existing x 1.25, centrifuge, skid, heaters) | 73 |   |   |   |   |   |   |   |   |
| Energy that room gives from 21:00 to 06:00, kWh at unity power factor | 657 |   |   |   |   |   |   |   |   |

**Sheet: Plate 1**

| Plate 1. Daily maximum demand |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plotted values: columns B, E and H. The rest is the trace: each row finds the highest interval of the day on Calc, then shows the readings behind the substation maximum. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns K to S: readings in the row given in column J. Substation kVA = SQRT((K + M + N x P + Q x S)^2 + (L + O x P + R x S)^2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Local day | Bus A, kVA | 15 min ending | Calc row | Bus B, kVA | 15 min ending | Calc row | Substation, kVA | 15 min ending | Calc row | M-2A, kW | M-2A, kVAR | PVM-1, kW | M-2B, kW as read | M-2B, kVAR as read | M-2B factor |
| 2025-06-01 | 537.819 | 2025-06-01 16:45 | 69 | 399.782 | 2025-06-01 17:00 | 70 | 933.808 | 2025-06-01 16:45 | 69 | 403 | 240 | 78.3 | 345 | 195 | 1 |
| 2025-06-02 | 529.166 | 2025-06-02 15:15 | 159 | 407.591 | 2025-06-02 17:00 | 166 | 931.064 | 2025-06-02 16:30 | 164 | 205 | 239 | 265.3 | 355 | 192 | 1 |
| 2025-06-03 | 531.816 | 2025-06-03 13:30 | 248 | 404.072 | 2025-06-03 16:30 | 260 | 916.179 | 2025-06-03 16:30 | 260 | 333 | 240 | 119.4 | 355 | 193 | 1 |
| 2025-06-04 | 535.259 | 2025-06-04 15:45 | 353 | 411.655 | 2025-06-04 16:15 | 355 | 939.571 | 2025-06-04 15:45 | 353 | 329 | 234 | 152.4 | 354 | 196 | 1 |
| 2025-06-05 | 544.351 | 2025-06-05 15:45 | 449 | 405.123 | 2025-06-05 17:30 | 456 | 941.643 | 2025-06-05 15:45 | 449 | 173 | 245 | 313.1 | 348 | 192 | 1 |
| 2025-06-06 | 526.905 | 2025-06-06 17:30 | 552 | 430.669 | 2025-06-06 16:30 | 548 | 951.683 | 2025-06-06 17:00 | 550 | 229 | 226 | 243.9 | 372 | 212 | 1 |
| 2025-06-07 | 533.461 | 2025-06-07 17:15 | 647 | 422.121 | 2025-06-07 16:45 | 645 | 948.543 | 2025-06-07 17:15 | 647 | 265 | 234 | 214.4 | 363 | 202 | 1 |
| 2025-06-08 | 544.083 | 2025-06-08 16:15 | 739 | 413.537 | 2025-06-08 17:30 | 744 | 950.415 | 2025-06-08 16:15 | 739 | 198 | 245 | 287.8 | 354 | 200 | 1 |
| 2025-06-09 | 535.739 | 2025-06-09 17:30 | 840 | 431.765 | 2025-06-09 15:00 | 830 | 957.049 | 2025-06-09 15:45 | 833 | 157 | 234 | 317.3 | 373 | 211 | 1 |
| 2025-06-10 | 535.33 | 2025-06-10 14:45 | 925 | 399.782 | 2025-06-10 16:00 | 930 | 925.882 | 2025-06-10 16:15 | 931 | 179 | 241 | 289.8 | 348 | 195 | 1 |
| 2025-06-11 | 515.013 | 2025-06-11 16:30 | 1028 | 413.185 | 2025-06-11 17:15 | 1031 | 926.305 | 2025-06-11 17:15 | 1031 | 234 | 231 | 224.4 | 361 | 201 | 1 |
| 2025-06-12 | 539.519 | 2025-06-12 14:00 | 1114 | 416.203 | 2025-06-12 17:45 | 1129 | 951.83 | 2025-06-12 16:30 | 1124 | 355 | 253 | 120.2 | 363 | 198 | 1 |
| 2025-06-13 | 530.217 | 2025-06-13 15:15 | 1215 | 397.296 | 2025-06-13 17:15 | 1223 | 919.867 | 2025-06-13 15:15 | 1215 | 396 | 238 | 77.8 | 342 | 187 | 1 |
| 2025-06-14 | 531.404 | 2025-06-14 16:45 | 1317 | 407.208 | 2025-06-14 17:00 | 1318 | 937.203 | 2025-06-14 16:30 | 1316 | 283 | 232 | 194.7 | 354 | 200 | 1 |
| 2025-06-15 | 503.88 | 2025-06-15 15:45 | 1409 | 433.391 | 2025-06-15 17:00 | 1414 | 928.275 | 2025-06-15 17:00 | 1414 | 199 | 221 | 244.1 | 378 | 212 | 1 |
| 2025-06-16 | 535.062 | 2025-06-16 15:00 | 1502 | 408.471 | 2025-06-16 17:15 | 1511 | 941.872 | 2025-06-16 17:15 | 1511 | 262 | 236 | 216.5 | 360 | 193 | 1 |
| 2025-06-17 | 549.034 | 2025-06-17 16:15 | 1603 | 414.403 | 2025-06-17 17:15 | 1607 | 955.208 | 2025-06-17 16:45 | 1605 | 231 | 253 | 252.7 | 354 | 206 | 1 |
| 2025-06-18 | 561.975 | 2025-06-18 16:45 | 1701 | 420.12 | 2025-06-18 16:30 | 1700 | 980.479 | 2025-06-18 16:45 | 1701 | 454 | 242 | 53.2 | 368 | 200 | 1 |
| 2025-06-19 | 530.667 | 2025-06-19 17:15 | 1799 | 420.975 | 2025-06-19 17:30 | 1800 | 948.089 | 2025-06-19 17:30 | 1800 | 407 | 239 | 63.1 | 366 | 208 | 1 |
| 2025-06-20 | 539.274 | 2025-06-20 16:45 | 1893 | 409.811 | 2025-06-20 17:30 | 1896 | 941.393 | 2025-06-20 17:00 | 1894 | 237 | 246 | 236.5 | 355 | 201 | 1 |
| 2025-06-21 | 563.672 | 2025-06-21 17:30 | 1992 | 425.622 | 2025-06-21 15:15 | 1983 | 981.552 | 2025-06-21 17:30 | 1992 | 303 | 254 | 200.2 | 366 | 202 | 1 |
| 2025-06-22 | 563.49 | 2025-06-22 16:45 | 2085 | 429.037 | 2025-06-22 17:00 | 2086 | 989.302 | 2025-06-22 17:00 | 2086 | 349 | 250 | 152.8 | 373 | 212 | 1 |
| 2025-06-23 | 561.899 | 2025-06-23 16:45 | 2181 | 427.182 | 2025-06-23 16:30 | 2180 | 987.136 | 2025-06-23 17:00 | 2182 | 275 | 242 | 230.6 | 373 | 208 | 1 |
| 2025-06-24 | 543.458 | 2025-06-24 15:45 | 2273 | 421.47 | 2025-06-24 17:30 | 2280 | 954.709 | 2025-06-24 17:30 | 2280 | 424 | 238 | 53.6 | 366 | 209 | 1 |
| 2025-06-25 | 552.14 | 2025-06-25 17:45 | 2377 | 419.887 | 2025-06-25 17:00 | 2374 | 963.217 | 2025-06-25 17:45 | 2377 | 436 | 244 | 59.3 | 360 | 199 | 1 |
| 2025-06-26 | 548.328 | 2025-06-26 16:15 | 2467 | 427.949 | 2025-06-26 17:15 | 2471 | 967.814 | 2025-06-26 16:15 | 2467 | 201 | 239 | 292.5 | 368 | 202 | 1 |
| 2025-06-27 | 534.604 | 2025-06-27 16:45 | 2565 | 425.715 | 2025-06-27 16:00 | 2562 | 955.569 | 2025-06-27 16:45 | 2565 | 297 | 237 | 182.2 | 368 | 205 | 1 |
| 2025-06-28 | 551.153 | 2025-06-28 17:30 | 2664 | 416.886 | 2025-06-28 16:30 | 2660 | 960.635 | 2025-06-28 17:00 | 2662 | 251 | 246 | 238.3 | 361 | 201 | 1 |
| 2025-06-29 | 569.068 | 2025-06-29 16:45 | 2757 | 423.096 | 2025-06-29 17:30 | 2760 | 986.177 | 2025-06-29 16:45 | 2757 | 239 | 260 | 267.2 | 364 | 204 | 1 |
| 2025-06-30 | 542.298 | 2025-06-30 15:45 | 2849 | 441.353 | 2025-06-30 17:00 | 2854 | 976.205 | 2025-06-30 15:45 | 2849 | 254 | 240 | 232.3 | 380 | 210 | 1 |
| 2025-07-01 | 572.255 | 2025-07-01 16:00 | 2946 | 438.348 | 2025-07-01 17:15 | 2951 | 1001.74 | 2025-07-01 16:00 | 2946 | 206 | 256 | 305.8 | 376 | 208 | 1 |
| 2025-07-02 | 559.207 | 2025-07-02 16:00 | 3042 | 408.333 | 2025-07-02 17:15 | 3047 | 952.223 | 2025-07-02 16:45 | 3045 | 328 | 243 | 164.9 | 218 | 120 | 1 |
| 2025-07-03 | 565.819 | 2025-07-03 17:00 | 3142 | 406.389 | 2025-07-03 16:45 | 3141 | 970.285 | 2025-07-03 17:00 | 3142 | 274 | 255 | 231.1 | 222 | 120 | 1 |
| 2025-07-04 | 550.091 | 2025-07-04 15:00 | 3230 | 453.398 | 2025-07-04 16:30 | 3236 | 992.228 | 2025-07-04 16:15 | 3235 | 202 | 244 | 288.2 | 250 | 132 | 1 |
| 2025-07-05 | 587.828 | 2025-07-05 17:00 | 3334 | 445.657 | 2025-07-05 15:45 | 3329 | 1025.59 | 2025-07-05 17:00 | 3334 | 444 | 266 | 80.2 | 232 | 130 | 1 |
| 2025-07-06 | 571.406 | 2025-07-06 17:15 | 3431 | 445.048 | 2025-07-06 16:45 | 3429 | 1013.72 | 2025-07-06 17:15 | 3431 | 400 | 262 | 107.8 | 237 | 132 | 1 |
| 2025-07-07 | 586.669 | 2025-07-07 16:45 | 3525 | 445.048 | 2025-07-07 17:30 | 3528 | 1022.88 | 2025-07-07 16:45 | 3525 | 270 | 266 | 252.9 | 240 | 121 | 1 |
| 2025-07-08 | 582.727 | 2025-07-08 14:45 | 3613 | 444.92 | 2025-07-08 17:15 | 3623 | 1013.44 | 2025-07-08 17:15 | 3623 | 286 | 261 | 219.4 | 233 | 135 | 1 |
| 2025-07-09 | 580.307 | 2025-07-09 15:00 | 3710 | 429.132 | 2025-07-09 17:30 | 3720 | 993.115 | 2025-07-09 17:00 | 3718 | 360 | 253 | 149.2 | 227 | 117 | 1 |
| 2025-07-10 | 588.281 | 2025-07-10 16:45 | 3813 | 436.497 | 2025-07-10 16:15 | 3811 | 1019.24 | 2025-07-10 16:45 | 3813 | 412 | 267 | 112.2 | 229 | 122 | 1 |
| 2025-07-11 | 591.697 | 2025-07-11 17:15 | 3911 | 446.793 | 2025-07-11 15:45 | 3905 | 1033.64 | 2025-07-11 17:15 | 3911 | 308 | 259 | 224 | 237 | 131 | 1 |
| 2025-07-12 | 596.245 | 2025-07-12 16:30 | 4004 | 453.647 | 2025-07-12 16:00 | 4002 | 1040.94 | 2025-07-12 16:30 | 4004 | 262 | 271 | 269.1 | 242 | 122 | 1 |
| 2025-07-13 | 574.846 | 2025-07-13 17:15 | 4103 | 448.447 | 2025-07-13 17:30 | 4104 | 1021.42 | 2025-07-13 16:45 | 4101 | 252 | 264 | 258.2 | 244 | 122 | 1 |
| 2025-07-14 | 593.01 | 2025-07-14 19:00 | 4206 | 440.783 | 2025-07-14 17:15 | 4199 | 1019.34 | 2025-07-14 17:30 | 4200 | 483 | 264 | 35.9 | 235 | 123 | 1 |
| 2025-07-15 | 573.24 | 2025-07-15 16:00 | 4290 | 454.964 | 2025-07-15 17:15 | 4295 | 1021.84 | 2025-07-15 17:15 | 4295 | 296 | 252 | 212.2 | 247 | 132 | 1 |
| 2025-07-16 | 595.207 | 2025-07-16 15:45 | 4385 | 467.873 | 2025-07-16 15:45 | 4385 | 1063.03 | 2025-07-16 15:45 | 4385 | 449 | 281 | 75.7 | 257 | 142 | 1 |
| 2025-07-17 | 575.405 | 2025-07-17 16:15 | 4483 | 464.769 | 2025-07-17 17:15 | 4487 | 1034.22 | 2025-07-17 17:30 | 4488 | 306 | 257 | 207.2 | 259 | 124 | 1 |
| 2025-07-18 | 578.007 | 2025-07-18 16:30 | 4580 | 450.682 | 2025-07-18 17:15 | 4583 | 1021.8 | 2025-07-18 17:00 | 4582 | 300 | 247 | 219.9 | 234 | 120 | 1 |
| 2025-07-19 | 595.071 | 2025-07-19 16:00 | 4674 | 451.486 | 2025-07-19 17:15 | 4679 | 1034.12 | 2025-07-19 16:00 | 4674 | 273 | 269 | 257.8 | 234 | 126 | 1 |
| 2025-07-20 | 600.272 | 2025-07-20 16:30 | 4772 | 418.803 | 2025-07-20 17:45 | 4777 | 1013.14 | 2025-07-20 16:30 | 4772 | 260 | 273 | 274.6 | 207 | 121 | 1 |
| 2025-07-21 | 559.782 | 2025-07-21 16:30 | 4868 | 438.59 | 2025-07-21 17:15 | 4871 | 994.452 | 2025-07-21 17:15 | 4871 | 320 | 253 | 175.3 | 243 | 134 | 1 |
| 2025-07-22 | 557.977 | 2025-07-22 13:30 | 4952 | 440.306 | 2025-07-22 17:15 | 4967 | 986.8 | 2025-07-22 17:15 | 4967 | 270 | 247 | 217.6 | 237 | 124 | 1 |
| 2025-07-23 | 595.165 | 2025-07-23 16:45 | 5061 | 443.687 | 2025-07-23 16:15 | 5059 | 1033.4 | 2025-07-23 16:45 | 5061 | 266 | 276 | 261.3 | 242 | 130 | 1 |
| 2025-07-24 | 561.219 | 2025-07-24 16:30 | 5156 | 434.65 | 2025-07-24 17:15 | 5159 | 987.151 | 2025-07-24 17:15 | 5159 | 432 | 256 | 57.7 | 235 | 125 | 1 |
| 2025-07-25 | 604.196 | 2025-07-25 17:30 | 5256 | 455.084 | 2025-07-25 17:30 | 5256 | 1058.78 | 2025-07-25 17:30 | 5256 | 403 | 267 | 139 | 248 | 134 | 1 |
| 2025-07-26 | 593.103 | 2025-07-26 17:30 | 5352 | 441.453 | 2025-07-26 16:15 | 5347 | 1025.11 | 2025-07-26 17:15 | 5351 | 310 | 270 | 215.5 | 223 | 127 | 1 |

… (311 more rows and more columns in the original file)

**Sheet: Plate 2**

| Plate 2. Load duration, substation total |   |   |   |   |
|---|---|---|---|---|
| Plotted values: columns A and C. kVA equaled or exceeded for the given percent of the intervals with readings. |   |   |   |   |
| Percent of the year | Rank | Substation, kVA | Intervals with a substation total | 34871 |
| 0 | 1 | 1073.39 | Intervals in the meter year, local | 35036 |
| 0.1 | 35 | 1055.39 | Intervals with no total | 165 |
| 0.2 | 70 | 1048.71 |   |   |
| 0.3 | 105 | 1043.02 | 1 percent point | 1022.08 |
| 0.4 | 140 | 1038.82 | 10 percent point | 927.72 |
| 0.5 | 175 | 1035.39 | 50 percent point | 818.277 |
| 0.6 | 210 | 1032.75 | Lowest | 689.928 |
| 0.7 | 245 | 1029.6 | Hours in 1 percent of the readings | 87.1775 |
| 0.8 | 279 | 1026.5 |   |   |
| 0.9 | 314 | 1024.41 |   |   |
| 1 | 349 | 1022.08 |   |   |
| 1.1 | 384 | 1020.47 |   |   |
| 1.2 | 419 | 1018.86 |   |   |
| 1.3 | 454 | 1017.06 |   |   |
| 1.4 | 489 | 1015.22 |   |   |
| 1.5 | 524 | 1013.36 |   |   |
| 1.6 | 558 | 1011.82 |   |   |
| 1.7 | 593 | 1010.53 |   |   |
| 1.8 | 628 | 1009.16 |   |   |
| 1.9 | 663 | 1007.61 |   |   |
| 2 | 698 | 1005.61 |   |   |
| 2.1 | 733 | 1003.94 |   |   |
| 2.2 | 768 | 1002.71 |   |   |
| 2.3 | 803 | 1001.61 |   |   |
| 2.4 | 837 | 1000.24 |   |   |
| 2.5 | 872 | 998.688 |   |   |
| 2.6 | 907 | 996.62 |   |   |
| 2.7 | 942 | 994.706 |   |   |
| 2.8 | 977 | 993.396 |   |   |
| 2.9 | 1012 | 992.228 |   |   |
| 3 | 1047 | 990.796 |   |   |
| 3.1 | 1082 | 989.505 |   |   |
| 3.2 | 1116 | 988.032 |   |   |
| 3.3 | 1151 | 986.639 |   |   |
| 3.4 | 1186 | 985.343 |   |   |
| 3.5 | 1221 | 984.035 |   |   |
| 3.6 | 1256 | 982.902 |   |   |
| 3.7 | 1291 | 981.202 |   |   |
| 3.8 | 1326 | 980.093 |   |   |
| 3.9 | 1360 | 978.824 |   |   |
| 4 | 1395 | 977.839 |   |   |
| 4.1 | 1430 | 976.208 |   |   |
| 4.2 | 1465 | 975.334 |   |   |
| 4.3 | 1500 | 973.95 |   |   |
| 4.4 | 1535 | 972.745 |   |   |
| 4.5 | 1570 | 971.417 |   |   |
| 4.6 | 1605 | 970.327 |   |   |
| 4.7 | 1639 | 969.423 |   |   |
| 4.8 | 1674 | 968.504 |   |   |
| 4.9 | 1709 | 967.327 |   |   |
| 5 | 1744 | 965.945 |   |   |
| 5.1 | 1779 | 964.818 |   |   |
| 5.2 | 1814 | 963.578 |   |   |
| 5.3 | 1849 | 962.621 |   |   |
| 5.4 | 1884 | 961.52 |   |   |
| 5.5 | 1918 | 960.635 |   |   |
| 5.6 | 1953 | 959.53 |   |   |

… (944 more rows in the original file)

**Sheet: Plate 3**

| Plate 3. Demand by time of day, substation total |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Plotted values: columns B, C, E and F. Average is the mean of the 15-minute kVA that start in the hour. Hour 17 is 17:00 to 18:00 local. |   |   |   |   |   |   |
| Hour | Summer average, kVA | Summer highest, kVA | 15 min ending, local | Winter average, kVA | Winter highest, kVA | 15 min ending, local |
| 0 | 800.154 | 895.121 | 2025-08-09 00:15 | 752.973 | 830.573 | 2026-01-25 00:15 |
| 1 | 785.696 | 873.601 | 2025-08-07 01:15 | 747.305 | 831.108 | 2026-01-26 02:00 |
| 2 | 776.482 | 858.793 | 2025-08-07 02:15 | 745.187 | 826.951 | 2026-01-25 02:45 |
| 3 | 779.454 | 874.906 | 2025-08-07 03:30 | 750.612 | 837.672 | 2026-01-25 04:00 |
| 4 | 793.804 | 897.225 | 2025-08-07 04:15 | 765.277 | 864.347 | 2026-01-25 04:45 |
| 5 | 822.843 | 921.434 | 2025-08-07 06:00 | 792.066 | 882.89 | 2026-01-25 06:00 |
| 6 | 861.867 | 975.478 | 2025-08-07 07:00 | 828.473 | 919.359 | 2026-01-24 07:00 |
| 7 | 877.81 | 978.755 | 2025-07-28 08:00 | 839.333 | 918.716 | 2026-01-25 07:15 |
| 8 | 876.494 | 974.874 | 2025-08-07 08:15 | 826.815 | 912.687 | 2026-01-24 08:30 |
| 9 | 877.294 | 973.686 | 2025-08-07 09:30 | 811.627 | 889.524 | 2026-01-25 09:15 |
| 10 | 883.872 | 984.211 | 2025-08-07 11:00 | 802.735 | 887.089 | 2026-01-25 10:45 |
| 11 | 895.447 | 1014.78 | 2025-08-07 11:30 | 797.689 | 861.577 | 2026-01-26 11:15 |
| 12 | 911.011 | 1018.86 | 2025-08-07 12:30 | 793.944 | 850.572 | 2026-01-25 12:15 |
| 13 | 928.273 | 1037.2 | 2025-08-07 14:00 | 792.8 | 856.419 | 2025-11-02 14:00 |
| 14 | 947.213 | 1064.94 | 2025-08-07 15:00 | 793.61 | 871.121 | 2025-11-02 15:00 |
| 15 | 960.832 | 1072.86 | 2025-08-07 15:30 | 796.128 | 874.164 | 2025-11-02 16:00 |
| 16 | 969.162 | 1073.39 | 2025-08-07 17:00 | 801.987 | 885.528 | 2025-11-01 16:15 |
| 17 | 964.902 | 1068.94 | 2025-08-07 17:15 | 816.384 | 884.783 | 2025-11-01 18:00 |
| 18 | 936.771 | 1051.35 | 2025-08-07 18:15 | 826.023 | 891.68 | 2026-01-25 19:00 |
| 19 | 905.608 | 1006.74 | 2025-08-07 19:15 | 825.549 | 895.264 | 2026-01-25 19:15 |
| 20 | 885.262 | 1000.29 | 2025-08-07 20:30 | 818.899 | 897.478 | 2026-01-26 20:30 |
| 21 | 854.416 | 956.348 | 2025-08-07 21:15 | 801.203 | 875.253 | 2026-01-25 21:15 |
| 22 | 831.617 | 920.706 | 2025-08-06 22:30 | 783.855 | 858.065 | 2026-01-24 22:15 |
| 23 | 817.322 | 900.061 | 2025-08-07 23:15 | 767.135 | 859.078 | 2026-01-25 23:15 |

**Sheet: Plate 4**

| Plate 4. Phase current, monthly highest 15-minute amps, tie open |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Amps are straight meter readings. Tie-closed intervals and the 2025-10-14 M-2B test are left out. Percent unbalance = largest departure from the average of the three, over the average. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| M-2B amps from 2025-07-02 to 2025-09-12 do not include MCC-24, which was on SS-1. M-24 does not log amps by phase, so nothing is added. The 52-2A amps are net of the solar array. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | M-2A phase A | M-2A phase B | M-2A phase C | Average | Percent unbalance | Phase A, 15 min ending | Phase B, 15 min ending | Phase C, 15 min ending | M-2B phase A | M-2B phase B | M-2B phase C | Average | Percent unbalance | Phase A, 15 min ending | Phase B, 15 min ending |
| 202506 | 643 | 640 | 632 | 638.333 | 0.9922 | 2025-06-23 20:45 | 2025-06-23 20:45 | 2025-06-23 20:45 | 551 | 528 | 513 | 530.667 | 3.8317 | 2025-06-30 17:00 | 2025-06-30 17:00 |
| 202507 | 705 | 707 | 688 | 700 | 1.7143 | 2025-07-14 19:00 | 2025-07-14 19:00 | 2025-07-14 19:00 | 545 | 527 | 508 | 526.667 | 3.5443 | 2025-07-01 17:15 | 2025-07-01 17:15 |
| 202508 | 707 | 703 | 697 | 702.333 | 0.7594 | 2025-08-07 20:30 | 2025-08-07 20:30 | 2025-08-07 20:30 | 358 | 347 | 335 | 346.667 | 3.3654 | 2025-08-20 17:00 | 2025-08-20 17:00 |
| 202509 | 692 | 691 | 674 | 685.667 | 1.7015 | 2025-09-07 16:30 | 2025-09-07 16:30 | 2025-09-07 16:30 | 560 | 540 | 524 | 541.333 | 3.4483 | 2025-09-13 17:00 | 2025-09-13 17:00 |
| 202510 | 628 | 624 | 620 | 624 | 0.641 | 2025-10-28 18:45 | 2025-10-28 18:45 | 2025-10-28 18:45 | 513 | 497 | 480 | 496.667 | 3.3557 | 2025-10-02 17:45 | 2025-10-02 17:45 |
| 202511 | 615 | 614 | 603 | 610.667 | 1.2555 | 2025-11-13 18:00 | 2025-11-29 18:30 | 2025-11-29 18:30 | 487 | 472 | 454 | 471 | 3.6093 | 2025-11-01 18:00 | 2025-11-01 18:00 |
| 202512 | 618 | 614 | 602 | 611.333 | 1.5267 | 2025-12-28 07:00 | 2025-12-14 07:00 | 2025-12-14 07:15 | 487 | 468 | 454 | 469.667 | 3.6906 | 2025-12-13 08:00 | 2025-12-13 08:00 |
| 202601 | 631 | 631 | 617 | 626.333 | 1.4902 | 2026-01-26 07:30 | 2026-01-26 07:30 | 2026-01-24 07:00 | 518 | 500 | 482 | 500 | 3.6 | 2026-01-25 07:15 | 2026-01-25 07:15 |
| 202602 | 607 | 605 | 595 | 602.333 | 1.2175 | 2026-02-24 08:15 | 2026-02-24 08:15 | 2026-02-21 07:15 | 481 | 463 | 447 | 463.667 | 3.7383 | 2026-02-05 18:30 | 2026-02-05 18:30 |
| 202603 | 621 | 612 | 607 | 613.333 | 1.25 | 2026-03-21 07:30 | 2026-03-21 07:30 | 2026-03-21 07:30 | 489 | 471 | 457 | 472.333 | 3.5286 | 2026-03-20 07:45 | 2026-03-20 07:30 |
| 202604 | 604 | 612 | 598 | 604.667 | 1.2128 | 2026-04-05 06:15 | 2026-04-05 06:15 | 2026-04-05 07:30 | 497 | 479 | 463 | 479.667 | 3.6136 | 2026-04-02 07:15 | 2026-04-02 07:15 |
| 202605 | 637 | 636 | 624 | 632.333 | 1.3179 | 2026-05-25 17:45 | 2026-05-25 17:45 | 2026-05-25 17:45 | 529 | 513 | 500 | 514 | 2.9183 | 2026-05-24 15:15 | 2026-05-24 15:15 |

… (more columns in the original file)

**Sheet: Plate 5**

| Plate 5. Demand and plant flow |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Plotted values: columns B and C. One point for each day. 2026-04-19 has no readings. The trend is a least-squares straight line through all other days. |   |   |   |   |   |   |
| Local day | Finished water, MGD | Highest substation kVA of the day | R4 row | Season | Slope, kVA per MGD | 10.4193 |
| 2025-06-01 | 33.7 | 933.808 | 5 | Summer | Intercept, kVA | 573.23 |
| 2025-06-02 | 34.6 | 931.064 | 6 | Summer | R squared | 0.9169 |
| 2025-06-03 | 33.1 | 916.179 | 7 | Summer | Highest flow in the meter year, MGD | 48.2 |
| 2025-06-04 | 33.8 | 939.571 | 8 | Summer | 2022 maximum day, MGD | 59.4 |
| 2025-06-05 | 33.8 | 941.643 | 9 | Summer | Trend at the 2022 maximum day, kVA | 1192 |
| 2025-06-06 | 34.6 | 951.683 | 10 | Summer | Less the meter-year summer maximum, kVA | 119 |
| 2025-06-07 | 35.7 | 948.543 | 11 | Summer | The last two are beyond the plotted data (extrapolated). |   |
| 2025-06-08 | 35.5 | 950.415 | 12 | Summer |   |   |
| 2025-06-09 | 35.7 | 957.049 | 13 | Summer |   |   |
| 2025-06-10 | 34 | 925.882 | 14 | Summer |   |   |
| 2025-06-11 | 33.6 | 926.305 | 15 | Summer |   |   |
| 2025-06-12 | 35 | 951.83 | 16 | Summer |   |   |
| 2025-06-13 | 31.5 | 919.867 | 17 | Summer |   |   |
| 2025-06-14 | 33.5 | 937.203 | 18 | Summer |   |   |
| 2025-06-15 | 33.5 | 928.275 | 19 | Summer |   |   |
| 2025-06-16 | 34.9 | 941.872 | 20 | Summer |   |   |
| 2025-06-17 | 36.2 | 955.208 | 21 | Summer |   |   |
| 2025-06-18 | 37.9 | 980.479 | 22 | Summer |   |   |
| 2025-06-19 | 34.3 | 948.089 | 23 | Summer |   |   |
| 2025-06-20 | 35.3 | 941.393 | 24 | Summer |   |   |
| 2025-06-21 | 37.1 | 981.552 | 25 | Summer |   |   |
| 2025-06-22 | 39.1 | 989.302 | 26 | Summer |   |   |
| 2025-06-23 | 39.6 | 987.136 | 27 | Summer |   |   |
| 2025-06-24 | 36.8 | 954.709 | 28 | Summer |   |   |
| 2025-06-25 | 35.7 | 963.217 | 29 | Summer |   |   |
| 2025-06-26 | 36.3 | 967.814 | 30 | Summer |   |   |
| 2025-06-27 | 35 | 955.569 | 31 | Summer |   |   |
| 2025-06-28 | 36.6 | 960.635 | 32 | Summer |   |   |
| 2025-06-29 | 38.2 | 986.177 | 33 | Summer |   |   |
| 2025-06-30 | 38.8 | 976.205 | 34 | Summer |   |   |
| 2025-07-01 | 40.3 | 1001.74 | 35 | Summer |   |   |
| 2025-07-02 | 36.3 | 952.223 | 36 | Summer |   |   |
| 2025-07-03 | 37.6 | 970.285 | 37 | Summer |   |   |
| 2025-07-04 | 40.2 | 992.228 | 38 | Summer |   |   |
| 2025-07-05 | 43.6 | 1025.59 | 39 | Summer |   |   |
| 2025-07-06 | 42.8 | 1013.72 | 40 | Summer |   |   |
| 2025-07-07 | 42.7 | 1022.88 | 41 | Summer |   |   |
| 2025-07-08 | 42.1 | 1013.44 | 42 | Summer |   |   |
| 2025-07-09 | 41.8 | 993.115 | 43 | Summer |   |   |
| 2025-07-10 | 43.3 | 1019.24 | 44 | Summer |   |   |
| 2025-07-11 | 42.8 | 1033.64 | 45 | Summer |   |   |
| 2025-07-12 | 43.6 | 1040.94 | 46 | Summer |   |   |
| 2025-07-13 | 43.5 | 1021.42 | 47 | Summer |   |   |
| 2025-07-14 | 42.7 | 1019.34 | 48 | Summer |   |   |
| 2025-07-15 | 44.2 | 1021.84 | 49 | Summer |   |   |
| 2025-07-16 | 44.6 | 1063.03 | 50 | Summer |   |   |
| 2025-07-17 | 44.1 | 1034.22 | 51 | Summer |   |   |
| 2025-07-18 | 44.4 | 1021.8 | 52 | Summer |   |   |
| 2025-07-19 | 42.8 | 1034.12 | 53 | Summer |   |   |
| 2025-07-20 | 42.5 | 1013.14 | 54 | Summer |   |   |
| 2025-07-21 | 40 | 994.452 | 55 | Summer |   |   |
| 2025-07-22 | 41.7 | 986.8 | 56 | Summer |   |   |
| 2025-07-23 | 41 | 1033.4 | 57 | Summer |   |   |
| 2025-07-24 | 41 | 987.151 | 58 | Summer |   |   |
| 2025-07-25 | 43.2 | 1058.78 | 59 | Summer |   |   |
| 2025-07-26 | 44.6 | 1025.11 | 60 | Summer |   |   |
| 2025-07-27 | 44.4 | 1042.09 | 61 | Summer |   |   |

… (308 more rows in the original file)

**Sheet: Plate 6**

| Plate 6. Calculated load and capacity |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Plotted values: columns B and D are the blocks, C and E the running height of each stack. Live formulas on Tables 5-9. |   |   |   |   |   |   |
| Block, bottom to top | Hot weather, block kVA | Hot weather, top of block | Hard cold, block kVA | Hard cold, top of block | In service | Under 1,500 kVA in both stacks? |
| Highest load, meter year | 1073 | 1073 | 919 | 919 |   | Yes |
| Code margin, 25 percent | 268 | 1341 | 230 | 1149 |   | Yes |
| Centrifuge and polymer skid | 117 | 1458 | 117 | 1266 | 2026-10-01 | Yes |
| Electric heaters | 0 | 1458 | 200 | 1466 | 2026-11-02 | Yes |
| Truck chargers | 154 | 1612 | 154 | 1620 | 2026-11-16 | No |
| Scour blower, one of two | 152 | 1764 | 152 | 1772 | 2027-02-01 | No |
| UV reactors, two of three | 148 | 1912 | 148 | 1920 | 2027-05-03 | No |
| UV room cooling | 42 | 1954 | 0 | 1920 | 2027-05-03 | No |
| Capacity today: one transformer, the smaller (T-2B, no fans) | 1500 |   |   |   |   |   |
| Capacity after fans are fitted to T-2B and 52-2B is reset | 2000 |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: ratings, rules and event windows |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are entries. Everything else in this workbook is either a reading as received (R sheets) or a formula. |   |   |   |   |
| Item | Value | Unit |   | Source |
| T-2A rating, fans running | 2000 | kVA |   | SS-2\_equipment\_records.pdf sheet 1: AA/FA 1500/2000, six fan motors, panel FCP-2A. Shop log 2025-06-24, 09-18, 12-11 and 2026-03-12: both stages run. |
| T-2B rating today, no fans | 1500 | kVA |   | SS-2\_equipment\_records.pdf sheet 2: AA/FFA 1500/2000, fan motors blank, fan control panel blank. Blank = no such item at survey. |
| T-2B rating with fans fitted | 2000 | kVA |   | Same nameplate, FFA rating. Subject to the manufacturer and the engineer of record. |
| Self-cooled rating, each transformer | 1500 | kVA |   | Same nameplates. Limit for each bus with the tie open, EDC-06 6.3. |
| Factor on existing maximum demand | 1.25 | x |   | NEC 2023, 220.87(2), called up by EDC-06 6.4. |
| 52-2B long-time pickup, as left | 2000 | A |   | SS-2\_equipment\_records.pdf sheet 3 (0.625 x 3200 A). |
| 52-2A and 52-2T long-time pickup, as left | 2400 | A |   | SS-2\_equipment\_records.pdf sheet 3 (0.750 x 3200 A). |
| Nominal voltage | 480 | V |   | E-201 Rev 5. |
| 2022 maximum day, finished water | 59.4 | MGD |   | R7 Max day history, 7/19/2022, the highest of 2016 to 2025. |
| EV energy needed each night | 600 | kWh |   | R6 Load list: 8 trucks x 75 kWh. |
| Event windows, local time (from the shop log) |   |   |   |   |
| Event | Start, local | End, local | Case code | What was done and source |
| MCC-24 on alternate source SS-1 | 2025-07-02 08:50 | 2025-09-12 14:10 | M | MCC-24 is a Bus B load but was fed from SS-1. M-24 kW and kVAR added to Bus B. Intervals that straddle a change carry the fraction of the interval. Shop log 2025-07-02 0850 and 2025-09-12 1410. |
| T-2A out, tie closed | 2025-10-06 07:30 | 2025-10-09 15:30 | T | M-2B reads both buses. Substation total is good. No bus split. Shop log 2025-10-06 0730 and 2025-10-09 1530. |
| M-2B test, TS-2B open | 2025-10-14 08:15 | 2025-10-14 14:40 | X | M-2B reads zero. Bus B was not off (52-2B was not opened). Not filled. The interval ending 14:45 is also dropped because it is part test. Shop log 2025-10-14. |
| M-2B phase C current leads reversed | 2025-10-14 14:40 | 2026-04-09 11:50 | R | Amps are good. kW and kVAR count phase C backward, so they read (Ia+Ib-Ic)/(Ia+Ib+Ic) of true, about 36 percent. Each reading is multiplied by (Ia+Ib+Ic)/(Ia+Ib-Ic). Check: corrected kVA equals kVA from amps and volts within 1 percent in every interval. Shop log 2025-10-14 1440 and 2026-04-09 1150. … |
| T-2B out, tie closed | 2026-04-06 07:40 | 2026-04-09 16:20 | T | M-2A reads both buses. Substation total is good. No bus split. Shop log 2026-04-06 0740 and 2026-04-09 1620. |
| Power monitoring server down | 2026-04-18 23:30 | 2026-04-20 10:15 | G | No readings from any main or M-24. Not filled. Window is from the files: last reading ends 23:30 on 4/18, first reading ends 10:30 on 4/20. The shop log says 2230 on 4/18 (matches the meter clock, CST). |
| Clocks |   |   |   |   |
| M-2A, M-2B, M-24: CST all year (UTC-6). PVM-1: UTC. Local prevailing time = CST + 1 h from 2025-06-01 to 2025-11-02 and from 2026-03-08 to 2026-05-31. |   |   |   |   |
| All stamps are the end of the 15-minute interval. An interval belongs to the day, hour and month in which it starts. Summer is May to September, winter is November to March (DS-17). |   |   |   |   |
| Case codes on Calc: N normal. M, R, T, X, G as above. TR both. O = after midnight local on 2026-06-01, outside the meter year, not used. The first hour of 2025-06-01 local is not in the export. |   |   |   |   |

**Sheet: Calc**

| Calc: 15-minute load, calculated from the readings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Row n here is row n on R1 SS-2 mains and R2 MCC-24, and line n of the csv files. Columns A to I and V are fixed labels set from the clocks and the event windows on Inputs. Columns J to U are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bus A = M-2A + PVM-1.   Bus B = M-2B x factor + M-24 x share on SS-1.   Substation = kW and kVAR of the two buses added, then converted to kVA (EDC-06 6.4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Interval end, meter clock (CST) | Interval end, local | Local day | Local hour | Local month | Season (S, W, -) | Tie closed (1 = yes) | M-2B off for test (1 = yes) | Share of interval MCC-24 was on SS-1 | M-2B factor for reversed CT | PVM-1, kW | Bus A load, kW | Bus A load, kVAR | Bus B load, kW | Bus B load, kVAR | Substation, kW |
| 2025-06-01 00:15 | 2025-06-01 01:15 | 2025-06-01 | 1 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 376 | 190 | 283 | 159 | 659 |
| 2025-06-01 00:30 | 2025-06-01 01:30 | 2025-06-01 | 1 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 375 | 187 | 283 | 158 | 658 |
| 2025-06-01 00:45 | 2025-06-01 01:45 | 2025-06-01 | 1 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 375 | 188 | 282 | 159 | 657 |
| 2025-06-01 01:00 | 2025-06-01 02:00 | 2025-06-01 | 1 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 373 | 183 | 283 | 159 | 656 |
| 2025-06-01 01:15 | 2025-06-01 02:15 | 2025-06-01 | 2 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 368 | 181 | 284 | 159 | 652 |
| 2025-06-01 01:30 | 2025-06-01 02:30 | 2025-06-01 | 2 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 372 | 183 | 281 | 158 | 653 |
| 2025-06-01 01:45 | 2025-06-01 02:45 | 2025-06-01 | 2 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 365 | 179 | 282 | 155 | 647 |
| 2025-06-01 02:00 | 2025-06-01 03:00 | 2025-06-01 | 2 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 363 | 182 | 280 | 153 | 643 |
| 2025-06-01 02:15 | 2025-06-01 03:15 | 2025-06-01 | 3 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 365 | 183 | 281 | 154 | 646 |
| 2025-06-01 02:30 | 2025-06-01 03:30 | 2025-06-01 | 3 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 368 | 186 | 285 | 155 | 653 |
| 2025-06-01 02:45 | 2025-06-01 03:45 | 2025-06-01 | 3 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 369 | 189 | 285 | 154 | 654 |
| 2025-06-01 03:00 | 2025-06-01 04:00 | 2025-06-01 | 3 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 371 | 188 | 283 | 154 | 654 |
| 2025-06-01 03:15 | 2025-06-01 04:15 | 2025-06-01 | 4 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 375 | 191 | 286 | 154 | 661 |
| 2025-06-01 03:30 | 2025-06-01 04:30 | 2025-06-01 | 4 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 381 | 191 | 284 | 154 | 665 |
| 2025-06-01 03:45 | 2025-06-01 04:45 | 2025-06-01 | 4 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 395 | 198 | 283 | 153 | 678 |
| 2025-06-01 04:00 | 2025-06-01 05:00 | 2025-06-01 | 4 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 381 | 191 | 286 | 155 | 667 |
| 2025-06-01 04:15 | 2025-06-01 05:15 | 2025-06-01 | 5 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 387 | 190 | 292 | 159 | 679 |
| 2025-06-01 04:30 | 2025-06-01 05:30 | 2025-06-01 | 5 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 392 | 193 | 292 | 159 | 684 |
| 2025-06-01 04:45 | 2025-06-01 05:45 | 2025-06-01 | 5 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 399 | 196 | 292 | 161 | 691 |
| 2025-06-01 05:00 | 2025-06-01 06:00 | 2025-06-01 | 5 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 410 | 203 | 288 | 160 | 698 |
| 2025-06-01 05:15 | 2025-06-01 06:15 | 2025-06-01 | 6 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 410 | 204 | 296 | 160 | 706 |
| 2025-06-01 05:30 | 2025-06-01 06:30 | 2025-06-01 | 6 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 420 | 207 | 302 | 164 | 722 |
| 2025-06-01 05:45 | 2025-06-01 06:45 | 2025-06-01 | 6 | 202506 | S | 0 | 0 | 0 | 1 | 0 | 422 | 207 | 301 | 164 | 723 |
| 2025-06-01 06:00 | 2025-06-01 07:00 | 2025-06-01 | 6 | 202506 | S | 0 | 0 | 0 | 1 | 1.2 | 423.2 | 209 | 306 | 169 | 729.2 |
| 2025-06-01 06:15 | 2025-06-01 07:15 | 2025-06-01 | 7 | 202506 | S | 0 | 0 | 0 | 1 | 3.1 | 429.1 | 214 | 308 | 169 | 737.1 |
| 2025-06-01 06:30 | 2025-06-01 07:30 | 2025-06-01 | 7 | 202506 | S | 0 | 0 | 0 | 1 | 8.8 | 434.8 | 216 | 303 | 165 | 737.8 |
| 2025-06-01 06:45 | 2025-06-01 07:45 | 2025-06-01 | 7 | 202506 | S | 0 | 0 | 0 | 1 | 11.7 | 433.7 | 216 | 305 | 167 | 738.7 |
| 2025-06-01 07:00 | 2025-06-01 08:00 | 2025-06-01 | 7 | 202506 | S | 0 | 0 | 0 | 1 | 10.6 | 428.6 | 214 | 307 | 168 | 735.6 |
| 2025-06-01 07:15 | 2025-06-01 08:15 | 2025-06-01 | 8 | 202506 | S | 0 | 0 | 0 | 1 | 10.6 | 425.6 | 212 | 303 | 166 | 728.6 |
| 2025-06-01 07:30 | 2025-06-01 08:30 | 2025-06-01 | 8 | 202506 | S | 0 | 0 | 0 | 1 | 4.6 | 423.6 | 210 | 303 | 166 | 726.6 |
| 2025-06-01 07:45 | 2025-06-01 08:45 | 2025-06-01 | 8 | 202506 | S | 0 | 0 | 0 | 1 | 23.2 | 421.2 | 208 | 304 | 167 | 725.2 |
| 2025-06-01 08:00 | 2025-06-01 09:00 | 2025-06-01 | 8 | 202506 | S | 0 | 0 | 0 | 1 | 39 | 427 | 213 | 304 | 168 | 731 |
| 2025-06-01 08:15 | 2025-06-01 09:15 | 2025-06-01 | 9 | 202506 | S | 0 | 0 | 0 | 1 | 41.7 | 427.7 | 213 | 308 | 168 | 735.7 |
| 2025-06-01 08:30 | 2025-06-01 09:30 | 2025-06-01 | 9 | 202506 | S | 0 | 0 | 0 | 1 | 39.8 | 429.8 | 217 | 305 | 167 | 734.8 |
| 2025-06-01 08:45 | 2025-06-01 09:45 | 2025-06-01 | 9 | 202506 | S | 0 | 0 | 0 | 1 | 63.1 | 429.1 | 216 | 306 | 168 | 735.1 |
| 2025-06-01 09:00 | 2025-06-01 10:00 | 2025-06-01 | 9 | 202506 | S | 0 | 0 | 0 | 1 | 61.2 | 432.2 | 214 | 306 | 169 | 738.2 |
| 2025-06-01 09:15 | 2025-06-01 10:15 | 2025-06-01 | 10 | 202506 | S | 0 | 0 | 0 | 1 | 74.4 | 431.4 | 212 | 310 | 171 | 741.4 |
| 2025-06-01 09:30 | 2025-06-01 10:30 | 2025-06-01 | 10 | 202506 | S | 0 | 0 | 0 | 1 | 80.1 | 431.1 | 211 | 313 | 175 | 744.1 |
| 2025-06-01 09:45 | 2025-06-01 10:45 | 2025-06-01 | 10 | 202506 | S | 0 | 0 | 0 | 1 | 76.9 | 431.9 | 210 | 314 | 176 | 745.9 |
| 2025-06-01 10:00 | 2025-06-01 11:00 | 2025-06-01 | 10 | 202506 | S | 0 | 0 | 0 | 1 | 80 | 435 | 209 | 318 | 176 | 753 |
| 2025-06-01 10:15 | 2025-06-01 11:15 | 2025-06-01 | 11 | 202506 | S | 0 | 0 | 0 | 1 | 57.6 | 434.6 | 211 | 317 | 179 | 751.6 |
| 2025-06-01 10:30 | 2025-06-01 11:30 | 2025-06-01 | 11 | 202506 | S | 0 | 0 | 0 | 1 | 46.6 | 441.6 | 216 | 316 | 178 | 757.6 |
| 2025-06-01 10:45 | 2025-06-01 11:45 | 2025-06-01 | 11 | 202506 | S | 0 | 0 | 0 | 1 | 65 | 440 | 214 | 322 | 180 | 762 |
| 2025-06-01 11:00 | 2025-06-01 12:00 | 2025-06-01 | 11 | 202506 | S | 0 | 0 | 0 | 1 | 78.3 | 437.3 | 214 | 323 | 177 | 760.3 |
| 2025-06-01 11:15 | 2025-06-01 12:15 | 2025-06-01 | 12 | 202506 | S | 0 | 0 | 0 | 1 | 98.7 | 443.7 | 215 | 324 | 178 | 767.7 |
| 2025-06-01 11:30 | 2025-06-01 12:30 | 2025-06-01 | 12 | 202506 | S | 0 | 0 | 0 | 1 | 75.3 | 447.3 | 219 | 323 | 176 | 770.3 |
| 2025-06-01 11:45 | 2025-06-01 12:45 | 2025-06-01 | 12 | 202506 | S | 0 | 0 | 0 | 1 | 85.4 | 446.4 | 220 | 325 | 177 | 771.4 |
| 2025-06-01 12:00 | 2025-06-01 13:00 | 2025-06-01 | 12 | 202506 | S | 0 | 0 | 0 | 1 | 99.5 | 441.5 | 218 | 329 | 178 | 770.5 |
| 2025-06-01 12:15 | 2025-06-01 13:15 | 2025-06-01 | 13 | 202506 | S | 0 | 0 | 0 | 1 | 107.7 | 443.7 | 220 | 334 | 181 | 777.7 |
| 2025-06-01 12:30 | 2025-06-01 13:30 | 2025-06-01 | 13 | 202506 | S | 0 | 0 | 0 | 1 | 99.8 | 450.8 | 218 | 338 | 183 | 788.8 |
| 2025-06-01 12:45 | 2025-06-01 13:45 | 2025-06-01 | 13 | 202506 | S | 0 | 0 | 0 | 1 | 107.5 | 450.5 | 217 | 338 | 186 | 788.5 |
| 2025-06-01 13:00 | 2025-06-01 14:00 | 2025-06-01 | 13 | 202506 | S | 0 | 0 | 0 | 1 | 103.8 | 450.8 | 217 | 340 | 188 | 790.8 |
| 2025-06-01 13:15 | 2025-06-01 14:15 | 2025-06-01 | 14 | 202506 | S | 0 | 0 | 0 | 1 | 99.9 | 451.9 | 219 | 343 | 188 | 794.9 |
| 2025-06-01 13:30 | 2025-06-01 14:30 | 2025-06-01 | 14 | 202506 | S | 0 | 0 | 0 | 1 | 78.7 | 469.7 | 229 | 345 | 188 | 814.7 |
| 2025-06-01 13:45 | 2025-06-01 14:45 | 2025-06-01 | 14 | 202506 | S | 0 | 0 | 0 | 1 | 64.4 | 459.4 | 228 | 344 | 188 | 803.4 |
| 2025-06-01 14:00 | 2025-06-01 15:00 | 2025-06-01 | 14 | 202506 | S | 0 | 0 | 0 | 1 | 59.8 | 466.8 | 235 | 341 | 189 | 807.8 |

… (34,984 more rows and more columns in the original file)

… (7 more sheets in the original file: R1 SS-2 mains, R2 MCC-24, R3 PV portal, R4 Daily flow, R5 Shop log, R6 Load list, R7 Max day history)
