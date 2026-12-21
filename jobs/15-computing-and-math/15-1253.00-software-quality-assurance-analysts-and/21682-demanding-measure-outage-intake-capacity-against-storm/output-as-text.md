# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## oip\_capacity.db

[Open the file](output/oip_capacity.db) · SQLite database, 10.2 MB

**Table: source\_files** (12 rows)

| file | sha256 | bytes | loaded\_into | rows\_loaded |
|---|---|---|---|---|
| OIP-REQ-014\_Capacity\_Requirements\_v3.2.docx | 09b67949e8484c6c9978b463cce6f13158a212e28a103fd54ea774867d322750 | 39097 | requirements, growth\_factors, parameters | 12 |
| PE-2026-31\_July\_capacity\_runs\_summary.pdf | ad870c55641bf55cb4511e46031e0541ffd2719575d13245fbc036c22683b973 | 42865 | july\_summary\_findings, test\_environment | 12 |
| T\_Hill\_capacity\_options.eml | 900901a718fa27d909e9caedb5ec17af7497a2de92d3855691693f70e279026d | 2277 | options, parameters | 8 |
| data\_notes.txt | 13ec87a57d9f406ba18f21fc3fc637e788896d2412cf4d7404a5e2a9eb304e7d | 2199 | table\_notes |   |
| perf\_metrics\_1min.csv | 15398dcf3e19514d1c15c41471eec4fd438a50d5d17ff7ab0c53286a8548e952 | 14546 | perf\_metrics\_1min | 198 |
| prod\_config\_export.json | decded34bfd2e0ead7569436fe320df6e4c0764b54548cad3b83d6622535a717 | 2715 | prod\_config | 65 |
| prod\_topic\_partitions.csv | 8931dfa6172d2a65a74db261c9e70e650ad6a64e2d12a48ec1cb834cacc8aa35 | 654 | prod\_topic\_partitions | 24 |
| r104\_gateway.csv.gz | 5c7b3c4ad1510c483b83bc66d330a937b49dbcd26d7f2c457f02b454f766bb49 | 323585 | r104\_gateway | 25812 |
| r104\_loadtest.yaml | 493ff9be73c5655130d51a61b201af1c1128994e0f2e0c842c87ab80cecccb07 | 1302 | test\_config | 38 |
| r104\_lookups\_inj3.csv.gz | 93e688b8f478eaea8b10c4f5f74269abdf3e869bbe02433032ddc6b1e91c2ee8 | 207995 | r104\_lookups\_inj3 | 32771 |
| r104\_worker.csv.gz | fd4543a8fdfe1935cf6d044a3ca7f0fe3672c300d120415f4094c57473a1b739 | 475382 | r104\_worker | 25718 |
| storm\_RV-2025-0723\_intake.xlsx | caec10bb5a095e845866402fccfa9d9af64ad4308433d1ea5fcfef9a14012d65 | 148692 | storm\_\* (5 tables) | 5877 |

**Table: table\_notes** (19 rows)

| table\_name | column\_name | note |
|---|---|---|
| \* | \*\_utc | UTC, as supplied. All hosts on one time source, worst offset 4 ms. |
| \* | \*\_ms | Added when loading: the \*\_utc time as milliseconds since 1 Jan 1970. elapsed\_ms is as supplied. |
| storm\_\* | interval\_start\_local | Eastern daylight time, start of a 5-minute interval. 23 Jul 2025 13:00 to 24 Jul 05:00. |
| r104\_gateway |   | One row per customer report sent in R-104. http\_status 202 accepted, 400 malformed on purpose. partition and offset blank if not accepted. Offsets count from 0 in each partition. |
| r104\_worker |   | One row per ticket made in R-104. polled = picked up (up to 5 at a time), started = work began, ticketed = ticket made. |
| r104\_lookups\_inj3 |   | Status lookups from injector 3 of 5 only. The other four logs were overwritten by R-105. lookup\_no added when loading (file order). |
| perf\_metrics\_1min |   | One row per minute. R-101 reports only, R-102 lookups only, R-103 last gasp only, R-104 all three. Lookups and last gasp are all injectors together. |
| perf\_metrics\_1min | report\_queue\_depth | Accepted and not yet ticketed at the end of the minute. |
| perf\_metrics\_1min | last\_gasp\_lag\_p95\_s | 95th percentile for the minute, message received to outage correlated. |
| perf\_metrics\_1min | app\_cpu\_pct | Average over the application nodes that were up. |
| storm\_reports\_5min | received | Every request that reached the gateway, including automatic resends. Demand = received - resends (view v\_storm\_5min). |
| storm\_reports\_5min | accepted | Storm Desk took at most 9 a second, so accepted understates demand. |
| prod\_topic\_partitions |   | 30 days to 9 Sep 2026. No storms in that window. |
| prod\_config |   | prod\_config\_export.json, one row per setting, nested names joined with /. |
| test\_config |   | r104\_loadtest.yaml, one row per setting, nested names joined with /. |

… (4 more rows in the original file)

**Table: r104\_gateway** (25,812 rows)

| report\_id | received\_utc | channel | feeder\_id | http\_status | partition | offset | received\_ms |
|---|---|---|---|---|---|---|---|
| R104-100000 | 2026-07-21T14:00:00.044Z | APP | YPS-1705 | 202 | 19 | 0 | 1784642400044 |
| R104-100001 | 2026-07-21T14:00:00.093Z | APP | RDF-1195 | 202 | 3 | 0 | 1784642400093 |
| R104-100002 | 2026-07-21T14:00:00.098Z | WEB | FRM-1596 | 202 | 4 | 0 | 1784642400098 |
| R104-100003 | 2026-07-21T14:00:00.172Z | APP | LIV-1229 | 202 | 10 | 0 | 1784642400172 |
| R104-100004 | 2026-07-21T14:00:00.176Z | IVR | DRB-1603 | 202 | 16 | 0 | 1784642400176 |
| R104-100005 | 2026-07-21T14:00:00.375Z | IVR | TAY-1475 | 202 | 7 | 0 | 1784642400375 |
| R104-100006 | 2026-07-21T14:00:00.686Z | WEB | PHR-1240 | 202 | 22 | 0 | 1784642400686 |
| R104-100007 | 2026-07-21T14:00:00.723Z | IVR | RMO-1697 | 202 | 7 | 1 | 1784642400723 |
| R104-100008 | 2026-07-21T14:00:00.726Z | APP | TAY-1558 | 202 | 18 | 0 | 1784642400726 |
| R104-100009 | 2026-07-21T14:00:00.728Z | APP | CAN-1147 | 202 | 10 | 1 | 1784642400728 |
| R104-100010 | 2026-07-21T14:00:00.776Z | APP | NOV-1051 | 202 | 22 | 1 | 1784642400776 |
| R104-100011 | 2026-07-21T14:00:00.777Z | APP | DRB-1694 | 202 | 17 | 0 | 1784642400777 |
| R104-100012 | 2026-07-21T14:00:00.818Z | APP | MTC-1944 | 202 | 17 | 1 | 1784642400818 |
| R104-100013 | 2026-07-21T14:00:00.989Z | IVR | MON-1579 | 202 | 20 | 0 | 1784642400989 |
| R104-100014 | 2026-07-21T14:00:00.995Z | APP | WST-1003 | 202 | 6 | 0 | 1784642400995 |

… (25,797 more rows in the original file)

**Table: r104\_worker** (25,718 rows)

