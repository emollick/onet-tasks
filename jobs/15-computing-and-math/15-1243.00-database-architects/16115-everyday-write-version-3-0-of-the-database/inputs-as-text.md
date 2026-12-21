# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-1470\_Telemetry\_History\_Requirements\_Notes.docx

[Open the file](inputs/CHG-1470_Telemetry_History_Requirements_Notes.docx) · Word document, 38 KB

#### Telemetry history: requirements notes

Meeting of Wednesday, October 7, 2026, shop conference room, Salina. Present: Patricia Thomas, Bryan Burke, Sharon Austin, Tamika OBrien, Carmen Brooks, Lorraine Owens, Sergio Sullivan. Notes by Janet Lewis. Change number CHG-1470.

##### What we agreed

- We keep only 90 days of truck and trailer readings today. A new database, TelemetryHist, will hold the older readings. It goes live Monday, January 4, 2027.

- Three tables come across in full detail: PositionPing and EngineReading from Telematics, and TempReading from ReeferMon. Hours-of-service records stay where they are under the 7-month rule. Raw vendor messages are not kept.

- History starts with the 90 days on hand at go-live. We are not buying back older data from the vendors.

- The 90-day live window in Telematics and ReeferMon does not change. The dispatch map keeps reading those.

- Yesterday's readings need to be there when people come in. 6:00 a.m. is fine. Nobody needs today's data from history.

##### What each group needs

| **Group**                                                | **Data**                        | **Keep**                                              | **How they use it**                                                                                                                                                                                            |
|----------------------------------------------------------|---------------------------------|-------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Safety and claims (Carmen Brooks, owner of the database) | Position, with speed and driver | 36 months                                             | One truck, usually one day, after a crash or a complaint. A few requests a week. Answer within a minute.                                                                                                       |
| Operations and customer service (Lorraine Owens)         | Trailer temperatures            | 24 months, to match the frozen shipper contracts      | One trailer, pickup to delivery, for a load number. The customer is often on the phone, so under 10 seconds. Load and stop times come from FleetDW.                                                            |
| Shop (Sergio Sullivan)                                   | Engine readings                 | 18 months, to cover the longest engine warranty claim | One truck over several weeks for a warranty claim. Once a month, a fault pattern across the whole fleet; that one can take a few minutes. Daily engine totals are already in FleetDW and cover anything older. |

##### Points raised

- Legal holds. When a claim is open, Carmen must be able to keep the readings for that truck or trailer and those dates past the normal cut-off until she releases them. There are six to ten open at a time, most covering one or two days.

- Who sees what. Only Safety sees which driver was in the truck. Shop and Operations do not need driver on anything. Operations sees temperatures only. Shop sees engine readings only.

- People will use it through SSRS reports on GCSQLP02, the same as everything else. No direct query access to GCSQLP03.

- Fleet size. The inventory figures are for today's 186 tractors and 292 trailers. Lorraine has 24 more tractors and 38 more trailers arriving by March, so plan for 210 and 330. Readings per unit stay the same.

- Late data. The ELD and reefer vendors can deliver readings up to 72 hours late when a truck has been out of coverage.

- Load time. Sharon copied one full day of all three tables to a scratch database on GCSQLP02: 11 minutes. She would allow 20 at the larger fleet size.

- Storage. Tamika places the array order on November 6 and will take the figures from the capacity section of DB-ARCH-001.

## DB-ARCH-001\_Database\_Architecture\_v2.2.docx

[Open the file](inputs/DB-ARCH-001_Database_Architecture_v2.2.docx) · Word document, 219 KB

Gypsum Creek Refrigerated Lines, Inc., Salina, Kansas

| **Document** | **Version** | **Issued**   | **Owner**                       | **Approved by**                 |
|--------------|-------------|--------------|---------------------------------|---------------------------------|
| DB-ARCH-001  | 2.2         | May 28, 2024 | Bryan Burke, Database Architect | Patricia Thomas, Director of IT |

#### 1. Purpose and readers

This document describes how the company's production databases are arranged: which servers they run on, what each one is for, how data moves between them, how they are secured, how long data is kept and how much room they need. It also records why the main choices were made. It is written for the IT team, for new staff and contractors, and for the outside auditors, who ask for it each November.

It covers SQL Server only. Backup schedules and restore steps are in the DBA runbook. Table-level data dictionaries are kept with each database. The rules that this environment is held to are in DB-STD-004, Database Platform Standards.

#### 2. Environment at a glance

Four production servers and one test server run in the Salina data room as virtual machines. Order-to-cash work, fleet feeds and reporting are kept apart so that a heavy report or a stalled vendor feed cannot slow dispatch. Reporting is refreshed once a night.

(picture)

Figure 1. Production databases and scheduled data flows, May 2024

#### 3. Servers and instances

| **Server** | **Role**                                       | **SQL Server** | **Windows** | **vCPU** | **RAM (GB)** |
|------------|------------------------------------------------|----------------|-------------|----------|--------------|
| GCSQLP01   | Production: order-to-cash, settlements, portal | 2019 Standard  | 2019        | 16       | 160          |
| GCSQLP02   | Production: warehouse and reports              | 2022 Standard  | 2022        | 16       | 128          |
| GCSQLP03   | Production: fleet feeds and integration        | 2019 Standard  | 2019        | 8        | 64           |
| GCSQLP04   | Production: shop system only. To be retired    | 2014 Standard  | 2012 R2     | 4        | 32           |
| GCSQLT01   | Test and development                           | 2019 Developer | 2019        | 8        | 64           |

Each server runs one default instance. There is no Enterprise edition in use (see AD-04).

#### 4. Database catalogue

Tiers and classes are defined in DB-STD-004. Every instance also has a small DBAdmin database for backup and maintenance jobs, which is not listed.

| **Database**       | **Server** | **What it holds**                                                                              | **Business owner**                 | **Tier** | **Class**    | **Data (GB)** |
|--------------------|------------|------------------------------------------------------------------------------------------------|------------------------------------|----------|--------------|---------------|
| TMS_Prod           | P01        | Orders, dispatch, stops, tractor and trailer master, invoices. Vendor database                 | Lorraine Owens, Operations         | 1        | Internal     | 330           |
| TMS_Docs           | P01        | Scanned bills of lading and delivery receipts. Vendor database                                 | Lorraine Owens, Operations         | 1        | Internal     | 470           |
| Settlements        | P01        | Driver pay by trip, deductions, escrow                                                         | Christine King, Finance            | 1        | Confidential | 45            |
| PayrollHR          | P01        | Employee master and payroll history                                                            | Christine King, Finance            | 2        | Confidential | 38            |
| CustomerPortal     | P01        | Read copy of order status for the customer web portal, plus portal accounts and saved searches | Lorraine Owens, Operations         | 2        | Internal     | 14            |
| ODS_Staging        | P01        | Nightly landing copies for the warehouse                                                       | Janet Lewis, Business Intelligence | 3        | Confidential | 84            |
| FleetDW            | P02        | Warehouse: loads, stops, trips, fuel, shop cost, driver pay. Keeps history the sources do not  | Janet Lewis, Business Intelligence | 2        | Confidential | 318           |
| ReportServer       | P02        | SSRS catalogue and subscriptions                                                               | Janet Lewis, Business Intelligence | 2        | Internal     | 3             |
| ReportServerTempDB | P02        | SSRS session cache. SSRS rebuilds it, so it is not backed up                                   | Janet Lewis, Business Intelligence | 3        | Internal     | 2             |
| Telematics         | P03        | Live ELD feed: positions, engine readings, hours of service                                    | Carmen Brooks, Safety              | 1        | Confidential | 52            |
| ReeferMon          | P03        | Live trailer temperature feed and alarms                                                       | Lorraine Owens, Operations         | 1        | Internal     | 5             |
| FuelCards          | P03        | Fuel card transactions and limits                                                              | Christine King, Finance            | 2        | Internal     | 9             |
| IntegrationHub     | P03        | EDI tenders, status messages and invoices in and out                                           | Tamika OBrien, Infrastructure      | 1        | Internal     | 13            |
| FleetMaint         | P04        | Shop work orders, parts, inspections. Vendor database                                          | Sergio Sullivan, Maintenance       | 2        | Internal     | 70            |

GCSQLT01 holds TMS_Test, FleetDW_Dev and Telematics_Dev, restored every Sunday with driver details masked.

#### 5. Data movement

##### 5.1 Scheduled flows

