# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Alarm\_Event\_Log\_BBF\_2026-07.csv

[Open the file](inputs/Alarm_Event_Log_BBF_2026-07.csv) · CSV table, 962 KB

| # BUCKBRUSH FLAT GEOTHERMAL - DCS ALARM AND EVENT JOURNAL EXPORT |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| # Period 2026-07-01 00:00:00 to 2026-07-31 23:59:59 plant local time (PDT). Server BBF-AE01. Exported 2026-08-03 07:12 by nbegay |   |   |   |   |   |   |   |   |
| # State: ACT = already active at start of export; ALM = annunciated; ACK = acknowledged by console operator; RTN = returned to normal; EVT = command event (no annunciation) |   |   |   |   |   |   |   |   |
| Timestamp | Area | Tag | Type | State | Priority | Value | Limit | User |
| 2026-07-01 00:00:00 | WELL | FI-3041 | PVLO | ACT | M | 0 | 1400 |   |
| 2026-07-01 00:00:00 | WELL | FI-3054 | PVLO | ACT | H | 0.00 | 1.00 |   |
| 2026-07-01 00:00:00 | U1 | PDI-1262 | PVHI | ACT | M | 26.8 | 25.0 |   |
| 2026-07-01 00:00:00 | WELL | PI-3041 | PVLO | ACT | H | 2.0 | 95.0 |   |
| 2026-07-01 00:00:00 | INJ | PI-3112 | PVLO | ACT | H | 41.0 | 320.0 |   |
| 2026-07-01 00:00:00 | WELL | TI-3045 | BADPV | ACT | M | BAD |   |   |
| 2026-07-01 00:50:10 | U1 | VSH-1418 | DISC | ALM | M | HIGH |   |   |
| 2026-07-01 00:53:12 | U1 | VSH-1418 | DISC | ACK | M |   |   | dmiller |
| 2026-07-01 00:56:16 | U1 | VSH-1418 | DISC | RTN | M | NORMAL |   |   |
| 2026-07-01 00:57:56 | U2 | HS-2456 | CMD | EVT |   | STOP |   | STAGING |
| 2026-07-01 00:57:59 | U2 | XA-2456 | DISC | ALM | M | STOPPED |   |   |
| 2026-07-01 00:58:57 | U2 | XA-2456 | DISC | ACK | M |   |   | dmiller |
| 2026-07-01 01:07:48 | U2 | HS-2456 | CMD | EVT |   | START |   | STAGING |
| 2026-07-01 01:07:52 | U2 | XA-2456 | DISC | RTN | M | NORMAL |   |   |
| 2026-07-01 01:07:54 | U2 | VSH-2418 | DISC | ALM | M | HIGH |   |   |
| 2026-07-01 01:07:57 | U2 | VSH-2418 | DISC | RTN | M | NORMAL |   |   |
| 2026-07-01 01:10:48 | WELL | FI-3011 | PVLO | ALM | M | 1398 | 1400 |   |
| 2026-07-01 01:13:50 | U2 | HS-2456 | CMD | EVT |   | STOP |   | STAGING |
| 2026-07-01 01:13:51 | U2 | XA-2456 | DISC | ALM | M | STOPPED |   |   |
| 2026-07-01 01:14:00 | U2 | VSH-2418 | DISC | ACK | M |   |   | dmiller |
| 2026-07-01 01:14:00 | WELL | FI-3011 | PVLO | ACK | M |   | 1400 | dmiller |
| 2026-07-01 01:14:00 | U2 | XA-2456 | DISC | ACK | M |   |   | dmiller |
| 2026-07-01 01:16:15 | WELL | FI-3011 | PVLO | RTN | M | 1463 | 1400 |   |
| 2026-07-01 01:22:15 | U2 | HS-2456 | CMD | EVT |   | START |   | STAGING |
| 2026-07-01 01:22:17 | U2 | XA-2456 | DISC | RTN | M | NORMAL |   |   |
| 2026-07-01 01:22:19 | U2 | VSH-2418 | DISC | ALM | M | HIGH |   |   |
| 2026-07-01 01:22:26 | U2 | VSH-2418 | DISC | RTN | M | NORMAL |   |   |
| 2026-07-01 01:25:05 | U2 | VSH-2418 | DISC | ACK | M |   |   | dmiller |
| 2026-07-01 01:27:42 | INJ | FI-3122 | PVLO | ALM | M | 1782 | 1800 |   |
| 2026-07-01 01:27:49 | INJ | FI-3122 | PVLO | ACK | M |   | 1800 | dmiller |
| 2026-07-01 01:30:25 | INJ | FI-3122 | PVLO | RTN | M | 1915 | 1800 |   |
| 2026-07-01 01:31:49 | WELL | TI-3035 | PVLO | ALM | L | 293.7 | 294.0 |   |
| 2026-07-01 01:32:40 | U2 | HS-2456 | CMD | EVT |   | STOP |   | STAGING |
| 2026-07-01 01:32:42 | U2 | XA-2456 | DISC | ALM | M | STOPPED |   |   |
| 2026-07-01 01:33:32 | WELL | TI-3035 | PVLO | ACK | L |   | 294.0 | dmiller |
| 2026-07-01 01:33:32 | U2 | XA-2456 | DISC | ACK | M |   |   | dmiller |
| 2026-07-01 01:35:28 | WELL | TI-3035 | PVLO | RTN | L | 296.3 | 294.0 |   |
| 2026-07-01 01:39:25 | U2 | HS-2456 | CMD | EVT |   | START |   | STAGING |
| 2026-07-01 01:39:29 | U2 | VSH-2418 | DISC | ALM | M | HIGH |   |   |
| 2026-07-01 01:39:30 | U2 | XA-2456 | DISC | RTN | M | NORMAL |   |   |
| 2026-07-01 01:39:36 | U2 | VSH-2418 | DISC | RTN | M | NORMAL |   |   |
| 2026-07-01 01:40:20 | U2 | VSH-2418 | DISC | ACK | M |   |   | dmiller |
| 2026-07-01 01:45:14 | U2 | HS-2456 | CMD | EVT |   | STOP |   | STAGING |
| 2026-07-01 01:45:17 | U2 | XA-2456 | DISC | ALM | M | STOPPED |   |   |
| 2026-07-01 01:45:44 | U2 | XA-2456 | DISC | ACK | M |   |   | dmiller |
| 2026-07-01 01:51:51 | U2 | HS-2456 | CMD | EVT |   | START |   | STAGING |
| 2026-07-01 01:51:55 | U2 | XA-2456 | DISC | RTN | M | NORMAL |   |   |
| 2026-07-01 01:55:26 | U2 | HS-2456 | CMD | EVT |   | STOP |   | STAGING |
| 2026-07-01 01:55:27 | U2 | XA-2456 | DISC | ALM | M | STOPPED |   |   |
| 2026-07-01 01:56:47 | U2 | XA-2456 | DISC | ACK | M |   |   | dmiller |
| 2026-07-01 02:06:48 | U2 | HS-2456 | CMD | EVT |   | START |   | STAGING |
| 2026-07-01 02:06:51 | U2 | XA-2456 | DISC | RTN | M | NORMAL |   |   |
| 2026-07-01 02:06:53 | U2 | VSH-2418 | DISC | ALM | M | HIGH |   |   |
| 2026-07-01 02:06:59 | U2 | VSH-2418 | DISC | RTN | M | NORMAL |   |   |
| 2026-07-01 02:09:26 | U2 | VSH-2418 | DISC | ACK | M |   |   | dmiller |
| 2026-07-01 02:10:00 | WELL | FI-3052 | PVLO | ALM | H | 0.98 | 1.00 |   |

… (17,577 more rows in the original file)

## BBF-IC-DB-002\_Master\_Alarm\_Database\_rev7.xlsx

[Open the file](inputs/BBF-IC-DB-002_Master_Alarm_Database_rev7.xlsx) · Excel workbook, 38 KB

**Sheet: MADB**