| ticket\_id | report\_id | partition | offset | node | polled\_utc | started\_utc | ticketed\_utc | polled\_ms | started\_ms | ticketed\_ms |
|---|---|---|---|---|---|---|---|---|---|---|
| TK7400211 | R104-100001 | 3 | 0 | PERF-APP-01 | 2026-07-21T14:00:00.112Z | 2026-07-21T14:00:00.114Z | 2026-07-21T14:00:00.970Z | 1784642400112 | 1784642400114 | 1784642400970 |
| TK7400212 | R104-100005 | 7 | 0 | PERF-APP-02 | 2026-07-21T14:00:00.397Z | 2026-07-21T14:00:00.399Z | 2026-07-21T14:00:01.356Z | 1784642400397 | 1784642400399 | 1784642401356 |
| TK7400213 | R104-100002 | 4 | 0 | PERF-APP-01 | 2026-07-21T14:00:00.117Z | 2026-07-21T14:00:00.119Z | 2026-07-21T14:00:01.860Z | 1784642400117 | 1784642400119 | 1784642401860 |
| TK7400214 | R104-100011 | 17 | 0 | PERF-APP-03 | 2026-07-21T14:00:00.788Z | 2026-07-21T14:00:00.790Z | 2026-07-21T14:00:01.941Z | 1784642400788 | 1784642400790 | 1784642401941 |
| TK7400215 | R104-100004 | 16 | 0 | PERF-APP-03 | 2026-07-21T14:00:00.204Z | 2026-07-21T14:00:00.206Z | 2026-07-21T14:00:01.943Z | 1784642400204 | 1784642400206 | 1784642401943 |
| TK7400216 | R104-100006 | 22 | 0 | PERF-APP-04 | 2026-07-21T14:00:00.694Z | 2026-07-21T14:00:00.696Z | 2026-07-21T14:00:01.981Z | 1784642400694 | 1784642400696 | 1784642401981 |
| TK7400217 | R104-100015 | 5 | 0 | PERF-APP-01 | 2026-07-21T14:00:01.096Z | 2026-07-21T14:00:01.098Z | 2026-07-21T14:00:02.430Z | 1784642401096 | 1784642401098 | 1784642402430 |
| TK7400218 | R104-100013 | 20 | 0 | PERF-APP-04 | 2026-07-21T14:00:01.006Z | 2026-07-21T14:00:01.008Z | 2026-07-21T14:00:02.463Z | 1784642401006 | 1784642401008 | 1784642402463 |
| TK7400219 | R104-100008 | 18 | 0 | PERF-APP-04 | 2026-07-21T14:00:00.743Z | 2026-07-21T14:00:00.745Z | 2026-07-21T14:00:02.634Z | 1784642400743 | 1784642400745 | 1784642402634 |
| TK7400220 | R104-100003 | 10 | 0 | PERF-APP-02 | 2026-07-21T14:00:00.191Z | 2026-07-21T14:00:00.193Z | 2026-07-21T14:00:02.644Z | 1784642400191 | 1784642400193 | 1784642402644 |
| TK7400221 | R104-100007 | 7 | 1 | PERF-APP-02 | 2026-07-21T14:00:01.356Z | 2026-07-21T14:00:01.358Z | 2026-07-21T14:00:02.738Z | 1784642401356 | 1784642401358 | 1784642402738 |
| TK7400222 | R104-100000 | 19 | 0 | PERF-APP-04 | 2026-07-21T14:00:00.072Z | 2026-07-21T14:00:00.074Z | 2026-07-21T14:00:02.840Z | 1784642400072 | 1784642400074 | 1784642402840 |
| TK7400223 | R104-100016 | 11 | 0 | PERF-APP-02 | 2026-07-21T14:00:01.137Z | 2026-07-21T14:00:01.139Z | 2026-07-21T14:00:02.971Z | 1784642401137 | 1784642401139 | 1784642402971 |
| TK7400224 | R104-100022 | 23 | 0 | PERF-APP-04 | 2026-07-21T14:00:01.679Z | 2026-07-21T14:00:01.681Z | 2026-07-21T14:00:03.047Z | 1784642401679 | 1784642401681 | 1784642403047 |
| TK7400225 | R104-100030 | 0 | 0 | PERF-APP-01 | 2026-07-21T14:00:02.389Z | 2026-07-21T14:00:02.391Z | 2026-07-21T14:00:03.305Z | 1784642402389 | 1784642402391 | 1784642403305 |

… (25,703 more rows in the original file)

**Table: r104\_lookups\_inj3** (32,771 rows)

| lookup\_no | injector | thread | start\_utc | elapsed\_ms | http\_status | start\_ms |
|---|---|---|---|---|---|---|
| 1 | INJ-3 | T20 | 2026-07-21T14:00:00.016Z | 162 | 200 | 1784642400016 |
| 2 | INJ-3 | T44 | 2026-07-21T14:00:00.117Z | 138 | 200 | 1784642400117 |
| 3 | INJ-3 | T37 | 2026-07-21T14:00:00.166Z | 67 | 200 | 1784642400166 |
| 4 | INJ-3 | T26 | 2026-07-21T14:00:00.208Z | 99 | 200 | 1784642400208 |
| 5 | INJ-3 | T43 | 2026-07-21T14:00:00.258Z | 247 | 200 | 1784642400258 |
| 6 | INJ-3 | T24 | 2026-07-21T14:00:00.330Z | 343 | 200 | 1784642400330 |
| 7 | INJ-3 | T45 | 2026-07-21T14:00:00.474Z | 69 | 200 | 1784642400474 |
| 8 | INJ-3 | T16 | 2026-07-21T14:00:00.490Z | 254 | 200 | 1784642400490 |
| 9 | INJ-3 | T11 | 2026-07-21T14:00:00.533Z | 371 | 200 | 1784642400533 |
| 10 | INJ-3 | T21 | 2026-07-21T14:00:00.587Z | 279 | 200 | 1784642400587 |
| 11 | INJ-3 | T32 | 2026-07-21T14:00:00.657Z | 1093 | 200 | 1784642400657 |
| 12 | INJ-3 | T33 | 2026-07-21T14:00:00.814Z | 180 | 200 | 1784642400814 |
| 13 | INJ-3 | T10 | 2026-07-21T14:00:01.017Z | 190 | 200 | 1784642401017 |
| 14 | INJ-3 | T02 | 2026-07-21T14:00:01.072Z | 300 | 200 | 1784642401072 |
| 15 | INJ-3 | T14 | 2026-07-21T14:00:01.109Z | 437 | 200 | 1784642401109 |

… (32,756 more rows in the original file)

**Table: perf\_metrics\_1min** (198 rows)

| run\_id | minute\_utc | step | reports\_ticketed\_per\_s | report\_queue\_depth | lookups\_completed\_per\_s | lookup\_errors | last\_gasp\_per\_s | last\_gasp\_lag\_p95\_s | app\_nodes\_up | app\_cpu\_pct | db\_cpu\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-101 | 2026-07-14T14:55:00Z | idle | 0 | 0 | 0 | 0 | 0 |   | 4 | 3.6 | 2.7 |
| R-101 | 2026-07-14T14:56:00Z | idle | 0 | 0 | 0 | 0 | 0 |   | 4 | 3.3 | 2.1 |
| R-101 | 2026-07-14T14:57:00Z | idle | 0 | 0 | 0 | 0 | 0 |   | 4 | 3.5 | 3.4 |
| R-101 | 2026-07-14T14:58:00Z | idle | 0 | 0 | 0 | 0 | 0 |   | 4 | 2.7 | 2.9 |
| R-101 | 2026-07-14T14:59:00Z | idle | 0 | 0 | 0 | 0 | 0 |   | 4 | 3.2 | 3.1 |
| R-101 | 2026-07-14T15:00:00Z | reports 6/s | 5.73 | 14 | 0 | 0 | 0 |   | 4 | 19.4 | 15.7 |
| R-101 | 2026-07-14T15:01:00Z | reports 6/s | 6.47 | 8 | 0 | 0 | 0 |   | 4 | 21.7 | 17.6 |
| R-101 | 2026-07-14T15:02:00Z | reports 6/s | 6.08 | 11 | 0 | 0 | 0 |   | 4 | 20.7 | 17.1 |
| R-101 | 2026-07-14T15:03:00Z | reports 6/s | 6.02 | 8 | 0 | 0 | 0 |   | 4 | 19.7 | 16.5 |
| R-101 | 2026-07-14T15:04:00Z | reports 6/s | 5.65 | 14 | 0 | 0 | 0 |   | 4 | 19 | 16.8 |
| R-101 | 2026-07-14T15:05:00Z | reports 6/s | 6.5 | 20 | 0 | 0 | 0 |   | 4 | 21 | 18.5 |
| R-101 | 2026-07-14T15:06:00Z | reports 6/s | 6.1 | 12 | 0 | 0 | 0 |   | 4 | 20 | 17.3 |
| R-101 | 2026-07-14T15:07:00Z | reports 6/s | 5.42 | 16 | 0 | 0 | 0 |   | 4 | 18.1 | 16.6 |
| R-101 | 2026-07-14T15:08:00Z | reports 6/s | 6.42 | 13 | 0 | 0 | 0 |   | 4 | 21 | 18 |
| R-101 | 2026-07-14T15:09:00Z | reports 6/s | 6.47 | 18 | 0 | 0 | 0 |   | 4 | 20.9 | 17.4 |

