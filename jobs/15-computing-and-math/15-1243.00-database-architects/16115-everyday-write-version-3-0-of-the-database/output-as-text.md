# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DB-ARCH-001\_Database\_Architecture\_v3.0.docx

[Open the file](output/DB-ARCH-001_Database_Architecture_v3.0.docx) · Word document, 534 KB

Gypsum Creek Refrigerated Lines, Inc., Salina, Kansas

| **Document** | **Version** | **Issued**                              | **Owner**                       | **Approved by**                          |
|--------------|-------------|-----------------------------------------|---------------------------------|------------------------------------------|
| DB-ARCH-001  | 3.0         | October 21, 2026, for review October 22 | Bryan Burke, Database Architect | Pending: Patricia Thomas, Director of IT |

#### 1. Purpose and readers

This document describes how the company's production databases are arranged: which servers they run on, what each one is for, how data moves between them, how they are secured, how long data is kept and how much room they need. It also records why the main choices were made. It is written for the IT team, for new staff and contractors, and for the outside auditors, who ask for it each November.

It covers SQL Server only. Backup schedules and restore steps are in the DBA runbook. Table-level data dictionaries are kept with each database. The rules that this environment is held to are in DB-STD-004, Database Platform Standards, revision 5.

Production is described as it stood in the inventory of October 12, 2026. Numbers such as CHG-1372 refer to the change log. One database, TelemetryHist, is designed but not built. It is planned for **January 4, 2027**, and everything about it is marked “Planned” and, in tables, shaded like this row:

| Planned | A row shaded like this describes something that does not exist yet |
|---------|--------------------------------------------------------------------|

Sections 1 to 11 keep the numbers they had in version 2.2, so older references still work. The TelemetryHist design is section 12.

##### 1.1 Terms used here

| **Term**             | **Meaning**                                                                                                              |
|----------------------|--------------------------------------------------------------------------------------------------------------------------|
| P01, P02, P03        | Short for the three production servers, GCSQLP01, GCSQLP02 and GCSQLP03                                                  |
| TMS                  | Transportation management system: the vendor application that runs orders, dispatch and invoicing                        |
| ELD                  | Electronic logging device: the unit in each tractor that reports position, engine readings and hours of service          |
| Reefer               | A refrigerated trailer, or its cooling unit                                                                              |
| EDI                  | Electronic data interchange: load offers (tenders), status messages and invoices exchanged with customers’ systems       |
| ODS, warehouse       | ODS_Staging holds landing copies of source data. The warehouse, FleetDW, is built from them for reporting                |
| SSIS, SSRS           | Microsoft’s tools for moving data (Integration Services) and for reports (Reporting Services)                            |
| TDE                  | Transparent data encryption: database files are unreadable if copied or stolen                                           |
| Tier, class          | How critical a database is (Tier 1 is highest) and how sensitive it is (Confidential or Internal). Defined in DB-STD-004 |
| FULL, SIMPLE         | Recovery models. FULL allows log backups through the day. SIMPLE can only go back to the last nightly backup             |
| Filegroup, partition | A filegroup is a named set of data files. A partition is one slice of a large table, here one calendar month             |
| Linked server        | A standing connection that lets one SQL Server read or write another                                                     |

#### 2. Environment at a glance

Three production servers and one test server run in the Salina data room as virtual machines. Order-to-cash work, fleet systems and reporting are kept apart so that a heavy report or a stalled vendor feed cannot slow dispatch. Reporting is refreshed once a night.

(picture: Diagram of the three production servers, the test server, outside parties and numbered data flows, with TelemetryHist and flows DF-20 and DF-21 shown as planned)

Figure 1. Production databases and data flows, October 2026, with TelemetryHist as planned. Flow numbers are explained in section 5.1

##### 2.1 What has changed since version 2.2

