# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RE\_scorecard\_times\_for\_peak.eml

[Open the file](inputs/RE_scorecard_times_for_peak.eml) · email, 2 KB

```
From: Tammy Wells <tammy.wells@altamahaexpress.com>
To: Nancy Hall <nancy.hall@altamahaexpress.com>
Cc: Jason King <jason.king@altamahaexpress.com>
Date: Tue, 10 Nov 2026 11:26:41 -0500
Subject: RE: Scorecard times for peak

Nancy,

You asked what the contracts say. The four shippers are Brannock Home Goods,
Calloway & Reese Pharmacy Direct, Pinehurst Outdoor Supply and Verity Kids.
All four signed the same Schedule C for this season, effective with the file
for business date 23 November:

  C.2  The scorecard file is delivered by SFTP no later than 06:00 Eastern
       on the morning after each business date, weekends included.
  C.4  A file received after that time earns the customer a service credit
       of $18,500 for that morning.
  C.5  More than three late mornings in the season give the customer the
       right to end the agreement on 30 days' notice.

The file has to include all regions. Each of the four has customers on the
Pacific coast and C.3 defines the file as complete only with every scan of
the business date in it.

Until now the time was 09:00 with no credit attached, so nobody outside this
building has noticed how late we run. They will from the 24th.

Tammy

Tammy Wells
Manager, Customer Reporting
Altamaha Express, Inc.

> On Mon, 9 Nov 2026 at 16:52, Nancy Hall wrote:
>
> Tammy,
>
> Before I put the peak requirements together, please let me have the exact
> wording on the scorecard time and what it costs us to miss it.
>
> Nancy
```

## batch\_inventory.xlsx

[Open the file](inputs/batch_inventory.xlsx) · Excel workbook, 13 KB

**Sheet: Jobs**

| EDW nightly batch: job inventory |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| As configured in the scheduler on 13 Nov 2026. Owner: Jason King, Batch Operations. A job starts as soon as its predecessors and feeds are in. All times Eastern. |   |   |   |   |   |   |   |   |   |   |   |
| job\_id | job\_name | predecessors | waits\_for\_feed | reads | writes | dop | plan\_shape | parameters | runs\_on | needed\_by\_ET | consumer |
| J010 | REF\_DIM\_LOAD |   | REF | REF files | DIM\_\* (14 tables) | 8 | Hash join, parallel merge |   | Every night |   |   |
| J020 | STG\_MANIFEST |   | MANI | MANI files | STG\_MANIFEST | 8 | External table scan, direct-path append, no redistribution |   | Every night |   |   |
| J021 | LOAD\_PACKAGE | J010, J020 |   | STG\_MANIFEST, DIM\_\* | FACT\_PACKAGE | 16 | Hash join, parallel merge |   | Every night |   |   |
| J022 | STATS\_PACKAGE | J021 |   | FACT\_PACKAGE | statistics | 8 | Parallel group by |   | Every night |   |   |
| J030 | STG\_SCAN |   | SCAN\_EC, SCAN\_MP | SCAN files | STG\_SCAN | 16 | External table scan, direct-path append, no redistribution | P\_REGION\_GRP=ALL (ALL \| EC \| MP) | Every night |   |   |
| J031 | CONFORM\_SCAN | J030, J022 |   | STG\_SCAN, DIM\_\*, FACT\_PACKAGE | XCH\_SCAN | 16 | Hash joins, window sort, parallel append | P\_REGION\_GRP=ALL (ALL \| EC \| MP) | Every night |   |   |
| J032 | XCHG\_SCAN | J031 |   | XCH\_SCAN | FACT\_SCAN | 16 | Parallel index builds one after another, then partition exchange | P\_REGION\_GRP=ALL (ALL \| EC \| MP) | Every night |   |   |
| J033 | STATS\_SCAN | J032 |   | FACT\_SCAN | statistics | 8 | Parallel group by, incremental | P\_REGION\_GRP=ALL (ALL \| EC \| MP) | Every night |   |   |
| J040 | STG\_BILL |   | BILL | BILL file | STG\_BILL | 8 | External table scan, direct-path append, no redistribution |   | Every night |   |   |
| J041 | CONFORM\_BILL | J040, J010 |   | STG\_BILL, DIM\_\* | XCH\_CHARGE | 16 | Hash joins, parallel append |   | Every night |   |   |
| J042 | LOAD\_CHARGE | J041 |   | XCH\_CHARGE | FACT\_CHARGE | 16 | Parallel index builds, partition exchange, global index maintenance |   | Every night |   |   |
| J043 | STATS\_CHARGE | J042 |   | FACT\_CHARGE | statistics | 8 | Parallel group by, incremental |   | Every night |   |   |
| J050 | STG\_LEG |   | LEG | LEG files | STG\_LEG | 4 | External table scan, direct-path append, no redistribution |   | Every night |   |   |
| J051 | LOAD\_LEG | J050, J010 |   | STG\_LEG, DIM\_\* | FACT\_LEG | 8 | Hash join, parallel append |   | Every night |   |   |
| J052 | LOAD\_TELEM | J010 | TELEM | TELEM files, DIM\_\* | FACT\_TELEM | 16 | Hash join, parallel append |   | Every night |   |   |
| J060 | STG\_LABOR |   | LABOR | LABOR file | STG\_LABOR | 4 | External table scan, direct-path append, no redistribution |   | Every night |   |   |
| J061 | LOAD\_LABOR | J060, J010 |   | STG\_LABOR, DIM\_\* | FACT\_LABOR | 8 | Hash join, parallel append |   | Every night |   |   |
| J070 | LOAD\_CLAIM | J010 | CLAIM | CLAIM file, DIM\_\* | FACT\_CLAIM | 8 | Hash join, parallel merge |   | Every night |   |   |
| J080 | STG\_GL |   | GL | GL file | STG\_GL | 8 | External table scan, direct-path append, no redistribution |   | Month-end business date |   |   |
| J100 | MV\_CENTER\_DAILY | J033 |   | FACT\_SCAN | MV\_CENTER\_DAILY | 16 | Group by, parallel append | P\_METHOD=C (C \| P) | Every night |   | Control Tower dashboard |
| J110 | PRELOAD\_PLAN | J033 |   | FACT\_SCAN, DIM\_\* | PRELOAD\_PLAN | 16 | Hash joins, window sort | P\_REGION\_GRP=ALL (ALL \| EC \| MP) | Every night | See requirement 1 | Service Center Operations |
| J111 | PRELOAD\_PUBLISH | J110 |   | PRELOAD\_PLAN | 214 center plan files | 1 | Serial, file push | P\_REGION\_GRP=ALL (ALL \| EC \| MP) | Every night | See requirement 1 | Service Center Operations |
| J120 | MV\_LINEHAUL\_BAL | J033, J051 |   | FACT\_SCAN | MV\_LINEHAUL\_BAL | 16 | Group by, parallel append | P\_METHOD=C (C \| P) | Every night |   |   |
| J121 | LINEHAUL\_BALANCE | J120 |   | MV\_LINEHAUL\_BAL, FACT\_LEG, FACT\_SCAN | LINEHAUL\_BALANCE | 16 | Hash joins, group by | Whole network only | Every night |   |   |
| J122 | LINEHAUL\_EXTRACT | J121 |   | LINEHAUL\_BALANCE | LHB extract file | 1 | Serial, file write | Whole network only | Every night | See requirement 2 | Linehaul planning system |
| J130 | MV\_CUST\_ONTIME | J033, J043 |   | FACT\_SCAN | MV\_CUST\_ONTIME | 24 | Group by, parallel append | P\_METHOD=C (C \| P) | Every night |   |   |
| J131 | SCORECARD\_BUILD | J130 |   | MV\_CUST\_ONTIME, FACT\_SCAN, FACT\_CHARGE | SCORECARD | 24 | Hash joins, group by |   | Every night |   |   |
| J132 | SCORECARD\_DELIVER | J131 |   | SCORECARD | 4 customer files | 1 | Serial, SFTP |   | Every night | See requirement 4 | Contract shippers |
| J140 | REV\_RECOGNITION | J033, J043, J080 |   | FACT\_CHARGE, FACT\_SCAN, STG\_GL | REV\_RECOG | 16 | Hash joins, parallel append |   | Month-end business date |   |   |
| J141 | CLAIM\_ACCRUAL | J140, J070 |   | REV\_RECOG, FACT\_CLAIM, FACT\_SCAN | CLAIM\_ACCRUAL | 16 | Parallel index range scan on IX\_SCAN\_EXCPT, hash join |   | Month-end business date |   |   |
| J142 | REV\_FLASH | J141, J160 |   | REV\_RECOG, CLAIM\_ACCRUAL, MV\_REV\_WEEKLY, STG\_GL | REV\_FLASH | 24 | Hash joins, group by rollup |   | Month-end business date |   |   |
| J143 | REV\_FLASH\_PUBLISH | J142 |   | REV\_FLASH | Flash pack | 1 | Serial, file write |   | Month-end business date | See requirement 3 | Corporate Controller |
| J145 | REV\_DAILY | J033, J043 |   | FACT\_CHARGE, FACT\_SCAN | MART\_REV\_DAILY | 16 | Hash join, group by |   | Every night | 08:00 | Finance |
| J149 | COST\_ALLOCATION | J033, J043, J051, J061 |   | FACT\_SCAN, FACT\_CHARGE, FACT\_LEG, FACT\_LABOR | FACT\_COST\_ALLOC | 16 | Hash joins, parallel append |   | Every night |   |   |
| J150 | MV\_LANE\_COST\_DAILY | J149 |   | FACT\_COST\_ALLOC | MV\_LANE\_COST\_DAILY | 16 | Group by, parallel append | P\_METHOD=C (C \| P) | Every night |   | Pricing |
| J151 | MV\_PRICE\_CUBE | J150 |   | FACT\_COST\_ALLOC | MV\_PRICE\_CUBE | 32 | Group by cube, window sort, parallel append | P\_METHOD=C (C \| P) | Every night |   |   |
| J152 | PRICE\_MART\_PUBLISH | J151 |   | MV\_PRICE\_CUBE | MART\_PRICE | 1 | Serial, synonym switch and notify |   | Every night | See requirement 5 | Pricing |
| J160 | MV\_REV\_WEEKLY | J043 |   | FACT\_CHARGE | MV\_REV\_WEEKLY | 16 | Group by, parallel append | P\_METHOD=C (C \| P) | Every night |   |   |
| J170 | CLAIM\_MART | J070, J033 |   | FACT\_CLAIM, FACT\_SCAN | MART\_CLAIM | 8 | Hash join, group by |   | Every night | 08:00 | Claims |
| J171 | SAFETY\_SCORE | J052 |   | FACT\_TELEM | MART\_SAFETY | 16 | Window sort, group by |   | Every night | 08:00 | Safety |
| J172 | LABOR\_PRODUCTIVITY | J061, J033 |   | FACT\_LABOR, FACT\_SCAN | MART\_LABOR | 16 | Hash join, group by |   | Every night | 08:00 | Service Center Operations |
| J173 | EXEC\_DASHBOARD | J100, J145 |   | MV\_CENTER\_DAILY, MART\_REV\_DAILY | MART\_EXEC | 8 | Hash join, group by |   | Every night | 08:00 | Executive office |
| J174 | SALES\_TERRITORY | J043 |   | FACT\_CHARGE | MART\_SALES\_TERRITORY | 16 | Hash join, group by |   | Every night | 08:00 | Sales |
| J175 | CUSTOMER\_360 | J043, J033 |   | FACT\_CHARGE, FACT\_SCAN | MART\_CUSTOMER\_360 | 16 | Hash joins, group by |   | Every night | 08:00 | Customer service |
| J176 | NETWORK\_COST | J149 |   | FACT\_COST\_ALLOC | MART\_NETWORK\_COST | 16 | Hash join, group by |   | Every night | 08:00 | Network planning |
| J180 | PARTITION\_PURGE | J010 |   | Partitions past retention | (drops and moves) | 8 | Parallel move |   | Every night |   | None |
| J181 | HCC\_COMPRESS | J010 |   | FACT\_SCAN, FACT\_TELEM partitions over 60 days old | (HCC compression) | 16 | Parallel move with index rebuild |   | Every night |   | None |
| J190 | LAKE\_EXPORT | J033 |   | FACT\_SCAN | Lake export files | 8 | Parallel scan, external write, no redistribution |   | Every night | 08:00 | Data science |

