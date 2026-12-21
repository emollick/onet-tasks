# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ORS-03\_Outage\_Records\_Standard\_rev4.docx

[Open the file](inputs/ORS-03_Outage_Records_Standard_rev4.docx) · Word document, 38 KB

Latah Hydro Services operating records standard. Revision 4, effective 1 January 2025. Applies to every plant operated for an owner under contract. Types and hour definitions follow normal industry outage reporting practice.

#### 1. Times and sources

- All records are in Pacific Standard Time all year. October to December is 2,208 hours.

- The generator breaker (52G) times in the SCADA export are the record for units going on and off line. Use the operators log and clearance times for changes with no breaker operation, such as the start and end of a load limit or work on a unit in reserve.

- Record to the minute. Show hours to two decimals and percentages to one.

#### 2. Event types

| **Type** | **Use it for**                                                                                                                                                                       |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PO       | Planned outage. On the issued annual outage schedule with a set start and finish.                                                                                                    |
| MO       | Maintenance outage. Not on the annual schedule, but the work could have waited past the end of the next weekend. What counts is how long it could have waited, not when it was done. |
| FO       | Forced outage. A trip, a failed start, or any condition that needs the unit off before the end of the next weekend.                                                                  |
| RS       | Reserve shutdown. Unit off for low inflow or by choice and able to start.                                                                                                            |
| D        | Derate. Unit available but held below its net capability by an equipment or plant condition. Reduced load for lack of water is not a derate.                                         |

#### 3. Splitting and joining events

- A unit has one outage or reserve event at a time. When the type or the cause changes while the unit is off, end the first event and start the next at the same minute.

- Work that stops a unit in reserve from starting is an outage from clearance issue to clearance release. The reserve event ends and a new one starts if the unit goes back to reserve.

- A planned outage that overruns on its original scope stays planned to the finish. If it overruns because of work found during the outage that was not in the scope, it is planned up to the scheduled finish and forced from then on.

- If a second fault keeps a unit off after the first is cleared, the first event ends when the second fault shows itself.

- Breaker closed is service, test runs included. If a unit comes off again after a test run, that is a new event.

- No derate hours are counted while the unit is off in an outage. The derate stays one event.

- A unit already in an outage gets no separate event when the line or another unit trips.

- An event open at quarter end keeps its number in the next quarter. Count only the hours inside the quarter.

#### 4. Numbering, cause and external events

Number events by unit and year in order of start, for example U1-25-011. Derates share the same series. Mark an event external (Y) when the cause is outside the plant fence, such as loss of the utility line. External outages still count as forced.

| **Code** | **Cause**                                   | **Code** | **Cause**                     |
|----------|---------------------------------------------|----------|-------------------------------|
| C10      | Trashracks and debris                       | E10      | Generator stator              |
| C20      | Intake gate                                 | E20      | Generator rotor               |
| C30      | Penstock                                    | E30      | Excitation                    |
| T10      | Wicket gates, linkage and bushings          | E40      | Generator air coolers         |
| T20      | Turbine guide bearing and its cooling water | E50      | Thrust bearing                |
| T30      | Shaft seal and packing                      | B10      | Unit breaker and transformer  |
| T40      | Runner                                      | B20      | Protection and instruments    |
| G10      | Governor oil system                         | B30      | Station service and batteries |
| G20      | Governor controls                           | B40      | Brakes and start sequence     |
| P10      | Annual inspection                           | X10      | Utility line or substation    |
| W10      | Low inflow                                  | X20      | Other outside cause           |

#### 5. Hours and percentages

| **Term**                   | **Definition**                                                                             |
|----------------------------|--------------------------------------------------------------------------------------------|
| PH                         | Period hours.                                                                              |
| SH, RSH                    | Service hours (breaker closed) and reserve shutdown hours.                                 |
| POH, MOH, FOH              | Planned, maintenance and forced outage hours. SH + RSH + POH + MOH + FOH = PH.             |
| EDH                        | Equivalent derated hours. Derate hours × (net capability − available MW) ÷ net capability. |
| AF                         | Availability factor. (SH + RSH) ÷ PH.                                                      |
| EAF                        | Equivalent availability factor. (SH + RSH − EDH) ÷ PH.                                     |
| FOR                        | Forced outage rate. FOH ÷ (FOH + SH). All forced hours count, external included.           |
| Adjusted AF                | (SH + RSH + external FOH) ÷ PH.                                                            |
| NCF                        | Net capacity factor. Net MWh ÷ (PH × net capability).                                      |
| Plant AF, EAF, Adjusted AF | Unit values weighted by net capability.                                                    |

Tamarack Falls net capability: U1 9.6 MW, U2 9.6 MW, U3 4.2 MW, plant 23.4 MW.

#### 6. Check before issue

Compare service hours with the unit hour meters each month. Explain any difference over 0.5 h. Keep the issued record for seven years.

## TF\_2025\_Planned\_Outage\_Schedule\_rev2.pdf

[Open the file](inputs/TF_2025_Planned_Outage_Schedule_rev2.pdf) · PDF, 3 KB

```
2025 planned outage schedule
Tamarack Falls Hydroelectric Project. Revision 2, issued 18 March 2025. Agreed between Latah Hydro Services and
Huckleberry Range Power LLC.
Outage
Start (PST)
Finish (PST)
Work order
Scope
U1 annual
Mon 8/4/2025
07:00
Fri 8/15/2025
17:00
WO-25-1102
Runner, seal ring and gate inspection. Grease
gates. Generator clean and megger. Relay and
lockout tests. Cooler flush.
U2 annual
Mon 10/6/2025
07:00
Fri 10/31/2025
17:00
WO-25-1188
Runner, seal ring and gate inspection.
Penstock interior walk and coating survey.
Generator covers off, full clean and megger.
Relay and lockout tests. Cooler flush. Scroll
case door gasket.
U3 annual
Wed 11/12/2025
07:00
Fri 11/14/2025
17:00
WO-25-1270
Runner and gate inspection. Draft tube coating
touch-up. Generator megger. Relay and lockout
tests.
U2 is the long outage this year because of the penstock survey and the full generator clean. Wicket gate work in all three
outages is inspection and greasing only.
No full-plant outage is scheduled in 2025. Changes to dates need agreement from both parties at least 30 days ahead.
Issued by Soo-ah Fernandez, Production Manager, Latah Hydro Services
```

## TF\_Breaker\_and\_Alarm\_Export\_2025Q4.csv

[Open the file](inputs/TF_Breaker_and_Alarm_Export_2025Q4.csv) · CSV table, 7 KB

| SEQ | TIMESTAMP\_PST | DEVICE | POINT | STATE |
|---|---|---|---|---|
| 48211 | 2025-10-02 14:06 | STA | DRAINAGE SUMP LEVEL | HIGH |
| 48212 | 2025-10-02 14:19 | STA | DRAINAGE SUMP LEVEL | NORMAL |
| 48213 | 2025-10-08 13:10 | STA | DIESEL GEN | RUNNING |
| 48214 | 2025-10-08 14:15 | STA | DIESEL GEN | STOPPED |
| 48215 | 2025-10-09 05:40 | STA | FOREBAY LEVEL | HIGH |
| 48216 | 2025-10-09 06:25 | STA | FOREBAY LEVEL | NORMAL |
| 48217 | 2025-10-10 08:06 | U1 | START COMMAND | ON |
| 48218 | 2025-10-10 08:12 | U1 | 52G BREAKER | CLOSED |
| 48219 | 2025-10-10 09:24 | U3 | STOP COMMAND | ON |
| 48220 | 2025-10-10 09:30 | U3 | 52G BREAKER | OPEN |
| 48221 | 2025-10-16 02:11 | STA | SCADA COMM LINK | FAIL |
| 48222 | 2025-10-16 02:13 | STA | SCADA COMM LINK | NORMAL |
| 48223 | 2025-10-19 20:50 | U3 | START COMMAND | ON |
| 48224 | 2025-10-19 20:58 | U3 | 52G BREAKER | CLOSED |
| 48225 | 2025-10-19 21:28 | U1 | STOP COMMAND | ON |
| 48226 | 2025-10-19 21:35 | U1 | 52G BREAKER | OPEN |
| 48227 | 2025-10-21 03:18 | STA | FOREBAY LEVEL | HIGH |
| 48228 | 2025-10-21 06:43 | U1 | START COMMAND | ON |
| 48229 | 2025-10-21 06:50 | U1 | 52G BREAKER | CLOSED |
| 48230 | 2025-10-21 07:20 | STA | FOREBAY LEVEL | NORMAL |
| 48231 | 2025-10-28 13:47 | U1 | 52G BREAKER | OPEN |
| 48232 | 2025-10-28 13:47 | U3 | 52G BREAKER | OPEN |
| 48233 | 2025-10-28 13:47 | LINE | 115KV UNDERVOLTAGE | ALARM |
| 48234 | 2025-10-28 13:48 | STA | DIESEL GEN | RUNNING |
| 48235 | 2025-10-28 17:55 | LINE | 115KV UNDERVOLTAGE | NORMAL |
| 48236 | 2025-10-28 18:07 | STA | DIESEL GEN | STOPPED |
| 48237 | 2025-10-28 18:13 | U1 | START COMMAND | ON |
| 48238 | 2025-10-28 18:22 | U1 | 52G BREAKER | CLOSED |
| 48239 | 2025-10-28 18:24 | U3 | START COMMAND | ON |
| 48240 | 2025-10-28 18:30 | U3 | START SEQUENCE | INCOMPLETE |
| 48241 | 2025-10-28 18:30 | U3 | FIELD VOLTAGE | LOW |
| 48242 | 2025-10-29 10:27 | U3 | START COMMAND | ON |
| 48243 | 2025-10-29 10:36 | U3 | 52G BREAKER | CLOSED |
| 48244 | 2025-10-30 21:20 | STA | SPILL GATE 2 | OPENING |
| 48245 | 2025-11-03 04:17 | U1 | TRASHRACK DIFF | HIGH |
| 48246 | 2025-11-03 07:52 | U1 | TRASHRACK DIFF | NORMAL |
| 48247 | 2025-11-04 09:56 | U1 | TRASHRACK DIFF | HIGH |
| 48248 | 2025-11-04 10:33 | U1 | TRASHRACK DIFF | NORMAL |
| 48249 | 2025-11-05 13:20 | STA | DIESEL GEN | RUNNING |
| 48250 | 2025-11-05 14:26 | STA | DIESEL GEN | STOPPED |
| 48251 | 2025-11-06 14:19 | U2 | START COMMAND | ON |
| 48252 | 2025-11-06 14:26 | U2 | 52G BREAKER | CLOSED |
| 48253 | 2025-11-06 17:48 | STA | SPILL GATE 2 | CLOSED |
| 48254 | 2025-11-07 07:59 | U1 | STOP COMMAND | ON |
| 48255 | 2025-11-07 08:05 | U1 | 52G BREAKER | OPEN |
| 48256 | 2025-11-07 08:20 | STA | SPILL GATE 2 | OPENING |
| 48257 | 2025-11-07 14:35 | U1 | START COMMAND | ON |
| 48258 | 2025-11-07 14:40 | U1 | 52G BREAKER | CLOSED |
| 48259 | 2025-11-09 22:40 | U2 | TRASHRACK DIFF | HIGH |
| 48260 | 2025-11-10 07:31 | U2 | TRASHRACK DIFF | NORMAL |
| 48261 | 2025-11-11 09:37 | STA | SPILL GATE 2 | CLOSED |
| 48262 | 2025-11-12 06:58 | U3 | STOP COMMAND | ON |
| 48263 | 2025-11-12 07:06 | U3 | 52G BREAKER | OPEN |
| 48264 | 2025-11-12 14:05 | STA | SPILL GATE 2 | OPENING |
| 48265 | 2025-11-15 11:31 | U3 | START COMMAND | ON |
| 48266 | 2025-11-15 11:40 | U3 | 52G BREAKER | CLOSED |
| 48267 | 2025-11-15 13:02 | STA | SPILL GATE 2 | CLOSED |
| 48268 | 2025-11-17 02:09 | U1 | TURB GUIDE BRG TEMP | HIGH |
| 48269 | 2025-11-17 02:14 | U1 | 52G BREAKER | OPEN |