… (183 more rows in the original file)

**Table: test\_config** (38 rows)

| path | value |
|---|---|
| run\_id | R-104 |
| environment | oip-perf |
| window\_utc/start | 2026-07-21T14:00:00Z |
| window\_utc/end | 2026-07-21T14:40:00Z |
| logging/gateway | full |
| logging/worker | full |
| logging/lookups | per\_injector |
| logging/stop\_at | window\_end |
| target/app\_nodes | 4 |
| target/db\_primary\_vcpu | 24 |
| target/topics/customer-reports/partitions | 24 |
| target/topics/ami-last-gasp/partitions | 16 |
| target/consumers/report-ticketer/threads\_per\_partition | 1 |
| target/consumers/report-ticketer/max\_poll\_records | 5 |
| target/consumers/report-ticketer/offset\_commit | on\_poll |

… (23 more rows in the original file)

**Table: prod\_config** (65 rows)

| path | value |
|---|---|
| export/system | oip-prod |
| export/exported\_at | 2026-09-09T08:14:22-04:00 |
| export/exported\_by | tprice |
| export/change\_ref | CHG-118204 |
| gateway/replicas | 4 |
| gateway/routes/POST /v2/reports/rate\_limit\_per\_s | 12 |
| gateway/routes/POST /v2/reports/burst | 60 |
| gateway/routes/POST /v2/reports/on\_limit | 429 |
| gateway/routes/POST /v2/reports/mode | async\_202 |
| gateway/routes/GET /v2/status/rate\_limit\_per\_s | 400 |
| gateway/routes/GET /v2/status/burst | 800 |
| gateway/routes/GET /v2/status/on\_limit | 429 |
| gateway/routes/GET /v2/status/mode | sync |
| gateway/client\_resend\_on\_429 | 2 |
| app\_tier/nodes | 10 |

… (50 more rows in the original file)

**Table: prod\_topic\_partitions** (24 rows)

| partition | consumer\_node | keys\_seen\_30d | messages\_30d | current\_lag |
|---|---|---|---|---|
| 0 | oip-prod-01 | DET MTC SCS | 604 | 0 |
| 1 | oip-prod-02 | WAR | 214 | 0 |
| 2 | oip-prod-03 |   | 0 | 0 |
| 3 | oip-prod-04 |   | 0 | 0 |
| 4 | oip-prod-05 |   | 0 | 0 |
| 5 | oip-prod-06 | DTC | 311 | 0 |
| 6 | oip-prod-07 |   | 0 | 0 |
| 7 | oip-prod-08 | DRB TRY | 966 | 0 |
| 8 | oip-prod-09 | MON | 222 | 0 |
| 9 | oip-prod-10 | PHR | 88 | 0 |
| 10 | oip-prod-01 |   | 0 | 0 |
| 11 | oip-prod-02 | CAN PTC SFD | 1075 | 0 |
| 12 | oip-prod-03 |   | 0 | 0 |
| 13 | oip-prod-04 | FRM YPS | 807 | 0 |
| 14 | oip-prod-05 | WST | 564 | 0 |

… (9 more rows in the original file)

**Table: storm\_reports\_5min** (4,992 rows)

| interval\_start\_local | district\_code | received | accepted | rejected\_429 | resends |
|---|---|---|---|---|---|
| 2025-07-23 13:00 | DRB | 4 | 4 | 0 | 0 |
| 2025-07-23 13:00 | DNR | 8 | 8 | 0 | 0 |
| 2025-07-23 13:00 | RDF | 4 | 4 | 0 | 0 |
| 2025-07-23 13:00 | LIV | 5 | 5 | 0 | 0 |
| 2025-07-23 13:00 | WST | 5 | 5 | 0 | 0 |
| 2025-07-23 13:00 | CAN | 1 | 1 | 0 | 0 |
| 2025-07-23 13:00 | TAY | 2 | 2 | 0 | 0 |
| 2025-07-23 13:00 | YPS | 3 | 3 | 0 | 0 |
| 2025-07-23 13:00 | ANN | 2 | 2 | 0 | 0 |
| 2025-07-23 13:00 | NOV | 0 | 0 | 0 | 0 |
| 2025-07-23 13:00 | FRM | 4 | 4 | 0 | 0 |
| 2025-07-23 13:00 | SFD | 2 | 2 | 0 | 0 |
| 2025-07-23 13:00 | DTW | 0 | 0 | 0 | 0 |
| 2025-07-23 13:00 | DET | 1 | 1 | 0 | 0 |
| 2025-07-23 13:00 | DTC | 0 | 0 | 0 | 0 |

… (4,977 more rows in the original file)

**Table: storm\_lookups\_lastgasp\_5min** (192 rows)

| interval\_start\_local | status\_lookups | last\_gasp\_messages |
|---|---|---|
| 2025-07-23 13:00 | 1273 | 2591 |
| 2025-07-23 13:05 | 1295 | 2680 |
| 2025-07-23 13:10 | 1328 | 2591 |
| 2025-07-23 13:15 | 1302 | 2645 |
| 2025-07-23 13:20 | 1568 | 2586 |
| 2025-07-23 13:25 | 1671 | 2532 |
| 2025-07-23 13:30 | 1630 | 2651 |
| 2025-07-23 13:35 | 1767 | 2655 |
| 2025-07-23 13:40 | 1820 | 2642 |
| 2025-07-23 13:45 | 2056 | 2660 |
| 2025-07-23 13:50 | 2223 | 2653 |
| 2025-07-23 13:55 | 2358 | 2643 |
| 2025-07-23 14:00 | 2500 | 2674 |
| 2025-07-23 14:05 | 2722 | 2741 |
| 2025-07-23 14:10 | 2800 | 2676 |

… (177 more rows in the original file)

**Table: storm\_feeders\_1655\_1755** (657 rows)

| feeder\_id | district\_code | reports\_excl\_resends |
|---|---|---|
| DRB-1041 | DRB | 76 |
| DRB-1057 | DRB | 98 |
| DRB-1088 | DRB | 111 |
| DRB-1116 | DRB | 183 |
| DRB-1128 | DRB | 61 |
| DRB-1140 | DRB | 68 |
| DRB-1159 | DRB | 34 |
| DRB-1160 | DRB | 69 |
| DRB-1181 | DRB | 87 |
| DRB-1185 | DRB | 40 |
| DRB-1201 | DRB | 71 |
| DRB-1204 | DRB | 66 |
| DRB-1233 | DRB | 523 |
| DRB-1257 | DRB | 63 |
| DRB-1305 | DRB | 137 |

… (642 more rows in the original file)

**Table: storm\_districts** (26 rows)

| district\_code | service\_district | feeders |
|---|---|---|
| DRB | Dearborn | 51 |
| DNR | Downriver | 56 |
| RDF | Redford | 41 |
| LIV | Livonia | 39 |
| WST | Westland | 36 |
| CAN | Canton | 30 |
| TAY | Taylor | 34 |
| YPS | Ypsilanti | 25 |
| ANN | Ann Arbor | 26 |
| NOV | Novi | 22 |
| FRM | Farmington Hills | 27 |
| SFD | Southfield | 25 |
| DTW | Detroit West | 33 |
| DET | Detroit East | 22 |
| DTC | Detroit Central | 21 |

… (11 more rows in the original file)

**Table: storm\_notes** (10 rows)

| item | note |
|---|---|
| Event | RV-2025-0723, storm of record. 431,200 customers out at the worst point. |
| Source | Storm Desk gateway archive (retired February 2026), pulled 27 Aug 2026 by K. Murphy, ticket DATA-2291. |
| Times | Local (Eastern daylight). interval\_start\_local is the start of a 5-minute interval. 23 Jul 2025 13:00 to 24 Jul 05:00. |
| received | Every customer report request that reached the gateway: app, web and phone. |
| accepted | Requests taken in (HTTP 202). |
| rejected\_429 | Requests turned away by the rate limit (HTTP 429). Storm Desk was limited to 9 reports a second, all districts together. |
| resends | Requests in "received" that carried the resend header. App, web and phone all resend a report by themselves after a 429, up to twice, a few seconds apart. They do not resend for any other reason. |
| status\_lookups | Outage-status requests from app, web and phone. None were rate limited. |
| last\_gasp\_messages | Power-loss messages from smart meters, as delivered by the head-end. |
| Feeders\_1655\_1755 | Reports by feeder for 16:55 to 17:55 on 23 July only. Feeder-level counts were not kept for the rest of the event. |

