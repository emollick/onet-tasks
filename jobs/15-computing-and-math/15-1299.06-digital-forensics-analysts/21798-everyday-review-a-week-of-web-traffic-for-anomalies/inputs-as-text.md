# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NS-014\_Weekly\_Web\_Traffic\_Review.docx

[Open the file](inputs/NS-014_Weekly_Web_Traffic_Review.docx) · Word document, 39 KB

Procedure NS-014, version 1.6, 2 February 2026. Owner: Barbara Morris, IT Security Manager. Point Fermin Marine Terminals, San Pedro, CA.

#### 1. Scope

TruckGate is the truck appointment service: the carrier portal and the v2 API behind it. Every Monday we review the previous Monday to Sunday, in Pacific local time, and issue one workbook.

#### 2. Data

The request log is the Zeek HTTP record from the sensor behind the TLS terminator, with the carrier account added from the gateway token. Times are UTC. Account is "-" when there is no token or the login failed. resp_bytes is the response body. Raw records are kept for 10 days; after that only the hourly roll-up is left.

Both are grouped into seven endpoints by the start of the path: auth (/v2/auth), slots (/v2/slots), appointments (/v2/appointments), containers (/v2/containers), vessels (/v2/vessels), reports (/v2/reports), and other for everything else. p95 is the 95th percentile of duration_ms with linear interpolation.

#### 3. Baseline

The baseline for an hour is the median of the same endpoint, weekday and local hour over the four weeks before the review week. Leave out terminal closures shown in the change calendar.

#### 4. Triggers

| **Code** | **Applied to**  | **Trips when**                                                                                                                                                                                         |
|----------|-----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| V1       | Endpoint, hour  | Requests are at least 2 times baseline and at least 75 above it                                                                                                                                        |
| V2       | Endpoint, hour  | Requests are half of baseline or less, where baseline is 75 or more                                                                                                                                    |
| E1       | Endpoint, hour  | At least 50 responses are 4xx, they are 20% or more of requests, and that share is at least 2 times the baseline share                                                                                 |
| E2       | Endpoint, hour  | At least 10 responses are 5xx and they are 2% or more of requests                                                                                                                                      |
| B1       | Endpoint, hour  | Bytes out are at least 3 times baseline and at least 50 MB above it                                                                                                                                    |
| L1       | Endpoint, hour  | p95 is at least 2 times baseline, with 50 or more requests                                                                                                                                             |
| C1       | Account, hour   | One account makes at least 75 requests to an endpoint and 20% or more of that endpoint's total                                                                                                         |
| C2       | Account, week   | An account polls the vessel schedule faster than its agreed interval                                                                                                                                   |
| C3       | Account, week   | An API account is used from an address outside its registered range                                                                                                                                    |
| T1       | Endpoint, weeks | Weekly requests or weekly p95 has moved the same way three weeks running and by 15% or more in total. Weekly p95 is the median of the hourly p95 values for weekdays 07:00 to 16:59, closures left out |

#### 5. From triggers to anomalies

List every trigger on the Flags tab; a run of consecutive hours with the same cause can share one row. Then group the triggers that have one cause into one anomaly. For each anomaly go to the request log and give first and last seen from the records themselves, not from the hour. Approved changes and known sources are logged too, with the reference, as Expected.

| **Disposition**         | **Use for**                                                                              |
|-------------------------|------------------------------------------------------------------------------------------|
| Expected                | Explained by an approved change, a known source or a note on the account                 |
| Operational             | A fault on our side                                                                      |
| Client misconfiguration | A carrier's software behaving badly with no sign of intent                               |
| Suspicious              | Pattern consistent with misuse, abuse or compromise. Goes to Barbara Morris the same day |
| Monitor                 | Not explained and not urgent; looked at again next week                                  |

| **Severity** | **Meaning**                                                                                                               |
|--------------|---------------------------------------------------------------------------------------------------------------------------|
| High         | An account has probably been compromised, or cargo or carrier data taken; or TruckGate unavailable for 30 minutes or more |
| Medium       | TruckGate failing or degraded for 10 to 30 minutes; or one client's behavior costs other carriers access or appointments  |
| Low          | Anything else                                                                                                             |

#### 6. Workbook

File name Web_Traffic_Review_YYYY-Www.xlsx. Tabs: Summary, Hourly, Flags, Anomalies, Open items, laid out as in the previous week. Summary carries the traffic chart and a chart for any trend being watched. Number anomalies Www-nn. Items left open last week keep their number and get a position for this week on the Open items tab.

## TruckGate\_Reference.xlsx

[Open the file](inputs/TruckGate_Reference.xlsx) · Excel workbook, 16 KB

**Sheet: Accounts**

