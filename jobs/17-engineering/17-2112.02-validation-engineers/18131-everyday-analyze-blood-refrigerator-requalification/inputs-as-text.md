# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VP-2026-014\_WIR-03\_protocol.pdf

[Open the file](inputs/VP-2026-014_WIR-03_protocol.pdf) · PDF, 12 KB

```
--- page 1 of 4 ---
Bay Colony Blood Services
Validation Protocol
VP-2026-014  Rev 01
Effective 04/21/2026
Page 1 of 4
Requalification of Walk-In Refrigerator WIR-03 (Red Cell Storage)
Equipment
WIR-03, walk-in refrigerator, 24 ft x 14 ft x 8 ft 6 in, Component Laboratory, Boston. Asset 10-22873.
Service
Storage of Red Blood Cells at 1-6 °C (21 CFR 640.11; AABB Standards for Blood Banks and
Transfusion Services)
Protocol type
Operational / performance requalification after major repair
Related records
Change control CC-2026-058; Facilities work order WO-26-04117
Role
Name
Signed
Author, Validation Engineering
Christina Hoffman
04/16/2026
Facilities / Refrigeration
Brandon Hill
04/17/2026
Component Laboratory Operations
Alexis Richards
04/20/2026
Validation Engineering Manager
Margaret Drummond
04/20/2026
Quality Assurance
Cynthia Morris
04/21/2026
1. Purpose
To show that WIR-03 holds its storage locations and stored product within 1-6 °C in normal use, recovers after door
opening, and protects product during a power failure, following replacement of major components on refrigeration
Unit B.
2. Background
WIR-03 is cooled by two independent ceiling-hung units, A and B. One unit is lead at any time; lead rotates every 24
h. The other unit is idle and starts only as lag assist. On 04/02/2026 the Unit B evaporator coil, evaporator fan motors
and return-air sensor were replaced (WO-26-04117). Unit A was not worked on. The refrigerator was last qualified in
2023 (VP-2023-031), when all criteria were met. It has been out of service for blood storage since 04/01/2026.
3. Control settings
Parameter
Unit A
Unit B
Compressor cut-in, controller return-air reading
4.8 °C
4.8 °C
Compressor cut-out, controller return-air reading
3.0 °C
3.0 °C
Lag assist start / stop, on lead unit return-air reading
7.5 / 5.0 °C
7.5 / 5.0 °C
Defrost (lead unit only)
4 per day, ends on coil
temperature
4 per day, ends on coil
temperature
The controller shows and logs the return-air reading of both units (RA_A, RA_B) whether or not the unit is running.
The permanent monitoring probe, EMS point BOS.WIR03.TT-01, is independent of the controller. It sits in a glycerol
bottle on the island middle shelf. EMS alarm set points are 5.5 °C high and 1.5 °C low, at or beyond, with no delay.

--- page 2 of 4 ---
Bay Colony Blood Services
Validation Protocol
VP-2026-014  Rev 01
Effective 04/21/2026
Page 2 of 4
4. Logger locations
REAR WALL
FRONT WALL (to Component Lab corridor)
DOOR
UNIT A
evaporator
UNIT B
evaporator
discharge
discharge
L01/L02
L07/L08
L03/L04
L09/L10
L05/L06
L11/L12
L13/L14
L15
L16
P1
P2 / TT-01
P3
P4
LEFT RACK
RIGHT RACK
ISLAND
air
product
Figure 1. WIR-03 plan view, not to scale. The first number of each pair is the top shelf, the second the bottom shelf.
ID
Position
Type
L01 / L02
Left rack, front (door end), top / bottom
Air, storage
L03 / L04
Left rack, middle, top / bottom
Air, storage
L05 / L06
Left rack, rear, top / bottom. L05 is in line with the Unit A discharge.
Air, storage
L07 / L08
Right rack, front, top / bottom
Air, storage
L09 / L10
Right rack, middle, top / bottom
Air, storage
L11 / L12
Right rack, rear, top / bottom. L11 is in line with the Unit B discharge.
Air, storage
L13 / L14
Island, top / bottom
Air, storage
L15
Unit A return grille, within 5 cm of the controller return-air sensor
Air, reference only
L16
Unit B return grille, within 5 cm of the controller return-air sensor
Air, reference only
P1
Left rack, front, top shelf, next to L01
Simulated product
P2
Island, middle shelf, next to EMS probe TT-01
Simulated product
P3
Right rack, rear, top shelf, next to L11
Simulated product
P4
Left rack, rear, bottom shelf, next to L06
Simulated product
Simulated product is a 300 mL blood bag filled with 10% glycerol, with the logger tip in the fluid. L15 and L16 are
reference positions. They are not storage locations and have no acceptance limits.

--- page 3 of 4 ---
Bay Colony Blood Services
Validation Protocol
VP-2026-014  Rev 01
Effective 04/21/2026
Page 3 of 4
5. Tests
Test
Method
Interval
T1 Empty chamber
Racks empty, door closed, 24 h. Air loggers only.
5 min
T2 Loaded, routine use
Racks at about 80% of capacity. Door opened by Distribution staff as in normal
picking and restocking. 48 h, so that each unit leads for 24 h.
5 min
T3 Door open
Door held fully open for 10 min, then closed. Follow for at least 60 min from
opening.
1 min
T4 Power failure
Power to both units removed for 4 h, door kept closed. EMS stays on backup
power.
1 min
6. Treatment of data
6.1 Use readings from the start time to the end time of each test in the execution log, both included. Readings outside
those times are set-up or retrieval.
6.2 Corrected reading = raw reading + the logger's pre-study correction at 4 °C. Compare the corrected reading, to
two decimals, with the limit. Do not round first.
6.3 A warm excursion runs from the first corrected reading above 6.00 °C to the first reading back at or below 6.00
°C. A cold excursion is the same below 1.00 °C.
6.4 In T1 and T2, a warm air excursion is permitted if it lasts no more than 15 min and begins either while the door is
open or within 10 min after it closes, or during a defrost or within 10 min after it ends. List every permitted excursion
with its cause. There is no allowance for cold excursions, or for simulated product.
6.5 Recovery in T3 is the time from door closing to the first of ten consecutive readings at or below 6.00 °C, taken
separately at each storage location.
6.6 Hold time in T4 is the time from removal of power to the first simulated product reading above 6.00 °C.
6.7 For T1 and T2 report the minimum, maximum and mean at every location, and identify the warmest and coldest
storage locations.

--- page 4 of 4 ---
Bay Colony Blood Services
Validation Protocol
VP-2026-014  Rev 01
Effective 04/21/2026
Page 4 of 4
7. Acceptance criteria
No.
Applies to
Criterion
AC-1
Loggers
In the post-study check, every logger used in the study reads within ±0.30 °C of the
reference at 0, 4 and 8 °C after its pre-study correction is applied.
AC-2
T1 air, L01-L14
All corrected readings 1.00-6.00 °C, apart from permitted warm excursions (6.4).
AC-3
T2 air, L01-L14
All corrected readings 1.00-6.00 °C, apart from permitted warm excursions (6.4).
AC-4
T2 product, P1-P4
All corrected readings 1.00-6.00 °C.
AC-5
T2 air, L01-L14
Highest location mean minus lowest location mean is no more than 2.00 °C.
AC-6
T3
(a) Recovery within 20 min at every storage location. (b) P1-P4 stay within 1.00-6.00
°C from door opening to end of test.
AC-7
T4
Hold time at least 120 min.
AC-8
T4
EMS high alarm is raised before any simulated product reading exceeds 6.00 °C.
AC-9
T2, EMS probe TT-01
Mean absolute difference between TT-01 and P2 (corrected), paired at each 5 min
time, is no more than 0.50 °C.
WIR-03 is qualified for return to service only if AC-1 to AC-9 are all met. For any criterion not met, the data analysis
must identify when, where and under what operating conditions the failure occurred, and the probable cause as far as
the data support it.
8. Records used in the analysis
Logger exports (T1, T2, T3/T4), logger calibration workbook, execution log, controller event log, EMS export for
TT-01.
9. Abbreviations
EMS, environmental monitoring system. RA, return air. TT, temperature transmitter.
```

## VP-2026-014\_execution\_log.docx

[Open the file](inputs/VP-2026-014_execution_log.docx) · Word document, 38 KB

#### WIR-03 requalification: execution log

Executed by: Nathan Padilla (NP) Witnessed by: Randy Ortiz (RO)  
All times in this log are local time (EDT), 24 h clock.

##### Test times

