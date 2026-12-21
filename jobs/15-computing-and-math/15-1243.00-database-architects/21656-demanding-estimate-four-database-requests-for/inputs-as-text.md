# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Capital\_committee\_guide\_FY27.pdf

[Open the file](inputs/Capital_committee_guide_FY27.pdf) · PDF, 3 KB

```
Capital Committee guide, FY27
Page 1
Salt Fork Tank Lines, Inc.
Capital Committee: FY27 guide for Information Systems requests
Issued March 2, 2026 by Janet Spencer, Controller and committee chair. Other members: Raymond Shaw,
Operations; Lori West, Safety; the General Manager.
Dates
Packets are due Friday, May 1, 2026. The committee meets Tuesday, May 12. Approved work may start
Monday, June 1, the first day of fiscal 2027. Fiscal 2027 ends May 31, 2027.
The pool
$220,000 is set aside for IS project requests in FY27. Nothing carries over to FY28, and there is no second round
this year. What counts against it:
•  Our own people's time at loaded rates, from approval through 60 days after go-live, and any contract labor.
•  Licences, equipment and one-time fees, in full when bought, including prepaid multi-year terms.
•  The first 12 months of any new running cost.
•  Any contingency the committee approves.
Running costs in years 2 and 3 do not count against the FY27 pool. Show them, because they land in the
operating budget.
What the committee approves
One dollar amount for each request. The committee may approve a request, approve part of it, or hold it. A
project whose forecast passes its approved amount by more than 10% stops and comes back to the committee.
Two did last year and nobody enjoyed it.
Capital and expense
Split each amount you want approved into capital and expense under ASC 350-40, internal-use software.
Accounting will review the split. We have not adopted ASU 2025-06, so use the guidance as it stood before it.
What to send
•  A memo of no more than three pages that a person outside IS can read. Most of the committee does not know
what a server edition is.
•  The workbook behind it. The committee reads the memo. Accounting will open the workbook.
```

## Database\_inventory\_2026-04.xlsx

[Open the file](inputs/Database_inventory_2026-04.xlsx) · Excel workbook, 11 KB

**Sheet: Servers**

| Database server inventory |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D. Lee, pulled 04/02/2026 |   |   |   |   |   |   |   |   |   |   |   |
| Server | Site | Role | OS | Database engine | Engine build | Edition | vCPU | RAM, GB | Data, GB | CPU 7-9 am, % avg | Licence |
| SFTMS | Enid | TMS production | IBM i 7.5 | Db2 for i | 7.5 TR5 | - |   | 256 | 1840 | 61 | With system |
| SFTMSDR | Woodward | TMS DR replica | IBM i 7.5 | Db2 for i | 7.5 TR5 | - |   | 128 | 1840 | 9 | With system |
| SFRPT01 | Enid | Reporting, 14 report databases | Windows Server 2016 | Microsoft SQL Server | 13.0.6460.7 | Standard | 4 | 64 | 412 | 88 | 4 cores, bought 2017, licence only |
| SFSHOP01 | Enid | ShopLine maintenance | Windows Server 2022 | Microsoft SQL Server | 15.0.4430.1 | Standard | 4 | 48 | 96 | 34 | 4 cores, bundled by ShopLine, for ShopLine use only |
| SFDOC01 | Enid | Document imaging | Windows Server 2022 | PostgreSQL | 15.10 | - | 4 | 32 | 2210 | 22 | None needed |

**Sheet: TMS files**

| TMS library TMSDATA, files |   |   |   |   |   |
|---|---|---|---|---|---|
| Record counts 04/02/2026 |   |   |   |   |   |
| File | Text | Records | Fields | Field list on file | Notes |
| ORDHDR | Order header | 2187440 | 148 | No |   |
| ORDSTP | Order stops | 5214806 | 96 | No | Planned times local, no time zone. |
| CUSMST | Customer master | 4118 | 131 | Yes |   |
| LOCMST | Shipper/consignee locations | 9377 | 88 | No |   |
| TRCMST | Tractor master | 512 | 117 | No | 172 active. |
| TRLMST | Trailer master | 741 | 104 | No | 296 active. |
| DRVMST | Driver master | 611 | 163 | No | Driver code is 4 characters and gets re-used after a driver leaves. 214 active. |
| APTSCH | Appointment schedule | 1903552 | 41 | No | Appointment changes overwrite. |
| RATDTN | Detention terms | 1266 | 38 | No |   |
| DSPLOG | Dispatch status log | 31877215 | 52 | No | Two members, split at 2021. |
| INVHDR | Invoice header | 1996031 | 122 | No |   |
| INVLIN | Invoice lines | 6820114 | 64 | No |   |
| DRVQAL | Driver qualification index | 4402 | 71 | No |   |
| ACCHDR | Accident register | 1308 | 139 | No |   |
| VIOLTN | Roadside violations | 5217 | 58 | No |   |
| SETHDR | Settlement header | 274118 | 83 | No |   |
| SETLIN | Settlement lines | 4966203 | 47 | No |   |
| FULPUR | Fuel purchases | 1410976 | 69 | No |   |
| GLDTL | GL detail | 14220871 | 55 | No | One member per fiscal year. |
| RATMST | Rate master | 88410 | 92 | No |   |
| LANMST | Lane master | 12760 | 44 | No |   |
| DISTBL | Mileage table | 604233 | 12 | No |   |
| EDILOG | EDI transmission log | 9871123 | 33 | No |   |
| USRPRF | TMS users | 214 | 29 | Yes |   |
| TRMMST | Terminals | 7 | 40 | Yes |   |

**Sheet: ShopLine tables**

| SFSHOP01, database ShopLine, tables in use |   |   |   |
|---|---|---|---|
| Table | Rows | Columns | Data dictionary |
| WORKORD | 118204 | 46 | Vendor, current |
| WOLINE | 602771 | 31 | Vendor, current |
| PARTS | 14382 | 38 | Vendor, current |
| UNIT | 489 | 52 | Vendor, current |
| INSPECT | 9916 | 27 | Vendor, current |
| PMSCHED | 2934 | 22 | Vendor, current |
| VENDOR | 631 | 35 | Vendor, current |
| EMPLOYEE | 58 | 19 | Vendor, current |

**Sheet: ELD positions**