| Account | Carrier | Type | Software | Registered source range | Agreed vessel-schedule poll (min) | Avg requests / week (W08-W11) | Avg bookings / week (W08-W11) | Onboarded | Notes |
|---|---|---|---|---|---|---|---|---|---|
| AGLE | Aguilar Express | API | Custom (in-house) | 198.18.148.40/29 | 15 | 1119 | 21 | 2024-05-17 |   |
| ALNL | Alondra Logistics | API | DrayDispatch | 198.18.110.216/29 | 30 | 948 | 30 | 2025-01-07 |   |
| ALVI | Alvarado Intermodal | API | DrayDispatch | 198.18.43.152/29 | 15 | 1108 | 15 | 2021-04-09 |   |
| ANHI | Anaheim Street Intermodal | Portal | Browser | any (portal login) |   | 194 | 15 | 2025-01-12 |   |
| ARRF | Arroyo Freight Lines | API | Custom (in-house) | 198.18.31.40/29 |   | 326 | 10 | 2023-05-30 | In-house TMS replacement Q1 2026. See CHG-0318. |
| BLFE | Bluffside Express | Portal | Browser | any (portal login) |   | 169 | 12 | 2023-08-19 |   |
| BLLC | Bellwether Carriers | API | DrayDispatch | 198.18.200.136/29 | 15 | 1382 | 37 | 2024-03-07 |   |
| BNNT | Banning Trucking | Portal | Browser | any (portal login) |   | 103 | 8 | 2022-07-14 |   |
| BRGI | Brightwater Intermodal | Portal | Browser | any (portal login) |   | 308 | 22 | 2025-11-09 |   |
| BRKD | Breakwater Drayage | Portal | Browser | any (portal login) |   | 358 | 24 | 2021-06-03 |   |
| CBRT | Cabrillo Transport | API | DrayDispatch | 198.18.29.16/29 | 15 | 1013 | 12 | 2022-06-30 |   |
| CLDF | Coldstream Freight Lines | Portal | Browser | any (portal login) |   | 56 | 5 | 2022-12-31 |   |
| CRRI | Carrizo Intermodal | Portal | Browser | any (portal login) |   | 517 | 36 | 2023-11-25 |   |
| CRSL | Crosstown Logistics | Portal | Browser | any (portal login) |   | 697 | 51 | 2023-02-13 |   |
| CTLT | Catalina View Transport | API | DrayDispatch | 198.18.164.80/29 |   | 1084 | 66 | 2021-10-16 |   |
| DLGE | Delgado Express | Portal | Browser | any (portal login) |   | 211 | 18 | 2021-05-19 |   |
| DLMD | Del Amo Drayage | Portal | Browser | any (portal login) |   | 156 | 8 | 2021-03-02 |   |
| DMNI | Dominguez Intermodal | Portal | Browser | any (portal login) |   | 170 | 11 | 2021-05-25 |   |
| DNMC | Dunmore Carriers | Portal | Browser | any (portal login) |   | 208 | 16 | 2021-11-16 |   |
| DRYC | Dry Creek Carriers | Portal | Browser | any (portal login) |   | 415 | 26 | 2025-12-13 |   |
| ELDE | Elderberry Express | Portal | Browser | any (portal login) |   | 101 | 4 | 2022-01-29 |   |
| ELSF | El Segundo Road Freight Lines | Portal | Browser | any (portal login) |   | 146 | 11 | 2024-04-15 |   |
| ENCI | Encinal Intermodal | Portal | Browser | any (portal login) |   | 101 | 9 | 2024-10-03 |   |
| ESPD | Espinoza Drayage | Portal | Browser | any (portal login) |   | 364 | 28 | 2022-04-15 |   |
| ESTH | Eastline Hauling | Portal | Browser | any (portal login) |   | 120 | 10 | 2022-07-07 |   |
| FGRD | Figueroa Drayage | Portal | Browser | any (portal login) |   | 105 | 6 | 2023-04-01 |   |
| FRCE | Four Corners Express | Portal | Browser | any (portal login) |   | 290 | 16 | 2022-06-04 |   |
| FRLH | Fairlead Hauling | Portal | Browser | any (portal login) |   | 114 | 7 | 2025-10-30 |   |
| FRTF | Firethorn Freight Lines | Portal | Browser | any (portal login) |   | 400 | 30 | 2022-01-06 |   |
| FTHT | Foothill Trucking | API | DrayDispatch | 198.18.2.8/29 | 30 | 687 | 11 | 2025-06-18 |   |
| GFFT | Gaffey Transport | Portal | Browser | any (portal login) |   | 89 | 9 | 2024-12-25 | Formerly Baca &amp; Daughters; name changed Jan 2026 |
| GLDL | Goldenrod Logistics | API | DrayDispatch | 198.18.22.72/29 | 15 | 994 | 9 | 2025-03-17 |   |
| GRNF | Garnet Freight Lines | API | DrayDispatch | 198.19.109.232/29 |   | 340 | 10 | 2021-09-19 |   |
| GRRD | Guerrero Drayage | API | DrayDispatch | 198.18.55.224/29 | 15 | 1124 | 20 | 2023-01-16 |   |
| GRZH | Grizzly Pass Hauling | Portal | Browser | any (portal login) |   | 631 | 43 | 2024-03-04 |   |
| HCNE | Hacienda Express | Portal | Browser | any (portal login) |   | 203 | 14 | 2023-07-11 |   |
| HGHC | Hightide Carriers | Portal | Browser | any (portal login) |   | 452 | 27 | 2024-05-09 |   |
| HLLT | Holloway Transport | Portal | Browser | any (portal login) |   | 295 | 17 | 2024-05-28 |   |
| HNML | Hueneme Road Logistics | Portal | Browser | any (portal login) |   | 218 | 16 | 2024-05-04 |   |
| HRBC | Harbor Line Carriers | API | HaulBoard | 198.18.191.8/29 |   | 729 | 40 | 2021-06-15 |   |
| IBRT | Ibarra Trucking | API | DrayDispatch | 198.19.43.200/29 | 15 | 1004 | 10 | 2025-10-04 |   |
| IMPF | Imperial Valley Freight Lines | Portal | Browser | any (portal login) |   | 428 | 25 | 2023-10-29 |   |
| INLI | Inland Star Intermodal | Portal | Browser | any (portal login) |   | 263 | 18 | 2025-06-29 | Reefer moves only |
| IRNT | Ironwood Transport | API | HaulBoard | 198.19.207.200/29 |   | 1462 | 85 | 2022-06-19 |   |
| ISLC | Islander Cartage | API | DrayDispatch | 198.18.41.32/29 | 30 | 1094 | 40 | 2022-11-23 |   |
| JCRT | Jacaranda Transport | API | DrayDispatch | 198.18.236.176/29 |   | 389 | 15 | 2025-05-18 |   |
| JNPT | Juniper Trucking | Portal | Browser | any (portal login) |   | 314 | 20 | 2022-01-22 |   |
| JQNL | Joaquin Logistics | Portal | Browser | any (portal login) |   | 160 | 10 | 2021-06-21 |   |
| JRPT | Jurupa Trucking | Portal | Browser | any (portal login) |   | 74 | 4 | 2022-12-15 |   |
| JTTL | Jetty Logistics | Portal | Browser | any (portal login) |   | 462 | 30 | 2024-06-01 |   |
| KNGI | Kingfisher Intermodal | API | HaulBoard | 198.19.111.80/29 | 30 | 982 | 30 | 2021-09-30 |   |
| KNLE | Knoll Express | Portal | Browser | any (portal login) |   | 568 | 38 | 2025-05-01 |   |
| KRNT | Kern River Trucking | Portal | Browser | any (portal login) |   | 175 | 12 | 2022-10-18 |   |
| KSTE | Kestrel Express | Portal | Browser | any (portal login) |   | 608 | 40 | 2022-04-02 | Two dispatchers share one login; asked to split, not done yet |
| KYSI | Keystone Pacific Intermodal | API | DrayDispatch | 198.19.155.144/29 |   | 478 | 21 | 2023-10-09 |   |
| LBRE | La Brea Express | API | HaulBoard | 198.19.209.160/29 |   | 368 | 12 | 2025-06-15 |   |
| LKWH | Lakewood Hauling | Portal | Browser | any (portal login) |   | 508 | 39 | 2025-05-25 |   |
| LMTE | Lomita Express | Portal | Browser | any (portal login) |   | 240 | 18 | 2025-05-05 |   |
| LNGF | Long Wharf Freight Lines | API | DrayDispatch | 198.18.113.184/29 | 15 | 982 | 9 | 2022-08-19 |   |