| **Test**               | **Start**        | **End**          | **Data file**               | **Notes**                                                                            |
|------------------------|------------------|------------------|-----------------------------|--------------------------------------------------------------------------------------|
| T1 Empty chamber       | 04/29/2026 10:00 | 04/30/2026 10:00 | WIR-03_T1_empty.csv         | Door closed throughout.                                                              |
| T2 Loaded, routine use | 05/05/2026 08:00 | 05/07/2026 08:00 | WIR-03_T2_loaded.csv        | Load about 80%: 412 expired RBC units and 1,180 saline-filled bags in standard bins. |
| T3 Door open           | 05/07/2026 10:15 | 05/07/2026 11:30 | WIR-03_T3-T4_door_power.csv | Door opened 10:15, closed 10:25.                                                     |
| T4 Power failure       | 05/07/2026 12:30 | 05/07/2026 16:30 | WIR-03_T3-T4_door_power.csv | Both unit breakers off 12:30, on 16:30.                                              |

##### Logger placement

| **Position** | **Logger T1** | **Logger T2-T4** | **Position** | **Logger T1** | **Logger T2-T4** |
|--------------|---------------|------------------|--------------|---------------|------------------|
| L01          | VL-2103       | VL-2103          | L11          | VL-2117       | VL-2117          |
| L02          | VL-2104       | VL-2104          | L12          | VL-2118       | VL-2118          |
| L03          | VL-2106       | VL-2106          | L13          | VL-2119       | VL-2119          |
| L04          | VL-2107       | VL-2131          | L14          | VL-2121       | VL-2121          |
| L05          | VL-2109       | VL-2109          | L15          | VL-2122       | VL-2122          |
| L06          | VL-2110       | VL-2110          | L16          | VL-2124       | VL-2124          |
| L07          | VL-2111       | VL-2111          | P1           | not used      | VL-2126          |
| L08          | VL-2112       | VL-2112          | P2           | not used      | VL-2127          |
| L09          | VL-2114       | VL-2114          | P3           | not used      | VL-2128          |
| L10          | VL-2115       | VL-2115          | P4           | not used      | VL-2129          |

##### Daily entries

| **Date / time**   | **Entry**                                                                                                                                                                                                                           | **Initials** |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| 04/24 15:00       | Pre-study calibration of loggers finished. 22 loggers, including 2 spares.                                                                                                                                                          | NP           |
| 04/28 13:20       | Control settings for both units checked at the panel against protocol section 3. All match. Both units enabled, rotation on.                                                                                                        | NP / RO      |
| 04/28 13:35       | Controller clock does not change for daylight time. It reads 1 h behind local time (12:35 at 13:35). Left as found; the event log export carries controller time. Logger and EMS clocks checked against network time, within 1 min. | NP / RO      |
| 04/29 08:40       | Loggers placed for T1. Door open on and off until about 09:10.                                                                                                                                                                      | NP           |
| 04/30 10:12       | T1 loggers retrieved and downloaded.                                                                                                                                                                                                | NP           |
| 04/30 11:05       | VL-2107 (L04) shows low battery after download. T1 file complete. Replaced at L04 by spare VL-2131 from T2 on.                                                                                                                      | NP           |
| 05/04 08:00-15:00 | Chamber loaded. Simulated product and loggers placed per protocol section 4. Return grilles and discharge paths kept clear.                                                                                                         | NP / RO      |
| 05/05 06:50       | Logger positions rechecked before T2. All recording.                                                                                                                                                                                | NP           |
| 05/05-05/07       | Door used by Distribution day, evening and night shifts as normal. Door times are in the controller event log (DOOR OPEN / DOOR CLOSE).                                                                                             | RO           |
| 05/07 10:15       | T3. Door held open against the stop, strip curtain tied back. Closed 10:25.                                                                                                                                                         | NP / RO      |
| 05/07 12:30       | T4. Breakers off. Door sealed with tape. Breakers on at 16:30, both units restarted.                                                                                                                                                | NP / RO      |
| 05/08 08:10       | Loggers retrieved and downloaded. Controller and EMS exports pulled.                                                                                                                                                                | NP           |
| 05/08 14:10       | Post-study calibration check finished. VL-2107 checked after battery change.                                                                                                                                                        | NP           |
| 05/08 15:00       | Execution complete. Data passed to Validation Engineering for analysis.                                                                                                                                                             | NP / RO      |

## WIR-03\_EMS\_probe.csv

[Open the file](inputs/WIR-03_EMS_probe.csv) · CSV table, 108 KB

| Point | Timestamp (EDT) | Value\_degC | Alarm state |
|---|---|---|---|
| BOS.WIR03.TT-01 | 2026-04-29 06:00 | 3.6 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 06:05 | 3.7 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 06:10 | 3.7 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 06:15 | 3.8 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 06:20 | 3.9 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 06:25 | 4.0 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 06:30 | 4.1 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 06:35 | 4.1 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 06:40 | 4.0 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 06:45 | 4.0 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 06:50 | 3.9 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 06:55 | 3.9 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 07:00 | 4.0 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 07:05 | 4.0 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 07:10 | 4.1 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 07:15 | 4.2 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 07:20 | 4.2 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 07:25 | 4.3 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 07:30 | 4.2 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 07:35 | 4.1 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 07:40 | 4.0 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 07:45 | 4.0 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 07:50 | 4.1 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 07:55 | 4.2 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 08:00 | 4.2 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 08:05 | 4.3 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 08:10 | 4.3 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 08:15 | 4.3 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 08:20 | 4.1 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 08:25 | 4.2 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 08:30 | 4.1 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 08:35 | 4.2 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 08:40 | 4.1 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 08:45 | 4.3 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 08:50 | 4.6 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 08:55 | 5.0 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 09:00 | 5.1 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 09:05 | 5.2 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 09:10 | 5.3 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 09:15 | 5.6 | HIGH ALARM |
| BOS.WIR03.TT-01 | 2026-04-29 09:20 | 5.8 | HIGH ALARM |
| BOS.WIR03.TT-01 | 2026-04-29 09:25 | 5.9 | HIGH ALARM |
| BOS.WIR03.TT-01 | 2026-04-29 09:30 | 5.9 | HIGH ALARM |
| BOS.WIR03.TT-01 | 2026-04-29 09:35 | 6.0 | HIGH ALARM |
| BOS.WIR03.TT-01 | 2026-04-29 09:40 | 5.8 | HIGH ALARM |
| BOS.WIR03.TT-01 | 2026-04-29 09:45 | 5.6 | HIGH ALARM |
| BOS.WIR03.TT-01 | 2026-04-29 09:50 | 5.5 | HIGH ALARM |
| BOS.WIR03.TT-01 | 2026-04-29 09:55 | 5.2 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 10:00 | 5.1 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 10:05 | 5.0 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 10:10 | 4.9 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 10:15 | 4.9 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 10:20 | 4.8 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 10:25 | 4.8 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 10:30 | 4.7 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 10:35 | 4.7 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 10:40 | 4.5 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 10:45 | 4.5 | NORMAL |
| BOS.WIR03.TT-01 | 2026-04-29 10:50 | 4.5 | NORMAL |

… (2,399 more rows in the original file)

## WIR-03\_T1\_empty.csv

[Open the file](inputs/WIR-03_T1_empty.csv) · CSV table, 31 KB