| **No.** | **From**                   | **To**              | **When**         | **How**                         |
|---------|----------------------------|---------------------|------------------|---------------------------------|
| DF-01   | ELD vendor API             | Telematics          | Every 5 min      | SSIS, ELD_Poll                  |
| DF-02   | Reefer vendor API          | ReeferMon           | Every 5 min      | SSIS, REEFER_Poll               |
| DF-03   | Fuel card vendor SFTP file | FuelCards           | Daily 06:15      | SSIS, FUEL_Import               |
| DF-04   | IntegrationHub             | TMS_Prod, both ways | Every 10 min     | SSIS, HUB_EDI_Exchange          |
| DF-05   | TMS_Prod                   | CustomerPortal      | Every 15 min     | Procedure, PORTAL_Refresh       |
| DF-06   | TMS_Prod                   | Settlements         | Daily 20:00      | Procedure, SET_Pull_Trips       |
| DF-07   | Settlements                | PayrollHR           | Weekly Tue 14:00 | Procedure, PAY_Load_PayrollHR   |
| DF-08   | TMS_Prod                   | ODS_Staging         | Daily 00:15      | SSIS, ODS_010_Stage_TMS         |
| DF-09   | Settlements                | ODS_Staging         | Daily 01:10      | SSIS, ODS_020_Stage_Settlements |
| DF-10   | Telematics                 | ODS_Staging         | Daily 01:25      | SSIS, ODS_030_Stage_Telematics  |
| DF-11   | FleetMaint (P04)           | ODS_Staging         | Daily 02:20      | SSIS, ODS_060_Stage_Maint_P04   |
| DF-12   | FuelCards                  | ODS_Staging         | Daily 02:15      | SSIS, ODS_050_Stage_FuelCards   |
| DF-13   | ODS_Staging                | FleetDW             | Daily 02:30      | SSIS, DW_100_Load_FleetDW       |
| DF-14   | TMS_Prod unit master       | FleetMaint (P04)    | Daily 03:30      | Procedure, FM_Sync_Units        |
| DF-15   | Production full backups    | GCSQLT01 databases  | Weekly Sun 08:00 | Restore and mask, TEST_Refresh  |

##### 5.2 Nightly sequence

Full backup of GCSQLP02 starts at 22:00. Staging starts at 00:15 and runs in the order DF-08, DF-09, DF-10, DF-12, DF-11. The warehouse load follows at 02:30 and normally ends before 04:00. Morning report packs go out at 05:30. If staging fails, the warehouse load does not start and the packs run on the previous day's data with a banner.

#### 6. Storage and capacity

##### 6.1 Layout

Data files are on D:, log files on L: and tempdb on T: on every server. TMS_Docs keeps images in FG_DOCS. FleetDW keeps dimensions in FG_DIM and facts in FG_FACT, with the large fact tables partitioned by month.

##### 6.2 Data volumes, 24 months ahead

Worked by the capacity rule in DB-STD-004. All figures in GB, as of May 20, 2024.

| **Server** | **D: size** | **Used now** | **Growth per month** | **24 months' growth** | **Needed with 20% free** | **To add** |
|------------|-------------|--------------|----------------------|-----------------------|--------------------------|------------|
| GCSQLP01   | 1,250       | 985          | 14.1                 | 338                   | 1,654                    | 500        |
| GCSQLP02   | 1,024       | 327          | 8.3                  | 199                   | 658                      | None       |
| GCSQLP03   | 768         | 86           | 0.9                  | 22                    | 135                      | None       |
| GCSQLP04   | 250         | 72           | 0.6                  | To be retired         |                          |            |

#### 7. Security

##### 7.1 Encryption

TDE is on for PayrollHR, ODS_Staging, FleetDW and Telematics. Settlements is still to be done (D-2). Full and log backups are encrypted on every server.

##### 7.2 Access

People reach data through Active Directory groups. No one has direct access to ODS_Staging except the warehouse developers.

| **Group or account**                            | **Database**          | **Role**                                     | **Who**                            |
|-------------------------------------------------|-----------------------|----------------------------------------------|------------------------------------|
| GCL\SQL-TMS_Prod-App                            | TMS_Prod, TMS_Docs    | vendor_app_role                              | TMS users, through the application |
| GCL\SQL-TMS_Prod-Read                           | TMS_Prod              | db_datareader                                | IT support                         |
| GCL\SQL-Settlements-Edit                        | Settlements           | settlement_clerk                             | Driver pay clerks                  |
| GCL\SQL-Settlements-Read                        | Settlements           | db_datareader                                | Finance                            |
| GCL\SQL-FleetDW-Ops, -Shop, -Finance            | FleetDW               | rpt_operations, rpt_maintenance, rpt_finance | Report users by department         |
| GCL\SQL-Telematics-Read, GCL\SQL-ReeferMon-Read | Telematics, ReeferMon | live_map_reader                              | Dispatch map                       |
| GCL\SQL-FleetMaint-Read                         | FleetMaint            | db_datareader                                | Shop supervisors                   |
| GCL\SQL-FuelCards-Read                          | FuelCards             | db_datareader                                | Finance                            |

##### 7.3 Service accounts and links

GCL\svc_sql_etl runs all scheduled data flows. GCL\svc_sqlagent runs maintenance. GCL\svc_ssrs runs reports. GCL\svc_edi runs the EDI translator. GCL\svc_fleetmaint runs the shop application. GCSQLP02 has linked servers to P01, P03 and P04, all using the calling service account. There are no SQL logins in use by applications.

#### 8. Retention

| **Database**           | **Data**                    | **Kept**                        | **How it is removed**           |
|------------------------|-----------------------------|---------------------------------|---------------------------------|
| Telematics             | Positions, engine readings  | 90 days                         | TEL_Purge_90d, nightly 01:30    |
| Telematics             | Raw vendor messages         | 30 days                         | TEL_Purge_90d, nightly 01:30    |
| Telematics             | Hours-of-service records    | 7 months (federal rule is 6)    | TEL_Purge_HOS, monthly          |
| ReeferMon              | Temperatures and alarms     | 90 days                         | REEFER_Purge_90d, nightly 01:50 |
| TMS_Docs               | Document images             | 7 years                         | Vendor archive tool, yearly     |
| Settlements, PayrollHR | All                         | 7 years                         | Yearly, by Finance request      |
| FuelCards              | Transactions                | 3 years                         | Yearly, by Finance request      |
| FleetMaint             | Work orders and inspections | Life of the unit plus 18 months | Vendor tool, yearly             |
| ODS_Staging            | Landing copies              | 14 days                         | Truncated by the stage packages |
| FleetDW                | All facts                   | No limit                        | Not removed                     |

#### 9. Architecture decisions

**AD-01. Separate servers by workload (2017, confirmed 2022).** Order-to-cash, fleet feeds and reporting each have their own server. One server would have been cheaper to license, but reports had twice slowed dispatch at month end. The cost is more links and more nightly copying.

**AD-02. Load the warehouse through a staging database (2022).** Reports never read production tables. Staging takes one short pull per source, and the transforms run on copies. Reports are therefore up to a day old, which the departments accepted.

**AD-03. Keep 90 days of live telemetry (2021).** The feed tables are written all day and serve the dispatch map. Keeping them short keeps them quick. Anything older is lost apart from trip and hours totals in FleetDW. Revisit if claims or customers need more.

**AD-04. Stay on Standard edition (2022).** Partitioning, compression and TDE are all in Standard. The limits we watch are 128 GB of buffer pool per instance and reduced parallelism on columnstore.

**AD-05. Keep document images in their own database (2017).** TMS_Docs can be backed up, moved and grown without touching TMS_Prod.

**AD-06. Encrypt by classification (2023).** TDE follows the Confidential class and not each owner's request. It costs a few percent of CPU.

**AD-07. Move the shop system and retire GCSQLP04 (2024).** FleetMaint will move to GCSQLP03 once the vendor supports SQL Server 2019. It is a fleet system and small enough to share that server.

#### 10. Deviations from standard

| **No.** | **Deviation**                                                          | **Effect**                                      | **Plan**                              | **Status** |
|---------|------------------------------------------------------------------------|-------------------------------------------------|---------------------------------------|------------|
| D-1     | ODS_Staging runs on GCSQLP01, beside Tier 1 databases                  | Nightly stage load competes with night dispatch | Move to GCSQLP02, summer 2024         | Open       |
| D-2     | Settlements is Confidential but not encrypted                          | Driver pay readable from a stolen data file     | Turn on TDE, July 2024                | Open       |
| D-3     | GCSQLP04 runs SQL Server 2014, out of extended support on July 9, 2024 | No security fixes after that date               | Retire after FleetMaint moves (AD-07) | Open       |
| D-4     | FuelCards log file is on D: of GCSQLP03                                | Log and data compete for one volume             | Move at next maintenance window       | Open       |

#### 11. Revision history

| **Version** | **Date**         | **By**      | **Change**                                         |
|-------------|------------------|-------------|----------------------------------------------------|
| 1.0         | March 2018       | Bryan Burke | First issue                                        |
| 2.0         | December 9, 2022 | Bryan Burke | GCSQLP02 and FleetDW added                         |
| 2.1         | June 14, 2023    | Bryan Burke | Classification and TDE (AD-06)                     |
| 2.2         | May 28, 2024     | Bryan Burke | Capacity refreshed, AD-07 added, deviations listed |

## DB-STD-004\_Database\_Platform\_Standards\_rev5.pdf