| TruTrack usage statement, positions recorded |   |   |   |
|---|---|---|---|
| From the TruTrack portal, 24 months |   |   |   |
| Month | Tractors reporting | Reporting interval, seconds | Positions |
| 2024-04 | 164 | 60 | 2916795 |
| 2024-05 | 164 | 60 | 3131208 |
| 2024-06 | 164 | 60 | 3018367 |
| 2024-07 | 165 | 60 | 3102974 |
| 2024-08 | 165 | 60 | 3043872 |
| 2024-09 | 165 | 60 | 3071042 |
| 2024-10 | 166 | 60 | 3196083 |
| 2024-11 | 166 | 60 | 3028373 |
| 2024-12 | 166 | 60 | 3127653 |
| 2025-01 | 167 | 60 | 3085324 |
| 2025-02 | 167 | 60 | 2738919 |
| 2025-03 | 167 | 60 | 3116018 |
| 2025-04 | 168 | 60 | 3080998 |
| 2025-05 | 168 | 60 | 3065648 |
| 2025-06 | 168 | 60 | 3127126 |
| 2025-07 | 169 | 60 | 3121399 |
| 2025-08 | 169 | 60 | 3121501 |
| 2025-09 | 169 | 60 | 2978419 |
| 2025-10 | 170 | 60 | 3317006 |
| 2025-11 | 170 | 60 | 3152020 |
| 2025-12 | 170 | 60 | 3288647 |
| 2026-01 | 171 | 60 | 3247657 |
| 2026-02 | 171 | 10 | 16866104 |
| 2026-03 | 171 | 10 | 19085081 |

**Sheet: Space**

| Storage array and pilot table |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Note |
| Array usable | 14 | TB |   |
| Array used | 13.1 | TB |   |
| Array free | 0.9 | TB |   |
| Growth, last 12 months | 18 | GB per month | All servers |
| ELD\_POS\_PILOT rows | 4118400 | rows | One week of positions loaded to SFRPT01 in March 2026 as a trial, from the TruTrack portal export |
| ELD\_POS\_PILOT data | 1.26 | GB | Columns as Raymond asked for, uncompressed |
| ELD\_POS\_PILOT indexes | 0.43 | GB | Unit + time, and location |

## EST-03\_estimating\_standard.pdf

[Open the file](inputs/EST-03_estimating_standard.pdf) · PDF, 4 KB

```
EST-03 rev. 2
Page 1
Salt Fork Tank Lines, Inc. | Information Systems
EST-03 Estimating database and reporting projects
Revision 2, September 2022. Owner: Director of Information Systems.
1. Method
Count the parts of the request. Multiply each count by its unit hours. Add the percentages in section 3. The result
is the estimated hours from approval through go-live.
2. Unit hours
Code
Part
What one unit covers
Hours
SRC
Source table
One table profiled, extracted and landed in the reporting database, with
its load job and row-count check
12
DIM
Dimension or match
table
One conformed or lookup table, keyed, with its load
16
FCT
Fact table
One fact or summary table, with its load and tie-out
30
IFC
Interface
One file or API feed from an outside system, with error handling
44
RPT
Report
One report, with subscription
12
SCR
Screen
One interactive screen or dashboard
24
HST
History load
One subject loaded back in time, including converting files kept by
hand
24
SEC
Restricted data set
One set of data limited to named people: separate roles, masked or
split tables, access logging, sign-off by the owner
40
PLT
New database server
One server built, secured, backed up, copied to the DR site and
handed over, ready for use
60
3. Percentages added to the total of section 2
Activity
Percent
Timesheet code
Requirements
10%
REQ
Testing
18%
TST
Deployment and user training
6%
DEP
Project management
6%
PM
4. Timesheet codes
Project work is charged to the project code with the activity: SRC, MOD (dimensions and facts), IFC, RPT
(reports and screens), HST, SEC, PLT, REQ, TST, DEP, PM. After go-live the project code is closed. Support is
charged to OPS / SUP. Put the ticket number in the memo.
5. Dollars
Hours by person times the loaded rate on the current staffing plan. Outside purchases at the quoted price.
6. Contingency
Not built into the unit hours. If one is used, show it on its own line and say where it came from.
```

## FW\_Questions\_on\_FY27\_requests.eml

[Open the file](inputs/FW_Questions_on_FY27_requests.eml) · email, 5 KB