**Table: requirements** (9 rows)

| req\_no | requirement |
|---|---|
| CAP-01 | Accept every customer report in the busiest 15 minutes for customer reports. None may be turned away by rate limiting. |
| CAP-02 | Of the customer reports received in their busiest 60 minutes, 95 percent have a ticket within 60 seconds of receipt at the gateway. |
| CAP-03 | In the busiest 15 minutes for status lookups, 95 percent are answered within 2.0 seconds. |
| CAP-04 | In the busiest 15 minutes for last gasp, 95 percent of messages are correlated within 300 seconds. |
| CAP-05 | Every accepted customer report reaches a ticket. This holds when an application node fails. |
| CAP-06 | Reports for the same feeder are ticketed in the order the gateway received them. |
| CAP-07 | CPU on the application tier, and on the database primary, averages no more than 70 percent over any 15 minutes, with one application node out of service. |
| CAP-08 | From 30 minutes after the end of the busiest 60 minutes for customer reports, no report waits more than 60 seconds for a ticket. |
| CAP-09 | No more than 0.5 percent of status lookups fail with a server error. |

**Table: growth\_factors** (3 rows)

| stream | factor | basis |
|---|---|---|
| customer\_reports | 1.2 | Electrification, and more reports per outage through the app |
| status\_lookups | 1.5 | App adoption forecast, Customer Digital, April 2026 |
| last\_gasp | 1.05 | Meter count forecast |

**Table: test\_environment** (3 rows)

| item | value | source |
|---|---|---|
| app\_nodes | 4 | r104\_loadtest.yaml |
| app\_vcpu\_per\_node | 8 | r104\_loadtest.yaml |
| db\_vcpu | 24 | r104\_loadtest.yaml |

**Table: july\_summary\_findings** (9 rows)

| req\_no | result | finding |
|---|---|---|
| CAP-01 | 25,812 sent. 25,767 accepted. The other 45 were malformed on purpose. None rate limited. | Met |
| CAP-02 | 95th percentile from receipt to ticket 12.4 seconds in R-104, node loss included. | Met |
| CAP-03 | 95th percentile 0.63 seconds in R-104 (injector 3). | Met |
| CAP-04 | Worst minute at 900 a second in R-103: 21.9 seconds at the 95th percentile. R-104: 18.5 seconds. | Met |
| CAP-05 | 25,718 tickets from 25,767 accepted. The remaining 49 were in the queue when logging stopped. | Met |
| CAP-06 | Each partition is read by one thread, in order. | Met |
| CAP-07 | Database averaged 58 percent in R-104. Production has a third more CPU, so about 44 percent there. Application tier averaged 67 percent with three nodes up. Production has nine after losing one. | Met |
| CAP-08 | After the node loss the queue was back to its usual depth in under ten minutes. | Met |
| CAP-09 | 0.20 percent server errors in R-104, all injectors. | Met |

**Table: options** (8 rows)

| option | description | price\_usd | weeks | team |
|---|---|---|---|---|
| A | Four more application nodes, 10 to 14 | 164000 | 6 | Platform |
| B | Customer-reports topic from 24 to 48 partitions, with consumer threads to match | 18000 | 3 | Intake |
| C | Message key on customer reports from district to feeder | 64000 | 8 | Intake |
| D | Read replica for the database, 16 vCPU, physical streaming; status lookups read from it | 112000 | 10 | DBA |
| E | Database primary from 32 to 48 vCPU | 395000 | 24 | DBA |
| F | Status view refresh switched to REFRESH ... CONCURRENTLY; adds about 1.2 vCPU on the primary | 22000 | 4 | DBA |
| G | Drop repeat last gasps at the meter head-end; cuts last-gasp volume 35 percent | 88000 | 16 | Vendor |
| H | Gateway limit on customer reports from 12 to 18 a second (same-day change) | 0 | 0 | Not stated |

**Table: parameters** (19 rows)

| name | value | source |
|---|---|---|
| budget\_usd | 250000 | K. Contreras, 14 Sep 2026 |
| live\_by | 2027-03-01 | K. Contreras, 14 Sep 2026; OIP-REQ-014 section 6 |
| work\_start | 2026-09-28 | T. Hill, 10 Sep 2026 |
| freeze\_first\_day | 2026-11-23 | T. Hill, 10 Sep 2026 |
| freeze\_last\_day | 2027-01-03 | T. Hill, 10 Sep 2026 |
| option\_b\_partitions | 48 | T. Hill, option B |
| option\_d\_replica\_vcpu | 16 | T. Hill, option D |
| option\_e\_db\_vcpu | 48 | T. Hill, option E |
| option\_f\_extra\_vcpu | 1.2 | T. Hill, option F (D. Andrews measurement) |
| option\_g\_last\_gasp\_cut | 0.35 | T. Hill, option G |
| option\_h\_rate\_per\_s | 18 | T. Hill, option H |
| gateway\_limit\_scope | all four gateway replicas together | Assumed. The export does not say; Terry describes it as one limit |
| resend\_delay\_s | 5 | Assumed. Storm notes say "a few seconds" |
| cpu\_limit\_pct | 70 | CAP-07 |
| ticket\_limit\_s | 60 | CAP-02, CAP-08 |

… (4 more rows in the original file)

## oip\_memo\_numbers.py

[Open the file](output/oip_memo_numbers.py) · Python code, 25 KB

