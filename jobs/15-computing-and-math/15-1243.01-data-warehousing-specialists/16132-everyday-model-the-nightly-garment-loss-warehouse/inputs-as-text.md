# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PM-03\_Plant\_Production\_process\_model.pdf

[Open the file](inputs/PM-03_Plant_Production_process_model.pdf) · PDF, 38 KB

```
--- page 1 of 2 ---
PM-03 Plant Production
Overview
Hiawatha Linen & Uniform, Data Warehouse. Rev B, Oct 3, 2025. D. Berry
Page 1 of 2
Source
LND
STG
DW
MART
Out
WASH-DB
LOAD_HDR
LND
PlantLoad
STG
PlantLoad
DW
FactPlantProduction
MART
PlantDaily
Plant scorecard
3 PDFs, email
P310
Source
P330
Clean and conform
P350
Load fact
P370
Build mart
P380
Email scorecard
P301 wait
Plants closed?
cutoff 04:00
DW
DimItem (P152)
P570
Mart route profit
Runs nightly, Monday to Friday. Planned 00:42 to 01:08. Scorecard is due at 05:00.
Dashed outline: belongs to another subject area. Dashed arrow: order only.

--- page 2 of 2 ---
PM-03 Plant Production
Detail: sourcing, transformation and load, extraction
Hiawatha Linen & Uniform, Data Warehouse. Rev B, Oct 3, 2025. D. Berry
Page 2 of 2
Sourcing
Transformation and load
Extraction
P301 wait
Plants closed?
cutoff 04:00
P310 SRC PLANT PRODUCTION
S2, watermark LOAD_ID
yes, or cutoff
LND.PlantLoad
kept 30 days
etl.Watermark
moved only when P310 succeeds
P330 STG PLANT PRODUCTION
T1
Drop test loads (999)
Duluth kg to lb
Plant and shift keys
STG.PlantLoad
P350 FACT PLANT PROD.
L3
Delete batch rows, insert
Grain: one wash load
DW.FactPlant
Production
P370 MART PLANT DAILY
L6
Rebuild current month
DW.DimItem (P152)
P570 route profit
MART.PlantDaily
P380 EXT PLANT SCORECARD
X2, due 05:00
Plant closed
tonight?
Scorecard PDF
emailed to plant manager
yes
No scorecard
night crew emails the plant
no
```

## PM-03\_Plant\_Production\_process\_workbook.xlsx

[Open the file](inputs/PM-03_Plant_Production_process_workbook.xlsx) · Excel workbook, 9 KB

**Sheet: Processes**

| PM-03 Plant Production: processes |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Rev B, Oct 3, 2025. D. Berry |   |   |   |   |   |   |   |   |   |
| Process | Name | Stage | What it does | Reads | Writes | Pattern | Key / watermark | Runs | Minutes |
| P301 | WAIT PLANT PRODUCTION CLOSE | Control | Polls WASH-DB for the close row of each plant. | WASH.SHIFT\_CLOSE | - | Wait | Business date | Nightly | - |
| P310 | SRC PLANT PRODUCTION | Source | Pulls wash loads closed since last run from the washer controllers' database. | WASH.LOAD\_HDR | LND.PlantLoad | S2 | LOAD\_ID | Nightly | 4 |
| P330 | STG PLANT PRODUCTION | Stage | Drops test loads (CUST\_GROUP 999), converts kg to lb for Duluth, sets plant and shift keys. | LND.PlantLoad | STG.PlantLoad | T1 | LOAD\_ID | Nightly | 5 |
| P350 | FACT PLANT PRODUCTION | Load | Deletes this batch's rows if any, then inserts. One row per wash load. | STG.PlantLoad, DimPlant, DimItem | DW.FactPlantProduction | L3 | batch\_id | Nightly | 6 |
| P370 | MART PLANT DAILY | Mart | Rebuilds pounds, loads and rewash % by plant, shift and day for the current month. | DW.FactPlantProduction | MART.PlantDaily | L6 | Month | Nightly | 8 |
| P380 | EXT PLANT SCORECARD | Extract | One-page scorecard per plant, emailed to plant managers. | MART.PlantDaily | Email, 3 PDFs | X2 | - | Nightly | 3 |

**Sheet: Dependencies**

| PM-03 Plant Production: dependencies |   |   |   |
|---|---|---|---|
| Process | Waits for | Kind | Why |
| P310 | P301 | Outside event | Second-shift loads are not complete until Duluth closes. |
| P330 | P310 | Inside PM-03 | Needs landed loads. |
| P350 | P330 | Inside PM-03 | Needs keyed loads. |
| P350 | P152 | Other subject area (PM-01) | Looks up DimItem. |
| P370 | P350 | Inside PM-03 | Rebuild reads tonight's rows. |
| P380 | P370 | Inside PM-03 | Scorecard is printed from the mart. |
| P570 (PM-05) | P350 | Other subject area reads us | Route profit allocates plant cost from this fact. |

**Sheet: Schedule**

| PM-03 Plant Production: schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Planned on the night of Aug 29, 2025 (slowest of the last 20). |   |   |   |   |   |   |
| Process | Can start when | Planned start | Planned finish | Slots in use, with this one | Deadline | Margin (h:mm) |
| P301 | Batch opens | 22:00 | 00:42 | - |   |   |
| P310 | P301 releases | 00:42 | 00:46 | 2 |   |   |
| P330 | P310 done | 00:46 | 00:51 | 2 |   |   |
| P350 | P330 and P152 done | 00:51 | 00:57 | 2 |   |   |
| P370 | P350 done | 00:57 | 01:05 | 2 |   |   |
| P380 | P370 done | 01:05 | 01:08 | 2 | 05:00 | 3:52 |

**Sheet: Late data and restart**

| PM-03 Plant Production: late data and restart |   |   |   |   |   |
|---|---|---|---|---|---|
| Cutoff: 05:00 less 30 min less 26 min (P310 to P380) = 04:04, set at 04:00. |   |   |   |   |   |
| What happens | Process | Cutoff | What the batch does | Who is told | How it is put right |
| A plant has not closed | P301 | 04:00 | Goes on with the plants that have closed. Scorecard for the missing plant is not sent. | Plant manager, Vernon Morris | Next night's LOAD\_ID watermark picks up the missed loads; P370 rebuilds the month. |
| P310 fails part way | P310 | - | Stops PM-03 only. Watermark is not moved. | Vernon Morris | Rerun P310. Landing for the batch is cleared first. |
| P330, P350 or P370 fails | P330-P370 | - | Later PM-03 processes and P570 hold. | Vernon Morris, Sanjay Morrison | Rerun from the failed process. P350 deletes its own batch rows before inserting. |
| Scorecard email fails | P380 | - | Nothing else waits on it. | Vernon Morris | Rerun P380. |

## dw\_nightly\_run\_log.csv

[Open the file](inputs/dw_nightly_run_log.csv) · CSV table, 47 KB