```
From: Nadia Choi <nchoi@saltforktank.com>
To: Alexis Green <agreen@saltforktank.com>
Cc: Rosemary Clark <rclark@saltforktank.com>
Date: Thu, 09 Apr 2026 15:52:00 -0500
Subject: FW: Questions on the four FY27 requests

Alexis,

Everyone answered. The whole thread is below, oldest at the bottom. My component list went on the share this afternoon. It was made from the forms, before I went back through these answers.

Nadia

-----Original Message-----
From: Janet Spencer <jspencer@saltforktank.com>
Sent: Thu, 09 Apr 2026 11:05
To: Nadia Choi
Cc: Raymond Shaw; Lori West; Marvin Stallworth; Dmitri Mills; Darnell Lee
Subject: RE: Questions on the four FY27 requests

The February date is when budget work opens, so I would like it by then. If it is not ready I will use the spreadsheet again for FY28, and I will not be happy about it.

I looked at the rough totals you read me this morning, Nadia, and it seems to me all four fit in the pool with a little left over. I would love to see that.

Janet


-----Original Message-----
From: Darnell Lee <dlee@saltforktank.com>
Sent: Wed, 08 Apr 2026 07:48
To: Nadia Choi
Cc: Raymond Shaw; Lori West; Janet Spencer; Marvin Stallworth; Dmitri Mills
Subject: RE: Questions on the four FY27 requests

SFRPT01 has been no trouble. It is busy first thing in the morning though, so if you would rather not pile more on it I can give you a new virtual machine on the host cluster. I would not go under 8 vCPU and 128 GB for these four. Windows is already covered on the hosts. I have a price from Plains Meridian that Marvin's terminal box was going to use, $7,740, prices good to the end of June. Test can go on a spare VM.

Raymond's second copy is not hard for me to set up. Two VMs the same size, an availability group, and dispatch and the reports read from the second one.

For space: every GB of live data ends up as about 3.2 GB on the array once you count the DR copy, the backups and the test refresh. 0.9 TB free. Plains Meridian priced a shelf if we need it.

Darnell


-----Original Message-----
From: Dmitri Mills <dmills@saltforktank.com>
Sent: Tue, 07 Apr 2026 13:22
To: Nadia Choi
Cc: Raymond Shaw; Lori West; Janet Spencer; Marvin Stallworth; Darnell Lee
Subject: RE: Questions on the four FY27 requests

Nothing you would want. Every one of those projects pulled what it needed straight into flat report tables, filtered, no keys, half the columns dropped. We would pull them again.

If we pull a TMS table in whole this time, with its keys, it can stay put and anybody can use it.

Dmitri


-----Original Message-----
From: Marvin Stallworth <mstallworth@saltforktank.com>
Sent: Tue, 07 Apr 2026 11:40
To: Nadia Choi
Cc: Raymond Shaw; Lori West; Janet Spencer; Dmitri Mills; Darnell Lee
Subject: RE: Questions on the four FY27 requests

Same columns on all three. I made them use my sheet. Enid has two extra columns, ignore those.

Marvin


-----Original Message-----
From: Lori West <lwest@saltforktank.com>
Sent: Tue, 07 Apr 2026 10:14
To: Nadia Choi
Cc: Raymond Shaw; Janet Spencer; Marvin Stallworth; Dmitri Mills; Darnell Lee
Subject: RE: Questions on the four FY27 requests

I had pictured everybody seeing the same screen. If a test came back positive I want the dispatcher to know not to send him. I get the lab file today, me and my two people, and it sits in a locked folder.

The scorecard for the underwriter is the piece with the date on it. She wants it with the renewal papers, the week before Christmas.

Lori


-----Original Message-----
From: Raymond Shaw <rshaw@saltforktank.com>
Sent: Tue, 07 Apr 2026 09:31
To: Nadia Choi
Cc: Lori West; Janet Spencer; Marvin Stallworth; Dmitri Mills; Darnell Lee
Subject: RE: Questions on the four FY27 requests

Redbed is the only one with it in writing for this fall. The other two are spring renewals.

Billing sends Redbed detention every Monday for the week before. So the first ones under the new wording go out October 5.

On the second copy, I mean it. Dispatch cannot wait on somebody's report again.

Raymond


-----Original Message-----
From: Nadia Choi <nchoi@saltforktank.com>
Sent: Tue, 07 Apr 2026 08:52
To: Raymond Shaw; Lori West; Janet Spencer; Marvin Stallworth; Dmitri Mills; Darnell Lee
Subject: Questions on the four FY27 requests

Morning all,

I am putting together the component list for the four FY27 requests. A few questions before Alexis starts on the estimates:

1. Raymond: is Redbed the only contract with the proof requirement, or should we plan on others this fall?
2. Lori: does everyone on your "OK to drive" list need the lab results themselves?
3. Janet: does the February date move?
4. Marvin: are the three spreadsheets in the same layout?
5. Dmitri: did any of the old projects leave TMS tables on SFRPT01 that we can use again?
6. Darnell: anything new we have to buy?

Thanks,
Nadia
```

## FY27\_intake\_component\_list.xlsx

[Open the file](inputs/FY27_intake_component_list.xlsx) · Excel workbook, 12 KB

**Sheet: Components**