```
#!/usr/bin/env python3
"""Recalculates every number in the OIP storm readiness memo from oip_capacity.db.

Run:   python3 oip_memo_numbers.py [path to oip_capacity.db]
Needs: Python 3.8 or later. No extra packages. Takes about a minute.

It opens the database read-only. Each line shows what was calculated, then the figure
printed in the memo. A line that does not agree is marked DIFFERS, and the script ends with a count.
To test another assumption, change it in the database (tables parameters, growth_factors,
prod_config, options) and run this again.

The parts are in the same order as the memo:
  1 design storm   2 the nine requirements today   3 how big a storm   4 what to buy   5 assumptions
"""
import datetime as dt
import heapq
import itertools
import os
import pathlib
import random
import sqlite3
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "oip_capacity.db")
if not os.path.exists(DB):
    sys.exit("Database not found: " + DB)
con = sqlite3.connect(pathlib.Path(DB).resolve().as_uri() + "?mode=ro", uri=True)


def rows(sql, *a):
    return con.execute(sql, a).fetchall()


def one(sql, *a):
    return con.execute(sql, a).fetchone()[0]


def param(name):
    return one("SELECT value FROM parameters WHERE name=?", name)


def prod(path):
    return one("SELECT value FROM prod_config WHERE path=?", path)


def test(path):
    return one("SELECT value FROM test_config WHERE path=?", path)


checked = differs = 0


def head(t):
    print("\n" + t + "\n" + "-" * len(t))


def show(what, value, memo=None):
    """Print a figure. If the memo prints it, compare with the memo's text."""
    global checked, differs
    if memo is None:
        print("  %-86s %s" % (what, value))
        return
    checked += 1
    ok = str(value) == memo
    differs += not ok
    print("  %-86s %-28s memo: %-28s %s" % (what, value, memo, "ok" if ok else "DIFFERS"))


def pctile(values, p):
    """Percentile, linear between neighbours."""
    v = sorted(values)
    k = (len(v) - 1) * p / 100.0
    i = int(k)
    return v[i] + (v[min(i + 1, len(v) - 1)] - v[i]) * (k - i)


# =============================================================== settings
LIMIT = float(param("cpu_limit_pct"))
TICKET_S = float(param("ticket_limit_s"))
LOOKUP_S = float(param("lookup_limit_s"))
ONTIME = float(param("percent_on_time"))
GATE_NOW = float(prod("gateway/routes/POST /v2/reports/rate_limit_per_s"))
BURST = float(prod("gateway/routes/POST /v2/reports/burst"))
RESENDS = int(prod("gateway/client_resend_on_429"))
GATE_H = float(param("option_h_rate_per_s"))
PARTS_NOW = int(prod("messaging/topics/customer-reports/partitions"))
PARTS_B = int(param("option_b_partitions"))
NODES = int(prod("app_tier/nodes"))
APP_V = float(prod("app_tier/vcpu_per_node"))
DB_V = float(prod("database/primary/vcpu"))
CREW = float(prod("database/schemas/crew_dispatch/cpu_vcpu_avg_storm"))
F_EXTRA = float(param("option_f_extra_vcpu"))
G_CUT = float(param("option_g_last_gasp_cut"))
GROW = dict(rows("SELECT stream, factor FROM growth_factors"))
T_DB = one("SELECT value FROM test_environment WHERE item='db_vcpu'")
T_APPV = one("SELECT value FROM test_environment WHERE item='app_vcpu_per_node'")

# =============================================================== 1 design storm
storm = rows("SELECT interval_start_local, reports_per_s, lookups_per_s, last_gasp_per_s "
             "FROM v_design_storm_5min ORDER BY 1")
T = [r[0] for r in storm]
REP, LOOK, GASP = ([r[i] for r in storm] for i in (1, 2, 3))


def busiest(series, n):
    """Highest average over n consecutive 5-minute intervals, and the index where it starts."""
    best = max(range(len(series) - n + 1), key=lambda i: sum(series[i:i + n]))
    return sum(series[best:best + n]) / n, best


def clock(i):
    h = 13 * 60 + 5 * i
    return "%02d:%02d" % (h // 60 % 24, h % 60)


rep5, _ = busiest(REP, 1)
rep15, i15 = busiest(REP, 3)
rep60, i60 = busiest(REP, 12)
look15, iL = busiest(LOOK, 3)
gasp15, iG = busiest(GASP, 3)

head("1. The design storm (storm of record, resends taken out, times growth)")
show("Customer reports, busiest 15 min, per second (from %s)" % clock(i15), "%.1f" % rep15, "14.6")
show("Customer reports, busiest 60 min, per second (%s to %s)" % (clock(i60), clock(i60 + 12)), "%.1f" % rep60)
show("Customer reports, busiest 5 min, per second", "%.2f" % rep5)
show("Status lookups, busiest 15 min, per second (from %s)" % clock(iL), "%.0f" % look15, "151")
show("Last gasp, busiest 15 min, per second (from %s)" % clock(iG), "%.0f" % gasp15, "913")
acc5 = one("SELECT MAX(accepted)/300.0 FROM v_storm_5min")
show("July test rate for reports = most Storm Desk let in x growth", "%.1f" % (acc5 * GROW["customer_reports"]), "10.8")
show("Design storm busiest 15 min, full size reports, count", "%d" % round(rep15 * 900))

# =============================================================== lanes (partitions)
def murmur2(b):
    """The hash the production partitioner uses (prod_config: 'murmur2 (default)')."""
    m, mask, n = 0x5BD1E995, 0xFFFFFFFF, len(b)
    h = (0x9747B28C ^ n) & mask
    for i in range(0, n - n % 4, 4):
        k = int.from_bytes(b[i:i + 4], "little") * m & mask
        k = (k ^ k >> 24) * m & mask
        h = (h * m & mask) ^ k
    tail = b[n - n % 4:]
    if tail:
        h = (h ^ int.from_bytes(tail, "little")) * m & mask
    h = (h ^ h >> 13) * m & mask
    return h ^ h >> 15


def partition(key, n):
    return (murmur2(key.encode()) & 0x7FFFFFFF) % n


wrong = sum(partition(k, PARTS_NOW) != p for p, ks in
            rows("SELECT partition, keys_seen_30d FROM prod_topic_partitions WHERE keys_seen_30d IS NOT NULL")
            for k in ks.split())
feeders = rows("SELECT feeder_id, district_code, reports_excl_resends FROM storm_feeders_1655_1755")
hour_total = sum(f[2] for f in feeders)
DNAME = dict(rows("SELECT district_code, service_district FROM storm_districts"))


def hottest(key, n):
    """Share of the busiest hour's reports that falls on the busiest lane."""
    load = {}
    for f, d, c in feeders:
        p = partition(d if key == "district" else f, n)
        load[p] = load.get(p, 0) + c
    p = max(load, key=load.get)
    return load[p] / hour_total, p


handling = [r[0] for r in rows("SELECT handling_s FROM v_r104_reports WHERE ticket_id IS NOT NULL")]
svc = sum(handling) / len(handling)
lane_rate = 1 / svc


def lane_size(key, n):
    """Storm size, percent, at which the busiest lane is full over the busiest 60 minutes."""
    return 100 * lane_rate / (hottest(key, n)[0] * rep60)


# =============================================================== storm replay
district = {(t, d): n for t, d, n in
            rows("SELECT interval_start_local, district_code, received-resends FROM storm_reports_5min")}
dist_hour = {}
for f, d, c in feeders:
    dist_hour[d] = dist_hour.get(d, 0) + c
HOUR_A, HOUR_B = i60 * 300, (i60 + 12) * 300
DELAY = float(param("resend_delay_s"))


def replay(size, key, n, gate, seed):
    """Plays the design storm at 'size' through the gateway limit and the lanes.
    Reports arrive at random within each 5 minutes. Handling times are drawn from R-104.
    Each lane does one report at a time, in order.
    Returns (% of busiest-hour reports ticketed in time, longest wait from 30 min after, list of
    (received s, lane, ticketed s), reports refused at first try in busiest 15 min)."""
    rng = random.Random(seed)
    share = {}
    for f, d, c in feeders:
        p = partition(d if key == "district" else f, n)
        s = share.setdefault(d, {})
        s[p] = s.get(p, 0) + c / dist_hour[d]
    arrive = []
    for i, t in enumerate(T):
        rate = {}
        for d, s in share.items():
            for p, v in s.items():
                rate[p] = rate.get(p, 0) + district[t, d] * GROW["customer_reports"] * size * v / 300
        for p, lam in rate.items():
            if lam > 0:
                u = i * 300 + rng.expovariate(lam)
                while u < (i + 1) * 300:
                    arrive.append((u, p, 0))
                    u += rng.expovariate(lam)
    heapq.heapify(arrive)
    tokens, last, free, out, refused = BURST, 0.0, {}, [], 0
    a15, b15 = i15 * 300, (i15 + 3) * 300
    while arrive:
        t, p, k = heapq.heappop(arrive)
        tokens, last = min(BURST, tokens + (t - last) * gate), t
        if tokens >= 1:
            tokens -= 1
            end = max(t, free.get(p, 0)) + handling[int(rng.random() * len(handling))]
            free[p] = end
            out.append((t, p, end))
        else:
            refused += k == 0 and a15 <= t < b15
            if k < RESENDS:
                heapq.heappush(arrive, (t + DELAY, p, k + 1))
    hour = [e - t <= TICKET_S for t, p, e in out if HOUR_A <= t < HOUR_B]
    after = max((e - t for t, p, e in out if t >= HOUR_B + 1800), default=0)
    return 100 * sum(hour) / len(hour), after, out, refused


SEEDS = range(11)

# =============================================================== processor model
runs = rows("SELECT run_id, reports_ticketed_per_s, lookups_completed_per_s, last_gasp_per_s, "
            "db_cpu_pct/100.0*?, app_cpu_pct/100.0*app_nodes_up*? FROM perf_metrics_1min", T_DB, T_APPV)


def fit(col):
    """Least squares: processors used = idle + a*reports + b*lookups + c*last gasp (per second).
    Fitted on the three single-stream runs only, so R-104 can be used to check it."""
    data = [((1.0, r[1], r[2], r[3]), r[col]) for r in runs if r[0] != "R-104"]
    m = [[sum(x[i] * x[j] for x, _ in data) for j in range(4)] + [sum(x[i] * y for x, y in data)] for i in range(4)]
    for i in range(4):
        piv = max(range(i, 4), key=lambda r: abs(m[r][i]))
        m[i], m[piv] = m[piv], m[i]
        m[i] = [v / m[i][i] for v in m[i]]
        for r in range(4):
            if r != i:
                m[r] = [a - m[r][i] * b for a, b in zip(m[r], m[i])]
    return [m[i][4] for i in range(4)]


DBC, APC = fit(4), fit(5)


def cpu_db(size=1.0, opts=(), reports=None):
    """Worst 15 minutes on the database primary: (percent of its processors, start index)."""
    v = float(param("option_e_db_vcpu")) if "E" in opts else DB_V
    fixed = DBC[0] + CREW + (F_EXTRA if "F" in opts else 0)
    r = reports or [q * size for q in REP]
    s = [fixed + DBC[1] * r[i] + (0 if "D" in opts else DBC[2] * LOOK[i] * size)
         + DBC[3] * GASP[i] * size * ((1 - G_CUT) if "G" in opts else 1) for i in range(len(T))]
    worst, at = busiest(s, 3)
    return 100 * worst / v, at


def cpu_app(size=1.0, nodes=NODES - 1):
    """Worst 15 minutes on the application nodes. Idle load is per node."""
    idle = APC[0] / one("SELECT value FROM test_environment WHERE item='app_nodes'") * nodes
    s = [idle + size * (APC[1] * REP[i] + APC[2] * LOOK[i] + APC[3] * GASP[i]) for i in range(len(T))]
    return 100 * busiest(s, 3)[0] / (nodes * APP_V)


def size_at_limit(f):
    """Storm size, percent, at which f(size) reaches the CPU limit. CPU rises in a straight line."""
    a, b = f(0.5), f(1.0)
    return 100 * (0.5 + 0.5 * (LIMIT - a) / (b - a))


# =============================================================== 2 the nine, today
head("2. The nine requirements, production as it is today, full design storm")
short = 100 * (1 - (GATE_NOW * 900 + BURST) / (rep15 * 900))
show("CAP-01  gateway limit on customer reports, per second", "%.0f" % GATE_NOW, "12")
show("CAP-01  share of busiest-15-min reports that cannot get in, at least", "%.0f%%" % short, "17%")

hot, hp = hottest("district", PARTS_NOW)
hot_keys = sorted({DNAME[d] for f, d, c in feeders if partition(d, PARTS_NOW) == hp})
show("CAP-02  production keys this hash puts on the wrong partition (0 = hash is right)", wrong)
show("CAP-02  busiest lane carries", " and ".join(hot_keys), "Detroit West and Downriver")
show("CAP-02  reports arriving on that lane, busiest hour, per second", "%.1f" % (hot * rep60), "2.6")
show("CAP-02  average time to handle one report in R-104, seconds", "%.1f" % svc, "1.7")
show("CAP-02  reports one lane can handle, per second", "%.1f" % lane_rate, "0.6")
used = one("SELECT COUNT(*) FROM prod_topic_partitions WHERE messages_30d>0")
show("CAP-02  lanes in production / lanes that get any reports", "%d / %d" % (PARTS_NOW, used), "24 / 15")
show("CAP-02  lanes that get none", PARTS_NOW - used, "9")
today = [replay(1.0, "district", PARTS_NOW, GATE_NOW, s) for s in SEEDS]
show("CAP-02  storm replay: accepted reports ticketed within 60 s, busiest hour", "%.0f%%" % statistics.median(r[0] for r in today), "13%")

# lookups: injector threads waited for the answer before sending again, so a freeze hid the
# lookups that should have been sent during it. Put one back for each 3 s of waiting.
pace = float(test("scenarios/status_lookups/pacing_s")) * 1000
raw = [(r[0], r[1]) for r in rows("SELECT elapsed_ms, http_status FROM r104_lookups_inj3")]
full = []
for e, _ in raw:
    while e > 0:
        full.append(e)
        e -= pace
p95raw = pctile([e for e, _ in raw], 95) / 1000
within = 100 * sum(e <= LOOKUP_S * 1000 for e in full) / len(full)
freezes = rows("SELECT MIN(start_ms), MAX(start_ms+elapsed_ms) FROM r104_lookups_inj3 WHERE elapsed_ms>10000 "
               "GROUP BY start_ms/300000")
length = statistics.mean((b - a) / 1000 for a, b in freezes)
show("CAP-03  p95 as logged, seconds (July summary's figure)", "%.2f" % p95raw)
show("CAP-03  answered within 2.0 s once the hidden lookups are put back", "%.0f%%" % within, "90%")
show("CAP-03  p95 once the hidden lookups are put back, seconds", "%.0f" % (pctile(full, 95) / 1000))
show("CAP-03  freezes in the 40-minute run / minutes between them", "%d / %d" % (len(freezes), int(prod("database/scheduled_jobs/refresh_outage_status/every_s")) // 60), "8 / 5")
show("CAP-03  average length of a freeze, seconds", "%.0f" % length, "32")
show("CAP-03  95 percent answered within, outside the freezes, seconds", "%.1f" % (pctile([e for e, _ in raw if e <= 10000], 95) / 1000), "0.6")

g12 = rows("SELECT MAX(last_gasp_lag_p95_s), AVG(last_gasp_per_s) FROM perf_metrics_1min WHERE run_id='R-103' AND step='last gasp 1200/s'")[0]
g4 = rows("SELECT MAX(last_gasp_lag_p95_s), AVG(last_gasp_per_s) FROM perf_metrics_1min WHERE run_id='R-104'")[0]
show("CAP-04  last gasp alone, R-103 top step, per second", "%d" % round(g12[1], -2), "1200")
show("CAP-04  p95 in the worst minute of that step, seconds", "%.0f" % g12[0], "43")
show("CAP-04  last gasp rate in R-104, all three together, per second", "%.0f" % round(g4[1], -1), "450")

lost = one("SELECT COUNT(*) FROM v_r104_reports v WHERE ticket_id IS NULL AND \"offset\" < "
           "(SELECT MAX(\"offset\") FROM r104_worker w WHERE w.partition=v.partition)")
nolog = one("SELECT COUNT(*) FROM v_r104_reports WHERE ticket_id IS NULL")
show("CAP-05  accepted reports in R-104 without a ticket", nolog, "49")
show("CAP-05  of those, overtaken by later reports in the same lane: lost for good", lost, "12")
show("CAP-05  still in the queue when logging stopped", nolog - lost, "37")
show("CAP-05  same, from the per-minute file (last minute's queue)", one("SELECT report_queue_depth FROM perf_metrics_1min WHERE run_id='R-104' ORDER BY minute_utc DESC LIMIT 1"))

inv = one("SELECT COUNT(*) FROM (SELECT ticketed_ms, LAG(ticketed_ms) OVER (PARTITION BY partition ORDER BY \"offset\") p FROM r104_worker) WHERE ticketed_ms<p")
tick = one("SELECT COUNT(*) FROM r104_worker")
late_f = one("SELECT COUNT(*) FROM (SELECT ticketed_ms, MAX(ticketed_ms) OVER (PARTITION BY feeder_id ORDER BY received_ms, report_id "
             "ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) p FROM v_r104_reports WHERE ticket_id IS NOT NULL) WHERE ticketed_ms<p")
show("CAP-06  tickets out of order within a lane, R-104", inv, "0")
show("CAP-06  tickets in R-104", "{:,}".format(tick), "25,718")
show("CAP-06  out of order within a feeder, R-104 (random key, not production's)", late_f, "783")
show("CAP-06  key in production / key in R-104", prod("messaging/topics/customer-reports/message_key") + " / " + test("scenarios/customer_reports/message_key"))

pred = DBC[0] + sum(k * one("SELECT AVG(%s) FROM perf_metrics_1min WHERE run_id='R-104'" % c) for k, c in
                    zip(DBC[1:], ("reports_ticketed_per_s", "lookups_completed_per_s", "last_gasp_per_s")))
real = one("SELECT AVG(db_cpu_pct)/100.0 FROM perf_metrics_1min WHERE run_id='R-104'") * T_DB
show("CAP-07  database processors per report/s, lookup/s, last gasp/s", "%.3f, %.4f, %.5f" % tuple(DBC[1:]))
show("CAP-07  check: R-104 database use predicted / measured, processors", "%.1f / %.1f" % (pred, real), "13.9 / 14.0")
show("CAP-07  the estimate is off by less than 1 percent", "yes" if abs(pred / real - 1) < 0.01 else "no", "yes")
d0, at = cpu_db()
show("CAP-07  database primary, worst 15 min (from %s), reports ticketed as they arrive" % clock(at), "%.0f%%" % d0, "76%")
show("CAP-07  of which crew dispatch, processors (not in the July runs)", "%.1f" % CREW, "4.8")
show("CAP-07  without crew dispatch", "%.0f%%" % (d0 - 100 * CREW / DB_V))
done = [0] * len(T)
for t, p, e in today[0][2]:
    if e < len(T) * 300:
        done[int(e // 300)] += 1 / 300
choked, at2 = cpu_db(reports=done)
show("CAP-07  same, with tickets held back by today's queue (from %s)" % clock(at2), "%.0f%%" % choked, "66%")
show("CAP-07  application tier, worst 15 min, one node out", "%.0f%%" % cpu_app(), "33%")

waits = [max(e - t for t, p, e in r[2] if HOUR_B + 1800 <= t < HOUR_B + 2100) / 3600 for r in today]
show("CAP-08  replay: longest wait for a report received 30 min after the peak, hours", "%.0f" % statistics.median(waits), "6")
show("CAP-08  replay: longest wait at any time after that, hours", "%.0f" % (statistics.median(r[1] for r in today) / 3600))

err = rows("SELECT SUM(lookup_errors), SUM(lookups_completed_per_s*60) FROM perf_metrics_1min WHERE run_id='R-104'")[0]
show("CAP-09  server errors, R-104, all injectors", "%.1f%%" % (100 * err[0] / err[1]), "0.2%")
show("CAP-09  lookup rate it was tested at, per second", test("scenarios/status_lookups/target_rate_per_s"), "75")
show("CAP-09  most lookups the test could have waiting at once", int(test("scenarios/status_lookups/injectors")) * int(test("scenarios/status_lookups/threads_per_injector")), "225")
show("CAP-09  lookups that would be waiting at the end of a freeze, design storm", "{:,.0f}".format(round(look15 * length, -2)), "4,800")
show("CAP-09  database connection limit", prod("database/settings/max_connections"), "600")

# =============================================================== 3 how big a storm
REC = ("B", "C", "D", "F", "H")
head("3. How big a storm, percent of the design storm")
lanes_now, lanes_rec = lane_size("district", PARTS_NOW), lane_size("feeder", PARTS_B)
gate_now, gate_rec = 100 * GATE_NOW / rep5, 100 * GATE_H / rep5
db_now, db_rec = size_at_limit(lambda s: cpu_db(s)[0]), size_at_limit(lambda s: cpu_db(s, REC)[0])
app_sz = size_at_limit(cpu_app)
show("Ticketing lanes, today", "%.0f%%" % lanes_now, "23%")
show("Ticketing lanes, after B and C", "%.0f%%" % lanes_rec, "116%")
show("Gateway limit, today (against the busiest 5 minutes)", "%.0f%%" % gate_now, "80%")
show("Gateway limit, after H", "%.0f%%" % gate_rec, "120%")
show("Database primary at 70 percent, today", "%.0f%%" % db_now, "90%")
show("Database primary at 70 percent, after D and F", "%.0f%%" % db_rec, "109%")
show("Application tier at 70 percent, one node out, today and after", "over 200%" if app_sz > 200 else "%.0f%%" % app_sz, "over 200%")
show("SIZE WE CAN CARRY TODAY", "%.0f%%" % min(lanes_now, gate_now, db_now, app_sz), "23%")
show("SIZE WE CAN CARRY AFTER (smallest of the four)", "%.0f%%" % min(lanes_rec, gate_rec, db_rec, app_sz), "109%")
spare = (LIMIT - cpu_db(1, REC)[0]) / 100 * DB_V
show("Database room left at 100 percent after the changes, processors", "%.1f" % spare, "1.4")
per = db_rec - 100 * (db_rec / 100 - 1 / ((cpu_db(1, REC)[0] - cpu_db(0.5, REC)[0]) * 2 / 100 * DB_V))
show("One processor more of other work takes off this many points", "%.0f" % per, "7")
print("  Replay as a cross-check, %d random replays each, median percent on time in the busiest hour:" % len(SEEDS))
for pc in (20, 21, 22, 23, 24, 25):
    r = [replay(pc / 100, "district", PARTS_NOW, GATE_NOW, s)[0] for s in SEEDS]
    show("  today, storm at %d%%: median on time, and replays that pass" % pc, "%.1f%%, %d of %d" % (statistics.median(r), sum(v >= ONTIME for v in r), len(r)))
for pc in (100, int(db_rec)):
    r = [replay(pc / 100, "feeder", PARTS_B, GATE_H, s) for s in SEEDS]
    show("  after, storm at %d%%: worst on time / longest late wait s / refused" % pc, "%.1f%% / %.0f / %d" % (min(v[0] for v in r), max(v[1] for v in r), max(v[3] for v in r)))
    if pc == 100:
        show("CAP-02 after: on time in the worst replay, over", "%d%%" % min(99, int(min(v[0] for v in r))), "99%")
        show("CAP-08 after: longest wait from 30 min after the peak, under 30 s", "yes" if max(v[1] for v in r) < 30 else "no", "yes")

# =============================================================== 4 what to buy
head("4. What to buy")
opt = {o: (p, w, t) for o, p, w, t in rows("SELECT option, price_usd, weeks, team FROM options")}
budget = int(param("budget_usd"))
d8 = dt.date.fromisoformat
start, by, fz1, fz2 = (d8(param(k)) for k in ("work_start", "live_by", "freeze_first_day", "freeze_last_day"))


def live(order):
    """Go-live dates for one team's items done back to back. Work ends on a Friday; anything that
    ends in the freeze goes live on the first day after it."""
    day, out = start, {}
    for o in order:
        day += dt.timedelta(weeks=opt[o][1])
        ready = day - dt.timedelta(days=3)
        out[o] = fz2 + dt.timedelta(days=1) if fz1 <= ready <= fz2 else ready
    return out


sched = {}
for team in (("F", "D"), ("C", "B")):
    sched.update(live(team))
fmt = lambda x: "%s %d" % (x.strftime("%b"), x.day)
for o, price, date in (("B", "$18,000", "Jan 4"), ("C", "$64,000", "Nov 20"), ("D", "$112,000", "Jan 4"), ("F", "$22,000", "Oct 23")):
    show("Option %s price" % o, "${:,}".format(opt[o][0]), price)
    show("Option %s can go live (C before B, F before D)" % o, fmt(sched[o]), date)
cost = sum(opt[o][0] for o in REC)
show("Total", "${:,}".format(cost), "$216,000")
show("Budget", "${:,}".format(budget), "$250,000")
show("Left over", "${:,}".format(budget - cost), "$34,000")
show("Weeks from the last go-live to 1 March", (by - max(sched.values())).days // 7, "8")
show("Weeks the Intake team has free between B and 1 March", (by - start).days // 7 - opt["C"][1] - opt["B"][1], "11")
show("Storm size with C in and B not yet (24 lanes by feeder)", "%.0f%%" % lane_size("feeder", PARTS_NOW), "70%")
show("Storm size with B alone (48 lanes by district)", "%.0f%%" % lane_size("district", PARTS_B), "23%")
show("Database after B, C, D, F, H", "%.0f%%" % cpu_db(1, REC)[0], "66%")
show("Database with B, C, F, H only", "%.0f%%" % cpu_db(1, ("F",))[0], "80%")
show("Database with G in place of D", "%.0f%%" % cpu_db(1, ("F", "G"))[0], "74%")
show("Database with D but not F (lookups still freeze)", "%.0f%%" % cpu_db(1, ("D",))[0])
show("Option A price", "${:,}".format(opt["A"][0]), "$164,000")
show("Option G price", "${:,}".format(opt["G"][0]), "$88,000")
show("Saved by taking G in place of D", "${:,}".format(opt["D"][0] - opt["G"][0]), "$24,000")
show("Option E price", "${:,}".format(opt["E"][0]), "$395,000")
show("Option E ready", fmt(live(("E",))["E"]), "Mar 12")

# every combination of A to H: which fit the money and the date and pass CAP-01, 02, 03, 07 and 08?
passes = []
for n in range(9):
    for s in itertools.combinations("ABCDEFGH", n):
        price = sum(opt[o][0] for o in s)
        teams = {}
        for o in s:
            teams.setdefault(opt[o][2], []).append(o)
        if price > budget or any(max(live(v).values()) > by for v in teams.values()):
            continue
        lanes = lane_size("feeder" if "C" in s else "district", PARTS_B if "B" in s else PARTS_NOW)
        nodes = NODES - 1 + (4 if "A" in s else 0)
        if lanes >= 100 and (GATE_H if "H" in s else GATE_NOW) >= rep5 and "F" in s \
                and cpu_db(1, s)[0] <= LIMIT and cpu_app(1, nodes) <= LIMIT:
            passes.append("".join(s))
show("Of all 256 combinations, those that fit money and date and pass", ", ".join(passes), "BCDFH")

# =============================================================== 5
head("5. Assumptions")
show("Crew dispatch in a storm, processors (drill, not a storm)", "%.1f" % CREW, "4.8")
show("Option F extra load, processors", "%.1f" % F_EXTRA, "1.2")
show("Reports at risk when a node fails, today: lanes per node x 5", int(-(-PARTS_NOW // NODES)) * int(prod("messaging/consumers/report-ticketer/max_poll_records")))
show("Reports at risk when a node fails, after B: lanes per node x 5", int(-(-PARTS_B // NODES)) * int(prod("messaging/consumers/report-ticketer/max_poll_records")), "25")

show("Work starts", fmt(start), "Sep 28")

print("\n%d memo figures checked, %d differ." % (checked, differs))
sys.exit(1 if differs else 0)
```