| batch\_id | business\_date | process\_id | process\_name | start\_ts | end\_ts | duration\_min | status | rows\_written |
|---|---|---|---|---|---|---|---|---|
| 4411 | 2026-01-19 | P101 | WAIT RAS DAY-END | 2026-01-19 22:00:00 | 2026-01-19 22:27:35 | 27.6 | SUCCESS | 0 |
| 4411 | 2026-01-19 | P301 | WAIT PLANT PRODUCTION CLOSE | 2026-01-19 22:00:00 | 2026-01-20 00:38:43 | 158.7 | SUCCESS | 0 |
| 4411 | 2026-01-19 | P112 | SRC RAS ITEM | 2026-01-19 22:27:42 | 2026-01-19 22:30:36 | 2.9 | SUCCESS | 4889 |
| 4411 | 2026-01-19 | P210 | SRC RAS INVOICE LINE | 2026-01-19 22:27:43 | 2026-01-19 22:48:40 | 20.9 | SUCCESS | 20060 |
| 4411 | 2026-01-19 | P110 | SRC RAS CUSTOMER | 2026-01-19 22:27:45 | 2026-01-19 22:31:56 | 4.2 | SUCCESS | 9841 |
| 4411 | 2026-01-19 | P111 | SRC RAS ROUTE | 2026-01-19 22:27:46 | 2026-01-19 22:29:47 | 2.0 | SUCCESS | 64 |
| 4411 | 2026-01-19 | P211 | SRC RAS AR OPEN ITEM | 2026-01-19 22:29:52 | 2026-01-19 22:39:59 | 10.1 | SUCCESS | 39429 |
| 4411 | 2026-01-19 | P151 | DIM ROUTE | 2026-01-19 22:30:45 | 2026-01-19 22:34:38 | 3.9 | SUCCESS | 3 |
| 4411 | 2026-01-19 | P150 | DIM CUSTOMER | 2026-01-19 22:32:02 | 2026-01-19 22:39:47 | 7.8 | SUCCESS | 148 |
| 4411 | 2026-01-19 | P152 | DIM ITEM | 2026-01-19 22:34:46 | 2026-01-19 22:40:25 | 5.7 | SUCCESS | 22 |
| 4411 | 2026-01-19 | P251 | FACT AR BALANCE | 2026-01-19 22:40:02 | 2026-01-19 22:56:48 | 16.8 | SUCCESS | 39429 |
| 4411 | 2026-01-19 | P230 | STG INVOICE LINE | 2026-01-19 22:48:46 | 2026-01-19 23:02:54 | 14.1 | SUCCESS | 20054 |
| 4411 | 2026-01-19 | P410 | SRC GP GENERAL LEDGER | 2026-01-19 23:00:04 | 2026-01-19 23:11:20 | 11.3 | SUCCESS | 7321 |
| 4411 | 2026-01-19 | P250 | FACT INVOICE LINE | 2026-01-19 23:02:57 | 2026-01-19 23:45:39 | 42.7 | SUCCESS | 20054 |
| 4411 | 2026-01-19 | P450 | FACT GL | 2026-01-19 23:11:25 | 2026-01-19 23:33:09 | 21.7 | SUCCESS | 7321 |
| 4411 | 2026-01-19 | P470 | MART FINANCE | 2026-01-19 23:33:16 | 2026-01-19 23:51:50 | 18.6 | SUCCESS | 18680 |
| 4411 | 2026-01-19 | P270 | MART SALES | 2026-01-19 23:45:43 | 2026-01-20 00:10:25 | 24.7 | SUCCESS | 52832 |
| 4411 | 2026-01-19 | P310 | SRC PLANT PRODUCTION | 2026-01-20 00:38:50 | 2026-01-20 00:42:55 | 4.1 | SUCCESS | 2335 |
| 4411 | 2026-01-19 | P330 | STG PLANT PRODUCTION | 2026-01-20 00:43:00 | 2026-01-20 00:47:48 | 4.8 | SUCCESS | 2318 |
| 4411 | 2026-01-19 | P350 | FACT PLANT PRODUCTION | 2026-01-20 00:47:52 | 2026-01-20 00:52:48 | 4.9 | SUCCESS | 2318 |
| 4411 | 2026-01-19 | P370 | MART PLANT DAILY | 2026-01-20 00:52:52 | 2026-01-20 01:00:03 | 7.2 | SUCCESS | 192 |
| 4411 | 2026-01-19 | P570 | MART ROUTE PROFIT | 2026-01-20 00:52:55 | 2026-01-20 01:39:30 | 46.6 | SUCCESS | 23473 |
| 4411 | 2026-01-19 | P380 | EXT PLANT SCORECARD | 2026-01-20 01:00:11 | 2026-01-20 01:03:13 | 3.0 | SUCCESS | 3 |
| 4411 | 2026-01-19 | P990 | POWER BI REFRESH | 2026-01-20 01:39:36 | 2026-01-20 02:46:24 | 66.8 | SUCCESS | 0 |
| 4411 | 2026-01-19 | P999 | BATCH CLOSE | 2026-01-20 02:46:30 | 2026-01-20 02:47:32 | 1.0 | SUCCESS | 0 |
| 4412 | 2026-01-20 | P101 | WAIT RAS DAY-END | 2026-01-20 22:00:00 | 2026-01-20 22:14:57 | 15.0 | SUCCESS | 0 |
| 4412 | 2026-01-20 | P301 | WAIT PLANT PRODUCTION CLOSE | 2026-01-20 22:00:00 | 2026-01-21 00:41:15 | 161.3 | SUCCESS | 0 |
| 4412 | 2026-01-20 | P110 | SRC RAS CUSTOMER | 2026-01-20 22:15:02 | 2026-01-20 22:18:36 | 3.6 | SUCCESS | 9251 |
| 4412 | 2026-01-20 | P112 | SRC RAS ITEM | 2026-01-20 22:15:02 | 2026-01-20 22:18:10 | 3.1 | SUCCESS | 4854 |
| 4412 | 2026-01-20 | P111 | SRC RAS ROUTE | 2026-01-20 22:15:03 | 2026-01-20 22:17:05 | 2.0 | SUCCESS | 64 |
| 4412 | 2026-01-20 | P210 | SRC RAS INVOICE LINE | 2026-01-20 22:15:03 | 2026-01-20 22:38:48 | 23.8 | SUCCESS | 19862 |
| 4412 | 2026-01-20 | P211 | SRC RAS AR OPEN ITEM | 2026-01-20 22:17:10 | 2026-01-20 22:28:17 | 11.1 | SUCCESS | 44532 |
| 4412 | 2026-01-20 | P151 | DIM ROUTE | 2026-01-20 22:18:16 | 2026-01-20 22:22:48 | 4.5 | SUCCESS | 3 |
| 4412 | 2026-01-20 | P150 | DIM CUSTOMER | 2026-01-20 22:18:46 | 2026-01-20 22:27:21 | 8.6 | SUCCESS | 138 |
| 4412 | 2026-01-20 | P152 | DIM ITEM | 2026-01-20 22:22:56 | 2026-01-20 22:28:26 | 5.5 | SUCCESS | 22 |
| 4412 | 2026-01-20 | P251 | FACT AR BALANCE | 2026-01-20 22:28:24 | 2026-01-20 22:46:39 | 18.2 | SUCCESS | 44532 |
| 4412 | 2026-01-20 | P230 | STG INVOICE LINE | 2026-01-20 22:38:52 | 2026-01-20 22:51:35 | 12.7 | SUCCESS | 19832 |
| 4412 | 2026-01-20 | P250 | FACT INVOICE LINE | 2026-01-20 22:51:40 | 2026-01-20 23:33:55 | 42.2 | SUCCESS | 19832 |
| 4412 | 2026-01-20 | P410 | SRC GP GENERAL LEDGER | 2026-01-20 23:00:04 | 2026-01-20 23:12:04 | 12.0 | SUCCESS | 6694 |
| 4412 | 2026-01-20 | P450 | FACT GL | 2026-01-20 23:12:08 | 2026-01-20 23:34:18 | 22.2 | SUCCESS | 6694 |
| 4412 | 2026-01-20 | P270 | MART SALES | 2026-01-20 23:34:00 | 2026-01-20 23:57:07 | 23.1 | SUCCESS | 49157 |
| 4412 | 2026-01-20 | P470 | MART FINANCE | 2026-01-20 23:34:22 | 2026-01-20 23:50:15 | 15.9 | SUCCESS | 19212 |
| 4412 | 2026-01-20 | P310 | SRC PLANT PRODUCTION | 2026-01-21 00:41:22 | 2026-01-21 00:45:22 | 4.0 | SUCCESS | 2130 |
| 4412 | 2026-01-20 | P330 | STG PLANT PRODUCTION | 2026-01-21 00:45:27 | 2026-01-21 00:51:07 | 5.7 | SUCCESS | 2128 |
| 4412 | 2026-01-20 | P350 | FACT PLANT PRODUCTION | 2026-01-21 00:51:12 | 2026-01-21 00:56:37 | 5.4 | SUCCESS | 2128 |
| 4412 | 2026-01-20 | P370 | MART PLANT DAILY | 2026-01-21 00:56:43 | 2026-01-21 01:04:05 | 7.4 | SUCCESS | 175 |
| 4412 | 2026-01-20 | P570 | MART ROUTE PROFIT | 2026-01-21 00:56:45 | 2026-01-21 01:43:45 | 47.0 | SUCCESS | 24049 |
| 4412 | 2026-01-20 | P380 | EXT PLANT SCORECARD | 2026-01-21 01:04:10 | 2026-01-21 01:07:18 | 3.1 | SUCCESS | 3 |
| 4412 | 2026-01-20 | P990 | POWER BI REFRESH | 2026-01-21 01:43:51 | 2026-01-21 02:50:08 | 66.3 | SUCCESS | 0 |
| 4412 | 2026-01-20 | P999 | BATCH CLOSE | 2026-01-21 02:50:15 | 2026-01-21 02:51:17 | 1.0 | SUCCESS | 0 |
| 4413 | 2026-01-21 | P101 | WAIT RAS DAY-END | 2026-01-21 22:00:00 | 2026-01-21 22:17:17 | 17.3 | SUCCESS | 0 |
| 4413 | 2026-01-21 | P301 | WAIT PLANT PRODUCTION CLOSE | 2026-01-21 22:00:00 | 2026-01-22 00:33:44 | 153.7 | SUCCESS | 0 |
| 4413 | 2026-01-21 | P111 | SRC RAS ROUTE | 2026-01-21 22:17:22 | 2026-01-21 22:19:21 | 2.0 | SUCCESS | 64 |
| 4413 | 2026-01-21 | P112 | SRC RAS ITEM | 2026-01-21 22:17:23 | 2026-01-21 22:20:48 | 3.4 | SUCCESS | 5478 |
| 4413 | 2026-01-21 | P110 | SRC RAS CUSTOMER | 2026-01-21 22:17:24 | 2026-01-21 22:21:08 | 3.7 | SUCCESS | 10295 |
| 4413 | 2026-01-21 | P210 | SRC RAS INVOICE LINE | 2026-01-21 22:17:26 | 2026-01-21 22:42:38 | 25.2 | SUCCESS | 19734 |
| 4413 | 2026-01-21 | P211 | SRC RAS AR OPEN ITEM | 2026-01-21 22:19:31 | 2026-01-21 22:28:31 | 9.0 | SUCCESS | 42836 |
| 4413 | 2026-01-21 | P151 | DIM ROUTE | 2026-01-21 22:20:52 | 2026-01-21 22:25:25 | 4.5 | SUCCESS | 3 |
| 4413 | 2026-01-21 | P150 | DIM CUSTOMER | 2026-01-21 22:21:16 | 2026-01-21 22:28:42 | 7.4 | SUCCESS | 130 |