| Intake component list, FY27 requests |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| N. Choi, 04/09/2026. Taken from the request forms, one request at a time. Codes are the EST-03 codes. |   |   |   |   |   |   |
| Request | Item | Code | Component | System | Source object | Needed for |
| PR-26-011 | 011-01 | SRC | Order header | TMS (IBM i) | ORDHDR | Every output; order number, shipper, dates |
| PR-26-011 | 011-02 | SRC | Order stops | TMS (IBM i) | ORDSTP | Stop sequence and planned times; matched to truck position |
| PR-26-011 | 011-03 | SRC | Customer master | TMS (IBM i) | CUSMST | Customer names and bill-to on every report |
| PR-26-011 | 011-04 | SRC | Shipper / consignee locations | TMS (IBM i) | LOCMST | Site coordinates for arrive and depart |
| PR-26-011 | 011-05 | SRC | Tractor master | TMS (IBM i) | TRCMST | Ties ELD unit number to dispatch unit number |
| PR-26-011 | 011-06 | SRC | Appointment schedule | TMS (IBM i) | APTSCH | Free time starts at appointment, not arrival, if truck is early |
| PR-26-011 | 011-07 | SRC | Detention terms by customer | TMS (IBM i) | RATDTN | Free time and hourly rate, for the charge calculation |
| PR-26-011 | 011-08 | SRC | Driver master | TMS (IBM i) | DRVMST | Driver name on dispatch screen and site report |
| PR-26-011 | 011-09 | SRC | Dispatch status log | TMS (IBM i) | DSPLOG | Driver check-call times, fallback where positions are missing |
| PR-26-011 | 011-10 | SRC | Invoice header | TMS (IBM i) | INVHDR | Detention owed vs. detention actually billed |
| PR-26-011 | 011-11 | IFC | ELD truck position feed | TruTrack API | /positions | Arrive and depart times |
| PR-26-011 | 011-12 | DIM | Driver match table | Reporting | DRVMST + ELD driver ID |   |
| PR-26-011 | 011-13 | DIM | Customer | Reporting | CUSMST |   |
| PR-26-011 | 011-14 | DIM | Location with site boundary | Reporting | LOCMST |   |
| PR-26-011 | 011-15 | DIM | Tractor | Reporting | TRCMST + ELD unit |   |
| PR-26-011 | 011-16 | FCT | Stop events (arrive / depart) | Reporting | ORDSTP + positions | Backup for detention invoices |
| PR-26-011 | 011-17 | FCT | Detention charge | Reporting | Stop events + RATDTN + INVHDR | Owed vs. billed |
| PR-26-011 | 011-18 | RPT | Detention invoice backup sheet | Reporting |   | Attached to the invoice, one per stop |
| PR-26-011 | 011-19 | RPT | Detention owed vs. billed by customer | Reporting |   | Monthly |
| PR-26-011 | 011-20 | RPT | Dwell time by site | Reporting |   | Monthly |
| PR-26-011 | 011-21 | SCR | Dispatch dwell screen | Reporting |   | Trucks on site now, 15-minute refresh |
| PR-26-011 | 011-22 | HST | Dwell history load | TruTrack API | /positions | Back history for site comparison |
| PR-26-012 | 012-01 | SRC | Driver master | TMS (IBM i) | DRVMST | Every output |
| PR-26-012 | 012-02 | SRC | Driver qualification file index | TMS (IBM i) | DRVQAL | Licence, endorsement and medical card dates |
| PR-26-012 | 012-03 | SRC | Dispatch status log | TMS (IBM i) | DSPLOG | Late and refused loads |
| PR-26-012 | 012-04 | SRC | Order header | TMS (IBM i) | ORDHDR | Loads and miles per driver |
| PR-26-012 | 012-05 | SRC | Order stops | TMS (IBM i) | ORDSTP | On-time stops |
| PR-26-012 | 012-06 | SRC | Accident register | TMS (IBM i) | ACCHDR | Accident history |
| PR-26-012 | 012-07 | SRC | Roadside violations | TMS (IBM i) | VIOLTN | Inspection results |
| PR-26-012 | 012-08 | SRC | Tractor master | TMS (IBM i) | TRCMST | Unit on each event |
| PR-26-012 | 012-09 | IFC | ELD hours-of-service and safety events | TruTrack API | /hos, /events | Violations, hard braking, speeding |
| PR-26-012 | 012-10 | IFC | PayWright employee export | PayWright (hosted) | EMPEXP.csv | Hire / term dates, terminal, supervisor |
| PR-26-012 | 012-11 | IFC | Testing lab results file | Lab SFTP | RESULTS.csv | Drug and alcohol results on the driver screen |
| PR-26-012 | 012-12 | DIM | Driver cross-reference | Reporting | DRVMST + ELD + PayWright IDs |   |
| PR-26-012 | 012-13 | DIM | Tractor | Reporting | TRCMST + ELD unit |   |
| PR-26-012 | 012-14 | DIM | Safety event type | Reporting | new |   |
| PR-26-012 | 012-15 | FCT | Safety events | Reporting |   |   |
| PR-26-012 | 012-16 | FCT | Driver qualification status | Reporting |   |   |
| PR-26-012 | 012-17 | FCT | Monthly driver score | Reporting |   |   |
| PR-26-012 | 012-18 | RPT | Driver scorecard | Reporting |   |   |
| PR-26-012 | 012-19 | RPT | Expiring documents, 60 days | Reporting |   |   |
| PR-26-012 | 012-20 | RPT | Hours-of-service violations by terminal | Reporting |   |   |
| PR-26-012 | 012-21 | RPT | Accident register | Reporting |   |   |
| PR-26-012 | 012-22 | RPT | Insurance renewal summary | Reporting |   |   |
| PR-26-012 | 012-23 | SCR | "OK to drive" screen | Reporting |   | Dispatchers and terminal managers |
| PR-26-012 | 012-24 | HST | Accident and violation history load | TMS (IBM i) | ACCHDR, VIOLTN | Back to January 2022 |
| PR-26-014 | 014-01 | SRC | Work orders | ShopLine (SQL Server) | WORKORD | Cost and downtime |
| PR-26-014 | 014-02 | SRC | Work order lines | ShopLine (SQL Server) | WOLINE | Labor and parts |
| PR-26-014 | 014-03 | SRC | Parts | ShopLine (SQL Server) | PARTS | Parts cost |
| PR-26-014 | 014-04 | SRC | Unit master | ShopLine (SQL Server) | UNIT | Trailer list on shop side |
| PR-26-014 | 014-05 | SRC | Inspection records | ShopLine (SQL Server) | INSPECT | Test dates and results |
| PR-26-014 | 014-06 | SRC | PM schedule | ShopLine (SQL Server) | PMSCHED | Next due |
| PR-26-014 | 014-07 | SRC | Outside shops | ShopLine (SQL Server) | VENDOR | Registered testers |
| PR-26-014 | 014-08 | SRC | Trailer master | TMS (IBM i) | TRLMST | Dispatch trailer number and tank spec |
| PR-26-014 | 014-09 | DIM | Trailer match table | Reporting | UNIT + TRLMST | Shop and dispatch number trailers differently |
| PR-26-014 | 014-10 | DIM | Tank test type | Reporting | new | V, K, I, P, L, T |
| PR-26-014 | 014-11 | FCT | Test due dates | Reporting |   |   |

… (47 more rows in the original file)

**Sheet: First pass**

| First pass at EST-03 unit hours |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Counts x unit hours, plus the 40% for requirements, testing, deployment and project management. Servers and licences: none, all four on SFRPT01. |   |   |   |   |   |   |   |   |   |   |
| Request | SRC | DIM | FCT | IFC | RPT | SCR | HST | Component hours | 40% add-on | Total hours |
| PR-26-011 | 10 | 4 | 2 | 1 | 3 | 1 | 1 | 372 | 148.8 | 520.8 |
| PR-26-012 | 8 | 3 | 3 | 3 | 5 | 1 | 1 | 474 | 189.6 | 663.6 |
| PR-26-014 | 8 | 2 | 2 | 0 | 4 | 1 | 1 | 284 | 113.6 | 397.6 |
| PR-26-017 | 19 | 7 | 5 | 1 | 6 | 1 | 1 | 654 | 261.6 | 915.6 |
| Total | 45 | 16 | 12 | 5 | 18 | 4 | 4 | 1784 | 713.6 | 2497.6 |

## FY27\_project\_requests.pdf

[Open the file](inputs/FY27_project_requests.pdf) · PDF, 12 KB