**Sheet: Feeds**

| Inbound feeds |   |   |   |   |
|---|---|---|---|---|
| Business date runs to local midnight; each night's batch belongs to the business date on which it starts. |   |   |   |   |
| feed | content | source | agreed\_by\_ET | agreement |
| REF | Reference and master data | MDM hub | 22:00 | IA-011 |
| MANI | Shipper manifests | Order gateway | 22:45 | IA-014 |
| SCAN\_EC | Package scans, Eastern and Central region centers and hubs | Scan collector, Atlanta | 23:45 | IA-020 |
| SCAN\_MP | Package scans, Mountain and Pacific region centers and hubs | Scan collector, Reno | 02:30 | IA-021 |
| CLAIM | Claims opened and settled | Claims system | 00:15 | IA-033 |
| BILL | Rated charges | Billing mainframe | 00:30 | IA-026 |
| LEG | Linehaul legs | Transportation management | 00:50 | IA-029 |
| TELEM | Vehicle telematics | Telematics vendor | 00:50 | IA-030 |
| LABOR | Hours worked | Timekeeping | 01:00 | IA-036 |
| GL | Period ledger balances (month-end only) | General ledger | 02:50 | IA-041 |

**Sheet: Month\_end\_rehearsal**

| Month-end jobs: rehearsal of 24 Oct 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Each job run by itself on the production platform, full degree granted, all indexes usable. |   |   |   |   |   |   |   |   |
| job\_id | job\_name | dop | run A: BILL rows (M) | run A: GL rows (M) | run A: minutes | run B: BILL rows (M) | run B: GL rows (M) | run B: minutes |
| J080 | STG\_GL | 8 | 7.1 | 4.3 | 7.2 | 14.5 | 5.4 | 8.5 |
| J140 | REV\_RECOGNITION | 16 | 7.1 | 4.3 | 19 | 14.5 | 5.4 | 34.2 |
| J141 | CLAIM\_ACCRUAL | 16 | 7.1 | 4.3 | 14.1 | 14.5 | 5.4 | 14 |
| J142 | REV\_FLASH | 24 | 7.1 | 4.3 | 29.1 | 14.5 | 5.4 | 41.6 |
| J143 | REV\_FLASH\_PUBLISH | 1 | 7.1 | 4.3 | 8.1 | 14.5 | 5.4 | 8 |
| J160 | MV\_REV\_WEEKLY | 16 | 7.1 | 4.3 | 26 | 14.5 | 5.4 | 26 |

**Sheet: DOP\_test**

| Degree of parallelism test, 17 to 18 Oct 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Each run by itself on the production platform. Joshua Adams and Jason King. |   |   |   |   |   |
| job\_id | job\_name | volume | dop | minutes | storage throughput, GB/s |
| J032 | XCHG\_SCAN | 60 M scan rows | 8 | 230.9 | 17.3 |
| J032 | XCHG\_SCAN | 60 M scan rows | 16 | 127.6 | 32.7 |
| J032 | XCHG\_SCAN | 60 M scan rows | 24 | 118.7 | 35 |
| J032 | XCHG\_SCAN | 60 M scan rows | 32 | 113.7 | 36 |
| J121 | LINEHAUL\_BALANCE | 60 M scan rows | 8 | 32.9 | 18 |
| J121 | LINEHAUL\_BALANCE | 60 M scan rows | 16 | 18.4 | 32.2 |
| J121 | LINEHAUL\_BALANCE | 60 M scan rows | 24 | 16.9 | 34.7 |
| J121 | LINEHAUL\_BALANCE | 60 M scan rows | 32 | 16.3 | 36.4 |
| J130 | MV\_CUST\_ONTIME | 60 M scan rows | 8 | 92.3 | 17.8 |
| J130 | MV\_CUST\_ONTIME | 60 M scan rows | 16 | 51.1 | 32.1 |
| J130 | MV\_CUST\_ONTIME | 60 M scan rows | 24 | 47.5 | 35.1 |
| J130 | MV\_CUST\_ONTIME | 60 M scan rows | 32 | 46.5 | 35.2 |
| J142 | REV\_FLASH | 14.5 M BILL rows | 8 | 81.2 | 17.4 |
| J142 | REV\_FLASH | 14.5 M BILL rows | 16 | 44.4 | 32.3 |
| J142 | REV\_FLASH | 14.5 M BILL rows | 24 | 41.3 | 34.5 |
| J142 | REV\_FLASH | 14.5 M BILL rows | 32 | 40.7 | 36.3 |
| J151 | MV\_PRICE\_CUBE | 60 M scan rows | 8 | 133.2 | 17.4 |
| J151 | MV\_PRICE\_CUBE | 60 M scan rows | 16 | 72.7 | 31.7 |
| J151 | MV\_PRICE\_CUBE | 60 M scan rows | 24 | 68.4 | 34.4 |
| J151 | MV\_PRICE\_CUBE | 60 M scan rows | 32 | 66.2 | 35.7 |

## batch\_run\_log.csv

[Open the file](inputs/batch_run_log.csv) · CSV table, 391 KB