… (53 more rows in the original file)

**Sheet: Known sources**

| Source IP | User agent | What it is | Normal pattern |
|---|---|---|---|
| 10.40.8.5 | HAProxy/2.8 health-check | Load balancer health check | GET /healthz every 10 minutes. Gateway process only; does not touch the database. |
| 10.40.12.30 | Mozilla/5.0 (compatible; Nessus SOAP) | Internal vulnerability scanner | 4th Sunday of the month, 02:00-04:00 local. Unauthenticated scan, so expect a wall of 401 and 404. |
| 198.18.254.20 | StatusHarbor/1.9 (uptime) | Outside uptime monitor | GET / every 15 minutes |
| various | zgrab, curl, "probe" | Internet background scanning | A few an hour against /.env, /wp-login.php and the like, always 404. Not logged unless it trips a trigger. |

**Sheet: Change calendar**

| Ref | Start (local) | End (local) | Service | Change | Requested by | Status |
|---|---|---|---|---|---|---|
| CHG-0281 | 2026-02-11 19:00 | 2026-02-11 20:00 | Gateway | Renew TLS certificate on truckgate.pointferminterminals.com | Graciela Lawson | Completed |
| CLOSURE | 2026-02-16 00:00 | 2026-02-16 23:59 | Terminal | Presidents' Day. Truck gates closed. Leave this day out of traffic baselines. | Paul Ferguson | Completed |
| CHG-0286 | 2026-02-22 02:00 | 2026-02-22 04:00 | All | Monthly vulnerability scan from 10.40.12.30 | Barbara Morris | Completed |
| CHG-0290 | 2026-02-25 19:00 | 2026-02-25 19:30 | Portal | Text change on login page (new helpdesk number) | Hannah Lopez | Completed |
| CHG-0297 | 2026-03-03 19:00 | 2026-03-03 21:00 | Database | Add index to gate-activity table | Graciela Lawson | Completed |
| NOTE | 2026-03-08 02:00 | 2026-03-08 03:00 | All | Clocks go forward. There is no 02:00 local hour on this date. |   |   |
| CHG-0305 | 2026-03-10 10:15 | 2026-03-10 10:30 | Appointments | Release 2.14.0 | Graciela Lawson | Rolled back 10:39 |
| CHG-0309 | 2026-03-12 19:00 | 2026-03-12 20:00 | Appointments | Release 2.14.1 | Graciela Lawson | Completed |
| CHG-0314 | 2026-03-16 19:00 | 2026-03-16 19:30 | Gateway | WAF rule set update, vendor monthly | Barbara Morris | Completed |
| CHG-0318 | 2026-03-21 10:00 | 2026-03-21 14:00 | Reports | ARRF full history pull for their new TMS: gate-activity from 1 Jan 2025 in weekly files, about 1.2 GB, from their registered range | Hannah Lopez | Approved |
| CHG-0320 | 2026-03-22 02:00 | 2026-03-22 04:00 | All | Monthly vulnerability scan from 10.40.12.30 | Barbara Morris | Approved |
| CHG-0323 | 2026-03-25 19:00 | 2026-03-25 21:00 | Database | Patch standby database node | Graciela Lawson | Approved |
| CLOSURE | 2026-03-31 00:00 | 2026-03-31 23:59 | Terminal | Cesar Chavez Day. Truck gates closed. | Paul Ferguson | Planned |

## Web\_Traffic\_Review\_2026-W11.xlsx

[Open the file](inputs/Web_Traffic_Review_2026-W11.xlsx) · Excel workbook, 38 KB

**Sheet: Summary**

| TruckGate weekly web traffic review: 2026-W11 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Period (local) | Mon 9 Mar 2026 00:00 to Sun 15 Mar 2026 23:59 |   |   |   |   |   |   |
| Baseline | W07, W08, W09, W10 (16 Feb left out, gates closed) |   |   |   |   |   |   |
| Records reviewed | 59,681 |   |   |   |   |   |   |
| Reviewer | Keoni Kelley |   |   |   |   |   |   |
| Date of review | 16 Mar 2026 |   |   |   |   |   |   |
| Result | 3 anomalies: 1 operational, 1 client misconfiguration, 1 trend to monitor. Nothing suspicious. 2 items stay open. |   |   |   |   |   |   |
| Daily totals |   |   |   |   |   |   |   |
| Day | Requests | Baseline | Difference | 4xx | 5xx | GB out | Distinct client IPs |
| 2026-03-09 | 9581 | 9588 | -0.0007 | 255 | 0 | 0.0996 | 253 |
| 2026-03-10 | 10129 | 10045 | 0.0084 | 276 | 41 | 0.1177 | 256 |
| 2026-03-11 | 10858 | 10136.5 | 0.0712 | 323 | 0 | 0.1365 | 258 |
| 2026-03-12 | 10442 | 9959 | 0.0485 | 286 | 0 | 0.1088 | 256 |
| 2026-03-13 | 9558 | 9915 | -0.036 | 266 | 0 | 0.1019 | 256 |
| 2026-03-14 | 5109 | 5106.5 | 0.0005 | 86 | 0 | 0.0495 | 235 |
| 2026-03-15 | 4004 | 4012.5 | -0.0021 | 43 | 0 | 0.0346 | 217 |
| Week | 59681 | 58762.5 | 0.0156 | 1535 | 41 | 0.6485 | 264 |
| Five-week trend: requests per week |   |   |   |   |   |   |   |
| Endpoint | W07 | W08 | W09 | W10 | W11 | W07 to W11 |   |
| auth | 11075 | 10466 | 10986 | 11045 | 10831 | -0.022 |   |
| slots | 7703 | 6675 | 7517 | 7730 | 7608 | -0.0123 |   |
| appointments | 10634 | 9334 | 10474 | 10844 | 10754 | 0.0113 |   |
| containers | 12303 | 10727 | 11948 | 12470 | 12442 | 0.0113 |   |
| vessels | 14186 | 14145 | 14174 | 14050 | 14899 | 0.0503 |   |
| reports | 388 | 411 | 382 | 422 | 368 | -0.0515 |   |
| other | 2746 | 3881 | 2741 | 2800 | 2779 | 0.012 |   |
| Five-week trend: weekly p95, ms (median of weekday 07:00-16:59 hourly p95) |   |   |   |   |   |   |   |
| Endpoint | W07 | W08 | W09 | W10 | W11 | W07 to W11 |   |
| auth | 142 | 140.5 | 138 | 144 | 138.5 | -0.0246 |   |
| slots | 235.5 | 234 | 250.5 | 279 | 307 | 0.3036 |   |
| appointments | 289.5 | 285 | 279 | 291 | 282.5 | -0.0242 |   |
| containers | 128 | 125.5 | 124 | 126 | 129 | 0.0078 |   |
| vessels | 40 | 40 | 41 | 40 | 40 | 0 |   |
| reports | 2597 | 2430 | 2799 | 2508 | 2618.5 | 0.0083 |   |
| other | 17 | 17 | 17 | 16 | 16 | -0.0588 |   |