| ThermaLog Manager 6.2 export |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Session | WIR03-T1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Bay Colony Blood Services - Boston |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Interval | 05:00 mm:ss |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Units | deg C (uncorrected) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time base | US Eastern (EDT) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loggers | 16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reading | Date Time | VL-2103 | VL-2104 | VL-2106 | VL-2107 | VL-2109 | VL-2110 | VL-2111 | VL-2112 | VL-2114 | VL-2115 | VL-2117 | VL-2118 | VL-2119 | VL-2121 |
| 1 | 04/29/2026 09:00 | 7.47 | 6.50 | 6.19 | 5.98 | 4.45 | 4.98 | 7.05 | 6.47 | 6.35 | 5.99 | 5.65 | 5.62 | 6.43 | 6.00 |
| 2 | 04/29/2026 09:05 | 6.64 | 5.88 | 6.09 | 5.72 | 5.14 | 5.01 | 6.37 | 5.98 | 6.06 | 5.75 | 5.65 | 5.53 | 6.05 | 5.62 |
| 3 | 04/29/2026 09:10 | 8.89 | 7.14 | 7.34 | 6.37 | 6.40 | 5.61 | 8.06 | 6.99 | 7.18 | 6.29 | 6.51 | 5.97 | 7.34 | 6.35 |
| 4 | 04/29/2026 09:15 | 8.65 | 7.36 | 7.78 | 6.80 | 7.04 | 6.19 | 8.13 | 7.32 | 7.55 | 6.78 | 7.05 | 6.52 | 7.61 | 6.80 |
| 5 | 04/29/2026 09:20 | 8.16 | 7.21 | 7.72 | 7.08 | 7.05 | 6.46 | 7.87 | 7.32 | 7.50 | 7.01 | 7.21 | 6.79 | 7.57 | 6.91 |
| 6 | 04/29/2026 09:25 | 7.30 | 6.62 | 6.88 | 6.67 | 5.58 | 6.06 | 7.11 | 6.75 | 6.94 | 6.69 | 6.48 | 6.47 | 6.83 | 6.51 |
| 7 | 04/29/2026 09:30 | 6.35 | 5.86 | 6.00 | 5.96 | 4.52 | 5.34 | 6.26 | 6.03 | 6.14 | 6.04 | 5.70 | 5.83 | 6.00 | 5.83 |
| 8 | 04/29/2026 09:35 | 5.55 | 5.08 | 5.12 | 5.25 | 3.68 | 4.57 | 5.45 | 5.30 | 5.37 | 5.28 | 4.87 | 5.20 | 5.21 | 5.18 |
| 9 | 04/29/2026 09:40 | 4.81 | 4.31 | 4.42 | 4.57 | 2.95 | 3.90 | 4.76 | 4.63 | 4.64 | 4.64 | 4.19 | 4.47 | 4.50 | 4.48 |
| 10 | 04/29/2026 09:45 | 4.17 | 3.66 | 3.80 | 3.88 | 2.32 | 3.21 | 4.11 | 3.94 | 4.00 | 4.02 | 3.51 | 3.84 | 3.85 | 3.78 |
| 11 | 04/29/2026 09:50 | 3.90 | 3.35 | 3.57 | 3.55 | 2.53 | 2.91 | 3.79 | 3.56 | 3.67 | 3.58 | 3.33 | 3.48 | 3.58 | 3.40 |
| 12 | 04/29/2026 09:55 | 4.07 | 3.42 | 3.86 | 3.58 | 3.18 | 2.99 | 3.96 | 3.65 | 3.84 | 3.62 | 3.58 | 3.42 | 3.76 | 3.44 |
| 13 | 04/29/2026 10:00 | 4.30 | 3.67 | 4.15 | 3.74 | 3.53 | 3.20 | 4.23 | 3.86 | 4.14 | 3.82 | 3.88 | 3.61 | 4.07 | 3.63 |
| 14 | 04/29/2026 10:05 | 4.59 | 3.96 | 4.40 | 4.03 | 3.88 | 3.52 | 4.48 | 4.11 | 4.41 | 3.99 | 4.21 | 3.89 | 4.31 | 3.83 |
| 15 | 04/29/2026 10:10 | 4.87 | 4.16 | 4.65 | 4.26 | 4.13 | 3.76 | 4.79 | 4.36 | 4.68 | 4.23 | 4.46 | 4.15 | 4.59 | 4.09 |
| 16 | 04/29/2026 10:15 | 5.11 | 4.41 | 4.94 | 4.50 | 4.37 | 4.02 | 4.98 | 4.61 | 4.91 | 4.52 | 4.67 | 4.37 | 4.87 | 4.38 |
| 17 | 04/29/2026 10:20 | 5.21 | 4.49 | 4.93 | 4.66 | 4.11 | 4.05 | 5.06 | 4.68 | 5.00 | 4.65 | 4.75 | 4.54 | 4.87 | 4.49 |
| 18 | 04/29/2026 10:25 | 4.67 | 4.17 | 4.38 | 4.33 | 3.01 | 3.66 | 4.67 | 4.38 | 4.55 | 4.36 | 4.19 | 4.19 | 4.43 | 4.15 |
| 19 | 04/29/2026 10:30 | 4.17 | 3.58 | 3.74 | 3.82 | 2.33 | 3.17 | 4.08 | 3.84 | 4.01 | 3.86 | 3.60 | 3.70 | 3.85 | 3.65 |
| 20 | 04/29/2026 10:35 | 3.83 | 3.28 | 3.57 | 3.46 | 2.54 | 2.86 | 3.79 | 3.53 | 3.65 | 3.55 | 3.31 | 3.35 | 3.59 | 3.33 |
| 21 | 04/29/2026 10:40 | 4.07 | 3.37 | 3.83 | 3.54 | 3.24 | 2.94 | 3.98 | 3.56 | 3.86 | 3.56 | 3.56 | 3.49 | 3.76 | 3.40 |
| 22 | 04/29/2026 10:45 | 4.29 | 3.59 | 4.08 | 3.72 | 3.50 | 3.23 | 4.22 | 3.87 | 4.12 | 3.76 | 3.90 | 3.63 | 4.08 | 3.59 |
| 23 | 04/29/2026 10:50 | 4.60 | 3.88 | 4.40 | 4.02 | 3.89 | 3.48 | 4.49 | 4.07 | 4.40 | 4.00 | 4.18 | 3.88 | 4.31 | 3.89 |
| 24 | 04/29/2026 10:55 | 4.89 | 4.18 | 4.67 | 4.27 | 4.17 | 3.77 | 4.74 | 4.37 | 4.68 | 4.30 | 4.45 | 4.17 | 4.52 | 4.13 |
| 25 | 04/29/2026 11:00 | 5.12 | 4.44 | 4.91 | 4.49 | 4.35 | 3.99 | 5.04 | 4.58 | 4.87 | 4.48 | 4.66 | 4.40 | 4.80 | 4.37 |
| 26 | 04/29/2026 11:05 | 5.16 | 4.50 | 4.87 | 4.58 | 4.00 | 4.05 | 5.04 | 4.64 | 4.95 | 4.62 | 4.62 | 4.47 | 4.80 | 4.45 |
| 27 | 04/29/2026 11:10 | 4.71 | 4.07 | 4.29 | 4.22 | 2.96 | 3.60 | 4.62 | 4.33 | 4.45 | 4.30 | 4.10 | 4.13 | 4.35 | 4.10 |
| 28 | 04/29/2026 11:15 | 4.05 | 3.57 | 3.66 | 3.71 | 2.23 | 3.01 | 4.03 | 3.79 | 3.93 | 3.79 | 3.50 | 3.68 | 3.77 | 3.61 |
| 29 | 04/29/2026 11:20 | 3.89 | 3.32 | 3.64 | 3.50 | 2.73 | 2.91 | 3.81 | 3.56 | 3.73 | 3.56 | 3.41 | 3.39 | 3.60 | 3.39 |
| 30 | 04/29/2026 11:25 | 4.10 | 3.49 | 3.89 | 3.63 | 3.30 | 3.10 | 4.04 | 3.64 | 3.93 | 3.60 | 3.67 | 3.49 | 3.82 | 3.47 |
| 31 | 04/29/2026 11:30 | 4.37 | 3.70 | 4.16 | 3.83 | 3.64 | 3.30 | 4.30 | 3.92 | 4.22 | 3.82 | 3.95 | 3.72 | 4.11 | 3.65 |
| 32 | 04/29/2026 11:35 | 4.68 | 3.96 | 4.48 | 4.08 | 3.94 | 3.58 | 4.60 | 4.17 | 4.48 | 4.07 | 4.28 | 3.91 | 4.39 | 3.92 |
| 33 | 04/29/2026 11:40 | 4.90 | 4.23 | 4.75 | 4.35 | 4.21 | 3.82 | 4.82 | 4.45 | 4.70 | 4.37 | 4.54 | 4.25 | 4.65 | 4.20 |
| 34 | 04/29/2026 11:45 | 5.11 | 4.49 | 5.00 | 4.58 | 4.45 | 4.07 | 5.05 | 4.66 | 4.94 | 4.62 | 4.70 | 4.44 | 4.83 | 4.43 |
| 35 | 04/29/2026 11:50 | 4.97 | 4.41 | 4.66 | 4.49 | 3.61 | 3.89 | 4.86 | 4.57 | 4.78 | 4.50 | 4.47 | 4.38 | 4.69 | 4.36 |
| 36 | 04/29/2026 11:55 | 4.48 | 3.92 | 4.09 | 4.01 | 2.73 | 3.38 | 4.35 | 4.11 | 4.27 | 4.13 | 3.81 | 3.94 | 4.11 | 3.92 |
| 37 | 04/29/2026 12:00 | 3.93 | 3.34 | 3.56 | 3.58 | 2.24 | 2.93 | 3.80 | 3.63 | 3.77 | 3.60 | 3.40 | 3.46 | 3.64 | 3.51 |
| 38 | 04/29/2026 12:05 | 3.95 | 3.37 | 3.77 | 3.49 | 2.95 | 2.95 | 3.86 | 3.58 | 3.77 | 3.60 | 3.50 | 3.41 | 3.68 | 3.35 |
| 39 | 04/29/2026 12:10 | 4.22 | 3.55 | 4.02 | 3.69 | 3.44 | 3.14 | 4.13 | 3.75 | 4.02 | 3.73 | 3.82 | 3.58 | 3.98 | 3.51 |
| 40 | 04/29/2026 12:15 | 4.54 | 3.80 | 4.33 | 3.88 | 3.76 | 3.41 | 4.38 | 4.02 | 4.34 | 3.98 | 4.10 | 3.77 | 4.25 | 3.78 |
| 41 | 04/29/2026 12:20 | 4.79 | 4.08 | 4.64 | 4.20 | 4.08 | 3.71 | 4.69 | 4.26 | 4.52 | 4.16 | 4.35 | 4.04 | 4.48 | 3.99 |
| 42 | 04/29/2026 12:25 | 5.03 | 4.32 | 4.82 | 4.41 | 4.32 | 3.93 | 4.93 | 4.50 | 4.81 | 4.44 | 4.58 | 4.30 | 4.72 | 4.26 |
| 43 | 04/29/2026 12:30 | 5.24 | 4.54 | 4.92 | 4.59 | 4.35 | 4.14 | 5.09 | 4.76 | 5.01 | 4.67 | 4.77 | 4.50 | 4.89 | 4.48 |
| 44 | 04/29/2026 12:35 | 4.83 | 4.25 | 4.44 | 4.32 | 3.21 | 3.81 | 4.73 | 4.43 | 4.68 | 4.44 | 4.29 | 4.24 | 4.51 | 4.22 |
| 45 | 04/29/2026 12:40 | 4.24 | 3.72 | 3.84 | 3.88 | 2.47 | 3.26 | 4.16 | 3.97 | 4.07 | 3.96 | 3.63 | 3.81 | 3.93 | 3.82 |
| 46 | 04/29/2026 12:45 | 3.92 | 3.35 | 3.59 | 3.49 | 2.51 | 2.89 | 3.85 | 3.62 | 3.73 | 3.59 | 3.40 | 3.46 | 3.60 | 3.43 |
| 47 | 04/29/2026 12:50 | 4.10 | 3.49 | 3.82 | 3.57 | 3.16 | 3.04 | 3.97 | 3.64 | 3.89 | 3.64 | 3.64 | 3.50 | 3.75 | 3.45 |
| 48 | 04/29/2026 12:55 | 4.39 | 3.68 | 4.18 | 3.82 | 3.57 | 3.27 | 4.29 | 3.89 | 4.17 | 3.80 | 3.88 | 3.71 | 4.09 | 3.65 |
| 49 | 04/29/2026 13:00 | 4.61 | 3.90 | 4.44 | 4.04 | 3.85 | 3.54 | 4.55 | 4.12 | 4.38 | 4.04 | 4.28 | 3.88 | 4.36 | 3.90 |
| 50 | 04/29/2026 13:05 | 4.90 | 4.20 | 4.71 | 4.28 | 4.14 | 3.77 | 4.79 | 4.41 | 4.72 | 4.25 | 4.46 | 4.15 | 4.59 | 4.17 |
| 51 | 04/29/2026 13:10 | 5.13 | 4.48 | 4.94 | 4.50 | 4.37 | 4.05 | 5.03 | 4.62 | 4.94 | 4.55 | 4.69 | 4.38 | 4.87 | 4.35 |
| 52 | 04/29/2026 13:15 | 5.10 | 4.52 | 4.86 | 4.62 | 4.05 | 4.08 | 5.11 | 4.68 | 4.99 | 4.63 | 4.65 | 4.49 | 4.85 | 4.45 |