| run\_id | business\_date | job\_id | job\_name | ready\_at | started\_at | ended\_at | rows\_processed | dop\_requested | dop\_granted | status | message |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 418001 | 2026-08-31 | J010 | REF\_DIM\_LOAD | 2026-08-31 22:00:00 | 2026-08-31 22:01:12 | 2026-08-31 22:13:14 |   | 8 | 8 | SUCCEEDED |   |
| 418002 | 2026-08-31 | J180 | PARTITION\_PURGE | 2026-08-31 22:13:14 | 2026-08-31 22:13:59 | 2026-08-31 22:52:30 |   | 8 | 8 | SUCCEEDED |   |
| 418003 | 2026-08-31 | J181 | HCC\_COMPRESS | 2026-08-31 22:13:14 | 2026-08-31 22:14:37 | 2026-08-31 23:09:40 |   | 16 | 16 | SUCCEEDED |   |
| 418004 | 2026-08-31 | J020 | STG\_MANIFEST | 2026-08-31 22:33:53 | 2026-08-31 22:34:21 | 2026-08-31 22:39:03 | 5202887 | 8 | 8 | SUCCEEDED |   |
| 418005 | 2026-08-31 | J021 | LOAD\_PACKAGE | 2026-08-31 22:39:03 | 2026-08-31 22:39:37 | 2026-08-31 22:58:29 | 5201768 | 16 | 16 | SUCCEEDED |   |
| 418006 | 2026-08-31 | J022 | STATS\_PACKAGE | 2026-08-31 22:58:29 | 2026-08-31 22:59:46 | 2026-08-31 23:02:50 | 5201918 | 8 | 8 | SUCCEEDED |   |
| 418007 | 2026-08-31 | J070 | LOAD\_CLAIM | 2026-09-01 00:00:55 | 2026-09-01 00:02:42 | 2026-09-01 00:10:35 | 170131 | 8 | 8 | SUCCEEDED |   |
| 418008 | 2026-08-31 | J052 | LOAD\_TELEM | 2026-09-01 00:44:26 | 2026-09-01 00:44:58 | 2026-09-01 01:11:41 | 29614605 | 16 | 16 | SUCCEEDED |   |
| 418009 | 2026-08-31 | J050 | STG\_LEG | 2026-09-01 00:45:20 | 2026-09-01 00:46:02 | 2026-09-01 00:49:43 | 1050724 | 4 | 4 | SUCCEEDED |   |
| 418010 | 2026-08-31 | J060 | STG\_LABOR | 2026-09-01 00:46:36 | 2026-09-01 00:48:04 | 2026-09-01 00:51:27 | 831565 | 4 | 4 | SUCCEEDED |   |
| 418011 | 2026-08-31 | J051 | LOAD\_LEG | 2026-09-01 00:49:43 | 2026-09-01 00:50:37 | 2026-09-01 01:00:39 | 1052253 | 8 | 8 | SUCCEEDED |   |
| 418012 | 2026-08-31 | J061 | LOAD\_LABOR | 2026-09-01 00:51:27 | 2026-09-01 00:52:31 | 2026-09-01 01:04:57 | 830116 | 8 | 8 | SUCCEEDED |   |
| 418013 | 2026-08-31 | J171 | SAFETY\_SCORE | 2026-09-01 01:11:41 | 2026-09-01 01:13:33 | 2026-09-01 01:38:39 | 29614711 | 16 | 16 | SUCCEEDED |   |
| 418014 | 2026-08-31 | J040 | STG\_BILL | 2026-09-01 01:21:55 | 2026-09-01 01:22:34 | 2026-09-01 01:28:32 | 8227328 | 8 | 8 | SUCCEEDED |   |
| 418015 | 2026-08-31 | J041 | CONFORM\_BILL | 2026-09-01 01:28:32 | 2026-09-01 01:28:59 | 2026-09-01 02:01:07 | 8228304 | 16 | 16 | SUCCEEDED |   |
| 418016 | 2026-08-31 | J042 | LOAD\_CHARGE | 2026-09-01 02:01:07 | 2026-09-01 02:02:41 | 2026-09-01 02:38:53 | 8227495 | 16 | 16 | SUCCEEDED |   |
| 418017 | 2026-08-31 | J030 | STG\_SCAN | 2026-09-01 02:25:36 | 2026-09-01 02:26:49 | 2026-09-01 02:44:30 | 61548071 | 16 | 16 | SUCCEEDED |   |
| 418018 | 2026-08-31 | J043 | STATS\_CHARGE | 2026-09-01 02:38:53 | 2026-09-01 02:41:16 | 2026-09-01 02:46:03 | 8226840 | 8 | 8 | SUCCEEDED |   |
| 418019 | 2026-08-31 | J031 | CONFORM\_SCAN | 2026-09-01 02:44:30 | 2026-09-01 02:44:50 | 2026-09-01 03:39:30 | 61547116 | 16 | 16 | SUCCEEDED |   |
| 418020 | 2026-08-31 | J174 | SALES\_TERRITORY | 2026-09-01 02:46:03 | 2026-09-01 02:46:18 | 2026-09-01 03:03:30 | 8227491 | 16 | 16 | SUCCEEDED |   |
| 418021 | 2026-08-31 | J160 | MV\_REV\_WEEKLY | 2026-09-01 02:46:03 | 2026-09-01 02:46:19 | 2026-09-01 03:12:35 |   | 16 | 16 | SUCCEEDED |   |
| 418022 | 2026-08-31 | J080 | STG\_GL | 2026-09-01 02:46:27 | 2026-09-01 02:46:40 | 2026-09-01 02:53:49 | 4308897 | 8 | 8 | SUCCEEDED |   |
| 418023 | 2026-08-31 | J032 | XCHG\_SCAN | 2026-09-01 03:39:30 | 2026-09-01 03:41:14 | 2026-09-01 05:50:29 | 61548172 | 16 | 16 | SUCCEEDED |   |
| 418024 | 2026-08-31 | J033 | STATS\_SCAN | 2026-09-01 05:50:29 | 2026-09-01 05:52:13 | 2026-09-01 05:58:27 | 61547844 | 8 | 8 | SUCCEEDED |   |
| 418025 | 2026-08-31 | J172 | LABOR\_PRODUCTIVITY | 2026-09-01 05:58:27 | 2026-09-01 05:58:40 | 2026-09-01 06:14:06 | 61546823 | 16 | 16 | SUCCEEDED |   |
| 418026 | 2026-08-31 | J149 | COST\_ALLOCATION | 2026-09-01 05:58:27 | 2026-09-01 05:58:40 | 2026-09-01 06:11:36 | 61548562 | 16 | 16 | SUCCEEDED |   |
| 418027 | 2026-08-31 | J100 | MV\_CENTER\_DAILY | 2026-09-01 05:58:27 | 2026-09-01 05:58:46 | 2026-09-01 06:30:12 | 61547392 | 16 | 16 | SUCCEEDED |   |
| 418028 | 2026-08-31 | J120 | MV\_LINEHAUL\_BAL | 2026-09-01 05:58:27 | 2026-09-01 05:59:19 | 2026-09-01 06:44:57 | 61546877 | 16 | 16 | SUCCEEDED |   |
| 418029 | 2026-08-31 | J110 | PRELOAD\_PLAN | 2026-09-01 05:58:27 | 2026-09-01 05:59:31 | 2026-09-01 06:39:08 | 61548529 | 16 | 8 | SUCCEEDED |   |
| 418030 | 2026-08-31 | J140 | REV\_RECOGNITION | 2026-09-01 05:58:27 | 2026-09-01 06:30:12 | 2026-09-01 07:09:13 | 8228313 | 16 | 8 | SUCCEEDED |   |
| 418031 | 2026-08-31 | J130 | MV\_CUST\_ONTIME | 2026-09-01 05:58:27 | 2026-09-01 06:39:36 | 2026-09-01 08:11:52 | 61547837 | 24 | 8 | SUCCEEDED |   |
| 418032 | 2026-08-31 | J111 | PRELOAD\_PUBLISH | 2026-09-01 06:39:08 | 2026-09-01 06:41:14 | 2026-09-01 06:46:09 |   | 1 | 1 | SUCCEEDED |   |
| 418033 | 2026-08-31 | J170 | CLAIM\_MART | 2026-09-01 05:58:27 | 2026-09-01 06:44:58 | 2026-09-01 06:58:58 |   | 8 | 8 | SUCCEEDED |   |
| 418034 | 2026-08-31 | J175 | CUSTOMER\_360 | 2026-09-01 05:58:27 | 2026-09-01 06:45:40 | 2026-09-01 07:28:27 | 61547172 | 16 | 8 | SUCCEEDED |   |
| 418035 | 2026-08-31 | J145 | REV\_DAILY | 2026-09-01 05:58:27 | 2026-09-01 07:00:46 | 2026-09-01 07:28:17 | 8227975 | 16 | 8 | SUCCEEDED |   |
| 418036 | 2026-08-31 | J141 | CLAIM\_ACCRUAL | 2026-09-01 07:09:13 | 2026-09-01 07:10:11 | 2026-09-01 10:27:37 |   | 16 | 8 | SUCCEEDED | IX\_SCAN\_EXCPT unusable, full scan (INC0048817) |
| 418037 | 2026-08-31 | J173 | EXEC\_DASHBOARD | 2026-09-01 07:28:17 | 2026-09-01 07:28:36 | 2026-09-01 07:38:32 |   | 8 | 8 | SUCCEEDED |   |
| 418038 | 2026-08-31 | J190 | LAKE\_EXPORT | 2026-09-01 05:58:27 | 2026-09-01 07:30:48 | 2026-09-01 08:01:00 |   | 8 | 8 | SUCCEEDED |   |
| 418039 | 2026-08-31 | J121 | LINEHAUL\_BALANCE | 2026-09-01 06:44:57 | 2026-09-01 07:31:11 | 2026-09-01 08:34:15 | 61548484 | 16 | 4 | SUCCEEDED |   |
| 418040 | 2026-08-31 | J176 | NETWORK\_COST | 2026-09-01 06:11:36 | 2026-09-01 07:42:02 | 2026-09-01 08:15:02 |   | 16 | 8 | SUCCEEDED |   |
| 418041 | 2026-08-31 | J150 | MV\_LANE\_COST\_DAILY | 2026-09-01 06:11:36 | 2026-09-01 08:03:02 | 2026-09-01 10:07:25 | 61547210 | 16 | 4 | SUCCEEDED |   |
| 418042 | 2026-08-31 | J131 | SCORECARD\_BUILD | 2026-09-01 08:11:52 | 2026-09-01 08:13:06 | 2026-09-01 08:52:14 | 61547857 | 24 | 8 | SUCCEEDED |   |
| 418043 | 2026-08-31 | J122 | LINEHAUL\_EXTRACT | 2026-09-01 08:34:15 | 2026-09-01 08:35:56 | 2026-09-01 08:39:10 | 61548530 | 1 | 1 | SUCCEEDED |   |
| 418044 | 2026-08-31 | J132 | SCORECARD\_DELIVER | 2026-09-01 08:52:14 | 2026-09-01 08:53:33 | 2026-09-01 09:05:32 |   | 1 | 1 | SUCCEEDED |   |
| 418045 | 2026-08-31 | J151 | MV\_PRICE\_CUBE | 2026-09-01 10:07:25 | 2026-09-01 10:08:42 | 2026-09-01 11:16:44 | 61547614 | 32 | 24 | SUCCEEDED |   |
| 418046 | 2026-08-31 | J142 | REV\_FLASH | 2026-09-01 10:27:37 | 2026-09-01 10:29:04 | 2026-09-01 11:28:38 | 8226727 | 24 | 8 | SUCCEEDED |   |
| 418047 | 2026-08-31 | J152 | PRICE\_MART\_PUBLISH | 2026-09-01 11:16:44 | 2026-09-01 11:18:27 | 2026-09-01 11:24:20 |   | 1 | 1 | SUCCEEDED |   |
| 418048 | 2026-08-31 | J143 | REV\_FLASH\_PUBLISH | 2026-09-01 11:28:38 | 2026-09-01 11:30:16 | 2026-09-01 11:38:23 |   | 1 | 1 | SUCCEEDED |   |
| 418049 | 2026-09-01 | J010 | REF\_DIM\_LOAD | 2026-09-01 22:00:00 | 2026-09-01 22:01:25 | 2026-09-01 22:13:22 |   | 8 | 8 | SUCCEEDED |   |
| 418050 | 2026-09-01 | J181 | HCC\_COMPRESS | 2026-09-01 22:13:22 | 2026-09-01 22:14:26 | 2026-09-01 23:09:05 |   | 16 | 16 | SUCCEEDED |   |
| 418051 | 2026-09-01 | J180 | PARTITION\_PURGE | 2026-09-01 22:13:22 | 2026-09-01 22:15:10 | 2026-09-01 22:53:44 |   | 8 | 8 | SUCCEEDED |   |
| 418052 | 2026-09-01 | J020 | STG\_MANIFEST | 2026-09-01 22:42:11 | 2026-09-01 22:43:56 | 2026-09-01 22:48:31 | 5185445 | 8 | 8 | SUCCEEDED |   |
| 418053 | 2026-09-01 | J021 | LOAD\_PACKAGE | 2026-09-01 22:48:31 | 2026-09-01 22:49:29 | 2026-09-01 23:08:01 | 5185425 | 16 | 16 | SUCCEEDED |   |
| 418054 | 2026-09-01 | J022 | STATS\_PACKAGE | 2026-09-01 23:08:01 | 2026-09-01 23:09:12 | 2026-09-01 23:12:15 | 5185007 | 8 | 8 | SUCCEEDED |   |
| 418055 | 2026-09-01 | J070 | LOAD\_CLAIM | 2026-09-02 00:10:14 | 2026-09-02 00:12:09 | 2026-09-02 00:19:47 | 170045 | 8 | 8 | SUCCEEDED |   |
| 418056 | 2026-09-01 | J040 | STG\_BILL | 2026-09-02 00:26:18 | 2026-09-02 00:28:06 | 2026-09-02 00:32:28 | 5621664 | 8 | 8 | SUCCEEDED |   |
| 418057 | 2026-09-01 | J041 | CONFORM\_BILL | 2026-09-02 00:32:28 | 2026-09-02 00:33:19 | 2026-09-02 00:56:21 | 5622130 | 16 | 16 | SUCCEEDED |   |
| 418058 | 2026-09-01 | J052 | LOAD\_TELEM | 2026-09-02 00:45:12 | 2026-09-02 00:45:53 | 2026-09-02 01:13:16 | 30149714 | 16 | 16 | SUCCEEDED |   |
| 418059 | 2026-09-01 | J050 | STG\_LEG | 2026-09-02 00:46:48 | 2026-09-02 00:47:32 | 2026-09-02 00:51:08 | 1022195 | 4 | 4 | SUCCEEDED |   |