… (82 more rows in the original file)

## TF\_Daily\_Unit\_Readings\_2025Q4.xlsx

[Open the file](inputs/TF_Daily_Unit_Readings_2025Q4.xlsx) · Excel workbook, 10 KB

**Sheet: Daily readings**

| Tamarack Falls: daily unit readings, Q4 2025 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Hour meters read at 2400 PST by SCADA (hours, cumulative). Net generation for the day at the unit meter, MWh. Hour meter runs when the 52G breaker is closed. |   |   |   |   |   |   |   |   |
| Date | U1 hour meter | U1 net MWh | U2 hour meter | U2 net MWh | U3 hour meter | U3 net MWh | Inflow, daily mean cfs | Note |
| 2025-09-30 | 61284.3 |   | 59902.8 |   | 32650.8 |   |   | Opening meter readings, 2400 on 9/30 |
| 2025-10-01 | 61284.3 | 0 | 59902.8 | 0 | 32674.8 | 69.5 | 338 |   |
| 2025-10-02 | 61284.3 | 0 | 59902.8 | 0 | 32698.8 | 67.2 | 332 |   |
| 2025-10-03 | 61284.3 | 0 | 59902.8 | 0 | 32722.8 | 66.5 | 329 |   |
| 2025-10-04 | 61284.3 | 0 | 59902.8 | 0 | 32746.8 | 67.8 | 335 |   |
| 2025-10-05 | 61284.3 | 0 | 59902.8 | 0 | 32770.8 | 71.3 | 346 |   |
| 2025-10-06 | 61284.3 | 0 | 59902.8 | 0 | 32794.8 | 70.2 | 341 |   |
| 2025-10-07 | 61284.3 | 0 | 59902.8 | 0 | 32818.8 | 74.1 | 352 |   |
| 2025-10-08 | 61284.3 | 0 | 59902.8 | 0 | 32842.8 | 76.4 | 360 |   |
| 2025-10-09 | 61284.3 | 0 | 59902.8 | 0 | 32866.8 | 85.3 | 388 |   |
| 2025-10-10 | 61300.1 | 92.1 | 59902.8 | 0 | 32876.3 | 36.1 | 575 |   |
| 2025-10-11 | 61324.1 | 166.4 | 59902.8 | 0 | 32876.3 | 0 | 640 |   |
| 2025-10-12 | 61348.1 | 155.8 | 59902.8 | 0 | 32876.3 | 0 | 612 |   |
| 2025-10-13 | 61372.1 | 148.6 | 59902.8 | 0 | 32876.3 | 0 | 588 |   |
| 2025-10-14 | 61396.1 | 138.9 | 59902.8 | 0 | 32876.3 | 0 | 560 |   |
| 2025-10-15 | 61420.1 | 134.1 | 59902.8 | 0 | 32876.3 | 0 | 541 |   |
| 2025-10-16 | 61444.1 | 128.5 | 59902.8 | 0 | 32876.3 | 0 | 522 |   |
| 2025-10-17 | 61468.1 | 119.3 | 59902.8 | 0 | 32876.3 | 0 | 498 |   |
| 2025-10-18 | 61492.1 | 109.8 | 59902.8 | 0 | 32876.3 | 0 | 463 |   |
| 2025-10-19 | 61513.7 | 85 | 59902.8 | 0 | 32879.3 | 10.3 | 418 |   |
| 2025-10-20 | 61513.7 | 0 | 59902.8 | 0 | 32903.3 | 87.1 | 396 |   |
| 2025-10-21 | 61530.9 | 96.9 | 59902.8 | 0 | 32927.3 | 70.9 | 735 |   |
| 2025-10-22 | 61554.9 | 160.1 | 59902.8 | 0 | 32951.3 | 69.4 | 842 |   |
| 2025-10-23 | 61578.9 | 173.8 | 59902.8 | 0 | 32975.3 | 76.4 | 905 |   |
| 2025-10-24 | 61602.9 | 166.7 | 59902.8 | 0 | 32999.3 | 73.5 | 880 |   |
| 2025-10-25 | 61626.9 | 160.4 | 59902.8 | 0 | 33023.3 | 70.6 | 846 |   |
| 2025-10-26 | 61650.9 | 174.6 | 59902.8 | 0 | 33047.3 | 75.7 | 910 |   |
| 2025-10-27 | 61674.9 | 189.4 | 59902.8 | 0 | 33071.3 | 83.4 | 985 |   |
| 2025-10-28 | 61694.3 | 168.2 | 59902.8 | 0 | 33085.1 | 50.9 | 1040 |   |
| 2025-10-29 | 61718.3 | 218.5 | 59902.8 | 0 | 33098.5 | 52.3 | 1085 |   |
| 2025-10-30 | 61742.3 | 220.9 | 59902.8 | 0 | 33122.5 | 97.2 | 1120 |   |
| 2025-10-31 | 61766.3 | 225 | 59902.8 | 0 | 33146.5 | 98.8 | 1165 |   |
| 2025-11-01 | 61790.3 | 224.1 | 59902.8 | 0 | 33170.5 | 99.1 | 1240 |   |
| 2025-11-02 | 61814.3 | 225.5 | 59902.8 | 0 | 33194.5 | 98.5 | 1310 |   |
| 2025-11-03 | 61838.3 | 225.3 | 59902.8 | 0 | 33218.5 | 98.7 | 1385 |   |
| 2025-11-04 | 61862.3 | 183.4 | 59902.8 | 0 | 33242.5 | 97.8 | 1460 |   |
| 2025-11-05 | 61886.3 | 153.6 | 59902.8 | 0 | 33266.5 | 97.6 | 1520 |   |
| 2025-11-06 | 61910.3 | 153.4 | 59912.4 | 77 | 33290.5 | 92.5 | 1610 |   |
| 2025-11-07 | 61927.7 | 139.5 | 59936.4 | 223 | 33314.5 | 98 | 1850 |   |
| 2025-11-08 | 61951.7 | 223 | 59960.4 | 225.5 | 33338.5 | 97.7 | 2140 |   |
| 2025-11-09 | 61975.7 | 224.4 | 59984.4 | 224.9 | 33362.5 | 99 | 2060 |   |
| 2025-11-10 | 61999.7 | 223.9 | 60008.4 | 224.7 | 33386.5 | 97.6 | 1930 |   |
| 2025-11-11 | 62023.7 | 221.6 | 60032.4 | 219.7 | 33410.5 | 96.4 | 1810 |   |
| 2025-11-12 | 62047.7 | 219.4 | 60056.4 | 219.7 | 33417.6 | 26.9 | 1720 |   |
| 2025-11-13 | 62071.7 | 225 | 60080.4 | 223.4 | 0 | 0 | 1650 | U3 hour meter replaced at 10:50. Old meter final reading 33,417.6. New meter started at 0.0. |
| 2025-11-14 | 62095.7 | 223.1 | 60104.4 | 224.5 | 0 | 0 | 1590 |   |
| 2025-11-15 | 62119.7 | 205.6 | 60128.4 | 204.8 | 12.3 | 42.3 | 1560 |   |
| 2025-11-16 | 62143.7 | 194.5 | 60152.4 | 195.4 | 36.3 | 85 | 1620 |   |
| 2025-11-17 | 62145.9 | 19.3 | 60176.4 | 221.3 | 60.3 | 97.9 | 1700 |   |
| 2025-11-18 | 62145.9 | 0 | 60200.4 | 226.3 | 84.3 | 98.3 | 1660 |   |
| 2025-11-19 | 62154.1 | 65.2 | 60224.4 | 211.7 | 108.3 | 93.3 | 1580 |   |
| 2025-11-20 | 62178.1 | 177.2 | 60248.4 | 179.8 | 132.3 | 77.6 | 1490 |   |
| 2025-11-21 | 62202.1 | 170.7 | 60272.4 | 169.5 | 156.3 | 74 | 1420 |   |
| 2025-11-22 | 62226.1 | 183.8 | 60286.8 | 95.4 | 180.3 | 80.4 | 1340 |   |
| 2025-11-23 | 62250.1 | 144.8 | 60310.8 | 143.8 | 204.3 | 63.4 | 1230 |   |
| 2025-11-24 | 62274.1 | 133.3 | 60334.8 | 135 | 220.5 | 37.1 | 1080 |   |
| 2025-11-25 | 62298.1 | 146.4 | 60358.8 | 147 | 220.5 | 0 | 1045 |   |