… (442 more rows in the original file)

## garment\_loss\_session\_notes\_2026-02-10.docx

[Open the file](inputs/garment_loss_session_notes_2026-02-10.docx) · Word document, 38 KB

#### Garment loss: working session notes

Tuesday, February 10, 2026, 1:00-2:40 pm, Como Ave conference room. Notes: Yolanda Luna.

There: Yolanda (route operations), Albert Bennett (plant systems), Andrea George (textile inventory), Jason King (billing), Patricia Rodriguez (customer service), Sanjay Morrison and Elijah Ray (IT). Vernon Morris joined for the handheld part.

##### What we want out of it

| **What**               | **For**                         | **When**                                                                | **Detail**                                                                                                                                                                 |
|------------------------|---------------------------------|-------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Route exception list   | Route supervisors, three depots | In their inbox by 4:45 am every route day. Trucks start leaving at 5:30 | One PDF per depot. For each route going out that day, by stop: garments missing, with wearer name and days out, and anything we shorted the customer on at their last stop |
| Loss charge file       | RAS billing (Jason)             | Weekly. In the import folder before the Friday 4:15 am import           | Garments that became lost, and credits for ones that turned up. Sanjay has the layout                                                                                      |
| Garment Loss dashboard | Patricia's account reps, Andrea | Ready when they log in at 7:00 am, every weekday                        | Power BI. Missing, lost, charged and found by customer by week (Sunday-Saturday), drill to wearer                                                                          |

##### How it works on the floor

- A garment gets read three times a trip: load-out onto the truck, soil-in when it comes back, clean-out after the wash. One trip is load-out to the next soil-in.

- The clock starts on the route date, if the driver's stop says delivered or partial. If the stop was skipped or refused the garment never left the truck, so no clock.

- If the handheld has not synced yet, assume it was delivered. Fix it when the stop comes in.

- Any soil-in read stops the clock.

##### Missing, lost, charged, found

- Missing: 21 days out with no soil-in. Same for everybody.

- Lost: number of days depends on account class. Andrea's sheet has them. Use whatever is in force on the Thursday we make the file.

- Wearers on hold (seasonal people, leave) stay off the route list and off the charge file. They still count on the dashboard.

- Loss protection customers are never charged but Patricia wants to see them.

- A garment is charged once per trip. If RAS rejects the line it can go again the next week.

- Found: a garment we charged for that gets a soil-in read within 90 days. Credit goes in the next weekly file.

##### When a plant file doesn't show up

- Duluth went dark the night of February 3 and the file came by hand mid-morning. Will happen again.

- Yolanda: send the route list anyway, with a line across the top saying which plant is missing. A list with a hole in it beats no list.

- Jason: do not send the charge file if any plant is missing that Thursday. Not billing somebody for a shirt that is sitting in a cart in Duluth. Skip it and let it all go the next Thursday.

- Patricia: dashboard should still refresh, just show which plant is missing.

- When the late file does come in, the missing and lost counts for the days it covers should correct themselves. Same for handhelds that sync late. Charges already sent are not reopened, that is what the found credit is for.

##### Other

- Elijah has the tables built in dev (script attached to his email). Nobody expects those to change.

- First-time load of old scans: Sanjay will work that out on his own after the nightly side is agreed. Not part of this.