… (3,271 more rows in the original file)

## customer\_requirements\_peak\_2026.docx

[Open the file](inputs/customer_requirements_peak_2026.docx) · Word document, 39 KB

**ALTAMAHA EXPRESS, INC.**  
Enterprise Data Services, 1180 Marietta Boulevard NW, Atlanta, GA 30318

#### Customer requirements for the peak season, 2026

Reference EDS-REQ-2026-114. Collected between 2 and 12 November 2026. Each statement is in the customer's own words and was confirmed by the person named. The peak season runs from business date Monday 23 November 2026 through Sunday 3 January 2027. Times are Eastern unless the statement says otherwise.

##### 1. Preload Plan

*Willie Tucker, Vice President, Service Center Operations*

For peak we are bringing the preload sort forward. From 23 November it starts at 04:00 on the clock on the wall in every one of our 214 delivery centers, and the Preload Plan has to be at the center when it starts. I am therefore asking for the plan to be out by 04:00. A center that starts without it loads trucks in the wrong order and spends the morning taking them apart again.

The plan tells a center what is arriving that morning and which door and truck it goes to. It works from packages already scanned on their way to that center. We are a ground network: nothing picked up in the Mountain or Pacific regions reaches an Eastern or Central center in under two days. Traffic the other way takes as long.

| Region       | Time zone | Delivery centers |
|--------------|-----------|------------------|
| **Eastern**  | Eastern   | 118              |
| **Central**  | Central   | 52               |
| **Mountain** | Mountain  | 19               |
| **Pacific**  | Pacific   | 25               |
| **Total**    |           | 214              |

##### 2. Linehaul balance and the Control Tower

*Lucas Thibodeaux, Director, Linehaul Operations Planning*

The overnight linehaul balance has to be in the planning system by 05:00 every night of peak. The balancing call is at 05:15 and tractors are committed on it. A file at 05:20 is of no use to anyone. The balance is for the whole network; half a network does not balance, and I cannot accept it in parts.

Separately, the Control Tower is staffed around the clock and works from the center dashboard, mostly trend by center over the last fourteen days including the day just closed. I ask for an answer within ten seconds at any hour. For part of most nights the dashboard takes several minutes to come back, and my shift managers stop using it at the hour they need it.

##### 3. Month-end revenue flash

*Kavita Black, Corporate Controller*

On the first morning after each month-end business date I need the revenue flash by 06:00. I take the CFO through it at 06:30. For this season that means the mornings of 1 December and 1 January. The finance revenue mart on other mornings is wanted by 08:00, as now.

The close in September reached us after ten in the morning. I do not wish to repeat that in the last quarter of the year.

##### 4. Contract shipper scorecards

*Tammy Wells, Manager, Customer Reporting*

Four contract shippers receive an on-time scorecard file. From 23 November the time is 06:00, every morning. My message to Nancy of 10 November gives the contract terms.

##### 5. Pricing

*Emily Grant, Director, Pricing and Yield*

Pricing needs the price mart by 05:00 every morning of peak. Peak surcharges are reviewed daily and my five analysts cannot work from yesterday's cube. It has been arriving after nine.

I also ask for the items we have logged as RQ-31 to RQ-36: three bitmap indexes on the package table, two further indexes on the scan table, and a lane by customer view with margin rank. IX_SCAN_ZONE should stay; we use it. I would like all of these in before peak begins.

##### 6. Continuity and capacity

*Anita Patterson, Director, Infrastructure and Business Continuity*

The standby database in Charlotte must remain a complete and usable copy at all times, with no more than fifteen minutes of data at risk. We are audited on this and the next failover exercise is on 9 December.

There is no money for additional servers, storage or cloud capacity before April 2027. The plan has to work on what we have.

##### 7. Departmental marts

*Jason King, Batch Operations Supervisor, for the mart owners*

Claims, safety, labor, sales, executive, customer service, network cost and lake export are wanted by 08:00. The owners have confirmed that this is enough. Purge and compression have no customer.

## edw\_health\_check\_2026-10.pdf

[Open the file](inputs/edw_health_check_2026-10.pdf) · PDF, 92 KB

```
--- page 1 of 2 ---
Northlake Data Advisors, LLC. NDA-26-0388. Confidential to Altamaha Express, Inc.
Page 1
Enterprise Data Warehouse Health Check
Prepared for Altamaha Express, Inc., Atlanta, GA
Northlake Data Advisors, LLC, Alpharetta, GA
Engagement NDA-26-0388. Final report, 23 October 2026
1. Summary
Northlake reviewed the nightly batch of database EDWP between 5 and 16 October 2026. We read the scheduler
log from 31 August to 17 October, the structure register, the resource plan and three automatic workload repository
reports. We did not have access to the procedures or run tests of our own.
The batch completes well after the business day begins. On weekdays the median finish was 06:31 for the Preload
Plan, 07:51 for the linehaul balance, 07:38 for the scorecards and 09:22 for the price mart. Volume will rise in peak
and these times will move later. We make ten recommendations in section 4. Savings are our estimates and are not
additive.
Figure 1. Weekday finish times, business dates 31 August to 16 October 2026.
2. Where the time goes
The table lists the twelve parallel jobs with the longest average elapsed time.
Job
Name
Average minutes
J141
CLAIM_ACCRUAL
122
J032
XCHG_SCAN
99
J151
MV_PRICE_CUBE
76
J120
MV_LINEHAUL_BAL
65
J130
MV_CUST_ONTIME
59
J181
HCC_COMPRESS
55
J150
MV_LANE_COST_DAILY
54
J100
MV_CENTER_DAILY
46
J142
REV_FLASH
45
J031
CONFORM_SCAN
41
J180
PARTITION_PURGE
38
J190
LAKE_EXPORT
30
The exchange of the scan table is the longest single step, and most of it is index building. Six materialized views are
rebuilt in full every night although only one day of data has changed.

--- page 2 of 2 ---
Northlake Data Advisors, LLC. NDA-26-0388. Confidential to Altamaha Express, Inc.
Page 2
3. Platform observations
Logging. All load and index statements run in LOGGING mode. Redo generation peaks at 1.9 GB per second
during the scan exchange.
Parallelism. Most jobs request a degree of 16. The servers have 192 parallel execution servers and 128 cores
between them, and average processor use in the batch window is 41 percent.
Indexes. FACT_SCAN carries nine indexes. Five of them were used fewer than a dozen times between 1
September and the date of our extract, three of them not at all.
Query rewrite. Query rewrite is enabled. The Control Tower dashboard answers in seconds on most occasions and
in minutes on others.
Pricing queries. Filters on service, zone and accessorial codes in FACT_PACKAGE read whole partitions. These
columns have between 8 and 60 distinct values.
Global indexes. Maintenance of PK_FACT_CHARGE accounts for about a third of the time taken by
LOAD_CHARGE.
4. Recommendations
No.
Recommendation
Estimated effect
Effort
HC-01
Set FACT_SCAN, FACT_CHARGE and their indexes to
NOLOGGING and load in direct path, so that the exchange steps
write almost no redo.
25 to 30 percent off J032 and
J042
Low
HC-02
Raise the degree of parallelism to 32 on the twelve jobs listed in
section 2.
35 to 45 percent off each job
Low
HC-03
Drop the five FACT_SCAN indexes used fewer than a dozen
times since 1 September: UX_SCAN_NK, IX_SCAN_EXCPT,
IX_SCAN_DRIVER, IX_SCAN_BILLREF and IX_SCAN_ZONE.
About half of J032
Low
HC-04
Change all six materialized views from full refresh to refresh of
the changed partition.
Over 80 percent off J100,
J120, J130, J150, J151 and
J160
Medium
HC-05
Create bitmap indexes on FACT_PACKAGE for service_code,
zone_code and accessorial_code, as Pricing has requested.
Pricing queries 5 to 10 times
faster
Low
HC-06
Rebuild PK_FACT_CHARGE as a local index on charge_id.
15 to 20 minutes off J042
Medium
HC-07
Retire MV_REV_WEEKLY. It has had no interactive reads since
1 June.
26 minutes
Low
HC-08
Set query_rewrite_integrity to STALE_TOLERATED for the
database, so that the dashboard is always served from the
materialized view.
Removes slow dashboard
periods
Low
HC-09
Move PARTITION_PURGE and HCC_COMPRESS from every
night to the weekend.
93 job minutes on weeknights
Low
HC-10
Add a third database server or burst capacity in the cloud for
peak.
To be sized
High
5. Next steps
Items marked Low can be completed in one change window. We suggest that HC-01, HC-02, HC-03 and HC-04 be
taken first. Northlake would be glad to support the work under the existing agreement.
```

## edw\_platform\_note.docx

[Open the file](inputs/edw_platform_note.docx) · Word document, 39 KB

**ALTAMAHA EXPRESS, INC.**  
Enterprise Data Services, 1180 Marietta Boulevard NW, Atlanta, GA 30318

#### EDW platform note

Document EDW-PN-07, revision 7, 13 November 2026. Owner: Joshua Adams, Lead Database Administrator. This note describes the production warehouse as it stands and what may be changed before and during peak.

##### 1. Platform

| Item                                 | Value                                                                                  |
|--------------------------------------|----------------------------------------------------------------------------------------|
| **Database**                         | Oracle Database 19c Enterprise Edition, two-node RAC, database EDWP                    |
| **Hardware**                         | Exadata X9M-2 quarter rack, Atlanta                                                    |
| **Standby**                          | Physical standby EDWS, Charlotte, redo transport ASYNC, opened read-only for exercises |
| **force_logging**                    | YES                                                                                    |
| **parallel_degree_policy**           | MANUAL                                                                                 |
| **parallel_max_servers**             | 96 per instance, 192 in all                                                            |
| **parallel_min_percent**             | 25                                                                                     |
| **query_rewrite_enabled**            | TRUE                                                                                   |
| **query_rewrite_integrity**          | ENFORCED                                                                               |
| **Statistics on partitioned tables** | INCREMENTAL                                                                            |