(2 charts on this sheet)

**Sheet: Hourly**

| Hour (local) | auth | auth baseline | slots | slots baseline | appointments | appointments baseline | containers | containers baseline | vessels | vessels baseline | reports | reports baseline | other | other baseline | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03-09 | 45 | 45 | 7 | 5 | 10 | 9 | 20 | 18 | 81 | 80 | 0 | 0 | 11 | 12 | 174 |
| 2026-03-09 01:00 | 42 | 46 | 1 | 3 | 4 | 5 | 13 | 11 | 80 | 80 | 0 | 0 | 12 | 12 | 152 |
| 2026-03-09 02:00 | 40 | 41 | 3 | 1 | 2 | 3 | 4 | 6 | 80 | 80 | 0 | 0 | 13 | 11 | 142 |
| 2026-03-09 03:00 | 45 | 42 | 1 | 1 | 3 | 4 | 1 | 7 | 80 | 80 | 0 | 0 | 11 | 13 | 141 |
| 2026-03-09 04:00 | 43 | 43 | 1 | 2 | 8 | 2 | 7 | 8 | 80 | 81 | 1 | 0 | 14 | 14 | 154 |
| 2026-03-09 05:00 | 43 | 52 | 21 | 20 | 31 | 30 | 40 | 38 | 81 | 80 | 1 | 0 | 15 | 14 | 232 |
| 2026-03-09 06:00 | 83 | 85 | 49 | 62 | 90 | 95 | 104 | 106 | 83 | 85 | 1 | 4 | 17 | 16 | 427 |
| 2026-03-09 07:00 | 110 | 116 | 77 | 106 | 130 | 124 | 175 | 148 | 89 | 91 | 6 | 9 | 27 | 22 | 614 |
| 2026-03-09 08:00 | 103 | 106 | 105 | 103 | 151 | 125 | 153 | 175 | 93 | 95 | 4 | 6 | 25 | 22 | 634 |
| 2026-03-09 09:00 | 111 | 94 | 88 | 113 | 139 | 128 | 160 | 150 | 90 | 94 | 7 | 7 | 24 | 20 | 619 |
| 2026-03-09 10:00 | 93 | 81 | 101 | 78 | 120 | 114 | 137 | 160 | 85 | 88 | 2 | 6 | 24 | 16 | 562 |
| 2026-03-09 11:00 | 75 | 86 | 82 | 101 | 123 | 123 | 145 | 146 | 87 | 89 | 8 | 10 | 19 | 21 | 539 |
| 2026-03-09 12:00 | 72 | 78 | 62 | 74 | 104 | 87 | 118 | 106 | 93 | 89 | 3 | 6 | 26 | 21 | 478 |
| 2026-03-09 13:00 | 78 | 95 | 92 | 90 | 118 | 129 | 171 | 138 | 89 | 89 | 5 | 8 | 19 | 19 | 572 |
| 2026-03-09 14:00 | 93 | 102 | 96 | 94 | 150 | 145 | 149 | 148 | 100 | 90 | 10 | 6 | 17 | 23 | 615 |
| 2026-03-09 15:00 | 102 | 87 | 180 | 180 | 256 | 243 | 143 | 123 | 98 | 92 | 5 | 6 | 21 | 26 | 805 |
| 2026-03-09 16:00 | 90 | 82 | 83 | 84 | 130 | 138 | 125 | 132 | 96 | 88 | 3 | 3 | 19 | 19 | 546 |
| 2026-03-09 17:00 | 57 | 80 | 52 | 57 | 75 | 84 | 86 | 95 | 94 | 85 | 1 | 3 | 13 | 16 | 378 |
| 2026-03-09 18:00 | 65 | 69 | 37 | 55 | 62 | 76 | 86 | 86 | 93 | 82 | 1 | 3 | 15 | 15 | 359 |
| 2026-03-09 19:00 | 72 | 74 | 42 | 37 | 68 | 59 | 76 | 82 | 91 | 84 | 1 | 2 | 12 | 15 | 362 |
| 2026-03-09 20:00 | 56 | 66 | 33 | 34 | 49 | 62 | 62 | 69 | 88 | 82 | 0 | 2 | 15 | 15 | 303 |
| 2026-03-09 21:00 | 63 | 58 | 27 | 30 | 47 | 38 | 54 | 58 | 89 | 82 | 1 | 1 | 14 | 14 | 295 |
| 2026-03-09 22:00 | 53 | 51 | 19 | 17 | 39 | 32 | 46 | 46 | 89 | 80 | 0 | 2 | 13 | 14 | 259 |
| 2026-03-09 23:00 | 54 | 53 | 12 | 9 | 20 | 20 | 32 | 33 | 89 | 82 | 0 | 0 | 12 | 14 | 219 |
| 2026-03-10 | 42 | 48 | 10 | 10.5 | 16 | 18 | 29 | 33.5 | 88 | 80 | 1 | 0.5 | 19 | 12.5 | 205 |
| 2026-03-10 01:00 | 44 | 49.5 | 5 | 5.5 | 6 | 9.5 | 20 | 23.5 | 88 | 80 | 0 | 0.5 | 12 | 14.5 | 175 |
| 2026-03-10 02:00 | 50 | 43.5 | 1 | 4 | 4 | 6.5 | 15 | 13.5 | 90 | 80.5 | 2 | 0 | 17 | 16.5 | 179 |
| 2026-03-10 03:00 | 41 | 48 | 6 | 2.5 | 11 | 4.5 | 14 | 11.5 | 90 | 80 | 0 | 0 | 11 | 14.5 | 173 |
| 2026-03-10 04:00 | 50 | 48 | 2 | 4.5 | 3 | 10.5 | 12 | 17.5 | 89 | 80.5 | 0 | 0 | 23 | 17 | 179 |
| 2026-03-10 05:00 | 47 | 44.5 | 15 | 18 | 34 | 28 | 49 | 41 | 90 | 80.5 | 0 | 0 | 17 | 15.5 | 252 |
| 2026-03-10 06:00 | 91 | 86 | 59 | 62.5 | 96 | 106.5 | 111 | 114.5 | 94 | 83.5 | 1 | 1.5 | 19 | 18 | 471 |
| 2026-03-10 07:00 | 106 | 119.5 | 104 | 92.5 | 147 | 142 | 151 | 162 | 91 | 92.5 | 5 | 5.5 | 22 | 20 | 626 |
| 2026-03-10 08:00 | 93 | 103 | 118 | 103.5 | 164 | 144.5 | 186 | 177 | 100 | 95 | 3 | 6 | 25 | 25 | 689 |
| 2026-03-10 09:00 | 102 | 101 | 102 | 104 | 142 | 144.5 | 179 | 187.5 | 108 | 92.5 | 7 | 8.5 | 23 | 27 | 663 |
| 2026-03-10 10:00 | 75 | 92 | 97 | 97.5 | 120 | 132.5 | 135 | 161.5 | 103 | 90.5 | 6 | 5 | 25 | 21.5 | 561 |
| 2026-03-10 11:00 | 91 | 86.5 | 97 | 96 | 105 | 124 | 145 | 156 | 93 | 90 | 3 | 7 | 22 | 24 | 556 |
| 2026-03-10 12:00 | 74 | 82.5 | 65 | 69.5 | 99 | 97 | 116 | 120.5 | 98 | 87.5 | 8 | 2.5 | 19 | 19 | 479 |
| 2026-03-10 13:00 | 82 | 88 | 68 | 89 | 120 | 123.5 | 167 | 143.5 | 101 | 91 | 3 | 4.5 | 20 | 22.5 | 561 |
| 2026-03-10 14:00 | 93 | 96 | 104 | 110 | 129 | 132 | 156 | 161.5 | 104 | 88.5 | 13 | 7.5 | 20 | 25.5 | 619 |
| 2026-03-10 15:00 | 104 | 103.5 | 170 | 190 | 262 | 256.5 | 174 | 157 | 102 | 90 | 6 | 5 | 24 | 22 | 842 |
| 2026-03-10 16:00 | 84 | 87.5 | 114 | 88 | 147 | 149.5 | 150 | 130.5 | 96 | 89 | 4 | 4.5 | 25 | 19 | 620 |
| 2026-03-10 17:00 | 63 | 75.5 | 55 | 64.5 | 88 | 83.5 | 96 | 93 | 91 | 83.5 | 5 | 2 | 17 | 18 | 415 |
| 2026-03-10 18:00 | 75 | 73.5 | 37 | 44 | 63 | 82.5 | 83 | 86.5 | 90 | 85.5 | 1 | 1 | 20 | 18 | 369 |
| 2026-03-10 19:00 | 71 | 67 | 42 | 39.5 | 60 | 67.5 | 65 | 80.5 | 92 | 85 | 1 | 1 | 16 | 17.5 | 347 |
| 2026-03-10 20:00 | 63 | 70.5 | 46 | 34 | 49 | 57.5 | 90 | 74.5 | 91 | 83 | 2 | 0 | 12 | 16 | 353 |
| 2026-03-10 21:00 | 67 | 64.5 | 30 | 24.5 | 38 | 43.5 | 57 | 63 | 90 | 82 | 0 | 1 | 12 | 16.5 | 294 |
| 2026-03-10 22:00 | 51 | 55 | 26 | 17.5 | 26 | 30 | 64 | 42 | 88 | 82.5 | 0 | 1 | 16 | 15 | 271 |
| 2026-03-10 23:00 | 53 | 55.5 | 11 | 13.5 | 23 | 19.5 | 42 | 38 | 88 | 81.5 | 0 | 0 | 13 | 14.5 | 230 |
| 2026-03-11 | 52 | 47 | 5 | 9 | 14 | 17 | 31 | 38.5 | 88 | 81 | 1 | 0.5 | 20 | 13.5 | 211 |
| 2026-03-11 01:00 | 48 | 47 | 6 | 7 | 12 | 8.5 | 32 | 23.5 | 88 | 80.5 | 0 | 0 | 13 | 17 | 199 |
| 2026-03-11 02:00 | 46 | 52 | 3 | 3 | 7 | 6.5 | 17 | 15 | 88 | 80 | 0 | 0 | 16 | 15.5 | 177 |
| 2026-03-11 03:00 | 48 | 49 | 1 | 2.5 | 7 | 5.5 | 15 | 9.5 | 88 | 80 | 0 | 0 | 13 | 15 | 172 |
| 2026-03-11 04:00 | 46 | 48 | 9 | 5 | 9 | 8 | 24 | 17 | 89 | 80.5 | 0 | 0 | 14 | 16.5 | 191 |
| 2026-03-11 05:00 | 48 | 51.5 | 26 | 17.5 | 28 | 31.5 | 43 | 36.5 | 88 | 80 | 0 | 0 | 15 | 16.5 | 248 |
| 2026-03-11 06:00 | 92 | 81.5 | 68 | 66.5 | 97 | 99 | 132 | 109.5 | 96 | 89 | 6 | 2 | 22 | 21 | 513 |
| 2026-03-11 07:00 | 123 | 113 | 97 | 113.5 | 157 | 147 | 182 | 176 | 102 | 91.5 | 5 | 6 | 24 | 25.5 | 690 |
| 2026-03-11 08:00 | 100 | 109 | 122 | 104.5 | 134 | 145.5 | 188 | 173.5 | 112 | 95 | 11 | 10 | 18 | 21.5 | 685 |
| 2026-03-11 09:00 | 106 | 91 | 87 | 101 | 192 | 144 | 197 | 177 | 97 | 91 | 4 | 4 | 31 | 20 | 714 |
| 2026-03-11 10:00 | 96 | 87 | 128 | 102.5 | 128 | 130 | 149 | 166.5 | 108 | 88.5 | 9 | 6 | 18 | 21.5 | 636 |