| **Date**     | **Change**                                                                                                                              | **Change no.**     |
|--------------|-----------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| Jul 13, 2024 | Settlements encrypted                                                                                                                   | CHG-1217           |
| Aug 10, 2024 | P01 data volume extended from 1,250 to 1,750 GB                                                                                         | CHG-1231           |
| Aug 17, 2024 | ODS_Staging moved from P01 to P02                                                                                                       | CHG-1234           |
| Feb 22, 2025 | P01 upgraded in place to SQL Server 2022 and Windows Server 2022. TMS_Prod stays at the older compatibility level by approved exception | CHG-1304, CHG-1305 |
| Mar 8, 2025  | Test server rebuilt on SQL Server 2022                                                                                                  | CHG-1311           |
| Mar 29, 2025 | Payroll moved to a hosted service. PayrollHR archived and dropped                                                                       | CHG-1318           |
| Jun 14, 2025 | SafetyMart created on P02                                                                                                               | CHG-1351           |
| Jul 12, 2025 | Customer portal 3.0, with a new SQL login                                                                                               | CHG-1358           |
| Sep 13, 2025 | FleetMaint moved from P04 to P03, and added to the test refresh on September 20                                                         | CHG-1372, CHG-1373 |
| Sep 27, 2025 | GCSQLP04 shut down and deleted                                                                                                          | CHG-1379           |
| Feb 21, 2026 | YardCheck created on P03 for the gate tablets                                                                                           | CHG-1415           |
| Mar 21, 2026 | Platform standards revision 5 issued                                                                                                    | CHG-1422           |
| Apr 11, 2026 | Trailer temperatures shown on the customer portal                                                                                       | CHG-1427           |
| Oct 8, 2026  | TelemetryHist approved to design                                                                                                        | CHG-1470           |

#### 3. Servers and instances

| **Server** | **Role**                                                                                                  | **SQL Server** | **Windows** | **vCPU** | **RAM (GB)** |
|------------|-----------------------------------------------------------------------------------------------------------|----------------|-------------|----------|--------------|
| GCSQLP01   | Production: order-to-cash, settlements, portal                                                            | 2022 Standard  | 2022        | 16       | 160          |
| GCSQLP02   | Production: staging, warehouse, safety scorecards and reports. Telemetry history from January 4 (Planned) | 2022 Standard  | 2022        | 16       | 128          |
| GCSQLP03   | Production: fleet systems, vendor feeds and integration                                                   | 2019 Standard  | 2019        | 8        | 64           |
| GCSQLT01   | Test and development                                                                                      | 2022 Developer | 2022        | 8        | 64           |

Each server runs one default instance. There is no Enterprise edition in use (see AD-04). GCSQLP04 was retired in September 2025 and no longer exists.

#### 4. Database catalogue

Tiers and classes are defined in DB-STD-004. Data is the size of the data files on October 12, 2026. Every instance also has a 4 GB DBAdmin database (2 GB on the test server) for backup and maintenance jobs, which is not listed.

| **Database**            | **Server** | **What it holds**                                                                                                                                      | **Business owner**                 | **Tier** | **Class**    | **Data (GB)** |
|-------------------------|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|----------|--------------|---------------|
| TMS_Prod                | P01        | Orders, dispatch, stops, tractor and trailer master, invoices. Vendor database                                                                         | Lorraine Owens, Operations         | 1        | Internal     | 438           |
| TMS_Docs                | P01        | Scanned bills of lading and delivery receipts. Vendor database                                                                                         | Lorraine Owens, Operations         | 1        | Internal     | 702           |
| Settlements             | P01        | Driver pay by trip, deductions, escrow                                                                                                                 | Christine King, Finance            | 1        | Confidential | 64            |
| CustomerPortal          | P01        | Read copy of order status and in-transit trailer temperatures for the customer web portal, plus portal accounts and saved searches                     | Lorraine Owens, Operations         | 2        | Internal     | 23            |
| ODS_Staging             | P02        | Nightly landing copies for the warehouse                                                                                                               | Janet Lewis, Business Intelligence | 3        | Confidential | 92            |
| FleetDW                 | P02        | Warehouse: loads, stops, trips, fuel, shop cost, daily engine totals, driver pay. Keeps history the sources do not                                     | Janet Lewis, Business Intelligence | 2        | Confidential | 604           |
| SafetyMart              | P02        | Driver scorecards, violations, medical card dates. Rebuilt from FleetDW and ODS_Staging                                                                | Carmen Brooks, Safety              | 3        | Confidential | 14            |
| ReportServer            | P02        | SSRS catalogue and subscriptions                                                                                                                       | Janet Lewis, Business Intelligence | 2        | Internal     | 3             |
| ReportServerTempDB      | P02        | SSRS session cache. SSRS rebuilds it, so it is not backed up                                                                                           | Janet Lewis, Business Intelligence | 3        | Internal     | 2             |
| TelemetryHist (Planned) | P02        | Position, engine and trailer temperature readings, kept beyond the 90-day live window. Size shown is when full; about 17 GB at go-live. See section 12 | Carmen Brooks, Safety              | 2        | Confidential | 146           |
| Telematics              | P03        | Live ELD feed: positions, engine readings, hours of service                                                                                            | Carmen Brooks, Safety              | 1        | Confidential | 64            |
| ReeferMon               | P03        | Live trailer temperature feed and alarms                                                                                                               | Lorraine Owens, Operations         | 1        | Internal     | 6             |
| FleetMaint              | P03        | Shop work orders, parts, inspections. Vendor database                                                                                                  | Sergio Sullivan, Maintenance       | 2        | Internal     | 88            |
| FuelCards               | P03        | Fuel card transactions and limits                                                                                                                      | Christine King, Finance            | 2        | Internal     | 12            |
| IntegrationHub          | P03        | EDI tenders, status messages and invoices in and out                                                                                                   | Tamika OBrien, Infrastructure      | 1        | Internal     | 19            |
| YardCheck               | P03        | Gate tablet records: trailer arrivals, departures and seal numbers                                                                                     | Lorraine Owens, Operations         | 2        | Internal     | 3             |