##### 2. Resource plan

EDW_PLAN holds all batch work, taken together, to 144 parallel execution servers from 22:00 to 06:00 and to 64 from 06:00 to 22:00. The rest belongs to interactive users. The split was agreed with the business through March 2027 and is not open for change. The limit applies to whatever is running at the time, whenever it started.

A statement that cannot have the servers it asks for starts with a lower degree and keeps that degree until it ends. If it would get less than a quarter of what it asks for, the scheduler holds the job and tries again every five minutes. Serial jobs (degree 1) use no parallel servers.

##### 3. Large tables

| Table                                            | Partitioning                                                                                                                      | How it is loaded                                                                                                                                                                                           |
|--------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **FACT_SCAN**                                    | Range on scan_date, one partition per day; list subpartitions on region_grp (EC = Eastern and Central, MP = Mountain and Pacific) | SP_LOAD_SCAN family, jobs J030 to J033. Stage, conform, build local indexes on the exchange table, exchange, statistics.                                                                                   |
| **FACT_CHARGE**                                  | Range on bill_date, one partition per day                                                                                         | Jobs J040 to J043, partition exchange with global index maintenance.                                                                                                                                       |
| **FACT_PACKAGE**                                 | Range on ship_date, one partition per day                                                                                         | J021 adds new manifests each night. The tracking stream then updates status, service, zone and accessorial columns around the clock through 12 concurrent sessions, about 900 rows a second at busy times. |
| **FACT_COST_ALLOC**                              | Range on cost_date, one partition per day                                                                                         | J149, partition exchange.                                                                                                                                                                                  |
| **FACT_LEG, FACT_LABOR, FACT_CLAIM, FACT_TELEM** | Range on event date                                                                                                               | Direct-path append or merge.                                                                                                                                                                               |

SP_XCHG_SCAN reads the dictionary and builds, one after another, whatever local indexes exist on FACT_SCAN. An index that is dropped is no longer built the next night. Runs for different regions do not touch each other's data.

##### 4. What may be changed

Stored code is frozen at release 26.4 until release 27.1 on 18 January 2027. This covers every procedure and the SQL inside it.

The following are configuration and may be changed without a release: job start times, predecessors and feed waits; the number of times a job is run in a night; degree of parallelism; the job parameters shown in the inventory; the definition of indexes and materialized views.

There is one change window before peak: Sunday 22 November 2026, 08:00 to 12:00. After that no change of any kind is accepted until Monday 4 January 2027. Scripts go to me by noon on Wednesday 18 November. I need a back-out for everything in them.

##### 5. Records

The run log covers business dates 31 August to 15 November 2026. The interactive sample takes about one statement in twenty of those running longer than one second, 19 October to 15 November. Service accounts begin with SVC\_; everything else in the sample is an application or a named user. Minutes in the inventory tests and the register are elapsed time.

The volume forecast was issued by Network Planning on 9 November. It has been within 4 percent of actual volume on busy nights in each of the last two seasons.

## edw\_structures.sql

[Open the file](inputs/edw_structures.sql) · SQL code, 8 KB

```
-- EDWP, schema EDW_OWN
-- Extract of structure definitions, 13-NOV-2026 14:12, generated with DBMS_METADATA
-- Storage clauses removed. Partition lists shortened to the template.

CREATE TABLE edw_own.fact_scan (
  scan_date       DATE          NOT NULL,
  region_grp      VARCHAR2(2)   NOT NULL,
  tracking_no     VARCHAR2(22)  NOT NULL,
  scan_seq        NUMBER(4)     NOT NULL,
  scan_ts         TIMESTAMP(0)  NOT NULL,
  month_id        NUMBER(6)     NOT NULL,
  center_id       NUMBER(6)     NOT NULL,
  origin_hub      NUMBER(4),
  dest_hub        NUMBER(4),
  route_id        NUMBER(8),
  driver_id       NUMBER(9),
  device_id       VARCHAR2(16),
  customer_id     NUMBER(10),
  bill_ref        VARCHAR2(20),
  exception_code  VARCHAR2(4),
  service_code    VARCHAR2(3),
  zone_code       VARCHAR2(3),
  accessorial_code VARCHAR2(4),
  weight_break    NUMBER(3),
  weight_lb       NUMBER(7,2),
  on_time_flag    NUMBER(1)
)
PARTITION BY RANGE (scan_date) INTERVAL (NUMTODSINTERVAL(1,'DAY'))
SUBPARTITION BY LIST (region_grp)
SUBPARTITION TEMPLATE (SUBPARTITION sp_ec VALUES ('EC'), SUBPARTITION sp_mp VALUES ('MP'))
(PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'));

CREATE TABLE edw_own.fact_charge (
  charge_id       NUMBER(14)    NOT NULL,
  bill_date       DATE          NOT NULL,
  fiscal_week     NUMBER(6)     NOT NULL,
  customer_id     NUMBER(10)    NOT NULL,
  tracking_no     VARCHAR2(22)  NOT NULL,
  gl_account      VARCHAR2(12)  NOT NULL,
  service_code    VARCHAR2(3),
  charge_amt      NUMBER(11,2)  NOT NULL
)
PARTITION BY RANGE (bill_date) INTERVAL (NUMTODSINTERVAL(1,'DAY'))
(PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'));

CREATE TABLE edw_own.fact_package (
  tracking_no     VARCHAR2(22)  NOT NULL,
  ship_date       DATE          NOT NULL,
  customer_id     NUMBER(10)    NOT NULL,
  service_code    VARCHAR2(3),
  zone_code       VARCHAR2(3),
  accessorial_code VARCHAR2(4),
  status_code     VARCHAR2(3),
  status_ts       TIMESTAMP(0)
)
PARTITION BY RANGE (ship_date) INTERVAL (NUMTODSINTERVAL(1,'DAY'))
(PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'));

CREATE TABLE edw_own.fact_cost_alloc (
  cost_date       DATE          NOT NULL,
  month_id        NUMBER(6)     NOT NULL,
  lane_id         NUMBER(8)     NOT NULL,
  customer_id     NUMBER(10)    NOT NULL,
  service_code    VARCHAR2(3)   NOT NULL,
  zone_code       VARCHAR2(3)   NOT NULL,
  revenue_amt     NUMBER(13,4)  NOT NULL,
  cost_amt        NUMBER(13,4)  NOT NULL
)
PARTITION BY RANGE (cost_date) INTERVAL (NUMTODSINTERVAL(1,'DAY'))
(PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'));

-- Indexes
CREATE UNIQUE INDEX edw_own.ux_scan_nk ON edw_own.fact_scan (scan_date, region_grp, tracking_no, scan_seq) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ux_scan_nk NOPARALLEL;
CREATE INDEX edw_own.ix_scan_track ON edw_own.fact_scan (tracking_no) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_track NOPARALLEL;
CREATE INDEX edw_own.ix_scan_center_ts ON edw_own.fact_scan (center_id, scan_ts) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_center_ts NOPARALLEL;
CREATE INDEX edw_own.ix_scan_center ON edw_own.fact_scan (center_id) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_center NOPARALLEL;
CREATE INDEX edw_own.ix_scan_route ON edw_own.fact_scan (route_id, scan_date) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_route NOPARALLEL;
CREATE INDEX edw_own.ix_scan_excpt ON edw_own.fact_scan (exception_code, scan_date) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_excpt NOPARALLEL;
CREATE INDEX edw_own.ix_scan_driver ON edw_own.fact_scan (driver_id, scan_ts, device_id) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_driver NOPARALLEL;
CREATE INDEX edw_own.ix_scan_billref ON edw_own.fact_scan (bill_ref, scan_ts) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_billref NOPARALLEL;
CREATE INDEX edw_own.ix_scan_zone ON edw_own.fact_scan (zone_code, service_code, weight_break) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_zone NOPARALLEL;
CREATE UNIQUE INDEX edw_own.pk_fact_charge ON edw_own.fact_charge (charge_id) PARALLEL 16 LOGGING;
ALTER INDEX edw_own.pk_fact_charge NOPARALLEL;
CREATE INDEX edw_own.ix_charge_cust ON edw_own.fact_charge (customer_id, bill_date) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_charge_cust NOPARALLEL;
CREATE INDEX edw_own.ix_charge_acct ON edw_own.fact_charge (gl_account, bill_date) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_charge_acct NOPARALLEL;
CREATE UNIQUE INDEX edw_own.pk_fact_package ON edw_own.fact_package (tracking_no) PARALLEL 16 LOGGING;
ALTER INDEX edw_own.pk_fact_package NOPARALLEL;
CREATE INDEX edw_own.ix_pkg_cust ON edw_own.fact_package (customer_id, ship_date) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_pkg_cust NOPARALLEL;

-- Constraints
ALTER TABLE edw_own.fact_scan ADD CONSTRAINT uk_fact_scan UNIQUE (scan_date, region_grp, tracking_no, scan_seq)
  USING INDEX edw_own.ux_scan_nk ENABLE VALIDATE;
ALTER TABLE edw_own.fact_charge ADD CONSTRAINT pk_fact_charge PRIMARY KEY (charge_id)
  USING INDEX edw_own.pk_fact_charge ENABLE VALIDATE;
ALTER TABLE edw_own.fact_package ADD CONSTRAINT pk_fact_package PRIMARY KEY (tracking_no)
  USING INDEX edw_own.pk_fact_package ENABLE VALIDATE;

-- Materialized views
CREATE MATERIALIZED VIEW edw_own.mv_center_daily
PARTITION BY RANGE (scan_date) INTERVAL (NUMTODSINTERVAL(1,'DAY')) (PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'))
REFRESH COMPLETE ON DEMAND ENABLE QUERY REWRITE AS
SELECT scan_date, region_grp, center_id, service_code,
       COUNT(*) AS cnt_all,
       SUM(weight_lb) AS sum_weight, COUNT(weight_lb) AS cnt_weight,
       SUM(on_time_flag) AS sum_ontime, COUNT(on_time_flag) AS cnt_ontime
FROM   edw_own.fact_scan
GROUP  BY scan_date, region_grp, center_id, service_code;

CREATE MATERIALIZED VIEW edw_own.mv_linehaul_bal
PARTITION BY RANGE (scan_date) INTERVAL (NUMTODSINTERVAL(1,'DAY')) (PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'))
REFRESH COMPLETE ON DEMAND ENABLE QUERY REWRITE AS
SELECT scan_date, origin_hub, dest_hub, service_code, weight_break,
       COUNT(*) AS cnt_all,
       SUM(weight_lb) AS sum_weight, COUNT(weight_lb) AS cnt_weight
FROM   edw_own.fact_scan
GROUP  BY scan_date, origin_hub, dest_hub, service_code, weight_break;

CREATE MATERIALIZED VIEW edw_own.mv_cust_ontime
REFRESH COMPLETE ON DEMAND ENABLE QUERY REWRITE AS
SELECT month_id, customer_id, service_code, dest_hub,
       COUNT(DISTINCT tracking_no) AS packages,
       SUM(on_time_flag) AS sum_ontime, COUNT(on_time_flag) AS cnt_ontime,
       COUNT(*) AS cnt_all
FROM   edw_own.fact_scan
GROUP  BY month_id, customer_id, service_code, dest_hub;

CREATE MATERIALIZED VIEW edw_own.mv_lane_cost_daily
PARTITION BY RANGE (cost_date) INTERVAL (NUMTODSINTERVAL(1,'DAY')) (PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'))
REFRESH COMPLETE ON DEMAND ENABLE QUERY REWRITE AS
SELECT cost_date, lane_id, service_code, zone_code,
       COUNT(*) AS cnt_all,
       SUM(cost_amt) AS sum_cost, COUNT(cost_amt) AS cnt_cost,
       SUM(revenue_amt) AS sum_revenue, COUNT(revenue_amt) AS cnt_revenue
FROM   edw_own.fact_cost_alloc
GROUP  BY cost_date, lane_id, service_code, zone_code;

CREATE MATERIALIZED VIEW edw_own.mv_price_cube
REFRESH COMPLETE ON DEMAND DISABLE QUERY REWRITE AS
SELECT month_id, lane_id, customer_id, service_code, zone_code,
       SUM(revenue_amt) AS revenue, SUM(cost_amt) AS cost,
       SUM(revenue_amt - cost_amt) AS margin,
       RANK() OVER (PARTITION BY month_id, lane_id ORDER BY SUM(revenue_amt - cost_amt) DESC) AS margin_rank
FROM   edw_own.fact_cost_alloc
GROUP  BY month_id, lane_id, CUBE (customer_id, service_code, zone_code);

CREATE MATERIALIZED VIEW edw_own.mv_rev_weekly
REFRESH COMPLETE ON DEMAND ENABLE QUERY REWRITE AS
SELECT fiscal_week, gl_account, service_code,
       COUNT(*) AS cnt_all,
       SUM(charge_amt) AS sum_charge, COUNT(charge_amt) AS cnt_charge
FROM   edw_own.fact_charge
GROUP  BY fiscal_week, gl_account, service_code;
```