[Open the file](inputs/DB-STD-004_Database_Platform_Standards_rev5.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
DB-STD-004 rev 5
Page 1
Database Platform Standards
Gypsum Creek Refrigerated Lines, Inc.  |  DB-STD-004  |  Revision 5  |  Effective March 21, 2026  |  Owner: Bryan Burke
These rules apply to every production database on SQL Server. Test and development databases are outside them,
apart from the masking rule in section 2. An approved departure is recorded in the change log under category
Exception. Anything else that departs from this page is listed as a deviation in DB-ARCH-001 until it is fixed.
1. Service tiers
Tier
Use it when
Data loss (RPO)
Back in service
(RTO)
Recovery model
1
Trucks stop, or drivers cannot be dispatched or
logged, while it is down
15 minutes
4 hours
FULL, log backup
every 15 min
2
The company can work a day without it, but the
data cannot be rebuilt from another system
1 hour
1 business day
FULL, log backup at
least hourly
3
The data can be rebuilt from another database
we hold
Last nightly full
3 business days
SIMPLE
2. Data classification
Confidential: anything that ties a named or numbered driver to pay, medical status, violations, hours or location.
Internal: everything else. A database takes the highest class of any data in it. Confidential production databases use
transparent data encryption (TDE). Driver identity is masked in test copies.
A vendor image or order database is classed Internal when the vendor application controls access to driver fields.
3. Placement
Databases are placed by workload. GCSQLP01 runs order-to-cash. GCSQLP02 runs staging, warehouse, reporting
and history. GCSQLP03 runs fleet systems and inbound feeds. Reporting and history workloads stay off any instance
that hosts a Tier 1 database. Users and report tools never query a Tier 1 telemetry feed database for anything older
than the live window.
4. Database settings
Compatibility level matches the instance version. Page verify is CHECKSUM. Database owner is sa (the sa login is
disabled). File growth is a fixed size, not a percentage.
5. Physical layout
Data files go on D: (SQLData), log files on L: (SQLLog), tempdb on T:. Databases over 250 GB split large tables or
images into their own filegroups. User tables over 100 million rows are partitioned.
6. History databases
Partition by calendar month on the time the event happened. Expire data by truncating or switching out whole
partitions, not by DELETE, and keep at least three empty partitions ahead. PAGE compression is the default.
Columnstore may be used where the main use is wide scans. Whichever is chosen, capacity is planned on the PAGE
figure.
A history load is incremental, can be rerun without creating duplicates, and records how far it has got. A purge on the
source must not remove a row until the history load has confirmed it.
7. Capacity planning
For each production data volume (D:), project 24 months ahead:

--- page 2 of 2 ---
DB-STD-004 rev 5
Page 2
Step
Rule
a
Start with the space used on the volume today.
b
Add 24 months of growth for the databases already on it. Monthly growth is the change in data file size over the last 12
month-ends divided by 12. For a newer database use the months it has.
c
Add each planned database. Where it has a fixed retention period, count it at full retention size from day one, indexes
included.
d
Divide by 0.80, so that 20% is still free at the end of the period.
e
If the result is more than the volume holds, round the shortfall up to the next 250 GB. The storage array is extended in
250 GB steps.
1 GB is 1,024 MB. Log and tempdb volumes are extended only when more than 70% used.
8. Access
People get access through Active Directory groups named GCL\SQL-Database-Purpose, mapped to a database role
with only the rights it needs. No individual accounts. Application accounts do not hold db_owner. SQL logins are
allowed only for an application that cannot use Windows authentication, and are listed in DB-ARCH-001.
Linked servers use the calling service account (self-mapping). Fixed SQL logins are not used on linked servers.
Remove a linked server when the server it points to is retired.
9. Data movement
Every scheduled flow between databases or to an outside party has a DF number in DB-ARCH-001. Flow numbers
are never reused. The warehouse and history databases are loaded by pull, under GCL\svc_sql_etl.
10. Nightly window
The GCSQLP02 batch window is 22:00 to 05:30, when the morning report packs start. A new job on GCSQLP02
goes in an open slot, at least 15 minutes clear of the 30-day maximum finish of the job before it and of the start of the
job after it.
```

## DB\_Change\_Log\_2024-05\_to\_2026-10.csv

[Open the file](inputs/DB_Change_Log_2024-05_to_2026-10.csv) · CSV table, 4 KB

| change\_no | date | system | category | requested\_by | summary | status |
|---|---|---|---|---|---|---|
| CHG-1188 | 2024-05-28 | DBA | Document | Bryan Burke | DB-ARCH-001 v2.2 issued | Closed |
| CHG-1203 | 2024-06-15 | GCSQLP01 | Patch | Sharon Austin | Windows and SQL cumulative updates, all production servers | Closed |
| CHG-1217 | 2024-07-13 | GCSQLP01 | Security | Christine King | TDE turned on for Settlements. Closes deviation D-2 in DB-ARCH-001 | Closed |
| CHG-1231 | 2024-08-10 | GCSQLP01 | Storage | Tamika OBrien | D: volume extended by 500 GB (1,250 to 1,750) | Closed |
| CHG-1234 | 2024-08-17 | ODS\_Staging | Move | Janet Lewis | ODS\_Staging rebuilt on GCSQLP02 and dropped from GCSQLP01. Closes deviation D-1. TDE on from the start | Closed |
| CHG-1249 | 2024-09-21 | FleetDW | Index | Janet Lewis | Columnstore index rebuilt on FactStop, stale rowgroups cleared | Closed |
| CHG-1262 | 2024-10-19 | TMS\_Prod | App | Lorraine Owens | TMS vendor release 11.4 | Closed |
| CHG-1275 | 2024-11-16 | DBA | Patch | Sharon Austin | SQL cumulative updates, all production servers | Closed |
| CHG-1290 | 2025-01-11 | TMS\_Docs | Schema | Lorraine Owens | Added FG\_DOCS second file | Closed |
| CHG-1304 | 2025-02-22 | GCSQLP01 | Upgrade | Sharon Austin | In-place upgrade from SQL Server 2019 to SQL Server 2022 and Windows Server 2022. All databases to compat 160 except TMS\_Prod | Closed |
| CHG-1305 | 2025-02-22 | TMS\_Prod | Exception | Bryan Burke | Standards exception: TMS\_Prod stays at compat 150. Vendor certifies 11.x at 150 only. Review at release 12 | Approved |
| CHG-1311 | 2025-03-08 | GCSQLT01 | Upgrade | Sharon Austin | Test server rebuilt on SQL Server 2022 Developer, Windows Server 2022. Test databases restored | Closed |
| CHG-1318 | 2025-03-29 | PayrollHR | Retire | Christine King | Payroll moved to hosted payroll service. PayrollHR archived to encrypted backup (7 years, Finance safe) and dropped from GCSQLP01. Weekly settlement totals now leave as a file: PAY\_Export\_File, Tuesdays | Closed |
| CHG-1330 | 2025-04-26 | FleetDW | Schema | Janet Lewis | FactTripSegment and FactEngineDay added, fed from Telematics stage | Closed |
| CHG-1342 | 2025-05-17 | DBA | Patch | Sharon Austin | SQL cumulative updates, all production servers | Closed |
| CHG-1351 | 2025-06-14 | SafetyMart | New database | Carmen Brooks | SafetyMart created on GCSQLP02. Driver scorecards, violations, medical card dates. Owner Carmen Brooks. Tier 3 (rebuilds from FleetDW and ODS), Confidential. Rolling 36 months. Loads nightly after FleetDW | Closed |
| CHG-1358 | 2025-07-12 | CustomerPortal | App | Lorraine Owens | Portal web app 3.0, new login portal\_app | Closed |
| CHG-1366 | 2025-08-09 | GCSQLP03 | Storage | Tamika OBrien | L: volume extended by 64 GB ahead of FleetMaint move | Closed |
| CHG-1372 | 2025-09-13 | FleetMaint | Move | Sergio Sullivan | FleetMaint moved from GCSQLP04 to GCSQLP03 by backup and restore. LNK\_P01 created on P03 for the unit master sync. Stage job repointed to P03 | Closed |
| CHG-1373 | 2025-09-20 | FleetMaint | Test | Sergio Sullivan | FleetMaint\_Test added to GCSQLT01 weekly refresh | Closed |
| CHG-1379 | 2025-09-27 | GCSQLP04 | Retire | Tamika OBrien | GCSQLP04 (SQL Server 2014) shut down and VM deleted. Closes deviation D-3 | Closed |
| CHG-1391 | 2025-11-01 | DBA | Patch | Sharon Austin | SQL cumulative updates, all production servers | Closed |
| CHG-1398 | 2025-11-22 | IntegrationHub | App | Tamika OBrien | New EDI partner maps (3) | Closed |
| CHG-1407 | 2026-01-17 | FleetDW | Index | Janet Lewis | Monthly partition function extended through 2027-12 | Closed |
| CHG-1415 | 2026-02-21 | YardCheck | New database | Lorraine Owens | YardCheck created on GCSQLP03 for the gate tablet app: trailer arrivals, departures, seal numbers. Owner Lorraine Owens. Tier 2, Internal. 12 months kept. Posts trailer location to TMS\_Prod every 2 min over LNK\_P01 | Closed |
| CHG-1422 | 2026-03-21 | DBA | Document | Bryan Burke | DB-STD-004 Database Platform Standards rev 5 issued | Closed |
| CHG-1427 | 2026-04-11 | CustomerPortal | Integration | Lorraine Owens | Trailer temperatures for in-transit loads shown on the portal. LNK\_P03 created on P01, PORTAL\_TempFeed every 15 min from ReeferMon | Closed |
| CHG-1436 | 2026-05-16 | DBA | Patch | Sharon Austin | SQL cumulative updates, P01, P02 and T01 | Closed |
| CHG-1441 | 2026-06-06 | FuelCards | Integration | Christine King | Real-time fuel card API in place of daily file | Cancelled by requester |
| CHG-1449 | 2026-07-18 | TMS\_Docs | Maintenance | Lorraine Owens | Orphaned scan pages removed, 11 GB reused in place | Closed |
| CHG-1456 | 2026-08-22 | DBA | Security | Sharon Austin | Service account password rotation: svc\_sql\_etl, svc\_ssrs, svc\_fleetmaint | Closed |
| CHG-1463 | 2026-09-19 | Telematics | App | Carmen Brooks | ELD vendor API v3. No table changes | Closed |
| CHG-1470 | 2026-10-08 | TelemetryHist | New database | Patricia Thomas | Telemetry history database. Approved to design. Go-live 2027-01-04 | Open |

## SQL\_Inventory\_2026-10-12.xlsx

[Open the file](inputs/SQL_Inventory_2026-10-12.xlsx) · Excel workbook, 28 KB

**Sheet: Instances**

| instance | role | product\_version | edition | os | vcpu | ram\_gb | max\_server\_memory\_mb | maxdop | cost\_threshold | collation | pulled\_at |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GCSQLP01 | PROD | SQL Server 2022 (16.0.4225.2) | Standard (64-bit) | Windows Server 2022 | 16 | 160 | 139264 | 8 | 50 | SQL\_Latin1\_General\_CP1\_CI\_AS | 2026-10-12 08:14 |
| GCSQLP02 | PROD | SQL Server 2022 (16.0.4225.2) | Standard (64-bit) | Windows Server 2022 | 16 | 128 | 110592 | 8 | 50 | SQL\_Latin1\_General\_CP1\_CI\_AS | 2026-10-12 08:15 |
| GCSQLP03 | PROD | SQL Server 2019 (15.0.4430.1) | Standard (64-bit) | Windows Server 2019 | 8 | 64 | 53248 | 4 | 50 | SQL\_Latin1\_General\_CP1\_CI\_AS | 2026-10-12 08:17 |
| GCSQLT01 | TEST/DEV | SQL Server 2022 (16.0.4225.2) | Developer (64-bit) | Windows Server 2022 | 8 | 64 | 53248 | 4 | 50 | SQL\_Latin1\_General\_CP1\_CI\_AS | 2026-10-12 08:19 |

**Sheet: Databases**

| instance | database\_name | create\_date | compatibility\_level | recovery\_model | is\_encrypted | page\_verify | owner | state | data\_file\_mb | log\_file\_mb | last\_full\_backup | last\_log\_backup |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GCSQLP01 | TMS\_Prod | 2017-03-11 | 150 | FULL | 0 | CHECKSUM | sa | ONLINE | 448512 | 49152 | 2026-10-11 21:02 | 2026-10-12 08:00 |
| GCSQLP01 | TMS\_Docs | 2017-03-11 | 160 | FULL | 0 | CHECKSUM | sa | ONLINE | 718848 | 32768 | 2026-10-11 21:07 | 2026-10-12 08:00 |
| GCSQLP01 | Settlements | 2018-06-02 | 160 | FULL | 1 | CHECKSUM | sa | ONLINE | 65536 | 12288 | 2026-10-11 21:12 | 2026-10-12 08:00 |
| GCSQLP01 | CustomerPortal | 2020-09-19 | 160 | FULL | 0 | CHECKSUM | sa | ONLINE | 23552 | 6144 | 2026-10-11 21:17 | 2026-10-12 08:00 |
| GCSQLP01 | DBAdmin | 2017-03-11 | 160 | SIMPLE | 0 | CHECKSUM | sa | ONLINE | 4096 | 1024 | 2026-10-11 21:22 |   |
| GCSQLP02 | ODS\_Staging | 2024-08-17 | 160 | SIMPLE | 1 | CHECKSUM | sa | ONLINE | 94208 | 24576 | 2026-10-11 22:05 |   |
| GCSQLP02 | FleetDW | 2022-11-05 | 160 | FULL | 1 | CHECKSUM | sa | ONLINE | 618496 | 65536 | 2026-10-11 22:10 | 2026-10-12 08:00 |
| GCSQLP02 | SafetyMart | 2025-06-14 | 160 | SIMPLE | 0 | CHECKSUM | sa | ONLINE | 14336 | 4096 | 2026-10-11 22:15 |   |
| GCSQLP02 | ReportServer | 2022-11-05 | 160 | FULL | 0 | CHECKSUM | sa | ONLINE | 3072 | 1024 | 2026-10-11 22:20 | 2026-10-12 08:00 |
| GCSQLP02 | ReportServerTempDB | 2022-11-05 | 160 | SIMPLE | 0 | CHECKSUM | sa | ONLINE | 2048 | 1024 |   |   |
| GCSQLP02 | DBAdmin | 2022-11-05 | 160 | SIMPLE | 0 | CHECKSUM | sa | ONLINE | 4096 | 1024 | 2026-10-11 22:08 |   |
| GCSQLP03 | Telematics | 2021-04-24 | 150 | FULL | 1 | CHECKSUM | sa | ONLINE | 65536 | 24576 | 2026-10-11 23:13 | 2026-10-12 08:00 |
| GCSQLP03 | ReeferMon | 2021-04-24 | 150 | FULL | 0 | CHECKSUM | sa | ONLINE | 6144 | 4096 | 2026-10-11 23:18 | 2026-10-12 08:00 |
| GCSQLP03 | FleetMaint | 2025-09-13 | 120 | SIMPLE | 0 | TORN\_PAGE\_DETECTION | GCL\\svc\_fleetmaint | ONLINE | 90112 | 8192 | 2026-10-11 23:23 |   |
| GCSQLP03 | FuelCards | 2021-04-24 | 150 | FULL | 0 | CHECKSUM | sa | ONLINE | 12288 | 3072 | 2026-10-11 23:06 | 2026-10-12 08:00 |
| GCSQLP03 | IntegrationHub | 2021-04-24 | 150 | FULL | 0 | CHECKSUM | sa | ONLINE | 19456 | 8192 | 2026-10-11 23:11 | 2026-10-12 08:00 |
| GCSQLP03 | YardCheck | 2026-02-21 | 150 | FULL | 0 | CHECKSUM | sa | ONLINE | 3072 | 1024 | 2026-10-11 23:16 | 2026-10-12 08:00 |
| GCSQLP03 | DBAdmin | 2021-04-24 | 150 | SIMPLE | 0 | CHECKSUM | sa | ONLINE | 4096 | 1024 | 2026-10-11 23:21 |   |
| GCSQLT01 | TMS\_Test | 2025-03-08 | 150 | SIMPLE | 0 | CHECKSUM | sa | ONLINE | 448512 | 16384 |   |   |
| GCSQLT01 | FleetDW\_Dev | 2025-03-08 | 160 | SIMPLE | 0 | CHECKSUM | sa | ONLINE | 163840 | 16384 |   |   |
| GCSQLT01 | Telematics\_Dev | 2025-03-08 | 150 | SIMPLE | 0 | CHECKSUM | sa | ONLINE | 22528 | 4096 |   |   |
| GCSQLT01 | FleetMaint\_Test | 2025-09-20 | 120 | SIMPLE | 0 | CHECKSUM | sa | ONLINE | 90112 | 8192 |   |   |
| GCSQLT01 | DBAdmin | 2025-03-08 | 160 | SIMPLE | 0 | CHECKSUM | sa | ONLINE | 2048 | 1024 |   |   |

**Sheet: Files**

| instance | database\_name | logical\_name | type | filegroup | physical\_name | size\_mb | growth\_mb |
|---|---|---|---|---|---|---|---|
| GCSQLP01 | TMS\_Prod | TMS\_Prod | ROWS | PRIMARY | D:\\SQLData\\TMS\_Prod.mdf | 278080 | 1024 |
| GCSQLP01 | TMS\_Prod | TMS\_Prod\_ix1 | ROWS | FG\_INDEX | D:\\SQLData\\TMS\_Prod\_ix1.ndf | 170432 | 1024 |
| GCSQLP01 | TMS\_Prod | TMS\_Prod\_log | LOG |   | L:\\SQLLog\\TMS\_Prod\_log.ldf | 49152 | 512 |
| GCSQLP01 | TMS\_Docs | TMS\_Docs | ROWS | PRIMARY | D:\\SQLData\\TMS\_Docs.mdf | 7168 | 1024 |
| GCSQLP01 | TMS\_Docs | TMS\_Docs\_img1 | ROWS | FG\_DOCS | D:\\SQLData\\TMS\_Docs\_img1.ndf | 359424 | 1024 |
| GCSQLP01 | TMS\_Docs | TMS\_Docs\_img2 | ROWS | FG\_DOCS | D:\\SQLData\\TMS\_Docs\_img2.ndf | 352256 | 1024 |
| GCSQLP01 | TMS\_Docs | TMS\_Docs\_log | LOG |   | L:\\SQLLog\\TMS\_Docs\_log.ldf | 32768 | 512 |
| GCSQLP01 | Settlements | Settlements | ROWS | PRIMARY | D:\\SQLData\\Settlements.mdf | 65536 | 1024 |
| GCSQLP01 | Settlements | Settlements\_log | LOG |   | L:\\SQLLog\\Settlements\_log.ldf | 12288 | 512 |
| GCSQLP01 | CustomerPortal | CustomerPortal | ROWS | PRIMARY | D:\\SQLData\\CustomerPortal.mdf | 23552 | 256 |
| GCSQLP01 | CustomerPortal | CustomerPortal\_log | LOG |   | L:\\SQLLog\\CustomerPortal\_log.ldf | 6144 | 512 |
| GCSQLP01 | DBAdmin | DBAdmin | ROWS | PRIMARY | D:\\SQLData\\DBAdmin.mdf | 4096 | 256 |
| GCSQLP01 | DBAdmin | DBAdmin\_log | LOG |   | L:\\SQLLog\\DBAdmin\_log.ldf | 1024 | 512 |
| GCSQLP02 | ODS\_Staging | ODS\_Staging | ROWS | PRIMARY | D:\\SQLData\\ODS\_Staging.mdf | 94208 | 1024 |
| GCSQLP02 | ODS\_Staging | ODS\_Staging\_log | LOG |   | L:\\SQLLog\\ODS\_Staging\_log.ldf | 24576 | 512 |
| GCSQLP02 | FleetDW | FleetDW | ROWS | PRIMARY | D:\\SQLData\\FleetDW.mdf | 24768 | 1024 |
| GCSQLP02 | FleetDW | FleetDW\_dim1 | ROWS | FG\_DIM | D:\\SQLData\\FleetDW\_dim1.ndf | 37120 | 1024 |
| GCSQLP02 | FleetDW | FleetDW\_fact1 | ROWS | FG\_FACT | D:\\SQLData\\FleetDW\_fact1.ndf | 278336 | 1024 |
| GCSQLP02 | FleetDW | FleetDW\_fact2 | ROWS | FG\_FACT | D:\\SQLData\\FleetDW\_fact2.ndf | 278272 | 1024 |
| GCSQLP02 | FleetDW | FleetDW\_log | LOG |   | L:\\SQLLog\\FleetDW\_log.ldf | 65536 | 512 |
| GCSQLP02 | SafetyMart | SafetyMart | ROWS | PRIMARY | D:\\SQLData\\SafetyMart.mdf | 14336 | 256 |
| GCSQLP02 | SafetyMart | SafetyMart\_log | LOG |   | L:\\SQLLog\\SafetyMart\_log.ldf | 4096 | 512 |
| GCSQLP02 | ReportServer | ReportServer | ROWS | PRIMARY | D:\\SQLData\\ReportServer.mdf | 3072 | 256 |
| GCSQLP02 | ReportServer | ReportServer\_log | LOG |   | L:\\SQLLog\\ReportServer\_log.ldf | 1024 | 512 |
| GCSQLP02 | ReportServerTempDB | ReportServerTempDB | ROWS | PRIMARY | D:\\SQLData\\ReportServerTempDB.mdf | 2048 | 256 |
| GCSQLP02 | ReportServerTempDB | ReportServerTempDB\_log | LOG |   | L:\\SQLLog\\ReportServerTempDB\_log.ldf | 1024 | 512 |
| GCSQLP02 | DBAdmin | DBAdmin | ROWS | PRIMARY | D:\\SQLData\\DBAdmin.mdf | 4096 | 256 |
| GCSQLP02 | DBAdmin | DBAdmin\_log | LOG |   | L:\\SQLLog\\DBAdmin\_log.ldf | 1024 | 512 |
| GCSQLP03 | Telematics | Telematics | ROWS | PRIMARY | D:\\SQLData\\Telematics.mdf | 65536 | 1024 |
| GCSQLP03 | Telematics | Telematics\_log | LOG |   | L:\\SQLLog\\Telematics\_log.ldf | 24576 | 512 |
| GCSQLP03 | ReeferMon | ReeferMon | ROWS | PRIMARY | D:\\SQLData\\ReeferMon.mdf | 6144 | 256 |
| GCSQLP03 | ReeferMon | ReeferMon\_log | LOG |   | L:\\SQLLog\\ReeferMon\_log.ldf | 4096 | 512 |
| GCSQLP03 | FleetMaint | FleetMaint | ROWS | PRIMARY | D:\\SQLData\\FleetMaint.mdf | 90112 | 1024 |
| GCSQLP03 | FleetMaint | FleetMaint\_log | LOG |   | L:\\SQLLog\\FleetMaint\_log.ldf | 8192 | 512 |
| GCSQLP03 | FuelCards | FuelCards | ROWS | PRIMARY | D:\\SQLData\\FuelCards.mdf | 12288 | 256 |
| GCSQLP03 | FuelCards | FuelCards\_log | LOG |   | D:\\SQLData\\FuelCards\_log.ldf | 3072 | 512 |
| GCSQLP03 | IntegrationHub | IntegrationHub | ROWS | PRIMARY | D:\\SQLData\\IntegrationHub.mdf | 19456 | 256 |
| GCSQLP03 | IntegrationHub | IntegrationHub\_log | LOG |   | L:\\SQLLog\\IntegrationHub\_log.ldf | 8192 | 512 |
| GCSQLP03 | YardCheck | YardCheck | ROWS | PRIMARY | D:\\SQLData\\YardCheck.mdf | 3072 | 256 |
| GCSQLP03 | YardCheck | YardCheck\_log | LOG |   | L:\\SQLLog\\YardCheck\_log.ldf | 1024 | 512 |
| GCSQLP03 | DBAdmin | DBAdmin | ROWS | PRIMARY | D:\\SQLData\\DBAdmin.mdf | 4096 | 256 |
| GCSQLP03 | DBAdmin | DBAdmin\_log | LOG |   | L:\\SQLLog\\DBAdmin\_log.ldf | 1024 | 512 |
| GCSQLT01 | TMS\_Test | TMS\_Test | ROWS | PRIMARY | D:\\SQLData\\TMS\_Test.mdf | 448512 | 1024 |
| GCSQLT01 | TMS\_Test | TMS\_Test\_log | LOG |   | L:\\SQLLog\\TMS\_Test\_log.ldf | 16384 | 512 |
| GCSQLT01 | FleetDW\_Dev | FleetDW\_Dev | ROWS | PRIMARY | D:\\SQLData\\FleetDW\_Dev.mdf | 163840 | 1024 |
| GCSQLT01 | FleetDW\_Dev | FleetDW\_Dev\_log | LOG |   | L:\\SQLLog\\FleetDW\_Dev\_log.ldf | 16384 | 512 |
| GCSQLT01 | Telematics\_Dev | Telematics\_Dev | ROWS | PRIMARY | D:\\SQLData\\Telematics\_Dev.mdf | 22528 | 256 |
| GCSQLT01 | Telematics\_Dev | Telematics\_Dev\_log | LOG |   | L:\\SQLLog\\Telematics\_Dev\_log.ldf | 4096 | 512 |
| GCSQLT01 | FleetMaint\_Test | FleetMaint\_Test | ROWS | PRIMARY | D:\\SQLData\\FleetMaint\_Test.mdf | 90112 | 1024 |
| GCSQLT01 | FleetMaint\_Test | FleetMaint\_Test\_log | LOG |   | L:\\SQLLog\\FleetMaint\_Test\_log.ldf | 8192 | 512 |
| GCSQLT01 | DBAdmin | DBAdmin | ROWS | PRIMARY | D:\\SQLData\\DBAdmin.mdf | 2048 | 256 |
| GCSQLT01 | DBAdmin | DBAdmin\_log | LOG |   | L:\\SQLLog\\DBAdmin\_log.ldf | 1024 | 512 |

**Sheet: Volumes**

| instance | drive | label | capacity\_gb | used\_gb | free\_gb |
|---|---|---|---|---|---|
| GCSQLP01 | D: | SQLData | 1750 | 1231 | 519 |
| GCSQLP01 | L: | SQLLog | 256 | 99 | 157 |
| GCSQLP01 | T: | TempDB | 128 | 64 | 64 |
| GCSQLP02 | D: | SQLData | 1024 | 719 | 305 |
| GCSQLP02 | L: | SQLLog | 256 | 95 | 161 |
| GCSQLP02 | T: | TempDB | 200 | 96 | 104 |
| GCSQLP03 | D: | SQLData | 768 | 199 | 569 |
| GCSQLP03 | L: | SQLLog | 128 | 46 | 82 |
| GCSQLP03 | T: | TempDB | 100 | 40 | 60 |
| GCSQLT01 | D: | SQLData | 1024 | 710 | 314 |
| GCSQLT01 | L: | SQLLog | 128 | 45 | 83 |
| GCSQLT01 | T: | TempDB | 64 | 24 | 40 |

**Sheet: SizeHistory**

| month\_end | instance | database\_name | data\_file\_mb |
|---|---|---|---|
| 2025-09-30 | GCSQLP01 | TMS\_Prod | 406720 |
| 2025-09-30 | GCSQLP01 | TMS\_Docs | 622976 |
| 2025-09-30 | GCSQLP01 | Settlements | 58176 |
| 2025-09-30 | GCSQLP01 | CustomerPortal | 18624 |
| 2025-09-30 | GCSQLP01 | DBAdmin | 4096 |
| 2025-09-30 | GCSQLP02 | ODS\_Staging | 81920 |
| 2025-09-30 | GCSQLP02 | FleetDW | 407168 |
| 2025-09-30 | GCSQLP02 | SafetyMart | 8192 |
| 2025-09-30 | GCSQLP02 | ReportServer | 3072 |
| 2025-09-30 | GCSQLP02 | ReportServerTempDB | 2048 |
| 2025-09-30 | GCSQLP02 | DBAdmin | 4096 |
| 2025-09-30 | GCSQLP03 | Telematics | 63104 |
| 2025-09-30 | GCSQLP03 | ReeferMon | 6144 |
| 2025-09-30 | GCSQLP03 | FleetMaint | 79040 |
| 2025-09-30 | GCSQLP03 | FuelCards | 11072 |
| 2025-09-30 | GCSQLP03 | IntegrationHub | 17024 |
| 2025-09-30 | GCSQLP03 | DBAdmin | 4096 |
| 2025-10-31 | GCSQLP01 | TMS\_Prod | 409920 |
| 2025-10-31 | GCSQLP01 | TMS\_Docs | 631872 |
| 2025-10-31 | GCSQLP01 | Settlements | 58560 |
| 2025-10-31 | GCSQLP01 | CustomerPortal | 19200 |
| 2025-10-31 | GCSQLP01 | DBAdmin | 4096 |
| 2025-10-31 | GCSQLP02 | ODS\_Staging | 82880 |
| 2025-10-31 | GCSQLP02 | FleetDW | 429440 |
| 2025-10-31 | GCSQLP02 | SafetyMart | 8576 |
| 2025-10-31 | GCSQLP02 | ReportServer | 3072 |
| 2025-10-31 | GCSQLP02 | ReportServerTempDB | 2048 |
| 2025-10-31 | GCSQLP02 | DBAdmin | 4096 |
| 2025-10-31 | GCSQLP03 | Telematics | 63296 |
| 2025-10-31 | GCSQLP03 | ReeferMon | 6144 |
| 2025-10-31 | GCSQLP03 | FleetMaint | 79872 |
| 2025-10-31 | GCSQLP03 | FuelCards | 11136 |
| 2025-10-31 | GCSQLP03 | IntegrationHub | 17280 |
| 2025-10-31 | GCSQLP03 | DBAdmin | 4096 |
| 2025-11-30 | GCSQLP01 | TMS\_Prod | 413056 |
| 2025-11-30 | GCSQLP01 | TMS\_Docs | 640896 |
| 2025-11-30 | GCSQLP01 | Settlements | 59520 |
| 2025-11-30 | GCSQLP01 | CustomerPortal | 19328 |
| 2025-11-30 | GCSQLP01 | DBAdmin | 4096 |
| 2025-11-30 | GCSQLP02 | ODS\_Staging | 84096 |
| 2025-11-30 | GCSQLP02 | FleetDW | 444288 |
| 2025-11-30 | GCSQLP02 | SafetyMart | 9344 |
| 2025-11-30 | GCSQLP02 | ReportServer | 3072 |
| 2025-11-30 | GCSQLP02 | ReportServerTempDB | 2048 |
| 2025-11-30 | GCSQLP02 | DBAdmin | 4096 |
| 2025-11-30 | GCSQLP03 | Telematics | 63488 |
| 2025-11-30 | GCSQLP03 | ReeferMon | 6144 |
| 2025-11-30 | GCSQLP03 | FleetMaint | 81152 |
| 2025-11-30 | GCSQLP03 | FuelCards | 11264 |
| 2025-11-30 | GCSQLP03 | IntegrationHub | 17472 |
| 2025-11-30 | GCSQLP03 | DBAdmin | 4096 |
| 2025-12-31 | GCSQLP01 | TMS\_Prod | 416384 |
| 2025-12-31 | GCSQLP01 | TMS\_Docs | 646656 |
| 2025-12-31 | GCSQLP01 | Settlements | 60160 |
| 2025-12-31 | GCSQLP01 | CustomerPortal | 19840 |
| 2025-12-31 | GCSQLP01 | DBAdmin | 4096 |
| 2025-12-31 | GCSQLP02 | ODS\_Staging | 84992 |
| 2025-12-31 | GCSQLP02 | FleetDW | 457792 |
| 2025-12-31 | GCSQLP02 | SafetyMart | 9792 |

… (170 more rows in the original file)

**Sheet: AgentJobs**

| instance | job\_name | enabled | schedule | avg\_min\_30d | max\_min\_30d | last\_run\_date | last\_outcome | run\_as | step\_command |
|---|---|---|---|---|---|---|---|---|---|
| GCSQLP01 | PORTAL\_Refresh | 1 | Every 15 min | 1 | 3 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | EXEC CustomerPortal.load.RefreshFromTMS  -- reads TMS\_Prod order, stop, document index |
| GCSQLP01 | PORTAL\_TempFeed | 1 | Every 15 min | 1 | 2 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | EXEC CustomerPortal.load.PullTrailerTemps  -- reads LNK\_P03.ReeferMon.dbo.TempReading, in-transit loads only |
| GCSQLP01 | SET\_Pull\_Trips | 1 | Daily 20:00 | 12 | 17 | 2026-10-11 | Succeeded | GCL\\svc\_sql\_etl | EXEC Settlements.load.PullCompletedTrips  -- reads TMS\_Prod |
| GCSQLP01 | PAY\_Export\_File | 1 | Weekly Tue 14:00 | 4 | 6 | 2026-10-06 | Succeeded | GCL\\svc\_sql\_etl | SSIS: \\SSISDB\\Finance\\PayExport  -- Settlements to pipe-delimited file, SFTP to hosted payroll |
| GCSQLP01 | PAY\_Load\_PayrollHR | 0 | Weekly Tue 14:00 |   |   | 2025-03-25 | Succeeded | GCL\\svc\_sql\_etl | EXEC PayrollHR.load.FromSettlements |
| GCSQLP01 | HUB\_EDI\_Exchange | 1 | Every 10 min | 2 | 5 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | SSIS: \\SSISDB\\Integration\\EDI\_TMS  -- IntegrationHub (P03) inbound tenders to TMS\_Prod; TMS\_Prod status and invoices back to IntegrationHub |
| GCSQLP01 | DBA\_Backup\_Full | 1 | Daily 21:00 | 88 | 104 | 2026-10-11 | Succeeded | GCL\\svc\_sqlagent | EXEC DBAdmin.dbo.BackupDatabases @Type='FULL' |
| GCSQLP01 | DBA\_Backup\_Log | 1 | Every 15 min | 1 | 2 | 2026-10-12 | Succeeded | GCL\\svc\_sqlagent | EXEC DBAdmin.dbo.BackupDatabases @Type='LOG' |
| GCSQLP01 | DBA\_IndexStats | 1 | Weekly Sun 02:00 | 96 | 121 | 2026-10-11 | Succeeded | GCL\\svc\_sqlagent | EXEC DBAdmin.dbo.IndexOptimize |
| GCSQLP02 | DBA\_Backup\_Full | 1 | Daily 22:00 | 62 | 80 | 2026-10-11 | Succeeded | GCL\\svc\_sqlagent | EXEC DBAdmin.dbo.BackupDatabases @Type='FULL' |
| GCSQLP02 | DBA\_Backup\_Log | 1 | Hourly | 1 | 3 | 2026-10-12 | Succeeded | GCL\\svc\_sqlagent | EXEC DBAdmin.dbo.BackupDatabases @Type='LOG' |
| GCSQLP02 | ODS\_010\_Stage\_TMS | 1 | Daily 00:15 | 38 | 52 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | SSIS: \\SSISDB\\Warehouse\\Stage\_TMS  -- LNK\_P01.TMS\_Prod to ODS\_Staging |
| GCSQLP02 | ODS\_020\_Stage\_Settlements | 1 | Daily 01:10 | 7 | 11 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | SSIS: \\SSISDB\\Warehouse\\Stage\_Settlements  -- LNK\_P01.Settlements to ODS\_Staging |
| GCSQLP02 | ODS\_030\_Stage\_Telematics | 1 | Daily 01:25 | 26 | 33 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | SSIS: \\SSISDB\\Warehouse\\Stage\_Telematics  -- LNK\_P03.Telematics trip segments, HOS totals and engine day summary to ODS\_Staging |
| GCSQLP02 | ODS\_040\_Stage\_FleetMaint | 1 | Daily 02:00 | 9 | 14 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | SSIS: \\SSISDB\\Warehouse\\Stage\_FleetMaint  -- LNK\_P03.FleetMaint to ODS\_Staging |
| GCSQLP02 | ODS\_050\_Stage\_FuelCards | 1 | Daily 02:15 | 3 | 5 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | SSIS: \\SSISDB\\Warehouse\\Stage\_FuelCards  -- LNK\_P03.FuelCards to ODS\_Staging |
| GCSQLP02 | ODS\_060\_Stage\_Maint\_P04 | 0 | Daily 02:20 |   |   | 2025-09-13 | Succeeded | GCL\\svc\_sql\_etl | SSIS: \\SSISDB\\Warehouse\\Stage\_Maint\_P04  -- LNK\_P04.FleetMaint to ODS\_Staging |
| GCSQLP02 | DW\_100\_Load\_FleetDW | 1 | Daily 02:30 | 71 | 94 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | SSIS: \\SSISDB\\Warehouse\\Load\_FleetDW  -- ODS\_Staging to FleetDW dims then facts |
| GCSQLP02 | SM\_100\_Load\_SafetyMart | 1 | Daily 04:10 | 11 | 16 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | EXEC SafetyMart.load.NightlyBuild  -- reads FleetDW and ODS\_Staging |
| GCSQLP02 | RS\_Morning\_Subscriptions | 1 | Daily 05:30 | 14 | 22 | 2026-10-12 | Succeeded | GCL\\svc\_sqlagent | SSRS subscriptions: dispatch, safety, shop and finance morning packs |
| GCSQLP02 | DBA\_IndexStats | 1 | Weekly Sun 06:30 | 84 | 110 | 2026-10-11 | Succeeded | GCL\\svc\_sqlagent | EXEC DBAdmin.dbo.IndexOptimize |
| GCSQLP03 | ELD\_Poll | 1 | Every 5 min | 1 | 3 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | SSIS: \\SSISDB\\Telematics\\ELD\_Ingest  -- ELD vendor API to Telematics |
| GCSQLP03 | REEFER\_Poll | 1 | Every 5 min | 1 | 2 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | SSIS: \\SSISDB\\Telematics\\Reefer\_Ingest  -- reefer vendor API to ReeferMon |
| GCSQLP03 | FUEL\_Import | 1 | Daily 06:15 | 2 | 4 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | SSIS: \\SSISDB\\Finance\\FuelImport  -- fuel card vendor SFTP file to FuelCards |
| GCSQLP03 | FM\_Sync\_Units | 1 | Daily 03:30 | 2 | 3 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | EXEC FleetMaint.load.SyncUnitMaster  -- reads LNK\_P01.TMS\_Prod tractor and trailer master |
| GCSQLP03 | YARD\_to\_TMS | 1 | Every 2 min | 1 | 1 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | EXEC YardCheck.out.PostTrailerLocation  -- writes LNK\_P01.TMS\_Prod trailer location |
| GCSQLP03 | TEL\_Purge\_90d | 1 | Daily 01:30 | 19 | 27 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | EXEC Telematics.dbo.PurgeOld @Days=90  -- PositionPing, EngineReading; RawMessage @Days=30 |
| GCSQLP03 | REEFER\_Purge\_90d | 1 | Daily 01:50 | 4 | 6 | 2026-10-12 | Succeeded | GCL\\svc\_sql\_etl | EXEC ReeferMon.dbo.PurgeOld @Days=90 |
| GCSQLP03 | TEL\_Purge\_HOS | 1 | Monthly day 1 03:00 | 3 | 5 | 2026-10-01 | Succeeded | GCL\\svc\_sql\_etl | EXEC Telematics.dbo.PurgeHOS @Months=7 |
| GCSQLP03 | YARD\_Purge | 1 | Weekly Sun 04:00 | 1 | 1 | 2026-10-11 | Succeeded | GCL\\svc\_sql\_etl | EXEC YardCheck.dbo.PurgeOld @Months=12 |
| GCSQLP03 | DBA\_Backup\_Full | 1 | Daily 23:00 | 24 | 31 | 2026-10-11 | Succeeded | GCL\\svc\_sqlagent | EXEC DBAdmin.dbo.BackupDatabases @Type='FULL' |
| GCSQLP03 | DBA\_Backup\_Log | 1 | Every 15 min | 1 | 2 | 2026-10-12 | Succeeded | GCL\\svc\_sqlagent | EXEC DBAdmin.dbo.BackupDatabases @Type='LOG' |
| GCSQLP03 | DBA\_IndexStats | 1 | Weekly Sun 06:30 | 41 | 55 | 2026-10-11 | Succeeded | GCL\\svc\_sqlagent | EXEC DBAdmin.dbo.IndexOptimize |
| GCSQLT01 | TEST\_Refresh | 1 | Weekly Sun 08:00 | 214 | 251 | 2026-10-11 | Succeeded | GCL\\svc\_sqlagent | Step 1 restore last full of TMS\_Prod, Telematics (subset), FleetMaint, FleetDW (subset); step 2 EXEC DBAdmin.dbo.MaskDriverData |

**Sheet: LinkedServers**

| instance | linked\_server | data\_source | provider | login\_mapping | remote\_login | created |
|---|---|---|---|---|---|---|
| GCSQLP01 | LNK\_P03 | GCSQLP03 | MSOLEDBSQL | Service account (self) |   | 2026-04-11 |
| GCSQLP02 | LNK\_P01 | GCSQLP01 | MSOLEDBSQL | Service account (self) |   | 2022-11-05 |
| GCSQLP02 | LNK\_P03 | GCSQLP03 | MSOLEDBSQL | Service account (self) |   | 2022-11-05 |
| GCSQLP02 | LNK\_P04 | GCSQLP04 | SQLNCLI11 | Service account (self) |   | 2022-11-05 |
| GCSQLP03 | LNK\_P01 | GCSQLP01 | MSOLEDBSQL | Fixed SQL login | tms\_link | 2025-09-13 |

**Sheet: DbAccess**

| instance | database\_name | principal | principal\_type | database\_role |
|---|---|---|---|---|
| GCSQLP01 | TMS\_Prod | GCL\\SQL-TMS\_Prod-App | WINDOWS\_GROUP | vendor\_app\_role |
| GCSQLP01 | TMS\_Prod | GCL\\SQL-TMS\_Prod-Read | WINDOWS\_GROUP | db\_datareader |
| GCSQLP01 | TMS\_Prod | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_reader |
| GCSQLP01 | TMS\_Prod | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_writer |
| GCSQLP01 | TMS\_Prod | tms\_link | SQL\_LOGIN | db\_datareader |
| GCSQLP01 | TMS\_Prod | tms\_link | SQL\_LOGIN | trailer\_loc\_writer |
| GCSQLP01 | TMS\_Docs | GCL\\SQL-TMS\_Prod-App | WINDOWS\_GROUP | vendor\_app\_role |
| GCSQLP01 | Settlements | GCL\\SQL-Settlements-Edit | WINDOWS\_GROUP | settlement\_clerk |
| GCSQLP01 | Settlements | GCL\\SQL-Settlements-Read | WINDOWS\_GROUP | db\_datareader |
| GCSQLP01 | Settlements | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_reader |
| GCSQLP01 | Settlements | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_writer |
| GCSQLP01 | CustomerPortal | portal\_app | SQL\_LOGIN | db\_owner |
| GCSQLP01 | CustomerPortal | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_writer |
| GCSQLP02 | ODS\_Staging | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_writer |
| GCSQLP02 | ODS\_Staging | GCL\\SQL-ODS\_Staging-Dev | WINDOWS\_GROUP | db\_datareader |
| GCSQLP02 | FleetDW | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_writer |
| GCSQLP02 | FleetDW | GCL\\SQL-FleetDW-Ops | WINDOWS\_GROUP | rpt\_operations |
| GCSQLP02 | FleetDW | GCL\\SQL-FleetDW-Shop | WINDOWS\_GROUP | rpt\_maintenance |
| GCSQLP02 | FleetDW | GCL\\SQL-FleetDW-Finance | WINDOWS\_GROUP | rpt\_finance |
| GCSQLP02 | FleetDW | GCL\\svc\_ssrs | WINDOWS\_LOGIN | rpt\_service |
| GCSQLP02 | SafetyMart | GCL\\SQL-SafetyMart-Read | WINDOWS\_GROUP | rpt\_safety |
| GCSQLP02 | SafetyMart | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_writer |
| GCSQLP02 | SafetyMart | GCL\\svc\_ssrs | WINDOWS\_LOGIN | rpt\_service |
| GCSQLP02 | ReportServer | GCL\\svc\_ssrs | WINDOWS\_LOGIN | RSExecRole |
| GCSQLP03 | Telematics | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_writer |
| GCSQLP03 | Telematics | GCL\\SQL-Telematics-Read | WINDOWS\_GROUP | live\_map\_reader |
| GCSQLP03 | ReeferMon | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_writer |
| GCSQLP03 | ReeferMon | GCL\\SQL-ReeferMon-Read | WINDOWS\_GROUP | live\_map\_reader |
| GCSQLP03 | FleetMaint | GCL\\svc\_fleetmaint | WINDOWS\_LOGIN | vendor\_app\_role |
| GCSQLP03 | FleetMaint | GCL\\SQL-FleetMaint-Read | WINDOWS\_GROUP | db\_datareader |
| GCSQLP03 | FleetMaint | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_reader |
| GCSQLP03 | FleetMaint | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_writer |
| GCSQLP03 | FuelCards | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_writer |
| GCSQLP03 | FuelCards | GCL\\SQL-FuelCards-Read | WINDOWS\_GROUP | db\_datareader |
| GCSQLP03 | IntegrationHub | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_writer |
| GCSQLP03 | IntegrationHub | GCL\\svc\_edi | WINDOWS\_LOGIN | hub\_app |
| GCSQLP03 | YardCheck | GCL\\svc\_yardcheck | WINDOWS\_LOGIN | app\_role |
| GCSQLP03 | YardCheck | GCL\\svc\_sql\_etl | WINDOWS\_LOGIN | etl\_reader |

**Sheet: TelemetryTables**

| database\_name | table\_name | row\_count | oldest\_row\_utc | avg\_rows\_per\_day | clustered\_mb | nonclustered\_mb | bytes\_per\_row\_incl\_indexes |
|---|---|---|---|---|---|---|---|
| Telematics | PositionPing | 42623728 | 2026-07-14 06:00 | 468350 | 4553 | 1789 | 156 |
| Telematics | EngineReading | 63927795 | 2026-07-14 06:00 | 702480 | 22679 | 4024 | 438 |
| ReeferMon | TempReading | 8889918 | 2026-07-14 06:00 | 97640 | 882 | 356 | 146 |
| Telematics | RawMessage | 8714200 | 2026-09-12 06:00 | 289900 | 21940 | 610 | 2713 |
| Telematics | HosEvent | 1096300 | 2026-03-01 06:00 | 4860 | 262 | 88 | 335 |
| Telematics | TripSegment | 214800 | 2026-07-14 06:00 | 2390 | 58 | 21 | 386 |
| ReeferMon | AlarmEvent | 38900 | 2026-07-14 06:00 | 430 | 7 | 3 | 270 |

**Sheet: CompressionEstimate**

| database\_name | object\_name | index\_id | requested\_compression | size\_current\_kb | size\_requested\_kb | sample\_current\_kb | sample\_requested\_kb |
|---|---|---|---|---|---|---|---|
| Telematics | PositionPing | 1 | PAGE | 4661970 | 2377604 | 40960 | 20889 |
| Telematics | PositionPing | 2 | PAGE | 1831488 | 1025633 | 40960 | 22937 |
| Telematics | PositionPing | 1 | COLUMNSTORE | 4661970 | 1118872 | 40960 | 9830 |
| Telematics | EngineReading | 1 | PAGE | 23223769 | 11379646 | 40960 | 20070 |
| Telematics | EngineReading | 2 | PAGE | 4120346 | 2389800 | 40960 | 23756 |
| Telematics | EngineReading | 1 | COLUMNSTORE | 23223769 | 6270417 | 40960 | 11059 |
| ReeferMon | TempReading | 1 | PAGE | 902882 | 451441 | 40960 | 20480 |
| ReeferMon | TempReading | 2 | PAGE | 364625 | 200543 | 40960 | 22528 |
| ReeferMon | TempReading | 1 | COLUMNSTORE | 902882 | 189605 | 40960 | 8601 |

**Sheet: TelemetryColumns**

| database\_name | table\_name | ordinal | column\_name | data\_type | note |
|---|---|---|---|---|---|
| Telematics | PositionPing | 1 | PositionPingID | bigint | PK clustered |
| Telematics | PositionPing | 2 | TractorNo | varchar(8) | IX on (TractorNo, PingUTC) |
| Telematics | PositionPing | 3 | DriverID | int |   |
| Telematics | PositionPing | 4 | PingUTC | datetime2(0) |   |
| Telematics | PositionPing | 5 | ReceivedUTC | datetime2(0) | assigned on arrival; vendor can deliver up to 72 h late |
| Telematics | PositionPing | 6 | Latitude | decimal(9,6) |   |
| Telematics | PositionPing | 7 | Longitude | decimal(9,6) |   |
| Telematics | PositionPing | 8 | SpeedMph | decimal(5,1) |   |
| Telematics | PositionPing | 9 | HeadingDeg | smallint |   |
| Telematics | PositionPing | 10 | IgnitionOn | bit |   |
| Telematics | PositionPing | 11 | OdometerMi | decimal(9,1) |   |
| Telematics | PositionPing | 12 | NearestPlace | varchar(60) |   |
| Telematics | EngineReading | 1 | EngineReadingID | bigint | PK clustered |
| Telematics | EngineReading | 2 | TractorNo | varchar(8) | IX on (TractorNo, ReadingUTC) |
| Telematics | EngineReading | 3 | DriverID | int |   |
| Telematics | EngineReading | 4 | ReadingUTC | datetime2(0) |   |
| Telematics | EngineReading | 5 | ReceivedUTC | datetime2(0) | assigned on arrival; vendor can deliver up to 72 h late |
| Telematics | EngineReading | 6 | EngineHours | decimal(9,2) |   |
| Telematics | EngineReading | 7 | OdometerMi | decimal(9,1) |   |
| Telematics | EngineReading | 8 | RPM | smallint |   |
| Telematics | EngineReading | 9 | SpeedMph | decimal(5,1) |   |
| Telematics | EngineReading | 10 | LoadPct | tinyint |   |
| Telematics | EngineReading | 11 | CoolantTempF | smallint |   |
| Telematics | EngineReading | 12 | OilTempF | smallint |   |
| Telematics | EngineReading | 13 | OilPressPsi | decimal(5,1) |   |
| Telematics | EngineReading | 14 | IntakeTempF | smallint |   |
| Telematics | EngineReading | 15 | BoostPsi | decimal(5,1) |   |
| Telematics | EngineReading | 16 | FuelRateGph | decimal(5,2) |   |
| Telematics | EngineReading | 17 | DefLevelPct | tinyint |   |
| Telematics | EngineReading | 18 | DpfSootPct | tinyint |   |
| Telematics | EngineReading | 19 | BatteryV | decimal(4,1) |   |
| Telematics | EngineReading | 20 | ActiveFaults | varchar(200) |   |
| Telematics | EngineReading | 21 | RawJ1939 | varbinary(256) |   |
| ReeferMon | TempReading | 1 | TempReadingID | bigint | PK clustered |
| ReeferMon | TempReading | 2 | TrailerNo | varchar(8) | IX on (TrailerNo, ReadingUTC) |
| ReeferMon | TempReading | 3 | ReadingUTC | datetime2(0) |   |
| ReeferMon | TempReading | 4 | ReceivedUTC | datetime2(0) | assigned on arrival; vendor can deliver up to 72 h late |
| ReeferMon | TempReading | 5 | ZoneNo | tinyint |   |
| ReeferMon | TempReading | 6 | SetpointF | decimal(5,1) |   |
| ReeferMon | TempReading | 7 | ReturnAirF | decimal(5,1) |   |
| ReeferMon | TempReading | 8 | DischargeAirF | decimal(5,1) |   |
| ReeferMon | TempReading | 9 | AmbientF | decimal(5,1) |   |
| ReeferMon | TempReading | 10 | UnitMode | varchar(12) |   |
| ReeferMon | TempReading | 11 | DoorOpen | bit |   |
| ReeferMon | TempReading | 12 | FuelPct | tinyint |   |
| ReeferMon | TempReading | 13 | Latitude | decimal(9,6) |   |
| ReeferMon | TempReading | 14 | Longitude | decimal(9,6) |   |