… (36 more rows in the original file)

## TF\_Operators\_Log\_2025Q4.pdf

[Open the file](inputs/TF_Operators_Log_2025Q4.pdf) · PDF, 20 KB

```
--- page 1 of 8 ---
Tamarack Falls operators log, Q4 2025
Page 1
Tamarack Falls Hydroelectric Project
Operators log, 1 October to 31 December 2025. All times PST. Exported 5 January 2026 by A. Robinson.
NH Nathan Harris, operator. PC Pedro Carr, operator. AR Adam Robinson, plant supervisor. LL Liam Lindqvist, mechanic.
MB Mei Bradley, electrician and relay technician. OD Spokane operations desk, remote watch after hours.
Wed 10/1/2025
Clear 41/68F. Inflow 338 cfs. Forebay 1,641.9 ft. Load at 0800: U1 0.0, U2 0.0, U3 2.9 MW
0705
NH
On site. U3 only on line, U1 and U2 in reserve for low inflow, both available. Bypass 120 cfs verified at
gauge.
1120
NH
Monthly fire ext. and eyewash checks done.
Thu 10/2/2025
Clear 39/70F. Inflow 332 cfs. Forebay 1,642.0 ft. Load at 0800: U1 0.0, U2 0.0, U3 2.8 MW
0700
NH
Rounds normal. U1 and U2 ready to start, no tags.
1415
LL
Drainage sump pump 2 noisy on start, bearing. WO-25-1195. Pump 1 in lead.
Fri 10/3/2025
Clear 40/71F. Inflow 329 cfs. Forebay 1,642.0 ft. Load at 0800: U1 0.0, U2 0.0, U3 2.8 MW
0710
NH
Rounds normal. Staging area cleared in gallery for U2 annual. Crane daily check OK.
Sat 10/4/2025
Pt cloudy 43/69F. Inflow 335 cfs. Forebay 1,642.1 ft. Load at 0800: U1 0.0, U2 0.0, U3 2.9 MW
0800
PC
Weekend rounds. No change.
Sun 10/5/2025
Pt cloudy 44/66F. Inflow 346 cfs. Forebay 1,642.1 ft. Load at 0800: U1 0.0, U2 0.0, U3 3.0 MW
0800
PC
Rounds normal. Forebay steady on U3 level control.
Mon 10/6/2025
Cloudy 45/61F. Inflow 341 cfs. Forebay 1,641.8 ft. Load at 0800: U1 0.0, U2 0.0, U3 2.9 MW
0650
AR
Crew tailboard for U2 annual outage.
0720
AR
U2 released from reserve. Clearance C-25-141 issued to L. Lindqvist. U2 annual outage started.
WO-25-1188.
1530
LL
U2 penstock drained, scroll case door off.
Tue 10/7/2025
Cloudy 44/60F. Inflow 352 cfs. Forebay 1,641.8 ft. Load at 0800: U1 0.0, U2 0.0, U3 3.1 MW
0730
AR
U1 cleared while we have no water for it. C-25-142 to L. Lindqvist, governor oil filter change and pilot
valve strainer. Gates blocked, U1 not available to start. WO-25-1201.
1445
AR
C-25-142 released. U1 governor stroked full travel twice, OK. U1 back in reserve.
Wed 10/8/2025
Showers 43/57F. Inflow 360 cfs. Forebay 1,642.2 ft. Load at 0800: U1 0.0, U2 0.0, U3 3.2 MW
0705
NH
Rounds normal. U2 runner and gates cleaned for inspection.
1300
MB
U2 generator covers off, stator and rotor cleaning started.
Thu 10/9/2025
Rain 42/52F. Inflow 388 cfs. Forebay 1,641.9 ft. Load at 0800: U1 0.0, U2 0.0, U3 3.6 MW
0715
NH
0.8 in. rain overnight. Inflow coming up, forecast says enough for a big unit tomorrow.
Fri 10/10/2025
Rain 42/51F. Inflow 575 cfs. Forebay 1,641.9 ft. Load at 0800: U1 0.0, U2 0.0, U3 4.1 MW
0812
NH
U1 on line, out of reserve.
0930
NH
U3 off, water all going to U1. U3 in reserve, available.
Sat 10/11/2025
Cloudy 41/54F. Inflow 640 cfs. Forebay 1,642.3 ft. Load at 0800: U1 6.9, U2 0.0, U3 0.0 MW
0800
PC
Rounds normal. Leaf mat starting on forebay boom.
Sun 10/12/2025
Cloudy 40/55F. Inflow 612 cfs. Forebay 1,642.0 ft. Load at 0800: U1 6.6, U2 0.0, U3 0.0 MW
0800
PC
Rounds normal.

--- page 2 of 8 ---
Tamarack Falls operators log, Q4 2025
Page 2
Mon 10/13/2025
Pt cloudy 37/56F. Inflow 588 cfs. Forebay 1,642.2 ft. Load at 0800: U1 6.3, U2 0.0, U3 0.0 MW
0705
NH
Rounds normal. U2 megger readings good, see WO-25-1188.
1030
NH
Trash rake hydraulic hose weeping, changed. WO-25-1205. Racks clean.
Tue 10/14/2025
Clear 34/57F. Inflow 560 cfs. Forebay 1,642.0 ft. Load at 0800: U1 5.9, U2 0.0, U3 0.0 MW
0700
NH
Rounds normal. U2 relay trip checks with M. Bradley, all pass.
Wed 10/15/2025
Clear 33/58F. Inflow 541 cfs. Forebay 1,642.1 ft. Load at 0800: U1 5.6, U2 0.0, U3 0.0 MW
0700
NH
Rounds normal. U1 guide bearing 128 F, normal for load.
1340
NH
Oil samples pulled, U1 running and U3 standing. WO-25-1208.
Thu 10/16/2025
Clear 33/59F. Inflow 522 cfs. Forebay 1,641.8 ft. Load at 0800: U1 5.4, U2 0.0, U3 0.0 MW
0705
NH
Rounds normal. U2 penstock interior walked, coating photos taken.
Fri 10/17/2025
Clear 35/60F. Inflow 498 cfs. Forebay 1,642.1 ft. Load at 0800: U1 5.0, U2 0.0, U3 0.0 MW
0700
NH
Rounds normal. Inflow dropping a little each day. U1 at reduced load for water, no unit limit.
Sat 10/18/2025
Pt cloudy 37/58F. Inflow 463 cfs. Forebay 1,642.2 ft. Load at 0800: U1 4.6, U2 0.0, U3 0.0 MW
0800
PC
Rounds normal.
Sun 10/19/2025
Pt cloudy 38/57F. Inflow 418 cfs. Forebay 1,642.0 ft. Load at 0800: U1 4.0, U2 0.0, U3 0.0 MW
0800
PC
Inflow 418 and falling. U1 near its minimum.
2058
OD
U3 started remotely and on line.
2135
OD
U1 off, not enough water to hold it above rough zone. U1 in reserve.
Mon 10/20/2025
Cloudy 40/54F. Inflow 396 cfs. Forebay 1,642.2 ft. Load at 0800: U1 0.0, U2 0.0, U3 3.7 MW
0705
NH
U3 carrying the river. U1 available.
0940
NH
Annual battery discharge test of 125 V bank B done on spare charger, no unit affected. WO-25-1214.
Tue 10/21/2025
Rain 42/50F. Inflow 735 cfs. Forebay 1,642.1 ft. Load at 0800: U1 5.7, U2 0.0, U3 2.5 MW
0650
NH
Inflow up hard overnight. U1 on line. U3 stays on.
Wed 10/22/2025
Rain 41/49F. Inflow 842 cfs. Forebay 1,641.8 ft. Load at 0800: U1 6.7, U2 0.0, U3 2.9 MW
0710
NH
Rounds normal.
1420
LL
U2: found upper stem bushings badly worn on 6 of 20 wicket gates, two stems scored. Not in the outage
scope. Shop in Spokane to turn new bushings. WO-25-1243 opened.
1500
AR
Told the office the bushing job will not fit inside the 10/31 finish.
Thu 10/23/2025
Showers 40/50F. Inflow 905 cfs. Forebay 1,642.2 ft. Load at 0800: U1 7.3, U2 0.0, U3 3.2 MW
0700
NH
Rounds normal. U2 stems 7 and 12 out to shop.
Fri 10/24/2025
Cloudy 38/51F. Inflow 880 cfs. Forebay 1,642.1 ft. Load at 0800: U1 7.1, U2 0.0, U3 3.1 MW
0705
NH
Rounds normal.
1115
NH
Forebay boom leaf mat pulled with the skiff.
Sat 10/25/2025
Cloudy 37/50F. Inflow 846 cfs. Forebay 1,641.9 ft. Load at 0800: U1 6.7, U2 0.0, U3 3.0 MW
0800
PC
Rounds normal.
Sun 10/26/2025
Rain 39/48F. Inflow 910 cfs. Forebay 1,641.8 ft. Load at 0800: U1 7.3, U2 0.0, U3 3.2 MW
0800
PC
Rounds normal. Racks raked, about 1 yd.

--- page 3 of 8 ---
Tamarack Falls operators log, Q4 2025
Page 3
Mon 10/27/2025
Rain 39/47F. Inflow 985 cfs. Forebay 1,642.2 ft. Load at 0800: U1 8.0, U2 0.0, U3 3.5 MW
0700
NH
Rounds normal. Rack differential 0.6 ft.
Tue 10/28/2025
Wind, rain 38/46F. Inflow 1,040 cfs. Forebay 1,642.0 ft. Load at 0800: U1 8.5, U2 0.0, U3 3.7 MW
1347
NH
115 kV line dead, utility fault. U1 and U3 tripped. Station service to diesel. U2 already down for annual.
1410
NH
Utility dispatch says tree in line near Deer Creek tap. No damage at plant, no lockouts.
1755
NH
Line re-energized, OK to parallel.
1822
NH
U1 on line.
1830
NH
U3 start attempt, no field, start sequence timed out. U3 not available. Called M. Bradley. WO-25-1253.
2110
MB
U3 exciter bridge fuse F2 open and one gate lead burnt at the lug. Same fuse as September. Parts in
Spokane, will finish in the morning.
Wed 10/29/2025
Showers 37/46F. Inflow 1,085 cfs. Forebay 1,642.1 ft. Load at 0800: U1 9.5, U2 0.0, U3 0.0 MW
0950
MB
U3 fuse and gate lead replaced, lug re-terminated, bridge tested. C-25-147 released.
1036
NH
U3 on line, voltage regulator steady.
Thu 10/30/2025
Cloudy 35/46F. Inflow 1,120 cfs. Forebay 1,642.2 ft. Load at 0800: U1 9.3, U2 0.0, U3 4.1 MW
0705
NH
Rounds normal.
1600
LL
U2 annual scope complete except gates. Bushings 4 of 6 in hand.
Fri 10/31/2025
Cloudy 34/45F. Inflow 1,165 cfs. Forebay 1,642.1 ft. Load at 0800: U1 9.5, U2 0.0, U3 4.1 MW
0700
NH
Rounds normal.
1700
AR
U2 past its scheduled finish. All original work is signed off, unit held only for gate bushings. WO-25-1243.
Sat 11/1/2025
Rain 37/44F. Inflow 1,240 cfs. Forebay 1,642.3 ft. Load at 0800: U1 9.5, U2 0.0, U3 4.1 MW
0800
PC
Rounds normal. LL in for the weekend on U2 gates.
Sun 11/2/2025
Rain 38/45F. Inflow 1,310 cfs. Forebay 1,642.0 ft. Load at 0800: U1 9.5, U2 0.0, U3 4.1 MW
0800
PC
Rounds normal. Wall clocks set back 1 hr. Log and SCADA stay on PST as always.
Mon 11/3/2025
Rain 38/44F. Inflow 1,385 cfs. Forebay 1,642.2 ft. Load at 0800: U1 9.5, U2 0.0, U3 4.1 MW
0705
NH
Rounds normal. Leaves heavy, raking twice a shift. Rack diff. U1 1.3 ft.
Tue 11/4/2025
Rain 38/45F. Inflow 1,460 cfs. Forebay 1,642.0 ft. Load at 0800: U1 9.5, U2 0.0, U3 4.1 MW
1020
NH
U1 rack diff 2.4 ft and rake not reaching the lower bars. Limited U1 to 6.5 MW, diff settled at 1.6 ft.
WO-25-1261.
1310
AR
Looked at U1 rack. At 6.5 MW it can sit until mid-month if it has to. Will take it off Friday when the barge is
here.
Wed 11/5/2025
Rain 37/43F. Inflow 1,520 cfs. Forebay 1,642.3 ft. Load at 0800: U1 6.5, U2 0.0, U3 4.1 MW
0700
NH
U1 held at 6.5 MW. Diff 1.6 ft. U2 gates going back together.
Thu 11/6/2025
Rain 37/43F. Inflow 1,610 cfs. Forebay 1,642.2 ft. Load at 0800: U1 6.5, U2 0.0, U3 4.1 MW
0715
NH
U1 held at 6.5 MW. U2 watering up.
1330
LL
U2 gate timing and squeeze checked. C-25-141 released.
1426
NH
U2 on line after annual and bushing work. Loaded to 8 MW, all temps good.

--- page 4 of 8 ---
Tamarack Falls operators log, Q4 2025
Page 4
Fri 11/7/2025
Rain 38/42F. Inflow 1,850 cfs. Forebay 1,641.8 ft. Load at 0800: U1 6.5, U2 9.5, U3 4.1 MW
0805
NH
U1 off for rack cleaning. C-25-149.
1405
LL
U1 rack clear, about 11 yd of leaves and a 20 ft log out. C-25-149 released.
1440
NH
U1 on line, full gate, diff 0.3 ft. 6.5 MW limit lifted.
Sat 11/8/2025
Rain 39/44F. Inflow 2,140 cfs. Forebay 1,641.8 ft. Load at 0800: U1 9.5, U2 9.5, U3 4.1 MW
0800
PC
Rounds normal. Spilling over gate 2.
Sun 11/9/2025
Showers 37/43F. Inflow 2,060 cfs. Forebay 1,641.9 ft. Load at 0800: U1 9.5, U2 9.5, U3 4.1 MW
0800
PC
Rounds normal.
Mon 11/10/2025
Cloudy 35/42F. Inflow 1,930 cfs. Forebay 1,642.3 ft. Load at 0800: U1 9.5, U2 9.5, U3 4.1 MW
0705
NH
Rounds normal.
1020
MB
Plant air compressor 1 unloader valve replaced. WO-25-1265.
Tue 11/11/2025
Cloudy 34/41F. Inflow 1,810 cfs. Forebay 1,642.0 ft. Load at 0800: U1 9.3, U2 9.3, U3 4.1 MW
0800
PC
Holiday rounds. Normal.
Wed 11/12/2025
Cloudy 33/41F. Inflow 1,720 cfs. Forebay 1,642.1 ft. Load at 0800: U1 9.5, U2 9.5, U3 0.0 MW
0706
NH
U3 off for annual inspection. C-25-151. WO-25-1270.
1400
LL
U3 drained. Runner has light frosting on 3 blades, no repair needed.
Thu 11/13/2025
Cloudy 32/40F. Inflow 1,650 cfs. Forebay 1,641.9 ft. Load at 0800: U1 9.5, U2 9.5, U3 0.0 MW
0705
NH
Rounds normal.
1050
MB
U3 hour meter sticking, replaced while unit is down. Old meter 33,417.6. New one starts at 0.0.
WO-25-1271.
Fri 11/14/2025
Fog 31/38F. Inflow 1,590 cfs. Forebay 1,642.0 ft. Load at 0800: U1 9.5, U2 9.5, U3 0.0 MW
0705
NH
Rounds normal.
1545
AR
U3 annual running over. Coating touch-up in draft tube is in the scope but needs overnight to cure. Finish
tomorrow.
Sat 11/15/2025
Fog 31/38F. Inflow 1,560 cfs. Forebay 1,642.0 ft. Load at 0800: U1 9.5, U2 9.5, U3 0.0 MW
1050
LL
U3 C-25-151 released, unit watered.
1140
PC
U3 on line, annual complete.
Sun 11/16/2025
Cloudy 32/39F. Inflow 1,620 cfs. Forebay 1,641.9 ft. Load at 0800: U1 8.2, U2 8.2, U3 3.6 MW
0800
PC
Rounds normal.
Mon 11/17/2025
Snow 28/34F. Inflow 1,700 cfs. Forebay 1,642.1 ft. Load at 0800: U1 0.0, U2 9.5, U3 4.1 MW
0224
PC
Correction, time of trip was 0214 not 0224. U1 tripped, lockout, turbine guide bearing temp high. Called in.
Bearing 181 F on arrival and coming down.
0510
PC
C-25-153 issued on U1. WO-25-1278.
1100
LL
U1 guide bearing cooling water strainer packed with silt and needles, next to no flow. Flow switch stuck so
no alarm before the trip. Opening bearing to look at pads.
Tue 11/18/2025
Snow 26/33F. Inflow 1,660 cfs. Forebay 1,642.1 ft. Load at 0800: U1 0.0, U2 9.5, U3 4.1 MW
0710
NH
Rounds normal, U2 and U3 on.
1520
LL
U1 guide bearing pads: two wiped lightly. Scraped and blued in. New flow switch fitted, oil changed.

--- page 5 of 8 ---
Tamarack Falls operators log, Q4 2025
Page 5
Wed 11/19/2025
Cloudy 27/34F. Inflow 1,580 cfs. Forebay 1,642.2 ft. Load at 0800: U1 0.0, U2 9.5, U3 4.1 MW
1030
LL
C-25-153 released.
1120
NH
U1 on line for bearing heat run.
1205
NH
U1 bearing 158 F and still climbing. Taken off.
1600
LL
Air bound in cooling coil, vented. Pad clearance opened 0.002 in. C-25-154 released.
1635
NH
U1 on line. Bearing levelled at 131 F after 2 hrs.
Thu 11/20/2025
Cloudy 28/35F. Inflow 1,490 cfs. Forebay 1,642.1 ft. Load at 0800: U1 7.5, U2 7.5, U3 3.3 MW
0705
NH
U1 bearing holding at 130 F. Rounds normal.
Fri 11/21/2025
Pt cloudy 25/34F. Inflow 1,420 cfs. Forebay 1,642.3 ft. Load at 0800: U1 7.1, U2 7.1, U3 3.1 MW
0705
NH
Rounds normal. All strainers on cooling water added to weekly round.
Sat 11/22/2025
Pt cloudy 24/33F. Inflow 1,340 cfs. Forebay 1,642.2 ft. Load at 0800: U1 9.5, U2 0.0, U3 4.1 MW
0331
OD
U2 tripped, governor oil pressure low, lockout. P. Carr called.
0645
PC
U2 C-25-155 issued. Lead pump coupling sheared, standby pump did not pick up, pressure switch out of
adjustment. WO-25-1283.
1230
LL
New coupling on lead pump, standby switch reset to 265 psi and proved. C-25-155 released.
1308
PC
U2 on line.
Sun 11/23/2025
Clear 21/32F. Inflow 1,230 cfs. Forebay 1,642.3 ft. Load at 0800: U1 6.1, U2 6.1, U3 2.7 MW
0800
PC
Rounds normal.
Mon 11/24/2025
Clear 18/30F. Inflow 1,080 cfs. Forebay 1,642.1 ft. Load at 0800: U1 5.3, U2 5.3, U3 2.3 MW
0705
NH
Rounds normal. Inflow falling with the cold.
1610
NH
U3 off, water better used in the big units. U3 in reserve.
Tue 11/25/2025
Snow 24/33F. Inflow 1,045 cfs. Forebay 1,641.8 ft. Load at 0800: U1 6.2, U2 6.2, U3 0.0 MW
0705
NH
Rounds normal. U3 available.
Wed 11/26/2025
Rain on snow 33/39F. Inflow 1,380 cfs. Forebay 1,642.2 ft. Load at 0800: U1 8.4, U2 8.4, U3 0.0 MW
0715
NH
Inflow up, U3 called on. Start sequence failed at brake release. U3 not available. WO-25-1287.
0940
MB
U3 brake-released limit switch iced and bent. Replaced switch, set bracket.
1102
NH
U3 on line. Heat tape added to brake cabinet.
Thu 11/27/2025
Cloudy 32/38F. Inflow 1,560 cfs. Forebay 1,642.3 ft. Load at 0800: U1 7.9, U2 7.9, U3 3.5 MW
0800
PC
Holiday rounds. Normal.
Fri 11/28/2025
Cloudy 31/37F. Inflow 1,610 cfs. Forebay 1,642.2 ft. Load at 0800: U1 8.2, U2 8.2, U3 3.6 MW
0800
PC
Rounds normal.
Sat 11/29/2025
Cloudy 30/36F. Inflow 1,540 cfs. Forebay 1,642.1 ft. Load at 0800: U1 7.8, U2 7.8, U3 3.4 MW
0800
PC
Rounds normal.
Sun 11/30/2025
Pt cloudy 27/35F. Inflow 1,490 cfs. Forebay 1,642.1 ft. Load at 0800: U1 7.5, U2 7.5, U3 3.3 MW
0800
PC
Rounds normal. Month-end readings match SCADA.
Mon 12/1/2025
Cloudy 29/36F. Inflow 1,470 cfs. Forebay 1,641.9 ft. Load at 0800: U1 7.4, U2 7.4, U3 3.2 MW
0715
NH
U1 shaft packing leaking more than normal, about 4 gpm. Gland taken up a quarter turn. WO-25-1294.
1300
AR
U1 packing can run for a couple of weeks if we watch the headcover pump. Planned for next Tuesday.

--- page 6 of 8 ---
Tamarack Falls operators log, Q4 2025
Page 6
Tue 12/2/2025
Cloudy 30/36F. Inflow 1,455 cfs. Forebay 1,642.2 ft. Load at 0800: U1 7.3, U2 7.3, U3 3.2 MW
0705
NH
Rounds normal. U1 packing leak 4 gpm, pump keeping up.
Wed 12/3/2025
Showers 33/39F. Inflow 1,430 cfs. Forebay 1,642.1 ft. Load at 0800: U1 7.2, U2 7.2, U3 3.1 MW
0705
NH
Rounds normal.
1330
MB
Emergency diesel monthly run, 1 hr loaded. WO-25-1291.
Thu 12/4/2025
Rain 35/41F. Inflow 1,490 cfs. Forebay 1,641.9 ft. Load at 0800: U1 7.5, U2 7.5, U3 3.3 MW
0705
NH
Rounds normal. U1 packing unchanged.
Fri 12/5/2025
Rain 36/42F. Inflow 1,560 cfs. Forebay 1,641.8 ft. Load at 0800: U1 7.9, U2 7.9, U3 3.5 MW
1100
NH
U2 air cooler 3 leaking at the header, valved out. Stator temp rises on 5 coolers so U2 limited to 8.0 MW.
WO-25-1298.
1430
AR
Holding U2 at 8.0 is fine for weeks. Spare cooler due Thursday, will change it Friday the 12th.
Sat 12/6/2025
Rain 36/42F. Inflow 1,720 cfs. Forebay 1,642.2 ft. Load at 0800: U1 8.8, U2 8.0, U3 3.8 MW
0800
PC
Rounds normal. U2 held at 8.0 MW.
Sun 12/7/2025
Rain 37/43F. Inflow 1,880 cfs. Forebay 1,642.3 ft. Load at 0800: U1 9.5, U2 8.0, U3 4.1 MW
0800
PC
Rounds normal. U2 held at 8.0 MW.
Mon 12/8/2025
Rain 37/43F. Inflow 2,010 cfs. Forebay 1,641.8 ft. Load at 0800: U1 9.5, U2 8.0, U3 4.1 MW
0705
NH
U2 held at 8.0 MW, stator 92 C.
1406
NH
U2 tripped on high vibration. Nothing felt or heard at the unit.
1533
NH
U2 on line, back at 8.0 MW. M. Bradley found a loose connector on the upper guide vibration probe.
Re-made and tied. WO-25-1301.
Tue 12/9/2025
Rain 36/41F. Inflow 1,960 cfs. Forebay 1,642.2 ft. Load at 0800: U1 0.0, U2 8.0, U3 4.1 MW
0740
NH
U1 off for packing. C-25-158.
Wed 12/10/2025
Showers 35/40F. Inflow 1,840 cfs. Forebay 1,642.0 ft. Load at 0800: U1 0.0, U2 8.0, U3 4.1 MW
1440
LL
U1 repacked 5 rings, sleeve polished. C-25-158 released.
1525
NH
U1 on line. Leakoff about 0.5 gpm.
Thu 12/11/2025
Cloudy 33/39F. Inflow 1,750 cfs. Forebay 1,641.8 ft. Load at 0800: U1 8.9, U2 8.0, U3 3.9 MW
0705
NH
Rounds normal. U2 held at 8.0 MW. Spare cooler arrived.
Fri 12/12/2025
Cloudy 32/38F. Inflow 1,690 cfs. Forebay 1,641.9 ft. Load at 0800: U1 8.6, U2 8.0, U3 3.8 MW
0945
NH
U2 off to change air cooler 3. C-25-159.
1545
LL
U2 cooler changed and leak tested at 90 psi. C-25-159 released.
1620
NH
U2 on line. 8.0 MW limit lifted.
Sat 12/13/2025
Cloudy 31/37F. Inflow 1,640 cfs. Forebay 1,642.2 ft. Load at 0800: U1 8.3, U2 8.3, U3 3.6 MW
0800
PC
Rounds normal.
Sun 12/14/2025
Cloudy 32/38F. Inflow 1,700 cfs. Forebay 1,642.2 ft. Load at 0800: U1 8.7, U2 8.7, U3 3.8 MW
0800
PC
Rounds normal.
Mon 12/15/2025
Rain 36/43F. Inflow 1,890 cfs. Forebay 1,641.8 ft. Load at 0800: U1 9.5, U2 9.5, U3 4.1 MW
0705
NH
Rounds normal. High wind watch for Wednesday.

--- page 7 of 8 ---
Tamarack Falls operators log, Q4 2025
Page 7
Tue 12/16/2025
Rain 39/46F. Inflow 2,230 cfs. Forebay 1,642.1 ft. Load at 0800: U1 9.5, U2 9.5, U3 4.1 MW
0705
NH
Rounds normal. Diesel fuel topped off ahead of the storm. Loose gear on deck tied down.
Wed 12/17/2025
Wind, rain 41/49F. Inflow 2,680 cfs. Forebay 1,641.8 ft. Load at 0800: U1 9.5, U2 9.5, U3 4.1 MW
1515
NH
Gusts to 60. Boom holding, racks raked 3 times.
1942
OD
115 kV line dead. All three units tripped. P. Carr and N. Harris called in.
2105
PC
Station on diesel. No plant damage. Utility patrolling line, several trees down.
Thu 12/18/2025
Wind, showers 34/40F. Inflow 2,310 cfs. Forebay 1,642.1 ft. Load at 0800: U1 9.5, U2 9.5, U3 4.1 MW
0410
PC
Line re-energized, OK to parallel.
0455
PC
U1 on line.
0512
PC
U2 on line.
0540
PC
U3 on line.
1000
NH
Walkdown after storm, one gallery light out, otherwise OK. Debris raked.
Fri 12/19/2025
Snow 27/33F. Inflow 1,640 cfs. Forebay 1,641.9 ft. Load at 0800: U1 8.3, U2 8.3, U3 3.6 MW
0705
NH
Rounds normal.
Sat 12/20/2025
Clear 9/22F. Inflow 1,060 cfs. Forebay 1,642.2 ft. Load at 0800: U1 5.1, U2 5.1, U3 2.3 MW
0800
PC
Very cold. Inflow dropping, frazil at the intake lip. Bubblers on.
1805
OD
U2 off, not enough water for three. U2 in reserve.
Sun 12/21/2025
Clear 4/17F. Inflow 845 cfs. Forebay 1,642.3 ft. Load at 0800: U1 6.7, U2 0.0, U3 2.9 MW
0800
PC
Rounds normal. U2 available, governor oil heater on.
Mon 12/22/2025
Clear 6/20F. Inflow 828 cfs. Forebay 1,642.0 ft. Load at 0800: U1 6.6, U2 0.0, U3 2.9 MW
0705
NH
Rounds normal. Racks clear of ice.
Tue 12/23/2025
Snow 22/32F. Inflow 1,290 cfs. Forebay 1,642.3 ft. Load at 0800: U1 6.4, U2 6.4, U3 2.8 MW
0728
NH
Inflow recovering. U2 on line.
Wed 12/24/2025
Cloudy 29/35F. Inflow 1,450 cfs. Forebay 1,641.9 ft. Load at 0800: U1 7.3, U2 7.3, U3 3.2 MW
0705
NH
Rounds normal.
Thu 12/25/2025
Cloudy 30/35F. Inflow 1,520 cfs. Forebay 1,641.8 ft. Load at 0800: U1 7.7, U2 7.7, U3 3.4 MW
0800
PC
Holiday rounds. Normal.
Fri 12/26/2025
Snow 29/34F. Inflow 1,580 cfs. Forebay 1,642.1 ft. Load at 0800: U1 8.0, U2 8.0, U3 3.5 MW
0705
NH
Rounds normal.
1100
NH
Snow cleared from switchyard gate and deck.
Sat 12/27/2025
Cloudy 28/34F. Inflow 1,610 cfs. Forebay 1,641.8 ft. Load at 0800: U1 8.2, U2 8.2, U3 3.6 MW
0800
PC
Rounds normal.
Sun 12/28/2025
Cloudy 27/33F. Inflow 1,590 cfs. Forebay 1,641.9 ft. Load at 0800: U1 8.1, U2 8.1, U3 3.5 MW
0800
PC
Rounds normal.
Mon 12/29/2025
Fog 25/31F. Inflow 1,540 cfs. Forebay 1,642.0 ft. Load at 0800: U1 7.8, U2 7.8, U3 3.4 MW
0705
NH
Rounds normal.
1345
MB
Annual thermography on switchyard and breakers, units loaded, no hot spots. WO-25-1311.

--- page 8 of 8 ---
Tamarack Falls operators log, Q4 2025
Page 8
Tue 12/30/2025
Fog 24/30F. Inflow 1,500 cfs. Forebay 1,642.1 ft. Load at 0800: U1 7.6, U2 7.6, U3 3.3 MW
0705
NH
Rounds normal.
2218
OD
U3 tripped, generator ground fault, 86 lockout. P. Carr called.
2350
PC
U3 no smoke or smell. Breaker racked out. Stays locked out until meggered. WO-25-1318.
Wed 12/31/2025
Cloudy 25/32F. Inflow 1,470 cfs. Forebay 1,641.8 ft. Load at 0800: U1 9.0, U2 9.0, U3 0.0 MW
0715
MB
C-25-163 issued. U3 stator B phase megger 0.4 megohm, A and C good. Looks like a coil in the lower
slots.
1430
AR
U3 down into January. Rewind shop to come look at it the week of 1/5.
1500
NH
Year-end readings taken. U1 and U2 on line.
```