… (255 more rows and more columns in the original file)

## WIR-03\_T2\_loaded.csv

[Open the file](inputs/WIR-03_T2_loaded.csv) · CSV table, 72 KB

| ThermaLog Manager 6.2 export |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Session | WIR03-T2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Bay Colony Blood Services - Boston |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Interval | 05:00 mm:ss |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Units | deg C (uncorrected) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time base | US Eastern (EDT) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loggers | 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reading | Date Time | VL-2103 | VL-2104 | VL-2106 | VL-2109 | VL-2110 | VL-2111 | VL-2112 | VL-2114 | VL-2115 | VL-2117 | VL-2118 | VL-2119 | VL-2121 | VL-2122 |
| 1 | 05/05/2026 06:30 | 4.84 | 4.17 | 4.66 | 4.10 | 3.75 | 4.70 | 4.35 | 4.60 | 4.29 | 4.34 | 4.10 | 4.58 | 4.12 | 4.16 |
| 2 | 05/05/2026 06:35 | 5.01 | 4.28 | 4.75 | 4.21 | 3.88 | 4.82 | 4.45 | 4.74 | 4.36 | 4.50 | 4.20 | 4.67 | 4.22 | 4.28 |
| 3 | 05/05/2026 06:40 | 5.10 | 4.40 | 4.90 | 4.31 | 4.05 | 5.00 | 4.59 | 4.81 | 4.55 | 4.64 | 4.41 | 4.80 | 4.36 | 4.46 |
| 4 | 05/05/2026 06:45 | 5.21 | 4.50 | 4.98 | 4.37 | 4.10 | 5.08 | 4.72 | 4.99 | 4.66 | 4.74 | 4.46 | 4.91 | 4.48 | 4.53 |
| 5 | 05/05/2026 06:50 | 5.26 | 4.59 | 5.04 | 4.45 | 4.18 | 5.18 | 4.77 | 5.06 | 4.73 | 4.80 | 4.52 | 4.94 | 4.60 | 4.65 |
| 6 | 05/05/2026 06:55 | 7.55 | 5.85 | 5.85 | 4.37 | 4.36 | 6.83 | 5.79 | 5.86 | 5.11 | 5.11 | 4.80 | 6.02 | 5.11 | 5.11 |
| 7 | 05/05/2026 07:00 | 6.50 | 5.34 | 5.24 | 3.51 | 4.08 | 6.01 | 5.35 | 5.35 | 4.91 | 4.64 | 4.62 | 5.39 | 4.85 | 4.45 |
| 8 | 05/05/2026 07:05 | 5.04 | 4.33 | 4.30 | 2.71 | 3.50 | 4.84 | 4.50 | 4.52 | 4.35 | 3.89 | 4.06 | 4.44 | 4.23 | 3.60 |
| 9 | 05/05/2026 07:10 | 4.12 | 3.55 | 3.64 | 2.29 | 2.97 | 4.00 | 3.79 | 3.80 | 3.78 | 3.35 | 3.54 | 3.69 | 3.59 | 3.05 |
| 10 | 05/05/2026 07:15 | 3.98 | 3.45 | 3.79 | 2.97 | 2.96 | 3.95 | 3.57 | 3.79 | 3.56 | 3.54 | 3.45 | 3.74 | 3.43 | 3.30 |
| 11 | 05/05/2026 07:20 | 4.21 | 3.54 | 3.99 | 3.38 | 3.10 | 4.11 | 3.71 | 3.98 | 3.72 | 3.76 | 3.57 | 3.90 | 3.52 | 3.58 |
| 12 | 05/05/2026 07:25 | 4.40 | 3.70 | 4.23 | 3.71 | 3.31 | 4.29 | 3.94 | 4.20 | 3.80 | 4.00 | 3.70 | 4.08 | 3.73 | 3.81 |
| 13 | 05/05/2026 07:30 | 4.60 | 3.89 | 4.43 | 3.86 | 3.49 | 4.50 | 4.13 | 4.38 | 4.01 | 4.22 | 3.91 | 4.35 | 3.86 | 3.98 |
| 14 | 05/05/2026 07:35 | 4.78 | 4.12 | 4.58 | 4.02 | 3.73 | 4.71 | 4.25 | 4.57 | 4.24 | 4.32 | 4.06 | 4.46 | 4.09 | 4.16 |
| 15 | 05/05/2026 07:40 | 4.97 | 4.26 | 4.75 | 4.11 | 3.88 | 4.83 | 4.43 | 4.73 | 4.33 | 4.44 | 4.20 | 4.70 | 4.22 | 4.30 |
| 16 | 05/05/2026 07:45 | 5.06 | 4.38 | 4.86 | 4.26 | 4.01 | 4.94 | 4.56 | 4.86 | 4.50 | 4.61 | 4.33 | 4.74 | 4.34 | 4.41 |
| 17 | 05/05/2026 07:50 | 5.16 | 4.46 | 4.94 | 4.37 | 4.09 | 5.11 | 4.65 | 4.98 | 4.62 | 4.68 | 4.47 | 4.90 | 4.46 | 4.50 |
| 18 | 05/05/2026 07:55 | 5.28 | 4.59 | 5.03 | 4.51 | 4.27 | 5.13 | 4.79 | 5.03 | 4.67 | 4.82 | 4.62 | 4.98 | 4.58 | 4.61 |
| 19 | 05/05/2026 08:00 | 5.21 | 4.55 | 4.98 | 4.24 | 4.16 | 5.12 | 4.77 | 5.02 | 4.74 | 4.77 | 4.60 | 4.90 | 4.61 | 4.42 |
| 20 | 05/05/2026 08:05 | 4.62 | 4.07 | 4.27 | 3.00 | 3.60 | 4.57 | 4.31 | 4.43 | 4.32 | 4.01 | 4.13 | 4.34 | 4.09 | 3.70 |
| 21 | 05/05/2026 08:10 | 3.95 | 3.48 | 3.67 | 2.33 | 2.99 | 3.91 | 3.69 | 3.77 | 3.78 | 3.38 | 3.57 | 3.67 | 3.54 | 3.09 |
| 22 | 05/05/2026 08:15 | 3.96 | 3.40 | 3.74 | 2.98 | 2.98 | 3.90 | 3.58 | 3.81 | 3.54 | 3.53 | 3.47 | 3.71 | 3.39 | 3.32 |
| 23 | 05/05/2026 08:20 | 4.17 | 3.56 | 3.95 | 3.40 | 3.15 | 4.07 | 3.76 | 3.98 | 3.72 | 3.77 | 3.54 | 3.90 | 3.51 | 3.59 |
| 24 | 05/05/2026 08:25 | 4.42 | 3.71 | 4.25 | 3.67 | 3.30 | 4.33 | 3.92 | 4.21 | 3.83 | 3.98 | 3.70 | 4.17 | 3.71 | 3.83 |
| 25 | 05/05/2026 08:30 | 5.17 | 4.25 | 4.66 | 3.99 | 3.60 | 4.88 | 4.33 | 4.62 | 4.13 | 4.32 | 4.03 | 4.60 | 4.09 | 4.21 |
| 26 | 05/05/2026 08:35 | 5.56 | 4.60 | 5.02 | 4.30 | 3.92 | 5.28 | 4.71 | 4.90 | 4.46 | 4.65 | 4.24 | 4.96 | 4.36 | 4.51 |
| 27 | 05/05/2026 08:40 | 5.59 | 4.75 | 5.15 | 4.56 | 4.16 | 5.44 | 4.90 | 5.15 | 4.68 | 4.83 | 4.51 | 5.12 | 4.58 | 4.73 |
| 28 | 05/05/2026 08:45 | 5.11 | 4.42 | 4.73 | 3.54 | 3.89 | 4.94 | 4.63 | 4.86 | 4.57 | 4.42 | 4.38 | 4.72 | 4.35 | 4.08 |
| 29 | 05/05/2026 08:50 | 4.34 | 3.77 | 3.94 | 2.50 | 3.33 | 4.27 | 4.06 | 4.14 | 3.97 | 3.73 | 3.85 | 4.02 | 3.85 | 3.33 |
| 30 | 05/05/2026 08:55 | 3.94 | 3.45 | 3.68 | 2.66 | 2.96 | 3.86 | 3.63 | 3.77 | 3.66 | 3.38 | 3.47 | 3.70 | 3.46 | 3.22 |
| 31 | 05/05/2026 09:00 | 4.14 | 3.46 | 3.81 | 3.18 | 3.07 | 3.97 | 3.65 | 3.90 | 3.64 | 3.64 | 3.43 | 3.82 | 3.49 | 3.49 |
| 32 | 05/05/2026 09:05 | 4.42 | 3.74 | 4.30 | 3.82 | 3.39 | 4.30 | 3.89 | 4.22 | 3.77 | 4.01 | 3.73 | 4.15 | 3.65 | 3.88 |
| 33 | 05/05/2026 09:10 | 4.85 | 4.06 | 4.69 | 4.31 | 3.70 | 4.72 | 4.21 | 4.56 | 4.09 | 4.37 | 3.98 | 4.53 | 3.96 | 4.24 |
| 34 | 05/05/2026 09:15 | 5.18 | 4.38 | 5.11 | 4.68 | 4.04 | 5.02 | 4.55 | 4.90 | 4.41 | 4.73 | 4.32 | 4.85 | 4.33 | 4.60 |
| 35 | 05/05/2026 09:20 | 5.08 | 4.33 | 4.84 | 3.93 | 3.93 | 4.87 | 4.52 | 4.79 | 4.50 | 4.47 | 4.33 | 4.73 | 4.33 | 4.21 |
| 36 | 05/05/2026 09:25 | 4.36 | 3.81 | 4.04 | 2.69 | 3.38 | 4.28 | 3.98 | 4.19 | 4.01 | 3.75 | 3.84 | 4.09 | 3.83 | 3.38 |
| 37 | 05/05/2026 09:30 | 3.98 | 3.39 | 3.64 | 2.59 | 2.92 | 3.84 | 3.59 | 3.74 | 3.60 | 3.41 | 3.47 | 3.60 | 3.45 | 3.12 |
| 38 | 05/05/2026 09:35 | 4.09 | 3.43 | 3.86 | 3.12 | 3.01 | 3.94 | 3.58 | 3.86 | 3.60 | 3.64 | 3.44 | 3.81 | 3.44 | 3.43 |
| 39 | 05/05/2026 09:40 | 4.27 | 3.63 | 4.06 | 3.56 | 3.23 | 4.20 | 3.86 | 4.06 | 3.74 | 3.85 | 3.63 | 3.98 | 3.59 | 3.70 |
| 40 | 05/05/2026 09:45 | 4.47 | 3.84 | 4.32 | 3.81 | 3.43 | 4.43 | 4.03 | 4.33 | 3.97 | 4.09 | 3.79 | 4.19 | 3.75 | 3.92 |
| 41 | 05/05/2026 09:50 | 5.53 | 4.49 | 4.91 | 4.25 | 3.79 | 5.21 | 4.53 | 4.85 | 4.36 | 4.44 | 4.14 | 4.84 | 4.20 | 4.38 |
| 42 | 05/05/2026 09:55 | 5.48 | 4.65 | 5.11 | 4.41 | 4.03 | 5.22 | 4.79 | 5.05 | 4.54 | 4.75 | 4.40 | 4.97 | 4.49 | 4.53 |
| 43 | 05/05/2026 10:00 | 5.46 | 4.66 | 5.17 | 4.56 | 4.21 | 5.33 | 4.86 | 5.16 | 4.69 | 4.84 | 4.62 | 5.09 | 4.58 | 4.65 |
| 44 | 05/05/2026 10:05 | 5.01 | 4.39 | 4.70 | 3.55 | 3.94 | 4.93 | 4.57 | 4.81 | 4.56 | 4.46 | 4.44 | 4.69 | 4.38 | 4.08 |
| 45 | 05/05/2026 10:10 | 4.33 | 3.82 | 3.92 | 2.53 | 3.33 | 4.29 | 4.00 | 4.16 | 4.04 | 3.74 | 3.91 | 4.03 | 3.90 | 3.34 |
| 46 | 05/05/2026 10:15 | 3.96 | 3.43 | 3.64 | 2.61 | 2.95 | 3.85 | 3.66 | 3.78 | 3.61 | 3.40 | 3.48 | 3.65 | 3.51 | 3.18 |
| 47 | 05/05/2026 10:20 | 4.08 | 3.46 | 3.85 | 3.25 | 3.07 | 3.99 | 3.67 | 3.89 | 3.64 | 3.60 | 3.49 | 3.78 | 3.51 | 3.48 |
| 48 | 05/05/2026 10:25 | 4.32 | 3.64 | 4.13 | 3.56 | 3.22 | 4.19 | 3.85 | 4.12 | 3.81 | 3.88 | 3.67 | 4.04 | 3.61 | 3.74 |
| 49 | 05/05/2026 10:30 | 4.53 | 3.88 | 4.37 | 3.81 | 3.47 | 4.46 | 4.05 | 4.31 | 3.94 | 4.11 | 3.86 | 4.24 | 3.85 | 3.97 |
| 50 | 05/05/2026 10:35 | 5.30 | 4.35 | 4.80 | 4.10 | 3.69 | 5.13 | 4.53 | 4.79 | 4.26 | 4.41 | 4.12 | 4.73 | 4.14 | 4.41 |
| 51 | 05/05/2026 10:40 | 6.01 | 4.95 | 5.30 | 4.47 | 4.07 | 5.68 | 5.00 | 5.23 | 4.67 | 4.84 | 4.47 | 5.29 | 4.57 | 4.67 |
| 52 | 05/05/2026 10:45 | 5.23 | 4.49 | 4.63 | 3.31 | 3.74 | 5.01 | 4.64 | 4.81 | 4.47 | 4.31 | 4.27 | 4.69 | 4.36 | 4.04 |