## feed\_arrivals.csv

[Open the file](inputs/feed_arrivals.csv) · CSV table, 37 KB

| business\_date | feed | files | rows\_received | arrived\_at | agreed\_by |
|---|---|---|---|---|---|
| 2026-08-31 | REF | 1 | 6203040 | 2026-08-31 21:56:56 | 22:00 |
| 2026-08-31 | MANI | 31 | 5202559 | 2026-08-31 22:33:53 | 22:45 |
| 2026-08-31 | SCAN\_EC | 170 | 40999822 | 2026-08-31 23:38:31 | 23:45 |
| 2026-08-31 | CLAIM | 1 | 170919 | 2026-09-01 00:00:55 | 00:15 |
| 2026-08-31 | TELEM | 96 | 29615744 | 2026-09-01 00:44:26 | 00:50 |
| 2026-08-31 | LEG | 9 | 1051381 | 2026-09-01 00:45:20 | 00:50 |
| 2026-08-31 | LABOR | 1 | 831154 | 2026-09-01 00:46:36 | 01:00 |
| 2026-08-31 | BILL | 1 | 8227960 | 2026-09-01 01:21:55 | 00:30 |
| 2026-08-31 | SCAN\_MP | 44 | 20549220 | 2026-09-01 02:25:36 | 02:30 |
| 2026-08-31 | GL | 1 | 4308845 | 2026-09-01 02:46:27 | 02:50 |
| 2026-09-01 | REF | 1 | 6297290 | 2026-09-01 21:55:48 | 22:00 |
| 2026-09-01 | MANI | 31 | 5185947 | 2026-09-01 22:42:11 | 22:45 |
| 2026-09-01 | SCAN\_EC | 170 | 37096711 | 2026-09-01 23:40:08 | 23:45 |
| 2026-09-01 | CLAIM | 1 | 171499 | 2026-09-02 00:10:14 | 00:15 |
| 2026-09-01 | BILL | 1 | 5622035 | 2026-09-02 00:26:18 | 00:30 |
| 2026-09-01 | TELEM | 96 | 30151121 | 2026-09-02 00:45:12 | 00:50 |
| 2026-09-01 | LEG | 9 | 1022559 | 2026-09-02 00:46:48 | 00:50 |
| 2026-09-01 | LABOR | 1 | 820525 | 2026-09-02 00:52:35 | 01:00 |
| 2026-09-01 | SCAN\_MP | 44 | 19689302 | 2026-09-02 02:27:52 | 02:30 |
| 2026-09-02 | REF | 1 | 6194352 | 2026-09-02 21:57:48 | 22:00 |
| 2026-09-02 | MANI | 31 | 4770192 | 2026-09-02 22:34:12 | 22:45 |
| 2026-09-02 | SCAN\_EC | 170 | 37681343 | 2026-09-02 23:39:15 | 23:45 |
| 2026-09-02 | CLAIM | 1 | 166846 | 2026-09-03 00:08:22 | 00:15 |
| 2026-09-02 | BILL | 1 | 5270187 | 2026-09-03 00:25:40 | 00:30 |
| 2026-09-02 | TELEM | 96 | 27758649 | 2026-09-03 00:42:51 | 00:50 |
| 2026-09-02 | LEG | 9 | 1012259 | 2026-09-03 00:47:00 | 00:50 |
| 2026-09-02 | LABOR | 1 | 763367 | 2026-09-03 00:51:31 | 01:00 |
| 2026-09-02 | SCAN\_MP | 44 | 18313759 | 2026-09-03 02:23:13 | 02:30 |
| 2026-09-03 | REF | 1 | 6180756 | 2026-09-03 21:57:16 | 22:00 |
| 2026-09-03 | MANI | 31 | 4907210 | 2026-09-03 22:41:35 | 22:45 |
| 2026-09-03 | SCAN\_EC | 170 | 35192531 | 2026-09-03 23:37:15 | 23:45 |
| 2026-09-03 | CLAIM | 1 | 158641 | 2026-09-04 00:02:36 | 00:15 |
| 2026-09-03 | BILL | 1 | 5032120 | 2026-09-04 00:22:16 | 00:30 |
| 2026-09-03 | LEG | 9 | 1018180 | 2026-09-04 00:41:06 | 00:50 |
| 2026-09-03 | TELEM | 96 | 27178648 | 2026-09-04 00:45:26 | 00:50 |
| 2026-09-03 | LABOR | 1 | 702144 | 2026-09-04 00:52:17 | 01:00 |
| 2026-09-03 | SCAN\_MP | 44 | 16931833 | 2026-09-04 02:23:41 | 02:30 |
| 2026-09-04 | REF | 1 | 6246029 | 2026-09-04 21:57:59 | 22:00 |
| 2026-09-04 | MANI | 31 | 4566145 | 2026-09-04 22:36:52 | 22:45 |
| 2026-09-04 | SCAN\_EC | 170 | 34798907 | 2026-09-04 23:36:52 | 23:45 |
| 2026-09-04 | CLAIM | 1 | 167928 | 2026-09-05 00:02:53 | 00:15 |
| 2026-09-04 | BILL | 1 | 4961714 | 2026-09-05 00:24:13 | 00:30 |
| 2026-09-04 | LEG | 9 | 1016961 | 2026-09-05 00:45:21 | 00:50 |
| 2026-09-04 | TELEM | 96 | 25979578 | 2026-09-05 00:49:06 | 00:50 |
| 2026-09-04 | LABOR | 1 | 729796 | 2026-09-05 00:50:21 | 01:00 |
| 2026-09-04 | SCAN\_MP | 44 | 16345535 | 2026-09-05 02:20:48 | 02:30 |
| 2026-09-05 | REF | 1 | 6232435 | 2026-09-05 21:57:37 | 22:00 |
| 2026-09-05 | MANI | 31 | 2217344 | 2026-09-05 22:38:42 | 22:45 |
| 2026-09-05 | SCAN\_EC | 170 | 15995224 | 2026-09-05 23:38:06 | 23:45 |
| 2026-09-05 | CLAIM | 1 | 168594 | 2026-09-06 00:09:35 | 00:15 |
| 2026-09-05 | BILL | 1 | 2295495 | 2026-09-06 00:21:22 | 00:30 |
| 2026-09-05 | LEG | 9 | 733740 | 2026-09-06 00:42:50 | 00:50 |
| 2026-09-05 | TELEM | 96 | 17773467 | 2026-09-06 00:43:37 | 00:50 |
| 2026-09-05 | LABOR | 1 | 455848 | 2026-09-06 00:51:38 | 01:00 |
| 2026-09-05 | SCAN\_MP | 44 | 7589836 | 2026-09-06 02:23:53 | 02:30 |
| 2026-09-06 | REF | 1 | 6101750 | 2026-09-06 21:56:36 | 22:00 |
| 2026-09-06 | MANI | 31 | 1483236 | 2026-09-06 22:40:12 | 22:45 |
| 2026-09-06 | SCAN\_EC | 170 | 10579710 | 2026-09-06 23:40:21 | 23:45 |
| 2026-09-06 | CLAIM | 1 | 159970 | 2026-09-07 00:05:22 | 00:15 |

… (637 more rows in the original file)

## interactive\_query\_sample.csv

[Open the file](inputs/interactive_query_sample.csv) · CSV table, 478 KB