## TF\_Outage\_and\_Availability\_Record\_2025Q3.xlsx

[Open the file](inputs/TF_Outage_and_Availability_Record_2025Q3.xlsx) · Excel workbook, 19 KB

**Sheet: Event Log**

| Tamarack Falls Hydroelectric Project: outage and availability record, Q3 2025 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Event log. Latah Hydro Services for Huckleberry Range Power LLC. All times PST. Prepared by S. Fernandez, 14 Oct 2025, to ORS-03 rev 4. |   |   |   |   |   |   |   |   |   |   |   |   |
| Event no. | Unit | Type | Start (PST) | End (PST) | Hours in quarter | Available MW (D only) | Equivalent derated hours | Cause code | External (Y/N) | What happened and what was done | Work order | Remarks |
| U1-25-007 | U1 | FO | 2025-07-08 16:21 | 2025-07-08 21:47 | 5.43 |   |   | X10 | Y | Utility 115 kV line tripped in a lightning storm. All units separated. Returned when the utility cleared the line. | – | Log 7/8 |
| U1-25-008 | U1 | PO | 2025-08-04 07:05 | 2025-08-15 14:32 | 271.45 |   |   | P10 | N | Annual inspection. Gates greased, generator cleaned, relays tested. No repairs outside scope. | WO-25-1102 | Scheduled finish 8/15 17:00. Finished early. |
| U1-25-009 | U1 | RS | 2025-08-15 14:32 | 2025-08-29 09:15 | 330.72 |   |   | W10 | N | Low inflow. Unit available. | – | Outage 008 ended at clearance release with no breaker closing. |
| U1-25-010 | U1 | RS | 2025-09-03 18:40 | 2025-09-11 07:25 | 180.75 |   |   | W10 | N | Low inflow. Unit available. | – |   |
| U1-25-011 | U1 | RS | 2025-09-19 17:20 | open | 270.67 |   |   | W10 | N | Low inflow. Unit available. | – | Open at quarter end. Carries to Q4. |
| U2-25-005 | U2 | FO | 2025-07-08 16:21 | 2025-07-08 22:10 | 5.82 |   |   | X10 | Y | Utility 115 kV line tripped in a lightning storm. All units separated. Returned when the utility cleared the line. | – | Log 7/8 |
| U2-25-006 | U2 | MO | 2025-07-22 07:40 | 2025-07-23 15:05 | 31.42 |   |   | T30 | N | Shaft packing leakage rising. Repacked with 5 rings and dressed the sleeve. | WO-25-1088 | First noted 7/10 and ran until a convenient date. |
| U2-25-007 | U2 | D | 2025-08-12 13:00 | 2025-08-15 09:00 | 68 | 8.2 | 9.92 | E40 | N | Generator air temperature high in hot weather. Output limited. Air cooler tubes flushed on line. | WO-25-1110 |   |
| U2-25-008 | U2 | FO | 2025-08-21 04:48 | 2025-08-21 12:36 | 7.8 |   |   | G10 | N | Tripped on low governor oil level. Failed O-ring on servo pipe flange replaced, oil made up. | WO-25-1117 |   |
| U2-25-009 | U2 | RS | 2025-09-26 09:10 | open | 110.83 |   |   | W10 | N | Low inflow. Unit available. | – | Open at quarter end. Carries to Q4. |
| U3-25-006 | U3 | FO | 2025-07-08 16:21 | 2025-07-08 21:30 | 5.15 |   |   | X10 | Y | Utility 115 kV line tripped in a lightning storm. All units separated. Returned when the utility cleared the line. | – | Log 7/8 |
| U3-25-007 | U3 | RS | 2025-07-28 18:00 | 2025-09-02 08:05 | 854.08 |   |   | W10 | N | Low inflow. River used in one large unit. Unit available. | – |   |
| U3-25-008 | U3 | FO | 2025-09-15 10:12 | 2025-09-16 14:50 | 28.63 |   |   | E30 | N | Tripped on loss of field. Exciter bridge fuse F2 open. Fuse replaced and bridge tested. | WO-25-1163 |   |