… (550 more rows and more columns in the original file)

## WIR-03\_T3-T4\_door\_power.csv

[Open the file](inputs/WIR-03_T3-T4_door_power.csv) · CSV table, 56 KB

| ThermaLog Manager 6.2 export |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Session | WIR03-T3T4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Bay Colony Blood Services - Boston |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Interval | 01:00 mm:ss |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Units | deg C (uncorrected) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time base | US Eastern (EDT) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loggers | 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reading | Date Time | VL-2103 | VL-2104 | VL-2106 | VL-2109 | VL-2110 | VL-2111 | VL-2112 | VL-2114 | VL-2115 | VL-2117 | VL-2118 | VL-2119 | VL-2121 | VL-2122 |
| 1 | 05/07/2026 09:45 | 4.15 | 3.49 | 3.90 | 3.27 | 3.12 | 4.06 | 3.67 | 3.92 | 3.66 | 3.67 | 3.52 | 3.83 | 3.46 | 3.53 |
| 2 | 05/07/2026 09:46 | 4.17 | 3.50 | 3.99 | 3.37 | 3.16 | 4.08 | 3.74 | 3.97 | 3.65 | 3.75 | 3.51 | 3.87 | 3.51 | 3.57 |
| 3 | 05/07/2026 09:47 | 4.21 | 3.53 | 3.97 | 3.44 | 3.10 | 4.14 | 3.77 | 3.97 | 3.69 | 3.77 | 3.53 | 3.95 | 3.55 | 3.60 |
| 4 | 05/07/2026 09:48 | 4.25 | 3.53 | 4.02 | 3.45 | 3.18 | 4.16 | 3.78 | 4.09 | 3.72 | 3.81 | 3.61 | 3.97 | 3.53 | 3.63 |
| 5 | 05/07/2026 09:49 | 4.31 | 3.64 | 4.11 | 3.55 | 3.22 | 4.19 | 3.82 | 4.08 | 3.80 | 3.91 | 3.65 | 4.02 | 3.61 | 3.74 |
| 6 | 05/07/2026 09:50 | 4.34 | 3.65 | 4.17 | 3.62 | 3.32 | 4.26 | 3.91 | 4.15 | 3.82 | 3.95 | 3.69 | 4.08 | 3.62 | 3.76 |
| 7 | 05/07/2026 09:51 | 4.39 | 3.74 | 4.22 | 3.66 | 3.33 | 4.33 | 3.94 | 4.20 | 3.84 | 3.97 | 3.75 | 4.14 | 3.70 | 3.85 |
| 8 | 05/07/2026 09:52 | 4.49 | 3.75 | 4.28 | 3.71 | 3.39 | 4.35 | 3.96 | 4.30 | 3.87 | 4.04 | 3.75 | 4.20 | 3.72 | 3.89 |
| 9 | 05/07/2026 09:53 | 4.54 | 3.86 | 4.29 | 3.76 | 3.45 | 4.38 | 4.01 | 4.32 | 3.92 | 4.09 | 3.77 | 4.20 | 3.76 | 3.93 |
| 10 | 05/07/2026 09:54 | 4.58 | 3.84 | 4.38 | 3.80 | 3.49 | 4.45 | 4.04 | 4.37 | 3.96 | 4.15 | 3.82 | 4.24 | 3.86 | 3.95 |
| 11 | 05/07/2026 09:55 | 4.58 | 3.90 | 4.37 | 3.85 | 3.48 | 4.52 | 4.08 | 4.38 | 4.05 | 4.19 | 3.89 | 4.31 | 3.86 | 4.03 |
| 12 | 05/07/2026 09:56 | 4.64 | 3.93 | 4.45 | 3.88 | 3.54 | 4.50 | 4.11 | 4.44 | 4.07 | 4.21 | 3.91 | 4.36 | 3.85 | 4.03 |
| 13 | 05/07/2026 09:57 | 4.72 | 3.98 | 4.47 | 3.91 | 3.52 | 4.57 | 4.21 | 4.45 | 4.11 | 4.26 | 3.97 | 4.40 | 3.92 | 4.09 |
| 14 | 05/07/2026 09:58 | 4.74 | 4.04 | 4.51 | 3.96 | 3.62 | 4.62 | 4.17 | 4.50 | 4.17 | 4.29 | 4.02 | 4.42 | 4.00 | 4.11 |
| 15 | 05/07/2026 09:59 | 4.74 | 4.06 | 4.56 | 3.98 | 3.68 | 4.64 | 4.23 | 4.56 | 4.18 | 4.32 | 4.02 | 4.45 | 4.04 | 4.16 |
| 16 | 05/07/2026 10:00 | 4.76 | 4.07 | 4.59 | 4.03 | 3.71 | 4.72 | 4.33 | 4.60 | 4.23 | 4.36 | 4.07 | 4.50 | 4.11 | 4.18 |
| 17 | 05/07/2026 10:01 | 4.87 | 4.13 | 4.60 | 4.10 | 3.72 | 4.70 | 4.35 | 4.63 | 4.22 | 4.41 | 4.13 | 4.57 | 4.12 | 4.25 |
| 18 | 05/07/2026 10:02 | 4.88 | 4.20 | 4.64 | 4.12 | 3.82 | 4.77 | 4.42 | 4.67 | 4.24 | 4.41 | 4.21 | 4.59 | 4.13 | 4.29 |
| 19 | 05/07/2026 10:03 | 4.90 | 4.19 | 4.71 | 4.19 | 3.82 | 4.77 | 4.40 | 4.72 | 4.34 | 4.46 | 4.19 | 4.60 | 4.20 | 4.29 |
| 20 | 05/07/2026 10:04 | 4.89 | 4.22 | 4.72 | 4.17 | 3.87 | 4.86 | 4.46 | 4.73 | 4.37 | 4.48 | 4.24 | 4.62 | 4.22 | 4.32 |
| 21 | 05/07/2026 10:05 | 5.01 | 4.27 | 4.78 | 4.18 | 3.87 | 4.86 | 4.47 | 4.74 | 4.46 | 4.57 | 4.30 | 4.69 | 4.18 | 4.36 |
| 22 | 05/07/2026 10:06 | 5.04 | 4.28 | 4.80 | 4.24 | 3.97 | 4.86 | 4.47 | 4.79 | 4.44 | 4.54 | 4.29 | 4.68 | 4.24 | 4.40 |
| 23 | 05/07/2026 10:07 | 5.01 | 4.31 | 4.80 | 4.29 | 3.96 | 4.90 | 4.55 | 4.80 | 4.48 | 4.58 | 4.34 | 4.75 | 4.33 | 4.38 |
| 24 | 05/07/2026 10:08 | 5.09 | 4.36 | 4.92 | 4.24 | 4.00 | 4.93 | 4.59 | 4.90 | 4.51 | 4.61 | 4.36 | 4.78 | 4.36 | 4.40 |
| 25 | 05/07/2026 10:09 | 5.10 | 4.37 | 4.89 | 4.32 | 4.00 | 4.96 | 4.66 | 4.87 | 4.49 | 4.68 | 4.38 | 4.80 | 4.33 | 4.41 |
| 26 | 05/07/2026 10:10 | 5.12 | 4.42 | 4.90 | 4.34 | 4.06 | 5.02 | 4.65 | 4.90 | 4.57 | 4.65 | 4.40 | 4.83 | 4.40 | 4.49 |
| 27 | 05/07/2026 10:11 | 5.16 | 4.47 | 4.91 | 4.41 | 4.10 | 5.09 | 4.65 | 4.95 | 4.54 | 4.70 | 4.44 | 4.85 | 4.40 | 4.50 |
| 28 | 05/07/2026 10:12 | 5.20 | 4.48 | 5.02 | 4.41 | 4.14 | 5.08 | 4.69 | 4.95 | 4.59 | 4.70 | 4.46 | 4.91 | 4.40 | 4.52 |
| 29 | 05/07/2026 10:13 | 5.18 | 4.50 | 5.00 | 4.46 | 4.15 | 5.11 | 4.70 | 4.96 | 4.62 | 4.72 | 4.50 | 4.90 | 4.50 | 4.57 |
| 30 | 05/07/2026 10:14 | 5.19 | 4.59 | 5.05 | 4.46 | 4.16 | 5.11 | 4.75 | 4.98 | 4.64 | 4.77 | 4.52 | 4.94 | 4.50 | 4.58 |
| 31 | 05/07/2026 10:15 | 5.25 | 4.58 | 5.08 | 4.45 | 4.17 | 5.14 | 4.76 | 5.02 | 4.69 | 4.80 | 4.56 | 4.98 | 4.54 | 4.56 |
| 32 | 05/07/2026 10:16 | 5.54 | 4.73 | 5.16 | 4.53 | 4.20 | 5.40 | 4.89 | 5.16 | 4.72 | 4.83 | 4.57 | 5.14 | 4.61 | 4.70 |
| 33 | 05/07/2026 10:17 | 6.12 | 5.02 | 5.38 | 4.50 | 4.24 | 5.78 | 5.04 | 5.33 | 4.81 | 4.90 | 4.63 | 5.37 | 4.72 | 4.86 |
| 34 | 05/07/2026 10:18 | 6.74 | 5.39 | 5.66 | 4.39 | 4.22 | 6.27 | 5.42 | 5.61 | 4.89 | 4.95 | 4.64 | 5.65 | 4.87 | 4.99 |
| 35 | 05/07/2026 10:19 | 7.47 | 5.76 | 5.86 | 4.37 | 4.30 | 6.80 | 5.69 | 5.77 | 5.06 | 5.04 | 4.68 | 5.94 | 5.04 | 5.16 |
| 36 | 05/07/2026 10:20 | 8.16 | 6.17 | 6.12 | 4.34 | 4.37 | 7.26 | 5.97 | 6.07 | 5.18 | 5.13 | 4.78 | 6.31 | 5.21 | 5.31 |
| 37 | 05/07/2026 10:21 | 8.84 | 6.49 | 6.40 | 4.37 | 4.40 | 7.72 | 6.27 | 6.27 | 5.28 | 5.22 | 4.88 | 6.55 | 5.36 | 5.48 |
| 38 | 05/07/2026 10:22 | 9.38 | 6.92 | 6.61 | 4.44 | 4.43 | 8.20 | 6.54 | 6.53 | 5.44 | 5.35 | 5.00 | 6.87 | 5.55 | 5.63 |
| 39 | 05/07/2026 10:23 | 9.94 | 7.29 | 6.91 | 4.50 | 4.53 | 8.60 | 6.87 | 6.75 | 5.59 | 5.46 | 5.05 | 7.16 | 5.75 | 5.78 |
| 40 | 05/07/2026 10:24 | 10.46 | 7.64 | 7.06 | 4.59 | 4.64 | 9.03 | 7.10 | 6.99 | 5.73 | 5.63 | 5.12 | 7.46 | 5.94 | 5.96 |
| 41 | 05/07/2026 10:25 | 10.84 | 7.91 | 7.32 | 4.69 | 4.75 | 9.32 | 7.34 | 7.18 | 5.86 | 5.80 | 5.24 | 7.68 | 6.10 | 6.11 |
| 42 | 05/07/2026 10:26 | 10.92 | 8.04 | 7.41 | 4.77 | 4.79 | 9.43 | 7.48 | 7.29 | 6.00 | 5.87 | 5.36 | 7.75 | 6.23 | 6.19 |
| 43 | 05/07/2026 10:27 | 10.67 | 8.00 | 7.36 | 4.72 | 4.85 | 9.27 | 7.44 | 7.26 | 6.00 | 5.87 | 5.45 | 7.71 | 6.32 | 6.05 |
| 44 | 05/07/2026 10:28 | 10.27 | 7.91 | 7.21 | 4.69 | 4.90 | 9.01 | 7.38 | 7.15 | 6.01 | 5.81 | 5.48 | 7.51 | 6.28 | 5.93 |
| 45 | 05/07/2026 10:29 | 9.78 | 7.60 | 7.04 | 4.64 | 4.84 | 8.62 | 7.26 | 6.97 | 6.00 | 5.82 | 5.46 | 7.37 | 6.23 | 5.84 |
| 46 | 05/07/2026 10:30 | 9.29 | 7.39 | 6.81 | 4.54 | 4.83 | 8.26 | 7.02 | 6.82 | 5.95 | 5.72 | 5.43 | 7.08 | 6.13 | 5.64 |
| 47 | 05/07/2026 10:31 | 8.73 | 7.09 | 6.60 | 4.42 | 4.82 | 7.82 | 6.82 | 6.62 | 5.91 | 5.60 | 5.44 | 6.80 | 6.03 | 5.43 |
| 48 | 05/07/2026 10:32 | 8.23 | 6.80 | 6.35 | 4.28 | 4.75 | 7.42 | 6.57 | 6.40 | 5.81 | 5.55 | 5.42 | 6.59 | 5.90 | 5.27 |
| 49 | 05/07/2026 10:33 | 7.73 | 6.50 | 6.10 | 4.14 | 4.68 | 7.07 | 6.35 | 6.20 | 5.72 | 5.29 | 5.28 | 6.27 | 5.79 | 5.08 |
| 50 | 05/07/2026 10:34 | 7.29 | 6.23 | 5.85 | 3.95 | 4.56 | 6.75 | 6.15 | 5.97 | 5.57 | 5.21 | 5.21 | 6.05 | 5.60 | 4.91 |
| 51 | 05/07/2026 10:35 | 6.89 | 5.97 | 5.61 | 3.83 | 4.42 | 6.39 | 5.90 | 5.77 | 5.39 | 5.01 | 5.03 | 5.82 | 5.41 | 4.74 |
| 52 | 05/07/2026 10:36 | 6.54 | 5.68 | 5.49 | 3.67 | 4.38 | 6.11 | 5.71 | 5.58 | 5.35 | 4.88 | 4.98 | 5.53 | 5.27 | 4.57 |