- Garments with a tag RAS doesn't know yet: Albert says about 0.4% of reads, usually new garments tagged a day or two before they are keyed in.

- Go-live target is the week of March 23.

## garment\_loss\_source\_profile.xlsx

[Open the file](inputs/garment_loss_source_profile.xlsx) · Excel workbook, 19 KB

**Sheet: Systems**

| Garment Loss source profile |   |   |   |   |
|---|---|---|---|---|
| Sanjay Morrison, profiled Feb 3-16, 2026 against production. Pull times measured on DW-ETL01, single package. |   |   |   |   |
| System | What it is | Reached by | When it can be read | Who looks after it |
| RAS | Route Accounting System: customers, wearers, garments, routes, invoices. SQL Server 2017 on RAS-DB01. | OLE DB, read-only login svc\_dw | Not during day-end close (starts 21:30). Readable again when day-end posts its finish row; P101 already waits for that. | Jason King (billing side), Elijah Ray (database) |
| TagTrack | RFID portals in the three plants: soil dock, clean sortation, load-out dock. | SFTP sftp01:/tagtrack/out/. One CSV per plant per business date plus an .ok file holding the row count. | Plant controller uploads after last shift. The .ok is written last, so the CSV is complete once .ok exists. Files stay 90 days. See 'RFID arrivals'. | Albert Bennett |
| StopMate | Driver handhelds: stops and stop lines. Vendor-hosted. | REST API, JSON, 200 records a page, 30 calls a minute. Filters: synced\_after, route\_date. | Any time except 00:00-00:30 nightly (vendor maintenance). Handhelds sync at the dock, nearly all by 20:00. See 'Handheld sync lag'. | Vernon Morris |
| Loss policy sheet | Days to lost and charge rule by account class. One small workbook Andrea keeps. | \\\\hlu-fs02\\textile\\loss\_policy.xlsx | Any time. Changes a few times a year. | Andrea George |

**Sheet: Objects**

| Objects needed for garment loss |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| System | Object | Rows now | Rows changed or added per night | Key | Change stamp | Deletes | Pull time, everything (h:mm:ss) | Pull time, one night's changes (h:mm:ss) | Already landed in the warehouse? | Notes |
| RAS | CUSTOMER | 9712 | 140 | CUST\_NO | CHG\_TS | No | 0:04:00 |   | Yes, P110 (loads DimCustomer in P150) | Includes ACCT\_CLASS, which the loss policy keys on. |
| RAS | ROUTE | 64 | 3 | ROUTE\_NO | CHG\_TS | No | 0:02:00 |   | Yes, P111 (loads DimRoute in P151) | 54 active. |
| RAS | WEARER | 21406 | not known | WEARER\_NO | None | Yes, hard deletes | 0:01:40 |   | No | STATUS A active, H hold, T terminated. Service reps delete wearers outright when an account is cleaned up. About 17,000 active. |
| RAS | GARMENT | 412380 | 3900 | GARMENT\_ID | CHG\_TS | No, retired by status | 0:11:20 | 0:01:30 | No | CHG\_TS is reliable for assignment, status and size. The bulk retag utility does not touch it; every tag change, bulk or single, goes to GARMENT\_TAG\_XREF. About 186,000 in circulation. |
| RAS | GARMENT\_TAG\_XREF | 498117 | 210 | XREF\_ID (identity) | XREF\_ID, insert only | No | 0:05:30 | 0:00:30 | No | Tag to garment with EFF\_TS. A garment can have had several tags. Latest EFF\_TS wins. |
| RAS | STOP\_SCHED | 6218 | not known | CUST\_NO, ROUTE\_NO, DAY\_OF\_WEEK | None | Overwritten in place | 0:00:40 |   | No | Which customers are on which route on which weekday, with stop order. |
| RAS | LR\_IMPORT\_LOG | 8846 | 0-400, Fridays only | LOG\_ID (identity) | LOG\_ID, insert only | No | 0:00:20 | 0:00:20 | No | One row per garment in each loss charge file: accepted or rejected, with reject reason. Written straight after the Friday import. |
| TagTrack | RFID\_&lt;plant&gt;\_&lt;yyyymmdd&gt;.csv | - | about 66,000 over three files | none (see note) | File name / .ok | - |   | 0:01:30 per file | No | Portals read the same tag several times as a cart rolls through. Same tag, same read point, within 10 minutes is one read; keep the first. About 23% of lines go that way. Readers buffer when the network is down, so a file can hold reads up to 3 days older than its date. |
| StopMate | /stops | - | 1240 | stop\_id | synced\_at, delivered\_at | No | - | 0:00:50 | No | status D delivered, P partial, S skipped, R refused. A driver can correct a stop later; it comes back with the same stop\_id and a new synced\_at. |
| StopMate | /stop-lines | - | 8700 | stop\_id, line\_no | synced\_at | No | - | 0:02:10 | No | qty\_expected, qty\_delivered, qty\_picked\_up. Pulled for the same synced\_after as /stops. |
| Loss policy sheet | Policy | 7 | - | ACCT\_CLASS | None | - | 0:00:20 |   | No | Contents on 'Loss policy' tab. |

**Sheet: RFID arrivals**