| BUCKBRUSH FLAT GEOTHERMAL PLANT - MASTER ALARM DATABASE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Document BBF-IC-DB-002   Rev 7   Issued 2026-02-19   Matches DCS configuration as loaded 2026-02-24   Custodian: N. Begay, I&amp;C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Area | Tag | Type | Description | EU | Range low | Range high | Normal low | Normal high | Alarm limit | Next limit | Deadband (EU) | On-delay (s) | Off-delay (s) | Priority |
| 1 | U1 | LIC-1120 | PVLO | U1 VAPORIZER LEVEL | % | 0 | 100 | 46 | 52 | 45 | 25 (LOLO trip) | 0.2 | 0 | 0 | H |
| 2 | U1 | LIC-1120 | PVHI | U1 VAPORIZER LEVEL | % | 0 | 100 | 46 | 52 | 60 | 75 (HIHI trip) | 0.2 | 0 | 0 | H |
| 3 | U1 | LALL-1121 | DISC | U1 VAPORIZER LEVEL LOLO TRIP |   |   |   |   |   | TRIP |   |   | 0 | 0 | H |
| 4 | U1 | PI-1110 | PVHI | U1 VAPORIZER PRESSURE | psig | 0 | 400 | 195 | 240 | 255 | 270 (HIHI trip) | 4 | 10 | 0 | H |
| 5 | U1 | TI-1111 | PVLO | U1 VAPOR OUTLET TEMP | degF | 0 | 400 | 246 | 262 | 238 |   | 2 | 30 | 0 | M |
| 6 | U1 | TI-1105 | PVLO | U1 BRINE INLET TEMP | degF | 0 | 400 | 298 | 312 | 290 |   | 2 | 60 | 0 | L |
| 7 | U1 | TI-1106 | PVLO | U1 BRINE OUTLET TEMP | degF | 0 | 400 | 158 | 172 | 152 |   | 2 | 60 | 0 | M |
| 8 | U1 | FI-1104 | PVLO | U1 BRINE FLOW | gpm | 0 | 4000 | 2700 | 3150 | 2300 | 1800 (LOLO trip) | 100 | 15 | 0 | H |
| 9 | U1 | PDI-1107 | PVHI | U1 PREHEATER BRINE DP | psi | 0 | 60 | 12 | 24 | 30 |   | 1 | 60 | 0 | L |
| 10 | U1 | PI-1130A | PVHI | U1 CONDENSER PRESSURE XMTR A | psia | 0 | 50 | 14 | 27 | 28 | 34 (HIHI trip on PY) | 0.1 | 0 | 0 | H |
| 11 | U1 | PI-1130B | PVHI | U1 CONDENSER PRESSURE XMTR B | psia | 0 | 50 | 14 | 27 | 28 | 34 (HIHI trip on PY) | 0.1 | 0 | 0 | M |
| 12 | U1 | PY-1130 | PVHIHI | U1 CONDENSER PRESSURE HIGH-SELECT | psia | 0 | 50 | 14 | 27 | 34 | TRIP | 0.5 | 2 | 0 | H |
| 13 | U1 | TI-1131 | PVHI | U1 CONDENSATE TEMP | degF | 0 | 200 | 62 | 116 | 124 |   | 1 | 60 | 0 | L |
| 14 | U1 | LIC-1140 | PVLO | U1 RECEIVER LEVEL | % | 0 | 100 | 42 | 62 | 30 | 15 (LOLO trip) | 2 | 30 | 0 | H |
| 15 | U1 | LIC-1140 | PVHI | U1 RECEIVER LEVEL | % | 0 | 100 | 42 | 62 | 78 |   | 2 | 60 | 0 | M |
| 16 | U1 | XA-1150A | DISC | U1 FEED PUMP A TRIPPED |   |   |   |   |   | TRIP |   |   | 0 | 0 | H |
| 17 | U1 | TI-1152A | PVHI | U1 FEED PUMP A MTR BRG TEMP | degF | 0 | 300 | 110 | 165 | 185 | 200 (trip) | 3 | 10 | 0 | M |
| 18 | U1 | LI-1155A | PVLO | U1 FEED PUMP A SEAL POT LEVEL | % | 0 | 100 | 50 | 80 | 35 |   | 5 | 60 | 0 | H |
| 19 | U1 | XA-1150B | DISC | U1 FEED PUMP B TRIPPED |   |   |   |   |   | TRIP |   |   | 0 | 0 | H |
| 20 | U1 | TI-1152B | PVHI | U1 FEED PUMP B MTR BRG TEMP | degF | 0 | 300 | 110 | 165 | 185 | 200 (trip) | 3 | 10 | 0 | M |
| 21 | U1 | LI-1155B | PVLO | U1 FEED PUMP B SEAL POT LEVEL | % | 0 | 100 | 50 | 80 | 35 |   | 5 | 60 | 0 | H |
| 22 | U1 | PI-1151 | PVLO | U1 FEED PUMP DISCH PRESSURE | psig | 0 | 600 | 300 | 345 | 270 |   | 8 | 15 | 0 | H |
| 23 | U1 | SI-1200 | PVHI | U1 TURBINE SPEED | rpm | 0 | 2500 | 1795 | 1805 | 1890 | 1980 (overspeed trip) | 5 | 0 | 0 | H |
| 24 | U1 | VI-1211 | PVHI | U1 TURBINE DE VIB | mil pp | 0 | 10 | 0.8 | 2.2 | 3.5 | 5.0 (trip) | 0.2 | 3 | 0 | H |
| 25 | U1 | VI-1212 | PVHI | U1 TURBINE NDE VIB | mil pp | 0 | 10 | 0.8 | 2.2 | 3.5 | 5.0 (trip) | 0.2 | 3 | 0 | H |
| 26 | U1 | VI-1217 | PVHI | U1 GENERATOR DE VIB | mil pp | 0 | 10 | 0.8 | 2.2 | 3.5 | 5.0 (trip) | 0.2 | 3 | 0 | H |
| 27 | U1 | TI-1213 | PVHI | U1 TURBINE DE BRG TEMP | degF | 0 | 300 | 165 | 190 | 205 | 220 (trip) | 3 | 5 | 0 | H |
| 28 | U1 | TI-1214 | PVHI | U1 TURBINE NDE BRG TEMP | degF | 0 | 300 | 160 | 188 | 205 | 220 (trip) | 3 | 5 | 0 | H |
| 29 | U1 | TI-1215 | PVHI | U1 GENERATOR DE BRG TEMP | degF | 0 | 300 | 160 | 183 | 195 | 210 (trip) | 3 | 5 | 0 | H |
| 30 | U1 | TI-1216 | PVHI | U1 GENERATOR NDE BRG TEMP | degF | 0 | 300 | 158 | 182 | 195 | 210 (trip) | 3 | 5 | 0 | H |
| 31 | U1 | PI-1260 | PVLO | U1 LUBE OIL SUPPLY PRESSURE | psig | 0 | 60 | 22 | 27 | 18 | 14 (LOLO trip) | 0.5 | 2 | 0 | H |
| 32 | U1 | TI-1261 | PVHI | U1 LUBE OIL SUPPLY TEMP | degF | 0 | 250 | 108 | 132 | 140 | 155 (trip) | 2 | 60 | 0 | M |
| 33 | U1 | PDI-1262 | PVHI | U1 LUBE OIL FILTER DP | psi | 0 | 40 | 5 | 18 | 25 |   | 0.5 | 60 | 0 | M |
| 34 | U1 | LI-1263 | PVLO | U1 LUBE OIL TANK LEVEL | % | 0 | 100 | 60 | 80 | 50 |   | 2 | 60 | 0 | M |
| 35 | U1 | PDI-1270 | PVLO | U1 SEAL GAS DP | psi | 0 | 50 | 8 | 14 | 5 | 3 (trip) | 0.5 | 5 | 0 | H |
| 36 | U1 | TI-1301 | PVHI | U1 GENERATOR WINDING TEMP | degF | 0 | 400 | 150 | 245 | 266 | 293 (trip) | 3 | 60 | 0 | M |
| 37 | U1 | XA-1310 | DISC | U1 86 LOCKOUT OPERATED |   |   |   |   |   | TRIP |   |   | 0 | 0 | H |
| 38 | U1 | XA-1311 | DISC | U1 AVR FAULT |   |   |   |   |   | FAULT |   |   | 0 | 0 | M |
| 39 | U1 | XA-1312 | DISC | U1 TURBINE TRIP |   |   |   |   |   | TRIP |   |   | 0 | 0 | H |
| 40 | U1 | XA-1451 | DISC | U1 ACC FAN GRP A STOPPED (FANS 01-03) |   |   |   |   |   | STOPPED |   |   | 0 | 0 | M |
| 41 | U1 | XA-1452 | DISC | U1 ACC FAN GRP B STOPPED (FANS 04-06) |   |   |   |   |   | STOPPED |   |   | 0 | 0 | M |
| 42 | U1 | XA-1453 | DISC | U1 ACC FAN GRP C STOPPED (FANS 07-09) |   |   |   |   |   | STOPPED |   |   | 0 | 0 | M |
| 43 | U1 | XA-1454 | DISC | U1 ACC FAN GRP D STOPPED (FANS 10-12) |   |   |   |   |   | STOPPED |   |   | 0 | 0 | M |
| 44 | U1 | XA-1455 | DISC | U1 ACC FAN GRP E STOPPED (FANS 13-15) |   |   |   |   |   | STOPPED |   |   | 0 | 0 | M |
| 45 | U1 | XA-1456 | DISC | U1 ACC FAN GRP F STOPPED (FANS 16-18) |   |   |   |   |   | STOPPED |   |   | 0 | 0 | M |
| 46 | U1 | VSH-1401 | DISC | U1 ACC FAN 01 VIBRATION |   |   |   |   |   | HIGH |   |   | 0 | 0 | M |
| 47 | U1 | VSH-1402 | DISC | U1 ACC FAN 02 VIBRATION |   |   |   |   |   | HIGH |   |   | 0 | 0 | M |
| 48 | U1 | VSH-1403 | DISC | U1 ACC FAN 03 VIBRATION |   |   |   |   |   | HIGH |   |   | 0 | 0 | M |
| 49 | U1 | VSH-1404 | DISC | U1 ACC FAN 04 VIBRATION |   |   |   |   |   | HIGH |   |   | 0 | 0 | M |
| 50 | U1 | VSH-1405 | DISC | U1 ACC FAN 05 VIBRATION |   |   |   |   |   | HIGH |   |   | 0 | 0 | M |
| 51 | U1 | VSH-1406 | DISC | U1 ACC FAN 06 VIBRATION |   |   |   |   |   | HIGH |   |   | 0 | 0 | M |
| 52 | U1 | VSH-1407 | DISC | U1 ACC FAN 07 VIBRATION |   |   |   |   |   | HIGH |   |   | 0 | 0 | M |
| 53 | U1 | VSH-1408 | DISC | U1 ACC FAN 08 VIBRATION |   |   |   |   |   | HIGH |   |   | 0 | 0 | M |
| 54 | U1 | VSH-1409 | DISC | U1 ACC FAN 09 VIBRATION |   |   |   |   |   | HIGH |   |   | 0 | 0 | M |
| 55 | U1 | VSH-1410 | DISC | U1 ACC FAN 10 VIBRATION |   |   |   |   |   | HIGH |   |   | 0 | 0 | M |
| 56 | U1 | VSH-1411 | DISC | U1 ACC FAN 11 VIBRATION |   |   |   |   |   | HIGH |   |   | 0 | 0 | M |
| 57 | U1 | VSH-1412 | DISC | U1 ACC FAN 12 VIBRATION |   |   |   |   |   | HIGH |   |   | 0 | 0 | M |