… (415 more rows and more columns in the original file)

## WIR-03\_controller\_events.csv

[Open the file](inputs/WIR-03_controller_events.csv) · CSV table, 54 KB

| Seq | Date | Time | Event | Unit | RA\_A\_degC | RA\_B\_degC | Remark |
|---|---|---|---|---|---|---|---|
| 40817 | 04/29/2026 | 05:00:00 | STATUS | - | 3.9 | 5.0 |   |
| 40818 | 04/29/2026 | 05:23:40 | COMP ON | A | 4.8 | 5.9 |   |
| 40819 | 04/29/2026 | 05:30:00 | STATUS | - | 3.9 | 5.0 |   |
| 40820 | 04/29/2026 | 05:36:30 | COMP OFF | A | 3.0 | 4.1 |   |
| 40821 | 04/29/2026 | 06:00:00 | STATUS | - | 4.2 | 5.4 |   |
| 40822 | 04/29/2026 | 06:13:00 | COMP ON | A | 4.8 | 5.9 |   |
| 40823 | 04/29/2026 | 06:25:20 | COMP OFF | A | 3.0 | 4.1 |   |
| 40824 | 04/29/2026 | 06:30:00 | STATUS | - | 3.3 | 4.4 |   |
| 40825 | 04/29/2026 | 07:00:00 | STATUS | - | 4.7 | 5.8 |   |
| 40826 | 04/29/2026 | 07:00:30 | COMP ON | A | 4.8 | 5.8 |   |
| 40827 | 04/29/2026 | 07:13:00 | COMP OFF | A | 3.0 | 4.2 |   |
| 40828 | 04/29/2026 | 07:30:00 | STATUS | - | 4.1 | 5.2 |   |
| 40829 | 04/29/2026 | 07:40:00 | DOOR OPEN | - | 4.5 | 5.6 |   |
| 40830 | 04/29/2026 | 07:42:10 | COMP ON | A | 4.8 | 5.9 |   |
| 40831 | 04/29/2026 | 07:50:00 | DOOR CLOSE | - | 5.8 | 6.9 |   |
| 40832 | 04/29/2026 | 08:00:00 | COMP OFF | A | 5.2 | 6.3 | defrost |
| 40833 | 04/29/2026 | 08:00:00 | DEFROST START | A | 5.2 | 6.3 |   |
| 40834 | 04/29/2026 | 08:00:00 | STATUS | - | 5.2 | 6.3 |   |
| 40835 | 04/29/2026 | 08:05:00 | DOOR OPEN | - | 5.6 | 6.7 |   |
| 40836 | 04/29/2026 | 08:08:00 | DOOR CLOSE | - | 6.2 | 7.2 |   |
| 40837 | 04/29/2026 | 08:18:20 | DEFROST END | A | 7.2 | 8.2 | temp term |
| 40838 | 04/29/2026 | 08:18:20 | COMP ON | A | 7.2 | 8.2 |   |
| 40839 | 04/29/2026 | 08:30:00 | STATUS | - | 5.1 | 6.3 |   |
| 40840 | 04/29/2026 | 08:46:30 | COMP OFF | A | 3.0 | 4.2 |   |
| 40841 | 04/29/2026 | 09:00:00 | STATUS | - | 3.9 | 5.0 |   |
| 40842 | 04/29/2026 | 09:17:40 | COMP ON | A | 4.8 | 5.9 |   |
| 40843 | 04/29/2026 | 09:30:00 | STATUS | - | 3.2 | 4.3 |   |
| 40844 | 04/29/2026 | 09:31:30 | COMP OFF | A | 3.0 | 4.1 |   |
| 40845 | 04/29/2026 | 10:00:00 | STATUS | - | 4.7 | 5.8 |   |
| 40846 | 04/29/2026 | 10:02:10 | COMP ON | A | 4.8 | 5.9 |   |
| 40847 | 04/29/2026 | 10:15:30 | COMP OFF | A | 3.0 | 4.1 |   |
| 40848 | 04/29/2026 | 10:30:00 | STATUS | - | 4.0 | 5.1 |   |
| 40849 | 04/29/2026 | 10:45:30 | COMP ON | A | 4.8 | 5.9 |   |
| 40850 | 04/29/2026 | 10:58:40 | COMP OFF | A | 3.0 | 4.1 |   |
| 40851 | 04/29/2026 | 11:00:00 | STATUS | - | 3.1 | 4.2 |   |
| 40852 | 04/29/2026 | 11:28:50 | COMP ON | A | 4.8 | 5.8 |   |
| 40853 | 04/29/2026 | 11:30:00 | STATUS | - | 4.6 | 5.7 |   |
| 40854 | 04/29/2026 | 11:41:50 | COMP OFF | A | 3.0 | 4.2 |   |
| 40855 | 04/29/2026 | 12:00:00 | STATUS | - | 4.2 | 5.3 |   |
| 40856 | 04/29/2026 | 12:12:10 | COMP ON | A | 4.8 | 5.8 |   |
| 40857 | 04/29/2026 | 12:25:20 | COMP OFF | A | 3.0 | 4.2 |   |
| 40858 | 04/29/2026 | 12:30:00 | STATUS | - | 3.4 | 4.5 |   |
| 40859 | 04/29/2026 | 12:56:20 | COMP ON | A | 4.8 | 5.9 |   |
| 40860 | 04/29/2026 | 13:00:00 | STATUS | - | 4.2 | 5.4 |   |
| 40861 | 04/29/2026 | 13:10:00 | COMP OFF | A | 3.0 | 4.2 |   |
| 40862 | 04/29/2026 | 13:30:00 | STATUS | - | 4.3 | 5.4 |   |
| 40863 | 04/29/2026 | 13:41:30 | COMP ON | A | 4.8 | 5.9 |   |
| 40864 | 04/29/2026 | 13:55:20 | COMP OFF | A | 3.0 | 4.2 |   |
| 40865 | 04/29/2026 | 14:00:00 | DEFROST START | A | 3.4 | 4.5 |   |
| 40866 | 04/29/2026 | 14:00:00 | STATUS | - | 3.4 | 4.5 |   |
| 40867 | 04/29/2026 | 14:18:20 | DEFROST END | A | 5.0 | 6.0 | temp term |
| 40868 | 04/29/2026 | 14:18:20 | COMP ON | A | 5.0 | 6.0 |   |
| 40869 | 04/29/2026 | 14:30:00 | STATUS | - | 3.4 | 4.5 |   |
| 40870 | 04/29/2026 | 14:33:20 | COMP OFF | A | 3.0 | 4.2 |   |
| 40871 | 04/29/2026 | 15:00:00 | STATUS | - | 4.5 | 5.7 |   |
| 40872 | 04/29/2026 | 15:04:50 | COMP ON | A | 4.8 | 5.9 |   |
| 40873 | 04/29/2026 | 15:18:40 | COMP OFF | A | 3.0 | 4.1 |   |
| 40874 | 04/29/2026 | 15:30:00 | STATUS | - | 3.7 | 4.9 |   |
| 40875 | 04/29/2026 | 15:49:30 | COMP ON | A | 4.8 | 5.9 |   |