GCSQLT01 holds TMS_Test, FleetDW_Dev, Telematics_Dev and FleetMaint_Test, restored every Sunday with driver details masked. FleetDW_Dev and Telematics_Dev are part copies.

#### 5. Data movement

##### 5.1 Scheduled flows

Times are local to Salina. Flow numbers are never reused, so retired numbers stay in the table. DF-16 to DF-19 were running before this version but had no number.

| **No.**         | **From**                                                           | **To**                 | **When**         | **How**                                                                              |
|-----------------|--------------------------------------------------------------------|------------------------|------------------|--------------------------------------------------------------------------------------|
| DF-01           | ELD vendor API                                                     | Telematics             | Every 5 min      | SSIS, ELD_Poll                                                                       |
| DF-02           | Reefer vendor API                                                  | ReeferMon              | Every 5 min      | SSIS, REEFER_Poll                                                                    |
| DF-03           | Fuel card vendor SFTP file                                         | FuelCards              | Daily 06:15      | SSIS, FUEL_Import                                                                    |
| DF-04           | IntegrationHub                                                     | TMS_Prod, both ways    | Every 10 min     | SSIS, HUB_EDI_Exchange                                                               |
| DF-05           | TMS_Prod                                                           | CustomerPortal         | Every 15 min     | Procedure, PORTAL_Refresh                                                            |
| DF-06           | TMS_Prod                                                           | Settlements            | Daily 20:00      | Procedure, SET_Pull_Trips                                                            |
| DF-07           | Settlements                                                        | PayrollHR              | Retired          | Ended March 2025 with PayrollHR (CHG-1318). See DF-16                                |
| DF-08           | TMS_Prod                                                           | ODS_Staging            | Daily 00:15      | SSIS, ODS_010_Stage_TMS                                                              |
| DF-09           | Settlements                                                        | ODS_Staging            | Daily 01:10      | SSIS, ODS_020_Stage_Settlements                                                      |
| DF-10           | Telematics                                                         | ODS_Staging            | Daily 01:25      | SSIS, ODS_030_Stage_Telematics. Trip segments, hours totals and daily engine summary |
| DF-11           | FleetMaint                                                         | ODS_Staging            | Daily 02:00      | SSIS, ODS_040_Stage_FleetMaint. From P03 since September 2025                        |
| DF-12           | FuelCards                                                          | ODS_Staging            | Daily 02:15      | SSIS, ODS_050_Stage_FuelCards                                                        |
| DF-13           | ODS_Staging                                                        | FleetDW                | Daily 02:30      | SSIS, DW_100_Load_FleetDW                                                            |
| DF-14           | TMS_Prod unit master                                               | FleetMaint             | Daily 03:30      | Procedure, FM_Sync_Units. To P03 since September 2025                                |
| DF-15           | Production full backups: TMS_Prod, FleetDW, Telematics, FleetMaint | GCSQLT01 databases     | Weekly Sun 08:00 | Restore and mask, TEST_Refresh                                                       |
| DF-16           | Settlements                                                        | Hosted payroll service | Weekly Tue 14:00 | SSIS, PAY_Export_File. Weekly totals as a file by SFTP                               |
| DF-17           | FleetDW and ODS_Staging                                            | SafetyMart             | Daily 04:10      | Procedure, SM_100_Load_SafetyMart                                                    |
| DF-18           | YardCheck                                                          | TMS_Prod               | Every 2 min      | Procedure, YARD_to_TMS. Trailer location                                             |
| DF-19           | ReeferMon                                                          | CustomerPortal         | Every 15 min     | Procedure, PORTAL_TempFeed. Loads in transit only                                    |
| DF-20 (Planned) | Telematics: PositionPing, EngineReading                            | TelemetryHist          | Daily 04:45      | SSIS, TH_100_Load_TelemetryHist                                                      |
| DF-21 (Planned) | ReeferMon: TempReading                                             | TelemetryHist          | Daily 04:45      | SSIS, TH_100_Load_TelemetryHist                                                      |