## OIP\_storm\_readiness\_memo.docx

[Open the file](output/OIP_storm_readiness_memo.docx) · Word document, 72 KB

**To:** Hannah Larson and the Storm Readiness Committee  
**From:** Linh Lopez, Senior QA Analyst  
**Date:** September 17, 2026  
**Subject:** Outage Intake Platform: the storm it can carry, and what to buy before spring

**Today the Outage Intake Platform (OIP) can carry a storm about 23 percent the size of our design storm before customer reports stop getting tickets on time.** The design storm is July 23, 2025, plus the growth expected by 2029.

**Please approve options B, C, D, F and H from Terry Hill’s list, for \$216,000 of the \$250,000.** They raise the figure to about 109 percent and can all be live on January 4. Six of the nine requirements would then be met, against one today. Please also ask Terry to price two things that are not on his list: a fix for reports lost when a server fails, and a full retest. Hold the remaining \$34,000 for them.

#### Where the nine requirements stand

Today OIP meets one, misses six, and has two not shown, meaning no test has come close enough to the design storm to say. The last column is calculated, not yet tested. A “lane” is one of the 24 queues where reports wait for a ticket.

| **Requirement**                                                                | **Today**     | **The number behind it**                                                                                                                  | **Where it came from**                                                       | **After the purchase**                          |
|--------------------------------------------------------------------------------|---------------|-------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|-------------------------------------------------|
| **CAP-01** Accept every report in the busiest 15 minutes                       | **Not met**   | 14.6 reports a second arrive and the gateway lets in 12. At least 17% cannot get in.                                                      | 2025 storm plus growth; production settings                                  | **Met.** Limit is 18.                           |
| **CAP-02** 95% of reports ticketed within 60 seconds, busiest hour             | **Not met**   | 13% of accepted reports are on time.                                                                                                      | 2025 storm replayed by calculation, production settings, July handling times | **Met.** Over 99%.                              |
| **CAP-03** 95% of status lookups answered in 2 seconds                         | **Not met**   | 90%. Status answers freeze for about 32 seconds every 5 minutes.                                                                          | July run R‑104, lookup log, adding back lookups the test held off sending    | **Met.** No freeze; 95% within 0.6 seconds.     |
| **CAP-04** 95% of meter last gasps matched in 300 seconds                      | **Not shown** | 43 seconds at 1,200 a second, but alone. With all traffic together, tested only at 450; the storm brings 913.                             | July runs R‑103 and R‑104                                                    | **Not shown** until the retest. Likely to pass. |
| **CAP-05** Every accepted report gets a ticket, even if a server fails         | **Not met**   | 12 accepted reports lost when a server was shut off.                                                                                      | R‑104, report and ticket logs                                                | **Not met** until the extra fix is in.          |
| **CAP-06** Reports from one feeder ticketed in order                           | **Met**       | 0 of 25,718 tickets out of order within a lane. Production keeps each feeder in one lane.                                                 | R‑104 ticket log; production settings                                        | **Met.** Still one lane per feeder.             |
| **CAP-07** Processors average 70% or less, one server out                      | **Not met**   | Database 76% if tickets keep up. Today it would sit at 66%, only because tickets fall behind. Application servers 33%.                    | July runs, 2025 storm, June crew dispatch drill                              | **Met.** Database 66%.                          |
| **CAP-08** No report waits over 60 seconds from 30 minutes after the peak hour | **Not met**   | About 6 hours’ wait in the worst lane at that point.                                                                                      | Same replay as CAP-02                                                        | **Met.** Under 30 seconds.                      |
| **CAP-09** No more than 0.5% of lookups fail                                   | **Not shown** | 0.2%, but at 75 lookups a second with at most 225 waiting. The storm brings 151 a second, and one freeze would leave about 4,800 waiting. | R‑104, per-minute counts                                                     | **Not shown** until the retest.                 |