… (1,126 more rows in the original file)

## logger\_cal\_VP-2026-014.xlsx

[Open the file](inputs/logger_cal_VP-2026-014.xlsx) · Excel workbook, 10 KB

**Sheet: Pre-study 2026-04-24**

| Logger calibration - pre-study (VP-2026-014) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Date: 04/24/2026    Performed by: N. Padilla    Bath: BATH-02    Reference: PRT-011 / readout RO-004 (cal due 11/30/2026) |   |   |   |   |   |   |   |   |
| Loggers immersed as a set, 20 min soak at each point, mean of last 5 one-minute readings. All values °C. |   |   |   |   |   |   |   |   |
| Logger S/N | Ref @ 0 °C | Reading @ 0 °C | Ref @ 4 °C | Reading @ 4 °C | Ref @ 8 °C | Reading @ 8 °C | Correction @ 4 °C (Ref - Reading) | Remarks |
| VL-2103 | 0.02 | 0.1 | 4.01 | 4.13 | 8 | 8.11 | -0.12 |   |
| VL-2104 | 0.02 | -0.08 | 4.01 | 3.93 | 8 | 7.92 | 0.08 |   |
| VL-2106 | 0.02 | 0.12 | 4.01 | 4.1 | 8 | 8.08 | -0.09 |   |
| VL-2107 | 0.02 | 0.15 | 4.01 | 4.14 | 8 | 8.15 | -0.13 |   |
| VL-2109 | 0.02 | -0.2 | 4.01 | 3.8 | 8 | 7.75 | 0.21 |   |
| VL-2110 | 0.02 | -0.2 | 4.01 | 3.82 | 8 | 7.8 | 0.19 |   |
| VL-2111 | 0.02 | 0.08 | 4.01 | 4.1 | 8 | 8.1 | -0.09 |   |
| VL-2112 | 0.02 | 0.18 | 4.01 | 4.17 | 8 | 8.19 | -0.16 |   |
| VL-2114 | 0.02 | 0.12 | 4.01 | 4.12 | 8 | 8.13 | -0.11 |   |
| VL-2115 | 0.02 | 0.16 | 4.01 | 4.18 | 8 | 8.19 | -0.17 |   |
| VL-2117 | 0.02 | 0.13 | 4.01 | 4.13 | 8 | 8.13 | -0.12 |   |
| VL-2118 | 0.02 | 0.22 | 4.01 | 4.22 | 8 | 8.23 | -0.21 |   |
| VL-2119 | 0.02 | 0.11 | 4.01 | 4.12 | 8 | 8.14 | -0.11 |   |
| VL-2121 | 0.02 | 0.06 | 4.01 | 4.05 | 8 | 8.03 | -0.04 |   |
| VL-2122 | 0.02 | 0 | 4.01 | 3.97 | 8 | 7.94 | 0.04 |   |
| VL-2124 | 0.02 | 0.09 | 4.01 | 4.07 | 8 | 8.07 | -0.06 |   |
| VL-2126 | 0.02 | 0.2 | 4.01 | 4.19 | 8 | 8.19 | -0.18 |   |
| VL-2127 | 0.02 | 0.19 | 4.01 | 4.19 | 8 | 8.19 | -0.18 |   |
| VL-2128 | 0.02 | 0 | 4.01 | 3.98 | 8 | 7.98 | 0.03 |   |
| VL-2129 | 0.02 | 0.23 | 4.01 | 4.21 | 8 | 8.19 | -0.2 |   |
| VL-2131 | 0.02 | -0.14 | 4.01 | 3.86 | 8 | 7.84 | 0.15 | Spare |
| VL-2132 | 0.02 | -0.16 | 4.01 | 3.81 | 8 | 7.79 | 0.2 | Spare |