The exchange with EDI partners is made by the EDI translator, an application running as GCL\svc_edi, and not by a scheduled SQL Server job. It therefore has no flow number. The fuel card file remains daily: a proposed real-time feed was cancelled (CHG-1441).

##### 5.2 Nightly sequence on GCSQLP02

Overnight work on GCSQLP02 must fit between 22:00 and 05:30. Finish times are from the 30 days to October 12, 2026.

| **Start** | **Job**                      | **Flow**     | **Average finish**          | **Latest finish** |
|-----------|------------------------------|--------------|-----------------------------|-------------------|
| 22:00     | Full backup                  |              | 23:02                       | 23:20             |
| 00:15     | Stage TMS                    | DF-08        | 00:53                       | 01:07             |
| 01:10     | Stage Settlements            | DF-09        | 01:17                       | 01:21             |
| 01:25     | Stage Telematics             | DF-10        | 01:51                       | 01:58             |
| 02:00     | Stage FleetMaint             | DF-11        | 02:09                       | 02:14             |
| 02:15     | Stage FuelCards              | DF-12        | 02:18                       | 02:20             |
| 02:30     | Load FleetDW                 | DF-13        | 03:41                       | 04:04             |
| 04:10     | Load SafetyMart              | DF-17        | 04:21                       | 04:26             |
| 04:45     | Load TelemetryHist (Planned) | DF-20, DF-21 | 04:56 at today’s fleet size | 05:05 allowed     |
| 05:30     | Morning report packs         |              | 05:44                       | 05:52             |

If staging fails, the warehouse load does not start and the packs run on the previous day’s data with a banner.

**Why 04:45 for TelemetryHist.** The standard asks for a new job to start at least 15 minutes after the latest finish of the job before it, and to end at least 15 minutes before the next job starts. After SafetyMart that leaves 04:41 to 05:15. The load is allowed 20 minutes and ends by 05:05, ahead of the 06:00 that users asked for. The only other slot is 23:35 to 00:00. It would hold 20 minutes, but the day would not be over, so the last part of each day would be missing at 6:00.

**One to watch.** The full backup grows with the data. If its time grows in step, its latest finish will come within 15 minutes of the 00:15 staging start in about December 2027, when GCSQLP02 holds about 1,080 GB.

#### 6. Storage and capacity

##### 6.1 Layout

Data files are on D:, log files on L: and tempdb on T:. The one exception is the FuelCards log, which is still on D: of GCSQLP03 (D-4). TMS_Prod keeps indexes in FG_INDEX. TMS_Docs keeps images in FG_DOCS, in two files. FleetDW keeps dimensions in FG_DIM and facts in FG_FACT, with the large fact tables partitioned by month and partitions created to December 2027. TelemetryHist (Planned) will keep its history tables in FG_HIST, partitioned by month.

##### 6.2 Data volumes, 24 months ahead

**Order 1,000 GB in all: 250 GB for GCSQLP01 and 750 GB for GCSQLP02. GCSQLP03 needs none.** The figures follow the capacity rule in DB-STD-004, section 7. All are in GB for the D: volume, as of October 12, 2026, and TelemetryHist is included at full size.