```
--- page 1 of 5 ---
FY27 IS project requests  |  Salt Fork Tank Lines, Inc.
Page 1
Salt Fork Tank Lines, Inc.
IS Project Request PR-26-011
Detention and dwell time
Requested by
Raymond Shaw, VP Operations
Date
03/09/2026
Department
Operations
Needed by
October 1, 2026
What is the problem?
We sit at plants and terminals for hours and we bill for maybe a third of it. The driver calls in, somebody types a
time in the status log, the customer says the truck was there twenty minutes, and we let it go. The trucks already
know when they got there and when they left. I want to use that.
It is now more than a nuisance. Redbed Nitrogen put electronic proof in the new amendment (attached). From
October loads on, no proof means no detention money. Redbed detention ran $19,400 a month over the last
year, about 70 loads a month, at their Enid, Verdigris and Dodge City plants.
What do you want to see?
•  A backup sheet for each stop that can go out with the detention invoice, for every customer.
•  Detention owed against detention billed, by customer, monthly.
•  Dwell time by site, monthly, with three years of back history so I can show a plant manager whether he is
getting better or worse.
•  A screen for dispatch showing every truck on a site right now and how long it has been there. Fifteen minutes
old is fine.
Who will use it?
Four dispatchers on days and two at night, Billing (3), the terminal managers, me.
Anything we should know about the data?
Keep every truck position for seven years, on line, so nobody can tell us we threw away something we needed in
a claim.
I also want a live second copy of the database that dispatch can query all day. Last winter somebody in
Accounting ran a big report and the dispatch board list took six minutes to come up. I do not want one person's
report to slow down anybody else.
What happens if we do not do it?
We lose the Redbed detention starting with October, and the other fertilizer shippers are watching. Two have
asked for the same wording at renewal next spring.
Your guess at size
Medium. Most of the data is already in the truck.

--- page 2 of 5 ---
FY27 IS project requests  |  Salt Fork Tank Lines, Inc.
Page 2
Attachment to PR-26-011
Amendment No. 3 to Motor Carrier Transportation Agreement RN-2019-044
Redbed Nitrogen Company, LLC (“Shipper”) and Salt Fork Tank Lines, Inc. (“Carrier”). Pages 2 and 3 of 6. Signed
February 24, 2026.
4. Detention.
4.1 Free time is two (2) hours at each loading or unloading site, measured from the later of the scheduled
appointment time and the actual arrival of the tractor within the site boundary.
4.2 After free time, detention accrues at $92.00 per hour in quarter-hour increments, to a maximum of ten (10)
hours per stop.
4.3 Effective with loads tendered on or after October 1, 2026, each detention charge shall be supported by a
record showing: (a) Carrier load number and Shipper reference; (b) site; (c) scheduled appointment; (d) tractor
unit number; (e) arrival and departure times recorded electronically by a device on the tractor; and (f) minutes in
excess of free time. Times written or keyed by a driver or dispatcher do not satisfy (e).
4.4 Carrier shall invoice detention within fifteen (15) days after the stop, with the record required by 4.3 attached.
A detention charge invoiced later, or without the record, is waived and may not be billed again.
4.5 For purposes of 4.3(e), recorded times shall be accurate to within five (5) minutes.
5. Fuel surcharge.
5.1 The surcharge table in Exhibit C is replaced by the table attached as Exhibit C-1, effective March 1, 2026, and
is adjusted on the first Monday of each month using the prior week's Midwest diesel average.
5.2 No surcharge applies to empty repositioning miles unless agreed in writing before dispatch.
6. Sites. This Amendment applies to the Enid, Verdigris and Dodge City sites. Site boundaries are shown in
Exhibit D.

--- page 3 of 5 ---
FY27 IS project requests  |  Salt Fork Tank Lines, Inc.
Page 3
Salt Fork Tank Lines, Inc.
IS Project Request PR-26-012
Driver safety scorecard and "OK to drive" screen
Requested by
Lori West, Director of Safety and
Compliance
Date
03/16/2026
Department
Safety
Needed by
December 31, 2026
What is the problem?
Everything about a driver is in five places. Licence and medical card dates are in the TMS. Hours-of-service
violations and hard braking are in TruTrack. Accidents are in the register we built in 2025. Test results come from
the lab by secure file. Hire and termination dates are in PayWright. To answer a simple question about one driver
I open all five.
Our liability carrier renews January 1. The underwriter asked this year for a scorecard by driver and I put one
together by hand over two weekends.
What do you want to see?
•  A monthly score for each driver, using violations, accidents, speeding, hard braking and late loads.
•  Licences, endorsements and medical cards expiring in the next 60 days.
•  Hours-of-service violations by terminal.
•  The accident register as it is today, moved over, with history from January 2022.
•  A one-page summary for the insurance renewal.
•  One screen that everybody can see, dispatchers and terminal managers included, showing who is OK to drive
today: licence, medical card, hours, and the latest drug and alcohol test result with its date. If it is red, they do
not get a load.
Who will use it?
Safety (3), dispatch (6), terminal managers (5), and the five driver supervisors for their own people.
Anything we should know about the data?
Driver codes in the TMS get handed to a new driver when somebody leaves. PayWright has its own number and
TruTrack uses an e-mail address. I keep a spreadsheet that ties them together for the people who are here now.
What happens if we do not do it?
Another two weekends, and I stay worried that somebody gets dispatched on an expired card. It happened once
in January. We caught it at Ponca City.
Your guess at size
Medium to large.

--- page 4 of 5 ---
FY27 IS project requests  |  Salt Fork Tank Lines, Inc.
Page 4
Salt Fork Tank Lines, Inc.
IS Project Request PR-26-014
Tank test dates and trailer cost
Requested by
Marvin Stallworth, Maintenance Manager
Date
03/18/2026
Department
Maintenance
Needed by
As soon as it can be done
What is the problem?
296 tank trailers, every one with its own visual, leakage, pressure, internal and thickness test dates. Shop has
them in ShopLine, mostly. Woodward and Amarillo keep a spreadsheet each and Enid has a third one for the
outside shops. In February we found two MC-331s at Woodward past their pressure test. Both had hauled that
week.
Shop numbers and dispatch numbers do not match on about 60 trailers, so dispatch cannot look one up.
What do you want to see?
•  Tests due in the next 30, 60 and 90 days, by terminal.
•  Anything past due, every morning, to me and to dispatch.
•  Maintenance cost per trailer, so I can argue about which ones to sell.
•  Spend with outside shops.
•  A lookup for the foremen: type the number on the side of the tank, see its dates and status.
Who will use it?
Me, four shop foremen, dispatch for the past-due list.
Anything we should know about the data?
The three spreadsheets are up to date as of March and I will have the foremen clean them up before you start.
Nothing here comes from the trucks.
What happens if we do not do it?
A trailer past its test cannot be loaded. If DOT finds it before we do it is a violation, and if it leaks it is a great deal
worse.
Your guess at size
Small.

--- page 5 of 5 ---
FY27 IS project requests  |  Salt Fork Tank Lines, Inc.
Page 5
Salt Fork Tank Lines, Inc.
IS Project Request PR-26-017
Load and lane profitability
Requested by
Janet Spencer, Controller
Date
03/27/2026
Department
Accounting
Needed by
February 1, 2027, when FY28 budget
work opens
What is the problem?
We know whether the company made money in a month. We do not know which loads did. Rates are quoted
from a lane average that I update in a spreadsheet every quarter. With diesel and driver pay where they are, I
believe we have lanes that lose money on every trip.
What do you want to see?
•  Margin for every load: revenue by charge code, driver settlement with benefits, fuel, and a fair share of tractor
and trailer maintenance.
•  The same by lane and by customer.
•  Empty miles.
•  The 25 worst lanes each month.
•  A tie-out to the general ledger every month. If it does not tie I cannot use it.
•  A screen where Raymond and I can slice it ourselves.
•  Three full fiscal years of history.
Who will use it?
Me, the assistant controller, Raymond, the two people who quote rates.
Anything we should know about the data?
Maintenance cost should be the same number Marvin sees. Detention revenue should be the same number
Raymond sees. I do not want three versions.
What happens if we do not do it?
We go into FY28 pricing with the same spreadsheet.
Your guess at size
Large.
```