| RFID file arrivals, batch nights Jan 19 - Feb 13, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| MPL Minneapolis, STC St. Cloud, DUL Duluth. Duluth runs a second shift to 00:30. |   |   |   |   |   |   |
| Business date | Plant | File | .ok written | Rows in file | Row count in .ok | Albert's note |
| 2026-01-19 | MPL | RFID\_MPL\_20260119.csv | 2026-01-19 23:38 | 34501 | 34501 |   |
| 2026-01-19 | STC | RFID\_STC\_20260119.csv | 2026-01-19 23:25 | 14495 | 14495 |   |
| 2026-01-19 | DUL | RFID\_DUL\_20260119.csv | 2026-01-20 01:34 | 18518 | 18518 |   |
| 2026-01-20 | MPL | RFID\_MPL\_20260120.csv | 2026-01-20 23:27 | 32078 | 32078 |   |
| 2026-01-20 | STC | RFID\_STC\_20260120.csv | 2026-01-20 23:13 | 14744 | 14744 |   |
| 2026-01-20 | DUL | RFID\_DUL\_20260120.csv | 2026-01-21 00:59 | 18865 | 18865 |   |
| 2026-01-21 | MPL | RFID\_MPL\_20260121.csv | 2026-01-21 23:19 | 33873 | 33873 |   |
| 2026-01-21 | STC | RFID\_STC\_20260121.csv | 2026-01-21 23:10 | 14073 | 14073 |   |
| 2026-01-21 | DUL | RFID\_DUL\_20260121.csv | 2026-01-22 01:04 | 16948 | 16948 |   |
| 2026-01-22 | MPL | RFID\_MPL\_20260122.csv | 2026-01-22 23:44 | 33100 | 33100 |   |
| 2026-01-22 | STC | RFID\_STC\_20260122.csv | 2026-01-22 22:54 | 14446 | 14446 |   |
| 2026-01-22 | DUL | RFID\_DUL\_20260122.csv | 2026-01-23 01:47 | 18641 | 18641 |   |
| 2026-01-23 | MPL | RFID\_MPL\_20260123.csv | 2026-01-23 23:14 | 34479 | 34479 |   |
| 2026-01-23 | STC | RFID\_STC\_20260123.csv | 2026-01-23 23:22 | 13162 | 13162 |   |
| 2026-01-23 | DUL | RFID\_DUL\_20260123.csv | 2026-01-24 01:04 | 17372 | 17372 |   |
| 2026-01-26 | MPL | RFID\_MPL\_20260126.csv | 2026-01-26 23:43 | 35968 | 35968 |   |
| 2026-01-26 | STC | RFID\_STC\_20260126.csv | 2026-01-26 23:26 | 13646 | 13646 |   |
| 2026-01-26 | DUL | RFID\_DUL\_20260126.csv | 2026-01-27 01:24 | 18084 | 18084 |   |
| 2026-01-27 | MPL | RFID\_MPL\_20260127.csv | 2026-01-27 23:45 | 32795 | 32795 |   |
| 2026-01-27 | STC | RFID\_STC\_20260127.csv | 2026-01-27 23:26 | 14320 | 14320 |   |
| 2026-01-27 | DUL | RFID\_DUL\_20260127.csv | 2026-01-28 01:07 | 18850 | 18850 |   |
| 2026-01-28 | MPL | RFID\_MPL\_20260128.csv | 2026-01-28 23:16 | 33433 | 33433 |   |
| 2026-01-28 | STC | RFID\_STC\_20260128.csv | 2026-01-28 22:50 | 13404 | 13404 |   |
| 2026-01-28 | DUL | RFID\_DUL\_20260128.csv | 2026-01-29 01:20 | 17570 | 17570 |   |
| 2026-01-29 | MPL | RFID\_MPL\_20260129.csv | 2026-01-29 23:35 | 31973 | 31973 |   |
| 2026-01-29 | STC | RFID\_STC\_20260129.csv | 2026-01-29 23:00 | 13727 | 13727 |   |
| 2026-01-29 | DUL | RFID\_DUL\_20260129.csv | 2026-01-30 01:15 | 18687 | 18687 |   |
| 2026-01-30 | MPL | RFID\_MPL\_20260130.csv | 2026-01-30 23:28 | 33248 | 33248 |   |
| 2026-01-30 | STC | RFID\_STC\_20260130.csv | 2026-01-30 22:50 | 14343 | 14343 |   |
| 2026-01-30 | DUL | RFID\_DUL\_20260130.csv | 2026-01-31 00:55 | 19026 | 19026 |   |
| 2026-02-02 | MPL | RFID\_MPL\_20260202.csv | 2026-02-02 23:42 | 35019 | 35019 |   |
| 2026-02-02 | STC | RFID\_STC\_20260202.csv | 2026-02-02 23:19 | 13190 | 13190 |   |
| 2026-02-02 | DUL | RFID\_DUL\_20260202.csv | 2026-02-03 01:19 | 17710 | 17710 |   |
| 2026-02-03 | MPL | RFID\_MPL\_20260203.csv | 2026-02-03 23:11 | 31997 | 31997 |   |
| 2026-02-03 | STC | RFID\_STC\_20260203.csv | 2026-02-03 23:26 | 13463 | 13463 |   |
| 2026-02-03 | DUL | RFID\_DUL\_20260203.csv | 2026-02-04 10:05 | 17344 | 17344 | Duluth internet down overnight. Uploaded by hand next morning. |
| 2026-02-04 | MPL | RFID\_MPL\_20260204.csv | 2026-02-04 23:45 | 35752 | 35752 |   |
| 2026-02-04 | STC | RFID\_STC\_20260204.csv | 2026-02-04 23:02 | 13738 | 13738 |   |
| 2026-02-04 | DUL | RFID\_DUL\_20260204.csv | 2026-02-05 01:28 | 18053 | 18053 |   |
| 2026-02-05 | MPL | RFID\_MPL\_20260205.csv | 2026-02-05 23:38 | 32400 | 32400 |   |
| 2026-02-05 | STC | RFID\_STC\_20260205.csv | 2026-02-05 23:22 | 14499 | 14499 |   |
| 2026-02-05 | DUL | RFID\_DUL\_20260205.csv | 2026-02-06 01:35 | 16999 | 16999 |   |
| 2026-02-06 | MPL | RFID\_MPL\_20260206.csv | 2026-02-06 23:22 | 32332 | 32332 |   |
| 2026-02-06 | STC | RFID\_STC\_20260206.csv | 2026-02-06 23:24 | 14186 | 14186 |   |
| 2026-02-06 | DUL | RFID\_DUL\_20260206.csv | 2026-02-07 01:34 | 17654 | 17654 |   |
| 2026-02-09 | MPL | RFID\_MPL\_20260209.csv | 2026-02-09 23:21 | 34184 | 34184 |   |
| 2026-02-09 | STC | RFID\_STC\_20260209.csv | 2026-02-09 22:55 | 13692 | 13692 |   |
| 2026-02-09 | DUL | RFID\_DUL\_20260209.csv | 2026-02-10 01:01 | 17088 | 17088 |   |
| 2026-02-10 | MPL | RFID\_MPL\_20260210.csv | 2026-02-10 23:47 | 34771 | 34771 |   |
| 2026-02-10 | STC | RFID\_STC\_20260210.csv | 2026-02-10 22:49 | 13431 | 13431 |   |
| 2026-02-10 | DUL | RFID\_DUL\_20260210.csv | 2026-02-11 01:17 | 19051 | 19051 |   |
| 2026-02-11 | MPL | RFID\_MPL\_20260211.csv | 2026-02-11 23:19 | 33616 | 33616 |   |
| 2026-02-11 | STC | RFID\_STC\_20260211.csv | 2026-02-11 23:21 | 15469 | 15469 | Soil dock reader offline Feb 9-10, 1,312 buffered reads in this file. |
| 2026-02-11 | DUL | RFID\_DUL\_20260211.csv | 2026-02-12 01:13 | 17904 | 17904 |   |
| 2026-02-12 | MPL | RFID\_MPL\_20260212.csv | 2026-02-12 23:44 | 32187 | 32187 |   |
| 2026-02-12 | STC | RFID\_STC\_20260212.csv | 2026-02-12 23:07 | 13214 | 13214 |   |
| 2026-02-12 | DUL | RFID\_DUL\_20260212.csv | 2026-02-13 01:00 | 18731 | 18731 |   |

… (3 more rows in the original file)

**Sheet: RFID sample**