| **Server** | **D: size** | **Used now** | **Growth per month** | **24 months’ growth** | **Planned: Telemetry-Hist** | **Needed with 20% free** | **Short by** | **To add** | **New D: size** |
|------------|-------------|--------------|----------------------|-----------------------|-----------------------------|--------------------------|--------------|------------|-----------------|
| GCSQLP01   | 1,750       | 1,231        | 12.2                 | 293                   | 0                           | 1,905                    | 155          | 250        | 2,000           |
| GCSQLP02   | 1,024       | 719          | 18.7                 | 449                   | 146                         | 1,642                    | 618          | 750        | 1,774           |
| GCSQLP03   | 768         | 199          | 1.6                  | 40                    | 0                           | 298                      | None         | None       | 768             |

Needed = (used now + 24 months’ growth + planned) ÷ 0.80. The shortfall is rounded up to the next 250 GB, the step in which the array is extended. Figures are worked unrounded.

- **GCSQLP02 comes first.** Its volume will pass 80% full about February 2027. The 305 GB free today is enough for go-live on January 4, so the array order does not hold TelemetryHist up.

- **GCSQLP01** reaches 80% full about December 2027 at its present rate.

- **Without TelemetryHist** GCSQLP02 would still need 500 GB. TelemetryHist accounts for the other 250 GB.

- **Fleet growth does not change the order.** TelemetryHist is sized for the larger fleet, 210 tractors and 330 trailers. If every other database also grew 13% faster, matching the tractor increase, GCSQLP01 would be short by 202 GB and GCSQLP02 by 690 GB. The steps would be the same.

- **The order covers production data volumes only.** TelemetryHist will also add up to 146 GB, before backup compression, to each full backup of GCSQLP02. Backup storage is planned in the DBA runbook.

##### 6.3 Growth by database

Data file size at month end, in GB. Growth is the change over 12 months divided by 12. YardCheck is newer, so its growth is measured over the seven months from February 2026.

| **Server** | **Database**                             | **Sep 30, 2025** | **Sep 30, 2026** | **Growth per month** |
|------------|------------------------------------------|------------------|------------------|----------------------|
| P01        | TMS_Prod                                 | 397.2            | 438.0            | 3.40                 |
| P01        | TMS_Docs                                 | 608.4            | 702.0            | 7.80                 |
| P01        | Settlements                              | 56.8             | 64.0             | 0.60                 |
| P01        | CustomerPortal                           | 18.2             | 23.0             | 0.40                 |
| P01        | DBAdmin                                  | 4.0              | 4.0              | 0.00                 |
| **P01**    | **Total**                                |                  | **1,231.0**      | **12.20**            |
| P02        | ODS_Staging                              | 80.0             | 92.0             | 1.00                 |
| P02        | FleetDW                                  | 397.6            | 604.0            | 17.20                |
| P02        | SafetyMart                               | 8.0              | 14.0             | 0.50                 |
| P02        | ReportServer                             | 3.0              | 3.0              | 0.00                 |
| P02        | ReportServerTempDB                       | 2.0              | 2.0              | 0.00                 |
| P02        | DBAdmin                                  | 4.0              | 4.0              | 0.00                 |
| **P02**    | **Total**                                |                  | **719.0**        | **18.70**            |
| P03        | Telematics                               | 61.6             | 64.0             | 0.20                 |
| P03        | ReeferMon                                | 6.0              | 6.0              | 0.00                 |
| P03        | FleetMaint                               | 77.2             | 88.0             | 0.90                 |
| P03        | FuelCards                                | 10.8             | 12.0             | 0.10                 |
| P03        | IntegrationHub                           | 16.6             | 19.0             | 0.20                 |
| P03        | YardCheck                                | 1.3 (Feb 2026)   | 3.0              | 0.25                 |
| P03        | DBAdmin                                  | 4.0              | 4.0              | 0.00                 |
| P03        | FuelCards log file, on D: in error (D-4) |                  | 3.0              | Not counted          |
| **P03**    | **Total**                                |                  | **199.0**        | **1.65**             |

TMS_Docs reused 11 GB of cleared space in July 2026 (CHG-1449), so its true growth is slightly higher than shown. Adding that back does not change the order.

##### 6.4 TelemetryHist at full size (Planned)

Readings per day are today’s averages scaled to 210 tractors and 330 trailers. Bytes per row are from the compression estimate in the October 12 inventory (PAGE compression, indexes included).