## IS\_project\_register.xlsx

[Open the file](inputs/IS_project_register.xlsx) · Excel workbook, 10 KB

**Sheet: Register**

| IS project register, 2023 to date |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Actual hours = hours charged to the project code at close. A project is closed on its go-live date. P26-01 planned go-live shown. |   |   |   |   |   |   |   |   |   |
| Project | Name | Requested by | Approved | Started | Go-live / closed | Estimated hours | Actual hours | Status | Notes |
| P23-01 | Shop work order reporting | Maintenance | 2022-12-15 | 2023-01-09 | 2023-05-26 | 545 | 512.5 | Closed |   |
| P23-02 | Customer invoice archive | Accounting | 2023-01-12 | 2023-02-06 | 2023-09-08 | 585 | 818 | Closed |   |
| P23-03 | Backup library replacement | IS | 2023-04-12 | 2023-05-01 | 2023-10-20 | 160 | 171 | Closed | Infrastructure, not estimated under EST-03. |
| P23-04 | Terminal fuel inventory | Operations | 2023-08-03 | 2023-08-28 | 2023-12-08 | 540 | 666 | Closed |   |
| P23-05 | Driver settlement reports | Accounting | 2023-08-24 | 2023-09-18 | 2024-04-12 | 740 | 916 | Closed | Go-live moved twice. |
| P24-01 | Parts inventory mart | Maintenance | 2023-12-14 | 2024-01-08 | 2024-06-07 | 650 | 693 | Closed |   |
| P24-02 | Order entry audit history | Operations | 2024-03-21 | 2024-04-15 | 2024-09-06 | 570 | 851.5 | Closed |   |
| P24-03 | Accident and claims register | Safety | 2024-06-13 | 2024-07-08 | 2025-02-21 | 355 | 957.5 | Closed | CR-2 approved 10/14/2024: Safety added claims, subrogation and two terminals. Estimate not restated. |
| P24-04 | Amarillo and Ponca City network refresh | IS | 2024-02-14 | 2024-03-04 | 2024-11-08 | 220 | 236.5 | Closed | Infrastructure, not estimated under EST-03. |
| P24-05 | Document imaging index | Accounting | 2024-08-22 | 2024-09-16 |   | 230 | 22.5 | Cancelled | Cancelled 10/18/2024, vendor product bought instead. |
| P24-07 | Rate table conversion | Accounting | 2024-10-24 | 2024-11-18 | 2025-03-28 | 445 | 918 | Closed | Arbuckle Data Services did the source work on site. |
| P25-01 | Driver training tracker | Safety | 2025-01-09 | 2025-02-03 | 2025-06-13 | 540 | 475 | Closed |   |
| P25-02 | Dispatch board history | Operations | 2025-03-06 | 2025-03-31 | 2025-09-12 | 870 | 1134 | Closed |   |
| P25-03 | Tank wash ticket mart | Maintenance | 2025-04-24 | 2025-05-19 | 2025-11-21 | 360 | 396.5 | Closed |   |
| P25-04 | Month-end revenue package | Accounting | 2025-08-21 | 2025-09-15 | 2026-01-30 | 680 | 792.5 | Closed | Two weeks late. |
| P25-05 | Scale ticket mart | Operations | 2025-07-10 | 2025-08-04 | 2026-02-27 | 640 | 700.5 | Closed |   |
| P25-06 | Virtual host and array replacement | IS | 2025-03-26 | 2025-04-14 | 2025-12-19 | 260 | 249 | Closed | Infrastructure, not estimated under EST-03. |
| P26-01 | Fuel card reconciliation feed | Accounting | 2026-01-01 | 2026-01-26 | 2026-05-29 | 360 | 200 | Open | In progress, on track to finish 05/29/2026. Actual is to date. |

**Sheet: Components**

| Component counts by project |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Counted the EST-03 way. Infrastructure projects not listed. |   |   |   |   |   |   |   |   |   |   |
| Project | Name | Count taken | Source tables, TMS (IBM i) | Source tables, SQL Server | Dimension / match tables | Fact tables | Interfaces | Reports | Screens | History loads |
| P23-01 | Shop work order reporting | At approval = at close | 0 | 9 | 3 | 3 | 0 | 8 | 1 | 1 |
| P23-02 | Customer invoice archive | At approval = at close | 12 | 0 | 4 | 3 | 0 | 6 | 1 | 1 |
| P23-04 | Terminal fuel inventory | At approval = at close | 4 | 5 | 3 | 3 | 1 | 6 | 1 | 0 |
| P23-05 | Driver settlement reports | At approval = at close | 14 | 0 | 4 | 4 | 1 | 9 | 0 | 1 |
| P24-01 | Parts inventory mart | At approval = at close | 0 | 11 | 5 | 4 | 0 | 7 | 1 | 1 |
| P24-02 | Order entry audit history | At approval = at close | 11 | 0 | 3 | 4 | 0 | 5 | 1 | 1 |
| P24-03 | Accident and claims register | At approval | 4 | 2 | 3 | 2 | 0 | 4 | 1 | 0 |
| P24-03 | Accident and claims register | At close | 9 | 3 | 5 | 5 | 1 | 9 | 2 | 1 |
| P24-05 | Document imaging index | At approval | 0 | 3 | 2 | 1 | 1 | 2 | 0 | 0 |
| P24-07 | Rate table conversion | At approval = at close | 9 | 0 | 3 | 3 | 0 | 4 | 0 | 1 |
| P25-01 | Driver training tracker | At approval = at close | 0 | 7 | 3 | 3 | 1 | 6 | 1 | 1 |
| P25-02 | Dispatch board history | At approval = at close | 15 | 0 | 5 | 5 | 1 | 8 | 2 | 1 |
| P25-03 | Tank wash ticket mart | At approval = at close | 0 | 4 | 3 | 3 | 0 | 4 | 1 | 0 |
| P25-04 | Month-end revenue package | At approval = at close | 10 | 2 | 4 | 4 | 0 | 9 | 1 | 1 |
| P25-05 | Scale ticket mart | At approval = at close | 0 | 8 | 4 | 4 | 1 | 7 | 1 | 1 |
| P26-01 | Fuel card reconciliation feed | At approval | 5 | 1 | 2 | 2 | 1 | 4 | 0 | 0 |