… (109 more rows and more columns in the original file)

**Sheet: Flags**

| From (local) | To (local) | Endpoint | Trigger | Observed | Baseline / limit | Account or source | Anomaly |
|---|---|---|---|---|---|---|---|
| Tue 10 Mar 10:00 | Tue 10 Mar 10:59 | appointments | E2 | 41 of 120 requests 5xx (34%) | 2% | all clients | W11-01 |
| Mon 9 Mar 13:20 | Fri 13 Mar 09:00 | vessels | C2 | one request every 5 min | 15 min agreed | RDND | W11-02 |
| W08 | W11 | slots | T1 | weekly p95 234.0 &gt; 250.5 &gt; 279.0 &gt; 307.0 ms | 3 weeks rising, 15% | all clients | W11-03 |

**Sheet: Anomalies**

| No. | First seen (local) | Last seen (local) | Endpoint | Account / source | What changed | Observed against baseline | Evidence in the log | Assessment | Disposition | Severity | Follow-up | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W11-01 | Tue 10 Mar 10:17:11 | Tue 10 Mar 10:38:59 | appointments | All clients | Burst of 500 errors on every appointments method | 41 of 47 requests failed (normal 5xx: none). Request volume normal. | uri starts /v2/appointments, status 500, 10:17-10:38. Other endpoints clean in the same minutes. | Starts two minutes into release 2.14.0 (CHG-0305) and stops at rollback. Release fault. | Operational | Medium | None. 2.14.1 went in Thu 12 Mar without errors. | Graciela Lawson | Closed |
| W11-02 | Mon 09 Mar 13:22 | Fri 13 Mar 08:57 | vessels | RDND (Redondo Drayage), 198.19.33.9 | Vessel schedule polled every 5 minutes instead of every 15 | 1104 requests in the period against about 366 at the agreed rate. Too small to move the endpoint total. | account RDND, /v2/vessels/schedule, gaps of 300 s. Same IP and user agent as before. | Setting changed on their side. Emailed 12 Mar, they put it back Friday morning. | Client misconfiguration | Low | Confirm the 15 minute interval holds through W12. | Keoni Kelley | Open |
| W11-03 | W09 | W11 | slots | All clients | Response time creeping up week on week | Weekly p95 234.0 ms in W08, 307.0 ms in W11 (+31%). Request count flat. Other endpoints flat. | Hourly roll-up, slots, p95\_ms, weekday 07:00-16:59 | Not load. Cause not known yet. | Monitor | Low | Look again in W12. Pass to Graciela if it rises a fourth week. | Keoni Kelley | Open |