**Sheet: Post-study 2026-05-08**

| Logger calibration check - post-study (VP-2026-014) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Date: 05/08/2026    Performed by: N. Padilla    Bath: BATH-02    Reference: PRT-011 / readout RO-004 (cal due 11/30/2026) |   |   |   |   |   |   |   |
| Loggers immersed as a set, 20 min soak at each point, mean of last 5 one-minute readings. All values °C. |   |   |   |   |   |   |   |
| Logger S/N | Ref @ 0 °C | Reading @ 0 °C | Ref @ 4 °C | Reading @ 4 °C | Ref @ 8 °C | Reading @ 8 °C | Remarks |
| VL-2103 | 0.01 | 0.19 | 4 | 4.22 | 8.02 | 8.23 |   |
| VL-2104 | 0.01 | -0.05 | 4 | 3.95 | 8.02 | 7.97 |   |
| VL-2106 | 0.01 | 0.12 | 4 | 4.08 | 8.02 | 8.1 |   |
| VL-2107 | 0.01 | 0.08 | 4 | 4.08 | 8.02 | 8.12 | Battery replaced before check |
| VL-2109 | 0.01 | -0.16 | 4 | 3.82 | 8.02 | 7.83 |   |
| VL-2110 | 0.01 | -0.08 | 4 | 3.9 | 8.02 | 7.97 |   |
| VL-2111 | 0.01 | 0.11 | 4 | 4.14 | 8.02 | 8.18 |   |
| VL-2112 | 0.01 | 0.17 | 4 | 4.16 | 8.02 | 8.21 |   |
| VL-2114 | 0.01 | 0.11 | 4 | 4.15 | 8.02 | 8.16 |   |
| VL-2115 | 0.01 | 0.14 | 4 | 4.13 | 8.02 | 8.17 |   |
| VL-2117 | 0.01 | 0.1 | 4 | 4.11 | 8.02 | 8.11 |   |
| VL-2118 | 0.01 | 0.21 | 4 | 4.21 | 8.02 | 8.26 |   |
| VL-2119 | 0.01 | 0.11 | 4 | 4.12 | 8.02 | 8.16 |   |
| VL-2121 | 0.01 | 0.11 | 4 | 4.11 | 8.02 | 8.13 |   |
| VL-2122 | 0.01 | -0.03 | 4 | 3.93 | 8.02 | 7.94 |   |
| VL-2124 | 0.01 | 0.04 | 4 | 4.05 | 8.02 | 8.06 |   |
| VL-2126 | 0.01 | 0.15 | 4 | 4.16 | 8.02 | 8.21 |   |
| VL-2127 | 0.01 | 0.18 | 4 | 4.18 | 8.02 | 8.22 |   |
| VL-2128 | 0.01 | 0.03 | 4 | 4.02 | 8.02 | 8 |   |
| VL-2129 | 0.01 | 0.23 | 4 | 4.19 | 8.02 | 8.21 |   |
| VL-2131 | 0.01 | -0.13 | 4 | 3.87 | 8.02 | 7.87 | Spare |
| VL-2132 | 0.01 | -0.17 | 4 | 3.8 | 8.02 | 7.79 | Spare, not used |