… (152 more rows and more columns in the original file)

**Sheet: Codes**

| Type | PVLO / PVHI | Process value past low / high limit |
|---|---|---|
|   | PVHIHI | Second high limit |
|   | DISC | Discrete state or contact |
|   | BADPV | Signal quality bad: out of range, open circuit or communication loss |
| Priority | H / M / L | High / Medium / Low, see BBF-IC-PHL-001 section 4 |
| Class | STD | Standard |
|   | HMA | Highly managed alarm (trip or SIS related) |
|   | SAF | Safety alarm: fire, gas, fire water |
| Area | U1, U2 | Generating units 1 and 2 |
|   | WELL | Production wells PW-1 to PW-4 |
|   | INJ | Injection pumps, wells IW-1 and IW-2, pond |
|   | F&amp;G | Fire and gas |
|   | COM | Common plant |
| Instrument | HS-x45n | Group run command, ACC fan group n of unit x (START / STOP) |
|   | HS-311n | Run command, injection pump |
|   | XS-311n | Run status, injection pump (1 = running) |

**Sheet: Revisions**

| Rev | Date | By | Change |
|---|---|---|---|
| 0 | 2014-09-30 | Commissioning contractor | Issued with plant handover |
| 3 | 2018-05-11 | R. Castellan | Added PW-4 and IW-2 |
| 5 | 2021-10-29 | N. Begay | Rationalization of U1, U2 and injection alarms, first pass |
| 6 | 2022-08-15 | N. Begay | Gas detector limits per facility siting study |
| 7 | 2026-02-19 | N. Begay | Radio telemetry tags for PW-2 and PW-3; WAN link alarm |

## BBF-IC-FRM-014\_Alarm\_Change\_Request\_MOC-2026-031.xlsx

[Open the file](inputs/BBF-IC-FRM-014_Alarm_Change_Request_MOC-2026-031.xlsx) · Excel workbook, 14 KB

**Sheet: 1 Request**

| BUCKBRUSH FLAT GEOTHERMAL PLANT |   |   |   |
|---|---|---|---|
| ALARM CHANGE REQUEST - COVER |   |   |   |
| Form BBF-IC-FRM-014 Rev 3   MOC No. BBF-MOC-2026-031 |   |   |   |
| Plant and area |   |   |   |
| Title of change |   |   |   |
| Requested by / position |   |   |   |
| Date of request |   |   |   |
| Alarm data period reviewed |   |   |   |
| Permanent or temporary |   |   |   |
| Requested DCS load date | 2026-08-26 (next load window) |   |   |
| Reason for change |   |   |   |
| Scope of change (tags and types) |   |   |   |
| Documents to be revised |   |   |   |
| Hazard screening | Comment | Yes / No | Control or follow-up |
| Does the change alter any HMA or SAF class alarm? |   |   |   |
| Does it alter a trip, interlock or SIS setting? |   |   |   |
| Does it lengthen the time before an operator learns of a real upset? |   |   |   |
| Does it suppress any alarm in a plant state where the alarm is still needed? |   |   |   |
| Does it move a limit closer to a trip? |   |   |   |
| Do operating procedures or operator training need to change? |   |   |   |
| Can the previous configuration be restored within one shift? |   |   |   |
| Approval | Name | Date | Signature |
| VP Plant Operations | Folake Sanders |   |   |
| I&amp;C Supervisor | Nadia Begay |   |   |
| Maintenance Supervisor | Jeffrey Young |   |   |
| PSM and MOC Coordinator | Sophia Crawford |   |   |
| Lead Operator | Duane Miller |   |   |

**Sheet: 2 Performance**

| BUCKBRUSH FLAT GEOTHERMAL PLANT |   |   |   |   |
|---|---|---|---|---|
| ALARM SYSTEM PERFORMANCE FOR THE PERIOD |   |   |   |   |
| Form BBF-IC-FRM-014 Rev 3   MOC No. BBF-MOC-2026-031 |   |   |   |   |
| Measure (PHL-001 section 9) | Target | Period result | Estimate with change in effect | Basis / remarks |
| Annunciated alarms, total | - |   |   |   |
| Average per day | 150 or fewer |   |   |   |
| Average per hour | 6 or fewer |   |   |   |
| Days with more than 300 alarms | 0 |   |   |   |
| 10-minute periods with more than 10 alarms, count | - |   |   |   |
| 10-minute periods with more than 10 alarms, % of period | under 1 % |   |   |   |
| Most alarms in one 10-minute period | 10 or fewer |   |   |   |
| Share of total from ten most frequent alarms | 5 % or less |   |   |   |
| Chattering alarms, number of alarms | 0 |   |   |   |
| Alarms standing more than 24 hours, number of alarms | fewer than 5 |   |   |   |
| Annunciated priority mix, High | about 5 % |   |   |   |
| Annunciated priority mix, Medium | about 15 % |   |   |   |
| Annunciated priority mix, Low | about 80 % |   |   |   |

**Sheet: 3 Frequent alarms**

| BUCKBRUSH FLAT GEOTHERMAL PLANT |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TEN MOST FREQUENT ALARMS |   |   |   |   |   |   |   |   |   |   |   |
| Form BBF-IC-FRM-014 Rev 3   MOC No. BBF-MOC-2026-031 |   |   |   |   |   |   |   |   |   |   |   |
| Rank | Tag | Type | Description | Count | % of total | Cumulative % | Median duration (s) | Chattering (Y/N) | Cause found | Disposition | Estimated count after change |
| 1 |   |   |   |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 4 Standing alarms**