| sample\_id | started\_at | db\_user | consumer\_group | module | object\_read | index\_used | dop | elapsed\_s |
|---|---|---|---|---|---|---|---|---|
| 70010001 | 2026-10-19 22:12:50 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 3.5 |
| 70010002 | 2026-10-19 22:40:25 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 4.1 |
| 70010003 | 2026-10-19 22:46:04 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 5.8 |
| 70010004 | 2026-10-19 23:12:50 | TRACE\_WEB | INTERACTIVE | PKG\_TRACE | FACT\_SCAN | IX\_SCAN\_TRACK | 1 | 1.6 |
| 70010005 | 2026-10-19 23:38:35 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 6.3 |
| 70010006 | 2026-10-20 00:06:54 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 2.7 |
| 70010007 | 2026-10-20 00:12:31 | CTOWER\_APP | INTERACTIVE | CT\_DRILLDOWN | FACT\_SCAN | IX\_SCAN\_CENTER\_TS | 1 | 4.8 |
| 70010008 | 2026-10-20 00:26:49 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 2.3 |
| 70010009 | 2026-10-20 00:27:21 | TRACE\_WEB | INTERACTIVE | PKG\_TRACE | FACT\_SCAN | IX\_SCAN\_TRACK | 1 | 1.7 |
| 70010010 | 2026-10-20 00:29:45 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 3.5 |
| 70010011 | 2026-10-20 00:37:50 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 5.8 |
| 70010012 | 2026-10-20 01:03:11 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 4.5 |
| 70010013 | 2026-10-20 01:08:36 | CTOWER\_APP | INTERACTIVE | CT\_DRILLDOWN | FACT\_SCAN | IX\_SCAN\_CENTER | 1 | 1.6 |
| 70010014 | 2026-10-20 01:16:05 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 5.0 |
| 70010015 | 2026-10-20 01:18:02 | CTOWER\_APP | INTERACTIVE | CT\_DRILLDOWN | FACT\_SCAN | IX\_SCAN\_CENTER\_TS | 1 | 1.7 |
| 70010016 | 2026-10-20 01:22:06 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 4.2 |
| 70010017 | 2026-10-20 01:26:47 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 2.9 |
| 70010018 | 2026-10-20 01:29:50 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 4.2 |
| 70010019 | 2026-10-20 01:41:53 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 2.5 |
| 70010020 | 2026-10-20 01:50:42 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 4.8 |
| 70010021 | 2026-10-20 01:53:12 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 6.1 |
| 70010022 | 2026-10-20 02:00:01 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 4.6 |
| 70010023 | 2026-10-20 02:03:25 | TRACE\_WEB | INTERACTIVE | PKG\_TRACE | FACT\_SCAN | IX\_SCAN\_TRACK | 1 | 2.1 |
| 70010024 | 2026-10-20 02:26:52 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 4.0 |
| 70010025 | 2026-10-20 02:36:14 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 6.1 |
| 70010026 | 2026-10-20 02:37:11 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 1.6 |
| 70010027 | 2026-10-20 02:50:21 | TRACE\_WEB | INTERACTIVE | PKG\_TRACE | FACT\_SCAN | IX\_SCAN\_TRACK | 1 | 1.4 |
| 70010028 | 2026-10-20 02:55:52 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 4.0 |
| 70010029 | 2026-10-20 02:58:58 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 4.0 |
| 70010030 | 2026-10-20 03:14:20 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 2.5 |
| 70010031 | 2026-10-20 03:25:30 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 4.1 |
| 70010032 | 2026-10-20 03:25:44 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 4.5 |
| 70010033 | 2026-10-20 03:38:30 | TRACE\_WEB | INTERACTIVE | PKG\_TRACE | FACT\_SCAN | IX\_SCAN\_TRACK | 1 | 1.9 |
| 70010034 | 2026-10-20 03:49:49 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 3.5 |
| 70010035 | 2026-10-20 03:53:42 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 3.6 |
| 70010036 | 2026-10-20 03:58:05 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 4.4 |
| 70010037 | 2026-10-20 04:08:34 | CTOWER\_APP | INTERACTIVE | CT\_DRILLDOWN | FACT\_SCAN | IX\_SCAN\_CENTER\_TS | 1 | 1.1 |
| 70010038 | 2026-10-20 04:42:12 | CTOWER\_APP | INTERACTIVE | CT\_DRILLDOWN | FACT\_SCAN | IX\_SCAN\_CENTER | 1 | 4.0 |
| 70010039 | 2026-10-20 05:13:17 | TRACE\_WEB | INTERACTIVE | PKG\_TRACE | FACT\_SCAN | IX\_SCAN\_TRACK | 1 | 1.6 |
| 70010040 | 2026-10-20 05:18:57 | CTOWER\_APP | INTERACTIVE | CT\_DRILLDOWN | FACT\_SCAN | IX\_SCAN\_CENTER\_TS | 1 | 2.7 |
| 70010041 | 2026-10-20 05:26:33 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 2.2 |
| 70010042 | 2026-10-20 05:28:47 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 2.2 |
| 70010043 | 2026-10-20 05:34:57 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | MV\_CENTER\_DAILY |   | 1 | 2.2 |
| 70010044 | 2026-10-20 05:45:17 | SVC\_RATEQUOTE | INTERACTIVE | RATEQUOTE\_LOAD | MV\_LANE\_COST\_DAILY |   | 4 | 16.3 |
| 70010045 | 2026-10-20 05:45:58 | SVC\_RATEQUOTE | INTERACTIVE | RATEQUOTE\_LOAD | MV\_LANE\_COST\_DAILY |   | 4 | 15.2 |
| 70010046 | 2026-10-20 05:46:23 | SVC\_RATEQUOTE | INTERACTIVE | RATEQUOTE\_LOAD | MV\_LANE\_COST\_DAILY |   | 4 | 24.2 |
| 70010047 | 2026-10-20 05:54:21 | TRACE\_WEB | INTERACTIVE | PKG\_TRACE | FACT\_SCAN | IX\_SCAN\_TRACK | 1 | 2.8 |
| 70010048 | 2026-10-20 06:00:17 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | FACT\_SCAN |   | 8 | 338.3 |
| 70010049 | 2026-10-20 06:01:57 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | FACT\_SCAN |   | 8 | 410.7 |
| 70010050 | 2026-10-20 06:09:46 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | FACT\_SCAN |   | 8 | 242.4 |
| 70010051 | 2026-10-20 06:10:43 | TRACE\_WEB | INTERACTIVE | PKG\_TRACE | FACT\_SCAN | IX\_SCAN\_TRACK | 1 | 2.7 |
| 70010052 | 2026-10-20 06:24:51 | TRACE\_WEB | INTERACTIVE | PKG\_TRACE | FACT\_SCAN | IX\_SCAN\_TRACK | 1 | 1.9 |
| 70010053 | 2026-10-20 06:29:05 | CTOWER\_APP | INTERACTIVE | CT\_DRILLDOWN | FACT\_SCAN | IX\_SCAN\_CENTER\_TS | 1 | 4.0 |
| 70010054 | 2026-10-20 06:46:06 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | FACT\_SCAN |   | 8 | 405.8 |
| 70010055 | 2026-10-20 06:50:02 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | FACT\_SCAN |   | 8 | 436.9 |
| 70010056 | 2026-10-20 06:59:12 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | FACT\_SCAN |   | 8 | 517.3 |
| 70010057 | 2026-10-20 07:02:36 | CTOWER\_APP | INTERACTIVE | CT\_DRILLDOWN | FACT\_SCAN | IX\_SCAN\_CENTER\_TS | 1 | 1.7 |
| 70010058 | 2026-10-20 07:14:53 | CTOWER\_APP | INTERACTIVE | CT\_DASHBOARD | FACT\_SCAN |   | 8 | 420.2 |
| 70010059 | 2026-10-20 07:31:41 | TRACE\_WEB | INTERACTIVE | PKG\_TRACE | FACT\_SCAN | IX\_SCAN\_TRACK | 1 | 1.5 |

… (5,260 more rows in the original file)

## structure\_register.xlsx

[Open the file](inputs/structure_register.xlsx) · Excel workbook, 9 KB

**Sheet: Indexes**

| Structure register: indexes |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Usage from DBA\_INDEX\_USAGE, 1 Sep to 15 Nov 2026. "Without index" figures come from a test with the index made invisible; blank means not tested. Owner: Joshua Adams. |   |   |   |   |   |   |   |   |   |
| index\_name | table | columns | type | size\_gb | executions\_since\_1\_Sep | last\_used | build\_min\_per\_10M\_rows\_at\_DOP16 | main\_user | avg\_elapsed\_without\_index\_s |
| UX\_SCAN\_NK | FACT\_SCAN | scan\_date, region\_grp, tracking\_no, scan\_seq | Local unique | 4120 | 0 |   | 2.5 |   |   |
| IX\_SCAN\_TRACK | FACT\_SCAN | tracking\_no | Local | 3385 | 1412886 | 2026-11-15 | 2.1 | PKG\_TRACE | &gt;600 |
| IX\_SCAN\_CENTER\_TS | FACT\_SCAN | center\_id, scan\_ts | Local | 3240 | 96310 | 2026-11-15 | 2 | CT\_DRILLDOWN | 210 |
| IX\_SCAN\_CENTER | FACT\_SCAN | center\_id | Local | 2910 | 41212 | 2026-11-15 | 2.6 | CT\_DRILLDOWN | 3 |
| IX\_SCAN\_ROUTE | FACT\_SCAN | route\_id, scan\_date | Local | 3015 | 8940 | 2026-11-15 | 1.8 | DRIVER\_SETTLEMENT | 240 |
| IX\_SCAN\_EXCPT | FACT\_SCAN | exception\_code, scan\_date | Local | 1180 | 2 | 2026-11-01 | 1.3 |   |   |
| IX\_SCAN\_DRIVER | FACT\_SCAN | driver\_id, scan\_ts, device\_id | Local | 4460 | 0 |   | 2.9 |   |   |
| IX\_SCAN\_BILLREF | FACT\_SCAN | bill\_ref, scan\_ts | Local | 4205 | 0 |   | 2.8 |   |   |
| IX\_SCAN\_ZONE | FACT\_SCAN | zone\_code, service\_code, weight\_break | Local | 3990 | 11 | 2026-11-10 | 2.7 | PRICING\_WORKBENCH | 48 |
| PK\_FACT\_CHARGE | FACT\_CHARGE | charge\_id | Global unique | 910 | 28114 | 2026-11-15 | 15 | REVENUE\_REPORTS | 190 |
| IX\_CHARGE\_CUST | FACT\_CHARGE | customer\_id, bill\_date | Local | 640 | 17720 | 2026-11-15 | 4.4 | PRICING\_WORKBENCH | 120 |
| IX\_CHARGE\_ACCT | FACT\_CHARGE | gl\_account, bill\_date | Local | 655 | 12308 | 2026-11-13 | 4.1 | REVENUE\_REPORTS | 135 |
| PK\_FACT\_PACKAGE | FACT\_PACKAGE | tracking\_no | Global unique | 1330 | 2260431 | 2026-11-15 |   | STREAM\_MERGE | &gt;600 |
| IX\_PKG\_CUST | FACT\_PACKAGE | customer\_id, ship\_date | Local | 720 | 50622 | 2026-11-15 |   | SALES\_PORTAL | 95 |