**Sheet: Change log**

| Approved change requests |   |   |   |   |
|---|---|---|---|---|
| Project | CR | Date | Requested by | What changed |
| P23-05 | CR-1 | 2023-11-20 | Accounting | Report 7 layout changed. No change in hours. |
| P24-03 | CR-1 | 2024-08-12 | Safety | Wording on claim form. No change in hours. |
| P24-03 | CR-2 | 2024-10-14 | Safety | Adds claims, subrogation and the Wichita and Amarillo terminals: 5 more TMS tables, 1 more SQL table, 2 dimensions, 3 facts, 1 interface, 5 reports, 1 screen, 1 history load. |
| P25-02 | CR-1 | 2025-06-09 | Operations | Second screen sorted by terminal. No change in hours. |

## IS\_staffing\_and\_calendar\_FY27.xlsx

[Open the file](inputs/IS_staffing_and_calendar_FY27.xlsx) · Excel workbook, 7 KB

**Sheet: Staffing**

| IS staffing plan, FY27 (June 1, 2026 to May 31, 2027) |   |   |   |   |   |
|---|---|---|---|---|---|
| Loaded rate = wage plus taxes and benefits, from Payroll, good through May 2027. |   |   |   |   |   |
| Name | Title | Loaded rate, \$/hour | Planned project hours per week | Usual project work | Also covers |
| Alexis Green | Database Architect | 84 | 24 | Requirements, data model, warehouse tables, interfaces, project management, some testing | SQL Server administration, access reviews |
| Dmitri Mills | Senior Developer, TMS | 79 | 24 | All TMS (IBM i) source work and its testing | TMS support, all terminals, including after hours |
| Nadia Choi | Report and Data Developer | 58 | 28 | SQL Server source work, warehouse tables, interfaces, reports, screens, testing | Report requests |
| Darnell Lee | Systems Administrator | 62 | 8 | Servers, deployment | Network, phones, virtual hosts, backups |
| Help desk (2) | Technicians | 41 | 0 | None | Help desk, terminals |

**Sheet: Calendar**

| IS calendar, April 2026 to May 2027 |   |   |   |
|---|---|---|---|
| From | To | Who | What |
| 2026-04-30 | 2026-04-30 | All | TMS month-end, no TMS changes last two business days of any month |
| 2026-05-12 | 2026-05-12 | Capital committee | FY27 IS requests |
| 2026-05-25 | 2026-05-25 | All | Memorial Day |
| 2026-05-29 | 2026-05-29 | All | P26-01 go-live, last open project |
| 2026-06-01 | 2026-06-01 | All | FY27 begins. Earliest start for approved requests |
| 2026-07-03 | 2026-07-03 | All | Independence Day observed |
| 2026-07-06 | 2026-07-17 | Dmitri Mills | Vacation |
| 2026-08-10 | 2026-08-14 | Nadia Choi | Vacation |
| 2026-09-07 | 2026-09-07 | All | Labor Day |
| 2026-09-14 | 2026-11-13 | All | Fall ammonia season. No new systems or changes put into production on any server. Fixes to what is already live are allowed. Development and testing carry on. |
| 2026-11-26 | 2026-11-27 | All | Thanksgiving |
| 2026-12-21 | 2027-01-04 | All | Year-end. Skeleton crew, no go-lives |
| 2027-02-01 | 2027-02-01 | Accounting | FY28 budget work opens |
| 2027-02-15 | 2027-02-19 | Alexis Green | Vacation |
| 2027-05-31 | 2027-05-31 | All | FY27 ends |

## Vendor\_quotes\_spring\_2026.pdf