**Sheet: Unit Statistics**

| Unit statistics, Q3 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours and percentages as defined in ORS-03 section 5. Net MWh from the daily unit readings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Period | PH | SH | RSH | POH | MOH | FOH | FOH external | EDH | AF % | EAF % | FOR % | Adjusted AF % | Net MWh | NCF % |
| U1 | Jul 2025 | 744 | 738.57 | 0 | 0 | 0 | 5.43 | 5.43 | 0 | 99.2702 | 99.2702 | 0.7298 | 100 | 5398.9 | 75.5894 |
| U1 | Aug 2025 | 744 | 141.83 | 330.72 | 271.45 | 0 | 0 | 0 | 0 | 63.5148 | 63.5148 | 0 | 63.5148 | 655.3 | 9.1748 |
| U1 | Sep 2025 | 720 | 268.58 | 451.42 | 0 | 0 | 0 | 0 | 0 | 100 | 100 | 0 | 100 | 1087.7 | 15.7364 |
| U1 | Q3 2025 | 2208 | 1148.98 | 782.14 | 271.45 | 0 | 5.43 | 5.43 | 0 | 87.4601 | 87.4601 | 0.4704 | 87.7061 | 7141.9 | 33.6933 |
| U2 | Jul 2025 | 744 | 706.76 | 0 | 0 | 31.42 | 5.82 | 5.82 | 0 | 94.9946 | 94.9946 | 0.8168 | 95.7769 | 5145.2 | 72.0374 |
| U2 | Aug 2025 | 744 | 736.2 | 0 | 0 | 0 | 7.8 | 0 | 9.92 | 98.9516 | 97.6183 | 1.0484 | 98.9516 | 3732.5 | 52.2583 |
| U2 | Sep 2025 | 720 | 609.17 | 110.83 | 0 | 0 | 0 | 0 | 0 | 100 | 100 | 0 | 100 | 2625.5 | 37.9847 |
| U2 | Q3 2025 | 2208 | 2052.13 | 110.83 | 0 | 31.42 | 13.62 | 5.82 | 9.92 | 97.9601 | 97.5109 | 0.6593 | 98.2237 | 11503.2 | 54.2686 |
| U3 | Jul 2025 | 744 | 660.85 | 78 | 0 | 0 | 5.15 | 5.15 | 0 | 99.3078 | 99.3078 | 0.7733 | 100 | 2127.9 | 68.0972 |
| U3 | Aug 2025 | 744 | 0 | 744 | 0 | 0 | 0 | 0 | 0 | 100 | 100 | n/a | 100 | 0 | 0 |
| U3 | Sep 2025 | 720 | 659.29 | 32.08 | 0 | 0 | 28.63 | 0 | 0 | 96.0236 | 96.0236 | 4.1618 | 96.0236 | 1720.7 | 56.9015 |
| U3 | Q3 2025 | 2208 | 1320.14 | 854.08 | 0 | 0 | 33.78 | 5.15 | 0 | 98.4701 | 98.4701 | 2.495 | 98.7034 | 3848.6 | 41.5006 |
| Plant | Jul 2025 |   |   |   |   |   |   |   |   | 97.5228 | 97.5228 |   | 98.2674 | 12672 | 72.7874 |
| Plant | Aug 2025 |   |   |   |   |   |   |   |   | 84.6016 | 84.0546 |   | 84.6016 | 4387.8 | 25.2033 |
| Plant | Sep 2025 |   |   |   |   |   |   |   |   | 99.2863 | 99.2863 |   | 99.2863 | 5433.9 | 32.2525 |
| Plant | Q3 2025 |   |   |   |   |   |   |   |   | 93.744 | 93.5597 |   | 93.9949 | 22493.7 | 43.5357 |