**Sheet: Materialized\_views**

| Structure register: materialized views |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Partition refresh columns are arithmetic from row counts at DOP 16 for refreshing the changed day only (rows = rows in the day for the regions refreshed; BILL rows for FACT\_CHARGE). Full refresh times are in the run log. |   |   |   |   |   |   |   |
| mview\_name | base\_table | refresh\_job | refresh\_method | size\_gb | readers | partition\_refresh\_fixed\_min | partition\_refresh\_min\_per\_10M\_rows |
| MV\_CENTER\_DAILY | FACT\_SCAN | J100 | C | 88 | CT\_DASHBOARD | 1 | 0.4 |
| MV\_LINEHAUL\_BAL | FACT\_SCAN | J120 | C | 142 | J121 | 1 | 0.8 |
| MV\_CUST\_ONTIME | FACT\_SCAN | J130 | C | 61 | SCORECARD\_VIEWER, J131 | 1 | 0.7 |
| MV\_LANE\_COST\_DAILY | FACT\_COST\_ALLOC | J150 | C | 97 | RATEQUOTE\_LOAD | 1 | 0.6 |
| MV\_PRICE\_CUBE | FACT\_COST\_ALLOC | J151 | C | 410 | PRICING\_WORKBENCH | 1 | 0.9 |
| MV\_REV\_WEEKLY | FACT\_CHARGE | J160 | C | 35 | No interactive reads since 1 Jun 2026 | 1 | 3 |

**Sheet: Requested**

| Structure register: open requests |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Logged up to 13 Nov 2026. |   |   |   |   |   |   |
| request | name | table | columns | type | requested\_by | measured\_or\_estimated\_nightly\_cost |
| RQ-31 | BX\_PKG\_SERVICE | FACT\_PACKAGE | service\_code | Bitmap index | Pricing, Emily Grant | about 1 min |
| RQ-32 | BX\_PKG\_ZONE | FACT\_PACKAGE | zone\_code | Bitmap index | Pricing, Emily Grant | about 1 min |
| RQ-33 | BX\_PKG\_ACCESSORIAL | FACT\_PACKAGE | accessorial\_code | Bitmap index | Pricing, Emily Grant | about 1 min |
| RQ-34 | IX\_SCAN\_ACCESSORIAL | FACT\_SCAN | accessorial\_code, scan\_date | B-tree index, local | Pricing, Emily Grant | 1.4 min per 10M rows at DOP 16 |
| RQ-35 | IX\_SCAN\_WGTBRK | FACT\_SCAN | weight\_break, zone\_code | B-tree index, local | Pricing, Emily Grant | 1.6 min per 10M rows at DOP 16 |
| RQ-36 | MV\_LANE\_CUSTOMER | FACT\_COST\_ALLOC | month, lane, customer, RANK of margin within lane | Materialized view, full refresh | Pricing, Emily Grant | 48 min at DOP 16 after J149; first build 5 h 10 min at DOP 32 |

## volume\_forecast\_peak\_2026.csv

[Open the file](inputs/volume_forecast_peak_2026.csv) · CSV table, 3 KB

| business\_date | day | SCAN\_EC\_m | SCAN\_MP\_m | MANI\_m | BILL\_m | LEG\_m | TELEM\_m | LABOR\_m | CLAIM\_m | GL\_m | remark |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | Mon | 62.4 | 30.6 | 8.22 | 8.22 | 1.74 | 42.6 | 1.1 | 0.26 |   |   |
| 2026-11-24 | Tue | 60.8 | 29.9 | 7.91 | 8.21 | 1.71 | 41.8 | 1.08 | 0.26 |   |   |
| 2026-11-25 | Wed | 51.3 | 24.8 | 6.65 | 6.84 | 1.51 | 36.9 | 0.94 | 0.22 |   |   |
| 2026-11-26 | Thu | 4.2 | 2.0 | 0.54 | 0.56 | 0.58 | 13.1 | 0.31 | 0.05 |   | Thanksgiving |
| 2026-11-27 | Fri | 38.5 | 18.6 | 5.04 | 5.04 | 1.26 | 30.4 | 0.77 | 0.18 |   |   |
| 2026-11-28 | Sat | 41.7 | 20.4 | 5.49 | 5.6 | 1.33 | 32.1 | 0.82 | 0.19 |   |   |
| 2026-11-29 | Sun | 33.9 | 16.9 | 4.43 | 4.62 | 1.18 | 28.3 | 0.71 | 0.16 |   |   |
| 2026-11-30 | Mon | 71 | 36 | 9.4 | 14.2 | 1.9 | 46 | 1.2 | 0.3 | 5.2 | Month-end |
| 2026-12-01 | Tue | 69.6 | 34.7 | 9.08 | 9.31 | 1.89 | 46.5 | 1.2 | 0.29 |   |   |
| 2026-12-02 | Wed | 66.2 | 32.6 | 8.67 | 8.82 | 1.81 | 44.6 | 1.15 | 0.28 |   |   |
| 2026-12-03 | Thu | 64.0 | 31.3 | 8.32 | 8.57 | 1.77 | 43.4 | 1.12 | 0.27 |   |   |
| 2026-12-04 | Fri | 61.5 | 30.0 | 8.15 | 8.2 | 1.72 | 42.1 | 1.08 | 0.26 |   |   |
| 2026-12-05 | Sat | 37.8 | 18.9 | 4.91 | 5.05 | 1.25 | 30.3 | 0.77 | 0.18 |   |   |
| 2026-12-06 | Sun | 29.4 | 14.2 | 3.89 | 3.93 | 1.08 | 25.8 | 0.65 | 0.14 |   |   |
| 2026-12-07 | Mon | 75.3 | 37.6 | 9.7 | 9.91 | 2.0 | 49.4 | 1.28 | 0.31 |   |   |
| 2026-12-08 | Tue | 74.1 | 36.2 | 9.62 | 9.84 | 1.97 | 48.5 | 1.25 | 0.3 |   |   |
| 2026-12-09 | Wed | 70.8 | 34.4 | 9.04 | 9.35 | 1.9 | 46.8 | 1.21 | 0.29 |   |   |
| 2026-12-10 | Thu | 68.9 | 33.1 | 8.92 | 9.01 | 1.86 | 45.7 | 1.18 | 0.28 |   |   |
| 2026-12-11 | Fri | 66.0 | 31.8 | 8.73 | 8.77 | 1.8 | 44.3 | 1.14 | 0.27 |   |   |
| 2026-12-12 | Sat | 42.6 | 20.8 | 5.48 | 5.62 | 1.34 | 32.6 | 0.83 | 0.19 |   |   |
| 2026-12-13 | Sun | 34.1 | 16.6 | 4.39 | 4.49 | 1.17 | 28.2 | 0.71 | 0.16 |   |   |
| 2026-12-14 | Mon | 79.2 | 41.2 | 10.6 | 10.8 | 2.1 | 52 | 1.35 | 0.33 |   |   |
| 2026-12-15 | Tue | 83.1 | 38.4 | 10.5 | 10.9 | 2.1 | 52 | 1.35 | 0.33 |   |   |
| 2026-12-16 | Wed | 78.4 | 37.3 | 10.2 | 10.51 | 2.04 | 50.3 | 1.3 | 0.32 |   |   |
| 2026-12-17 | Thu | 75.5 | 35.8 | 9.87 | 9.96 | 1.98 | 48.8 | 1.26 | 0.31 |   |   |
| 2026-12-18 | Fri | 71.2 | 33.7 | 9.02 | 9.46 | 1.9 | 46.7 | 1.2 | 0.29 |   |   |
| 2026-12-19 | Sat | 48.8 | 23.5 | 6.48 | 6.51 | 1.46 | 35.6 | 0.91 | 0.21 |   |   |
| 2026-12-20 | Sun | 39.0 | 18.7 | 5.06 | 5.16 | 1.27 | 30.6 | 0.78 | 0.18 |   |   |
| 2026-12-21 | Mon | 76.6 | 37.0 | 10.03 | 10.17 | 2.01 | 49.6 | 1.28 | 0.31 |   |   |
| 2026-12-22 | Tue | 73.9 | 35.1 | 9.42 | 9.85 | 1.95 | 48.1 | 1.24 | 0.3 |   |   |
| 2026-12-23 | Wed | 58.7 | 27.5 | 7.55 | 7.77 | 1.65 | 40.3 | 1.03 | 0.25 |   |   |
| 2026-12-24 | Thu | 27.3 | 13.0 | 3.57 | 3.6 | 1.04 | 24.7 | 0.62 | 0.14 |   | Early close |
| 2026-12-25 | Fri | 1.1 | 0.5 | 0.14 | 0.14 | 0.52 | 11.5 | 0.26 | 0.04 |   | Christmas Day |
| 2026-12-26 | Sat | 19.6 | 9.3 | 2.5 | 2.62 | 0.88 | 20.8 | 0.51 | 0.11 |   |   |
| 2026-12-27 | Sun | 17.2 | 8.2 | 2.2 | 2.27 | 0.84 | 19.6 | 0.48 | 0.1 |   |   |
| 2026-12-28 | Mon | 52.5 | 25.6 | 6.93 | 6.95 | 1.54 | 37.6 | 0.96 | 0.23 |   |   |
| 2026-12-29 | Tue | 50.1 | 24.3 | 6.56 | 6.68 | 1.49 | 36.3 | 0.93 | 0.22 |   |   |
| 2026-12-30 | Wed | 48.0 | 23.1 | 6.16 | 6.42 | 1.45 | 35.2 | 0.9 | 0.21 |   |   |
| 2026-12-31 | Thu | 37.6 | 18.2 | 4.87 | 12.6 | 1.24 | 30.0 | 0.76 | 0.17 | 5.9 | Month-end and year-end |
| 2027-01-01 | Fri | 2.4 | 1.1 | 0.31 | 0.31 | 0.55 | 12.2 | 0.28 | 0.05 |   | New Year's Day |
| 2027-01-02 | Sat | 19.9 | 9.6 | 2.6 | 2.61 | 0.89 | 21.0 | 0.52 | 0.11 |   |   |
| 2027-01-03 | Sun | 14.8 | 7.0 | 1.92 | 1.96 | 0.79 | 18.4 | 0.45 | 0.09 |   |   |