| **Table**     | **Rows per day** | **Bytes per row** | **Kept**  | **Rows (millions)** | **At retention (GB)** | **Month in progress (GB)** | **Full size (GB)** |
|---------------|------------------|-------------------|-----------|---------------------|-----------------------|----------------------------|--------------------|
| PositionPing  | 528,782          | 82                | 36 months | 579                 | 44.1                  | 1.2                        | 45.3               |
| EngineReading | 793,123          | 221               | 18 months | 435                 | 89.3                  | 5.0                        | 94.2               |
| TempReading   | 110,347          | 75                | 24 months | 81                  | 5.6                   | 0.2                        | 5.9                |
| **Total**     | **1,432,251**    |                   |           | **1,095**           | **139.0**             | **6.4**                    | **145.4**          |

Data is cleared a whole month at a time, so each table also holds the month in progress. Legal hold copies add well under 1 GB. The plan uses 146 GB. On the 139 GB figure alone the order would be the same.

##### 6.5 Log and tempdb volumes

These are extended only when more than 70% used. None is close, so none is to be ordered.

| **Server** | **L: size** | **L: used** | **L: % used** | **T: size** | **T: used** | **T: % used** | **To add** |
|------------|-------------|-------------|---------------|-------------|-------------|---------------|------------|
| GCSQLP01   | 256         | 99          | 39%           | 128         | 64          | 50%           | None       |
| GCSQLP02   | 256         | 95          | 37%           | 200         | 96          | 48%           | None       |
| GCSQLP03   | 128         | 46          | 36%           | 100         | 40          | 40%           | None       |

A 16 GB log file for TelemetryHist (Planned) would take L: on GCSQLP02 to 43%. Moving the FuelCards log to L: (D-4) would take GCSQLP03 to 38%.

#### 7. Security

##### 7.1 Encryption

TDE is on for Settlements, ODS_Staging, FleetDW and Telematics. SafetyMart is Confidential but is not encrypted (D-5). TelemetryHist (Planned) will be encrypted before its first row is loaded.

Full and log backups are encrypted on every server. That statement is carried forward from version 2.2, because the inventory does not record backup encryption.

##### 7.2 Access

People reach data through Active Directory groups. No one has direct access to ODS_Staging except the warehouse developers, who can read it. No individual accounts hold rights in any production database.

| **Group**                                       | **Database**          | **Role**                                     | **Who**                                                                     |
|-------------------------------------------------|-----------------------|----------------------------------------------|-----------------------------------------------------------------------------|
| GCL\SQL-TMS_Prod-App                            | TMS_Prod, TMS_Docs    | vendor_app_role                              | TMS users, through the application                                          |
| GCL\SQL-TMS_Prod-Read                           | TMS_Prod              | db_datareader                                | IT support                                                                  |
| GCL\SQL-Settlements-Edit                        | Settlements           | settlement_clerk                             | Driver pay clerks                                                           |
| GCL\SQL-Settlements-Read                        | Settlements           | db_datareader                                | Finance                                                                     |
| GCL\SQL-ODS_Staging-Dev                         | ODS_Staging           | db_datareader                                | Warehouse developers                                                        |
| GCL\SQL-FleetDW-Ops, -Shop, -Finance            | FleetDW               | rpt_operations, rpt_maintenance, rpt_finance | Report users by department                                                  |
| GCL\SQL-SafetyMart-Read                         | SafetyMart            | rpt_safety                                   | Safety                                                                      |
| GCL\SQL-Telematics-Read, GCL\SQL-ReeferMon-Read | Telematics, ReeferMon | live_map_reader                              | Dispatch map                                                                |
| GCL\SQL-FleetMaint-Read                         | FleetMaint            | db_datareader                                | Shop supervisors                                                            |
| GCL\SQL-FuelCards-Read                          | FuelCards             | db_datareader                                | Finance                                                                     |
| GCL\SQL-TelemetryHist-Safety (Planned)          | TelemetryHist         | rpt_safety                                   | Safety and claims: positions with driver                                    |
| GCL\SQL-TelemetryHist-Ops (Planned)             | TelemetryHist         | rpt_operations                               | Operations and customer service: trailer temperatures only                  |
| GCL\SQL-TelemetryHist-Shop (Planned)            | TelemetryHist         | rpt_maintenance                              | Shop: engine readings only, no driver                                       |
| GCL\SQL-TelemetryHist-Holds (Planned)           | TelemetryHist         | hold_manager                                 | Carmen Brooks, and a deputy if she names one: place and release legal holds |