[Open the file](inputs/Vendor_quotes_spring_2026.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
Vendor quotes, spring 2026
Page 1
Plains Meridian Technology
4410 N. Broadway Ext., Suite 210, Oklahoma City
Quote PM-88214, March 18, 2026. For Darnell Lee, Salt Fork Tank Lines. Prices hold through June 30, 2026.
Item
Description
Qty
Each
Total
SQL22-STD-L
SQL Server 2022 Standard, 2-core pack, perpetual licence
only
2
$3,870.00
$7,740.00
Quoted as asked, for one 4-core physical machine.
Other prices you asked for
Item
Description
Each
SQL22-STD-L
Standard, 2-core pack, perpetual licence only
$3,870.00
SQL22-STD-LSA3
Standard, 2-core pack, licence with three years of Software Assurance,
prepaid
$6,772.00
SQL22-ENT-L
Enterprise, 2-core pack, perpetual licence only
$14,830.00
SQL22-ENT-LSA3
Enterprise, 2-core pack, licence with three years of Software Assurance,
prepaid
$25,953.00
Plus nothing for delivery. Oklahoma sales tax not charged on electronic delivery. Use of the software is governed
by the Microsoft Product Terms. The customer chooses the edition and quantity.
Array expansion, same quote
Item
Description
Qty
Total
EXP-24S
Expansion shelf for existing array, 7.6 TB usable, with 5 years of
support, installed
1
$31,400.00

--- page 2 of 3 ---
Vendor quotes, spring 2026
Page 2
TruTrack Fleet Systems
Account services, Tulsa
Data access addendum, proposal 26-3307, March 31, 2026. For Raymond Shaw, Salt Fork Tank Lines,
account 100482.
Your current plan covers the driver app and the portal. It does not include automated access. This proposal adds
it.
Item
Price
API access, positions, hours of service and safety
events
$6.50 per active tractor per month (172 tractors: $1,118.00 per
month)
One-time setup and credentials
$2,500.00
Term
12 months from activation, then yearly. Price fixed for 36 months.
One subscription covers all three feeds for the whole account, with no limit on the number of systems that use it.
Positions arrive within two minutes. Position history can be requested for the 24 months before the date of the
request. Older positions are deleted and cannot be recovered.

--- page 3 of 3 ---
Vendor quotes, spring 2026
Page 3
Arbuckle Data Services
Ardmore, Oklahoma
2026 rates, letter of April 1, 2026. For Rosemary Clark, Salt Fork Tank Lines.
Thank you for asking about availability. We enjoyed the rate table work with Dmitri in 2024 and 2025.
Role
Rate
Notice we need
Minimum
IBM i / RPG developer
$165.00 per hour
6 weeks from signed order
160 hours
SQL Server and report developer
$118.00 per hour
2 weeks from signed order
80 hours
Rates include travel to Enid. For work on your TMS we would again need time with Dmitri, since the file layouts
are not written down.
```

## timesheets\_2023-01\_2026-03.csv

[Open the file](inputs/timesheets_2023-01_2026-03.csv) · CSV table, 216 KB

| EntryID | WeekEnding | Employee | ProjectCode | Activity | Hours | Memo |
|---|---|---|---|---|---|---|
| 41207 | 01/06/2023 | Alexis Green | ADM | MTG | 2 |   |
| 41208 | 01/06/2023 | Alexis Green | OPS | SUP | 25 | backup check |
| 41209 | 01/06/2023 | Alexis Green | OPS | SUP | 9 | index maintenance |
| 41210 | 01/06/2023 | Alexis Green | OPS | SUP | 4 | vendor calls |
| 41211 | 01/06/2023 | Darnell Lee | ADM | MTG | 2 |   |
| 41212 | 01/06/2023 | Darnell Lee | OPS | SUP | 12 | camera server |
| 41213 | 01/06/2023 | Darnell Lee | OPS | SUP | 2 | laptop builds |
| 41214 | 01/06/2023 | Darnell Lee | OPS | SUP | 21 | patching |
| 41215 | 01/06/2023 | Darnell Lee | OPS | SUP | 3 | switch replacement |
| 41216 | 01/06/2023 | Dmitri Mills | ADM | MTG | 1.5 |   |
| 41217 | 01/06/2023 | Dmitri Mills | ADM | PTO | 8 |   |
| 41218 | 01/06/2023 | Dmitri Mills | OPS | SUP | 2.5 | TMS after-hours call |
| 41219 | 01/06/2023 | Dmitri Mills | OPS | SUP | 5 | TMS operator calls |
| 41220 | 01/06/2023 | Dmitri Mills | OPS | SUP | 20.5 | dispatch print queue |
| 41221 | 01/06/2023 | Dmitri Mills | OPS | SUP | 2.5 | rate file fix |
| 41222 | 01/06/2023 | Nadia Choi | ADM | MTG | 1.5 |   |
| 41223 | 01/06/2023 | Nadia Choi | OPS | SUP | 9.5 | month-end extracts |
| 41224 | 01/06/2023 | Nadia Choi | OPS | SUP | 25 | report fixes |
| 41225 | 01/06/2023 | Nadia Choi | OPS | SUP | 4 | report subscriptions |
| 41226 | 01/13/2023 | Alexis Green | ADM | MTG | 1.5 |   |
| 41227 | 01/13/2023 | Alexis Green | OPS | SUP | 6 | access reviews |
| 41228 | 01/13/2023 | Alexis Green | OPS | SUP | 3 | backup check |
| 41229 | 01/13/2023 | Alexis Green | OPS | SUP | 7.5 | query tuning for Accounting |
| 41230 | 01/13/2023 | Alexis Green | P23-01 | PM | 4 |   |
| 41231 | 01/13/2023 | Alexis Green | P23-01 | REQ | 18 |   |
| 41232 | 01/13/2023 | Darnell Lee | ADM | MTG | 1.5 |   |
| 41233 | 01/13/2023 | Darnell Lee | OPS | SUP | 2.5 | help desk overflow |
| 41234 | 01/13/2023 | Darnell Lee | OPS | SUP | 3 | laptop builds |
| 41235 | 01/13/2023 | Darnell Lee | OPS | SUP | 6.5 | patching |
| 41236 | 01/13/2023 | Darnell Lee | OPS | SUP | 26.5 | switch replacement |
| 41237 | 01/13/2023 | Dmitri Mills | ADM | MTG | 2 |   |
| 41238 | 01/13/2023 | Dmitri Mills | OPS | SUP | 23.5 | EDI resend |
| 41239 | 01/13/2023 | Dmitri Mills | OPS | SUP | 3 | TMS month-end |
| 41240 | 01/13/2023 | Dmitri Mills | OPS | SUP | 9.5 | dispatch print queue |
| 41241 | 01/13/2023 | Dmitri Mills | OPS | SUP | 2 | rate file fix |
| 41242 | 01/13/2023 | Nadia Choi | ADM | MTG | 2 |   |
| 41243 | 01/13/2023 | Nadia Choi | OPS | SUP | 2 | month-end extracts |
| 41244 | 01/13/2023 | Nadia Choi | OPS | SUP | 3.5 | report fixes |
| 41245 | 01/13/2023 | Nadia Choi | OPS | SUP | 19.5 | report subscriptions |
| 41246 | 01/13/2023 | Nadia Choi | P23-01 | SRC | 13 |   |
| 41247 | 01/20/2023 | Alexis Green | ADM | MTG | 1.5 |   |
| 41248 | 01/20/2023 | Alexis Green | OPS | SUP | 11.5 | backup check |
| 41249 | 01/20/2023 | Alexis Green | OPS | SUP | 20 | index maintenance |
| 41250 | 01/20/2023 | Alexis Green | OPS | SUP | 4 | vendor calls |
| 41251 | 01/20/2023 | Alexis Green | P23-01 | REQ | 3 |   |
| 41252 | 01/20/2023 | Darnell Lee | ADM | MTG | 2 |   |
| 41253 | 01/20/2023 | Darnell Lee | ADM | PTO | 8 |   |
| 41254 | 01/20/2023 | Darnell Lee | OPS | SUP | 12.5 | backup tapes |
| 41255 | 01/20/2023 | Darnell Lee | OPS | SUP | 13.5 | laptop builds |
| 41256 | 01/20/2023 | Darnell Lee | OPS | SUP | 4 | patching |
| 41257 | 01/20/2023 | Dmitri Mills | ADM | MTG | 2 |   |
| 41258 | 01/20/2023 | Dmitri Mills | OPS | SUP | 10.5 | TMS operator calls |
| 41259 | 01/20/2023 | Dmitri Mills | OPS | SUP | 4.5 | TMS user profiles |
| 41260 | 01/20/2023 | Dmitri Mills | OPS | SUP | 23 | dispatch print queue |
| 41261 | 01/20/2023 | Nadia Choi | ADM | MTG | 2 |   |
| 41262 | 01/20/2023 | Nadia Choi | OPS | SUP | 14.5 | new user reports |
| 41263 | 01/20/2023 | Nadia Choi | OPS | SUP | 19.5 | report fixes |
| 41264 | 01/20/2023 | Nadia Choi | P23-01 | SRC | 4 |   |
| 41265 | 01/27/2023 | Alexis Green | ADM | MTG | 2 |   |

… (4,129 more rows in the original file)
