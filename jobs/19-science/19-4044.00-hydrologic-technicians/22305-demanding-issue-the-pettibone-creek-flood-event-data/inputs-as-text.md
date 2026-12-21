# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Bulletins\_1\_to\_3.docx

[Open the file](inputs/Bulletins_1_to_3.docx) · Word document, 38 KB

#### Pettibone Creek flood event: Bulletin No. 1

As of 23:00 EDT Tuesday 16 June 2026. Prepared by Evelyn Brown, EHI event desk. Event start 12:00 EDT Tuesday 16 June 2026.

Heavy rain since shortly after 19:00. Liberty Road is at flood stage and rising nearly 3 ft an hour. Canal Road and Mill Street are rising.

Rain since event start, in.: Liberty Road 3.82, Kerrwood 3.13, Bainbrook 1.41, Mill Street 2.88, Canal Road 2.34.

| **Station**           | **Stage or pool, ft** | **Trend**   | **Category now** | **Highest so far** |
|-----------------------|-----------------------|-------------|------------------|--------------------|
| Liberty Road PBLO1    | 11.94                 | Rising fast | Minor            | 11.94              |
| Richmond Street NBRO1 | 7.72                  | Rising fast | Minor            | 7.72               |
| Mill Street PMSO1     | 6.24                  | Rising      | None             | 6.24               |
| Canal Road PCRO1      | 4.22                  | Rising      | None             | 4.22               |
| Kerrwood Lake KWDO1   | 939.28                | Rising      | \-               | 939.28             |

#### Pettibone Creek flood event: Bulletin No. 2

As of 05:00 EDT Wednesday 17 June 2026. Prepared by Evelyn Brown, EHI event desk. Event start 12:00 EDT Tuesday 16 June 2026.

Liberty Road crested at 13.15 ft, Moderate. It reached 13.15 at 23:30 and held there until 02:15 before falling.

Mill Street crested at 13.19 ft at 04:30, Major. Canal Road still rising.

Kerrwood Lake is at 941.41 ft, 0.09 ft below the auxiliary spillway crest. EAP Level 1.

Rain has ended at all gages except Bainbrook, where it continues at about 0.2 in. per hour.

Richmond Street has no data from 23:30 to 02:45, radio outage. Crest not known; highest received 8.08 ft.

| **Station**           | **Stage or pool, ft** | **Trend**      | **Category now** | **Highest so far**   |
|-----------------------|-----------------------|----------------|------------------|----------------------|
| Liberty Road PBLO1    | 10.87                 | Falling        | Minor            | 13.15, Moderate      |
| Richmond Street NBRO1 | 6.75                  | Falling slowly | Minor            | 8.08 received, Minor |
| Mill Street PMSO1     | 13.08                 | Falling        | Major            | 13.19, Major         |
| Canal Road PCRO1      | 10.62                 | Rising         | Minor            | 10.62, Minor         |
| Kerrwood Lake KWDO1   | 941.41                | Rising slowly  | EAP Level 1      | 941.41               |

#### Pettibone Creek flood event: Bulletin No. 3

As of 13:00 EDT Wednesday 17 June 2026. Prepared by Evelyn Brown, EHI event desk. Event start 12:00 EDT Tuesday 16 June 2026.

Canal Road is now below flood stage at 9.87 ft. It crested at 11.39 ft at 08:00, Moderate.

Mill Street is falling quickly. It lost 1.2 ft between 09:30 and 09:45.

Kerrwood Lake is steady at 941.28 ft, just under the auxiliary spillway crest after a crest of 941.46 ft. EAP Level 1.

No rain since the early morning. All gages dry.

Field crews are out. Bulletin No. 4 will be the full event bulletin.

| **Station**           | **Stage or pool, ft** | **Trend**      | **Category now** | **Highest so far**   |
|-----------------------|-----------------------|----------------|------------------|----------------------|
| Liberty Road PBLO1    | 6.75                  | Falling        | None             | 13.15, Moderate      |
| Richmond Street NBRO1 | 5.69                  | Falling slowly | Action           | 8.08 received, Minor |
| Mill Street PMSO1     | 7.97                  | Falling        | None             | 13.19, Major         |
| Canal Road PCRO1      | 9.87                  | Falling        | Action           | 11.39, Moderate      |
| Kerrwood Lake KWDO1   | 941.28                | Steady         | EAP Level 1      | 941.46               |

## Data\_exchange\_plan\_Att\_C.docx

[Open the file](inputs/Data_exchange_plan_Att_C.docx) · Word document, 38 KB

#### Attachment C: Data exchange plan

Agreement PCFWC-2023-04 between the Pettibone Creek Flood Warning Council and Erieview Hydrometrics, Inc. Effective 1 April 2026. Reviewed with National Weather Service (NWS) Cleveland and the Ohio River Forecast Center (OHRFC).

##### C.1 Who gets what

| **Product**        | **Goes to**                                                                              | **Form**                           |
|--------------------|------------------------------------------------------------------------------------------|------------------------------------|
| Automatic feed     | NWS Cleveland, OHRFC                                                                     | SHEF, hourly, stage, pool and rain |
| Event bulletin     | Council emergency management coordinator, NWS Cleveland, OHRFC, member service directors | PDF, two letter pages at most      |
| Event transmission | NWS Cleveland, OHRFC                                                                     | SHEF, plain text                   |
| Event workbook     | Council, NWS Cleveland on request                                                        | .xlsx                              |

##### C.2 Event transmission

- SHEF version 2.2, English units, UTC, 15-minute values. Lines no longer than 80 characters. The file must be ready to ingest as it stands.

- The receiving databases post by station, element and time. Send values that are new and values that have changed. Do not resend values that were right the first time.

- File name: PCFWC_event_yyyymmdd_hhmmZ.shef.txt, where the time is the data cut-off.

| **Station** | **Element** | **Datum or basis carried by OHRFC** |
|-------------|-------------|-------------------------------------|
| PBLO1       | HG, QR, PC  | Gage datum                          |
| NBRO1       | HG, QR      | Gage datum                          |
| PMSO1       | HG, QR, PC  | Gage datum                          |
| PCRO1       | HG, QR, PC  | Gage datum                          |
| KWDO1       | HP, PC      | Project datum, NGVD 1929            |
| BNBO1       | PC          | Accumulator, zeroed 1 January       |

QR is not on the automatic feed. It is sent when NWS asks for it.

##### C.3 Event bulletin

- Local time (EDT), 24-hour clock, with the "as of" time at the top. Number follows the last one issued for the event.

- For each stream station: latest stage, change over the last 1 hour and 3 hours, flood category now, crest and its time, highest category reached. Latest flow and peak flow with time at rated stations.

- For the lake: latest pool, crest and its time, and where each stands against the Emergency Action Plan levels.

- For rain: total since the start of the event and the largest 1-hour amount at each gage.

- Every closure and action in the Flood Response Plan, Table 2: whether the stage was reached, when, and whether the condition to lift it has been met at the "as of" time.

##### C.4 Event workbook

- The full 15-minute record for the event, one row per time, as received and as released.

- The times each flood category and each Table 2 stage was first reached and last left.

- A list of every change made to a received value: station, period, amount, reason and the evidence for it.

##### C.5 General

Any value in any product that is not a direct, good observation has to be recognizable as such by the person reading it. The event starts at the time the Council or EHI declares it and ends when all stations are below action stage.

## Event\_desk\_log.xlsx

[Open the file](inputs/Event_desk_log.xlsx) · Excel workbook, 7 KB

**Sheet: Event log**

| EHI event desk log - Pettibone Creek - event PC-2026-03 |   |   |   |   |
|---|---|---|---|---|
| Times are EDT |   |   |   |   |
| Date | Time | By | From / to | Entry |
| 6/16 | 11:50 | EB | NWS Cleveland | Flood watch from 18:00. 2 to 4 in. possible. |
| 6/16 | 12:00 | EB | Council | Event declared, start 12:00. G. Stephens notified. |
| 6/16 | 16:15 | EB | Network check | All stations reporting. Batteries good. |
| 6/16 | 19:10 | EB | Network | Rain started at all gages but the two lower ones. |
| 6/16 | 22:03 | EB | Network | Liberty Road just over action stage, going up fast. |
| 6/16 | 23:02 | EB | Distribution | Bulletin No. 1 sent. |
| 6/16 | 23:20 | EB | Bainbrook duty line | Liberty Road bridge closed by police at 23:15. |
| 6/16 | 23:50 | EB | Network | Richmond Street not heard since 23:15. Brecks Hill repeater on battery, AC out on the ridge. |
| 6/17 | 00:40 | EB | Council | G. Stephens asks if Liberty Road has levelled off. Told 13.15 and steady. |
| 6/17 | 01:30 | EB | Garrick Falls duty line | Asks for Canal Road. 7.08 and rising. |
| 6/17 | 02:55 | EB | Network | Brecks Hill back on AC. Richmond Street reporting from 03:00. |
| 6/17 | 04:10 | EB | Millgate | Riverbend ground floor being cleared. Police say creek came up fast in the last few minutes. |
| 6/17 | 04:40 | EB | Garrick Falls duty line | Canal Road underpass closed, barricades up. |
| 6/17 | 05:05 | EB | Distribution | Bulletin No. 2 sent. |
| 6/17 | 05:20 | EB | Council | G. Stephens asks if Kerrwood will go over the auxiliary spillway. Told it is just under and levelling off. |
| 6/17 | 05:50 | EB | E. Bowman, Millgate | At Mill Street bridge at first light. Large raft of timber against the piers. Cannot say how long it has been there. Bridge closed since 02:30. Wants an excavator from Garrick Falls. |
| 6/17 | 06:05 | EB | Field | Morrison and Burke sent to Mill Street for a measurement. |
| 6/17 | 06:40 | EB | Bainbrook duty line | Liberty Road bridge reopened 06:30, gage below 11.5 for over an hour. |
| 6/17 | 07:10 | JW | Field | Ratings workbook exported for the desk. Gilbert starts round of sites. |
| 6/17 | 09:15 | EB | R. Gilbert | Canal Road recorder was off against the wire weight. Reset. |
| 6/17 | 09:50 | EB | E. Bowman, Millgate | Excavator pulled the raft off the piers, started 09:30, opening clear by 09:45. |
| 6/17 | 10:30 | EB | NWS Cleveland | D. Mendez says flows will be wanted for tonight. Request to follow by email. |
| 6/17 | 11:50 | EB | M. Burke | Mmt 188 done at Canal Road. Plots off the rating. Z. Morrison to write it up. |
| 6/17 | 12:10 | EB | Millgate | Riverbend residents going back in. Mill Street bridge reopened 11:40. |
| 6/17 | 13:16 | EB | Distribution | Bulletin No. 3 sent. |
| 6/17 | 13:35 | EB | R. Gilbert | Kerrwood done. Recorder normal. Staff plates need a survey. Driving back. |
| 6/17 | 14:05 | EB | Network | Export run for Bulletin No. 4, cut-off 14:00. Desk handed over. |

## Field\_forms\_20260617.pdf

[Open the file](inputs/Field_forms_20260617.pdf) · PDF, 14 KB