**Why this differs from the July summary, which found all nine met.** July’s report rate (10.8 a second) came from what the old system let in, not what customers tried to send (14.6). The test spread reports evenly across the lanes; production does not. The test’s lookup senders waited out each freeze, so most of the delayed lookups were never counted. And 12 lost reports were taken to be still in the queue; only 37 of the 49 were. July also ran without crew dispatch, which shares the production database.

#### How big a storm we can carry

Accepted reports wait in 24 lanes. Each lane handles one report at a time, about 1.7 seconds each, or 0.6 a second. Production picks the lane by service district, so a whole district waits in one line. Downriver and Detroit West share a lane, which would get 2.6 reports a second in the peak hour, while 9 lanes get none. That lane is full at 23 percent of the design storm.

**Storm size each part can carry, as a percent of the design storm**

(picture: Bar chart. Ticketing lanes 23 percent today, 116 after. Database 90 today, 109 after. Gateway limit 80 today, 120 after.)

**After the changes the database gives out first, at about 109 percent,** when its processors reach the 70 percent limit. The margin is thin. At the full design storm there is room for 1.4 more processors’ worth of work, and each one used by something else costs about 7 points of storm size. The application servers could carry over 200 percent, today and after.

#### What to buy

| **Option**                                    | **What it does**                                                                   | **Cost**      | **Live**        |
|-----------------------------------------------|------------------------------------------------------------------------------------|---------------|-----------------|
| **F** Refresh status page without freezing    | Ends the 32-second freezes.                                                        | \$22,000      | Oct 23          |
| **C** Choose lanes by feeder, not district    | Spreads a district over many lanes; each feeder stays in order.                    | \$64,000      | Nov 20 or Jan 4 |
| **B** 48 lanes instead of 24                  | With C, enough lanes. Without C, still 23%.                                        | \$18,000      | Jan 4           |
| **D** Second copy of the database for lookups | Takes lookups off the main database, which would otherwise run at 80%.             | \$112,000     | Jan 4           |
| **H** Gateway limit from 12 to 18 a second    | Lets every report in. Switch on after B and C; sooner only makes the lines longer. | \$0           | Jan 4           |
| **Total**                                     |                                                                                    | **\$216,000** |                 |