**Sheet: Open items**

| No. | Opened | Item | Position this week | Status |
|---|---|---|---|---|
| W10-01 | W10 | UNND developer calling the API from a home address (Torrance) | Hannah confirmed it is their new dispatch system project. Noted on the account, testing now planned for 16-20 Mar. | Closed |
| W11-02 | W11 | RDND polling interval | Back to 15 minutes since Fri 13 Mar 09:00. Confirm it holds. | Open |
| W11-03 | W11 | slots response time trend | Third weekly rise in a row. Watch W12. | Open |

## ip\_lookup\_2026-W12.csv

[Open the file](inputs/ip_lookup_2026-W12.csv) · CSV table, 20 KB

| client\_ip | network\_name | network\_type | city | country |
|---|---|---|---|---|
| 10.40.8.5 | Internal - load balancer | Internal | San Pedro, CA | US |
| 10.40.12.30 | Internal - vulnerability scanner | Internal | San Pedro, CA | US |
| 192.0.2.19 | NordVault Cloud | Hosting / data centre |   | NL |
| 192.0.2.29 | Quanta VPS | Hosting / data centre |   | BR |
| 192.0.2.45 | NordVault Cloud | Hosting / data centre |   | NL |
| 192.0.2.50 | NordVault Cloud | Hosting / data centre |   | RO |
| 192.0.2.78 | Veltrix Hosting | Hosting / data centre |   | DE |
| 192.0.2.80 | Veltrix Hosting | Hosting / data centre |   | RO |
| 192.0.2.84 | Serverhaus DC | Hosting / data centre |   | RO |
| 192.0.2.91 | Serverhaus DC | Hosting / data centre |   | BR |
| 192.0.2.171 | Blue Mesa Compute | Hosting / data centre |   | RO |
| 192.0.2.180 | Veltrix Hosting | Hosting / data centre |   | US |
| 192.0.2.186 | Veltrix Hosting | Hosting / data centre |   | US |
| 192.0.2.187 | Veltrix Hosting | Hosting / data centre |   | US |
| 192.0.2.189 | Serverhaus DC | Hosting / data centre |   | BR |
| 192.0.2.196 | Veltrix Hosting | Hosting / data centre |   | US |
| 192.0.2.200 | Veltrix Hosting | Hosting / data centre |   | US |
| 192.0.2.201 | Serverhaus DC | Hosting / data centre |   | BR |
| 192.0.2.210 | Veltrix Hosting | Hosting / data centre |   | US |
| 192.0.2.214 | Veltrix Hosting | Hosting / data centre |   | US |
| 192.0.2.229 | Veltrix Hosting | Hosting / data centre |   | US |
| 192.0.2.234 | Blue Mesa Compute | Hosting / data centre |   | NL |
| 192.0.2.243 | Quanta VPS | Hosting / data centre |   | NL |
| 198.18.2.9 | Pacific Crest Broadband (business) | Business ISP | Los Angeles, CA | US |
| 198.18.2.10 | Pacific Crest Broadband (business) | Business ISP | Los Angeles, CA | US |
| 198.18.3.49 | Pacific Crest Broadband (business) | Business ISP | Long Beach, CA | US |
| 198.18.3.50 | Pacific Crest Broadband (business) | Business ISP | Long Beach, CA | US |
| 198.18.8.193 | Coastal Cable Business | Business ISP | San Pedro, CA | US |
| 198.18.8.194 | Coastal Cable Business | Business ISP | San Pedro, CA | US |
| 198.18.9.225 | Harborlink Communications (business) | Business ISP | Ontario, CA | US |
| 198.18.10.57 | SoCal Metro Fiber (business) | Business ISP | Gardena, CA | US |
| 198.18.10.58 | SoCal Metro Fiber (business) | Business ISP | Gardena, CA | US |
| 198.18.17.161 | SoCal Metro Fiber (business) | Business ISP | Fontana, CA | US |
| 198.18.19.169 | SoCal Metro Fiber (business) | Business ISP | Wilmington, CA | US |
| 198.18.22.73 | Pacific Crest Broadband (business) | Business ISP | Fontana, CA | US |
| 198.18.22.74 | Pacific Crest Broadband (business) | Business ISP | Fontana, CA | US |
| 198.18.29.17 | SoCal Metro Fiber (business) | Business ISP | Compton, CA | US |
| 198.18.29.18 | SoCal Metro Fiber (business) | Business ISP | Compton, CA | US |
| 198.18.31.41 | Coastal Cable Business | Business ISP | Los Angeles, CA | US |
| 198.18.31.42 | Coastal Cable Business | Business ISP | Los Angeles, CA | US |
| 198.18.35.233 | SoCal Metro Fiber (business) | Business ISP | Wilmington, CA | US |
| 198.18.35.234 | SoCal Metro Fiber (business) | Business ISP | Wilmington, CA | US |
| 198.18.38.33 | Pacific Crest Broadband (business) | Business ISP | Wilmington, CA | US |
| 198.18.38.34 | Pacific Crest Broadband (business) | Business ISP | Wilmington, CA | US |
| 198.18.39.145 | SoCal Metro Fiber (business) | Business ISP | Ontario, CA | US |
| 198.18.41.33 | Coastal Cable Business | Business ISP | Wilmington, CA | US |
| 198.18.41.34 | Coastal Cable Business | Business ISP | Wilmington, CA | US |
| 198.18.43.153 | Coastal Cable Business | Business ISP | San Pedro, CA | US |
| 198.18.43.154 | Coastal Cable Business | Business ISP | San Pedro, CA | US |
| 198.18.47.217 | Coastal Cable Business | Business ISP | Long Beach, CA | US |
| 198.18.55.225 | Pacific Crest Broadband (business) | Business ISP | Compton, CA | US |
| 198.18.55.226 | Pacific Crest Broadband (business) | Business ISP | Compton, CA | US |
| 198.18.63.121 | Coastal Cable Business | Business ISP | Wilmington, CA | US |
| 198.18.67.169 | Coastal Cable Business | Business ISP | Compton, CA | US |
| 198.18.82.209 | SoCal Metro Fiber (business) | Business ISP | Ontario, CA | US |
| 198.18.91.137 | Coastal Cable Business | Business ISP | Wilmington, CA | US |
| 198.18.94.89 | Pacific Crest Broadband (business) | Business ISP | Fontana, CA | US |
| 198.18.99.113 | Pacific Crest Broadband (business) | Business ISP | Carson, CA | US |
| 198.18.99.114 | Pacific Crest Broadband (business) | Business ISP | Carson, CA | US |