```
--- page 1 of 8 ---
ERIEVIEW HYDROMETRICS, INC.   Field visit form FV-2
Form 17-01
Station PMSO1  Pettibone Cr at Mill St
Date 17 June 2026
Party Z. Morrison / M. Burke
Arrive (watch, EDT) 06:10
Leave 07:35
REFERENCE READINGS
Time
Recorder
Reference gage
Check bar
Note
06:15
12.38
12.39
22.42
06:38
12.17
-
-
start of mmt
07:22
11.75
-
-
end of mmt
07:30
11.68
11.68
-
CREST-STAGE GAGE
Cork line above bottom pin, ft water over gage, not read
DISCHARGE MEASUREMENT
Mmt no. 164
Start / end 06:38 / 07:22
Method ADCP tethered
Mean GH 11.97
Q meas, cfs 2,690
Rated Good
Q rating 9 3,673
Diff -26.8 %
Shift to rating -1.42
WORK DONE
ADCP from Old Towpath footbridge. 8 transects, moving-bed test OK.
REMARKS
Timber, root wads and a section of dock against the upstream face of Mill St
bridge, piers 1 and 2. Better than half the opening blocked. Water stands
about 1 1/2 ft higher upstream of the bridge than below it.
Bridge closed. Village crew on site, waiting on an excavator.
FV-2 rev. 2022. Scan to event desk same day.

--- page 2 of 8 ---
ERIEVIEW HYDROMETRICS, INC.   Field visit form FV-2
Form 17-02
Station PCRO1  Pettibone Cr at Canal Rd
Date 17 June 2026
Party R. Gilbert
Arrive (watch, EDT) 08:55
Leave 09:30
REFERENCE READINGS
Time
Recorder
Reference gage
Check bar
Note
09:02
11.33
10.71
24.18
09:12
10.67
10.67
-
after reset
09:25
10.65
10.65
-
CREST-STAGE GAGE
Cork line above bottom pin, ft 5.90
WORK DONE
Recorder reading 0.62 high against wire weight. Reset recorder to wire weight
at 09:10.
CSG read and re-corked.
REMARKS
Bubbler pressure and purge normal. No debris on orifice line. Crest has
passed.
Crest line on abutment matches cork.
FV-2 rev. 2022. Scan to event desk same day.

--- page 3 of 8 ---
ERIEVIEW HYDROMETRICS, INC.   Field visit form FV-2
Form 17-03
Station PBLO1  Pettibone Cr at Liberty Rd
Date 17 June 2026
Party R. Gilbert
Arrive (watch, EDT) 09:50
Leave 10:20
REFERENCE READINGS
Time
Recorder
Reference gage
Check bar
Note
09:58
7.83
7.84
-
10:15
7.72
7.72
-
CREST-STAGE GAGE
Cork line above bottom pin, ft 6.42
WORK DONE
CSG read and re-corked. Desiccant blue. Rain gage level and clear.
REMARKS
Grass and cornstalks in the upstream bridge rail. Traffic running on bridge.
Sensor and staff agree. No change made.
FV-2 rev. 2022. Scan to event desk same day.

--- page 4 of 8 ---
ERIEVIEW HYDROMETRICS, INC.   Field visit form FV-2
Form 17-04
Station BNBO1  Bainbrook Fire Station No. 2
Date 17 June 2026
Party R. Gilbert
Arrive (watch, EDT) 10:45
Leave 11:10
REFERENCE READINGS
Time
Recorder
Reference gage
Check bar
Note
10:50
17.84
can 3.71
-
since 15 June 14:40
CREST-STAGE GAGE
Cork line above bottom pin, ft none at site
WORK DONE
Cottonwood fluff matted over funnel screen. Cleaned. Dirt ring on funnel wall
about 4 in. above screen.
Can emptied 10:55. Tipping bucket moves freely. Not tipped.
REMARKS
Firefighters say hard rain stopped a little after midnight.
FV-2 rev. 2022. Scan to event desk same day.

--- page 5 of 8 ---
ERIEVIEW HYDROMETRICS, INC.   Field visit form FV-2
Form 17-05
Station PCRO1  Pettibone Cr at Canal Rd
Date 17 June 2026
Party Z. Morrison / M. Burke
Arrive (watch, EDT) 10:40
Leave 11:50
REFERENCE READINGS
Time
Recorder
Reference gage
Check bar
Note
10:45
10.42
10.42
-
10:54
10.38
-
-
start of mmt
11:36
10.23
-
-
end of mmt
11:45
10.19
10.18
-
CREST-STAGE GAGE
Cork line above bottom pin, ft see form 17-02
DISCHARGE MEASUREMENT
Mmt no. 188
Start / end 10:54 / 11:36
Method ADCP tethered
Mean GH 10.30
Q meas, cfs 2,880
Rated Good
Q rating 11 2,483
Diff +16.0 %
Shift to rating +0.64
WORK DONE
ADCP from Canal Rd bridge, downstream side. 8 transects, moving-bed test OK.
REMARKS
Plots well to the right of rating 11. Bed may have scoured at the bridge, hard
to see. Suggest carrying the shift from the start of the event until we can
check the ledge.
Underpass barricades in place. Water in the low spot.
FV-2 rev. 2022. Scan to event desk same day.

--- page 6 of 8 ---
ERIEVIEW HYDROMETRICS, INC.   Field visit form FV-2
Form 17-06
Station NBRO1  N Br Pettibone Cr at Richmond St
Date 17 June 2026
Party R. Gilbert
Arrive (watch, EDT) 11:25
Leave 11:50
REFERENCE READINGS
Time
Recorder
Reference gage
Check bar
Note
11:31
5.92
5.92
-
logger clock 10:31
11:45
5.87
5.86
-
CREST-STAGE GAGE
Cork line above bottom pin, ft none at site
WORK DONE
Logger downloaded at 11:33, table Stage15. Orifice purged.
REMARKS
High-water line of grass on culvert headwall, not measured. Lift station door
open, nobody about.
FV-2 rev. 2022. Scan to event desk same day.

--- page 7 of 8 ---
ERIEVIEW HYDROMETRICS, INC.   Field visit form FV-2
Form 17-07
Station PMSO1  Pettibone Cr at Mill St
Date 17 June 2026
Party Z. Morrison / M. Burke
Arrive (watch, EDT) 12:20
Leave 13:15
REFERENCE READINGS
Time
Recorder
Reference gage
Check bar
Note
12:25
8.15
8.15
22.42
12:38
8.09
-
-
start of mmt
13:08
7.93
-
-
end of mmt
CREST-STAGE GAGE
Cork line above bottom pin, ft 6.00
DISCHARGE MEASUREMENT
Mmt no. 165
Start / end 12:38 / 13:08
Method ADCP tethered
Mean GH 8.01
Q meas, cfs 1,310
Rated Good
Q rating 9 1,325
Diff -1.1 %
Shift to rating -0.03
WORK DONE
ADCP from Old Towpath footbridge. 8 transects, moving-bed test OK.
CSG read and re-corked.
REMARKS
Piers clear. Debris stacked on right bank.
FV-2 rev. 2022. Scan to event desk same day.

--- page 8 of 8 ---
ERIEVIEW HYDROMETRICS, INC.   Field visit form FV-2
Form 17-08
Station KWDO1  Kerrwood Lake at Kerrwood Dam
Date 17 June 2026
Party R. Gilbert
Arrive (watch, EDT) 12:35
Leave 13:05
REFERENCE READINGS
Time
Recorder
Reference gage
Check bar
Note
12:40
941.29
941.91
-
13:00
941.28
941.90
-
CREST-STAGE GAGE
Cork line above bottom pin, ft none at site
WORK DONE
Bubbler purge normal. Rain gage clear.
REMARKS
Staff reads 0.62 above recorder. Staff plates are old and were repainted in
2024. Left recorder alone.
Auxiliary spillway wet with grass laid over. Could not walk to the sill from
the tower side.
FV-2 rev. 2022. Scan to event desk same day.
```

## Flood\_response\_plan\_sec3\_5.pdf