**Sheet: Hour Meter Check**

| Service hours against unit hour meters, Q3 2025 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Meter readings at 2400 PST on the last day of each month. Differences over 0.5 h are explained. |   |   |   |   |   |   |   |
| Unit | Month | Meter at start | Meter at end | Meter hours | SH from event log | Difference | Note |
| U1 | Jul 2025 | 60135.3 | 60873.9 | 738.6 | 738.57 | 0.03 |   |
| U1 | Aug 2025 | 60873.9 | 61015.7 | 141.8 | 141.83 | -0.03 |   |
| U1 | Sep 2025 | 61015.7 | 61284.3 | 268.6 | 268.58 | 0.02 |   |
| U2 | Jul 2025 | 57850.6 | 58557.4 | 706.8 | 706.76 | 0.04 |   |
| U2 | Aug 2025 | 58557.4 | 59293.6 | 736.2 | 736.2 | 0 |   |
| U2 | Sep 2025 | 59293.6 | 59902.8 | 609.2 | 609.17 | 0.03 |   |
| U3 | Jul 2025 | 31330.7 | 31991.5 | 660.8 | 660.85 | -0.05 |   |
| U3 | Aug 2025 | 31991.5 | 31991.5 | 0 | 0 | 0 |   |
| U3 | Sep 2025 | 31991.5 | 32650.8 | 659.3 | 659.29 | 0.01 |   |