| Lines pulled from RFID\_DUL\_20260210.csv |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| SI soil-in (garment back from the customer), CO clean-out (through the wash and sorted), LO load-out (onto the truck). Route, stop and route date are only on LO. Trucks are loaded the evening before, so ROUTE\_DATE is the next route day. |   |   |   |   |   |   |   |
| PLANT | READ\_POINT | PORTAL\_ID | TAG\_EPC | READ\_TS | ROUTE\_NO | STOP\_NO | ROUTE\_DATE |
| DUL | SI | DUL-SI-1 | E280689400005EEE65F53E94 | 2026-02-10 07:12:05 |   |   |   |
| DUL | SI | DUL-SI-1 | E28068940000521CE5021167 | 2026-02-10 07:12:14 |   |   |   |
| DUL | SI | DUL-SI-1 | E2806894000050EAE679F02E | 2026-02-10 07:12:17 |   |   |   |
| DUL | SI | DUL-SI-1 | E2806894000058D28A79023C | 2026-02-10 07:12:20 |   |   |   |
| DUL | SI | DUL-SI-1 | E28068940000539C200661FC | 2026-02-10 07:12:24 |   |   |   |
| DUL | SI | DUL-SI-1 | E280689400005CD268A29A0D | 2026-02-10 07:12:38 |   |   |   |
| DUL | SI | DUL-SI-1 | E280689400005347301EF56E | 2026-02-10 07:12:43 |   |   |   |
| DUL | SI | DUL-SI-1 | E28068940000564DC3CD6089 | 2026-02-10 07:12:44 |   |   |   |
| DUL | SI | DUL-SI-1 | E280689400005065C3146E80 | 2026-02-10 07:12:55 |   |   |   |
| DUL | SI | DUL-SI-1 | E280689400005A9C222670BB | 2026-02-10 07:13:08 |   |   |   |
| DUL | SI | DUL-SI-1 | E280689400005347301EF56E | 2026-02-10 07:13:09 |   |   |   |
| DUL | SI | DUL-SI-1 | E280689400005E4F4C549776 | 2026-02-10 07:13:14 |   |   |   |
| DUL | SI | DUL-SI-1 | E280689400005065C3146E80 | 2026-02-10 07:13:16 |   |   |   |
| DUL | SI | DUL-SI-1 | E28068940000556CF2D13318 | 2026-02-10 07:13:21 |   |   |   |
| DUL | SI | DUL-SI-1 | E2806894000057C8DF95247F | 2026-02-10 07:13:28 |   |   |   |
| DUL | SI | DUL-SI-1 | E2806894000052866028DE71 | 2026-02-10 07:13:38 |   |   |   |
| DUL | SI | DUL-SI-1 | E28068940000521CE5021167 | 2026-02-10 07:14:19 |   |   |   |
| DUL | SI | DUL-SI-1 | E280689400005EEE65F53E94 | 2026-02-10 07:14:44 |   |   |   |
| DUL | SI | DUL-SI-1 | E28068940000556CF2D13318 | 2026-02-10 07:14:53 |   |   |   |
| DUL | SI | DUL-SI-1 | E280689400005347301EF56E | 2026-02-10 07:15:13 |   |   |   |
| DUL | SI | DUL-SI-1 | E280689400005E4F4C549776 | 2026-02-10 07:15:15 |   |   |   |
| DUL | CO | DUL-CO-2 | E280689400005159B42B4EA4 | 2026-02-10 15:40:32 |   |   |   |
| DUL | CO | DUL-CO-2 | E28068940000510FB9102F29 | 2026-02-10 15:40:33 |   |   |   |
| DUL | CO | DUL-CO-2 | E280689400005A422EB14AB2 | 2026-02-10 15:40:36 |   |   |   |
| DUL | CO | DUL-CO-2 | E280689400005F2D0F0CC022 | 2026-02-10 15:40:42 |   |   |   |
| DUL | CO | DUL-CO-2 | E280689400005238DACEEE20 | 2026-02-10 15:40:49 |   |   |   |
| DUL | CO | DUL-CO-2 | E28068940000592F073FF80B | 2026-02-10 15:40:52 |   |   |   |
| DUL | CO | DUL-CO-2 | E28068940000592F073FF80B | 2026-02-10 15:40:54 |   |   |   |
| DUL | CO | DUL-CO-2 | E2806894000059465AEF7AC8 | 2026-02-10 15:40:58 |   |   |   |
| DUL | CO | DUL-CO-2 | E2806894000056D66C7A644F | 2026-02-10 15:41:05 |   |   |   |
| DUL | CO | DUL-CO-2 | E280689400005B12853EF86D | 2026-02-10 15:41:09 |   |   |   |
| DUL | CO | DUL-CO-2 | E280689400005CFAEA21818B | 2026-02-10 15:41:15 |   |   |   |
| DUL | CO | DUL-CO-2 | E280689400005904CE608741 | 2026-02-10 15:41:20 |   |   |   |
| DUL | CO | DUL-CO-2 | E2806894000053E3B266F850 | 2026-02-10 15:41:22 |   |   |   |
| DUL | LO | DUL-LO-1 | E280689400005F1578B5C72D | 2026-02-10 23:04:57 | D07 | 4 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E280689400005C4EE60CAEA6 | 2026-02-10 23:04:59 | D07 | 4 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E2806894000053367C29A80B | 2026-02-10 23:05:04 | D07 | 4 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E28068940000521EAD8F062D | 2026-02-10 23:05:11 | D07 | 4 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E28068940000515A4F4EF27E | 2026-02-10 23:05:13 | D07 | 4 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E2806894000059589C6948F6 | 2026-02-10 23:05:19 | D07 | 4 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E280689400005D30C01C3F25 | 2026-02-10 23:05:22 | D07 | 4 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E2806894000052EDC87FF4AD | 2026-02-10 23:05:23 | D07 | 5 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E280689400005FA36D084016 | 2026-02-10 23:05:29 | D07 | 5 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E2806894000054709AB7F3F3 | 2026-02-10 23:05:30 | D07 | 5 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E28068940000586D0CD56664 | 2026-02-10 23:05:33 | D07 | 5 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E2806894000057B5AA666347 | 2026-02-10 23:05:37 | D07 | 5 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E280689400005428C3DD46C0 | 2026-02-10 23:05:42 | D07 | 5 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E28068940000536BB3A62F30 | 2026-02-10 23:05:46 | D07 | 5 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E280689400005F1578B5C72D | 2026-02-10 23:05:50 | D07 | 4 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E2806894000059589C6948F6 | 2026-02-10 23:06:04 | D07 | 4 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E280689400005428C3DD46C0 | 2026-02-10 23:06:49 | D07 | 5 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E2806894000054709AB7F3F3 | 2026-02-10 23:06:57 | D07 | 5 | 2026-02-11 |
| DUL | LO | DUL-LO-1 | E28068940000586D0CD56664 | 2026-02-10 23:06:59 | D07 | 5 | 2026-02-11 |

**Sheet: Handheld sync lag**

| Calendar days from route date to synced\_at |   |   |
|---|---|---|
| All stops, route dates Nov 10, 2025 - Feb 6, 2026. Mostly handhelds left in the truck. |   |   |
| Stop synced | Stops | Share |
| Same day | 76214 | 0.9597 |
| 1 day later | 2461 | 0.031 |
| 2 days later | 512 | 0.0064 |
| 3 days later | 164 | 0.0021 |
| 4 days later | 49 | 0.0006 |
| 5 days later | 12 | 0.0002 |
| 6 days or more | 0 | 0 |
| Total | 79412 | 1 |

**Sheet: Loss policy**

| Copy of loss\_policy.xlsx as of Feb 6, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| ACCT\_CLASS | Description | Days to lost | Charge? | In force from | Remarks |
| HC | Healthcare | 28 | Y | 2025-07-01 | Was 35 |
| FP | Food processing | 35 | Y | 2024-01-01 |   |
| AU | Automotive | 42 | Y | 2024-01-01 |   |
| MF | Manufacturing | 42 | Y | 2024-01-01 |   |
| GV | Municipal and county | 56 | Y | 2024-09-01 | Contract term |
| LP | Loss protection program | 42 | N | 2025-01-01 | Customer pays weekly cover, never charged per garment. Still reported. |
| DF | Everyone else | 42 | Y | 2024-01-01 | Class blank in RAS = DF |

**Sheet: LR import layout**