| BUCKBRUSH FLAT GEOTHERMAL PLANT |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ALARMS STANDING MORE THAN 24 HOURS |   |   |   |   |   |   |   |   |
| Form BBF-IC-FRM-014 Rev 3   MOC No. BBF-MOC-2026-031 |   |   |   |   |   |   |   |   |
| No. | Tag | Type | Description | First active in period | Last cleared (or still active) | Total hours standing | Cause found | Disposition |
| 1 |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |

**Sheet: 5 Change list**

| BUCKBRUSH FLAT GEOTHERMAL PLANT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ALARM CONFIGURATION CHANGES FOR DCS LOAD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Form BBF-IC-FRM-014 Rev 3   MOC No. BBF-MOC-2026-031 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Tag | Type | Action (Modify / Add / Delete) | Limit, current | Limit, proposed | Deadband, current (EU) | Deadband, proposed (EU) | On-delay, current (s) | On-delay, proposed (s) | Off-delay, current (s) | Off-delay, proposed (s) | Priority, current | Priority, proposed | Suppression or alarm logic, proposed | Operator action (if changed) |
| 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 27 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 28 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 29 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 31 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 32 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 33 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 34 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 35 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 36 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 37 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 38 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 39 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 40 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 6 Field and control actions**

| BUCKBRUSH FLAT GEOTHERMAL PLANT |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| FIELD REPAIRS AND CONTROL TUNING THAT GO WITH THE CHANGE |   |   |   |   |   |   |
| Form BBF-IC-FRM-014 Rev 3   MOC No. BBF-MOC-2026-031 |   |   |   |   |   |   |
| No. | Tag / equipment | Action | Work order (if open) | Owner | Due | Why it is needed / done when |
| 1 |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |

## BBF-IC-PHL-001\_Alarm\_Philosophy\_rev4.pdf