**Sheet: 2025 to Date**

| Unit hours, 2025 to date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quarter totals as issued. Percentages for the year are worked from the summed hours, not averaged. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Period | PH | SH | RSH | POH | MOH | FOH | FOH external | EDH | AF % | EAF % | FOR % | Adjusted AF % | Net MWh | NCF % |
| U1 | Q1 2025 | 2160 | 2088.4 | 0 | 0 | 31.25 | 40.35 | 12.1 | 6.42 | 96.6852 | 96.388 | 1.8955 | 97.2454 | 18210.4 | 87.8202 |
| U1 | Q2 2025 | 2184 | 2139.05 | 0 | 0 | 18.2 | 26.75 | 0 | 11.3 | 97.9418 | 97.4245 | 1.2351 | 97.9418 | 19540.2 | 93.1977 |
| U1 | Q3 2025 | 2208 | 1148.98 | 782.14 | 271.45 | 0 | 5.43 | 5.43 | 0 | 87.4601 | 87.4601 | 0.4704 | 87.7061 | 7141.9 | 33.6933 |
| U1 | Year to date | 6552 | 5376.43 | 782.14 | 271.45 | 49.45 | 72.53 | 17.53 | 17.72 | 93.9953 | 93.7248 | 1.3311 | 94.2628 | 44892.5 | 71.3721 |
| U2 | Q1 2025 | 2160 | 2101.15 | 0 | 0 | 22.6 | 36.25 | 12.48 | 0 | 97.2755 | 97.2755 | 1.696 | 97.8532 | 18544.7 | 89.4324 |
| U2 | Q2 2025 | 2184 | 2163.4 | 0 | 0 | 0 | 20.6 | 0 | 0 | 99.0568 | 99.0568 | 0.9432 | 99.0568 | 19802.6 | 94.4492 |
| U2 | Q3 2025 | 2208 | 2052.13 | 110.83 | 0 | 31.42 | 13.62 | 5.82 | 9.92 | 97.9601 | 97.5109 | 0.6593 | 98.2237 | 11503.2 | 54.2686 |
| U2 | Year to date | 6552 | 6316.68 | 110.83 | 0 | 54.02 | 70.47 | 18.3 | 9.92 | 98.1 | 97.9486 | 1.1033 | 98.3793 | 49850.5 | 79.2546 |
| U3 | Q1 2025 | 2160 | 1987.7 | 96.5 | 0 | 14.3 | 61.5 | 11.95 | 0 | 96.4907 | 96.4907 | 3.0012 | 97.044 | 7312.9 | 80.6096 |
| U3 | Q2 2025 | 2184 | 2102.85 | 48 | 0 | 9.4 | 23.75 | 0 | 0 | 98.4821 | 98.4821 | 1.1168 | 98.4821 | 8066.3 | 87.9372 |
| U3 | Q3 2025 | 2208 | 1320.14 | 854.08 | 0 | 0 | 33.78 | 5.15 | 0 | 98.4701 | 98.4701 | 2.495 | 98.7034 | 3848.6 | 41.5006 |
| U3 | Year to date | 6552 | 5410.69 | 998.58 | 0 | 23.7 | 119.03 | 17.1 | 0 | 97.8216 | 97.8216 | 2.1526 | 98.0826 | 19227.8 | 69.8725 |
| Plant | Year to date |   |   |   |   |   |   |   |   | 96.366 | 96.193 |   | 96.6372 | 113971 | 74.3368 |

## TF\_Work\_Orders\_2025Q4.xlsx

[Open the file](inputs/TF_Work_Orders_2025Q4.xlsx) · Excel workbook, 10 KB

**Sheet: WO export**