##### 7.3 Service accounts, SQL logins and links

| **Service account** | **What it runs**                                                                                    |
|---------------------|-----------------------------------------------------------------------------------------------------|
| GCL\svc_sql_etl     | All scheduled data flows except DF-15, and the data purges. Will also run DF-20 and DF-21 (Planned) |
| GCL\svc_sqlagent    | Backups, index maintenance, morning report packs and the test refresh (DF-15)                       |
| GCL\svc_ssrs        | Reports on FleetDW and SafetyMart. It will have no rights in TelemetryHist (see 12.6)               |
| GCL\svc_edi         | EDI translator                                                                                      |
| GCL\svc_fleetmaint  | Shop application. Also owns the FleetMaint database, which it should not (D-9)                      |
| GCL\svc_yardcheck   | Gate tablet application                                                                             |

Two SQL logins are in use. The standard allows one only where an application cannot use Windows authentication.

| **SQL login** | **Used by**                                         | **Rights**                                       | **Status**    |
|---------------|-----------------------------------------------------|--------------------------------------------------|---------------|
| portal_app    | Customer portal web application, since July 2025    | db_owner on CustomerPortal                       | D-11 and D-12 |
| tms_link      | Linked server from P03 to P01, since September 2025 | db_datareader and trailer_loc_writer on TMS_Prod | D-10          |

| **Linked server** | **On** | **Points to** | **Signs in as**          | **Used by**                                                   | **Status**     |
|-------------------|--------|---------------|--------------------------|---------------------------------------------------------------|----------------|
| LNK_P03           | P01    | P03           | Calling service account  | DF-19                                                         | Meets standard |
| LNK_P01           | P02    | P01           | Calling service account  | DF-08, DF-09                                                  | Meets standard |
| LNK_P03           | P02    | P03           | Calling service account  | DF-10, DF-11, DF-12. DF-20 and DF-21 from January 4 (Planned) | Meets standard |
| LNK_P04           | P02    | P04, retired  | Calling service account  | Nothing                                                       | Remove (D-13)  |
| LNK_P01           | P03    | P01           | Fixed SQL login tms_link | DF-14, DF-18                                                  | D-10           |

#### 8. Retention

| **Database**            | **Data**                                  | **Kept**                        | **How it is removed**                                             |
|-------------------------|-------------------------------------------|---------------------------------|-------------------------------------------------------------------|
| Telematics              | Positions, engine readings, trip segments | 90 days                         | TEL_Purge_90d, nightly 01:30                                      |
| Telematics              | Raw vendor messages                       | 30 days                         | TEL_Purge_90d, nightly 01:30                                      |
| Telematics              | Hours-of-service records                  | 7 months (federal rule is 6)    | TEL_Purge_HOS, monthly                                            |
| ReeferMon               | Temperatures and alarms                   | 90 days                         | REEFER_Purge_90d, nightly 01:50                                   |
| TelemetryHist (Planned) | Positions, with speed and driver          | 36 months                       | Whole months, on the first of each month. First: November 1, 2029 |
| TelemetryHist (Planned) | Trailer temperatures                      | 24 months                       | Same. First: November 1, 2028                                     |
| TelemetryHist (Planned) | Engine readings                           | 18 months                       | Same. First: May 1, 2028                                          |
| TelemetryHist (Planned) | Readings under legal hold                 | Until Safety releases the hold  | Monthly job, after release (see 12.7)                             |
| YardCheck               | Gate records                              | 12 months                       | YARD_Purge, weekly Sunday 04:00                                   |
| SafetyMart              | All                                       | Rolling 36 months (CHG-1351)    | No separate purge job. Taken to be part of the nightly rebuild    |
| TMS_Docs                | Document images                           | 7 years                         | Vendor archive tool, yearly                                       |
| Settlements             | All                                       | 7 years                         | Yearly, by Finance request                                        |
| PayrollHR archive       | Encrypted backup in the Finance safe      | 7 years, to March 2032          | By Finance                                                        |
| FuelCards               | Transactions                              | 3 years                         | Yearly, by Finance request                                        |
| FleetMaint              | Work orders and inspections               | Life of the unit plus 18 months | Vendor tool, yearly                                               |
| ODS_Staging             | Landing copies                            | 14 days                         | Truncated by the stage packages                                   |

… (the rest is in the original file)
