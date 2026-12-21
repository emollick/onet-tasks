# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OPS-04\_Wind\_Operations\_Records\_Standard\_Rev3.pdf

[Open the file](inputs/OPS-04_Wind_Operations_Records_Standard_Rev3.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
FPPA OPS-04 Rev 3
Page 1
OPS-04 Wind Operations Records Standard
Farallon Public Power Agency, Generation Division. Revision 3, effective January 1, 2026. Approved: L.
Marshall, Director of Generation.
1. Scope and record time
1.1  This standard governs the monthly Operations Record for the Toland Ridge Wind Project (20 turbines, 2.3
MW each, 46.0 MW). The record is kept in one workbook per calendar year and closed once a month.
1.2  All times in the record are Pacific Standard Time (UTC-8), all year. The turbine SCADA system and the
revenue meter run on PST. The substation RTAC runs on UTC. The site daily log is written in wall clock
time.
1.3  A closed month is not changed, except for the Status and Closed fields allowed under 2.7 and 7.2.
2. Downtime register
2.1  The source is the SCADA status export, Class S (stop) only. Class W (warning) and Class I (information) are
not downtime.
2.2  Stops on one turbine in the same category with less than 60 minutes of running between them are one
event. The event runs from the first stop to the final return to service, running time in between included.
The SCADA code entered is that of the first stop.
2.3  An event shorter than 15 minutes, after 2.2 is applied, is not registered. It is counted in the Summary as a
short stop.
2.4  Each turbine gets its own row, including in a circuit or whole-site outage.
2.5  The category is the actual cause, taken from the site daily log and the substation sequence of events. Where
neither says anything, use the default for the SCADA code in the Reference tab.
2.6  A turbine that is already down when a second cause arises stays in the first event until it returns to service. A
turbine that does not restart when its supply comes back gets a separate event, in its own category, from
the end of its grid loss status.
2.7  An event still running at month end is cut at 24:00 on the last day and marked Open. The next month starts
with a row at 00:00 carrying the same event ID with the suffix -C. When the event ends, the Status of the
original row is changed to Closed and the month, for example "Closed Feb".
2.8  Event IDs run through the year in order of start time, then turbine number. Hours are entered to two
decimals.
Code
Category
Covers
FO
Forced outage
Turbine fault, and all repair time that follows from it
MO
Maintenance outage
Corrective or improvement work on a turbine that was planned before the stop
PO
Planned outage
Annual service
BOP
Balance of plant
Agency collector system and substation, whether tripped or planned
GRID
Grid
PG&E transmission outage or voltage disturbance
CURT
Curtailment
CAISO dispatch instruction
ENV
Environmental
Avian monitor stops, weather beyond turbine limits
3. Energy
3.1  Expected energy is the Reference power curve read at the hourly mean wind speed of mast M1, with
straight-line interpolation between points, summed over the hours of the month.

--- page 2 of 2 ---
FPPA OPS-04 Rev 3
Page 2
3.2  Lost energy for an event is the expected power in each clock hour times the fraction of that hour the event
covers, summed over the event. It is worked out for every category and entered in MWh to two decimals.
3.3  SCADA production is the sum of the hourly turbine readings. A blank reading while the turbine was running
is filled with the average of the other turbines on the same circuit for that hour.
3.4  Net metered generation is delivered less received at the revenue meter. Collection and transformation loss
is 1 less net metered generation divided by SCADA production.
4. Availability and performance
4.1  Turbine availability = 1 - (FO + MO + PO) / (period hours - BOP - GRID - CURT - ENV).
4.2  Operational availability = 1 - all registered downtime hours / period hours.
4.3  Site figures are worked from total turbine-hours, not from an average of turbine percentages.
4.4  Performance index = SCADA production / (expected energy - lost energy), by turbine.
5. Parts usage
5.1  Usage is issues (ISS) less unused returns (RTN), recorded in the month of issue. Cores, receipts and count
adjustments are not usage.
5.2  Class A and B parts get one row for each part number on each work order, with the location and the
downtime event or substation event they belong to. Where the work order covers several events, give the
first.
5.3  Class C consumables are entered as one row for the month at total net value.
6. Substation events
6.1  The register carries every protection trip, grid disturbance and switching clearance, and every alarm that
stands for 10 minutes or more.
6.2  Operations, trips and alarms that occur in the course of an event, or as tests under a clearance, belong to
that event and are not registered separately.
6.3  The start is the breaker opening, relay pickup or alarm set. The end is the last affected section being
energized again, the equipment going back in service, relay dropout or alarm clear. Enter times to the
second, and link the turbine events by ID.
6.4  Routine tap changer steps and routine capacitor bank switching by the RTAC are not registered. The
month's counts go in the Summary. Each raise or lower is one operation, and each open or close is one
operation. Trips and clearance switching are not included.
6.5  Breaker trips in the Summary are protection trips in service. Tests are not counted.
7. Monthly notes
7.1  Notes are brief, one subject per row. Each month there is a note for every event open at month end, every
power limitation (turbine, dates, SCADA code), every SCADA production gap filled (hours and MWh),
every turbine with turbine availability below 95.0%, and every turbine with a performance index below
0.930. One note may cover two of these where the cause is the same. An open note that already covers
the matter need not be repeated.
7.2  Open notes from earlier months are reviewed at each close. Where the matter is finished, Status becomes
Closed and the closing date is entered.
```

## TRW\_Operations\_Record\_2026.xlsx

[Open the file](inputs/TRW_Operations_Record_2026.xlsx) · Excel workbook, 50 KB

**Sheet: Summary**

| Toland Ridge Wind Project: Operations Record 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Farallon Public Power Agency. 20 turbines, 46.0 MW. Kept under OPS-04 Rev 3. Typed figures in blue. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | Unit | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | YTD |
| Performance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Period hours, site | turbine-h | 14880 | 13440 | 14880 |   |   |   |   |   |   |   |   |   | 43200 |
| Mean wind speed, M1 80 m | m/s | 6.29 | 6.45 | 7.39 |   |   |   |   |   |   |   |   |   | 6.7187 |
| SCADA production | MWh | 8088.6 | 7786.7 | 11896.7 |   |   |   |   |   |   |   |   |   | 27772 |
| Net metered generation | MWh | 7861.3 | 7569.5 | 11573.1 |   |   |   |   |   |   |   |   |   | 27003.9 |
| Collection and transformation loss | % | 0.0281 | 0.0279 | 0.0272 |   |   |   |   |   |   |   |   |   | 0.0277 |
| Net capacity factor | % | 0.2297 | 0.2449 | 0.3382 |   |   |   |   |   |   |   |   |   | 0.2718 |
| P50 forecast | MWh | 8350 | 8400 | 11600 | 13300 | 15800 | 16900 | 17400 | 15900 | 12100 | 9700 | 7900 | 7800 | 28350 |
| Net metered generation as share of P50 | % | 0.9415 | 0.9011 | 0.9977 |   |   |   |   |   |   |   |   |   | 0.9525 |
| Downtime |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Forced outage (FO) | h | 144.64 | 259.11 | 228.02 |   |   |   |   |   |   |   |   |   | 631.77 |
| Maintenance outage (MO) | h | 6.58 | 5.58 | 8.33 |   |   |   |   |   |   |   |   |   | 20.49 |
| Planned outage (PO) | h | 29.35 | 30.08 | 29.91 |   |   |   |   |   |   |   |   |   | 89.34 |
| Balance of plant (BOP) | h | 35.17 | 0 | 0 |   |   |   |   |   |   |   |   |   | 35.17 |
| Grid (GRID) | h | 0 | 89.61 | 3.92 |   |   |   |   |   |   |   |   |   | 93.53 |
| Curtailment (CURT) | h | 0 | 30 | 70.8 |   |   |   |   |   |   |   |   |   | 100.8 |
| Environmental (ENV) | h | 0 | 1.42 | 1.25 |   |   |   |   |   |   |   |   |   | 2.67 |
| Total registered downtime | h | 215.74 | 415.8 | 342.23 |   |   |   |   |   |   |   |   |   | 973.77 |
| Turbine availability | % | 0.9878 | 0.9779 | 0.982 |   |   |   |   |   |   |   |   |   | 0.9827 |
| Operational availability | % | 0.9855 | 0.9691 | 0.977 |   |   |   |   |   |   |   |   |   | 0.9775 |
| Register rows, carried rows included | count | 31 | 48 | 48 |   |   |   |   |   |   |   |   |   | 127 |
| Short stops, not registered | count | 17 | 15 | 21 |   |   |   |   |   |   |   |   |   | 53 |
| Lost energy |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Forced outage (FO) | MWh | 121.97 | 213.27 | 226.07 |   |   |   |   |   |   |   |   |   | 561.31 |
| Maintenance outage (MO) | MWh | 1.81 | 2.36 | 2.98 |   |   |   |   |   |   |   |   |   | 7.15 |
| Planned outage (PO) | MWh | 5.59 | 7.39 | 15.62 |   |   |   |   |   |   |   |   |   | 28.6 |
| Balance of plant (BOP) | MWh | 0.4 | 0 | 0 |   |   |   |   |   |   |   |   |   | 0.4 |
| Grid (GRID) | MWh | 0 | 81.42 | 0.72 |   |   |   |   |   |   |   |   |   | 82.14 |
| Curtailment (CURT) | MWh | 0 | 14.7 | 50.7 |   |   |   |   |   |   |   |   |   | 65.4 |
| Environmental (ENV) | MWh | 0 | 0.18 | 0.87 |   |   |   |   |   |   |   |   |   | 1.05 |
| Total lost energy | MWh | 129.77 | 319.32 | 296.96 |   |   |   |   |   |   |   |   |   | 746.05 |
| Parts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class A and B register rows | count | 12 | 17 | 14 |   |   |   |   |   |   |   |   |   | 43 |
| Class A and B parts used | \$ | 5366 | 25919 | 8714 |   |   |   |   |   |   |   |   |   | 39999 |
| Class C consumables used | \$ | 612.4 | 588.15 | 701.3 |   |   |   |   |   |   |   |   |   | 1901.85 |
| Total parts and consumables | \$ | 5978.4 | 26507.2 | 9415.3 |   |   |   |   |   |   |   |   |   | 41900.8 |
| Substation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Registered substation events | count | 2 | 2 | 2 |   |   |   |   |   |   |   |   |   | 6 |
| Breaker trips | count | 1 | 0 | 0 |   |   |   |   |   |   |   |   |   | 1 |
| LTC operations, MPT-1 | count | 198 | 187 | 226 |   |   |   |   |   |   |   |   |   | 611 |
| Capacitor bank switching operations, 52-C1 | count | 44 | 41 | 52 |   |   |   |   |   |   |   |   |   | 137 |

**Sheet: Downtime register**

| Downtime register 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All times PST. One row per turbine per event. OPS-04 section 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Event ID | Month | Turbine | Circuit | Start (PST) | End (PST) | Hours | SCADA code | Category | System | Cause and action | Work order | Substation event | Lost MWh | Status |
| D-26-001 | Jan | T01 | F1 | 2026-01-02 10:11 | 2026-01-02 10:58 | 0.78 | 5110 | FO | Converter | Remote reset, no defect found |   |   | 0.33 | Closed |
| D-26-002 | Jan | T05 | F1 | 2026-01-05 02:53 | 2026-01-05 04:46 | 1.88 | 1402 | FO | Controls | Remote reset, no defect found |   |   | 1.61 | Closed |
| D-26-003 | Jan | T17 | F2 | 2026-01-05 21:33 | 2026-01-05 21:55 | 0.37 | 4110 | FO | Generator | Remote reset, no defect found |   |   | 0.08 | Closed |
| D-26-004 | Jan | T01 | F1 | 2026-01-06 03:18 | 2026-01-06 06:40 | 3.37 | 6001 | BOP | Collector | 52-F1 trip, 51P; phase contact at riser pole, bird guard fitted | WO-26-0049 | S-26-001 | 0.04 | Closed |
| D-26-005 | Jan | T02 | F1 | 2026-01-06 03:18 | 2026-01-06 06:42 | 3.4 | 6001 | BOP | Collector | 52-F1 trip, 51P; phase contact at riser pole, bird guard fitted | WO-26-0049 | S-26-001 | 0.04 | Closed |
| D-26-006 | Jan | T03 | F1 | 2026-01-06 03:18 | 2026-01-06 06:44 | 3.43 | 6001 | BOP | Collector | 52-F1 trip, 51P; phase contact at riser pole, bird guard fitted | WO-26-0049 | S-26-001 | 0.04 | Closed |
| D-26-007 | Jan | T04 | F1 | 2026-01-06 03:18 | 2026-01-06 06:46 | 3.47 | 6001 | BOP | Collector | 52-F1 trip, 51P; phase contact at riser pole, bird guard fitted | WO-26-0049 | S-26-001 | 0.04 | Closed |
| D-26-008 | Jan | T05 | F1 | 2026-01-06 03:18 | 2026-01-06 06:48 | 3.5 | 6001 | BOP | Collector | 52-F1 trip, 51P; phase contact at riser pole, bird guard fitted | WO-26-0049 | S-26-001 | 0.04 | Closed |
| D-26-009 | Jan | T06 | F1 | 2026-01-06 03:18 | 2026-01-06 06:50 | 3.53 | 6001 | BOP | Collector | 52-F1 trip, 51P; phase contact at riser pole, bird guard fitted | WO-26-0049 | S-26-001 | 0.04 | Closed |
| D-26-010 | Jan | T07 | F1 | 2026-01-06 03:18 | 2026-01-06 06:52 | 3.57 | 6001 | BOP | Collector | 52-F1 trip, 51P; phase contact at riser pole, bird guard fitted | WO-26-0049 | S-26-001 | 0.04 | Closed |
| D-26-011 | Jan | T08 | F1 | 2026-01-06 03:18 | 2026-01-06 06:54 | 3.6 | 6001 | BOP | Collector | 52-F1 trip, 51P; phase contact at riser pole, bird guard fitted | WO-26-0049 | S-26-001 | 0.04 | Closed |
| D-26-012 | Jan | T09 | F1 | 2026-01-06 03:18 | 2026-01-06 06:56 | 3.63 | 6001 | BOP | Collector | 52-F1 trip, 51P; phase contact at riser pole, bird guard fitted | WO-26-0049 | S-26-001 | 0.04 | Closed |
| D-26-013 | Jan | T10 | F1 | 2026-01-06 03:18 | 2026-01-06 06:58 | 3.67 | 6001 | BOP | Collector | 52-F1 trip, 51P; phase contact at riser pole, bird guard fitted | WO-26-0049 | S-26-001 | 0.04 | Closed |
| D-26-014 | Jan | T19 | F2 | 2026-01-07 15:21 | 2026-01-07 18:36 | 3.25 | 1105 | FO | Controls | Remote reset, no defect found |   |   | 1.29 | Closed |
| D-26-015 | Jan | T10 | F1 | 2026-01-10 00:42 | 2026-01-10 08:58 | 8.27 | 2215 | FO | Pitch | Hub slip ring contamination, cleaned | WO-26-0042 |   | 10.61 | Closed |
| D-26-016 | Jan | T17 | F2 | 2026-01-13 07:10 | 2026-01-13 14:42 | 7.53 | 8000 | PO | Service | Annual service, day 1 of 2 | WO-26-0052 |   | 0.18 | Closed |
| D-26-017 | Jan | T17 | F2 | 2026-01-14 07:03 | 2026-01-14 13:35 | 6.53 | 8000 | PO | Service | Annual service, day 2 of 2 | WO-26-0052 |   | 2.12 | Closed |
| D-26-018 | Jan | T04 | F1 | 2026-01-15 08:20 | 2026-01-15 12:10 | 3.83 | 8000 | MO | Hydraulic | Hydraulic pump replaced, planned | WO-26-0059 |   | 0.13 | Closed |
| D-26-019 | Jan | T05 | F1 | 2026-01-18 11:08 | 2026-01-18 12:28 | 1.33 | 2105 | FO | Pitch | Remote reset, no defect found |   |   | 1.32 | Closed |
| D-26-020 | Jan | T03 | F1 | 2026-01-18 23:15 | 2026-01-19 04:57 | 5.7 | 2210 | FO | Pitch | Remote reset, no defect found |   |   | 7.03 | Closed |
| D-26-021 | Jan | T13 | F2 | 2026-01-19 12:21 | 2026-01-19 16:53 | 4.53 | 5204 | FO | Hydraulic | Hydraulic accumulator pre-charge low, recharged | WO-26-0073 |   | 2.89 | Closed |
| D-26-022 | Jan | T18 | F2 | 2026-01-20 07:17 | 2026-01-20 15:27 | 8.17 | 8000 | PO | Service | Annual service, day 1 of 2 | WO-26-0076 |   | 1.08 | Closed |
| D-26-023 | Jan | T04 | F1 | 2026-01-20 13:23 | 2026-01-20 16:54 | 3.52 | 1402 | FO | Controls | Vibration trip; nacelle inspected, no damage found, reset | WO-26-0077 |   | 0.31 | Closed |
| D-26-024 | Jan | T13 | F2 | 2026-01-20 21:44 | 2026-01-21 17:06 | 19.37 | 2105 | FO | Pitch | Pitch encoder drift, re-referenced blade A | WO-26-0078 |   | 5.13 | Closed |
| D-26-025 | Jan | T18 | F2 | 2026-01-21 07:06 | 2026-01-21 14:13 | 7.12 | 8000 | PO | Service | Annual service, day 2 of 2 | WO-26-0076 |   | 2.21 | Closed |
| D-26-026 | Jan | T14 | F2 | 2026-01-21 20:36 | 2026-01-21 22:39 | 2.05 | 5110 | FO | Converter | Remote reset, no defect found |   |   | 0.96 | Closed |
| D-26-027 | Jan | T19 | F2 | 2026-01-22 16:01 | 2026-01-22 20:43 | 4.7 | 5107 | FO | Converter | Remote reset, no defect found |   |   | 2.43 | Closed |
| D-26-028 | Jan | T20 | F2 | 2026-01-22 16:51 | 2026-01-22 20:25 | 3.57 | 5110 | FO | Converter | Remote reset, no defect found |   |   | 1.82 | Closed |
| D-26-029 | Jan | T10 | F1 | 2026-01-23 07:19 | 2026-01-23 10:50 | 3.52 | 2105 | FO | Pitch | Pitch motor brake dragging, brake replaced | WO-26-0086 |   | 0.92 | Closed |
| D-26-030 | Jan | T12 | F2 | 2026-01-27 08:05 | 2026-01-27 10:50 | 2.75 | 8000 | MO | Gearbox | Gearbox breather replaced, planned | WO-26-0100 |   | 1.68 | Closed |
| D-26-031 | Jan | T19 | F2 | 2026-01-28 14:12 | 2026-02-01 | 81.8 | 5110 | FO | Converter | Converter transformer failed; replacement on order | WO-26-0103 |   | 85.24 | Closed Feb |
| D-26-031-C | Feb | T19 | F2 | 2026-02-01 | 2026-02-03 16:25 | 64.42 | 5110 | FO | Converter | Converter transformer replaced, returned to service | WO-26-0103 |   | 28.11 | Closed |
| D-26-032 | Feb | T12 | F2 | 2026-02-01 10:33 | 2026-02-01 13:15 | 2.7 | 1402 | FO | Controls | Vibration trip; nacelle inspected, no damage found, reset | WO-26-0117 |   | 1.15 | Closed |
| D-26-033 | Feb | T05 | F1 | 2026-02-03 10:31 | 2026-02-03 11:37 | 1.1 | 2105 | FO | Pitch | Remote reset, no defect found |   |   | 0.22 | Closed |
| D-26-034 | Feb | T20 | F2 | 2026-02-03 19:13 | 2026-02-03 23:50 | 4.62 | 5110 | FO | Converter | Remote reset, no defect found |   |   | 2.05 | Closed |
| D-26-035 | Feb | T18 | F2 | 2026-02-04 19:10 | 2026-02-05 13:56 | 18.77 | 3301 | FO | Gearbox | Oil filter blocked on cold start, element replaced | WO-26-0127 |   | 3.41 | Closed |
| D-26-036 | Feb | T01 | F1 | 2026-02-10 07:02 | 2026-02-10 13:32 | 6.5 | 8000 | PO | Service | Annual service, day 1 of 2 | WO-26-0148 |   | 2.82 | Closed |
| D-26-037 | Feb | T01 | F1 | 2026-02-11 07:06 | 2026-02-11 15:39 | 8.55 | 8000 | PO | Service | Annual service, day 2 of 2 | WO-26-0148 |   | 1.46 | Closed |
| D-26-038 | Feb | T15 | F2 | 2026-02-12 07:45 | 2026-02-12 13:20 | 5.58 | 8000 | MO | Yaw | Yaw brake calipers rebuilt, planned | WO-26-0154 |   | 2.36 | Closed |
| D-26-039 | Feb | T16 | F2 | 2026-02-12 19:38 | 2026-02-14 11:18 | 39.67 | 2105 | FO | Pitch | Pitch encoder drift, re-referenced blade A | WO-26-0155 |   | 18.62 | Closed |
| D-26-040 | Feb | T04 | F1 | 2026-02-13 12:56 | 2026-02-14 11:51 | 22.92 | 5110 | FO | Converter | DC link fuse blown, replaced | WO-26-0158 |   | 11.42 | Closed |
| D-26-041 | Feb | T09 | F1 | 2026-02-16 19:25 | 2026-02-18 11:10 | 39.75 | 5110 | FO | Converter | DC link capacitor bank failed, replaced | WO-26-0166 |   | 44.07 | Closed |
| D-26-042 | Feb | T01 | F1 | 2026-02-17 13:06 | 2026-02-17 17:49 | 4.72 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.28 | Closed |
| D-26-043 | Feb | T02 | F1 | 2026-02-17 13:06 | 2026-02-17 17:51 | 4.75 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.32 | Closed |
| D-26-044 | Feb | T03 | F1 | 2026-02-17 13:06 | 2026-02-17 17:47 | 4.68 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.25 | Closed |
| D-26-045 | Feb | T04 | F1 | 2026-02-17 13:06 | 2026-02-17 17:48 | 4.7 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.27 | Closed |
| D-26-046 | Feb | T05 | F1 | 2026-02-17 13:06 | 2026-02-17 17:47 | 4.68 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.25 | Closed |
| D-26-047 | Feb | T06 | F1 | 2026-02-17 13:06 | 2026-02-17 17:44 | 4.63 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.2 | Closed |
| D-26-048 | Feb | T07 | F1 | 2026-02-17 13:06 | 2026-02-17 17:50 | 4.73 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.3 | Closed |
| D-26-049 | Feb | T08 | F1 | 2026-02-17 13:06 | 2026-02-17 17:56 | 4.83 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.4 | Closed |
| D-26-050 | Feb | T10 | F1 | 2026-02-17 13:06 | 2026-02-17 17:48 | 4.7 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.27 | Closed |
| D-26-051 | Feb | T11 | F2 | 2026-02-17 13:06 | 2026-02-17 17:45 | 4.65 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.22 | Closed |
| D-26-052 | Feb | T12 | F2 | 2026-02-17 13:06 | 2026-02-17 17:57 | 4.85 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.42 | Closed |
| D-26-053 | Feb | T13 | F2 | 2026-02-17 13:06 | 2026-02-17 17:41 | 4.58 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.15 | Closed |
| D-26-054 | Feb | T14 | F2 | 2026-02-17 13:06 | 2026-02-17 17:49 | 4.72 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.28 | Closed |
| D-26-055 | Feb | T15 | F2 | 2026-02-17 13:06 | 2026-02-17 17:41 | 4.58 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.15 | Closed |
| D-26-056 | Feb | T16 | F2 | 2026-02-17 13:06 | 2026-02-17 17:56 | 4.83 | 6001 | GRID | Utility | PG&amp;E 115 kV line outage, wind storm |   | S-26-003 | 4.4 | Closed |

… (70 more rows in the original file)

**Sheet: Turbine monthly**

| Turbine monthly |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours from the Downtime register. OPS-04 sections 3 and 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Turbine | Circuit | Period hours | FO | MO | PO | BOP | GRID | CURT | ENV | Turbine availability | Operational availability | SCADA MWh | Expected MWh | Lost MWh |
| Jan | T01 | F1 | 744 | 0.78 | 0 | 0 | 3.37 | 0 | 0 | 0 | 0.9989 | 0.9944 | 409.7 | 426.23 | 0.37 |
| Jan | T02 | F1 | 744 | 0 | 0 | 0 | 3.4 | 0 | 0 | 0 | 1 | 0.9954 | 410.8 | 426.23 | 0.04 |
| Jan | T03 | F1 | 744 | 5.7 | 0 | 0 | 3.43 | 0 | 0 | 0 | 0.9923 | 0.9877 | 409.3 | 426.23 | 7.07 |
| Jan | T04 | F1 | 744 | 3.52 | 3.83 | 0 | 3.47 | 0 | 0 | 0 | 0.9901 | 0.9855 | 405.5 | 426.23 | 0.48 |
| Jan | T05 | F1 | 744 | 3.21 | 0 | 0 | 3.5 | 0 | 0 | 0 | 0.9957 | 0.991 | 408.8 | 426.23 | 2.97 |
| Jan | T06 | F1 | 744 | 0 | 0 | 0 | 3.53 | 0 | 0 | 0 | 1 | 0.9953 | 402.9 | 426.23 | 0.04 |
| Jan | T07 | F1 | 744 | 0 | 0 | 0 | 3.57 | 0 | 0 | 0 | 1 | 0.9952 | 416.1 | 426.23 | 0.04 |
| Jan | T08 | F1 | 744 | 0 | 0 | 0 | 3.6 | 0 | 0 | 0 | 1 | 0.9952 | 412.1 | 426.23 | 0.04 |
| Jan | T09 | F1 | 744 | 0 | 0 | 0 | 3.63 | 0 | 0 | 0 | 1 | 0.9951 | 413.8 | 426.23 | 0.04 |
| Jan | T10 | F1 | 744 | 11.79 | 0 | 0 | 3.67 | 0 | 0 | 0 | 0.9841 | 0.9792 | 399 | 426.23 | 11.57 |
| Jan | T11 | F2 | 744 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 412.8 | 426.23 | 0 |
| Jan | T12 | F2 | 744 | 0 | 2.75 | 0 | 0 | 0 | 0 | 0 | 0.9963 | 0.9963 | 406.5 | 426.23 | 1.68 |
| Jan | T13 | F2 | 744 | 23.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9679 | 0.9679 | 407.2 | 426.23 | 8.02 |
| Jan | T14 | F2 | 744 | 2.05 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9972 | 0.9972 | 407.4 | 426.23 | 0.96 |
| Jan | T15 | F2 | 744 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 409.3 | 426.23 | 0 |
| Jan | T16 | F2 | 744 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 394.5 | 426.23 | 0 |
| Jan | T17 | F2 | 744 | 0.37 | 0 | 14.06 | 0 | 0 | 0 | 0 | 0.9806 | 0.9806 | 414.8 | 426.23 | 2.38 |
| Jan | T18 | F2 | 744 | 0 | 0 | 15.29 | 0 | 0 | 0 | 0 | 0.9794 | 0.9794 | 403.8 | 426.23 | 3.29 |
| Jan | T19 | F2 | 744 | 89.75 | 0 | 0 | 0 | 0 | 0 | 0 | 0.8794 | 0.8794 | 328.5 | 426.23 | 88.96 |
| Jan | T20 | F2 | 744 | 3.57 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9952 | 0.9952 | 415.8 | 426.23 | 1.82 |
| Feb | T01 | F1 | 672 | 0 | 0 | 15.05 | 0 | 4.72 | 3 | 0 | 0.9773 | 0.9661 | 394.2 | 419.99 | 10.03 |
| Feb | T02 | F1 | 672 | 0 | 0 | 15.03 | 0 | 4.75 | 3 | 0 | 0.9774 | 0.9661 | 396.1 | 419.99 | 8.9 |
| Feb | T03 | F1 | 672 | 0 | 0 | 0 | 0 | 4.68 | 3 | 1.42 | 1 | 0.9865 | 405.4 | 419.99 | 5.9 |
| Feb | T04 | F1 | 672 | 22.92 | 0 | 0 | 0 | 4.7 | 3 | 0 | 0.9655 | 0.9544 | 384.5 | 419.99 | 17.16 |
| Feb | T05 | F1 | 672 | 1.1 | 0 | 0 | 0 | 4.68 | 3 | 0 | 0.9983 | 0.9869 | 396.6 | 419.99 | 5.94 |
| Feb | T06 | F1 | 672 | 0 | 0 | 0 | 0 | 4.63 | 3 | 0 | 1 | 0.9886 | 394 | 419.99 | 5.67 |
| Feb | T07 | F1 | 672 | 0 | 0 | 0 | 0 | 4.73 | 3 | 0 | 1 | 0.9885 | 405.6 | 419.99 | 5.77 |
| Feb | T08 | F1 | 672 | 0 | 0 | 0 | 0 | 4.83 | 3 | 0 | 1 | 0.9883 | 396.5 | 419.99 | 5.87 |
| Feb | T09 | F1 | 672 | 39.75 | 0 | 0 | 0 | 0 | 3 | 0 | 0.9406 | 0.9364 | 364.5 | 419.99 | 45.54 |
| Feb | T10 | F1 | 672 | 0 | 0 | 0 | 0 | 4.7 | 3 | 0 | 1 | 0.9885 | 401.9 | 419.99 | 5.74 |
| Feb | T11 | F2 | 672 | 0 | 0 | 0 | 0 | 4.65 | 0 | 0 | 1 | 0.9931 | 401.7 | 419.99 | 4.22 |
| Feb | T12 | F2 | 672 | 2.7 | 0 | 0 | 0 | 4.85 | 0 | 0 | 0.996 | 0.9888 | 398.2 | 419.99 | 5.57 |
| Feb | T13 | F2 | 672 | 0 | 0 | 0 | 0 | 4.58 | 0 | 0 | 1 | 0.9932 | 402.9 | 419.99 | 4.15 |
| Feb | T14 | F2 | 672 | 0 | 0 | 0 | 0 | 4.72 | 0 | 0 | 1 | 0.993 | 397.5 | 419.99 | 4.28 |
| Feb | T15 | F2 | 672 | 0 | 5.58 | 0 | 0 | 4.58 | 0 | 0 | 0.9916 | 0.9849 | 397.7 | 419.99 | 6.51 |
| Feb | T16 | F2 | 672 | 86.15 | 0 | 0 | 0 | 4.83 | 0 | 0 | 0.8709 | 0.8646 | 294.6 | 419.99 | 101.96 |
| Feb | T17 | F2 | 672 | 8.68 | 0 | 0 | 0 | 4.67 | 0 | 0 | 0.987 | 0.9801 | 389.4 | 419.99 | 23.72 |
| Feb | T18 | F2 | 672 | 22.17 | 0 | 0 | 0 | 4.68 | 0 | 0 | 0.9668 | 0.96 | 392.8 | 419.99 | 8.56 |
| Feb | T19 | F2 | 672 | 71.02 | 0 | 0 | 0 | 4.85 | 0 | 0 | 0.8935 | 0.8871 | 369.6 | 419.99 | 37.43 |
| Feb | T20 | F2 | 672 | 4.62 | 0 | 0 | 0 | 4.78 | 0 | 0 | 0.9931 | 0.986 | 403 | 419.99 | 6.4 |
| Mar | T01 | F1 | 744 | 0 | 0 | 0 | 0 | 0 | 4.08 | 0 | 1 | 0.9945 | 605.7 | 630.52 | 4.53 |
| Mar | T02 | F1 | 744 | 0 | 0 | 0 | 0 | 0.4 | 4.08 | 0 | 1 | 0.994 | 608.2 | 630.52 | 4.61 |
| Mar | T03 | F1 | 744 | 2.1 | 0 | 0 | 0 | 0.43 | 4.08 | 0 | 0.9972 | 0.9911 | 611.4 | 630.52 | 6.36 |
| Mar | T04 | F1 | 744 | 0 | 0 | 0 | 0 | 0 | 4.08 | 1.25 | 1 | 0.9928 | 596.4 | 630.52 | 5.4 |
| Mar | T05 | F1 | 744 | 0 | 0 | 14.14 | 0 | 0.42 | 4.08 | 0 | 0.9809 | 0.9749 | 597.2 | 630.52 | 11.29 |
| Mar | T06 | F1 | 744 | 0 | 0 | 15.77 | 0 | 0 | 4.08 | 0 | 0.9787 | 0.9733 | 587 | 630.52 | 13.47 |
| Mar | T07 | F1 | 744 | 0 | 0 | 0 | 0 | 0 | 4.08 | 0 | 1 | 0.9945 | 615.4 | 630.52 | 4.53 |
| Mar | T08 | F1 | 744 | 0 | 0 | 0 | 0 | 0.47 | 4.08 | 0 | 1 | 0.9939 | 602.6 | 630.52 | 4.62 |
| Mar | T09 | F1 | 744 | 13.47 | 0 | 0 | 0 | 0 | 4.08 | 0 | 0.9818 | 0.9764 | 603.1 | 630.52 | 8.18 |
| Mar | T10 | F1 | 744 | 0 | 0 | 0 | 0 | 0 | 4.08 | 0 | 1 | 0.9945 | 610.5 | 630.52 | 4.53 |
| Mar | T11 | F2 | 744 | 0 | 3.58 | 0 | 0 | 0.4 | 3 | 0 | 0.9952 | 0.9906 | 607.7 | 630.52 | 2.36 |
| Mar | T12 | F2 | 744 | 27.35 | 0 | 0 | 0 | 0 | 3 | 0 | 0.9631 | 0.9592 | 561.3 | 630.52 | 42.44 |
| Mar | T13 | F2 | 744 | 0 | 0 | 0 | 0 | 0.45 | 3 | 0 | 1 | 0.9954 | 614.2 | 630.52 | 0.63 |
| Mar | T14 | F2 | 744 | 110.33 | 0 | 0 | 0 | 0 | 3 | 0 | 0.8511 | 0.8477 | 514.1 | 630.52 | 97.08 |
| Mar | T15 | F2 | 744 | 4.97 | 0 | 0 | 0 | 0 | 3 | 0 | 0.9933 | 0.9893 | 603.2 | 630.52 | 5.6 |
| Mar | T16 | F2 | 744 | 4.55 | 4.75 | 0 | 0 | 0 | 3 | 0 | 0.9874 | 0.9835 | 578.9 | 630.52 | 8.95 |
| Mar | T17 | F2 | 744 | 56.08 | 0 | 0 | 0 | 0.92 | 3 | 0 | 0.9242 | 0.9194 | 559.7 | 630.52 | 61.12 |

… (3 more rows and more columns in the original file)

**Sheet: Parts usage**

| Parts usage 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Issues less unused returns. OPS-04 section 5. |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Issue date | Part no. | Description | Class | Qty used | UoM | Unit cost | Value | Location | Work order | Event ID | Remarks |
| Jan | 2026-01-06 | COL-3590 | Bird guard, riser pole | B | 3 | EA | 58 | 174 | F1 riser pole | WO-26-0049 | S-26-001 |   |
| Jan | 2026-01-13 | GBX-1021 | Filter element, gearbox oil | B | 2 | EA | 212 | 424 | T17 | WO-26-0052 | D-26-016 |   |
| Jan | 2026-01-13 | HYD-0405 | Filter, hydraulic return | B | 1 | EA | 96 | 96 | T17 | WO-26-0052 | D-26-016 |   |
| Jan | 2026-01-13 | GEN-0118 | Brush, generator slip ring | B | 6 | EA | 41 | 246 | T17 | WO-26-0052 | D-26-016 |   |
| Jan | 2026-01-13 | YAW-0712 | Pad, yaw brake | B | 2 | EA | 148 | 296 | T17 | WO-26-0052 | D-26-016 |   |
| Jan | 2026-01-15 | HYD-0500 | Pump, hydraulic power unit | A | 1 | EA | 2240 | 2240 | T04 | WO-26-0059 | D-26-018 |   |
| Jan | 2026-01-20 | GBX-1021 | Filter element, gearbox oil | B | 2 | EA | 212 | 424 | T18 | WO-26-0076 | D-26-022 |   |
| Jan | 2026-01-20 | HYD-0405 | Filter, hydraulic return | B | 1 | EA | 96 | 96 | T18 | WO-26-0076 | D-26-022 |   |
| Jan | 2026-01-20 | GEN-0118 | Brush, generator slip ring | B | 6 | EA | 41 | 246 | T18 | WO-26-0076 | D-26-022 |   |
| Jan | 2026-01-20 | YAW-0712 | Pad, yaw brake | B | 2 | EA | 148 | 296 | T18 | WO-26-0076 | D-26-022 |   |
| Jan | 2026-01-23 | PIT-0207 | Brake, pitch motor | B | 1 | EA | 690 | 690 | T10 | WO-26-0086 | D-26-029 |   |
| Jan | 2026-01-27 | GBX-1105 | Breather, gearbox desiccant | B | 1 | EA | 138 | 138 | T12 | WO-26-0100 | D-26-030 |   |
| Jan | 2026-01-31 |   | Consumables, month total | C | 1 | LOT | 612.4 | 612.4 | Site |   |   | Class C, net of returns |
| Feb | 2026-02-01 | CNV-4000 | Transformer, converter auxiliary | A | 1 | EA | 11850 | 11850 | T19 | WO-26-0103 | D-26-031-C |   |
| Feb | 2026-02-05 | GBX-1021 | Filter element, gearbox oil | B | 2 | EA | 212 | 424 | T18 | WO-26-0127 | D-26-035 |   |
| Feb | 2026-02-10 | GBX-1021 | Filter element, gearbox oil | B | 2 | EA | 212 | 424 | T01 | WO-26-0148 | D-26-036 |   |
| Feb | 2026-02-10 | HYD-0405 | Filter, hydraulic return | B | 1 | EA | 96 | 96 | T01 | WO-26-0148 | D-26-036 |   |
| Feb | 2026-02-10 | GEN-0118 | Brush, generator slip ring | B | 6 | EA | 41 | 246 | T01 | WO-26-0148 | D-26-036 |   |
| Feb | 2026-02-10 | YAW-0712 | Pad, yaw brake | B | 2 | EA | 148 | 296 | T01 | WO-26-0148 | D-26-036 |   |
| Feb | 2026-02-12 | YAW-0720 | Seal kit, yaw caliper | B | 2 | KIT | 96 | 192 | T15 | WO-26-0154 | D-26-038 |   |
| Feb | 2026-02-12 | YAW-0712 | Pad, yaw brake | B | 8 | EA | 148 | 1184 | T15 | WO-26-0154 | D-26-038 |   |
| Feb | 2026-02-13 | CNV-5120 | Fuse, converter DC link | B | 2 | EA | 268 | 536 | T04 | WO-26-0158 | D-26-040 |   |
| Feb | 2026-02-17 | CNV-5133 | Capacitor bank, DC link | A | 1 | SET | 5480 | 5480 | T09 | WO-26-0166 | D-26-041 |   |
| Feb | 2026-02-19 | PIT-0140 | Battery set, pitch backup, 1 blade | A | 3 | SET | 1240 | 3720 | T16 | WO-26-0176 | D-26-062 |   |
| Feb | 2026-02-23 | SUB-0420 | Contactor, LTC motor drive | B | 1 | EA | 285 | 285 | MPT-1 | WO-26-0190 | S-26-004 |   |
| Feb | 2026-02-24 | GBX-1021 | Filter element, gearbox oil | B | 2 | EA | 212 | 424 | T02 | WO-26-0195 | D-26-075 |   |
| Feb | 2026-02-24 | HYD-0405 | Filter, hydraulic return | B | 1 | EA | 96 | 96 | T02 | WO-26-0195 | D-26-075 |   |
| Feb | 2026-02-24 | GEN-0118 | Brush, generator slip ring | B | 6 | EA | 41 | 246 | T02 | WO-26-0195 | D-26-075 |   |
| Feb | 2026-02-24 | YAW-0712 | Pad, yaw brake | B | 2 | EA | 148 | 296 | T02 | WO-26-0195 | D-26-075 |   |
| Feb | 2026-02-25 | HYD-0440 | Hose assy, brake caliper | B | 1 | EA | 124 | 124 | T16 | WO-26-0199 | D-26-077 |   |
| Feb | 2026-02-28 |   | Consumables, month total | C | 1 | LOT | 588.15 | 588.15 | Site |   |   | Class C, net of returns |
| Mar | 2026-03-02 | CNV-5120 | Fuse, converter DC link | B | 2 | EA | 268 | 536 | T03 | WO-26-0212 | D-26-079 |   |
| Mar | 2026-03-02 | GEN-0118 | Brush, generator slip ring | B | 6 | EA | 41 | 246 | T17 | WO-26-0216 | D-26-080 |   |
| Mar | 2026-03-02 | GBX-1021 | Filter element, gearbox oil | B | 2 | EA | 212 | 424 | T18 | WO-26-0217 | D-26-081 |   |
| Mar | 2026-03-04 | GBX-1021 | Filter element, gearbox oil | B | 2 | EA | 212 | 424 | T05 | WO-26-0222 | D-26-083 |   |
| Mar | 2026-03-04 | HYD-0405 | Filter, hydraulic return | B | 1 | EA | 96 | 96 | T05 | WO-26-0222 | D-26-083 |   |
| Mar | 2026-03-04 | GEN-0118 | Brush, generator slip ring | B | 6 | EA | 41 | 246 | T05 | WO-26-0222 | D-26-083 |   |
| Mar | 2026-03-04 | YAW-0712 | Pad, yaw brake | B | 2 | EA | 148 | 296 | T05 | WO-26-0222 | D-26-083 |   |
| Mar | 2026-03-08 | PIT-0140 | Battery set, pitch backup, 1 blade | A | 3 | SET | 1240 | 3720 | T09 | WO-26-0236 | D-26-086 |   |
| Mar | 2026-03-18 | GBX-1021 | Filter element, gearbox oil | B | 2 | EA | 212 | 424 | T06 | WO-26-0270 | D-26-108 |   |
| Mar | 2026-03-18 | HYD-0405 | Filter, hydraulic return | B | 1 | EA | 96 | 96 | T06 | WO-26-0270 | D-26-108 |   |
| Mar | 2026-03-18 | GEN-0118 | Brush, generator slip ring | B | 6 | EA | 41 | 246 | T06 | WO-26-0270 | D-26-108 |   |
| Mar | 2026-03-18 | YAW-0712 | Pad, yaw brake | B | 2 | EA | 148 | 296 | T06 | WO-26-0270 | D-26-108 |   |
| Mar | 2026-03-19 | GBX-1021 | Filter element, gearbox oil | B | 2 | EA | 212 | 424 | T17 | WO-26-0273 | D-26-111 |   |
| Mar | 2026-03-27 | SUB-0515 | SF6 density monitor | B | 1 | EA | 1240 | 1240 | 52-M | WO-26-0295 | S-26-006 |   |
| Mar | 2026-03-31 |   | Consumables, month total | C | 1 | LOT | 701.3 | 701.3 | Site |   |   | Class C, net of returns |

**Sheet: Substation events**

| Substation events 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All times PST. OPS-04 section 6. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Event ID | Month | Start (PST) | End (PST) | Hours | Equipment | Type | Relay / alarm | Breaker trips | Turbines affected | Turbine-hours | Lost MWh | Turbine event IDs | Cause and action | Work order | Status |
| S-26-001 | Jan | 2026-01-06 03:18 | 2026-01-06 06:38 | 3.34 | 52-F1 | Trip | 51P | 1 | 10 | 35.17 | 0.4 | D-26-004 to D-26-013 | Phase contact at riser pole by raptor. Circuit patrolled, bird guards fitted. | WO-26-0049 | Closed |
| S-26-002 | Jan | 2026-01-22 14:05 | 2026-01-22 16:20 | 2.24 | BC-1 | Alarm | 125 Vdc charger fail | 0 | 0 | 0 | 0 |   | Charger input breaker found tripped, reset. No repeat. | WO-26-0082 | Closed |
| S-26-003 | Feb | 2026-02-17 13:06 | 2026-02-17 17:38 | 4.54 | 115 kV line | Grid disturbance | 27P | 0 | 19 | 89.61 | 81.42 | D-26-042 to D-26-060 | PG&amp;E line outage in wind storm. Restored by PG&amp;E. T09 already down. |   | Closed |
| S-26-004 | Feb | 2026-02-22 08:44 | 2026-02-23 10:16 | 25.54 | MPT-1 LTC | Alarm | LTC motor drive fail | 0 | 0 | 0 | 0 |   | Motor contactor failed, replaced. Tap held at 8. | WO-26-0190 | Closed |
| S-26-005 | Mar | 2026-03-11 02:47 | 2026-03-11 02:47 | 0 | 115 kV line | Grid disturbance | 27P | 0 | 8 | 3.92 | 0.72 | D-26-089 to D-26-096 | Voltage sag, 0.2 s, PG&amp;E line fault. No breaker operation. |   | Closed |
| S-26-006 | Mar | 2026-03-26 09:12 | 2026-03-27 11:03 | 25.84 | 52-M | Alarm | SF6 gas low | 0 | 0 | 0 | 0 |   | Density monitor failed. Gas pressure normal by gauge. Monitor replaced. | WO-26-0295 | Closed |

**Sheet: Monthly notes**

| Monthly notes 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| OPS-04 section 7. |   |   |   |   |   |   |   |
| Note | Month | Subject | Note text | Work order | Owner | Status | Closed |
| N-26-01 | Jan | T19 open at month end | Converter auxiliary transformer failed Jan 28. Replacement due on site Feb 3. Turbine availability for January also below 95% for this reason. | WO-26-0103 | Gary Ray | Closed | 2026-02-03 |
| N-26-02 | Jan | T16 performance index low | Performance index 0.926. Leading-edge wear suspected. Rope inspection Mar 24 (WO-26-0290) found erosion on all three blades. Repair planned for June. | WO-26-0290 | Joseph Hart | Open |   |
| N-26-03 | Feb | T16 availability below 95% | Turbine availability 87.1%. Pitch encoder drift Feb 12 to 14 and failed pitch battery set Feb 18 to 20. Batteries on T14 and T18 tested the same week, no concerns. | WO-26-0176 | Gary Ray | Closed | 2026-02-27 |
| N-26-04 | Feb | T09 availability below 95% | Turbine availability 94.1%. DC link capacitor bank failed Feb 16. Replaced Feb 18. | WO-26-0166 | Gary Ray | Closed | 2026-02-18 |
| N-26-05 | Feb | T19 availability below 95% | Turbine availability 89.3%. Carried from January, converter auxiliary transformer. | WO-26-0103 | Gary Ray | Closed | 2026-02-03 |
| N-26-06 | Feb | SCADA gap filled, T02 | Hourly readings blank for 5 h on Feb 8, turbine running. Filled with F1 average, 2.6 MWh. |   | Keisha Pena | Closed | 2026-02-09 |
| N-26-07 | Mar | T14 open at month end | Down from Mar 27 on generator bearing temperature. Bearing replacement under way. Turbine availability for March 85.1%, below 95%. | WO-26-0298 | Gary Ray | Open |   |
| N-26-08 | Mar | T17 availability below 95% | Turbine availability 92.4%. Slip ring brushes Mar 2 to 3 and hub slip ring contamination Mar 23 to 24. | WO-26-0287 | Jeremy Lopez | Closed | 2026-03-24 |
| N-26-09 | Mar | T10 wind sensor reading low | Nacelle wind speed reads about 1 m/s below M1. New sensor on order, replacement planned for April. | WO-26-0347 | Jeremy Lopez | Open |   |
| N-26-10 | Mar | Annual substation outage | Clearance TRW-C-26-04 agreed with PG&amp;E for Apr 22. Whole site off for about 6 h. | WO-26-0344 | Margaret Abebe | Open |   |

**Sheet: Reference**

| Reference |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Turbine and circuit list, SCADA codes, power curve. |   |   |   |   |   |   |   |   |
| Turbine | Circuit | Rating kW | SCADA code | Description | Default category | Default system | Wind speed m/s | Power kW |
| T01 | F1 | 2300 | 1001 | Standby - wind below cut-in | (information) | - | 0 | 0 |
| T02 | F1 | 2300 | 1105 | Anemometer / wind sensor fault | FO | Controls | 3 | 0 |
| T03 | F1 | 2300 | 1402 | Vibration switch tripped | FO | Controls | 3.5 | 38 |
| T04 | F1 | 2300 | 2105 | Pitch angle deviation | FO | Pitch | 4 | 98 |
| T05 | F1 | 2300 | 2210 | Pitch battery voltage low | FO | Pitch | 4.5 | 149 |
| T06 | F1 | 2300 | 2215 | Pitch heartbeat lost | FO | Pitch | 5 | 211 |
| T07 | F1 | 2300 | 2301 | Yaw runaway / yaw error | FO | Yaw | 5.5 | 286 |
| T08 | F1 | 2300 | 2310 | Cable untwist in progress | (short stop) | Yaw | 6 | 376 |
| T09 | F1 | 2300 | 3301 | Gearbox oil pressure low | FO | Gearbox | 6.5 | 484 |
| T10 | F1 | 2300 | 3305 | Gearbox oil temp high - power limited | (warning) | Gearbox | 7 | 608 |
| T11 | F2 | 2300 | 3310 | Gearbox oil particle count high | FO | Gearbox | 7.5 | 752 |
| T12 | F2 | 2300 | 4103 | Generator bearing temp high | FO | Generator | 8 | 914 |
| T13 | F2 | 2300 | 4110 | Generator slip ring / brush wear | FO | Generator | 8.5 | 1104 |
| T14 | F2 | 2300 | 5107 | Converter coolant flow low | FO | Converter | 9 | 1312 |
| T15 | F2 | 2300 | 5110 | Converter DC link fault | FO | Converter | 9.5 | 1548 |
| T16 | F2 | 2300 | 5204 | Hydraulic pressure low | FO | Hydraulic | 10 | 1784 |
| T17 | F2 | 2300 | 6001 | Grid loss | BOP or GRID, per SOE | Collector / Substation / Utility | 10.5 | 1996 |
| T18 | F2 | 2300 | 6012 | Grid undervoltage | GRID | Utility | 11 | 2164 |
| T19 | F2 | 2300 | 8000 | Manual stop - local | per site log | per site log | 11.5 | 2243 |
| T20 | F2 | 2300 | 8100 | Remote stop - operator | per site log | per site log | 12 | 2284 |
|   |   |   | 8200 | External active power stop | CURT | Market | 12.5 | 2295 |
|   |   |   | 9001 | SCADA communication fault | (warning) | - | 13 | 2299 |
|   |   |   |   |   |   |   | 13.5 | 2300 |
|   |   |   |   |   |   |   | 14 | 2300 |
|   |   |   |   |   |   |   | 25 | 2300 |

## TRW\_SCADA\_hourly\_2026-04.csv

[Open the file](inputs/TRW_SCADA_hourly_2026-04.csv) · CSV table, 75 KB

| HourBeginning\_PST | M1\_WS80\_mps | T01\_kWh | T02\_kWh | T03\_kWh | T04\_kWh | T05\_kWh | T06\_kWh | T07\_kWh | T08\_kWh | T09\_kWh | T10\_kWh | T11\_kWh | T12\_kWh | T13\_kWh | T14\_kWh |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-04-01 00:00 | 7.8 | 770 | 740 | 851 | 823 | 824 | 787 | 799 | 811 | 760 | 836 | 799 | 769 | 852 | 0 |
| 2026-04-01 01:00 | 8.6 | 1084 | 1067 | 1121 | 1079 | 1180 | 1119 | 1040 | 1176 | 1184 | 1117 | 1095 | 1182 | 1077 | 0 |
| 2026-04-01 02:00 | 8.3 | 978 | 977 | 970 | 1031 | 968 | 991 | 946 | 889 | 849 | 1013 | 920 | 996 | 978 | 0 |
| 2026-04-01 03:00 | 8.1 | 1029 | 1119 | 920 | 1043 | 929 | 928 | 1090 | 1078 | 1063 | 973 | 990 | 1053 | 1035 | 0 |
| 2026-04-01 04:00 | 7.1 | 658 | 696 | 713 | 654 | 737 | 601 | 688 | 681 | 753 | 622 | 606 | 643 | 630 | 0 |
| 2026-04-01 05:00 | 6.8 | 515 | 535 | 572 | 485 | 533 | 534 | 566 | 515 | 505 | 560 | 519 | 528 | 522 | 0 |
| 2026-04-01 06:00 | 7.2 | 650 | 646 | 642 | 565 | 676 | 626 | 657 | 764 | 662 | 625 | 619 | 591 | 626 | 0 |
| 2026-04-01 07:00 | 6.3 | 380 | 436 | 418 | 437 | 385 | 401 | 415 | 390 | 413 | 371 | 398 | 442 | 352 | 0 |
| 2026-04-01 08:00 | 6.4 | 481 | 437 | 462 | 482 | 464 | 484 | 442 | 543 | 435 | 492 | 499 | 497 | 500 | 0 |
| 2026-04-01 09:00 | 7.8 | 864 | 872 | 747 | 866 | 885 | 840 | 839 | 830 | 807 | 954 | 937 | 923 | 879 | 0 |
| 2026-04-01 10:00 | 7.9 | 926 | 836 | 992 | 834 | 843 | 768 | 908 | 929 | 848 | 779 | 862 | 883 | 878 | 0 |
| 2026-04-01 11:00 | 7.8 | 868 | 733 | 863 | 828 | 797 | 817 | 818 | 847 | 754 | 895 | 788 | 754 | 836 | 0 |
| 2026-04-01 12:00 | 7.8 | 918 | 817 | 935 | 845 | 799 | 836 | 883 | 848 | 803 | 867 | 886 | 884 | 866 | 0 |
| 2026-04-01 13:00 | 7.7 | 880 | 761 | 774 | 773 | 853 | 738 | 878 | 812 | 839 | 767 | 787 | 916 | 791 | 0 |
| 2026-04-01 14:00 | 8.5 | 1022 | 978 | 1230 | 1133 | 1065 | 1178 | 1081 | 1039 | 1117 | 1068 | 1079 | 1005 | 1074 | 0 |
| 2026-04-01 15:00 | 8.2 | 937 | 907 | 978 | 975 | 973 | 975 | 1064 | 960 | 1029 | 936 | 971 | 972 | 854 | 0 |
| 2026-04-01 16:00 | 9.4 | 1351 | 1289 | 1390 | 1353 | 1386 | 1348 | 1444 | 1331 | 1357 | 1436 | 1287 | 1394 | 1289 | 0 |
| 2026-04-01 17:00 | 10.4 | 1968 | 1946 | 1873 | 2005 | 2035 | 1921 | 2079 | 2003 | 1916 | 2028 | 1944 | 1959 | 2042 | 0 |
| 2026-04-01 18:00 | 10.5 | 2031 | 1857 | 1932 | 1900 | 1948 | 1945 | 2010 | 1825 | 2056 | 1994 | 1871 | 1925 | 2115 | 0 |
| 2026-04-01 19:00 | 10.6 | 1862 | 1936 | 2103 | 2018 | 1888 | 1853 | 1862 | 1880 | 1870 | 1930 | 1833 | 1840 | 1887 | 0 |
| 2026-04-01 20:00 | 10.8 | 2129 | 2120 | 2080 | 2012 | 2111 | 2077 | 2058 | 2009 | 2046 | 2074 | 2113 | 2048 | 2064 | 0 |
| 2026-04-01 21:00 | 10.6 | 2050 | 1905 | 1952 | 2049 | 2114 | 1964 | 2035 | 1856 | 1944 | 2059 | 1917 | 2089 | 2027 | 0 |
| 2026-04-01 22:00 | 11.0 | 1899 | 1970 | 2021 | 2010 | 2027 | 1925 | 1948 | 1961 | 1978 | 1955 | 1893 | 1905 | 2006 | 0 |
| 2026-04-01 23:00 | 10.2 | 1887 | 2081 | 1814 | 1921 | 1862 | 1772 | 2007 | 1988 | 1932 | 1921 | 1659 | 1870 | 1849 | 0 |
| 2026-04-02 00:00 | 9.9 | 1602 | 1634 | 1572 | 1519 | 1681 | 1745 | 1713 | 1597 | 1477 | 1772 | 1835 | 1629 | 1764 | 0 |
| 2026-04-02 01:00 | 10.4 | 1862 | 2044 | 1978 | 1811 | 1973 | 1787 | 1886 | 1861 | 1891 | 1956 | 1896 | 1931 | 1902 | 0 |
| 2026-04-02 02:00 | 10.8 | 2067 | 2133 | 2098 | 1901 | 1969 | 2069 | 2140 | 2054 | 2011 | 1967 | 2032 | 2005 | 2121 | 0 |
| 2026-04-02 03:00 | 10.8 | 2062 | 1967 | 1940 | 1930 | 2045 | 1836 | 2088 | 2092 | 2027 | 1953 | 1881 | 2033 | 2114 | 0 |
| 2026-04-02 04:00 | 9.1 | 1413 | 1326 | 1263 | 1289 | 1381 | 1229 | 1405 | 1362 | 1308 | 1178 | 1415 | 1238 | 1186 | 0 |
| 2026-04-02 05:00 | 8.0 | 879 | 926 | 878 | 844 | 943 | 867 | 933 | 923 | 1011 | 925 | 755 | 848 | 916 | 0 |
| 2026-04-02 06:00 | 8.6 | 1251 | 1198 | 1219 | 1094 | 1067 | 1180 | 1173 | 1103 | 1150 | 1054 | 1079 | 1093 | 1006 | 0 |
| 2026-04-02 07:00 | 7.9 | 892 | 872 | 911 | 858 | 831 | 842 | 861 | 918 | 846 | 901 | 842 | 849 | 939 | 0 |
| 2026-04-02 08:00 | 8.3 | 938 | 1015 | 1027 | 1018 | 984 | 993 | 1030 | 874 | 1089 | 1049 | 926 | 943 | 1071 | 0 |
| 2026-04-02 09:00 | 7.9 | 826 | 917 | 866 | 759 | 738 | 872 | 891 | 815 | 837 | 955 | 865 | 864 | 876 | 0 |
| 2026-04-02 10:00 | 7.5 | 728 | 636 | 625 | 677 | 687 | 643 | 541 | 619 | 666 | 652 | 701 | 650 | 688 | 0 |
| 2026-04-02 11:00 | 6.8 | 496 | 552 | 538 | 535 | 549 | 525 | 560 | 556 | 528 | 530 | 547 | 485 | 498 | 0 |
| 2026-04-02 12:00 | 7.2 | 624 | 693 | 635 | 623 | 602 | 698 | 699 | 658 | 635 | 615 | 679 | 539 | 676 | 0 |
| 2026-04-02 13:00 | 6.2 | 385 | 400 | 402 | 381 | 382 | 355 | 422 | 382 | 441 | 418 | 416 | 358 | 432 | 0 |
| 2026-04-02 14:00 | 6.2 | 391 | 363 | 418 | 348 | 408 | 361 | 382 | 384 | 386 | 380 | 407 | 403 | 367 | 0 |
| 2026-04-02 15:00 | 7.3 | 596 | 599 | 680 | 530 | 621 | 580 | 623 | 658 | 642 | 642 | 664 | 615 | 573 | 0 |
| 2026-04-02 16:00 | 7.5 | 753 | 747 | 752 | 731 | 760 | 868 | 756 | 802 | 784 | 682 | 766 | 743 | 784 | 0 |
| 2026-04-02 17:00 | 7.7 | 721 | 762 | 731 | 754 | 886 | 760 | 767 | 789 | 764 | 780 | 700 | 816 | 863 | 0 |
| 2026-04-02 18:00 | 7.1 | 679 | 691 | 687 | 643 | 671 | 669 | 630 | 601 | 727 | 683 | 705 | 705 | 667 | 0 |
| 2026-04-02 19:00 | 7.0 | 608 | 572 | 609 | 586 | 631 | 547 | 669 | 604 | 588 | 646 | 589 | 580 | 612 | 0 |
| 2026-04-02 20:00 | 6.7 | 500 | 546 | 520 | 506 | 522 | 523 | 495 | 549 | 519 | 556 | 539 | 559 | 520 | 0 |
| 2026-04-02 21:00 | 6.7 | 600 | 574 | 511 | 528 | 606 | 571 | 544 | 582 | 516 | 559 | 527 | 600 | 563 | 0 |
| 2026-04-02 22:00 | 7.1 | 542 | 576 | 136 | 565 | 575 | 565 | 583 | 555 | 584 | 563 | 581 | 566 | 588 | 0 |
| 2026-04-02 23:00 | 7.3 | 687 | 743 | 0 | 639 | 745 | 712 | 733 | 682 | 702 | 724 | 653 | 658 | 716 | 0 |
| 2026-04-03 00:00 | 6.3 | 426 | 399 | 0 | 397 | 420 | 460 | 419 | 406 | 435 | 414 | 380 | 452 | 447 | 0 |
| 2026-04-03 01:00 | 4.6 | 170 | 172 | 0 | 166 | 177 | 156 | 165 | 163 | 162 | 171 | 177 | 147 | 155 | 0 |
| 2026-04-03 02:00 | 4.9 | 196 | 161 | 0 | 184 | 169 | 168 | 194 | 189 | 167 | 185 | 197 | 172 | 205 | 0 |
| 2026-04-03 03:00 | 4.3 | 114 | 128 | 0 | 114 | 143 | 128 | 137 | 129 | 125 | 121 | 123 | 121 | 123 | 0 |
| 2026-04-03 04:00 | 3.9 | 92 | 89 | 0 | 94 | 94 | 79 | 87 | 98 | 70 | 68 | 85 | 86 | 75 | 0 |
| 2026-04-03 05:00 | 3.5 | 31 | 50 | 0 | 40 | 45 | 45 | 57 | 43 | 46 | 52 | 30 | 54 | 44 | 0 |
| 2026-04-03 06:00 | 2.7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-04-03 07:00 | 3.4 | 22 | 30 | 0 | 31 | 31 | 33 | 41 | 30 | 25 | 38 | 38 | 26 | 18 | 0 |
| 2026-04-03 08:00 | 4.3 | 143 | 147 | 0 | 147 | 133 | 159 | 139 | 132 | 153 | 131 | 138 | 153 | 171 | 0 |
| 2026-04-03 09:00 | 4.7 | 161 | 146 | 21 | 165 | 175 | 160 | 152 | 191 | 178 | 164 | 163 | 156 | 167 | 0 |
| 2026-04-03 10:00 | 5.2 | 255 | 248 | 233 | 229 | 207 | 219 | 235 | 226 | 218 | 217 | 217 | 231 | 219 | 0 |

… (661 more rows and more columns in the original file)

## TRW\_SCADA\_status\_events\_2026-04.csv

[Open the file](inputs/TRW_SCADA_status_events_2026-04.csv) · CSV table, 21 KB

| Seq | Turbine | Start\_PST | End\_PST | Code | Description | Class | Reset |
|---|---|---|---|---|---|---|---|
| 418201 | T14 | 2026-03-27 09:40 | 2026-04-06 14:05 | 4103 | Generator bearing temp high | S | Local |
| 418202 | T06 | 2026-04-01 09:59 | 2026-04-01 10:07 | 2310 | Cable untwist in progress | S | Auto |
| 418203 | T02 | 2026-04-01 11:08 | 2026-04-01 11:18 | 2310 | Cable untwist in progress | S | Auto |
| 418204 | T20 | 2026-04-01 14:55 | 2026-04-01 18:05 | 1301 | Nacelle temp high | W | Auto |
| 418205 | T18 | 2026-04-01 23:05 | 2026-04-02 05:04 | 2108 | Pitch battery charge cycle overdue | W | Auto |
| 418206 | T02 | 2026-04-02 00:23 | 2026-04-02 01:44 | 4102 | Generator winding temp high | W | Auto |
| 418207 | T08 | 2026-04-02 05:23 | 2026-04-02 07:41 | 5102 | Converter cabinet temp high | W | Auto |
| 418208 | T06 | 2026-04-02 08:31 | 2026-04-02 08:46 | 3302 | Gearbox oil filter dP high | W | Auto |
| 418209 | T03 | 2026-04-02 22:14 | 2026-04-02 22:40 | 2210 | Pitch battery voltage low | S | Remote |
| 418210 | T03 | 2026-04-02 23:05 | 2026-04-03 09:52 | 2210 | Pitch battery voltage low | S | Local |
| 418211 | T03 | 2026-04-02 23:06 | 2026-04-03 09:40 | 2215 | Pitch heartbeat lost | S | Local |
| 418212 | T06 | 2026-04-03 11:02 | 2026-04-03 11:31 | 1105 | Anemometer / wind sensor fault | S | Auto |
| 418213 | T07 | 2026-04-03 11:36 | 2026-04-03 12:45 | 2306 | Yaw brake pressure low | W | Auto |
| 418214 | T15 | 2026-04-03 13:38 | 2026-04-03 13:47 | 3302 | Gearbox oil filter dP high | W | Auto |
| 418215 | T02 | 2026-04-03 16:08 | 2026-04-03 16:21 | 2108 | Pitch battery charge cycle overdue | W | Auto |
| 418216 | T16 | 2026-04-03 21:56 | 2026-04-03 22:09 | 2108 | Pitch battery charge cycle overdue | W | Auto |
| 418217 | T18 | 2026-04-04 03:48 | 2026-04-04 04:44 | 1301 | Nacelle temp high | W | Auto |
| 418218 | T08 | 2026-04-04 03:55 | 2026-04-04 04:14 | 4102 | Generator winding temp high | W | Auto |
| 418219 | T19 | 2026-04-04 07:18 | 2026-04-04 08:05 | 1301 | Nacelle temp high | W | Auto |
| 418220 | T10 | 2026-04-04 12:56 | 2026-04-04 13:14 | 2306 | Yaw brake pressure low | W | Auto |
| 418221 | T11 | 2026-04-04 13:22 | 2026-04-04 17:48 | 5107 | Converter coolant flow low | S | Local |
| 418222 | T02 | 2026-04-05 03:12 | 2026-04-05 03:38 | 2301 | Yaw runaway / yaw error | S | Remote |
| 418223 | T02 | 2026-04-05 04:21 | 2026-04-05 08:40 | 2301 | Yaw runaway / yaw error | S | Local |
| 418224 | T07 | 2026-04-05 09:51 | 2026-04-05 09:54 | 1105 | Anemometer / wind sensor fault | S | Auto |
| 418225 | T01 | 2026-04-05 21:59 | 2026-04-05 22:20 | 3302 | Gearbox oil filter dP high | W | Auto |
| 418226 | T18 | 2026-04-05 23:44 | 2026-04-06 00:07 | 5102 | Converter cabinet temp high | W | Auto |
| 418227 | T07 | 2026-04-06 02:13 | 2026-04-06 02:27 | 5102 | Converter cabinet temp high | W | Auto |
| 418228 | T19 | 2026-04-06 06:02 | 2026-04-06 17:18 | 1001 | Standby - wind below cut-in | I | Auto |
| 418229 | T03 | 2026-04-06 06:03 | 2026-04-06 17:06 | 1001 | Standby - wind below cut-in | I | Auto |
| 418230 | T04 | 2026-04-06 06:03 | 2026-04-06 17:01 | 1001 | Standby - wind below cut-in | I | Auto |
| 418231 | T02 | 2026-04-06 06:05 | 2026-04-06 17:18 | 1001 | Standby - wind below cut-in | I | Auto |
| 418232 | T11 | 2026-04-06 06:05 | 2026-04-06 17:14 | 1001 | Standby - wind below cut-in | I | Auto |
| 418233 | T17 | 2026-04-06 06:05 | 2026-04-06 17:18 | 1001 | Standby - wind below cut-in | I | Auto |
| 418234 | T05 | 2026-04-06 06:07 | 2026-04-06 17:00 | 1001 | Standby - wind below cut-in | I | Auto |
| 418235 | T08 | 2026-04-06 06:08 | 2026-04-06 17:14 | 1001 | Standby - wind below cut-in | I | Auto |
| 418236 | T10 | 2026-04-06 06:08 | 2026-04-06 17:02 | 1001 | Standby - wind below cut-in | I | Auto |
| 418237 | T20 | 2026-04-06 06:08 | 2026-04-06 17:18 | 1001 | Standby - wind below cut-in | I | Auto |
| 418238 | T07 | 2026-04-06 06:09 | 2026-04-06 17:09 | 1001 | Standby - wind below cut-in | I | Auto |
| 418239 | T13 | 2026-04-06 06:09 | 2026-04-06 17:06 | 1001 | Standby - wind below cut-in | I | Auto |
| 418240 | T01 | 2026-04-06 06:11 | 2026-04-06 17:06 | 1001 | Standby - wind below cut-in | I | Auto |
| 418241 | T09 | 2026-04-06 06:16 | 2026-04-06 17:11 | 1001 | Standby - wind below cut-in | I | Auto |
| 418242 | T12 | 2026-04-06 06:17 | 2026-04-06 17:12 | 1001 | Standby - wind below cut-in | I | Auto |
| 418243 | T16 | 2026-04-06 06:18 | 2026-04-06 17:13 | 1001 | Standby - wind below cut-in | I | Auto |
| 418244 | T15 | 2026-04-06 06:21 | 2026-04-06 17:20 | 1001 | Standby - wind below cut-in | I | Auto |
| 418245 | T18 | 2026-04-06 06:21 | 2026-04-06 17:03 | 1001 | Standby - wind below cut-in | I | Auto |
| 418246 | T06 | 2026-04-06 06:22 | 2026-04-06 17:13 | 1001 | Standby - wind below cut-in | I | Auto |
| 418247 | T04 | 2026-04-06 10:18 | 2026-04-06 10:59 | 1301 | Nacelle temp high | W | Auto |
| 418248 | T17 | 2026-04-06 12:59 | 2026-04-06 13:40 | 2108 | Pitch battery charge cycle overdue | W | Auto |
| 418249 | T14 | 2026-04-06 14:40 | 2026-04-06 15:20 | 8000 | Manual stop - local | S | Local |
| 418250 | T02 | 2026-04-07 06:13 | 2026-04-07 06:58 | 5102 | Converter cabinet temp high | W | Auto |
| 418251 | T07 | 2026-04-07 07:05 | 2026-04-07 15:40 | 8000 | Manual stop - local | S | Local |
| 418252 | T13 | 2026-04-07 08:29 | 2026-04-07 09:20 | 1301 | Nacelle temp high | W | Auto |
| 418253 | T15 | 2026-04-07 13:59 | 2026-04-07 14:11 | 5102 | Converter cabinet temp high | W | Auto |
| 418254 | T15 | 2026-04-07 16:17 | 2026-04-07 16:26 | 2306 | Yaw brake pressure low | W | Auto |
| 418255 | T07 | 2026-04-08 07:10 | 2026-04-08 11:30 | 8000 | Manual stop - local | S | Local |
| 418256 | T07 | 2026-04-08 11:52 | 2026-04-08 14:20 | 8000 | Manual stop - local | S | Local |
| 418257 | T19 | 2026-04-08 15:29 | 2026-04-08 15:36 | 2306 | Yaw brake pressure low | W | Auto |
| 418258 | T16 | 2026-04-08 15:34 | 2026-04-08 15:40 | 2215 | Pitch heartbeat lost | S | Auto |
| 418259 | T12 | 2026-04-09 19:57 | 2026-04-09 20:18 | 1301 | Nacelle temp high | W | Auto |

… (197 more rows in the original file)

## TRW\_Site\_Daily\_Log\_2026-04.docx

[Open the file](inputs/TRW_Site_Daily_Log_2026-04.docx) · Word document, 39 KB

**Toland Ridge Wind Project - Site Daily Log**

April 2026 Kept by: Joseph Hart, Site Supervisor All times are wall clock (PDT)

JH Joseph Hart, GR Gary Ray, JL Jeremy Lopez, MA Margaret Abebe (HV), VL Virginia Lee (storeroom). SF desk = San Francisco operations desk. RTS = returned to service. WO numbers are WO-26-xxxx. Wind in mph at site office, morning reading.

[TABLE]

## TRW\_Storeroom\_Transactions\_2026-04.xlsx

[Open the file](inputs/TRW_Storeroom_Transactions_2026-04.xlsx) · Excel workbook, 10 KB

**Sheet: Apr 2026**

| Toland Ridge storeroom - transactions, April 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ISS issue   RTN unused, back to stock   COR repairable core turned in   RCV receipt   ADJ count adjustment |   |   |   |   |   |   |   |   |   |   |   |   |
| Txn no. | Date | Type | Part no. | Description | Class | Qty | UoM | Unit cost | Work order | Location | By | Remarks |
| TS-20871 | 2026-04-01 | ISS | GEN-6330 | Bearing, generator DE, insulated | A | 1 | EA | 4860 | WO-26-0298 | T14 | GR |   |
| TS-20872 | 2026-04-01 | ISS | GEN-6324 | Bearing, generator NDE, insulated | A | 1 | EA | 3940 | WO-26-0298 | T14 | GR |   |
| TS-20873 | 2026-04-01 | ISS | CON-0010 | Grease cartridge, main bearing | C | 4 | EA | 18.75 | WO-26-0298 | T14 | GR |   |
| TS-20874 | 2026-04-01 | ISS | PPE-0100 | Gloves, cut level 5 | C | 6 | PR | 11.2 |   | SITE | JH | Crew issue |
| TS-20875 | 2026-04-02 | RCV | GBX-1021 | Filter element, gearbox oil | B | 6 | EA | 212 |   |   | VL | PO 26-1184 |
| TS-20876 | 2026-04-03 | ISS | PIT-0140 | Battery set, pitch backup, 1 blade | A | 3 | SET | 1240 | WO-26-0352 | T03 | JL |   |
| TS-20877 | 2026-04-03 | RTN | PIT-0140 | Battery set, pitch backup, 1 blade | A | 1 | SET | 1240 | WO-26-0352 | T03 | JL | Set A tested good |
| TS-20878 | 2026-04-04 | ISS | CNV-3300 | Pump, converter coolant | A | 1 | EA | 1915 | WO-26-0355 | T11 | JL | On-call, logged Monday |
| TS-20879 | 2026-04-04 | ISS | CNV-3312 | Coolant, glycol premix | C | 5 | GAL | 14.5 | WO-26-0355 | T11 | JL | On-call, logged Monday |
| TS-20880 | 2026-04-06 | ISS | GEN-2210 | Shim kit, generator coupling | B | 1 | KIT | 385 | WO-26-0298 | T14 | GR |   |
| TS-20881 | 2026-04-06 | COR | CNV-3300 | Pump, converter coolant | A | 1 | EA | 1915 | WO-26-0355 | T11 | JL | Core for rebuild |
| TS-20882 | 2026-04-07 | ISS | GBX-1021 | Filter element, gearbox oil | B | 2 | EA | 212 | WO-26-0340 | T07 | GR |   |
| TS-20883 | 2026-04-07 | ISS | HYD-0405 | Filter, hydraulic return | B | 1 | EA | 96 | WO-26-0340 | T07 | GR |   |
| TS-20884 | 2026-04-07 | ISS | GEN-0118 | Brush, generator slip ring | B | 6 | EA | 41 | WO-26-0340 | T07 | GR |   |
| TS-20885 | 2026-04-07 | ISS | YAW-0712 | Pad, yaw brake | B | 4 | EA | 148 | WO-26-0340 | T07 | GR |   |
| TS-20886 | 2026-04-07 | ISS | CON-0010 | Grease cartridge, main bearing | C | 12 | EA | 18.75 | WO-26-0340 | T07 | GR |   |
| TS-20887 | 2026-04-07 | ISS | CON-0022 | Wipes and absorbent pack | C | 2 | PK | 32 | WO-26-0340 | T07 | GR |   |
| TS-20888 | 2026-04-08 | RTN | YAW-0712 | Pad, yaw brake | B | 2 | EA | 148 | WO-26-0340 | T07 | GR | Not needed |
| TS-20889 | 2026-04-09 | RCV | PIT-0140 | Battery set, pitch backup, 1 blade | A | 2 | SET | 1240 |   |   | VL | PO 26-1190 |
| TS-20890 | 2026-04-09 | RCV | CON-0010 | Grease cartridge, main bearing | C | 48 | EA | 18.75 |   |   | VL | PO 26-1191 |
| TS-20891 | 2026-04-10 | ISS | COL-3510 | Termination kit, 34.5 kV cold shrink | B | 3 | EA | 428 | WO-26-0366 | F2 / T16 padmount | MA |   |
| TS-20892 | 2026-04-10 | ISS | COL-3544 | Arrester, elbow, 27 kV MCOV | B | 3 | EA | 310 | WO-26-0366 | F2 / T16 padmount | MA |   |
| TS-20893 | 2026-04-10 | ISS | CON-0022 | Wipes and absorbent pack | C | 1 | PK | 32 | WO-26-0366 | F2 / T16 padmount | MA |   |
| TS-20894 | 2026-04-12 | ISS | CNV-5120 | Fuse, converter DC link | B | 2 | EA | 268 | WO-26-0369 | T18 | GR | On-call, logged Monday |
| TS-20895 | 2026-04-12 | ISS | CNV-5144 | IGBT power module | A | 1 | EA | 6420 | WO-26-0369 | T18 | GR | On-call, logged Monday |
| TS-20896 | 2026-04-13 | RTN | COL-3544 | Arrester, elbow, 27 kV MCOV | B | 2 | EA | 310 | WO-26-0366 | F2 / T16 padmount | MA | Unused |
| TS-20897 | 2026-04-13 | COR | CNV-5144 | IGBT power module | A | 1 | EA | 6420 | WO-26-0369 | T18 | GR | Core for rebuild |
| TS-20898 | 2026-04-14 | RCV | CTL-0105 | Wind sensor, ultrasonic | A | 1 | EA | 2780 |   |   | VL | PO 26-1172 |
| TS-20899 | 2026-04-15 | ISS | GBX-1021 | Filter element, gearbox oil | B | 2 | EA | 212 | WO-26-0341 | T08 | JL |   |
| TS-20900 | 2026-04-15 | ISS | HYD-0405 | Filter, hydraulic return | B | 1 | EA | 96 | WO-26-0341 | T08 | JL |   |
| TS-20901 | 2026-04-15 | ISS | GEN-0118 | Brush, generator slip ring | B | 6 | EA | 41 | WO-26-0341 | T08 | JL |   |
| TS-20902 | 2026-04-15 | ISS | YAW-0712 | Pad, yaw brake | B | 4 | EA | 148 | WO-26-0341 | T08 | JL |   |
| TS-20903 | 2026-04-15 | ISS | CON-0010 | Grease cartridge, main bearing | C | 12 | EA | 18.75 | WO-26-0341 | T08 | JL |   |
| TS-20904 | 2026-04-15 | ISS | CON-0022 | Wipes and absorbent pack | C | 2 | PK | 32 | WO-26-0341 | T08 | JL |   |
| TS-20905 | 2026-04-16 | ISS | HYD-0533 | Transducer, hydraulic pressure | B | 1 | EA | 355 | WO-26-0375 | T19 | JL |   |
| TS-20906 | 2026-04-16 | ISS | HYD-0600 | Hydraulic oil, ISO 32 | C | 3 | GAL | 21 | WO-26-0375 | T19 | JL |   |
| TS-20907 | 2026-04-16 | RTN | CON-0010 | Grease cartridge, main bearing | C | 2 | EA | 18.75 | WO-26-0341 | T08 | JL |   |
| TS-20908 | 2026-04-17 | RCV | SUB-0810 | Motor, transformer cooling fan | B | 1 | EA | 1160 |   |   | VL | PO 26-1203 |
| TS-20909 | 2026-04-17 | RCV | SUB-0905 | Fuse, capacitor, 34.5 kV | B | 4 | EA | 245 |   |   | VL | PO 26-1203 |
| TS-20910 | 2026-04-18 | ISS | CTL-0220 | Sensor, nacelle vibration | B | 1 | EA | 540 | WO-26-0378 |   | GR | On-call, logged Monday |
| TS-20911 | 2026-04-20 | ISS | CTL-0105 | Wind sensor, ultrasonic | A | 1 | EA | 2780 | WO-26-0347 | T10 | JL |   |
| TS-20912 | 2026-04-22 | ISS | SUB-0810 | Motor, transformer cooling fan | B | 1 | EA | 1160 | WO-26-0359 | MPT-1 | MA |   |
| TS-20913 | 2026-04-22 | ISS | SUB-0905 | Fuse, capacitor, 34.5 kV | B | 2 | EA | 245 | WO-26-0380 | Cap bank C1 | MA |   |
| TS-20914 | 2026-04-22 | ISS | SUB-0912 | Capacitor can, 300 kvar | A | 1 | EA | 1890 | WO-26-0380 | Cap bank C1 | MA |   |
| TS-20915 | 2026-04-22 | ISS | CON-0075 | DGA syringe and bottle kit | C | 2 | KIT | 46 | WO-26-0344 | MPT-1 | MA |   |
| TS-20916 | 2026-04-22 | ISS | GBX-1210 | Motor, gearbox oil pump | A | 1 | EA | 7350 | WO-26-0383 | T05 | GR |   |
| TS-20917 | 2026-04-22 | ISS | GBX-1218 | Seal kit, oil pump suction | B | 1 | KIT | 190 | WO-26-0383 | T05 | GR |   |
| TS-20918 | 2026-04-22 | ISS | GBX-1300 | Gear oil, synthetic ISO 320 | C | 15 | GAL | 38.5 | WO-26-0383 | T05 | GR |   |
| TS-20919 | 2026-04-23 | RTN | GBX-1300 | Gear oil, synthetic ISO 320 | C | 5 | GAL | 38.5 | WO-26-0383 | T05 | GR | Unopened pail |
| TS-20920 | 2026-04-23 | COR | GBX-1210 | Motor, gearbox oil pump | A | 1 | EA | 7350 | WO-26-0383 | T05 | GR | Core for rebuild |
| TS-20921 | 2026-04-23 | ISS | CTL-0864 | Obstruction light, FAA L-864 LED | A | 1 | EA | 1980 | WO-26-0386 | T01 | JL |   |
| TS-20922 | 2026-04-24 | ISS | GBX-1405 | Valve, thermostatic, oil cooler | B | 1 | EA | 430 | WO-26-0372 | T09 | GR |   |
| TS-20923 | 2026-04-24 | ISS | CON-0031 | Degreaser concentrate | C | 4 | GAL | 27 | WO-26-0372 | T09 | GR |   |
| TS-20924 | 2026-04-27 | ISS | SUB-0660 | Rectifier card, 125 Vdc charger | B | 1 | EA | 870 | WO-26-0391 | BC-1 | MA |   |
| TS-20925 | 2026-04-28 | ISS | YAW-0760 | Motor, yaw drive | A | 1 | EA | 3260 | WO-26-0349 | T17 | JL |   |
| TS-20926 | 2026-04-28 | RCV | GEN-0118 | Brush, generator slip ring | B | 24 | EA | 41 |   |   | VL | PO 26-1215 |
| TS-20927 | 2026-04-30 | ISS | GBX-1510 | Sensor, oil particle counter | B | 1 | EA | 1125 | WO-26-0394 | T12 | GR |   |

… (2 more rows in the original file)

## TRW\_revenue\_meter\_daily\_2026-04.csv

[Open the file](inputs/TRW_revenue_meter_daily_2026-04.csv) · CSV table, 1 KB

| Meter | TRW-REV-01 (115 kV) |   |   |
|---|---|---|---|
| Day basis | PST hour ending 01-24 |   |   |
| Units | MWh |   |   |
| Date | Delivered | Received | Quality |
| 2026-04-01 | 518.356 | 0.546 | Actual |
| 2026-04-02 | 405.710 | 0.889 | Actual |
| 2026-04-03 | 315.674 | 1.356 | Actual |
| 2026-04-04 | 783.636 | 1.065 | Actual |
| 2026-04-05 | 456.160 | 0.487 | Actual |
| 2026-04-06 | 70.111 | 1.261 | Actual |
| 2026-04-07 | 262.978 | 0.985 | Actual |
| 2026-04-08 | 409.582 | 0.823 | Actual |
| 2026-04-09 | 627.253 | 0.547 | Actual |
| 2026-04-10 | 579.181 | 0.696 | Actual |
| 2026-04-11 | 554.233 | 1.335 | Actual |
| 2026-04-12 | 701.879 | 0.501 | Actual |
| 2026-04-13 | 208.174 | 1.293 | Actual |
| 2026-04-14 | 813.668 | 1.079 | Actual |
| 2026-04-15 | 672.715 | 0.727 | Actual |
| 2026-04-16 | 543.661 | 0.543 | Actual |
| 2026-04-17 | 431.500 | 0.948 | Actual |
| 2026-04-18 | 373.669 | 0.793 | Actual |
| 2026-04-19 | 209.033 | 1.305 | Actual |
| 2026-04-20 | 408.217 | 0.934 | Actual |
| 2026-04-21 | 315.142 | 0.462 | Actual |
| 2026-04-22 | 397.294 | 1.047 | Actual |
| 2026-04-23 | 317.638 | 1.333 | Actual |
| 2026-04-24 | 119.332 | 1.134 | Actual |
| 2026-04-25 | 165.507 | 1.337 | Actual |
| 2026-04-26 | 431.130 | 1.056 | Actual |
| 2026-04-27 | 604.611 | 1.040 | Actual |
| 2026-04-28 | 576.565 | 0.709 | Actual |
| 2026-04-29 | 428.035 | 0.954 | Actual |
| 2026-04-30 | 453.090 | 0.777 | Actual |

## TRW\_substation\_SOE\_2026-04.csv

[Open the file](inputs/TRW_substation_SOE_2026-04.csv) · CSV table, 26 KB

| # Toland Ridge Wind - 34.5/115 kV collector substation - sequence of events export |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Source: SEL-3530 RTAC   Time base: UTC (IRIG-B)   Range: 2026-04-01 08:00:00 to 2026-05-01 08:00:00 UTC |   |   |   |   |   |   |
| Seq | Timestamp\_UTC | Device | Point | Type | State | Detail |
| 77310 | 2026-04-01 09:21:58.853 | MPT-1 | LTC operation | OP | RAISE | Tap 10 |
| 77311 | 2026-04-01 15:19:58.000 | CTRL-HSE | Door | STS | OPEN |   |
| 77312 | 2026-04-01 15:20:59.000 | CTRL-HSE | Door | STS | CLOSED |   |
| 77313 | 2026-04-01 16:31:00.131 | 52-C1 | Breaker position | OP | CLOSED | RTAC AUTO VAR |
| 77314 | 2026-04-01 18:20:56.153 | MPT-1 | LTC operation | OP | LOWER | Tap 9 |
| 77315 | 2026-04-01 20:48:15.317 | BC-1 | 125 Vdc bus low | ALM | SET |   |
| 77316 | 2026-04-01 20:50:08.580 | BC-1 | 125 Vdc bus low | ALM | CLEAR |   |
| 77317 | 2026-04-02 01:01:44.945 | MPT-1 | LTC operation | OP | LOWER | Tap 8 |
| 77318 | 2026-04-02 02:02:51.452 | MPT-1 | LTC operation | OP | RAISE | Tap 9 |
| 77319 | 2026-04-02 04:08:22.684 | MPT-1 | LTC operation | OP | LOWER | Tap 8 |
| 77320 | 2026-04-02 06:38:47.373 | 52-C1 | Breaker position | OP | OPEN | RTAC AUTO VAR |
| 77321 | 2026-04-02 12:13:59.237 | MPT-1 | LTC operation | OP | RAISE | Tap 9 |
| 77322 | 2026-04-02 21:10:09.388 | MPT-1 | LTC operation | OP | RAISE | Tap 10 |
| 77323 | 2026-04-02 23:00:31.387 | MPT-1 | LTC operation | OP | LOWER | Tap 9 |
| 77324 | 2026-04-02 23:37:40.590 | MPT-1 | LTC operation | OP | RAISE | Tap 10 |
| 77325 | 2026-04-03 00:15:34.666 | MPT-1 | LTC operation | OP | RAISE | Tap 11 |
| 77326 | 2026-04-03 01:02:18.250 | MPT-1 | LTC operation | OP | LOWER | Tap 10 |
| 77327 | 2026-04-03 02:15:35.812 | MPT-1 | LTC operation | OP | RAISE | Tap 11 |
| 77328 | 2026-04-03 04:11:40.400 | MPT-1 | LTC operation | OP | LOWER | Tap 10 |
| 77329 | 2026-04-03 05:06:36.223 | MPT-1 | LTC operation | OP | RAISE | Tap 11 |
| 77330 | 2026-04-03 06:24:14.859 | 52-C1 | Breaker position | OP | CLOSED | RTAC AUTO VAR |
| 77331 | 2026-04-03 08:01:06.605 | MPT-1 | LTC operation | OP | LOWER | Tap 10 |
| 77332 | 2026-04-03 08:29:32.638 | MPT-1 | LTC operation | OP | LOWER | Tap 9 |
| 77333 | 2026-04-03 14:20:05.682 | MPT-1 | LTC operation | OP | RAISE | Tap 10 |
| 77334 | 2026-04-03 20:05:59.519 | MPT-1 | LTC operation | OP | RAISE | Tap 11 |
| 77335 | 2026-04-03 22:18:48.206 | MPT-1 | LTC operation | OP | RAISE | Tap 12 |
| 77336 | 2026-04-03 22:29:39.814 | 52-C1 | Breaker position | OP | OPEN | RTAC AUTO VAR |
| 77337 | 2026-04-04 04:47:34.144 | 52-C1 | Breaker position | OP | CLOSED | RTAC AUTO VAR |
| 77338 | 2026-04-04 08:12:17.097 | MPT-1 | LTC operation | OP | LOWER | Tap 11 |
| 77339 | 2026-04-04 08:47:53.017 | MPT-1 | LTC operation | OP | LOWER | Tap 10 |
| 77340 | 2026-04-04 12:02:43.922 | MPT-1 | LTC operation | OP | LOWER | Tap 9 |
| 77341 | 2026-04-04 13:09:28.683 | MPT-1 | LTC operation | OP | LOWER | Tap 8 |
| 77342 | 2026-04-04 13:20:25.964 | 52-C1 | Breaker position | OP | OPEN | RTAC AUTO VAR |
| 77343 | 2026-04-04 20:09:14.605 | MPT-1 | LTC operation | OP | RAISE | Tap 9 |
| 77344 | 2026-04-05 02:11:57.896 | MPT-1 | LTC operation | OP | RAISE | Tap 10 |
| 77345 | 2026-04-05 08:20:53.320 | MPT-1 | LTC operation | OP | LOWER | Tap 9 |
| 77346 | 2026-04-05 08:40:21.738 | MPT-1 | LTC operation | OP | RAISE | Tap 10 |
| 77347 | 2026-04-05 09:11:01.780 | MPT-1 | LTC operation | OP | RAISE | Tap 11 |
| 77348 | 2026-04-05 10:19:02.520 | MPT-1 | LTC operation | OP | RAISE | Tap 12 |
| 77349 | 2026-04-05 12:04:17.820 | MPT-1 | LTC operation | OP | LOWER | Tap 11 |
| 77350 | 2026-04-05 12:33:36.723 | MPT-1 | LTC operation | OP | LOWER | Tap 10 |
| 77351 | 2026-04-05 15:16:42.972 | MPT-1 | LTC operation | OP | LOWER | Tap 9 |
| 77352 | 2026-04-05 19:14:03.056 | MPT-1 | LTC operation | OP | LOWER | Tap 8 |
| 77353 | 2026-04-05 20:13:22.516 | SEL-3530 | IED comm fail | ALM | SET | SEL-587-T |
| 77354 | 2026-04-05 20:17:18.078 | SEL-3530 | IED comm fail | ALM | CLEAR |   |
| 77355 | 2026-04-05 23:03:25.731 | MPT-1 | LTC operation | OP | RAISE | Tap 9 |
| 77356 | 2026-04-06 01:07:19.488 | MPT-1 | LTC operation | OP | RAISE | Tap 10 |
| 77357 | 2026-04-06 02:00:45.304 | MPT-1 | LTC operation | OP | LOWER | Tap 9 |
| 77358 | 2026-04-06 02:28:49.647 | MPT-1 | LTC operation | OP | LOWER | Tap 8 |
| 77359 | 2026-04-06 03:00:40.397 | MPT-1 | LTC operation | OP | RAISE | Tap 9 |
| 77360 | 2026-04-06 03:35:39.407 | MPT-1 | LTC operation | OP | LOWER | Tap 8 |
| 77361 | 2026-04-06 04:02:13.977 | MPT-1 | LTC operation | OP | RAISE | Tap 9 |
| 77362 | 2026-04-06 06:19:16.245 | 52-C1 | Breaker position | OP | CLOSED | RTAC AUTO VAR |
| 77363 | 2026-04-06 07:00:04.996 | MPT-1 | LTC operation | OP | RAISE | Tap 10 |
| 77364 | 2026-04-06 10:07:04.098 | MPT-1 | LTC operation | OP | RAISE | Tap 11 |
| 77365 | 2026-04-06 11:20:05.693 | MPT-1 | LTC operation | OP | RAISE | Tap 12 |
| 77366 | 2026-04-06 12:08:15.094 | MPT-1 | LTC operation | OP | LOWER | Tap 11 |

… (326 more rows in the original file)