| RAS loss/replacement import (job LRIMP) |   |   |   |
|---|---|---|---|
| Comma-separated, no header. LR\_CHARGE\_yyyymmdd.csv to \\\\ras-app01\\import\\LR\\. LRIMP runs Fridays at 04:15. If no file is there it ends quietly. RAS does the pricing and depreciation. |   |   |   |
| Pos | Field | Type | Notes |
| 1 | REC\_TYPE | char(1) | L = loss charge, F = found credit, T = trailer |
| 2 | FILE\_ID | char(8) | LR + year + ISO week, e.g. LR202609. RAS refuses a FILE\_ID it has already taken in. |
| 3 | CUST\_NO | int |   |
| 4 | WEARER\_NO | int |   |
| 5 | GARMENT\_ID | bigint |   |
| 6 | LAST\_OUT\_DATE | yyyymmdd | Route date of the last delivery |
| 7 | DAYS\_OUT | int | As of the Thursday. Blank on F |
| 8 | ORIG\_FILE\_ID | char(8) | F only: file the loss was charged on |
| T | REC\_COUNT | int | Trailer is T, FILE\_ID, REC\_COUNT |

## garment\_loss\_tables.sql

[Open the file](inputs/garment_loss_tables.sql) · SQL code, 8 KB

```
/* ------------------------------------------------------------------
   Garment Loss subject area (PM-07) - target tables
   Server DW-SQL01, database HLU_DW.  Deployed to DEV 2026-02-09.
   Author: Elijah Ray
   Existing and unchanged: DW.DimDate, DW.DimPlant, DW.DimCustomer (P150),
   DW.DimRoute (P151), and the shared etl.* tables.
   Landing (LND) and staging (STG) tables are left to the developer.
   ------------------------------------------------------------------ */

-- ===== Dimensions and reference =====================================

-- Current state only. Wearers deleted in RAS are kept here and flagged.
CREATE TABLE DW.DimWearer (
    WearerKey        int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    WearerNo         int           NOT NULL UNIQUE,
    CustomerKey      int           NOT NULL REFERENCES DW.DimCustomer(CustomerKey),
    WearerName       nvarchar(80)  NOT NULL,
    StatusCode       char(1)       NOT NULL,          -- A, H, T
    IsDeletedInRas   bit           NOT NULL DEFAULT 0,
    UpdatedBatchId   int           NOT NULL
);

-- Type 2 on WearerKey and StatusCode. TagEpc and Size are overwritten.
CREATE TABLE DW.DimGarment (
    GarmentKey       int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    GarmentId        bigint        NOT NULL,
    WearerKey        int           NOT NULL REFERENCES DW.DimWearer(WearerKey),
    ItemNo           varchar(12)   NOT NULL,
    Size             varchar(10)   NULL,
    TagEpc           char(24)      NULL,
    StatusCode       char(2)       NOT NULL,          -- IS in service, RT retired, ST stock
    ValidFrom        datetime2(0)  NOT NULL,
    ValidTo          datetime2(0)  NOT NULL,
    IsCurrent        bit           NOT NULL,
    BatchId          int           NOT NULL
);

CREATE TABLE DW.RefLossPolicy (
    AcctClass        char(2)       NOT NULL,
    DaysToLost       smallint      NOT NULL,
    IsCharged        bit           NOT NULL,
    InForceFrom      date          NOT NULL,
    UpdatedBatchId   int           NOT NULL,
    PRIMARY KEY (AcctClass, InForceFrom)
);

-- ===== Facts ========================================================

-- Grain: one row per stop line. A corrected stop replaces the earlier version.
CREATE TABLE DW.FactStopDelivery (
    StopId           bigint        NOT NULL,
    LineNum          smallint      NOT NULL,
    RouteDateKey     int           NOT NULL REFERENCES DW.DimDate(DateKey),
    RouteKey         int           NOT NULL REFERENCES DW.DimRoute(RouteKey),
    CustomerKey      int           NOT NULL REFERENCES DW.DimCustomer(CustomerKey),
    StopNo           smallint      NOT NULL,
    StopStatus       char(1)       NOT NULL,          -- D, P, S, R
    ItemNo           varchar(12)   NOT NULL,
    QtyExpected      int           NOT NULL,
    QtyDelivered     int           NOT NULL,
    QtyPickedUp      int           NOT NULL,
    SyncedAt         datetime2(0)  NOT NULL,
    BatchId          int           NOT NULL,
    PRIMARY KEY (StopId, LineNum)
);

-- Grain: one row per read, after repeat reads are removed.
CREATE TABLE DW.FactGarmentScan (
    GarmentKey       int           NOT NULL REFERENCES DW.DimGarment(GarmentKey),
    PlantKey         int           NOT NULL REFERENCES DW.DimPlant(PlantKey),
    ReadPoint        char(2)       NOT NULL,          -- SI, CO, LO
    ReadTs           datetime2(0)  NOT NULL,
    ReadDateKey      int           NOT NULL REFERENCES DW.DimDate(DateKey),
    RouteKey         int           NULL REFERENCES DW.DimRoute(RouteKey),      -- LO only
    StopNo           smallint      NULL,                                      -- LO only
    RouteDateKey     int           NULL,                                      -- LO only
    SourceFile       varchar(40)   NOT NULL,
    BatchId          int           NOT NULL,
    PRIMARY KEY (GarmentKey, ReadPoint, ReadTs)
);

-- Grain: one row per garment per trip (load-out to next soil-in). Accumulating.
CREATE TABLE DW.FactGarmentCycle (
    CycleKey         bigint IDENTITY(1,1) NOT NULL PRIMARY KEY,
    GarmentId        bigint        NOT NULL,
    GarmentKey       int           NOT NULL REFERENCES DW.DimGarment(GarmentKey),
    WearerKey        int           NOT NULL REFERENCES DW.DimWearer(WearerKey),
    CustomerKey      int           NOT NULL REFERENCES DW.DimCustomer(CustomerKey),
    RouteKey         int           NOT NULL REFERENCES DW.DimRoute(RouteKey),
    StopId           bigint        NULL,               -- null until the stop syncs
    LoadOutTs        datetime2(0)  NOT NULL,
    OutDate          date          NOT NULL,           -- route date, clock start
    DeliveryStatus   char(1)       NULL,               -- D, P, S, R; null = assumed delivered
    SoilInTs         datetime2(0)  NULL,               -- clock stop
    CleanOutTs       datetime2(0)  NULL,
    UpdatedBatchId   int           NOT NULL,
    UNIQUE (GarmentId, LoadOutTs)
);

-- Grain: one row per open trip 14 or more days out, per calendar day.
CREATE TABLE DW.FactGarmentLossDaily (
    SnapshotDateKey  int           NOT NULL REFERENCES DW.DimDate(DateKey),
    CycleKey         bigint        NOT NULL REFERENCES DW.FactGarmentCycle(CycleKey),
    CustomerKey      int           NOT NULL REFERENCES DW.DimCustomer(CustomerKey),
    WearerKey        int           NOT NULL REFERENCES DW.DimWearer(WearerKey),
    RouteKey         int           NOT NULL REFERENCES DW.DimRoute(RouteKey),
    DaysOut          smallint      NOT NULL,
    IsMissing        bit           NOT NULL,
    IsLost           bit           NOT NULL,
    IsOnHold         bit           NOT NULL,
    BatchId          int           NOT NULL,
    PRIMARY KEY (SnapshotDateKey, CycleKey)
);

-- Grain: one row per loss charge or found credit sent to RAS.
CREATE TABLE DW.FactLossCharge (
    LossChargeKey    int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    CycleKey         bigint        NOT NULL REFERENCES DW.FactGarmentCycle(CycleKey),
    RecType          char(1)       NOT NULL,           -- L, F
    FileId           char(8)       NOT NULL,           -- LRyyyyww
    OrigFileId       char(8)       NULL,               -- F only
    DaysOut          smallint      NULL,
    ImportStatus     char(1)       NOT NULL DEFAULT 'P', -- P pending, A accepted, R rejected
    ImportReason     varchar(60)   NULL,
    BatchId          int           NOT NULL,
    UNIQUE (CycleKey, RecType, FileId)
);

-- ===== Marts ========================================================

-- Rows for the next route day only. Rebuilt every night.
CREATE TABLE MART.RouteException (
    RouteDate        date          NOT NULL,
    DepotCode        char(3)       NOT NULL,           -- MPL, STC, DUL
    RouteNo          varchar(5)    NOT NULL,
    StopNo           smallint      NOT NULL,
    CustNo           int           NOT NULL,
    ExceptionType    char(2)       NOT NULL,           -- MG missing garment, SH short last stop
    WearerName       nvarchar(80)  NULL,
    GarmentId        bigint        NULL,
    ItemNo           varchar(12)   NULL,
    DaysOut          smallint      NULL,
    QtyShort         int           NULL,
    MissingPlants    varchar(20)   NULL                -- plants with no file tonight
);

-- Last 53 weeks, Sunday-Saturday. Feeds the Garment Loss dataset.
CREATE TABLE MART.LossByCustomerWeek (
    WeekStartDate    date          NOT NULL,
    CustNo           int           NOT NULL,
    WearerNo         int           NOT NULL,
    GarmentsMissing  int           NOT NULL,
    GarmentsLost     int           NOT NULL,
    GarmentsCharged  int           NOT NULL,
    GarmentsFound    int           NOT NULL,
    MissingPlants    varchar(20)   NULL,
    PRIMARY KEY (WeekStartDate, CustNo, WearerNo)
);
GO
```