[Open the file](inputs/BBF-IC-PHL-001_Alarm_Philosophy_rev4.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
BBF-IC-PHL-001 Rev 4   Alarm Philosophy   Uncontrolled when printed
Page 1
Alarm Philosophy
Buckbrush Flat Geothermal Plant, Pershing County, Nevada
Operated by Kinzie Renewable Operations, LLC for Buckbrush Flat Geothermal LLC
Document
Rev
Issued
Prepared
Approved
BBF-IC-PHL-001
4
2025-11-12
N. Begay, I&C Supervisor
F. Sanders, VP Plant Operations
1 Purpose and scope
This document sets the rules for alarms shown on the Buckbrush Flat DCS. One console operator in the
Chicago Operations Center watches both units, the wellfield and the common plant, with a field operator on site
at all hours. The document follows the life cycle in ISA-18.2.
2 Terms
•  Annunciated alarm: one ALM record in the event journal. ACT, ACK, RTN and EVT records are not
counted.
•  Chattering alarm: an alarm that annunciates three or more times within any 60 seconds during the period.
•  Standing alarm: an alarm that stays active for more than 24 hours without a break, whether or not it began in
the period.
•  10-minute period: fixed clock periods (00:00, 00:10 and so on).
3 What may be an alarm
An alarm tells the operator of an abnormal condition that needs a timely action. If there is no action to take, it is
an event and goes to the journal only.
•  A state the control system commanded is not abnormal. Alarms on running equipment compare the
command with the feedback, with a delay of 10 seconds for motors.
•  One abnormal condition has one alarm. Where redundant transmitters measure the same point, the process
alarm is set on the selected signal. Where the transmitters feed a trip, a deviation alarm between them is
added (Low priority, 60 seconds; limit 2 % of span).
•  A configuration fault found on one alarm is corrected on every alarm built the same way.
4 Priority
Priority comes from the severity of the consequence if the operator does nothing and the time available before it
happens.
Severity
Consequence
Minor
Repair under $25,000 and output loss under 0.2 MW
Moderate
Output loss of 0.2 MW or more with the unit still on line, or cost of $25,000 to $250,000
Major
Unit trip, loss of injection, cost above $250,000, injury, or release of pentane or brine
Time available
Minor
Moderate
Major
Under 10 minutes
Low
High
High
10 to 30 minutes
Low
Medium
High
Over 30 minutes
Journal only
Low
Medium

--- page 2 of 3 ---
BBF-IC-PHL-001 Rev 4   Alarm Philosophy   Uncontrolled when printed
Page 2
Signal quality (BADPV) and communication alarms are Low, unless the signal is a trip input.
5 Alarm limits
•  The limit sits outside the normal operating band and leaves the operator time to act before the next limit or
trip.
•  Limits published by the equipment maker, the relief study or a permit govern. They are not moved past those
values.
•  A limit is not moved to make a frequent alarm go away when the cause is a faulty device or a poorly tuned
loop.
6 Deadband and delay
Starting values, to be adjusted for the service:
Signal
Deadband, % of span
On-delay, seconds
Flow
5
15
Level
5
60
Pressure
2
15
Temperature
1
60
Discrete state
-
10
BADPV, radio telemetry
-
60
BADPV, hard-wired
-
10
•  Total delay uses no more than 25 % of the time available. Where that time is long, a longer delay than the
starting value may be used if it removes false alarms.
•  The alarm must be able to clear in normal operation. On a controlled variable the return point (limit plus or
minus deadband) stays on the alarm side of the controller set point.
•  Maker limits on delay govern over the table.
•  Controller behavior: the on-delay timer runs only while the value is past the limit and resets if it comes back.
Deadband acts only after the alarm is active.
7 Suppression
•  Run status: process alarms that are valid only with a machine running are suppressed by its run status, with
up to 30 seconds of start bypass.
•  Vibration at start: bypass of up to 30 seconds from the start command is allowed where there is no maker
limit.
•  Out of service: alarms on equipment out of service for more than 7 days are disabled as a group under an
MOC. The MOC names the step that restores them.
•  Shelving: by the console operator for up to 12 hours, renewed at shift change and recorded in the shift log.
Not allowed for HMA or SAF alarms.
8 Classes
HMA alarms relate to trips and the SIS. SAF alarms cover gas, fire and fire water. Their limit, deadband, delay,
priority and suppression are set by the SIS documents and the facility siting study and are not changed through
FRM-014. A faulty SAF device is repaired; until then every alarm is answered as real. Planned impairment of fire
water follows the impairment permit.

--- page 3 of 3 ---
BBF-IC-PHL-001 Rev 4   Alarm Philosophy   Uncontrolled when printed
Page 3
9 Performance measures
Reviewed each month from the event journal:
Measure
Target
Annunciated alarms per day, average
150 or fewer
Annunciated alarms per hour, average
6 or fewer
Days with more than 300 alarms
0
10-minute periods with more than 10 alarms
under 1 % of all periods
Most alarms in one 10-minute period
10 or fewer
Share of total from the ten most frequent alarms (by tag and type)
5 % or less
Chattering alarms
0
Alarms standing more than 24 hours
fewer than 5
Annunciated priority mix
about 80 % Low, 15 % Medium, 5 %
High
10 Change control
Every change to an alarm goes through form BBF-IC-FRM-014 under an MOC number. The request states the
cause, the change and its expected effect. To estimate the effect, replay the period's journal against the
proposed settings: with a longer on-delay, an alarm whose ALM-to-RTN time is shorter than the delay would not
have annunciated. Take no credit for deadband unless a trend supports it, and none for repairs not yet made.
After approval the I&C Supervisor loads the change and reissues the master alarm database.
```

## BBF\_Historian\_Extract\_July2026.xlsx

[Open the file](inputs/BBF_Historian_Extract_July2026.xlsx) · Excel workbook, 474 KB

**Sheet: Hourly July**

| BBF plant historian - hourly summary, 2026-07-01 to 2026-07-31, plant local time (PDT), hour beginning |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tag | TI-4001 | JI-1001 | JI-2001 | LIC-1120 | LIC-1120 | LIC-1120 | PI-1130A | PI-1130A | PI-1130A | PI-1130B | PI-1130B | PI-1130B | PI-2130A | PI-2130A | PI-2130A |
| Description | Ambient temp | U1 gross output | U2 gross output | U1 vaporizer level | U1 vaporizer level | U1 vaporizer level | U1 condenser press A | U1 condenser press A | U1 condenser press A | U1 condenser press B | U1 condenser press B | U1 condenser press B | U2 condenser press A | U2 condenser press A | U2 condenser press A |
| Unit | degF | MW | MW | % | % | % | psia | psia | psia | psia | psia | psia | psia | psia | psia |
| Statistic | avg | avg | avg | avg | min | max | avg | min | max | avg | min | max | avg | min | max |
| 2026-07-01 | 68.1 | 12.69 | 12.99 | 48.1 | 45.4 | 50.5 | 16.7 | 15.4 | 17.7 | 16.6 | 15.3 | 17.6 | 15.8 | 14.8 | 16.9 |
| 2026-07-01 01:00 | 65.2 | 12.91 | 13.21 | 47.9 | 45.5 | 50.5 | 15.7 | 15.1 | 16.3 | 15.7 | 15.1 | 16.3 | 15.4 | 14.8 | 15.9 |
| 2026-07-01 02:00 | 63.2 | 13.06 | 13.36 | 47.9 | 45.3 | 50.5 | 15.3 | 14.7 | 16 | 15.3 | 14.7 | 15.9 | 15.3 | 14.8 | 15.8 |
| 2026-07-01 03:00 | 62.8 | 13.09 | 13.39 | 47.9 | 45.5 | 50.5 | 15.4 | 14.7 | 16 | 15.3 | 14.7 | 15.9 | 15.1 | 14.6 | 15.6 |
| 2026-07-01 04:00 | 63.7 | 13.02 | 13.32 | 48.1 | 45.6 | 50.8 | 15.3 | 14.8 | 16 | 15.3 | 14.8 | 16 | 15.3 | 14.6 | 15.9 |
| 2026-07-01 05:00 | 64.9 | 12.93 | 13.23 | 48 | 45.1 | 50.9 | 15.7 | 15.2 | 16.2 | 15.6 | 15.1 | 16.2 | 15.4 | 14.7 | 16.1 |
| 2026-07-01 06:00 | 68.9 | 12.63 | 12.93 | 47.8 | 45.2 | 50.4 | 16.9 | 15.9 | 17.8 | 16.8 | 15.9 | 17.7 | 16.1 | 15.4 | 17 |
| 2026-07-01 07:00 | 73.1 | 12.32 | 12.62 | 48 | 45.1 | 50.9 | 18.3 | 17 | 19.7 | 18.2 | 16.9 | 19.8 | 17.3 | 16.3 | 18.5 |
| 2026-07-01 08:00 | 78.4 | 11.92 | 12.22 | 47.8 | 44.8 | 51 | 20.2 | 18.7 | 20.9 | 20.1 | 18.6 | 20.9 | 19.1 | 17.9 | 19.7 |
| 2026-07-01 09:00 | 83.2 | 11.56 | 11.86 | 47.7 | 44.8 | 50.6 | 21.9 | 20 | 23.4 | 21.9 | 20 | 23.4 | 20.8 | 19.1 | 22.5 |
| 2026-07-01 10:00 | 89.6 | 11.08 | 11.38 | 47.9 | 45 | 50.7 | 24.5 | 23.1 | 25.4 | 24.4 | 23 | 25.4 | 23.2 | 22 | 24.2 |
| 2026-07-01 11:00 | 93.4 | 10.79 | 11.09 | 47.9 | 44.9 | 51.1 | 26.1 | 24.8 | 27.4 | 26.1 | 24.7 | 27.3 | 24.8 | 23.6 | 26.1 |
| 2026-07-01 12:00 | 95.7 | 10.62 | 10.92 | 48 | 45 | 51.3 | 27 | 26.3 | 27.8 | 27 | 26.2 | 27.8 | 25.8 | 25.1 | 26.6 |
| 2026-07-01 13:00 | 99.7 | 10.32 | 10.62 | 48 | 45.3 | 50.7 | 28.9 | 27.4 | 30.3 | 28.9 | 27.3 | 30.3 | 27.6 | 26.1 | 29.2 |
| 2026-07-01 14:00 | 102.2 | 10.13 | 10.43 | 48.1 | 45.1 | 50.8 | 30.2 | 29.4 | 31.4 | 30.2 | 29.3 | 31.4 | 28.8 | 28 | 29.7 |
| 2026-07-01 15:00 | 104.1 | 9.99 | 10.29 | 47.9 | 45.2 | 50.7 | 31.1 | 30 | 32 | 31 | 30.1 | 32 | 29.7 | 28.5 | 30.4 |
| 2026-07-01 16:00 | 103.7 | 10.02 | 10.32 | 47.8 | 45.2 | 50.4 | 30.9 | 30.1 | 31.9 | 30.9 | 30.2 | 31.8 | 29.4 | 28.8 | 30 |
| 2026-07-01 17:00 | 100.3 | 10.27 | 10.57 | 47.9 | 45.6 | 50.3 | 29.2 | 28.2 | 30.8 | 29.2 | 28.1 | 30.8 | 27.9 | 26.5 | 29.2 |
| 2026-07-01 18:00 | 96.8 | 10.54 | 10.84 | 47.9 | 45.3 | 50.2 | 27.6 | 26.4 | 28.7 | 27.6 | 26.4 | 28.7 | 26.3 | 25.3 | 27.2 |
| 2026-07-01 19:00 | 93.1 | 10.81 | 11.11 | 47.8 | 45.5 | 50.3 | 25.9 | 24.9 | 26.9 | 25.8 | 24.9 | 26.8 | 24.7 | 23.8 | 25.8 |
| 2026-07-01 20:00 | 87.2 | 11.26 | 11.56 | 48 | 45.3 | 50.8 | 23.4 | 21.9 | 25.2 | 23.4 | 21.9 | 25.1 | 22.3 | 20.9 | 24.2 |
| 2026-07-01 21:00 | 81.1 | 11.72 | 12.02 | 48 | 45.3 | 50.4 | 21.1 | 20 | 22.4 | 21 | 20 | 22.3 | 20.1 | 18.8 | 21.7 |
| 2026-07-01 22:00 | 75.4 | 12.14 | 12.44 | 48.2 | 45.4 | 50.9 | 19.1 | 17.8 | 20.5 | 19 | 17.6 | 20.5 | 18 | 16.8 | 19.4 |
| 2026-07-01 23:00 | 71.3 | 12.45 | 12.75 | 48 | 45.5 | 50.8 | 17.7 | 16.8 | 18.6 | 17.6 | 16.8 | 18.6 | 16.8 | 16.1 | 17.9 |
| 2026-07-02 | 65.8 | 12.87 | 13.17 | 48 | 45.2 | 50.8 | 15.9 | 15.1 | 17 | 15.9 | 15.1 | 16.9 | 15.5 | 14.8 | 16.5 |
| 2026-07-02 01:00 | 62.2 | 13.14 | 13.44 | 47.9 | 45.7 | 50.2 | 15.3 | 14.8 | 15.9 | 15.3 | 14.7 | 15.9 | 15 | 13.8 | 15.7 |
| 2026-07-02 02:00 | 59.4 | 13.34 | 13.64 | 47.9 | 45.8 | 50 | 15 | 14.4 | 15.5 | 15 | 14.3 | 15.5 | 14.1 | 13.5 | 14.8 |
| 2026-07-02 03:00 | 58.3 | 13.43 | 13.73 | 48 | 46 | 50.2 | 14.7 | 14.1 | 15.8 | 14.7 | 14 | 15.8 | 13.9 | 13.1 | 14.5 |
| 2026-07-02 04:00 | 60.7 | 13.25 | 13.55 | 48.1 | 45.6 | 50.5 | 15.3 | 14.6 | 15.9 | 15.2 | 14.6 | 15.9 | 14.6 | 14.1 | 15.2 |
| 2026-07-02 05:00 | 62.6 | 13.1 | 13.4 | 48.2 | 45.6 | 51.2 | 15.4 | 14.8 | 16 | 15.4 | 14.8 | 15.9 | 15.1 | 14.4 | 15.9 |
| 2026-07-02 06:00 | 65.7 | 12.87 | 13.17 | 48 | 45.3 | 50.9 | 15.9 | 15.1 | 16.6 | 15.9 | 15 | 16.6 | 15.3 | 14.6 | 15.9 |
| 2026-07-02 07:00 | 68.9 | 12.63 | 12.93 | 48.1 | 45.5 | 50.8 | 16.9 | 16.1 | 17.9 | 16.8 | 16 | 17.8 | 16 | 15.1 | 17.1 |
| 2026-07-02 08:00 | 73.8 | 12.26 | 12.56 | 47.9 | 45.1 | 50.6 | 18.5 | 17.6 | 19.2 | 18.4 | 17.6 | 19.2 | 17.5 | 16.5 | 18.6 |
| 2026-07-02 09:00 | 78.6 | 11.91 | 12.21 | 48 | 45.2 | 50.8 | 20.2 | 18.5 | 21.7 | 20.1 | 18.5 | 21.7 | 19.2 | 17.8 | 20.7 |
| 2026-07-02 10:00 | 84.1 | 11.49 | 11.79 | 47.9 | 45.5 | 50.4 | 22.2 | 21.1 | 23.2 | 22.2 | 21 | 23.1 | 21.1 | 19.9 | 21.9 |
| 2026-07-02 11:00 | 88.8 | 11.14 | 11.44 | 47.9 | 45.1 | 50.2 | 24 | 22.7 | 25.6 | 24 | 22.5 | 25.5 | 23 | 21.2 | 24.7 |
| 2026-07-02 12:00 | 93 | 10.82 | 11.12 | 47.9 | 45.6 | 50.6 | 25.9 | 25 | 26.7 | 25.8 | 25 | 26.7 | 24.7 | 24 | 25.5 |
| 2026-07-02 13:00 | 95.9 | 10.61 | 10.91 | 47.8 | 45.1 | 50.6 | 27.1 | 25.6 | 28.2 | 27.1 | 25.6 | 28.2 | 25.9 | 24.2 | 27 |
| 2026-07-02 14:00 | 98.6 | 10.4 | 10.7 | 47.7 | 44.8 | 50.8 | 28.4 | 27.4 | 29 | 28.3 | 27.3 | 29 | 27 | 26 | 27.7 |
| 2026-07-02 15:00 | 99.9 | 10.31 | 10.61 | 48 | 44.8 | 51 | 29 | 28.2 | 29.9 | 28.9 | 28.3 | 29.9 | 27.7 | 26.9 | 28.6 |
| 2026-07-02 16:00 | 98.7 | 10.39 | 10.69 | 47.7 | 44.6 | 51.3 | 28.4 | 27.7 | 29.1 | 28.4 | 27.6 | 29 | 27.1 | 26.3 | 28 |
| 2026-07-02 17:00 | 96.7 | 10.55 | 10.85 | 47.8 | 44.9 | 51.1 | 27.6 | 26.1 | 29.2 | 27.5 | 26.1 | 29.2 | 26.3 | 25 | 27.6 |
| 2026-07-02 18:00 | 91.9 | 10.91 | 11.21 | 47.9 | 45.1 | 51.1 | 25.4 | 24.6 | 26.2 | 25.3 | 24.6 | 26.2 | 24.1 | 23.3 | 25.5 |
| 2026-07-02 19:00 | 88 | 11.2 | 11.5 | 47.7 | 45 | 50.5 | 23.8 | 22.8 | 24.9 | 23.7 | 22.7 | 24.9 | 22.6 | 21.7 | 23.9 |
| 2026-07-02 20:00 | 83.4 | 11.54 | 11.84 | 47.8 | 45 | 50.5 | 22 | 20.7 | 23.4 | 22 | 20.6 | 23.4 | 20.9 | 19.9 | 22.1 |
| 2026-07-02 21:00 | 77.9 | 11.96 | 12.26 | 47.9 | 44.9 | 50.8 | 19.9 | 19.2 | 20.9 | 19.9 | 19.1 | 20.9 | 18.9 | 18.1 | 20.2 |
| 2026-07-02 22:00 | 74 | 12.25 | 12.55 | 47.9 | 44.9 | 50.8 | 18.6 | 17.4 | 19.8 | 18.6 | 17.4 | 19.8 | 17.6 | 16.5 | 18.6 |
| 2026-07-02 23:00 | 69.1 | 12.62 | 12.92 | 48 | 44.8 | 51.1 | 17 | 15.8 | 18.3 | 16.9 | 15.7 | 18.3 | 16.1 | 14.9 | 17.3 |
| 2026-07-03 | 64.4 | 12.97 | 13.27 | 48 | 45.1 | 51.2 | 15.5 | 14.9 | 16.3 | 15.5 | 14.8 | 16.3 | 15.3 | 14.6 | 15.8 |
| 2026-07-03 01:00 | 60.4 | 13.27 | 13.57 | 48.1 | 45.6 | 50.6 | 15.1 | 14.5 | 15.7 | 15.1 | 14.5 | 15.6 | 14.4 | 13.6 | 15.3 |
| 2026-07-03 02:00 | 58.6 | 13.4 | 13.7 | 48.1 | 45.5 | 50.7 | 14.8 | 14.3 | 15.5 | 14.8 | 14.2 | 15.5 | 14 | 13.5 | 14.6 |
| 2026-07-03 03:00 | 58.4 | 13.42 | 13.72 | 48.1 | 45.2 | 51.2 | 14.7 | 14.3 | 15.2 | 14.7 | 14.3 | 15.1 | 14 | 13.4 | 14.4 |
| 2026-07-03 04:00 | 58.9 | 13.38 | 13.68 | 47.9 | 44.5 | 51 | 14.9 | 14.4 | 15.3 | 14.9 | 14.4 | 15.4 | 13.9 | 13.5 | 14.6 |
| 2026-07-03 05:00 | 61.3 | 13.21 | 13.51 | 48 | 45.2 | 51 | 15.2 | 14.6 | 15.8 | 15.2 | 14.5 | 15.8 | 14.7 | 13.8 | 15.5 |
| 2026-07-03 06:00 | 64.8 | 12.94 | 13.24 | 47.8 | 45.4 | 50.3 | 15.7 | 15 | 16.4 | 15.7 | 14.9 | 16.4 | 15.3 | 14.8 | 16 |

… (689 more rows and more columns in the original file)

**Sheet: 22 Jul 10-second**

| BBF plant historian - 10-second snapshots, Wednesday 2026-07-22, both units on line. DCS scans once per second. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tag | LIC-1120.PV | LIC-1120.SP | LIC-1120.OP | PI-1130A | PI-1130B | HS-1456 | TI-2215 | TI-4001 |
| Description | U1 vaporizer level | Level set point | LV-1120 output | U1 condenser press A | U1 condenser press B | U1 fan group F command | U2 gen DE brg temp | Ambient temp |
| Unit | % | % | % | psia | psia | 1 = run | degF | degF |
| 2026-07-22 | 45.59 | 48 | 67.8 | 15.57 | 15.38 | 1 | 174 | 63.6 |
| 2026-07-22 | 45.44 | 48 | 67.8 | 15.49 | 15.31 | 1 | 174.4 | 63.6 |
| 2026-07-22 | 45.55 | 48 | 67.8 | 15.52 | 15.41 | 1 | 174.4 | 63.6 |
| 2026-07-22 | 45.33 | 48 | 67.8 | 15.52 | 15.51 | 1 | 174 | 63.7 |
| 2026-07-22 | 46.27 | 48 | 67.8 | 15.5 | 15.4 | 1 | 174.4 | 63.6 |
| 2026-07-22 | 46.35 | 48 | 67.8 | 15.44 | 15.52 | 1 | 174.4 | 63.6 |
| 2026-07-22 00:01 | 46.86 | 48 | 67.2 | 15.38 | 15.46 | 1 | 173.9 | 63.7 |
| 2026-07-22 00:01 | 46.6 | 48 | 66.6 | 15.53 | 15.51 | 1 | 173.8 | 63.8 |
| 2026-07-22 00:01 | 46.86 | 48 | 66 | 15.55 | 15.49 | 1 | 174 | 63.7 |
| 2026-07-22 00:01 | 47.32 | 48 | 65.4 | 15.53 | 15.59 | 1 | 174.5 | 63.9 |
| 2026-07-22 00:01 | 47.57 | 48 | 64.8 | 15.51 | 15.49 | 1 | 174.7 | 63.9 |
| 2026-07-22 00:01 | 48.05 | 48 | 64.8 | 15.36 | 15.35 | 1 | 174.5 | 63.9 |
| 2026-07-22 00:02 | 47.95 | 48 | 63.6 | 15.57 | 15.42 | 1 | 174.5 | 63.9 |
| 2026-07-22 00:02 | 48.56 | 48 | 63 | 15.57 | 15.55 | 1 | 174.4 | 63.8 |
| 2026-07-22 00:02 | 48.55 | 48 | 62.4 | 15.53 | 15.51 | 1 | 174.7 | 63.9 |
| 2026-07-22 00:02 | 49.09 | 48 | 61.8 | 15.63 | 15.62 | 1 | 174.6 | 63.9 |
| 2026-07-22 00:02 | 48.6 | 48 | 61.2 | 15.5 | 15.51 | 1 | 174.1 | 63.8 |
| 2026-07-22 00:02 | 48.89 | 48 | 60.6 | 15.46 | 15.31 | 1 | 174 | 63.6 |
| 2026-07-22 00:03 | 49.29 | 48 | 60 | 15.45 | 15.34 | 1 | 174 | 63.9 |
| 2026-07-22 00:03 | 49.39 | 48 | 59.4 | 15.29 | 15.22 | 1 | 174.6 | 63.9 |
| 2026-07-22 00:03 | 49.84 | 48 | 58.8 | 15.42 | 15.29 | 1 | 174.2 | 63.9 |
| 2026-07-22 00:03 | 50.29 | 48 | 58.2 | 15.42 | 15.37 | 1 | 174 | 64 |
| 2026-07-22 00:03 | 50.27 | 48 | 57.6 | 15.31 | 15.31 | 1 | 174.3 | 63.9 |
| 2026-07-22 00:03 | 50.35 | 48 | 57 | 15.37 | 15.41 | 1 | 174.2 | 63.9 |
| 2026-07-22 00:04 | 50.8 | 48 | 57 | 15.5 | 15.47 | 1 | 174.1 | 63.9 |
| 2026-07-22 00:04 | 50.4 | 48 | 56.4 | 15.5 | 15.42 | 1 | 174.3 | 63.9 |
| 2026-07-22 00:04 | 50.1 | 48 | 56.4 | 15.28 | 15.27 | 1 | 174.4 | 63.9 |
| 2026-07-22 00:04 | 50.66 | 48 | 56.4 | 15.42 | 15.27 | 1 | 174.2 | 64 |
| 2026-07-22 00:04 | 50.23 | 48 | 56.4 | 15.24 | 15.15 | 1 | 174.1 | 63.9 |
| 2026-07-22 00:04 | 49.95 | 48 | 56.4 | 15.23 | 15.15 | 1 | 174.7 | 63.8 |
| 2026-07-22 00:05 | 50.06 | 48 | 56.4 | 15.19 | 15.09 | 1 | 174.9 | 63.7 |
| 2026-07-22 00:05 | 49.9 | 48 | 56.4 | 15.01 | 14.93 | 1 | 174.5 | 63.7 |
| 2026-07-22 00:05 | 49.43 | 48 | 57 | 15.01 | 14.84 | 1 | 174.3 | 63.7 |
| 2026-07-22 00:05 | 49.53 | 48 | 57.6 | 15.06 | 15 | 1 | 174.1 | 63.6 |
| 2026-07-22 00:05 | 49.05 | 48 | 58.2 | 14.98 | 14.97 | 1 | 174 | 63.6 |
| 2026-07-22 00:05 | 48.78 | 48 | 58.2 | 14.93 | 14.85 | 1 | 173.9 | 63.4 |
| 2026-07-22 00:06 | 48.69 | 48 | 58.8 | 14.94 | 14.93 | 1 | 173.6 | 63.5 |
| 2026-07-22 00:06 | 48.07 | 48 | 60 | 14.8 | 14.84 | 1 | 173.9 | 63.5 |
| 2026-07-22 00:06 | 47.87 | 48 | 60.6 | 14.88 | 14.95 | 0 | 174 | 63.5 |
| 2026-07-22 00:06 | 48.23 | 48 | 61.2 | 14.98 | 14.98 | 0 | 173.7 | 63.4 |
| 2026-07-22 00:06 | 47.35 | 48 | 61.8 | 15.04 | 15.07 | 0 | 173.6 | 63.5 |
| 2026-07-22 00:06 | 47.15 | 48 | 62.4 | 15.1 | 14.86 | 0 | 173.8 | 63.5 |
| 2026-07-22 00:07 | 46.9 | 48 | 63.6 | 15.13 | 14.98 | 0 | 173.9 | 63.4 |
| 2026-07-22 00:07 | 46.54 | 48 | 64.2 | 15.21 | 15.13 | 0 | 174.3 | 63.4 |
| 2026-07-22 00:07 | 46.59 | 48 | 64.8 | 15.3 | 15.18 | 0 | 174.2 | 63.4 |
| 2026-07-22 00:07 | 46.37 | 48 | 65.4 | 15.35 | 15.34 | 0 | 174 | 63.2 |
| 2026-07-22 00:07 | 46.1 | 48 | 66 | 15.29 | 15.3 | 0 | 173.8 | 63.3 |
| 2026-07-22 00:07 | 45.65 | 48 | 66.6 | 15.49 | 15.4 | 0 | 174.2 | 63.2 |
| 2026-07-22 00:08 | 45.66 | 48 | 67.2 | 15.49 | 15.42 | 0 | 173.7 | 63.2 |
| 2026-07-22 00:08 | 45.76 | 48 | 67.8 | 15.56 | 15.53 | 0 | 173.5 | 63.3 |
| 2026-07-22 00:08 | 45.25 | 48 | 67.8 | 15.71 | 15.62 | 0 | 174 | 63.3 |
| 2026-07-22 00:08 | 44.93 | 48 | 68.4 | 15.71 | 15.61 | 0 | 173.9 | 63.3 |
| 2026-07-22 00:08 | 45.55 | 48 | 68.4 | 15.88 | 15.72 | 0 | 173.8 | 63.3 |
| 2026-07-22 00:08 | 45.65 | 48 | 68.4 | 15.91 | 15.79 | 0 | 173.8 | 63.4 |
| 2026-07-22 00:09 | 45.8 | 48 | 69 | 15.95 | 15.99 | 0 | 174 | 63.4 |
| 2026-07-22 00:09 | 45.85 | 48 | 68.4 | 15.95 | 15.85 | 0 | 173.8 | 63.3 |

… (8,584 more rows in the original file)

## BBF\_Work\_Orders\_2026-08-07.xlsx

[Open the file](inputs/BBF_Work_Orders_2026-08-07.xlsx) · Excel workbook, 7 KB

**Sheet: WO list**

| BBF maintenance work orders - I&amp;C, mechanical, electrical - open, plus closed items linked to July alarms   (run 2026-08-07) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| WO | Raised | Area | Equipment | Description | Craft | Pri | Status | Planned / closed | Notes |
| 26-0611 | 2026-04-02 | U2 | A-2002 | Replace ACC bundle fin guard, bay 4 | MECH | 4 | Waiting outage | 2026-10-12 |   |
| 26-0688 | 2026-04-21 | WELL | P-104 / PW-4 | Line shaft pump rebuild and reinstall; well idle | MECH | 3 | Pump at vendor shop | 2026-10-05 | Shop report due Sept |
| 26-0702 | 2026-04-27 | COM | XA-4211 | Air dryer purge valve sticking | MECH | 4 | Parts received | 2026-08-21 |   |
| 26-0754 | 2026-05-08 | U1 | LV-1120 | Positioner slow, replace | I&amp;C | 2 | Closed 2026-06-24 | 2026-06-24 | Like-for-like positioner fitted, travel calibrated. Loop not retuned, valve signature not run |
| 26-0803 | 2026-05-19 | INJ | FI-3121 | Zero check, IW-1 flow | I&amp;C | 4 | Scheduled | 2026-08-18 |   |
| 26-0839 | 2026-05-28 | U1 | A-1001 | ACC bundle wash, U1 | MECH | 3 | Scheduled | 2026-08-20 | Last wash 2026-05-14 |
| 26-0871 | 2026-06-05 | WELL | PW-2 RTU | Antenna mast leaning after wind, re-aim radio | I&amp;C | 4 | Waiting lift | 2026-08-19 | Same radio model at PW-3, mast plumb |
| 26-0899 | 2026-06-18 | U1 | F-1262 | Lube oil filter change, DP high | MECH | 2 | Waiting parts | 2026-08-17 | Two elements on order, PO 88213, due 2026-08-14. Standby housing empty |
| 26-0907 | 2026-06-22 | COM | Lighting | Yard light pole 7 out | ELEC | 5 | Open | 2026-09-11 |   |
| 26-0936 | 2026-06-30 | COM | T-4201 | Fire water tank inspection, 3-day drawdown | MECH | 3 | Closed 2026-07-16 | 2026-07-16 | Impairment permit FI-26-07 |
| 26-0941 | 2026-07-02 | U2 | LI-2155A | Feed pump A seal pot topped up twice in June, check seal | MECH | 3 | Scheduled | 2026-08-25 |   |
| 26-0960 | 2026-07-07 | F&amp;G | AI-4107 | Reads 5 to 12 % LEL in afternoon heat, portable reads 0 | I&amp;C | 1 | Sensor on order | 2026-08-12 | Sensor fitted 2020. Bump test passed 07-08. Detector stays in service |
| 26-0971 | 2026-07-10 | U1 | 52-U1 | Relay event report for 9 July trip, send to utility | ELEC | 3 | Open | 2026-08-28 |   |
| 26-0977 | 2026-07-13 | U2 | FN-2418 | Fan 18 vibration switch operating at start and at times while running | MECH | 3 | Inspected 07-16 | 2026-08-21 | Belts loose and glazed; blade pitch not checked; new belts in store |
| 26-0979 | 2026-07-13 | WELL | P-501 | Inhibitor pump PW-1, pulsation dampener lost charge | MECH | 3 | Parts received | 2026-08-18 | Diaphragm and charge kit in store |
| 26-0993 | 2026-07-20 | U1 | MCC-1F | Fan group F trips on hot afternoons, check overload settings | ELEC | 3 | Open | 2026-08-24 | 4 trips in July |
| 26-0994 | 2026-07-20 | U2 | MCC-2F | Fan group F trips on hot afternoons, check overload settings | ELEC | 3 | Open | 2026-08-24 | 6 trips in July incl. 25 and 30 July |
| 26-1002 | 2026-07-21 | WELL | VI-3036 | PW-3 motor vibration, take spectrum | MECH | 3 | Scheduled | 2026-08-19 |   |
| 26-1010 | 2026-07-24 | U1 | VSH-1407 | Switch mounting bracket loose | I&amp;C | 4 | Scheduled | 2026-08-21 |   |
| 26-1017 | 2026-07-28 | COM | HVAC-2 | Control building unit low on charge | MECH | 3 | Open | 2026-08-14 |   |
| 26-1023 | 2026-07-31 | WELL | TI-3045 | Thermocouple open, PW-4 | I&amp;C | 5 | Hold until well returns | 2026-10-05 |   |

## Begay\_2026-08-06\_field\_findings.eml

[Open the file](inputs/Begay_2026-08-06_field_findings.eml) · email, 4 KB

```
From: Nadia Begay <nbegay@kinzierenewableops.com>
To: Sean Yoshida <syoshida@kinzierenewableops.com>
Cc: Duane Miller <dmiller@kinzierenewableops.com>
Date: Thu, 06 Aug 2026 15:26:00 -0700
Subject: BBF July alarms: field findings and operator comments

Sean,

The July journal export and the historian extract are in the folder. These are our findings on the alarms the operators complain about, with Duane's comments from the console.

LIC-1120. LV-1120 got a new positioner on June 24. Since then the level swings about 2 % either side of set point, one cycle in about 9 minutes, and on top of that the reading bounces with the boiling. Tuning is still the old one, gain 2.4 and reset 4.0 min. LIC-2120 has the same tuning and holds steady. The valve seems to move in small jumps. We have not run a valve signature.
Duane: "It goes off all day. I ack it and look at the trend. Three or four times last month it was real."

FI-3051. P-501 is a stroking pump and the dampener has lost its charge, so the flow reading falls near zero between strokes. There were five real losses in July, air lock or empty day tank, the shortest 9 minutes.
Duane: "I stopped believing this one, which worries me."

FI-3021 bad signal. Radio at PW-2. Almost all dropouts clear in seconds. PW-3 uses the same radio. PW-1 and PW-4 are wired.

TI-2215. Both elements of the RTD agree within 1 degree. Oil supply temperature and flow are normal. U2 has always run a few degrees warmer than U1 on this bearing.

PI-1130A and B. Both read off the same header and track within 0.3 psi. The operator gets two alarms for every hot afternoon. U2 is built the same way. PY-1130 and PY-2130 are high-select blocks in the DCS and can carry an alarm.

AI-4107. Reads high in the afternoon sun. The field operator went out with a portable on each of the 26 days it came in and found 0 % every time. AI-4106 and AI-4108 stayed near zero.

Fan groups. The DCS stages group F off below 15.0 psia condenser pressure and back on above 15.6, then group E at 13.2 and 13.8. Stopping one group raises the pressure by about 0.8 to 0.9 psi. So at night the group stops, the pressure comes up, and it starts again. The alarm looks only at run feedback. The group commands are HS-1451 to 1456 and HS-2451 to 2456 and are free to use in the alarm logic.
Duane: "The stops at night are the DCS doing its job. A stop on a hot afternoon is the one I need to see."

VSH-2418. The switch closes for a few seconds when fan 18 starts. Since about July 9 it also comes in with the fan running.

Injection pumps. P-301A and B swap duty each Monday, or nearly. The stopped pump shows low discharge pressure until it runs again. Run status is XS-3111 and XS-3112.

PDI-1262. The standby filter housing is empty, so there is nothing to swing to until the elements arrive. It has stood at 26 to 28 psi since June 18. The field operator reads the local gauge twice a shift.

PW-4. Idle since March 11. The pump should go back in October.

LI-4201. This was the tank inspection, July 14 to 16, under permit FI-26-07.

Each DCS alarm has its own limit, deadband, on-delay, off-delay and priority, and one suppression input that takes any logic we build. We can load on August 26 if the request is approved on the 19th. I will do the load and reissue the database.

Nadia

Nadia Begay
I&C Supervisor, Buckbrush Flat Geothermal Plant
Kinzie Renewable Operations, LLC
```

## KD-7714\_Turbine\_Generator\_Alarm\_Trip\_Settings.pdf

[Open the file](inputs/KD-7714_Turbine_Generator_Alarm_Trip_Settings.pdf) · PDF, 3 KB

```
KD-7714 Rev C   Kessler-Dahl Turbomachinery, Inc.
Page 1
Alarm and Trip Settings, Turbine-Generator Set
Kessler-Dahl Turbomachinery, Inc.   Data sheet KD-7714, Rev C, 2014-03-18
Customer: Buckbrush Flat Geothermal LLC   Model RX-1400 radial inflow expander, isopentane
Serial numbers: 14-0331 (Unit 1), 14-0332 (Unit 2). Settings are the same for both sets.
No.
Measurement
Unit
Alarm
Trip
Longest alarm
delay
Least
deadband
1
Turbine speed
rpm
1,890
1,980
none
5
2
Shaft vibration, DE / NDE / generator DE
mil pp
3.5
5.0
3 s
0.2
3
Turbine bearing metal temperature, DE /
NDE
degF
205
220
5 s
2
4
Generator bearing metal temperature, DE
/ NDE
degF
195
210
5 s
2
5
Lube oil supply pressure, falling
psig
18
14
2 s
0.5
6
Lube oil supply temperature
degF
140
155
60 s
2
7
Seal gas differential pressure, falling
psi
5
3
5 s
0.5
Notes
1. Alarm settings may be set lower than shown by the user. They may not be set higher.
2. Generator bearing metal temperature up to 192 degF is normal at full load with ambient air above 95 degF
and oil supply at 130 degF. A steady difference of up to 10 degF between two sets of the same model is
acceptable.
3. On loss of oil flow to a bearing the metal temperature rises at 1.0 to 1.5 degF per minute at first. Reduce load
at the alarm. Do not wait for the trip.
4. The trip settings are in the machine protection system. They are not adjustable from the plant DCS.
5. Set the oil filter differential pressure alarm per the filter data sheet.
Issued by: Engineering, Field Service Group
```