[Open the file](inputs/Flood_response_plan_sec3_5.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Pettibone Creek Flood Warning Council - Flood Response Plan, 2025 edition, Sections 3 and 5 (extract)
11
Section 3. Gages, flood categories and actions
3.1 The Council acts on readings from the gages operated by its contractor. Flood categories are those agreed
with the National Weather Service. Flood stage is the bottom of the Minor category. A category is reached when
the gage height equals or exceeds the figure shown.
Table 1. Flood categories, gage height in feet
Gage
Action
Minor
Moderate
Major
PBLO1 Liberty Road
9.0
10.5
12.0
14.0
NBRO1 Richmond Street
5.5
6.5
8.5
9.5
PMSO1 Mill Street
8.0
9.5
11.0
12.5
PCRO1 Canal Road
8.0
10.0
11.0
13.0
3.2 Closures and other actions start when the gage height equals or exceeds the start stage. To lift a closure the
gage height must be below the lift stage at five 15-minute readings in a row, and any other condition in the last
column must be met. The service director of the municipality lifts the closure. The contractor reports the gage
condition and does not lift closures.
Table 2. Closures and actions
No.
Place and municipality
Gage
Start
stage,
ft
Action
Lift
stage,
ft
Other condition to lift
1
Liberty Road bridge,
Bainbrook
PBLO1
12.0
Close bridge
11.5
If the stage reached 14.0 ft
(low chord) at any time in the
event, the bridge stays closed
until the City bridge engineer
has inspected it
2
Hickory Lane, 9 houses,
Bainbrook
PBLO1
14.0
Advise residents to
leave; building check
after
10.5
Building official checks each
house before return
3
Richmond Street lift
station, Millgate
NBRO1
8.5
Shut down pumps,
isolate power
6.5
Electrician inspects motor
control center before restart
4
Mill Street bridge, Millgate
PMSO1
11.5
Close bridge
10.5
Debris cleared from deck and
piers
5
Riverbend Apartments,
64 units, Millgate
PMSO1
12.5
Evacuate ground floor
9.5
None
6
Canal Road underpass,
Garrick Falls
PCRO1
10.0
Close underpass
10.0
None
7
Towpath lot and trail,
Garrick Falls
PCRO1
8.0
Close lot and trail
7.5
Silt cleaned up
3.3 The low point of the Canal Road underpass is at gage height 9.9 ft. The road is not lit. In 2011 two vehicles
were lost in it after the barricades were taken down early.

--- page 2 of 2 ---
Pettibone Creek Flood Warning Council - Flood Response Plan, 2025 edition, Sections 3 and 5 (extract)
12
Section 5. Kerrwood Dam Emergency Action Plan:
summary for gage users
5.1 Kerrwood Dam is owned by the Council. It is a high-hazard dam 32 feet high, finished in 1974. The full
Emergency Action Plan (EAP) is held by the Council coordinator. All elevations in the EAP are project datum
(NGVD 1929), as on the construction drawings.
Table 5. EAP levels
Level
Pool elevation, ft
What it means
Notify
1 Unusual
940.50 and above
Pool high, principal spillway running,
no flow in auxiliary spillway
Council coordinator. Dam watch every 4
hours
2 Serious
941.50 and above
Flow in the auxiliary spillway.
Grassed cut can erode
At once: Council coordinator, NWS
Cleveland, City of Bainbrook and Village
of Millgate service directors. Dam watch
continuous until pool is below 941.50
3 Failure likely
944.50 and above, or
any breach
1.5 ft or less to top of dam
At once: 911, then as Level 2. Evacuate
Section 6 area
5.2 The level is declared by the Council coordinator on the pool reading or on a report from the dam. The
contractor reports the pool and the level it corresponds to.
5.3 Contacts. Council coordinator: Glenda Stephens. Village of Millgate service director: Earl Bowman. NWS
Cleveland service hydrologist: Dennis Mendez. City of Bainbrook and City of Garrick Falls service directors:
through the Council duty line.
```

## NBRO1\_logger\_TableStage\_20260617.dat

[Open the file](inputs/NBRO1_logger_TableStage_20260617.dat) · DAT file, 11 KB

```
"TOA5","NBRO1","CR300","19846","CR300.Std.10.05","CPU:NBR_stage_v7.CR300","30417","Stage15"
"TIMESTAMP","RECORD","BattV_Min","PTemp_C","Stage_ft"
"TS","RN","Volts","Deg C","feet"
"","","Min","Smp","Smp"
"2026-06-15 00:00:00",41877,12.81,17.65,2.89
"2026-06-15 00:15:00",41878,12.86,17.49,2.86
"2026-06-15 00:30:00",41879,12.84,17.22,2.84
"2026-06-15 00:45:00",41880,12.81,17.26,2.81
"2026-06-15 01:00:00",41881,12.86,17.24,2.78
"2026-06-15 01:15:00",41882,12.80,16.83,2.77
"2026-06-15 01:30:00",41883,12.85,17.04,2.74
"2026-06-15 01:45:00",41884,12.84,17.11,2.73
"2026-06-15 02:00:00",41885,12.82,17.05,2.70
"2026-06-15 02:15:00",41886,12.81,16.85,2.69
"2026-06-15 02:30:00",41887,12.85,17.24,2.68
"2026-06-15 02:45:00",41888,12.83,16.98,2.66
"2026-06-15 03:00:00",41889,12.82,16.97,2.65
"2026-06-15 03:15:00",41890,12.82,17.25,2.64
"2026-06-15 03:30:00",41891,12.86,17.52,2.62
"2026-06-15 03:45:00",41892,12.82,17.48,2.61
"2026-06-15 04:00:00",41893,12.82,17.59,2.60
"2026-06-15 04:15:00",41894,12.81,17.67,2.59
"2026-06-15 04:30:00",41895,12.84,18.07,2.58
"2026-06-15 04:45:00",41896,12.85,18.52,2.58
"2026-06-15 05:00:00",41897,12.81,18.49,2.57
"2026-06-15 05:15:00",41898,12.84,18.80,2.57
"2026-06-15 05:30:00",41899,12.81,19.22,2.55
"2026-06-15 05:45:00",41900,12.83,19.25,2.55
"2026-06-15 06:00:00",41901,12.81,19.47,2.55
"2026-06-15 06:15:00",41902,12.82,19.94,2.53
"2026-06-15 06:30:00",41903,12.83,20.04,2.53
"2026-06-15 06:45:00",41904,12.82,20.53,2.52
"2026-06-15 07:00:00",41905,12.81,20.81,2.52
"2026-06-15 07:15:00",41906,12.84,21.01,2.52
"2026-06-15 07:30:00",41907,12.85,21.41,2.51
"2026-06-15 07:45:00",41908,12.84,21.55,2.50
"2026-06-15 08:00:00",41909,12.86,21.87,2.50
"2026-06-15 08:15:00",41910,12.85,22.26,2.50
"2026-06-15 08:30:00",41911,12.82,22.58,2.49
"2026-06-15 08:45:00",41912,12.81,22.86,2.50
"2026-06-15 09:00:00",41913,12.85,23.10,2.50
"2026-06-15 09:15:00",41914,12.83,23.46,2.49
"2026-06-15 09:30:00",41915,12.84,23.93,2.48
"2026-06-15 09:45:00",41916,12.83,24.01,2.49
"2026-06-15 10:00:00",41917,12.84,24.42,2.47
"2026-06-15 10:15:00",41918,12.86,24.79,2.47
"2026-06-15 10:30:00",41919,12.85,24.80,2.48
"2026-06-15 10:45:00",41920,12.82,25.46,2.47
"2026-06-15 11:00:00",41921,12.85,25.65,2.47
"2026-06-15 11:15:00",41922,12.84,25.46,2.47
"2026-06-15 11:30:00",41923,12.85,25.80,2.46
"2026-06-15 11:45:00",41924,12.80,25.90,2.47
"2026-06-15 12:00:00",41925,12.84,26.34,2.46
"2026-06-15 12:15:00",41926,12.86,26.44,2.46
"2026-06-15 12:30:00",41927,12.84,26.49,2.46
"2026-06-15 12:45:00",41928,12.84,26.66,2.45
"2026-06-15 13:00:00",41929,12.83,26.64,2.45
"2026-06-15 13:15:00",41930,12.86,26.86,2.45
"2026-06-15 13:30:00",41931,12.86,26.93,2.45
"2026-06-15 13:45:00",41932,12.83,26.71,2.45
"2026-06-15 14:00:00",41933,12.81,26.85,2.45
"2026-06-15 14:15:00",41934,12.81,26.99,2.45
"2026-06-15 14:30:00",41935,12.82,27.09,2.44
"2026-06-15 14:45:00",41936,12.84,26.83,2.45
"2026-06-15 15:00:00",41937,12.84,26.75,2.44
"2026-06-15 15:15:00",41938,12.84,26.61,2.44
"2026-06-15 15:30:00",41939,12.84,26.60,2.43
"2026-06-15 15:45:00",41940,12.83,26.53,2.44
"2026-06-15 16:00:00",41941,12.82,26.51,2.43
"2026-06-15 16:15:00",41942,12.85,26.28,2.44
"2026-06-15 16:30:00",41943,12.82,25.96,2.43
"2026-06-15 16:45:00",41944,12.83,25.71,2.43
"2026-06-15 17:00:00",41945,12.81,25.48,2.44
"2026-06-15 17:15:00",41946,12.84,25.34,2.42
"2026-06-15 17:30:00",41947,12.83,24.92,2.42
"2026-06-15 17:45:00",41948,12.86,24.97,2.43
"2026-06-15 18:00:00",41949,12.82,24.45,2.43
"2026-06-15 18:15:00",41950,12.85,23.98,2.42
"2026-06-15 18:30:00",41951,12.85,23.96,2.42
"2026-06-15 18:45:00",41952,12.84,23.51,2.42
"2026-06-15 19:00:00",41953,12.84,23.55,2.42
"2026-06-15 19:15:00",41954,12.81,23.13,2.42
"2026-06-15 19:30:00",41955,12.86,22.65,2.42
"2026-06-15 19:45:00",41956,12.80,22.09,2.42
"2026-06-15 20:00:00",41957,12.85,22.03,2.42
"2026-06-15 20:15:00",41958,12.81,21.59,2.41
"2026-06-15 20:30:00",41959,12.84,21.42,2.41
"2026-06-15 20:45:00",41960,12.85,21.03,2.42
"2026-06-15 21:00:00",41961,12.84,20.73,2.42
"2026-06-15 21:15:00",41962,12.84,20.51,2.42
"2026-06-15 21:30:00",41963,12.82,20.08,2.42
"2026-06-15 21:45:00",41964,12.85,19.81,2.42
"2026-06-15 22:00:00",41965,12.83,19.57,2.41
"2026-06-15 22:15:00",41966,12.85,19.20,2.42
"2026-06-15 22:30:00",41967,12.85,19.32,2.41
"2026-06-15 22:45:00",41968,12.83,18.57,2.41
"2026-06-15 23:00:00",41969,12.81,18.67,2.41
"2026-06-15 23:15:00",41970,12.83,17.97,2.41
"2026-06-15 23:30:00",41971,12.82,18.10,2.41
"2026-06-15 23:45:00",41972,12.85,17.61,2.42
"2026-06-16 00:00:00",41973,12.84,17.63,2.41
"2026-06-16 00:15:00",41974,12.85,17.33,2.42
"2026-06-16 00:30:00",41975,12.81,17.38,2.40
"2026-06-16 00:45:00",41976,12.81,17.17,2.41
"2026-06-16 01:00:00",41977,12.86,17.34,2.41
"2026-06-16 01:15:00",41978,12.83,17.12,2.41
"2026-06-16 01:30:00",41979,12.81,17.09,2.40
"2026-06-16 01:45:00",41980,12.83,17.02,2.41
"2026-06-16 02:00:00",41981,12.83,16.66,2.41
"2026-06-16 02:15:00",41982,12.80,17.03,2.41
"2026-06-16 02:30:00",41983,12.85,17.31,2.40
"2026-06-16 02:45:00",41984,12.80,16.60,2.40
"2026-06-16 03:00:00",41985,12.81,17.29,2.40
"2026-06-16 03:15:00",41986,12.83,17.45,2.40
"2026-06-16 03:30:00",41987,12.83,17.27,2.40
"2026-06-16 03:45:00",41988,12.84,17.45,2.40
"2026-06-16 04:00:00",41989,12.82,17.68,2.40
"2026-06-16 04:15:00",41990,12.85,17.81,2.40
"2026-06-16 04:30:00",41991,12.83,17.92,2.40
"2026-06-16 04:45:00",41992,12.81,18.63,2.39
"2026-06-16 05:00:00",41993,12.84,18.71,2.40
"2026-06-16 05:15:00",41994,12.85,18.35,2.40
"2026-06-16 05:30:00",41995,12.81,18.84,2.40
"2026-06-16 05:45:00",41996,12.82,19.00,2.39
"2026-06-16 06:00:00",41997,12.81,19.49,2.39
"2026-06-16 06:15:00",41998,12.85,19.88,2.40
"2026-06-16 06:30:00",41999,12.83,20.22,2.40
"2026-06-16 06:45:00",42000,12.80,20.38,2.39
"2026-06-16 07:00:00",42001,12.85,20.58,2.39
"2026-06-16 07:15:00",42002,12.83,21.07,2.40
"2026-06-16 07:30:00",42003,12.84,21.30,2.39
"2026-06-16 07:45:00",42004,12.83,21.62,2.39
"2026-06-16 08:00:00",42005,12.84,21.92,2.39
"2026-06-16 08:15:00",42006,12.83,22.28,2.39
"2026-06-16 08:30:00",42007,12.83,22.90,2.39
"2026-06-16 08:45:00",42008,12.83,22.76,2.39
"2026-06-16 09:00:00",42009,12.83,23.41,2.40
"2026-06-16 09:15:00",42010,12.84,23.49,2.40
"2026-06-16 09:30:00",42011,12.80,24.06,2.39
"2026-06-16 09:45:00",42012,12.82,24.18,2.39
"2026-06-16 10:00:00",42013,12.85,24.59,2.39
"2026-06-16 10:15:00",42014,12.81,24.63,2.39
"2026-06-16 10:30:00",42015,12.85,25.14,2.39
"2026-06-16 10:45:00",42016,12.82,25.63,2.39
"2026-06-16 11:00:00",42017,12.84,25.33,2.40
"2026-06-16 11:15:00",42018,12.82,25.71,2.39
"2026-06-16 11:30:00",42019,12.82,26.18,2.39
"2026-06-16 11:45:00",42020,12.86,26.29,2.39
"2026-06-16 12:00:00",42021,12.81,26.50,2.40
"2026-06-16 12:15:00",42022,12.84,26.58,2.39
"2026-06-16 12:30:00",42023,12.83,26.70,2.39
"2026-06-16 12:45:00",42024,12.82,27.09,2.39
"2026-06-16 13:00:00",42025,12.80,26.91,2.39
"2026-06-16 13:15:00",42026,12.82,26.82,2.39
"2026-06-16 13:30:00",42027,12.84,27.06,2.39
"2026-06-16 13:45:00",42028,12.82,27.04,2.39
"2026-06-16 14:00:00",42029,12.83,26.75,2.40
"2026-06-16 14:15:00",42030,12.80,27.04,2.38
"2026-06-16 14:30:00",42031,12.85,26.92,2.38
"2026-06-16 14:45:00",42032,12.84,26.89,2.39
"2026-06-16 15:00:00",42033,12.80,27.10,2.40
"2026-06-16 15:15:00",42034,12.83,26.54,2.39
"2026-06-16 15:30:00",42035,12.83,26.94,2.39
"2026-06-16 15:45:00",42036,12.85,26.61,2.39
"2026-06-16 16:00:00",42037,12.83,26.32,2.39
"2026-06-16 16:15:00",42038,12.84,25.75,2.39
"2026-06-16 16:30:00",42039,12.84,26.25,2.38
"2026-06-16 16:45:00",42040,12.81,25.85,2.39
"2026-06-16 17:00:00",42041,12.82,25.49,2.38
"2026-06-16 17:15:00",42042,12.82,25.27,2.39
"2026-06-16 17:30:00",42043,12.86,25.15,2.39
"2026-06-16 17:45:00",42044,12.82,24.57,2.38
"2026-06-16 18:00:00",42045,12.80,24.30,2.39
"2026-06-16 18:15:00",42046,12.81,24.11,2.40
"2026-06-16 18:30:00",42047,12.81,23.67,2.44
"2026-06-16 18:45:00",42048,12.86,23.66,2.56
"2026-06-16 19:00:00",42049,12.86,23.47,2.79
"2026-06-16 19:15:00",42050,12.85,23.04,3.18
"2026-06-16 19:30:00",42051,12.84,23.05,3.67
"2026-06-16 19:45:00",42052,12.83,22.23,4.18
"2026-06-16 20:00:00",42053,12.85,22.18,4.65
"2026-06-16 20:15:00",42054,12.81,21.71,5.00
"2026-06-16 20:30:00",42055,12.80,21.47,5.26
"2026-06-16 20:45:00",42056,12.83,21.20,5.51
"2026-06-16 21:00:00",42057,12.81,20.67,5.81
"2026-06-16 21:15:00",42058,12.80,20.48,6.23
"2026-06-16 21:30:00",42059,12.83,20.36,6.73
"2026-06-16 21:45:00",42060,12.80,20.09,7.25
"2026-06-16 22:00:00",42061,12.84,19.52,7.72
"2026-06-16 22:15:00",42062,12.82,19.18,8.08
"2026-06-16 22:30:00",42063,12.82,19.00,8.34
"2026-06-16 22:45:00",42064,12.84,18.89,8.50
"2026-06-16 23:00:00",42065,12.85,18.49,8.57
"2026-06-16 23:15:00",42066,12.82,18.15,8.56
"2026-06-16 23:30:00",42067,12.80,17.94,8.49
"2026-06-16 23:45:00",42068,12.82,17.88,8.36
"2026-06-17 00:00:00",42069,12.82,17.42,8.21
"2026-06-17 00:15:00",42070,12.81,17.72,8.04
"2026-06-17 00:30:00",42071,12.82,17.62,7.87
"2026-06-17 00:45:00",42072,12.84,17.16,7.69
"2026-06-17 01:00:00",42073,12.83,17.02,7.53
"2026-06-17 01:15:00",42074,12.82,17.11,7.36
"2026-06-17 01:30:00",42075,12.84,16.82,7.21
"2026-06-17 01:45:00",42076,12.85,16.84,7.08
"2026-06-17 02:00:00",42077,12.83,17.12,6.97
"2026-06-17 02:15:00",42078,12.83,16.82,6.90
"2026-06-17 02:30:00",42079,12.80,17.01,6.85
"2026-06-17 02:45:00",42080,12.85,16.99,6.81
"2026-06-17 03:00:00",42081,12.84,17.00,6.80
"2026-06-17 03:15:00",42082,12.82,17.39,6.79
"2026-06-17 03:30:00",42083,12.81,17.28,6.78
"2026-06-17 03:45:00",42084,12.86,17.33,6.76
"2026-06-17 04:00:00",42085,12.86,17.85,6.75
"2026-06-17 04:15:00",42086,12.81,17.75,6.75
"2026-06-17 04:30:00",42087,12.83,18.02,6.73
"2026-06-17 04:45:00",42088,12.82,18.19,6.72
"2026-06-17 05:00:00",42089,12.81,18.61,6.70
"2026-06-17 05:15:00",42090,12.80,18.62,6.68
"2026-06-17 05:30:00",42091,12.85,18.65,6.66
"2026-06-17 05:45:00",42092,12.85,19.44,6.63
"2026-06-17 06:00:00",42093,12.83,19.47,6.60
"2026-06-17 06:15:00",42094,12.80,19.86,6.57
"2026-06-17 06:30:00",42095,12.82,19.84,6.53
"2026-06-17 06:45:00",42096,12.85,20.54,6.50
"2026-06-17 07:00:00",42097,12.82,20.65,6.46
"2026-06-17 07:15:00",42098,12.80,21.09,6.43
"2026-06-17 07:30:00",42099,12.81,21.15,6.39
"2026-06-17 07:45:00",42100,12.82,21.85,6.35
"2026-06-17 08:00:00",42101,12.86,21.87,6.31
"2026-06-17 08:15:00",42102,12.84,22.48,6.26
"2026-06-17 08:30:00",42103,12.80,22.71,6.23
"2026-06-17 08:45:00",42104,12.85,23.09,6.19
"2026-06-17 09:00:00",42105,12.81,23.34,6.15
"2026-06-17 09:15:00",42106,12.82,23.70,6.11
"2026-06-17 09:30:00",42107,12.83,23.66,6.07
"2026-06-17 09:45:00",42108,12.81,24.26,6.03
"2026-06-17 10:00:00",42109,12.81,24.75,5.99
"2026-06-17 10:15:00",42110,12.81,24.69,5.95
"2026-06-17 10:30:00",42111,12.82,25.05,5.92
```

## NWS\_request\_20260617.eml

[Open the file](inputs/NWS_request_20260617.eml) · email, 1 KB

```
From: "Dennis Mendez", "NWS Cleveland"
To: Event desk <eventdesk@erieviewhydrometrics.com>
Cc: "Glenda Stephens", "Pettibone Creek Flood Warning Council"
Date: Wed, 17 Jun 2026 13:12:00 -0400
Subject: Pettibone Creek: flows needed for tonight

Event desk,

OHRFC will restart its Pettibone Creek model this evening, ahead of the rain due after 21:00. For that we need from you:

1. Discharge to go with stage at the four rated gages: PBLO1, NBRO1, PMSO1 and PCRO1. 15-minute values, SHEF, from 2000Z on 16 June through your 1800Z reading today.

2. Any stage, pool or rain values from your hourly feed over the same period that have changed since you sent them. Also the Richmond Street stages we never got.

3. In the bulletin, the peak flow and the time of peak flow at each rated gage. The model's travel time from Mill Street to Canal Road looks too long to us, and we will reset it from the observed peaks. Please give the travel time you get between those two.

4. Rain: storm total and the largest 1-hour amount at each gage. We are checking radar estimates against the 1-hour amounts.

We load the file without looking at it line by line, so it has to be right.

Dennis Mendez
Service Hydrologist
National Weather Service, Cleveland
```

## Station\_manual\_rev14.docx

[Open the file](inputs/Station_manual_rev14.docx) · Word document, 41 KB

#### Station manual: Pettibone Creek flood-warning network

Operated by Erieview Hydrometrics, Inc. (EHI) for the Pettibone Creek Flood Warning Council under agreement PCFWC-2023-04. Maintained by Julie Warren, Field Operations. Revision 14, 29 May 2026. Replaces Rev. 13 (12 March 2026).

##### Network

| **ID** | **Station**                                     | **Area, sq mi** | **Measures** | **Rated** | **Stream miles to next station down** |
|--------|-------------------------------------------------|-----------------|--------------|-----------|---------------------------------------|
| PBLO1  | Pettibone Creek at Liberty Road                 | 18.3            | Stage, rain  | Yes       | 6.1 to PMSO1                          |
| KWDO1  | Kerrwood Lake at Kerrwood Dam                   | 9.1             | Pool, rain   | No        | 1.4 to NBRO1                          |
| NBRO1  | North Branch Pettibone Creek at Richmond Street | 11.7            | Stage        | Yes       | 3.8 to PMSO1                          |
| BNBO1  | Bainbrook Fire Station No. 2                    | \-              | Rain         | \-        | \-                                    |
| PMSO1  | Pettibone Creek at Mill Street                  | 44.2            | Stage, rain  | Yes       | 7.9 to PCRO1                          |
| PCRO1  | Pettibone Creek at Canal Road                   | 58.2            | Stage, rain  | Yes       | 1.1 to Cuyahoga River                 |

Pettibone Creek and the North Branch join 0.4 mile upstream of Mill Street.

##### Common to all stations

- Clocks. Loggers stay on Eastern Standard Time (UTC minus 5) all year. The base station converts to UTC on receipt. Field forms are written in watch time, which is Eastern Daylight Time in summer.

- Scan. 15-minute on-scan values. NBRO1 is heard through the Brecks Hill VHF repeater. All other stations go direct. Missed transmissions are not resent by the station. The logger keeps them.

- Rain gages. 8-inch tipping buckets, 0.01 in. per tip, transmitted as a running accumulator that is zeroed each January.

- Reference readings. Each visit takes the recorder, the reference gage and, where there is a wire-weight gage, the check bar. Crest-stage gages are cork and stick; the form records the cork line as distance above the bottom pin.

- Gage heights are in feet above gage datum unless stated.

##### PBLO1 Pettibone Creek at Liberty Road

| **Item**         | **Detail**                                                                                                                                             |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| Location         | Left bank, downstream side of Liberty Road bridge, City of Bainbrook. Shelter on wingwall.                                                             |
| Gage datum       | 862.14 ft NAVD 88                                                                                                                                      |
| Stage sensor     | Submersible pressure transducer, vented, SDI-12, range 0-5 psig, accuracy 0.1 % of full scale. Face of sensor at gage height 1.62 ft. Serial 71-20884. |
| Reference gage   | Porcelain staff, 3 sections, 1.0 to 13.5 ft, on right abutment                                                                                         |
| Crest-stage gage | On downstream wingwall. Bottom pin at gage height 7.85 ft (levels 22 Sept 2025)                                                                        |
| Control          | Riffle to about 5 ft, channel above. Right bank overflows at 11.0 ft                                                                                   |
| Structures       | Liberty Road bridge low chord at gage height 14.0 ft                                                                                                   |
| Rain gage        | On shelter roof, clear                                                                                                                                 |

**History**

| **Date**   | **By** | **Entry**                                                                                                                  |
|------------|--------|----------------------------------------------------------------------------------------------------------------------------|
| 2019-10-01 | JW     | Rating 6 put in use after 2019 bank work                                                                                   |
| 2025-09-22 | ZM/MB  | Levels run. Staff and CSG pin within 0.01 ft. No change                                                                    |
| 2026-01-08 | RG     | Sensor reads 0.04 low against staff. Offset changed                                                                        |
| 2026-03-11 | RG     | Sensor 71-18402 (0-15 psig) failed wet-dry check, sent to factory. Replaced with spare 71-20884. Offset set to staff, 2.71 |
| 2026-04-04 | ZM/MB  | Mmt 142 at 7.92 ft. Recorder 7.92, staff 7.92                                                                              |
| 2026-05-27 | RG     | Mmt 143. Recorder 2.31, staff 2.31. Desiccant changed. Factory quotes 14 weeks on 71-18402                                 |

**Remarks**

Highest stage since installation in 2008 was 14.91 ft on 28 February 2011 (crest-stage gage).

Flow at the gage is not regulated.

##### NBRO1 North Branch Pettibone Creek at Richmond Street

| **Item**         | **Detail**                                                                                   |
|------------------|----------------------------------------------------------------------------------------------|
| Location         | Right bank, 40 ft upstream of Richmond Street culvert, Village of Millgate                   |
| Gage datum       | 851.07 ft NAVD 88                                                                            |
| Stage sensor     | Bubbler, range 0-15 psig, orifice at gage height 0.95 ft                                     |
| Reference gage   | Staff, 1.0 to 10.2 ft                                                                        |
| Crest-stage gage | None                                                                                         |
| Control          | Gravel riffle 60 ft downstream. Moves in high water; low-end shifts carried most of the time |
| Structures       | Richmond Street lift station 150 ft downstream, left bank                                    |

**History**

| **Date**   | **By** | **Entry**                                     |
|------------|--------|-----------------------------------------------|
| 2020-04-01 | JW     | Rating 4 put in use                           |
| 2025-10-21 | ZM/MB  | Levels run. No change                         |
| 2026-04-08 | RG     | Riffle fuller by eye after 4 April high water |
| 2026-05-12 | RG     | Mmt 119. Shift curve VS-7 started             |
| 2026-05-27 | RG     | Mmt 121 on VS-7. Recorder 2.36, staff 2.36    |

**Remarks**

Flow is affected by releases at Kerrwood Dam, 1.4 miles upstream. The principal spillway is uncontrolled.

Radio path is marginal. If Brecks Hill is down, nothing is heard from this station.

##### KWDO1 Kerrwood Lake at Kerrwood Dam

| **Item**            | **Detail**                                                                                                                                                                                 |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Location            | Intake tower, Kerrwood Dam, Pettibone Creek Flood Warning Council, owner                                                                                                                   |
| Pool sensor         | Bubbler, range 0-15 psig. Transmits elevation in feet                                                                                                                                      |
| Reference gage      | Enamel pool staff on intake tower, set to the 1974 construction drawings                                                                                                                   |
| Reference mark RM-2 | Bronze disk in left abutment wall. 946.31 ft on the 1974 construction drawings (NGVD 1929). 945.69 ft NAVD 88 by GNSS, 21 April 2026                                                       |
| Dam                 | Earthfill, 1974. Top of dam 946.0, auxiliary spillway crest 941.50, principal spillway weir 939.50 (1974 drawings). Auxiliary spillway is a grassed cut on the right abutment, 110 ft wide |
| Rain gage           | On tower walkway                                                                                                                                                                           |

**History**

| **Date**   | **By** | **Entry**                                                                                                       |
|------------|--------|-----------------------------------------------------------------------------------------------------------------|
| 2024-06-11 | JW     | Pool staff cleaned and repainted                                                                                |
| 2025-10-21 | ZM/MB  | Pool 939.14 on staff and recorder                                                                               |
| 2026-04-21 | ZM     | Bubbler replaced after line freeze damage. Elevation set from RM-2 by GNSS. Transmitting NAVD 88 from 14:30 EDT |
| 2026-05-28 | ZM     | Rain gage cleaned. Bubbler pressure normal. Pool staff not read, glare                                          |

**Remarks**

The lake is for flood storage and recreation. EHI has no part in operating the dam.

##### BNBO1 Bainbrook Fire Station No. 2

| **Item**         | **Detail**                                                                                                  |
|------------------|-------------------------------------------------------------------------------------------------------------|
| Location         | Behind the hose tower, City of Bainbrook. Two mature cottonwoods 90 ft west                                 |
| Gages            | 8-inch tipping bucket, and a standard 8-inch can 6 ft from it. The can is read and emptied by EHI on visits |
| Last calibration | 11 March 2026, 1 % low at 2 in./h                                                                           |
| Last visit       | 15 June 2026, RG. Can emptied 14:40 EDT. Tipping bucket funnel clear                                        |

##### PMSO1 Pettibone Creek at Mill Street

| **Item**         | **Detail**                                                                                                                   |
|------------------|------------------------------------------------------------------------------------------------------------------------------|
| Location         | Left bank, 60 ft upstream of Mill Street bridge, Village of Millgate                                                         |
| Gage datum       | 781.66 ft NAVD 88                                                                                                            |
| Stage sensor     | Bubbler, range 0-15 psig, orifice at gage height 1.10 ft                                                                     |
| Reference gage   | Type A wire-weight gage on Mill Street bridge, upstream rail. Check-bar elevation 22.416 ft gage datum (levels 22 Sept 2025) |
| Crest-stage gage | On left bank retaining wall at gage. Bottom pin at gage height 7.20 ft                                                       |
| Control          | Channel                                                                                                                      |
| Structures       | Mill Street bridge, three spans, two piers in the channel                                                                    |
| Rain gage        | On shelter mast                                                                                                              |

**History**

| **Date**   | **By** | **Entry**                                                 |
|------------|--------|-----------------------------------------------------------|
| 2021-10-01 | JW     | Rating 9 put in use                                       |
| 2025-09-22 | ZM/MB  | Levels run. No change                                     |
| 2026-01-14 | ZM/MB  | Mmt 161. Check bar 22.42                                  |
| 2026-04-04 | ZM/MB  | Mmt 162. Check bar 22.41                                  |
| 2026-05-28 | ZM     | Mmt 163. Check bar 22.42. Recorder 2.71, wire weight 2.71 |

**Remarks**

High-water measurements are made from the Old Towpath footbridge, 900 ft upstream. No inflow between.

Riverbend Apartments are on the right bank 200 to 700 ft upstream of the gage.

##### PCRO1 Pettibone Creek at Canal Road

| **Item**         | **Detail**                                                                                                                 |
|------------------|----------------------------------------------------------------------------------------------------------------------------|
| Location         | Right bank, 30 ft upstream of Canal Road bridge, City of Garrick Falls                                                     |
| Gage datum       | 641.38 ft NAVD 88                                                                                                          |
| Stage sensor     | Bubbler, range 0-15 psig, orifice at gage height 1.20 ft                                                                   |
| Reference gage   | Type A wire-weight gage on Canal Road bridge, upstream rail. Check-bar elevation 24.802 ft gage datum (levels 14 Oct 2025) |
| Crest-stage gage | On right bank, bolted to abutment. Bottom pin at gage height 5.50 ft (levels 14 Oct 2025)                                  |
| Control          | Channel; bedrock ledge 240 ft downstream                                                                                   |
| Structures       | Canal Road underpass (rail bridge) 350 ft upstream, right bank                                                             |
| Rain gage        | On shelter roof                                                                                                            |

**History**

| **Date**   | **By** | **Entry**                                                 |
|------------|--------|-----------------------------------------------------------|
| 2022-10-01 | JW     | Rating 11 put in use                                      |
| 2025-10-14 | RG     | Levels run. Check bar and CSG pin as listed. Mmt 184      |
| 2026-01-14 | ZM/MB  | Mmt 185. Check bar 24.80                                  |
| 2026-04-04 | ZM/MB  | Mmt 186. Check bar 24.80. Recorder 9.74, wire weight 9.74 |
| 2026-05-27 | RG     | Mmt 187. Check bar 24.80. Recorder 2.83, wire weight 2.83 |

**Remarks**

Not affected by the Cuyahoga River below a Cuyahoga stage seen about once in 50 years.

The wire-weight box was struck by a vehicle mirror in 2023 and the cover replaced.

## ratings\_shifts\_measurements.xlsx

[Open the file](inputs/ratings_shifts_measurements.xlsx) · Excel workbook, 81 KB

**Sheet: Index**

| Erieview Hydrometrics, Inc.  -  Pettibone Creek flood-warning network |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Active ratings, shifts and discharge measurements. Exported 2026-06-17 07:10 EDT by J. Warren |   |   |   |   |   |   |
| Station | Rating no. | In effect from | Table range, ft | Highest measured GH, ft | Highest measured Q, cfs | Remarks |
| PBLO1 | 6 | 2019-10-01 | 1.50 - 16.00 | 13.38 | 2250 | Section control to about 5 ft, channel above. Overbank break at 11.0 ft. Extended above 13.40 ft by slope-conveyance. |
| NBRO1 | 4 | 2020-04-01 | 1.80 - 11.00 | 8.94 | 830 | Gravel riffle control. Low end moves; carry shifts on the Shifts sheet. |
| PMSO1 | 9 | 2021-10-01 | 2.00 - 15.00 | 12.6 | 4200 | Channel control. Table is for free flow through the Mill Street bridge opening. |
| PCRO1 | 11 | 2022-10-01 | 2.00 - 14.50 | 12.71 | 4090 | Channel control, bedrock ledge 240 ft downstream of gage. Stable since 2022. |

**Sheet: PBLO1\_R6**

| Pettibone Creek at Liberty Road  (PBLO1) |   |
|---|---|
| Base rating 6, expanded. Gage height in ft, gage datum; discharge in cfs. Enter with gage height plus shift. |   |
| GH, ft | Q, cfs |
| 1.5 | 0.894 |
| 1.51 | 0.957 |
| 1.52 | 1.02 |
| 1.53 | 1.09 |
| 1.54 | 1.16 |
| 1.55 | 1.24 |
| 1.56 | 1.31 |
| 1.57 | 1.39 |
| 1.58 | 1.47 |
| 1.59 | 1.55 |
| 1.6 | 1.64 |
| 1.61 | 1.72 |
| 1.62 | 1.81 |
| 1.63 | 1.9 |
| 1.64 | 2 |
| 1.65 | 2.09 |
| 1.66 | 2.19 |
| 1.67 | 2.29 |
| 1.68 | 2.4 |
| 1.69 | 2.5 |
| 1.7 | 2.61 |
| 1.71 | 2.72 |
| 1.72 | 2.84 |
| 1.73 | 2.95 |
| 1.74 | 3.07 |
| 1.75 | 3.19 |
| 1.76 | 3.31 |
| 1.77 | 3.44 |
| 1.78 | 3.57 |
| 1.79 | 3.7 |
| 1.8 | 3.83 |
| 1.81 | 3.97 |
| 1.82 | 4.1 |
| 1.83 | 4.24 |
| 1.84 | 4.39 |
| 1.85 | 4.53 |
| 1.86 | 4.68 |
| 1.87 | 4.83 |
| 1.88 | 4.98 |
| 1.89 | 5.14 |
| 1.9 | 5.3 |
| 1.91 | 5.46 |
| 1.92 | 5.62 |
| 1.93 | 5.78 |
| 1.94 | 5.95 |
| 1.95 | 6.12 |
| 1.96 | 6.29 |
| 1.97 | 6.47 |
| 1.98 | 6.65 |
| 1.99 | 6.83 |
| 2 | 7.01 |
| 2.01 | 7.2 |
| 2.02 | 7.38 |
| 2.03 | 7.57 |
| 2.04 | 7.77 |
| 2.05 | 7.96 |
| 2.06 | 8.16 |

… (1,394 more rows in the original file)

**Sheet: NBRO1\_R4**

| North Branch Pettibone Creek at Richmond Street  (NBRO1) |   |
|---|---|
| Base rating 4, expanded. Gage height in ft, gage datum; discharge in cfs. Enter with gage height plus shift. |   |
| GH, ft | Q, cfs |
| 1.8 | 3.07 |
| 1.81 | 3.22 |
| 1.82 | 3.37 |
| 1.83 | 3.52 |
| 1.84 | 3.68 |
| 1.85 | 3.84 |
| 1.86 | 4 |
| 1.87 | 4.17 |
| 1.88 | 4.34 |
| 1.89 | 4.51 |
| 1.9 | 4.69 |
| 1.91 | 4.87 |
| 1.92 | 5.05 |
| 1.93 | 5.24 |
| 1.94 | 5.43 |
| 1.95 | 5.62 |
| 1.96 | 5.82 |
| 1.97 | 6.01 |
| 1.98 | 6.22 |
| 1.99 | 6.42 |
| 2 | 6.63 |
| 2.01 | 6.84 |
| 2.02 | 7.06 |
| 2.03 | 7.27 |
| 2.04 | 7.5 |
| 2.05 | 7.72 |
| 2.06 | 7.95 |
| 2.07 | 8.18 |
| 2.08 | 8.41 |
| 2.09 | 8.65 |
| 2.1 | 8.89 |
| 2.11 | 9.13 |
| 2.12 | 9.37 |
| 2.13 | 9.62 |
| 2.14 | 9.88 |
| 2.15 | 10.1 |
| 2.16 | 10.4 |
| 2.17 | 10.7 |
| 2.18 | 10.9 |
| 2.19 | 11.2 |
| 2.2 | 11.5 |
| 2.21 | 11.7 |
| 2.22 | 12 |
| 2.23 | 12.3 |
| 2.24 | 12.6 |
| 2.25 | 12.9 |
| 2.26 | 13.1 |
| 2.27 | 13.4 |
| 2.28 | 13.7 |
| 2.29 | 14 |
| 2.3 | 14.3 |
| 2.31 | 14.6 |
| 2.32 | 14.9 |
| 2.33 | 15.2 |
| 2.34 | 15.6 |
| 2.35 | 15.9 |
| 2.36 | 16.2 |

… (864 more rows in the original file)

**Sheet: PMSO1\_R9**

| Pettibone Creek at Mill Street  (PMSO1) |   |
|---|---|
| Base rating 9, expanded. Gage height in ft, gage datum; discharge in cfs. Enter with gage height plus shift. |   |
| GH, ft | Q, cfs |
| 2 | 3.7 |
| 2.01 | 3.9 |
| 2.02 | 4.1 |
| 2.03 | 4.31 |
| 2.04 | 4.53 |
| 2.05 | 4.75 |
| 2.06 | 4.97 |
| 2.07 | 5.21 |
| 2.08 | 5.44 |
| 2.09 | 5.69 |
| 2.1 | 5.94 |
| 2.11 | 6.19 |
| 2.12 | 6.45 |
| 2.13 | 6.72 |
| 2.14 | 6.99 |
| 2.15 | 7.26 |
| 2.16 | 7.55 |
| 2.17 | 7.84 |
| 2.18 | 8.13 |
| 2.19 | 8.43 |
| 2.2 | 8.74 |
| 2.21 | 9.05 |
| 2.22 | 9.36 |
| 2.23 | 9.69 |
| 2.24 | 10 |
| 2.25 | 10.4 |
| 2.26 | 10.7 |
| 2.27 | 11 |
| 2.28 | 11.4 |
| 2.29 | 11.7 |
| 2.3 | 12.1 |
| 2.31 | 12.5 |
| 2.32 | 12.9 |
| 2.33 | 13.2 |
| 2.34 | 13.6 |
| 2.35 | 14 |
| 2.36 | 14.4 |
| 2.37 | 14.8 |
| 2.38 | 15.2 |
| 2.39 | 15.7 |
| 2.4 | 16.1 |
| 2.41 | 16.5 |
| 2.42 | 16.9 |
| 2.43 | 17.4 |
| 2.44 | 17.8 |
| 2.45 | 18.3 |
| 2.46 | 18.7 |
| 2.47 | 19.2 |
| 2.48 | 19.7 |
| 2.49 | 20.2 |
| 2.5 | 20.6 |
| 2.51 | 21.1 |
| 2.52 | 21.6 |
| 2.53 | 22.1 |
| 2.54 | 22.6 |
| 2.55 | 23.1 |
| 2.56 | 23.7 |

… (1,244 more rows in the original file)

**Sheet: PCRO1\_R11**

| Pettibone Creek at Canal Road  (PCRO1) |   |
|---|---|
| Base rating 11, expanded. Gage height in ft, gage datum; discharge in cfs. Enter with gage height plus shift. |   |
| GH, ft | Q, cfs |
| 2 | 6.02 |
| 2.01 | 6.27 |
| 2.02 | 6.53 |
| 2.03 | 6.8 |
| 2.04 | 7.07 |
| 2.05 | 7.35 |
| 2.06 | 7.64 |
| 2.07 | 7.92 |
| 2.08 | 8.22 |
| 2.09 | 8.52 |
| 2.1 | 8.83 |
| 2.11 | 9.14 |
| 2.12 | 9.45 |
| 2.13 | 9.78 |
| 2.14 | 10.1 |
| 2.15 | 10.4 |
| 2.16 | 10.8 |
| 2.17 | 11.1 |
| 2.18 | 11.5 |
| 2.19 | 11.8 |
| 2.2 | 12.2 |
| 2.21 | 12.6 |
| 2.22 | 12.9 |
| 2.23 | 13.3 |
| 2.24 | 13.7 |
| 2.25 | 14.1 |
| 2.26 | 14.5 |
| 2.27 | 14.9 |
| 2.28 | 15.3 |
| 2.29 | 15.7 |
| 2.3 | 16.1 |
| 2.31 | 16.6 |
| 2.32 | 17 |
| 2.33 | 17.4 |
| 2.34 | 17.9 |
| 2.35 | 18.3 |
| 2.36 | 18.8 |
| 2.37 | 19.3 |
| 2.38 | 19.7 |
| 2.39 | 20.2 |
| 2.4 | 20.7 |
| 2.41 | 21.2 |
| 2.42 | 21.7 |
| 2.43 | 22.2 |
| 2.44 | 22.7 |
| 2.45 | 23.2 |
| 2.46 | 23.7 |
| 2.47 | 24.2 |
| 2.48 | 24.7 |
| 2.49 | 25.3 |
| 2.5 | 25.8 |
| 2.51 | 26.3 |
| 2.52 | 26.9 |
| 2.53 | 27.5 |
| 2.54 | 28 |
| 2.55 | 28.6 |
| 2.56 | 29.2 |

… (1,194 more rows in the original file)

**Sheet: Shifts**

| Variable shifts in effect. Straight line between points; hold the end value beyond them. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Station | Shift curve | In effect from | GH 1 | Shift 1 | GH 2 | Shift 2 | GH 3 | Shift 3 | Basis |
| PBLO1 | none | 2026-03-11 |   |   |   |   |   |   | Mmts 141-143 within 4 % of rating 6 |
| NBRO1 | VS-7 | 2026-05-12 | 2 | -0.2 | 3.5 | -0.12 | 6 | 0 | Mmts 119-121. Gravel deposited on riffle in April high water; washes out with stage. |
| PMSO1 | none | 2025-11-04 |   |   |   |   |   |   | Mmts 160-163 within 4 % of rating 9 |
| PCRO1 | none | 2025-10-14 |   |   |   |   |   |   | Mmts 184-187 within 3 % of rating 11 |

**Sheet: Measurements**

| Discharge measurements, last entries per station. 17 June field work not yet entered. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Station | Mmt no. | Date | Party | Method | Mean GH, ft | Q meas, cfs | Q rating (no shift), cfs | Diff, % | Rated |
| PBLO1 | 139 | 2025-09-24 | RG | Wading ADV | 2.06 | 8.27 | 8.16 | 1.3 | Good |
| PBLO1 | 140 | 2025-12-30 | ZM/MB | Wading ADV | 3.34 | 56.3 | 55.3 | 1.8 | Fair |
| PBLO1 | 141 | 2026-03-11 | RG | Wading ADV | 2.71 | 26.5 | 26.6 | -0.4 | Fair |
| PBLO1 | 142 | 2026-04-04 | ZM/MB | ADCP tethered | 7.92 | 607 | 612 | -0.8 | Good |
| PBLO1 | 143 | 2026-05-27 | RG | Wading ADV | 2.31 | 13.6 | 13.9 | -2.2 | Good |
| NBRO1 | 117 | 2025-11-04 | RG | Wading ADV | 2.52 | 21.4 | 21.7 | -1.4 | Good |
| NBRO1 | 118 | 2026-01-14 | ZM | Wading ADV | 3.18 | 51.2 | 52.3 | -2.1 | Good |
| NBRO1 | 119 | 2026-05-12 | RG | Wading ADV | 2.44 | 13 | 18.9 | -31.2 | Good |
| NBRO1 | 120 | 2026-05-19 | ZM/MB | Wading ADV | 3.46 | 60.4 | 69.1 | -12.6 | Good |
| NBRO1 | 121 | 2026-05-27 | RG | Wading ADV | 2.36 | 10.9 | 16.2 | -32.7 | Good |
| PMSO1 | 160 | 2025-11-04 | RG | Wading ADV | 2.66 | 29.2 | 29.2 | 0 | Fair |
| PMSO1 | 161 | 2026-01-14 | ZM/MB | ADCP tethered | 5.2 | 388 | 390 | -0.5 | Good |
| PMSO1 | 162 | 2026-04-04 | ZM/MB | ADCP tethered | 9.31 | 1991 | 1960 | 1.6 | Good |
| PMSO1 | 163 | 2026-05-28 | ZM | Wading ADV | 2.71 | 32.7 | 32.2 | 1.6 | Good |
| PCRO1 | 184 | 2025-10-14 | RG | Wading ADV | 2.58 | 30 | 30.3 | -1 | Good |
| PCRO1 | 185 | 2026-01-14 | ZM/MB | ADCP tethered | 5.88 | 574 | 574 | 0 | Good |
| PCRO1 | 186 | 2026-04-04 | ZM/MB | ADCP tethered | 9.74 | 2112 | 2163 | -2.4 | Fair |
| PCRO1 | 187 | 2026-05-27 | RG | Wading ADV | 2.83 | 46.7 | 47 | -0.6 | Good |

## shef\_outbound\_log.txt

[Open the file](inputs/shef_outbound_log.txt) · text, 19 KB

```
: ERIEVIEW HYDROMETRICS INC  BASE STATION PETTIBONE  OUTBOUND LOG
: SHEF 2.2  TO WFO CLE / OHRFC INGEST  AUTO BATCH HOURLY
: EXTRACT 2026-06-16 1200Z THRU 2026-06-17 1801Z
: BATCH 4411  SENT 2026-06-16 1246Z
.E PBLO1 260616 Z DH1200/HG/DIN15/ 2.34/ 2.34/ 2.34/ 2.34
.E PBLO1 260616 Z DH1200/PC/DIN15/ 14.58/ 14.58/ 14.58/ 14.58
.E NBRO1 260616 Z DH1200/HG/DIN15/ 2.39/ 2.40/ 2.39/ 2.39
.E KWDO1 260616 Z DH1200/HP/DIN15/ 938.84/ 938.84/ 938.84/ 938.84
.E KWDO1 260616 Z DH1200/PC/DIN15/ 15.42/ 15.42/ 15.42/ 15.42
.E BNBO1 260616 Z DH1200/PC/DIN15/ 14.18/ 14.18/ 14.18/ 14.18
.E PMSO1 260616 Z DH1200/HG/DIN15/ 2.86/ 2.86/ 2.86/ 2.85
.E PMSO1 260616 Z DH1200/PC/DIN15/ 14.86/ 14.86/ 14.86/ 14.86
.E PCRO1 260616 Z DH1200/HG/DIN15/ 3.10/ 3.10/ 3.10/ 3.09
.E PCRO1 260616 Z DH1200/PC/DIN15/ 13.29/ 13.29/ 13.29/ 13.29
: BATCH 4412  SENT 2026-06-16 1346Z
.E PBLO1 260616 Z DH1300/HG/DIN15/ 2.33/ 2.33/ 2.33/ 2.33
.E PBLO1 260616 Z DH1300/PC/DIN15/ 14.58/ 14.58/ 14.58/ 14.58
.E NBRO1 260616 Z DH1300/HG/DIN15/ 2.39/ 2.39/ 2.39/ 2.39
.E KWDO1 260616 Z DH1300/HP/DIN15/ 938.84/ 938.84/ 938.84/ 938.84
.E KWDO1 260616 Z DH1300/PC/DIN15/ 15.42/ 15.42/ 15.42/ 15.42
.E BNBO1 260616 Z DH1300/PC/DIN15/ 14.18/ 14.18/ 14.18/ 14.18
.E PMSO1 260616 Z DH1300/HG/DIN15/ 2.85/ 2.86/ 2.85/ 2.84
.E PMSO1 260616 Z DH1300/PC/DIN15/ 14.86/ 14.86/ 14.86/ 14.86
.E PCRO1 260616 Z DH1300/HG/DIN15/ 3.09/ 3.07/ 3.09/ 3.07
.E PCRO1 260616 Z DH1300/PC/DIN15/ 13.29/ 13.29/ 13.29/ 13.29
: BATCH 4413  SENT 2026-06-16 1446Z
.E PBLO1 260616 Z DH1400/HG/DIN15/ 2.33/ 2.31/ 2.33/ 2.33
.E PBLO1 260616 Z DH1400/PC/DIN15/ 14.58/ 14.58/ 14.58/ 14.58
.E NBRO1 260616 Z DH1400/HG/DIN15/ 2.40/ 2.40/ 2.39/ 2.39
.E KWDO1 260616 Z DH1400/HP/DIN15/ 938.85/ 938.84/ 938.85/ 938.85
.E KWDO1 260616 Z DH1400/PC/DIN15/ 15.42/ 15.42/ 15.42/ 15.42
.E BNBO1 260616 Z DH1400/PC/DIN15/ 14.18/ 14.18/ 14.18/ 14.18
.E PMSO1 260616 Z DH1400/HG/DIN15/ 2.84/ 2.85/ 2.85/ 2.83
.E PMSO1 260616 Z DH1400/PC/DIN15/ 14.86/ 14.86/ 14.86/ 14.86
.E PCRO1 260616 Z DH1400/HG/DIN15/ 3.06/ 3.06/ 3.06/ 3.05
.E PCRO1 260616 Z DH1400/PC/DIN15/ 13.29/ 13.29/ 13.29/ 13.29
: BATCH 4414  SENT 2026-06-16 1546Z
.E PBLO1 260616 Z DH1500/HG/DIN15/ 2.32/ 2.32/ 2.31/ 2.32
.E PBLO1 260616 Z DH1500/PC/DIN15/ 14.58/ 14.58/ 14.58/ 14.58
.E NBRO1 260616 Z DH1500/HG/DIN15/ 2.39/ 2.39/ 2.39/ 2.39
.E KWDO1 260616 Z DH1500/HP/DIN15/ 938.84/ 938.84/ 938.84/ 938.84
.E KWDO1 260616 Z DH1500/PC/DIN15/ 15.42/ 15.42/ 15.42/ 15.42
.E BNBO1 260616 Z DH1500/PC/DIN15/ 14.18/ 14.18/ 14.18/ 14.18
.E PMSO1 260616 Z DH1500/HG/DIN15/ 2.84/ 2.83/ 2.83/ 2.83
.E PMSO1 260616 Z DH1500/PC/DIN15/ 14.86/ 14.86/ 14.86/ 14.86
.E PCRO1 260616 Z DH1500/HG/DIN15/ 3.05/ 3.04/ 3.03/ 3.04
.E PCRO1 260616 Z DH1500/PC/DIN15/ 13.29/ 13.29/ 13.29/ 13.29
: BATCH 4415  SENT 2026-06-16 1646Z
.E PBLO1 260616 Z DH1600/HG/DIN15/ 2.31/ 2.31/ 2.32/ 2.31
.E PBLO1 260616 Z DH1600/PC/DIN15/ 14.58/ 14.58/ 14.58/ 14.58
.E NBRO1 260616 Z DH1600/HG/DIN15/ 2.40/ 2.39/ 2.39/ 2.39
.E KWDO1 260616 Z DH1600/HP/DIN15/ 938.85/ 938.84/ 938.85/ 938.84
.E KWDO1 260616 Z DH1600/PC/DIN15/ 15.42/ 15.42/ 15.42/ 15.42
.E BNBO1 260616 Z DH1600/PC/DIN15/ 14.18/ 14.18/ 14.18/ 14.18
.E PMSO1 260616 Z DH1600/HG/DIN15/ 2.83/ 2.83/ 2.83/ 2.82
.E PMSO1 260616 Z DH1600/PC/DIN15/ 14.86/ 14.86/ 14.86/ 14.86
.E PCRO1 260616 Z DH1600/HG/DIN15/ 3.03/ 3.03/ 3.02/ 3.02
.E PCRO1 260616 Z DH1600/PC/DIN15/ 13.29/ 13.29/ 13.29/ 13.29
: BATCH 4416  SENT 2026-06-16 1746Z
.E PBLO1 260616 Z DH1700/HG/DIN15/ 2.31/ 2.31/ 2.31/ 2.31
.E PBLO1 260616 Z DH1700/PC/DIN15/ 14.58/ 14.58/ 14.58/ 14.58
.E NBRO1 260616 Z DH1700/HG/DIN15/ 2.40/ 2.39/ 2.39/ 2.39
.E KWDO1 260616 Z DH1700/HP/DIN15/ 938.85/ 938.83/ 938.84/ 938.85
.E KWDO1 260616 Z DH1700/PC/DIN15/ 15.42/ 15.42/ 15.42/ 15.42
.E BNBO1 260616 Z DH1700/PC/DIN15/ 14.18/ 14.18/ 14.18/ 14.18
.E PMSO1 260616 Z DH1700/HG/DIN15/ 2.83/ 2.82/ 2.81/ 2.82
.E PMSO1 260616 Z DH1700/PC/DIN15/ 14.86/ 14.86/ 14.86/ 14.86
.E PCRO1 260616 Z DH1700/HG/DIN15/ 3.02/ 3.02/ 3.01/ 3.01
.E PCRO1 260616 Z DH1700/PC/DIN15/ 13.29/ 13.29/ 13.29/ 13.29
: BATCH 4417  SENT 2026-06-16 1846Z
.E PBLO1 260616 Z DH1800/HG/DIN15/ 2.31/ 2.31/ 2.30/ 2.29
.E PBLO1 260616 Z DH1800/PC/DIN15/ 14.58/ 14.58/ 14.58/ 14.58
.E NBRO1 260616 Z DH1800/HG/DIN15/ 2.39/ 2.39/ 2.39/ 2.39
.E KWDO1 260616 Z DH1800/HP/DIN15/ 938.85/ 938.84/ 938.84/ 938.85
.E KWDO1 260616 Z DH1800/PC/DIN15/ 15.42/ 15.42/ 15.42/ 15.42
.E BNBO1 260616 Z DH1800/PC/DIN15/ 14.18/ 14.18/ 14.18/ 14.18
.E PMSO1 260616 Z DH1800/HG/DIN15/ 2.82/ 2.82/ 2.82/ 2.82
.E PMSO1 260616 Z DH1800/PC/DIN15/ 14.86/ 14.86/ 14.86/ 14.86
.E PCRO1 260616 Z DH1800/HG/DIN15/ 3.01/ 3.00/ 3.00/ 3.00
.E PCRO1 260616 Z DH1800/PC/DIN15/ 13.29/ 13.29/ 13.29/ 13.29
: BATCH 4418  SENT 2026-06-16 1946Z
.E PBLO1 260616 Z DH1900/HG/DIN15/ 2.30/ 2.29/ 2.28/ 2.30
.E PBLO1 260616 Z DH1900/PC/DIN15/ 14.58/ 14.58/ 14.58/ 14.58
.E NBRO1 260616 Z DH1900/HG/DIN15/ 2.40/ 2.38/ 2.38/ 2.39
.E KWDO1 260616 Z DH1900/HP/DIN15/ 938.84/ 938.85/ 938.85/ 938.84
.E KWDO1 260616 Z DH1900/PC/DIN15/ 15.42/ 15.42/ 15.42/ 15.42
.E BNBO1 260616 Z DH1900/PC/DIN15/ 14.18/ 14.18/ 14.18/ 14.18
.E PMSO1 260616 Z DH1900/HG/DIN15/ 2.81/ 2.81/ 2.81/ 2.81
.E PMSO1 260616 Z DH1900/PC/DIN15/ 14.86/ 14.86/ 14.86/ 14.86
.E PCRO1 260616 Z DH1900/HG/DIN15/ 3.00/ 2.98/ 2.98/ 2.98
.E PCRO1 260616 Z DH1900/PC/DIN15/ 13.29/ 13.29/ 13.29/ 13.29
: BATCH 4419  SENT 2026-06-16 2046Z
.E PBLO1 260616 Z DH2000/HG/DIN15/ 2.29/ 2.29/ 2.29/ 2.29
.E PBLO1 260616 Z DH2000/PC/DIN15/ 14.58/ 14.58/ 14.58/ 14.58
.E NBRO1 260616 Z DH2000/HG/DIN15/ 2.40/ 2.39/ 2.39/ 2.39
.E KWDO1 260616 Z DH2000/HP/DIN15/ 938.85/ 938.85/ 938.85/ 938.84
.E KWDO1 260616 Z DH2000/PC/DIN15/ 15.42/ 15.42/ 15.42/ 15.42
.E BNBO1 260616 Z DH2000/PC/DIN15/ 14.18/ 14.18/ 14.18/ 14.18
.E PMSO1 260616 Z DH2000/HG/DIN15/ 2.80/ 2.81/ 2.80/ 2.79
.E PMSO1 260616 Z DH2000/PC/DIN15/ 14.86/ 14.86/ 14.86/ 14.86
.E PCRO1 260616 Z DH2000/HG/DIN15/ 2.98/ 2.97/ 2.96/ 2.97
.E PCRO1 260616 Z DH2000/PC/DIN15/ 13.29/ 13.29/ 13.29/ 13.29
: BATCH 4420  SENT 2026-06-16 2146Z
.E PBLO1 260616 Z DH2100/HG/DIN15/ 2.29/ 2.28/ 2.29/ 2.28
.E PBLO1 260616 Z DH2100/PC/DIN15/ 14.58/ 14.58/ 14.58/ 14.58
.E NBRO1 260616 Z DH2100/HG/DIN15/ 2.39/ 2.39/ 2.38/ 2.39
.E KWDO1 260616 Z DH2100/HP/DIN15/ 938.85/ 938.84/ 938.85/ 938.85
.E KWDO1 260616 Z DH2100/PC/DIN15/ 15.42/ 15.42/ 15.42/ 15.42
.E BNBO1 260616 Z DH2100/PC/DIN15/ 14.18/ 14.18/ 14.18/ 14.18
.E PMSO1 260616 Z DH2100/HG/DIN15/ 2.80/ 2.79/ 2.79/ 2.79
.E PMSO1 260616 Z DH2100/PC/DIN15/ 14.86/ 14.86/ 14.86/ 14.86
.E PCRO1 260616 Z DH2100/HG/DIN15/ 2.96/ 2.96/ 2.96/ 2.95
.E PCRO1 260616 Z DH2100/PC/DIN15/ 13.29/ 13.29/ 13.29/ 13.29
: BATCH 4421  SENT 2026-06-16 2246Z
.E PBLO1 260616 Z DH2200/HG/DIN15/ 2.28/ 2.29/ 2.29/ 2.28
.E PBLO1 260616 Z DH2200/PC/DIN15/ 14.58/ 14.58/ 14.58/ 14.58
.E NBRO1 260616 Z DH2200/HG/DIN15/ 2.38/ 2.39/ 2.39/ 2.38
.E KWDO1 260616 Z DH2200/HP/DIN15/ 938.85/ 938.85/ 938.84/ 938.85
.E KWDO1 260616 Z DH2200/PC/DIN15/ 15.42/ 15.42/ 15.42/ 15.42
.E BNBO1 260616 Z DH2200/PC/DIN15/ 14.18/ 14.18/ 14.18/ 14.18
.E PMSO1 260616 Z DH2200/HG/DIN15/ 2.79/ 2.80/ 2.79/ 2.79
.E PMSO1 260616 Z DH2200/PC/DIN15/ 14.86/ 14.86/ 14.86/ 14.86
.E PCRO1 260616 Z DH2200/HG/DIN15/ 2.95/ 2.96/ 2.94/ 2.94
.E PCRO1 260616 Z DH2200/PC/DIN15/ 13.29/ 13.29/ 13.29/ 13.29
: BATCH 4422  SENT 2026-06-16 2346Z
.E PBLO1 260616 Z DH2300/HG/DIN15/ 2.29/ 2.30/ 2.41/ 2.74
.E PBLO1 260616 Z DH2300/PC/DIN15/ 14.60/ 14.66/ 14.84/ 15.01
.E NBRO1 260616 Z DH2300/HG/DIN15/ 2.39/ 2.40/ 2.44/ 2.56
.E KWDO1 260616 Z DH2300/HP/DIN15/ 938.85/ 938.85/ 938.84/ 938.85
.E KWDO1 260616 Z DH2300/PC/DIN15/ 15.43/ 15.47/ 15.53/ 15.73
.E BNBO1 260616 Z DH2300/PC/DIN15/ 14.19/ 14.22/ 14.30/ 14.43
.E PMSO1 260616 Z DH2300/HG/DIN15/ 2.79/ 2.79/ 2.79/ 2.80
.E PMSO1 260616 Z DH2300/PC/DIN15/ 14.86/ 14.89/ 14.97/ 15.18
.E PCRO1 260616 Z DH2300/HG/DIN15/ 2.95/ 2.94/ 2.93/ 2.94
.E PCRO1 260616 Z DH2300/PC/DIN15/ 13.29/ 13.30/ 13.36/ 13.47
: BATCH 4423  SENT 2026-06-17 0046Z
.E PBLO1 260617 Z DH0000/HG/DIN15/ 3.31/ 4.08/ 4.99/ 5.93
.E PBLO1 260617 Z DH0000/PC/DIN15/ 15.33/ 15.58/ 15.77/ 15.84
.E NBRO1 260617 Z DH0000/HG/DIN15/ 2.79/ 3.18/ 3.67/ 4.18
.E KWDO1 260617 Z DH0000/HP/DIN15/ 938.85/ 938.85/ 938.86/ 938.87
.E KWDO1 260617 Z DH0000/PC/DIN15/ 16.00/ 16.18/ 16.30/ 16.36
.E BNBO1 260617 Z DH0000/PC/DIN15/ 14.67/ 14.89/ 14.92/ 14.96
.E PMSO1 260617 Z DH0000/HG/DIN15/ 2.81/ 2.87/ 2.96/ 3.10
.E PMSO1 260617 Z DH0000/PC/DIN15/ 15.52/ 15.79/ 15.98/ 16.10
.E PCRO1 260617 Z DH0000/HG/DIN15/ 2.92/ 2.95/ 2.97/ 3.01
.E PCRO1 260617 Z DH0000/PC/DIN15/ 13.74/ 13.94/ 14.17/ 14.30
: BATCH 4424  SENT 2026-06-17 0146Z
.E PBLO1 260617 Z DH0100/HG/DIN15/ 6.77/ 7.51/ 8.11/ 8.61
.E PBLO1 260617 Z DH0100/PC/DIN15/ 15.97/ 16.16/ 16.44/ 16.77
.E NBRO1 260617 Z DH0100/HG/DIN15/ 4.65/ 5.00/ 5.26/ 5.51
.E KWDO1 260617 Z DH0100/HP/DIN15/ 938.89/ 938.91/ 938.95/ 938.99
.E KWDO1 260617 Z DH0100/PC/DIN15/ 16.44/ 16.53/ 16.77/ 17.09
.E BNBO1 260617 Z DH0100/PC/DIN15/ 15.00/ 15.04/ 15.09/ 15.16
.E PMSO1 260617 Z DH0100/HG/DIN15/ 3.30/ 3.52/ 3.76/ 4.07
.E PMSO1 260617 Z DH0100/PC/DIN15/ 16.15/ 16.23/ 16.42/ 16.63
.E PCRO1 260617 Z DH0100/HG/DIN15/ 3.07/ 3.15/ 3.26/ 3.39
.E PCRO1 260617 Z DH0100/PC/DIN15/ 14.37/ 14.42/ 14.49/ 14.64
: BATCH 4425  SENT 2026-06-17 0246Z
.E PBLO1 260617 Z DH0200/HG/DIN15/ 9.10/ 9.69/ 10.40/ 11.21
.E PBLO1 260617 Z DH0200/PC/DIN15/ 17.17/ 17.50/ 17.85/ 18.12
.E NBRO1 260617 Z DH0200/HG/DIN15/ 5.81/ 6.23/ 6.73/ 7.25
.E KWDO1 260617 Z DH0200/HP/DIN15/ 939.03/ 939.08/ 939.13/ 939.20
.E KWDO1 260617 Z DH0200/PC/DIN15/ 17.49/ 17.82/ 18.02/ 18.30
.E BNBO1 260617 Z DH0200/PC/DIN15/ 15.23/ 15.30/ 15.40/ 15.49
.E PMSO1 260617 Z DH0200/HG/DIN15/ 4.44/ 4.86/ 5.30/ 5.76
.E PMSO1 260617 Z DH0200/PC/DIN15/ 16.93/ 17.17/ 17.35/ 17.56
.E PCRO1 260617 Z DH0200/HG/DIN15/ 3.52/ 3.66/ 3.83/ 4.02
.E PCRO1 260617 Z DH0200/PC/DIN15/ 14.77/ 15.02/ 15.26/ 15.49
: BATCH 4426  SENT 2026-06-17 0346Z
.E PBLO1 260617 Z DH0300/HG/DIN15/ 11.94/ 12.64/ 13.15/ 13.15
.E PBLO1 260617 Z DH0300/PC/DIN15/ 18.40/ 18.53/ 18.61/ 18.68
.E NBRO1 260617 Z DH0300/HG/DIN15/ 7.72/ 8.08
.E KWDO1 260617 Z DH0300/HP/DIN15/ 939.28/ 939.38/ 939.50/ 939.63
.E KWDO1 260617 Z DH0300/PC/DIN15/ 18.55/ 18.78/ 18.98/ 19.10
.E BNBO1 260617 Z DH0300/PC/DIN15/ 15.59/ 15.71/ 15.83/ 15.93
.E PMSO1 260617 Z DH0300/HG/DIN15/ 6.24/ 6.71/ 7.19/ 7.68
.E PMSO1 260617 Z DH0300/PC/DIN15/ 17.74/ 17.92/ 18.07/ 18.19
.E PCRO1 260617 Z DH0300/HG/DIN15/ 4.22/ 4.45/ 4.69/ 4.96
.E PCRO1 260617 Z DH0300/PC/DIN15/ 15.63/ 15.83/ 15.99/ 16.07
: BATCH 4427  SENT 2026-06-17 0446Z
.E PBLO1 260617 Z DH0400/HG/DIN15/ 13.15/ 13.15/ 13.15/ 13.15
.E PBLO1 260617 Z DH0400/PC/DIN15/ 18.69/ 18.70/ 18.70/ 18.70
: NBRO1 HG NO REPORT THIS BATCH
.E KWDO1 260617 Z DH0400/HP/DIN15/ 939.77/ 939.93/ 940.07/ 940.22
.E KWDO1 260617 Z DH0400/PC/DIN15/ 19.15/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH0400/PC/DIN15/ 16.03/ 16.12/ 16.22/ 16.31
.E PMSO1 260617 Z DH0400/HG/DIN15/ 8.16/ 8.63/ 9.12/ 9.58
.E PMSO1 260617 Z DH0400/PC/DIN15/ 18.22/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH0400/HG/DIN15/ 5.24/ 5.52/ 5.82/ 6.12
.E PCRO1 260617 Z DH0400/PC/DIN15/ 16.16/ 16.19/ 16.20/ 16.20
: BATCH 4428  SENT 2026-06-17 0546Z
.E PBLO1 260617 Z DH0500/HG/DIN15/ 13.15/ 13.15/ 13.15/ 13.15
.E PBLO1 260617 Z DH0500/PC/DIN15/ 18.70/ 18.70/ 18.70/ 18.70
: NBRO1 HG NO REPORT THIS BATCH
.E KWDO1 260617 Z DH0500/HP/DIN15/ 940.35/ 940.50/ 940.62/ 940.73
.E KWDO1 260617 Z DH0500/PC/DIN15/ 19.16/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH0500/PC/DIN15/ 16.41/ 16.50/ 16.59/ 16.67
.E PMSO1 260617 Z DH0500/HG/DIN15/ 10.01/ 10.44/ 10.83/ 11.20
.E PMSO1 260617 Z DH0500/PC/DIN15/ 18.24/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH0500/HG/DIN15/ 6.42/ 6.75/ 7.08/ 7.39
.E PCRO1 260617 Z DH0500/PC/DIN15/ 16.20/ 16.20/ 16.20/ 16.20
: BATCH 4429  SENT 2026-06-17 0646Z
.E PBLO1 260617 Z DH0600/HG/DIN15/ 13.15/ 13.15/ 13.00/ 12.79
.E PBLO1 260617 Z DH0600/PC/DIN15/ 18.70/ 18.70/ 18.70/ 18.70
: NBRO1 HG NO REPORT THIS BATCH
.E KWDO1 260617 Z DH0600/HP/DIN15/ 940.83/ 940.92/ 941.00/ 941.07
.E KWDO1 260617 Z DH0600/PC/DIN15/ 19.16/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH0600/PC/DIN15/ 16.74/ 16.81/ 16.89/ 16.96
.E PMSO1 260617 Z DH0600/HG/DIN15/ 11.49/ 11.73/ 11.92/ 12.04
.E PMSO1 260617 Z DH0600/PC/DIN15/ 18.24/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH0600/HG/DIN15/ 7.70/ 8.01/ 8.32/ 8.63
.E PCRO1 260617 Z DH0600/PC/DIN15/ 16.20/ 16.20/ 16.20/ 16.20
: BATCH 4430  SENT 2026-06-17 0746Z
.E PBLO1 260617 Z DH0700/HG/DIN15/ 12.57/ 12.37/ 12.14/ 11.94
.E PBLO1 260617 Z DH0700/PC/DIN15/ 18.70/ 18.70/ 18.70/ 18.70
.E NBRO1 260617 Z DH0700/HG/DIN15/ 6.97/ 6.90/ 6.85/ 6.81
.E KWDO1 260617 Z DH0700/HP/DIN15/ 941.14/ 941.20/ 941.23/ 941.28
.E KWDO1 260617 Z DH0700/PC/DIN15/ 19.16/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH0700/PC/DIN15/ 17.02/ 17.07/ 17.14/ 17.20
.E PMSO1 260617 Z DH0700/HG/DIN15/ 12.11/ 12.13/ 12.11/ 12.06
.E PMSO1 260617 Z DH0700/PC/DIN15/ 18.24/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH0700/HG/DIN15/ 8.92/ 9.17/ 9.45/ 9.68
.E PCRO1 260617 Z DH0700/PC/DIN15/ 16.20/ 16.20/ 16.20/ 16.20
: BATCH 4431  SENT 2026-06-17 0846Z
.E PBLO1 260617 Z DH0800/HG/DIN15/ 11.71/ 11.51/ 11.29/ 11.09
.E PBLO1 260617 Z DH0800/PC/DIN15/ 18.70/ 18.70/ 18.70/ 18.70
.E NBRO1 260617 Z DH0800/HG/DIN15/ 6.80/ 6.79/ 6.78/ 6.76
.E KWDO1 260617 Z DH0800/HP/DIN15/ 941.32/ 941.34/ 941.36/ 941.39
.E KWDO1 260617 Z DH0800/PC/DIN15/ 19.16/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH0800/PC/DIN15/ 17.25/ 17.31/ 17.36/ 17.40
.E PMSO1 260617 Z DH0800/HG/DIN15/ 12.62/ 13.03/ 13.19/ 13.14
.E PMSO1 260617 Z DH0800/PC/DIN15/ 18.24/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH0800/HG/DIN15/ 9.91/ 10.11/ 10.29/ 10.47
.E PCRO1 260617 Z DH0800/PC/DIN15/ 16.20/ 16.20/ 16.20/ 16.20
: BATCH 4432  SENT 2026-06-17 0946Z
.E PBLO1 260617 Z DH0900/HG/DIN15/ 10.87/ 10.67/ 10.47/ 10.28
.E PBLO1 260617 Z DH0900/PC/DIN15/ 18.70/ 18.70/ 18.70/ 18.70
.E NBRO1 260617 Z DH0900/HG/DIN15/ 6.75/ 6.75/ 6.73/ 6.72
.E KWDO1 260617 Z DH0900/HP/DIN15/ 941.41/ 941.42/ 941.44/ 941.45
.E KWDO1 260617 Z DH0900/PC/DIN15/ 19.16/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH0900/PC/DIN15/ 17.45/ 17.49/ 17.54/ 17.57
.E PMSO1 260617 Z DH0900/HG/DIN15/ 13.08/ 12.95/ 12.81/ 12.68
.E PMSO1 260617 Z DH0900/PC/DIN15/ 18.24/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH0900/HG/DIN15/ 10.62/ 10.75/ 10.88/ 10.98
.E PCRO1 260617 Z DH0900/PC/DIN15/ 16.20/ 16.20/ 16.20/ 16.20
: BATCH 4433  SENT 2026-06-17 1046Z
.E PBLO1 260617 Z DH1000/HG/DIN15/ 10.08/ 9.90/ 9.73/ 9.55
.E PBLO1 260617 Z DH1000/PC/DIN15/ 18.70/ 18.70/ 18.70/ 18.70
.E NBRO1 260617 Z DH1000/HG/DIN15/ 6.70/ 6.68/ 6.66/ 6.63
.E KWDO1 260617 Z DH1000/HP/DIN15/ 941.45/ 941.45/ 941.45/ 941.46
.E KWDO1 260617 Z DH1000/PC/DIN15/ 19.16/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH1000/PC/DIN15/ 17.62/ 17.66/ 17.69/ 17.73
.E PMSO1 260617 Z DH1000/HG/DIN15/ 12.54/ 12.38/ 12.24/ 12.11
.E PMSO1 260617 Z DH1000/PC/DIN15/ 18.24/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH1000/HG/DIN15/ 11.07/ 11.15/ 11.21/ 11.27
.E PCRO1 260617 Z DH1000/PC/DIN15/ 16.20/ 16.20/ 16.20/ 16.20
: BATCH 4434  SENT 2026-06-17 1146Z
.E PBLO1 260617 Z DH1100/HG/DIN15/ 9.40/ 9.24/ 9.09/ 8.93
.E PBLO1 260617 Z DH1100/PC/DIN15/ 18.70/ 18.70/ 18.70/ 18.70
.E NBRO1 260617 Z DH1100/HG/DIN15/ 6.60/ 6.57/ 6.53/ 6.50
.E KWDO1 260617 Z DH1100/HP/DIN15/ 941.45/ 941.46/ 941.45/ 941.45
.E KWDO1 260617 Z DH1100/PC/DIN15/ 19.16/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH1100/PC/DIN15/ 17.77/ 17.79/ 17.82/ 17.84
.E PMSO1 260617 Z DH1100/HG/DIN15/ 11.97/ 11.82/ 11.68/ 11.56
.E PMSO1 260617 Z DH1100/PC/DIN15/ 18.24/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH1100/HG/DIN15/ 11.32/ 11.35/ 11.37/ 11.38
.E PCRO1 260617 Z DH1100/PC/DIN15/ 16.20/ 16.20/ 16.20/ 16.20
: BATCH 4435  SENT 2026-06-17 1246Z
.E PBLO1 260617 Z DH1200/HG/DIN15/ 8.79/ 8.66/ 8.53/ 8.40
.E PBLO1 260617 Z DH1200/PC/DIN15/ 18.70/ 18.70/ 18.70/ 18.70
.E NBRO1 260617 Z DH1200/HG/DIN15/ 6.46/ 6.43/ 6.39/ 6.35
.E KWDO1 260617 Z DH1200/HP/DIN15/ 941.45/ 941.44/ 941.43/ 941.43
.E KWDO1 260617 Z DH1200/PC/DIN15/ 19.16/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH1200/PC/DIN15/ 17.84/ 17.84/ 17.84/ 17.84
.E PMSO1 260617 Z DH1200/HG/DIN15/ 11.41/ 11.30/ 11.16/ 11.03
.E PMSO1 260617 Z DH1200/PC/DIN15/ 18.24/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH1200/HG/DIN15/ 11.39/ 11.39/ 11.37/ 11.36
.E PCRO1 260617 Z DH1200/PC/DIN15/ 16.20/ 16.20/ 16.20/ 16.20
: BATCH 4436  SENT 2026-06-17 1346Z
.E PBLO1 260617 Z DH1300/HG/DIN15/ 8.27/ 8.17/ 8.05/ 7.92
.E PBLO1 260617 Z DH1300/PC/DIN15/ 18.70/ 18.70/ 18.70/ 18.70
.E NBRO1 260617 Z DH1300/HG/DIN15/ 6.31/ 6.26/ 6.23/ 6.19
.E KWDO1 260617 Z DH1300/HP/DIN15/ 941.42/ 941.41/ 941.41/ 941.40
.E KWDO1 260617 Z DH1300/PC/DIN15/ 19.16/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH1300/PC/DIN15/ 17.84/ 17.84/ 17.84/ 17.84
.E PMSO1 260617 Z DH1300/HG/DIN15/ 10.91/ 10.79/ 10.67/ 9.50
.E PMSO1 260617 Z DH1300/PC/DIN15/ 18.24/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH1300/HG/DIN15/ 11.33/ 10.68/ 10.64/ 10.61
.E PCRO1 260617 Z DH1300/PC/DIN15/ 16.20/ 16.20/ 16.20/ 16.20
: BATCH 4437  SENT 2026-06-17 1446Z
.E PBLO1 260617 Z DH1400/HG/DIN15/ 7.82/ 7.72/ 7.61/ 7.52
.E PBLO1 260617 Z DH1400/PC/DIN15/ 18.70/ 18.70/ 18.70/ 18.70
.E NBRO1 260617 Z DH1400/HG/DIN15/ 6.15/ 6.11/ 6.07/ 6.03
.E KWDO1 260617 Z DH1400/HP/DIN15/ 941.39/ 941.38/ 941.37/ 941.37
.E KWDO1 260617 Z DH1400/PC/DIN15/ 19.16/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH1400/PC/DIN15/ 17.84/ 17.84/ 17.84/ 17.84
.E PMSO1 260617 Z DH1400/HG/DIN15/ 9.04/ 8.94/ 8.84/ 8.73
.E PMSO1 260617 Z DH1400/PC/DIN15/ 18.24/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH1400/HG/DIN15/ 10.57/ 10.52/ 10.48/ 10.42
.E PCRO1 260617 Z DH1400/PC/DIN15/ 16.20/ 16.20/ 16.20/ 16.20
: BATCH 4438  SENT 2026-06-17 1546Z
.E PBLO1 260617 Z DH1500/HG/DIN15/ 7.42/ 7.32/ 7.24/ 7.15
.E PBLO1 260617 Z DH1500/PC/DIN15/ 18.70/ 18.70/ 18.70/ 18.70
.E NBRO1 260617 Z DH1500/HG/DIN15/ 5.99/ 5.95/ 5.92/ 5.87
.E KWDO1 260617 Z DH1500/HP/DIN15/ 941.36/ 941.35/ 941.34/ 941.33
.E KWDO1 260617 Z DH1500/PC/DIN15/ 19.16/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH1500/PC/DIN15/ 17.84/ 17.84/ 17.84/ 17.84
.E PMSO1 260617 Z DH1500/HG/DIN15/ 8.64/ 8.56/ 8.47/ 8.38
.E PMSO1 260617 Z DH1500/PC/DIN15/ 18.24/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH1500/HG/DIN15/ 10.36/ 10.31/ 10.25/ 10.19
.E PCRO1 260617 Z DH1500/PC/DIN15/ 16.20/ 16.20/ 16.20/ 16.20
: BATCH 4439  SENT 2026-06-17 1646Z
.E PBLO1 260617 Z DH1600/HG/DIN15/ 7.07/ 6.99/ 6.91/ 6.83
.E PBLO1 260617 Z DH1600/PC/DIN15/ 18.70/ 18.70/ 18.70/ 18.70
.E NBRO1 260617 Z DH1600/HG/DIN15/ 5.84/ 5.81/ 5.77/ 5.73
.E KWDO1 260617 Z DH1600/HP/DIN15/ 941.32/ 941.31/ 941.30/ 941.29
.E KWDO1 260617 Z DH1600/PC/DIN15/ 19.16/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH1600/PC/DIN15/ 17.84/ 17.84/ 17.84/ 17.84
.E PMSO1 260617 Z DH1600/HG/DIN15/ 8.29/ 8.20/ 8.13/ 8.05
.E PMSO1 260617 Z DH1600/PC/DIN15/ 18.24/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH1600/HG/DIN15/ 10.13/ 10.07/ 10.00/ 9.94
.E PCRO1 260617 Z DH1600/PC/DIN15/ 16.20/ 16.20/ 16.20/ 16.20
: BATCH 4440  SENT 2026-06-17 1746Z
.E PBLO1 260617 Z DH1700/HG/DIN15/ 6.75/ 6.68/ 6.62/ 6.54
.E PBLO1 260617 Z DH1700/PC/DIN15/ 18.70/ 18.70/ 18.70/ 18.70
.E NBRO1 260617 Z DH1700/HG/DIN15/ 5.69/ 5.66/ 5.62/ 5.59
.E KWDO1 260617 Z DH1700/HP/DIN15/ 941.28/ 941.28/ 941.26/ 941.26
.E KWDO1 260617 Z DH1700/PC/DIN15/ 19.16/ 19.16/ 19.16/ 19.16
.E BNBO1 260617 Z DH1700/PC/DIN15/ 17.84/ 17.84/ 17.84/ 17.84
.E PMSO1 260617 Z DH1700/HG/DIN15/ 7.97/ 7.90/ 7.84/ 7.75
.E PMSO1 260617 Z DH1700/PC/DIN15/ 18.24/ 18.24/ 18.24/ 18.24
.E PCRO1 260617 Z DH1700/HG/DIN15/ 9.87/ 9.80/ 9.74/ 9.68
.E PCRO1 260617 Z DH1700/PC/DIN15/ 16.20/ 16.20/ 16.20/ 16.20
: BATCH 4441  SENT 2026-06-17 1801Z
.E PBLO1 260617 Z DH1800/HG/DIN15/ 6.46
.E PBLO1 260617 Z DH1800/PC/DIN15/ 18.70
.E NBRO1 260617 Z DH1800/HG/DIN15/ 5.56
.E KWDO1 260617 Z DH1800/HP/DIN15/ 941.25
.E KWDO1 260617 Z DH1800/PC/DIN15/ 19.16
.E BNBO1 260617 Z DH1800/PC/DIN15/ 17.84
.E PMSO1 260617 Z DH1800/HG/DIN15/ 7.69
.E PMSO1 260617 Z DH1800/PC/DIN15/ 18.24
.E PCRO1 260617 Z DH1800/HG/DIN15/ 9.60
.E PCRO1 260617 Z DH1800/PC/DIN15/ 16.20
```

## telemetry\_20260614-20260617.csv

[Open the file](inputs/telemetry_20260614-20260617.csv) · CSV table, 166 KB

| # EHI base station export  net=PETTIBONE  run 2026-06-17 18:06Z  tz=UTC  rows=15-min on-scan values as received |   |   |   |   |   |
|---|---|---|---|---|---|
| station | sensor | time\_utc | value | units | battery\_v |
| PBLO1 | STAGE | 2026-06-14 00:00 | 2.23 | ft | 12.91 |
| PBLO1 | PRECIP\_ACC | 2026-06-14 00:00 | 14.27 | in | 12.91 |
| NBRO1 | STAGE | 2026-06-14 00:00 | 2.31 | ft | 12.97 |
| KWDO1 | POOL | 2026-06-14 00:00 | 938.60 | ft | 12.97 |
| KWDO1 | PRECIP\_ACC | 2026-06-14 00:00 | 15.02 | in | 12.98 |
| BNBO1 | PRECIP\_ACC | 2026-06-14 00:00 | 13.88 | in | 12.91 |
| PMSO1 | STAGE | 2026-06-14 00:00 | 2.68 | ft | 12.94 |
| PMSO1 | PRECIP\_ACC | 2026-06-14 00:00 | 14.51 | in | 12.95 |
| PCRO1 | STAGE | 2026-06-14 00:00 | 2.67 | ft | 12.91 |
| PCRO1 | PRECIP\_ACC | 2026-06-14 00:00 | 12.96 | in | 12.92 |
| PBLO1 | STAGE | 2026-06-14 00:15 | 2.23 | ft | 12.91 |
| PBLO1 | PRECIP\_ACC | 2026-06-14 00:15 | 14.27 | in | 12.92 |
| NBRO1 | STAGE | 2026-06-14 00:15 | 2.31 | ft | 13.01 |
| KWDO1 | POOL | 2026-06-14 00:15 | 938.61 | ft | 12.98 |
| KWDO1 | PRECIP\_ACC | 2026-06-14 00:15 | 15.02 | in | 12.98 |
| BNBO1 | PRECIP\_ACC | 2026-06-14 00:15 | 13.88 | in | 12.91 |
| PMSO1 | STAGE | 2026-06-14 00:15 | 2.66 | ft | 12.94 |
| PMSO1 | PRECIP\_ACC | 2026-06-14 00:15 | 14.51 | in | 12.92 |
| PCRO1 | STAGE | 2026-06-14 00:15 | 2.67 | ft | 12.91 |
| PCRO1 | PRECIP\_ACC | 2026-06-14 00:15 | 12.96 | in | 12.91 |
| PBLO1 | STAGE | 2026-06-14 00:30 | 2.23 | ft | 12.91 |
| PBLO1 | PRECIP\_ACC | 2026-06-14 00:30 | 14.27 | in | 12.90 |
| NBRO1 | STAGE | 2026-06-14 00:30 | 2.31 | ft | 12.98 |
| KWDO1 | POOL | 2026-06-14 00:30 | 938.60 | ft | 12.98 |
| KWDO1 | PRECIP\_ACC | 2026-06-14 00:30 | 15.02 | in | 12.97 |
| BNBO1 | PRECIP\_ACC | 2026-06-14 00:30 | 13.88 | in | 12.90 |
| PMSO1 | STAGE | 2026-06-14 00:30 | 2.67 | ft | 12.93 |
| PMSO1 | PRECIP\_ACC | 2026-06-14 00:30 | 14.51 | in | 12.92 |
| PCRO1 | STAGE | 2026-06-14 00:30 | 2.67 | ft | 12.91 |
| PCRO1 | PRECIP\_ACC | 2026-06-14 00:30 | 12.96 | in | 12.90 |
| PBLO1 | STAGE | 2026-06-14 00:45 | 2.24 | ft | 12.93 |
| PBLO1 | PRECIP\_ACC | 2026-06-14 00:45 | 14.27 | in | 12.90 |
| NBRO1 | STAGE | 2026-06-14 00:45 | 2.32 | ft | 12.97 |
| KWDO1 | POOL | 2026-06-14 00:45 | 938.60 | ft | 12.97 |
| KWDO1 | PRECIP\_ACC | 2026-06-14 00:45 | 15.02 | in | 12.96 |
| BNBO1 | PRECIP\_ACC | 2026-06-14 00:45 | 13.88 | in | 12.94 |
| PMSO1 | STAGE | 2026-06-14 00:45 | 2.67 | ft | 12.94 |
| PMSO1 | PRECIP\_ACC | 2026-06-14 00:45 | 14.51 | in | 12.93 |
| PCRO1 | STAGE | 2026-06-14 00:45 | 2.67 | ft | 12.92 |
| PCRO1 | PRECIP\_ACC | 2026-06-14 00:45 | 12.96 | in | 12.92 |
| PBLO1 | STAGE | 2026-06-14 01:00 | 2.22 | ft | 12.93 |
| PBLO1 | PRECIP\_ACC | 2026-06-14 01:00 | 14.27 | in | 12.90 |
| NBRO1 | STAGE | 2026-06-14 01:00 | 2.31 | ft | 12.99 |
| KWDO1 | POOL | 2026-06-14 01:00 | 938.60 | ft | 12.96 |
| KWDO1 | PRECIP\_ACC | 2026-06-14 01:00 | 15.02 | in | 12.97 |
| BNBO1 | PRECIP\_ACC | 2026-06-14 01:00 | 13.88 | in | 12.91 |
| PMSO1 | STAGE | 2026-06-14 01:00 | 2.67 | ft | 12.95 |
| PMSO1 | PRECIP\_ACC | 2026-06-14 01:00 | 14.51 | in | 12.94 |
| PCRO1 | STAGE | 2026-06-14 01:00 | 2.67 | ft | 12.93 |
| PCRO1 | PRECIP\_ACC | 2026-06-14 01:00 | 12.96 | in | 12.90 |
| PBLO1 | STAGE | 2026-06-14 01:15 | 2.24 | ft | 12.92 |
| PBLO1 | PRECIP\_ACC | 2026-06-14 01:15 | 14.27 | in | 12.92 |
| NBRO1 | STAGE | 2026-06-14 01:15 | 2.32 | ft | 12.97 |
| KWDO1 | POOL | 2026-06-14 01:15 | 938.60 | ft | 12.96 |
| KWDO1 | PRECIP\_ACC | 2026-06-14 01:15 | 15.02 | in | 12.96 |
| BNBO1 | PRECIP\_ACC | 2026-06-14 01:15 | 13.88 | in | 12.90 |
| PMSO1 | STAGE | 2026-06-14 01:15 | 2.67 | ft | 12.92 |
| PMSO1 | PRECIP\_ACC | 2026-06-14 01:15 | 14.51 | in | 12.92 |

… (3,538 more rows in the original file)