… (236 more rows in the original file)

## truckgate\_hourly\_2026-W08\_to\_W11.csv

[Open the file](inputs/truckgate_hourly_2026-W08_to_W11.csv) · CSV table, 342 KB

| hour\_utc | hour\_local | iso\_week | endpoint | requests | resp\_2xx\_3xx | resp\_4xx | resp\_5xx | bytes\_out | unique\_clients | p95\_ms |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-02-16T08:00Z | 2026-02-16 00:00 | 2026-W08 | appointments | 1 | 1 | 0 | 0 | 6146 | 1 | 52 |
| 2026-02-16T08:00Z | 2026-02-16 00:00 | 2026-W08 | auth | 40 | 40 | 0 | 0 | 37271 | 40 | 124 |
| 2026-02-16T08:00Z | 2026-02-16 00:00 | 2026-W08 | containers | 4 | 4 | 0 | 0 | 5191 | 4 | 96 |
| 2026-02-16T08:00Z | 2026-02-16 00:00 | 2026-W08 | other | 12 | 11 | 1 | 0 | 54761 | 4 | 12 |
| 2026-02-16T08:00Z | 2026-02-16 00:00 | 2026-W08 | reports | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-02-16T08:00Z | 2026-02-16 00:00 | 2026-W08 | slots | 2 | 2 | 0 | 0 | 36949 | 2 | 109 |
| 2026-02-16T08:00Z | 2026-02-16 00:00 | 2026-W08 | vessels | 80 | 80 | 0 | 0 | 681819 | 24 | 37 |
| 2026-02-16T09:00Z | 2026-02-16 01:00 | 2026-W08 | appointments | 2 | 2 | 0 | 0 | 13305 | 2 | 205 |
| 2026-02-16T09:00Z | 2026-02-16 01:00 | 2026-W08 | auth | 43 | 43 | 0 | 0 | 39950 | 40 | 152 |
| 2026-02-16T09:00Z | 2026-02-16 01:00 | 2026-W08 | containers | 9 | 8 | 1 | 0 | 13743 | 8 | 111 |
| 2026-02-16T09:00Z | 2026-02-16 01:00 | 2026-W08 | other | 11 | 11 | 0 | 0 | 54608 | 3 | 14 |
| 2026-02-16T09:00Z | 2026-02-16 01:00 | 2026-W08 | reports | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-02-16T09:00Z | 2026-02-16 01:00 | 2026-W08 | slots | 1 | 1 | 0 | 0 | 11073 | 1 | 85 |
| 2026-02-16T09:00Z | 2026-02-16 01:00 | 2026-W08 | vessels | 80 | 80 | 0 | 0 | 684115 | 24 | 44 |
| 2026-02-16T10:00Z | 2026-02-16 02:00 | 2026-W08 | appointments | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-02-16T10:00Z | 2026-02-16 02:00 | 2026-W08 | auth | 41 | 41 | 0 | 0 | 37885 | 41 | 113 |
| 2026-02-16T10:00Z | 2026-02-16 02:00 | 2026-W08 | containers | 1 | 0 | 1 | 0 | 96 | 1 | 43 |
| 2026-02-16T10:00Z | 2026-02-16 02:00 | 2026-W08 | other | 14 | 14 | 0 | 0 | 102274 | 6 | 15 |
| 2026-02-16T10:00Z | 2026-02-16 02:00 | 2026-W08 | reports | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-02-16T10:00Z | 2026-02-16 02:00 | 2026-W08 | slots | 1 | 1 | 0 | 0 | 18544 | 1 | 108 |
| 2026-02-16T10:00Z | 2026-02-16 02:00 | 2026-W08 | vessels | 80 | 80 | 0 | 0 | 684440 | 24 | 42 |
| 2026-02-16T11:00Z | 2026-02-16 03:00 | 2026-W08 | appointments | 3 | 3 | 0 | 0 | 12522 | 3 | 114 |
| 2026-02-16T11:00Z | 2026-02-16 03:00 | 2026-W08 | auth | 40 | 39 | 1 | 0 | 36132 | 38 | 154 |
| 2026-02-16T11:00Z | 2026-02-16 03:00 | 2026-W08 | containers | 2 | 2 | 0 | 0 | 3253 | 2 | 108 |
| 2026-02-16T11:00Z | 2026-02-16 03:00 | 2026-W08 | other | 12 | 11 | 1 | 0 | 54761 | 4 | 12 |
| 2026-02-16T11:00Z | 2026-02-16 03:00 | 2026-W08 | reports | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-02-16T11:00Z | 2026-02-16 03:00 | 2026-W08 | slots | 1 | 1 | 0 | 0 | 16240 | 1 | 97 |
| 2026-02-16T11:00Z | 2026-02-16 03:00 | 2026-W08 | vessels | 80 | 80 | 0 | 0 | 683529 | 24 | 45 |
| 2026-02-16T12:00Z | 2026-02-16 04:00 | 2026-W08 | appointments | 2 | 2 | 0 | 0 | 13832 | 2 | 165 |
| 2026-02-16T12:00Z | 2026-02-16 04:00 | 2026-W08 | auth | 41 | 40 | 1 | 0 | 36967 | 40 | 111 |
| 2026-02-16T12:00Z | 2026-02-16 04:00 | 2026-W08 | containers | 4 | 4 | 0 | 0 | 6367 | 4 | 102 |
| 2026-02-16T12:00Z | 2026-02-16 04:00 | 2026-W08 | other | 17 | 13 | 4 | 0 | 271680 | 8 | 16 |
| 2026-02-16T12:00Z | 2026-02-16 04:00 | 2026-W08 | reports | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-02-16T12:00Z | 2026-02-16 04:00 | 2026-W08 | slots | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-02-16T12:00Z | 2026-02-16 04:00 | 2026-W08 | vessels | 80 | 80 | 0 | 0 | 685171 | 24 | 47 |
| 2026-02-16T13:00Z | 2026-02-16 05:00 | 2026-W08 | appointments | 9 | 8 | 1 | 0 | 34191 | 9 | 191 |
| 2026-02-16T13:00Z | 2026-02-16 05:00 | 2026-W08 | auth | 46 | 45 | 1 | 0 | 41623 | 44 | 141 |
| 2026-02-16T13:00Z | 2026-02-16 05:00 | 2026-W08 | containers | 9 | 9 | 0 | 0 | 13206 | 9 | 123 |
| 2026-02-16T13:00Z | 2026-02-16 05:00 | 2026-W08 | other | 13 | 12 | 1 | 0 | 233105 | 5 | 8 |
| 2026-02-16T13:00Z | 2026-02-16 05:00 | 2026-W08 | reports | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-02-16T13:00Z | 2026-02-16 05:00 | 2026-W08 | slots | 4 | 4 | 0 | 0 | 56524 | 4 | 155 |
| 2026-02-16T13:00Z | 2026-02-16 05:00 | 2026-W08 | vessels | 80 | 80 | 0 | 0 | 684406 | 24 | 42 |
| 2026-02-16T14:00Z | 2026-02-16 06:00 | 2026-W08 | appointments | 24 | 24 | 0 | 0 | 103271 | 21 | 254 |
| 2026-02-16T14:00Z | 2026-02-16 06:00 | 2026-W08 | auth | 51 | 50 | 1 | 0 | 46282 | 47 | 142 |
| 2026-02-16T14:00Z | 2026-02-16 06:00 | 2026-W08 | containers | 19 | 18 | 1 | 0 | 27857 | 18 | 88 |
| 2026-02-16T14:00Z | 2026-02-16 06:00 | 2026-W08 | other | 13 | 13 | 0 | 0 | 98154 | 5 | 15 |
| 2026-02-16T14:00Z | 2026-02-16 06:00 | 2026-W08 | reports | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-02-16T14:00Z | 2026-02-16 06:00 | 2026-W08 | slots | 7 | 7 | 0 | 0 | 102946 | 7 | 187 |
| 2026-02-16T14:00Z | 2026-02-16 06:00 | 2026-W08 | vessels | 80 | 80 | 0 | 0 | 685341 | 24 | 40 |
| 2026-02-16T15:00Z | 2026-02-16 07:00 | 2026-W08 | appointments | 24 | 23 | 1 | 0 | 98213 | 20 | 300 |
| 2026-02-16T15:00Z | 2026-02-16 07:00 | 2026-W08 | auth | 51 | 51 | 0 | 0 | 46970 | 45 | 126 |
| 2026-02-16T15:00Z | 2026-02-16 07:00 | 2026-W08 | containers | 34 | 31 | 3 | 0 | 47722 | 30 | 114 |
| 2026-02-16T15:00Z | 2026-02-16 07:00 | 2026-W08 | other | 11 | 11 | 0 | 0 | 21922 | 3 | 16 |
| 2026-02-16T15:00Z | 2026-02-16 07:00 | 2026-W08 | reports | 1 | 1 | 0 | 0 | 785961 | 1 | 1786 |
| 2026-02-16T15:00Z | 2026-02-16 07:00 | 2026-W08 | slots | 18 | 17 | 1 | 0 | 261985 | 17 | 208 |
| 2026-02-16T15:00Z | 2026-02-16 07:00 | 2026-W08 | vessels | 83 | 83 | 0 | 0 | 707720 | 27 | 43 |
| 2026-02-16T16:00Z | 2026-02-16 08:00 | 2026-W08 | appointments | 27 | 27 | 0 | 0 | 142387 | 27 | 272 |
| 2026-02-16T16:00Z | 2026-02-16 08:00 | 2026-W08 | auth | 49 | 47 | 2 | 0 | 43805 | 47 | 161 |
| 2026-02-16T16:00Z | 2026-02-16 08:00 | 2026-W08 | containers | 35 | 35 | 0 | 0 | 51835 | 34 | 140 |

… (4,638 more rows in the original file)

## truckgate\_http\_2026-W12.csv.gz

[Open the file](inputs/truckgate_http_2026-W12.csv.gz) · GZ file, 1.3 MB

GZ file (1,305 KB).