## process\_model\_guide\_v2.3.docx

[Open the file](inputs/process_model_guide_v2.3.docx) · Word document, 39 KB

#### Process model guide

Hiawatha Linen & Uniform, Data Warehouse. Version 2.3, September 2025. Owner: Danielle Berry.

Every subject area has a process model before anyone opens Visual Studio. It says what gets pulled, what happens to it, where it lands, what goes out, in what order, and what we do on a bad night. The developer builds from it and Vernon's night crew runs from it.

##### What is in one

- Diagrams, one PDF. Page 1 is the overview from source to consumer. Detail pages follow for sourcing, for transformation and load, and for extraction. A small area can put all the detail on one page (PM-03 does).

- Process workbook, one xlsx. Four tabs: Processes, Dependencies, Schedule, Late data and restart. Same columns as PM-03.

##### Numbering

Process number is P, subject area, then two digits. PM-01 customers, routes and items; PM-02 invoicing; PM-03 plant production; PM-04 general ledger; PM-05 route profit; PM-06 fleet (monthly, not in the nightly batch); PM-07 garment loss.

| **Digits** | **Used for**                                         |
|------------|------------------------------------------------------|
| 00-09      | Waits and control                                    |
| 10-29      | Sourcing into LND                                    |
| 30-49      | Transformation into STG                              |
| 50-69      | Dimensions and facts in DW                           |
| 70-79      | Marts                                                |
| 80-89      | Extracts, emailed reports, dataset refreshes         |
| P990, P999 | Shared refresh of the existing datasets, batch close |

##### Load patterns and planning minutes

One pattern per process. Minutes are for planning, and include package start-up, logging and index work on DW-ETL01. Sourcing uses the measured pull time from the source profile, rounded up to the next whole minute.

| **Code** | **Pattern**        | **Use it when**                                                                                                 | **Minutes**                              |
|----------|--------------------|-----------------------------------------------------------------------------------------------------------------|------------------------------------------|
| S1       | Full pull          | No trustworthy change stamp, or the source overwrites or deletes rows                                           | Measured                                 |
| S2       | Watermark pull     | There is a reliable change stamp or an ever-rising key. Watermark moves only when the pull succeeds             | Measured                                 |
| S3       | File pickup        | Files dropped for us. Take every file not yet in etl.FileRegister, not just tonight's date. Check the row count | Measured                                 |
| S4       | API pull           | Watermark on the time the record reached the source, not the time of the event                                  | Measured                                 |
| T1       | Clean and conform  | Dedupe, look up keys, apply business rules. One process per target                                              | 5                                        |
| L1       | Type 1 upsert      | Dimension or reference table where history does not matter                                                      | 4                                        |
| L2       | Type 2 dimension   | History matters                                                                                                 | 8                                        |
| L3       | Append             | Transaction facts. Delete this batch's rows, then insert                                                        | 6                                        |
| L4       | Accumulating merge | One row per cycle, updated as milestones arrive                                                                 | 15                                       |
| L5       | Daily snapshot     | One set of rows per day. Restates earlier days when late data changes them                                      | 10, plus 2 for each earlier day restated |
| L6       | Mart rebuild       | Aggregate tables for reports                                                                                    | 8                                        |
| X1       | File extract       | File for another system                                                                                         | 3                                        |
| X2       | Emailed report     | PDF to a distribution list                                                                                      | 3                                        |
| X3       | Dataset refresh    | Power BI dataset. The gateway does one at a time, so it cannot overlap P990 or another X3                       | 15                                       |

##### Scheduling

- Batch window is 22:00 to 05:00, Monday to Friday nights. The full backup starts at 05:00. A batch carries the business date it opens on, so Thursday's batch finishes early Friday.

- Four processes at once, no more. Waits do not use a slot.

- A new area fits round the existing batch. Nothing already running gets moved later.

- Plan on the slowest night. Take the night with the latest P999 finish in the last 20, leaving out any night with a failed step, and use its times for the existing processes. For files and other outside events use the latest arrival in the last 20 nights. A night when the source was down is not a planning night; it belongs under late data.

- Leave at least 30 minutes between planned finish and a deadline.

- Every wait has a cutoff: deadline, less 30 minutes, less the planning minutes of everything on the longest path from the wait to the deadline. Round down to the quarter hour. If several deadlines hang off one wait, the earliest cutoff counts.

##### Reuse, late data, reruns

- If another area already lands or loads something, depend on its process. Do not pull it twice.

- A daily snapshot restates back as many days as the longest lateness seen in the source profile.

- Rows that fail a lookup go to etl.RejectRow and are tried again every night for 10 nights, then reported to the data owner.

- Any process can be rerun from its own start without doubling anything. LND keeps 30 days, so a rerun of a later step never goes back to the source.

- The batch tables etl.Batch, etl.ProcessRun, etl.Watermark, etl.FileRegister and etl.RejectRow are shared by all areas and already exist.

##### Diagram symbols

Rectangle with a number: process. Cylinder: table. Page with a folded corner: file, email or report. Diamond: wait or decision, with its cutoff. Dashed outline: something that belongs to another subject area. Arrows follow the data; a dashed arrow means order only.