**Order matters.** The database team should do F before D, so the freezes end in October. The Intake team should do C before B. C would be ready on Friday, November 20, the last working day before the holiday freeze. If its testing is clean and it goes live that day, we go into winter at about 70 percent. If not, it waits for January 4, and we stay at 23 percent until then. January 4 leaves eight weeks before March 1. Lanes should be switched when the lines are empty, so no reports get out of order.

**Why not the others.** We checked every combination of Terry’s eight options. This is the only one that fits the money and the date and meets the six requirements marked Met. **A** (\$164,000) adds servers where we already have plenty. **G** (\$88,000) in place of D saves \$24,000 but leaves the database at 74 percent, over the limit. **E** (\$395,000) is over budget and not ready until mid-March. D does not replace F: the second copy would freeze too.

#### What still needs a price from Terry

- **Lost reports (CAP-05).** OIP marks a report done when a server picks it up, not when it has a ticket. If that server fails, the reports in its hands are gone: 12 in July, and up to 25 at a time once we have 48 lanes. The fix is to mark it done after the ticket is made, with a check against double tickets. The Intake team has 11 weeks free for it after B.

- **A full retest, January to February.** All three kinds of traffic at full storm rates, production’s lanes, crew dispatch running, and a server failure. It settles CAP-04 and CAP-09 and checks the calculated results. July’s equipment could reach only half the storm’s lookup and last-gasp rates. We do not know yet whether \$34,000 covers both items.

#### What we assumed

Work starts September 28. The gateway limit covers all four gateways together. Production handles each report, and freezes, for as long as the July test did. Each feeder’s share of its district’s reports stays as it was in the peak hour, the only hour kept by feeder. Crew dispatch, uses 4.8 processors in a storm (June drill). Option F adds 1.2. Each report, lookup and last gasp costs the database what it did in July; that estimate matched the July combined run within 1 percent.