| WO no. | Equipment | Description | Type | Priority | Reported | Reported by | Assigned to | Clearance no. | Clearance issued (PST) | Clearance released (PST) | Status | Completed | Labor hours | Completion notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WO-25-1188 | U2 | Annual inspection and maintenance | PM | 3 | 2025-07-14 | G. Vasquez | L. Lindqvist | C-25-141 | 2025-10-06 07:20 | 2025-11-06 13:30 | COMP | 2025-11-06 | 412 | Per 2025 outage schedule. Runner, seal rings and gates inspected. Generator cleaned, stator megger 2,100 megohm. Relays tested, all pass. All scheduled work signed off 10/30. |
| WO-25-1195 | Drainage sump | Pump 2 noisy on start | CM | 3 | 2025-10-02 | L. Lindqvist | L. Lindqvist | none |   |   | COMP | 2025-10-17 | 6 | Lower motor bearing replaced. Pump 1 in lead during work. |
| WO-25-1201 | U1 | Governor oil filter and pilot valve strainer change | PM | 3 | 2025-09-22 | G. Vasquez | L. Lindqvist | C-25-142 | 2025-10-07 07:30 | 2025-10-07 14:45 | COMP | 2025-10-07 | 14 | Done while unit in reserve for low water. Gates blocked. Filter had light sludge, strainer clean. Stroke test OK. |
| WO-25-1203 | U2 | Generator surface air cooler flush | PM | 4 | 2025-08-29 | G. Vasquez | L. Lindqvist | C-25-141 | 2025-10-14 08:00 | 2025-10-16 15:00 | COMP | 2025-10-16 | 18 | Under the annual clearance. Cooler 3 header shows pitting, spare ordered. |
| WO-25-1205 | Trash rake | Hydraulic hose weeping | CM | 3 | 2025-10-13 | N. Harris | N. Harris | none |   |   | COMP | 2025-10-13 | 2 | Hose changed and tested. |
| WO-25-1208 | U1, U3 | Quarterly oil samples | PdM | 4 | 2025-10-01 | G. Vasquez | N. Harris | none |   |   | COMP | 2025-10-15 | 2 | Taken from sample ports. Lab results normal. |
| WO-25-1211 | Powerhouse crane | Annual crane inspection | PM | 3 | 2025-09-15 | G. Vasquez | Contractor | none |   |   | COMP | 2025-10-03 | 8 | Certificate on file to 10/2026. |
| WO-25-1214 | 125 V battery B | Annual discharge test | PM | 3 | 2025-10-01 | G. Vasquez | M. Bradley | none |   |   | COMP | 2025-10-20 | 9 | 98 percent of rated capacity. No unit affected. |
| WO-25-1219 | Tailrace gauge | Clean stilling well | PM | 4 | 2025-10-06 | G. Vasquez | N. Harris | none |   |   | COMP | 2025-10-23 | 3 | Gauge checked against staff, within 0.02 ft. |
| WO-25-1226 | Forebay boom | Leaf mat removal | CM | 4 | 2025-10-11 | P. Carr | N. Harris | none |   |   | COMP | 2025-10-24 | 5 | Pulled with skiff. |
| WO-25-1233 | Fire system | Annual deluge inspection | PM | 2 | 2025-10-01 | G. Vasquez | Contractor | none |   |   | COMP | 2025-10-30 | 10 | Two heads replaced. U2 system tested during annual. |
| WO-25-1243 | U2 | Replace worn wicket gate upper stem bushings (6) | CM | 1 | 2025-10-22 | L. Lindqvist | L. Lindqvist | C-25-141 | 2025-10-22 14:20 | 2025-11-06 13:30 | COMP | 2025-11-06 | 168 | Found during annual, not in scope. Gates 3, 7, 8, 12, 13 and 19. Stems 7 and 12 skimmed in shop. Bronze bushings fitted, gate timing and squeeze reset. |
| WO-25-1249 | U1 | Brush length check | PdM | 4 | 2025-10-20 | G. Vasquez | M. Bradley | none |   |   | COMP | 2025-10-27 | 1 | Checked on line. All over 1.5 in. |
| WO-25-1253 | U3 | Exciter will not build field | CM | 1 | 2025-10-28 | N. Harris | M. Bradley | C-25-147 | 2025-10-28 19:40 | 2025-10-29 09:50 | COMP | 2025-10-29 | 11 | Bridge fuse F2 open, gate lead burnt at lug. Fuse and lead replaced, lug re-terminated, bridge tested. Repeat of WO-25-1163. |
| WO-25-1256 | U3 | Review exciter bridge for replacement | ENG | 3 | 2025-10-29 | M. Bradley | Engineering | none |   |   | WSCH |   |   | Second F2 failure in two months. Quote requested. |
| WO-25-1261 | U1 | Trashrack plugged, unit limited to 6.5 MW | CM | 2 | 2025-11-04 | N. Harris | L. Lindqvist | C-25-149 | 2025-11-07 08:20 | 2025-11-07 14:05 | COMP | 2025-11-07 | 38 | Barge and divers. About 11 cu yd of leaves and one log removed. Differential 0.3 ft after. |
| WO-25-1265 | Plant air | Compressor 1 unloader valve sticking | CM | 4 | 2025-11-06 | N. Harris | M. Bradley | none |   |   | COMP | 2025-11-10 | 3 | Valve replaced. |
| WO-25-1270 | U3 | Annual inspection and maintenance | PM | 3 | 2025-08-18 | G. Vasquez | L. Lindqvist | C-25-151 | 2025-11-12 07:25 | 2025-11-15 10:50 | COMP | 2025-11-15 | 96 | Per 2025 outage schedule. Light frosting on 3 blades, within limits. Draft tube coating touch-up needed an extra night to cure. |
| WO-25-1271 | U3 | Hour meter sticking | CM | 3 | 2025-11-10 | N. Harris | M. Bradley | C-25-151 | 2025-11-13 08:00 | 2025-11-13 11:10 | COMP | 2025-11-13 | 2 | Replaced under annual clearance. Old meter final 33,417.6. New meter started at 0.0. |
| WO-25-1274 | Powerhouse HVAC | Control room heat pump filter | PM | 5 | 2025-11-03 | G. Vasquez | N. Harris | none |   |   | COMP | 2025-11-14 | 1 | Changed. |
| WO-25-1278 | U1 | Turbine guide bearing temperature trip | CM | 1 | 2025-11-17 | P. Carr | L. Lindqvist | C-25-153, C-25-154 | 2025-11-17 05:10 | 2025-11-19 16:00 | COMP | 2025-11-19 | 74 | Cooling water strainer plugged with silt and needles, flow switch stuck. Two pads lightly wiped, scraped and refitted. New flow switch, oil changed. Second clearance 11/19 12:20 to 16:00 after heat run ran hot: cooling coil vented, pad clearance opened 0.002 in. |
| WO-25-1283 | U2 | Governor oil pressure low, unit tripped | CM | 1 | 2025-11-22 | P. Carr | L. Lindqvist | C-25-155 | 2025-11-22 06:45 | 2025-11-22 12:30 | COMP | 2025-11-22 | 13 | Lead pump coupling sheared. Standby pump pressure switch out of adjustment. Coupling replaced, switch reset to 265 psi and proved. |
| WO-25-1285 | All units | Add cooling water strainers to weekly round | ENG | 3 | 2025-11-20 | A. Robinson | G. Vasquez | none |   |   | COMP | 2025-11-21 | 2 | Round sheet revised. |
| WO-25-1287 | U3 | Failed start, brakes not proved released | CM | 1 | 2025-11-26 | N. Harris | M. Bradley | C-25-156 | 2025-11-26 08:10 | 2025-11-26 10:35 | COMP | 2025-11-26 | 5 | Limit switch iced and bracket bent. Switch replaced. Heat tape added to brake cabinet. |
| WO-25-1291 | Diesel generator | Monthly loaded run | PM | 3 | 2025-12-01 | G. Vasquez | M. Bradley | none |   |   | COMP | 2025-12-03 | 2 | 1 hour at 180 kW. Normal. |
| WO-25-1294 | U1 | Shaft packing leakage rising | CM | 2 | 2025-12-01 | N. Harris | L. Lindqvist | C-25-158 | 2025-12-09 08:00 | 2025-12-10 14:40 | COMP | 2025-12-10 | 42 | Five rings replaced, sleeve polished. Leakoff 0.5 gpm after. |
| WO-25-1298 | U2 | Air cooler 3 leaking, unit limited to 8.0 MW | CM | 2 | 2025-12-05 | N. Harris | L. Lindqvist | C-25-159 | 2025-12-12 10:05 | 2025-12-12 15:45 | COMP | 2025-12-12 | 22 | Cooler valved out 12/5. Replaced with spare, tested at 90 psi. |
| WO-25-1301 | U2 | Vibration trip, upper guide probe | CM | 2 | 2025-12-08 | N. Harris | M. Bradley | none |   |   | COMP | 2025-12-08 | 2 | Loose connector at probe. False trip. Re-made and tied. |
| WO-25-1304 | U1, U2 | Vibration probe connectors, check all | CM | 3 | 2025-12-08 | M. Bradley | M. Bradley | none |   |   | COMP | 2025-12-16 | 4 | Checked one at a time with trips blocked, units on line. No others loose. |
| WO-25-1307 | Forebay bubblers | Pre-freeze check | PM | 3 | 2025-12-01 | G. Vasquez | N. Harris | none |   |   | COMP | 2025-12-11 | 3 | All four running. |
| WO-25-1311 | Switchyard | Annual thermography | PdM | 3 | 2025-12-01 | G. Vasquez | M. Bradley | none |   |   | COMP | 2025-12-29 | 6 | No hot spots. |
| WO-25-1314 | Gallery lighting | Fixture out at sta. 1+20 | CM | 5 | 2025-12-18 | N. Harris | N. Harris | none |   |   | COMP | 2025-12-22 | 1 | Replaced. |
| WO-25-1318 | U3 | Generator ground fault trip, stator | CM | 1 | 2025-12-30 | P. Carr | M. Bradley | C-25-163 | 2025-12-31 07:15 |   | INPRG |   | 9 | B phase megger 0.4 megohm. A and C good. Suspected coil failure, lower slots. Rewind contractor to inspect week of 1/5. |
| WO-25-1320 | U1, U2 | 2026 annual outage parts list | ENG | 4 | 2025-12-29 | G. Vasquez | G. Vasquez | none |   |   | WSCH |   |   |   |
