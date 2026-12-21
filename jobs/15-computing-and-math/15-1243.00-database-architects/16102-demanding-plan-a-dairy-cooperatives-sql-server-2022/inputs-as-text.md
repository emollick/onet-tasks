# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-2026-0117\_change\_request.docx

[Open the file](inputs/CR-2026-0117_change_request.docx) · Word document, 38 KB

#### Change request CR-2026-0117

| **Field**    | **Entry**                                                                                 |
|--------------|-------------------------------------------------------------------------------------------|
| Title        | Upgrade production SQL Server FRDSQL01 to SQL Server 2022                                 |
| Requested by | Ngozi Pruitt, Director, Enterprise Data Systems                                           |
| Raised       | 19 January 2026. Revised 12 February 2026                                                 |
| Status       | Approved in principle, Executive Committee, 14 January 2026. Plan and runbook outstanding |
| Priority     | High                                                                                      |

##### 1. Reason

FRDSQL01 runs SQL Server 2016 on a server bought in 2016. Receiving, the make room and Producer Payroll have all reported slow response since the third cheese line started in 2024, and the nightly reports now overlap the morning shift. The Committee approved the project on the basis that it would improve performance and that the company would not be left on an unsupported version.

##### 2. Decisions already taken

| **No.** | **Decision**                                                                                                                | **Date**    |
|---------|-----------------------------------------------------------------------------------------------------------------------------|-------------|
| D1      | New virtual machine beside the existing server, not an upgrade in place                                                     | 14 Jan 2026 |
| D2      | SQL Server 2022 Standard Edition, 16 cores. Enterprise Edition quoted at about four times the license cost and was declined | 14 Jan 2026 |
| D3      | All four user databases and DBAdmin move to the new server                                                                  | 14 Jan 2026 |
| D4      | The move is complete before Microsoft ends extended support for SQL Server 2016                                             | 14 Jan 2026 |
| D5      | FRDSQL01 is retired 30 days after the move                                                                                  | 12 Feb 2026 |

##### 3. Edition check

Before D2 was taken, F. Luna ran sys.dm_db_persisted_sku_features in every user database on 8 January 2026. The only row returned was:

| **database** | **feature_name**          |
|--------------|---------------------------|
| ProducerPay  | TransparentDataEncryption |

Transparent data encryption has been available in Standard Edition since SQL Server 2019. Compression, partitioning and columnstore have been available in Standard Edition since SQL Server 2016 SP1. On this basis the databases can be restored to Standard Edition.

##### 4. Scope

- MilkTrack, ProducerPay, LotTrace, FrioDW and DBAdmin.

- Logins, Agent jobs, linked servers and instance settings on FRDSQL01.

- Disaster recovery copy at Amarillo.

- Not in scope: report server upgrade, application releases by outside vendors, the Plant 2 history import. In-house stored procedures may be changed if the upgrade needs it.

##### 5. Affected business owners

| **Owner**        | **Area**                                                      | **Databases**                      |
|------------------|---------------------------------------------------------------|------------------------------------|
| Andre Freeman    | Milk receiving and dispatch                                   | MilkTrack, dispatch plan in FrioDW |
| Ruth Munoz       | Plant quality, make room and packaging                        | LotTrace                           |
| Bonnie Contreras | Controller, Producer Payroll                                  | ProducerPay                        |
| Sharon Stone     | Vice President Operations, chair of the Change Advisory Board | Exceptions to DBS-07               |

##### 6. History

| **Date**   | **Entry**                                           |
|------------|-----------------------------------------------------|
| 2026-01-19 | Raised. NP                                          |
| 2026-02-11 | Licenses ordered, PO 26-30418. NP                   |
| 2026-02-12 | D5 added at request of Finance (asset disposal). MB |
| 2026-03-02 | Rehearsal 2 finished. CG                            |
| 2026-03-04 | Business limits requested from owners. MB           |

## CR-SO-118862\_license\_confirmation.pdf

[Open the file](inputs/CR-SO-118862_license_confirmation.pdf) · PDF, 3 KB

```
CR-SO-118862
Page 1
CANYON RIM SOFTWARE LICENSING, LLC
4120 Interstate 40 West, Amarillo, Texas
ORDER CONFIRMATION   CR-SO-118862   11 February 2026
Bill to
Frio Draw Dairy Producers, Inc., Accounts Payable, Friona, Texas 79035
Purchase order
26-30418
Contact
N. Pruitt, Enterprise Data Systems
Term
36 months from 11 February 2026
Delivery
Electronic. Keys released 12 February 2026
Line
Description
Qty
Unit
Extended
1
SQL Server 2022 Standard Core, 2-core license pack, commercial,
perpetual, with Software Assurance 3 years
8
$5,870.00
$46,960.00
2
Windows Server 2022 Standard, 16-core license pack
3
$1,069.00
$3,207.00
3
Media and key administration
1
$0.00
$0.00
Subtotal
$50,167.00
Sales tax: exempt certificate on file
$0.00
Total
$50,167.00
Line 1 covers 16 virtual cores on one virtual machine. Software Assurance includes the disaster recovery benefit
for one passive secondary at another site.
License keys have been released and the order cannot be cancelled or returned. Additional core packs or edition
step-ups can be added to this agreement during the term. Quotations take five working days.
Existing agreement 7714-02 (SQL Server 2016 Enterprise Core, 24 cores, no Software Assurance) is unchanged
and remains perpetual.
```

## DBS-07\_Change\_to\_production\_databases\_iss4.pdf

[Open the file](inputs/DBS-07_Change_to_production_databases_iss4.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
DBS-07 issue 4, 1 October 2025
Page 1
FRIO DRAW DAIRY PRODUCERS, INC.
Standard DBS-07: Change to production databases
Owner
Director, Enterprise Data Systems
Approved
S. Stone, Vice President Operations
Issue
4, effective 1 October 2025
Replaces
Issue 3 (2022)
1. Purpose
This standard sets the conditions for planned change to production databases, including engine upgrades,
platform moves, and changes to instance or database settings. It applies to staff and contractors.
2. Tiers
Tier
Databases
Loss of recent data allowed
1
MilkTrack, LotTrace, ProducerPay
15 minutes
2
FrioDW, report server catalog
24 hours
3
All others
As agreed with the owner
3. Approval
3.1 A Tier 1 or Tier 2 change needs a change request and a written plan approved by the Change Advisory Board.
The plan must reach the Change Office at least 15 working days before the change.
3.2 The plan states what is changing, the outage, the result expected, how the change is reversed, and who does
each part.
3.3 No change may be made inside a freeze shown on the operations calendar.
4. Planned outages
4.1 The outage is the time from the moment users are stopped to the moment they are released. For planning it is
the sum of the rehearsed durations of every step inside the outage, plus 10 percent contingency, plus the full
rehearsed time to roll back. The total must fit within the limit set by each business owner concerned.
4.2 A full DBCC CHECKDB must have run clean on the source within seven days before the change. On the
target, DBCC CHECKDB WITH PHYSICAL_ONLY must complete without error on every database moved before
business validation starts.
4.3 Business owners validate before users are released.
4.4 Two people who hold sysadmin rights must be present for the whole of a Tier 1 outage. One leads and the
other checks.
5. Reversal
5.1 The plan names the last point at which the change can be reversed inside the outage, and who decides.
5.2 For a Tier 1 system the previous environment is kept for 72 hours after release and must be able to resume
service in that time with the loss of no more than 15 minutes of committed transactions.

--- page 2 of 2 ---
DBS-07 issue 4, 1 October 2025
Page 2
6. Protection
6.1 A Tier 1 database may not run in production for more than four hours without a second copy at the Amarillo
site that is receiving its log backups and can be brought into service.
6.2 Backups are taken to frdbk01 and kept 35 days. The last backup from a retired platform is kept seven years.
ProducerPay backups fall under the same rule as payroll records.
7. Performance
7.1 The Tier 1 statement register lists the statements on which the scale house, the make room, the packaging
lines and Producer Payroll depend. No registered statement may be more than 15 percent slower on average
than its production baseline, either at release or after any later change of setting.
7.2 Improvements reported to management are stated against the production baseline and must be figures the
production configuration can be expected to deliver.
8. Security
8.1 ProducerPay is encrypted at rest at every site. Certificates and keys are backed up before and after any
change and tested by restore.
8.2 TRUSTWORTHY is not set ON for any user database on a platform built after 1 October 2025. Instance
security settings introduced by a newer version are left at the vendor default.
8.3 Passwords are not written into scripts or plans. Use a placeholder and the vault reference.
9. Exceptions
9.1 An exception to this standard is granted only by the Vice President Operations, in writing, before the change.
The request states the clause, why it cannot be met, what will be done instead, the exposure that remains and
who accepts it, and the date the exception ends.
10. Records
The completed runbook, with actual times and initials, is filed with the change request within five working days.
```

## FRDSQL01\_inventory\_2026-03-06.xlsx

[Open the file](inputs/FRDSQL01_inventory_2026-03-06.xlsx) · Excel workbook, 24 KB

**Sheet: Instance**

| FRDSQL01 instance properties |   |
|---|---|
| Property | Value |
| ServerName | FRDSQL01 |
| Physical host | Dell PowerEdge R730xd, service tag on asset card IT-04417 |
| Location | Friona plant, server room B |
| Operating system | Windows Server 2016 Standard (10.0.14393) |
| CPU | 2 x Intel Xeon E5-2670 v3, 24 cores, hyper-threading off |
| RAM GB | 256 |
| ProductVersion | 13.0.6300.2 |
| ProductLevel | SP3 |
| Edition | Enterprise Edition: Core-based Licensing (64-bit) |
| Collation | SQL\_Latin1\_General\_CP1\_CI\_AS |
| IsClustered | 0 |
| IsHadrEnabled | 0 |
| IsIntegratedSecurityOnly | 0 |
| IsFullTextInstalled | 0 |
| Default backup path | \\\\frdbk01\\sqlbackup\\FRDSQL01 |
| SQL service account | FRD\\svc\_sql01 |
| Agent service account | FRD\\svc\_sqlagt01 |
| Client alias | frdsql-prod.friodrawdairy.coop (DNS CNAME, TTL 300 s) |
| sysadmin members | FRD\\fluna, FRD\\tbrooks, FRD\\svc\_sqlagt01, sa (disabled) |
| DR copy | FRDSQLDR, Amarillo co-location, SQL Server 2016 SP3 Standard, log shipping every 15 min, NORECOVERY |
| Captured | 2026-03-06 07:55 by FRD\\fluna |

**Sheet: Configurations**

| sys.configurations |   |   |
|---|---|---|
| name | value | value\_in\_use |
| access check cache bucket count | 0 | 0 |
| Ad Hoc Distributed Queries | 0 | 0 |
| backup checksum default | 1 | 1 |
| backup compression default | 1 | 1 |
| blocked process threshold (s) | 15 | 15 |
| clr enabled | 1 | 1 |
| contained database authentication | 0 | 0 |
| cost threshold for parallelism | 30 | 30 |
| cross db ownership chaining | 1 | 1 |
| Database Mail XPs | 1 | 1 |
| default trace enabled | 1 | 1 |
| fill factor (%) | 90 | 90 |
| max degree of parallelism | 8 | 8 |
| max server memory (MB) | 225280 | 225280 |
| max worker threads | 0 | 0 |
| min server memory (MB) | 65536 | 65536 |
| network packet size (B) | 4096 | 4096 |
| optimize for ad hoc workloads | 1 | 1 |
| priority boost | 0 | 0 |
| remote access | 1 | 1 |
| remote admin connections | 1 | 1 |
| remote query timeout (s) | 600 | 600 |
| show advanced options | 1 | 1 |
| SMO and DMO XPs | 1 | 1 |
| user connections | 0 | 0 |
| xp\_cmdshell | 0 | 0 |

**Sheet: Databases**

| sys.databases and buffer pool use |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| query\_store was switched on for 9-15 Feb 2026 to take the baseline and is now OFF again. |   |   |   |   |   |   |   |   |   |   |
| name | size\_gb | compatibility\_level | recovery\_model | is\_encrypted (TDE) | is\_trustworthy\_on | owner | row versioning | query\_store | content | buffer\_pool\_gb (avg weekday 06:00-18:00, 9-13 Feb) |
| MilkTrack | 642 | 110 | FULL | 0 | 1 | sa | SNAPSHOT | OFF | Scale tickets and ticket images, tanker queue, lab results with instrument files, silo telemetry | 52.1 |
| ProducerPay | 212 | 120 | FULL | 1 | 0 | sa | OFF | OFF | Producer settlement, advances, deductions, ACH export. Bank details encrypted at column level (certBank) | 8.3 |
| LotTrace | 1148 | 130 | FULL | 0 | 0 | sa | RCSI | OFF | Vat make records, lots, pallets, case labels, shipments, trace and recall | 48.7 |
| FrioDW | 1906 | 130 | SIMPLE | 0 | 0 | FRD\\fluna | OFF | OFF | Warehouse. Clustered columnstore facts. Nightly load, Power BI, producer history, dispatch plan | 84.2 |
| DBAdmin | 2 | 130 | SIMPLE | 0 | 0 | sa | OFF | OFF | Maintenance procedures and log | 0.2 |
| tempdb | 160 | 130 | SIMPLE | 1 | 0 | sa |   |   |   | 6.9 |
| msdb | 9 | 130 | SIMPLE | 0 | 1 | sa |   |   |   | 0.4 |
| master | 0.1 | 130 | SIMPLE | 0 | 0 | sa |   |   |   | 0.1 |

**Sheet: Files**

| sys.master\_files, user databases |   |   |   |   |
|---|---|---|---|---|
| database | logical\_name | filegroup | physical\_name | size\_gb |
| MilkTrack | MilkTrack\_Primary | PRIMARY | F:\\Data\\MilkTrack.mdf | 18 |
| MilkTrack | MilkTrack\_Data1 | DATA | F:\\Data\\MilkTrack\_1.ndf | 121 |
| MilkTrack | MilkTrack\_Data2 | DATA | F:\\Data\\MilkTrack\_2.ndf | 121 |
| MilkTrack | MilkTrack\_Images | IMAGES | G:\\Data\\MilkTrack\_Img.ndf | 318 |
| MilkTrack | MilkTrack\_Log | LOG | H:\\Log\\MilkTrack\_log.ldf | 64 |
| ProducerPay | PPAY\_dat | PRIMARY | F:\\Data\\ProducerPay.mdf | 184 |
| ProducerPay | PPAY\_log | LOG | H:\\Log\\ProducerPay\_log.ldf | 28 |
| LotTrace | LotTrace\_Primary | PRIMARY | F:\\Data\\LotTrace.mdf | 12 |
| LotTrace | LotTrace\_Mv2020 | MV2020 | G:\\Data\\LotTrace\_Mv2020.ndf | 96 |
| LotTrace | LotTrace\_Mv2021 | MV2021 | F:\\Data\\LotTrace\_Mv2021.ndf | 131 |
| LotTrace | LotTrace\_Mv2022 | MV2022 | G:\\Data\\LotTrace\_Mv2022.ndf | 142 |
| LotTrace | LotTrace\_Mv2023 | MV2023 | F:\\Data\\LotTrace\_Mv2023.ndf | 158 |
| LotTrace | LotTrace\_Mv2024 | MV2024 | G:\\Data\\LotTrace\_Mv2024.ndf | 171 |
| LotTrace | LotTrace\_Mv2025 | MV2025 | F:\\Data\\LotTrace\_Mv2025.ndf | 183 |
| LotTrace | LotTrace\_Mv2026 | MV2026 | G:\\Data\\LotTrace\_Mv2026.ndf | 41 |
| LotTrace | LotTrace\_Idx | INDEXES | G:\\Data\\LotTrace\_Idx.ndf | 118 |
| LotTrace | LotTrace\_Log | LOG | H:\\Log\\LotTrace\_log.ldf | 96 |
| FrioDW | FrioDW\_F1 | FACT | J:\\DW\\FrioDW\_F1.ndf | 214 |
| FrioDW | FrioDW\_F2 | FACT | J:\\DW\\FrioDW\_F2.ndf | 214 |
| FrioDW | FrioDW\_F3 | FACT | J:\\DW\\FrioDW\_F3.ndf | 214 |
| FrioDW | FrioDW\_F4 | FACT | J:\\DW\\FrioDW\_F4.ndf | 214 |
| FrioDW | FrioDW\_F5 | FACT | J:\\DW\\FrioDW\_F5.ndf | 214 |
| FrioDW | FrioDW\_F6 | FACT | J:\\DW\\FrioDW\_F6.ndf | 214 |
| FrioDW | FrioDW\_F7 | FACT | J:\\DW\\FrioDW\_F7.ndf | 214 |
| FrioDW | FrioDW\_F8 | FACT | J:\\DW\\FrioDW\_F8.ndf | 214 |
| FrioDW | FrioDW\_Primary | PRIMARY | J:\\DW\\FrioDW.mdf | 74 |
| FrioDW | FrioDW\_Log | LOG | H:\\Log\\FrioDW\_log.ldf | 120 |
| DBAdmin | DBAdmin | PRIMARY | F:\\Data\\DBAdmin.mdf | 1 |
| DBAdmin | DBAdmin\_log | LOG | H:\\Log\\DBAdmin\_log.ldf | 1 |

**Sheet: Agent jobs**

| msdb jobs |   |   |   |   |   |
|---|---|---|---|---|---|
| job | schedule | owner | enabled | avg\_minutes | note |
| LSBackup\_MilkTrack | Every 15 min | sa | 1 | 0.6 |   |
| LSBackup\_ProducerPay | Every 15 min | sa | 1 | 0.3 |   |
| LSBackup\_LotTrace | Every 15 min | sa | 1 | 1.1 |   |
| LSAlert\_FRDSQL01 | Every 2 min | sa | 1 | 0.1 |   |
| DBA - Full backup | Sun 12:00 | sa | 1 | 318 | FrioDW also Wed 12:00 |
| DBA - Differential backup | Mon-Sat 12:00 | sa | 1 | 64 | Not FrioDW |
| DBA - Index maintenance MilkTrack | Daily 21:30 | sa | 1 | 52 | DBAdmin.dbo.usp\_IndexMaint |
| DBA - Index maintenance LotTrace | Daily 22:30 | sa | 1 | 118 | DBAdmin.dbo.usp\_IndexMaint |
| DBA - Index maintenance ProducerPay | Wed, Sat 22:15 | sa | 1 | 21 | DBAdmin.dbo.usp\_IndexMaint |
| DBA - Statistics | Daily 00:10 | sa | 1 | 47 | All user databases |
| DBA - CHECKDB | Sun 13:30 | sa | 1 | 402 | Full CHECKDB, all databases. Last clean run 2026-03-01 |
| DBA - Cycle errorlog | Mon 00:01 | sa | 1 | 0.1 |   |
| DBA - Purge msdb history | Mon 00:05 | sa | 1 | 3 |   |
| DW - Nightly load | Daily 01:30 | FRD\\svc\_dwload | 1 | 128 | Runs etl.usp\_Load\* then etl.usp\_RebuildAggregates and etl.usp\_CloseLoad. Writes the dispatch plan. Average of last 60 runs 2 h 08 min, longest 2 h 21 min |
| DW - Refresh extracts | Daily 06:15 | FRD\\svc\_dwload | 1 | 26 | Power BI extracts |
| DW - Columnstore reorganize | Sun 15:00 | FRD\\svc\_dwload | 1 | 74 |   |
| PPAY - Import tickets | Daily 04:40 | FRD\\svc\_ppay | 1 | 4 | ProducerPay.dbo.usp\_ImportTickets |
| PPAY - ACH file | On demand | FRD\\svc\_ppay | 1 | 2 | ProducerPay.dbo.usp\_ExportAch, started by Producer Payroll |
| PPAY - Assignment letters | 26th 18:00 | FRD\\svc\_ppay | 1 | 9 |   |
| MILK - Close stale tickets | Hourly :20 | FRD\\svc\_milk | 1 | 0.4 |   |
| MILK - Lab instrument pickup | Every 5 min | FRD\\svc\_milk | 1 | 0.7 | Reads \\\\frdlab02\\out |
| MILK - Route weekly build | Fri 18:00 | FRD\\svc\_milk | 1 | 12 |   |
| MILK - Permit expiry mail | Mon 06:30 | FRD\\svc\_milk | 1 | 0.2 | Database Mail profile FRD-Notify |
| LOT - Label queue watchdog | Every 1 min | FRD\\svc\_lot | 1 | 0.1 |   |
| LOT - EDI 856 out | Every 10 min | FRD\\svc\_lot | 1 | 0.9 | Linked server FRDEDI |
| LOT - Ageing room release | Daily 05:00 | FRD\\svc\_lot | 1 | 6 |   |
| LOT - Cold storage count | Daily 23:40 | FRD\\svc\_lot | 1 | 8 |   |
| HR - Badge to operator sync | Daily 02:15 | FRD\\svc\_lot | 1 | 3 | Linked server FRDHR |
| OLD - Plant 2 import |   | sa | 0 |   | Disabled 2022-04-11. Keep until audit done |
| OLD - Reindex all |   | sa | 0 |   | Replaced 2018 |

**Sheet: Linked servers**

| sys.servers where is\_linked = 1 |   |   |   |   |
|---|---|---|---|---|
| name | provider | data\_source | catalog | used by |
| FRDHR | SQLNCLI11 | frdhr01.friodrawdairy.coop | BadgeAdmin | HR - Badge to operator sync |
| FRDEDI | SQLNCLI11 | frdedi02.friodrawdairy.coop | EdiOut | LOT - EDI 856 out |
| FRDLAB | MSDASQL | DSN=FossLab (64-bit ODBC) |   | MILK - Lab instrument pickup, calibration lookup |

**Sheet: Assemblies**

| sys.assemblies where is\_user\_defined = 1 |   |   |   |   |   |
|---|---|---|---|---|---|
| Source code held by R. Munoz team until 2019; only the compiled DLL is on file (\\\\frdfs02\\it\\scale\\ScaleTicketParser.dll). |   |   |   |   |   |
| database | assembly | clr\_name | permission\_set | create\_date | used by |
| MilkTrack | ScaleTicketParser | scaleticketparser, version=1.4.0.0, culture=neutral, publickeytoken=null, processorarchitecture=msil | EXTERNAL\_ACCESS | 2017-06-14 | dbo.fn\_ParseScaleString, called by dbo.usp\_InsertScaleTicket |

**Sheet: Keys**

| Certificates and keys |   |   |   |   |
|---|---|---|---|---|
| scope | name | type | used for | note |
| master | FRD\_TDE\_2021 | Certificate | ProducerPay database encryption key | Subject FRD TDE 2021. Backed up 2021-03-12, \\\\frdsafe01\\keys\\sql (DBA and Controller) |
| ProducerPay | ##MS\_DatabaseMasterKey## | Database master key | Protects certBank | Encrypted by service master key and by password (sealed envelope, Controller) |
| ProducerPay | certBank | Certificate | Protects skBank |   |
| ProducerPay | skBank | Symmetric key AES\_256 | ProducerBank.AccountNoEnc | dbo.usp\_ExportAch |

**Sheet: Resource pools**

| sys.resource\_governor\_\* |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Classifier master.dbo.fn\_rg\_classifier. Enabled 2019-11-18 after report traffic slowed the scale house. |   |   |   |   |   |   |   |
| pool | workload group | min\_cpu\_percent | max\_cpu\_percent | max\_memory\_percent | group max\_dop | request\_max\_memory\_grant\_percent | members |
| default | default | 0 | 100 | 100 | 0 | 25 | Everything else |
| poolReporting | wgReporting | 0 | 35 | 30 | 4 | 15 | FRD\\svc\_reports, FRD\\svc\_powerbi |
| poolLoad | wgLoad | 0 | 80 | 60 | 8 | 40 | FRD\\svc\_dwload |

**Sheet: Cross-db references**

| sys.sql\_expression\_dependencies where referenced\_database\_name is not null |   |   |   |   |
|---|---|---|---|---|
| database | referencing\_object | type | referenced\_database | referenced\_object |
| MilkTrack | rpt.usp\_IntakeVsForecast | P | FrioDW | dbo.FactMilkForecast |
| ProducerPay | dbo.usp\_ImportTickets | P | MilkTrack | dbo.ScaleTicket |
| ProducerPay | dbo.usp\_BuildSettlement | P | MilkTrack | dbo.ScaleTicket |
| ProducerPay | dbo.usp\_BuildSettlement | P | MilkTrack | dbo.ComponentTest |
| ProducerPay | dbo.usp\_ReconcileTickets | P | MilkTrack | dbo.ScaleTicket |
| ProducerPay | dbo.vw\_ProducerQuality13Mo | V | FrioDW | dbo.FactComponentTest |
| ProducerPay | dbo.vw\_ProducerQuality13Mo | V | FrioDW | dbo.DimProducer |
| ProducerPay | dbo.vw\_ProducerQuality13Mo | V | FrioDW | dbo.DimDate |
| LotTrace | dbo.trg\_SiloDraw\_ai | TR | MilkTrack | dbo.SiloMovement |
| LotTrace | dbo.usp\_TraceForward | P | MilkTrack | dbo.ScaleTicket |
| LotTrace | dbo.usp\_TraceBack | P | MilkTrack | dbo.ScaleTicket |
| FrioDW | etl.usp\_LoadDimProducer | P | ProducerPay | dbo.Producer |
| FrioDW | etl.usp\_LoadDimLot | P | LotTrace | dbo.Lot |
| FrioDW | etl.usp\_LoadDimLot | P | LotTrace | dbo.Item |
| FrioDW | etl.usp\_LoadFactIntake | P | MilkTrack | dbo.ScaleTicket |
| FrioDW | etl.usp\_LoadFactComponentTest | P | MilkTrack | dbo.ComponentTest |
| FrioDW | etl.usp\_LoadFactComponentTest | P | MilkTrack | dbo.ScaleTicket |
| FrioDW | etl.usp\_LoadFactLotMovement | P | LotTrace | dbo.InventoryMovement |
| FrioDW | etl.usp\_LoadFactSettlement | P | ProducerPay | dbo.SettlementRun |
| FrioDW | etl.usp\_LoadFactSettlement | P | ProducerPay | dbo.SettlementLine |

**Sheet: Tier 1 statements**

| Tier 1 statement register (DBS-07 section 7) |   |   |   |   |
|---|---|---|---|---|
| database | object | statement\_no | query\_hash | business owner |
| MilkTrack | dbo.usp\_InsertScaleTicket | 1 | 0x1003C6EEDF4531A8 | Receiving |
| MilkTrack | dbo.usp\_AssignSilo | 2 | 0x89DF8C6E8AEF6488 | Receiving |
| MilkTrack | dbo.usp\_TankerQueue | 1 | 0x9D2A5709F2F38425 | Receiving |
| MilkTrack | dbo.usp\_GetOpenTickets | 1 | 0x22FE4C8084F04DE2 | Receiving |
| MilkTrack | dbo.usp\_RecordAntibioticTest | 1 | 0x47A3FF339FBE956D | Receiving |
| MilkTrack | dbo.usp\_SiloLevels | 1 | 0x7CD517D5C2F999F5 | Receiving |
| LotTrace | dbo.usp\_GetLotBalance | 1 | 0x08B38AD075254D6D | Plant quality |
| LotTrace | dbo.usp\_ReleaseLot | 2 | 0x19AC3EEDF3E66DB9 | Plant quality |
| LotTrace | dbo.usp\_PrintCaseLabel | 1 | 0xF95504E8F36FFF89 | Plant quality |
| LotTrace | dbo.usp\_RecordMakeStep | 1 | 0x3FBED2576E89B5A4 | Plant quality |
| LotTrace | dbo.usp\_TraceForward | 3 | 0x7D78700E29C7168F | Plant quality |
| LotTrace | dbo.usp\_TraceBack | 3 | 0xF9DCE9047EFF3BC2 | Plant quality |
| ProducerPay | dbo.usp\_BuildSettlement | 2 | 0xF885F068D938A864 | Producer Payroll |
| ProducerPay | dbo.usp\_ReconcileTickets | 1 | 0x5BE2C054F1A16220 | Producer Payroll |
| ProducerPay | dbo.usp\_ApplyDeductions | 1 | 0xE39FEE887181A2AE | Producer Payroll |

**Sheet: Index usage**

| Largest and busiest indexes (sys.dm\_db\_index\_usage\_stats, week of 9 Feb) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| database | object | index | object\_type | index\_type | rows | size\_gb | seeks | scans | updates |
| LotTrace | dbo.InventoryMovement | PK\_InventoryMovement | USER\_TABLE | CLUSTERED | 412806114 | 318.4 | 21044 | 9180 | 74410 |
| LotTrace | dbo.InventoryMovement | IX\_InvMv\_Lot | USER\_TABLE | NONCLUSTERED | 412806114 | 41.2 | 38110 | 2204 | 74410 |
| LotTrace | dbo.vwLotBalance | UCX\_vwLotBalance | VIEW | CLUSTERED | 1964208 | 0.2 | 198412 | 310 | 148820 |
| LotTrace | dbo.Lot | PK\_Lot | USER\_TABLE | CLUSTERED | 1288420 | 0.9 | 902114 | 611 | 18402 |
| LotTrace | dbo.LotVat | PK\_LotVat | USER\_TABLE | CLUSTERED | 3864110 | 0.4 | 41200 | 320 | 8400 |
| LotTrace | dbo.LotHold | PK\_LotHold | USER\_TABLE | CLUSTERED | 44120 | 0.1 | 12890 | 88 | 212 |
| LotTrace | dbo.Pallet | PK\_Pallet | USER\_TABLE | CLUSTERED | 6011872 | 1.8 | 311204 | 402 | 91230 |
| LotTrace | dbo.Pallet | UX\_Pallet\_Sscc | USER\_TABLE | NONCLUSTERED | 6011872 | 0.4 | 288114 | 0 | 12800 |
| LotTrace | dbo.MakeStep | PK\_MakeStep | USER\_TABLE | CLUSTERED | 98114020 | 24.7 | 18210 | 940 | 74800 |
| LotTrace | dbo.SiloDraw | PK\_SiloDraw | USER\_TABLE | CLUSTERED | 1022871 | 0.1 | 22018 | 1204 | 1610 |
| LotTrace | dbo.SiloDraw | IX\_SiloDraw\_Vat | USER\_TABLE | NONCLUSTERED | 1022871 | 0.1 | 9944 | 0 | 1610 |
| LotTrace | dbo.ShipmentLine | PK\_ShipmentLine | USER\_TABLE | CLUSTERED | 18820416 | 2.2 | 61220 | 1877 | 20114 |
| MilkTrack | dbo.ScaleTicket | PK\_ScaleTicket | USER\_TABLE | CLUSTERED | 462118 | 0.9 | 88210 | 2912 | 3410 |
| MilkTrack | dbo.ScaleTicket | UX\_ScaleTicket\_No | USER\_TABLE | NONCLUSTERED | 462118 | 0.1 | 14002 | 0 | 812 |
| MilkTrack | dbo.ScaleTicket | IX\_ScaleTicket\_TruckOut | USER\_TABLE | NONCLUSTERED | 462118 | 0.1 | 6120 | 4 | 1624 |
| MilkTrack | dbo.ComponentTest | PK\_ComponentTest | USER\_TABLE | CLUSTERED | 1902244 | 0.2 | 1204 | 2044 | 3288 |
| MilkTrack | dbo.ComponentTest | IX\_ComponentTest\_Ticket | USER\_TABLE | NONCLUSTERED | 1902244 | 0.1 | 30112 | 12 | 3288 |
| MilkTrack | dbo.SiloMovement | PK\_SiloMovement | USER\_TABLE | CLUSTERED | 61220418 | 4.4 | 21800 | 4120 | 81200 |
| MilkTrack | dbo.SiloMovement | IX\_SiloMovement\_Silo | USER\_TABLE | NONCLUSTERED | 61220418 | 2.9 | 81100 | 0 | 81200 |
| MilkTrack | dbo.SiloTelemetry | CIX\_SiloTelemetry | USER\_TABLE | CLUSTERED | 2204118930 | 141 | 1180 | 410 | 604800 |
| MilkTrack | dbo.TicketImage | PK\_TicketImage | USER\_TABLE | CLUSTERED | 1386354 | 301.5 | 4020 | 0 | 2436 |
| ProducerPay | dbo.SettlementTicket | PK\_SettlementTicket | USER\_TABLE | CLUSTERED | 214880 | 0.1 | 420 | 311 | 3711 |
| ProducerPay | dbo.SettlementLine | PK\_SettlementLine | USER\_TABLE | CLUSTERED | 641204 | 0.1 | 612 | 204 | 11091 |
| ProducerPay | dbo.ProducerLedger | PK\_ProducerLedger | USER\_TABLE | CLUSTERED | 1944120 | 0.4 | 30240 | 88 | 9120 |
| ProducerPay | dbo.StatementArchive | PK\_StatementArchive | USER\_TABLE | CLUSTERED | 88410 | 171.8 | 904 | 0 | 312 |
| FrioDW | dbo.FactLotMovement | CCI\_FactLotMovement | USER\_TABLE | CLUSTERED COLUMNSTORE | 6120448210 | 402 | 0 | 2204 | 7 |
| FrioDW | dbo.FactSiloReading | CCI\_FactSiloReading | USER\_TABLE | CLUSTERED COLUMNSTORE | 21804116300 | 688 | 0 | 911 | 7 |
| FrioDW | dbo.FactComponentTest | CCI\_FactComponentTest | USER\_TABLE | CLUSTERED COLUMNSTORE | 1902244 | 0.3 | 0 | 820 | 7 |
| FrioDW | dbo.FactIntake | CCI\_FactIntake | USER\_TABLE | CLUSTERED COLUMNSTORE | 462118 | 0.1 | 0 | 611 | 7 |
| FrioDW | dbo.AggDailyPosition | CCI\_AggDailyPosition | USER\_TABLE | CLUSTERED COLUMNSTORE | 88204110 | 1.9 | 0 | 1440 | 7 |
| FrioDW | dbo.DimLot | PK\_DimLot | USER\_TABLE | CLUSTERED | 1288420 | 0.4 | 4200 | 610 | 7 |

… (1 more sheets in the original file: Connections)

## FRDSQL01\_modules\_extract.sql

[Open the file](inputs/FRDSQL01_modules_extract.sql) · SQL code, 42 KB

```
/*
   Server      FRDSQL01
   Extract     Programmable objects, CR-2026-0117
   Scripted    2026-03-05 16:42 by FRD\fluna (scripted from sys.sql_modules, sys.assemblies, sys.tables)
   Included    master      logon / classifier functions
               DBAdmin     maintenance procedures
               MilkTrack   tables used by intake, Tier 1 procedures, rpt schema, frequently called procedures
               ProducerPay tables used by settlement, dbo and rpt schemas
               LotTrace    tables used by lot balance, Tier 1 procedures, triggers, rpt schema
               FrioDW      etl schema
   Permissions, extended properties and SET options omitted.
*/


/* ============================================================================
   DATABASE  master
   SQL Server 2016, compatibility level 130
   ============================================================================ */
USE [master];
GO

-- SQL_SCALAR_FUNCTION   dbo.fn_rg_classifier                        modify_date 2019-11-18
CREATE FUNCTION dbo.fn_rg_classifier() RETURNS sysname WITH SCHEMABINDING
AS
BEGIN
    DECLARE @g sysname = N'default';
    IF SUSER_SNAME() IN (N'FRD\svc_reports', N'FRD\svc_powerbi') SET @g = N'wgReporting';
    IF SUSER_SNAME() = N'FRD\svc_dwload'                          SET @g = N'wgLoad';
    RETURN @g;
END
GO


/* ============================================================================
   DATABASE  DBAdmin
   compatibility level 130
   ============================================================================ */
USE [DBAdmin];
GO

-- USER_TABLE            dbo.MaintIndexList                          modify_date 2018-02-06
CREATE TABLE dbo.MaintIndexList
( DatabaseName   sysname      NOT NULL,
  SchemaName     sysname      NOT NULL,
  TableName      sysname      NOT NULL,
  IndexName      sysname      NOT NULL,
  RebuildPct     tinyint      NOT NULL DEFAULT (30),
  ReorgPct       tinyint      NOT NULL DEFAULT (10),
  MaxDop         tinyint      NOT NULL DEFAULT (4),
  IsActive       bit          NOT NULL DEFAULT (1),
  CONSTRAINT PK_MaintIndexList PRIMARY KEY (DatabaseName, SchemaName, TableName, IndexName) );
GO

-- SQL_STORED_PROCEDURE  dbo.usp_IndexMaint                          modify_date 2021-08-30
CREATE PROCEDURE dbo.usp_IndexMaint
    @DatabaseName sysname,
    @MaxMinutes   int = 180
AS
/* Called nightly by job DBA - Index maintenance. FL 2021-08: max duration 1 min so label printing is not held up */
SET NOCOUNT ON;
DECLARE @sql nvarchar(max), @start datetime2(0) = SYSDATETIME(), @s sysname, @t sysname, @i sysname,
        @frag float, @rebuild tinyint, @reorg tinyint, @dop tinyint;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR
    SELECT SchemaName, TableName, IndexName, RebuildPct, ReorgPct, MaxDop
    FROM   dbo.MaintIndexList WHERE DatabaseName = @DatabaseName AND IsActive = 1;
OPEN c;
FETCH NEXT FROM c INTO @s, @t, @i, @rebuild, @reorg, @dop;
WHILE @@FETCH_STATUS = 0 AND DATEDIFF(MINUTE, @start, SYSDATETIME()) < @MaxMinutes
BEGIN
    EXEC dbo.usp_GetFragmentation @DatabaseName, @s, @t, @i, @frag OUTPUT;
    SET @sql = NULL;
    IF @frag >= @rebuild
        SET @sql = N'ALTER INDEX ' + QUOTENAME(@i) + N' ON ' + QUOTENAME(@DatabaseName) + N'.' + QUOTENAME(@s) + N'.' + QUOTENAME(@t)
                 + N' REBUILD WITH (ONLINE = ON (WAIT_AT_LOW_PRIORITY (MAX_DURATION = 1 MINUTES, ABORT_AFTER_WAIT = SELF)),'
                 + N' SORT_IN_TEMPDB = ON, DATA_COMPRESSION = PAGE, MAXDOP = ' + CAST(@dop AS nvarchar(3)) + N');';
    ELSE IF @frag >= @reorg
        SET @sql = N'ALTER INDEX ' + QUOTENAME(@i) + N' ON ' + QUOTENAME(@DatabaseName) + N'.' + QUOTENAME(@s) + N'.' + QUOTENAME(@t) + N' REORGANIZE;';
    IF @sql IS NOT NULL
    BEGIN
        INSERT dbo.MaintLog (DatabaseName, IndexName, Frag, Command, StartTime) VALUES (@DatabaseName, @i, @frag, @sql, SYSDATETIME());
        EXEC sys.sp_executesql @sql;
        UPDATE dbo.MaintLog SET EndTime = SYSDATETIME() WHERE LogId = SCOPE_IDENTITY();
    END;
    FETCH NEXT FROM c INTO @s, @t, @i, @rebuild, @reorg, @dop;
END;
CLOSE c; DEALLOCATE c;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetFragmentation                    modify_date 2018-02-06
CREATE PROCEDURE dbo.usp_GetFragmentation
    @DatabaseName sysname, @SchemaName sysname, @TableName sysname, @IndexName sysname, @Frag float OUTPUT
AS
SET NOCOUNT ON;
DECLARE @sql nvarchar(max) = N'SELECT @f = MAX(p.avg_fragmentation_in_percent)
FROM ' + QUOTENAME(@DatabaseName) + N'.sys.indexes i
CROSS APPLY sys.dm_db_index_physical_stats(DB_ID(@d), i.object_id, i.index_id, NULL, ''LIMITED'') p
WHERE i.name = @i AND i.object_id = OBJECT_ID(QUOTENAME(@d) + N''.'' + QUOTENAME(@s) + N''.'' + QUOTENAME(@t));';
EXEC sys.sp_executesql @sql, N'@d sysname, @s sysname, @t sysname, @i sysname, @f float OUTPUT',
     @DatabaseName, @SchemaName, @TableName, @IndexName, @Frag OUTPUT;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_StatsMaint                          modify_date 2018-02-06
CREATE PROCEDURE dbo.usp_StatsMaint @DatabaseName sysname
AS
SET NOCOUNT ON;
DECLARE @sql nvarchar(max) = N'USE ' + QUOTENAME(@DatabaseName) + N'; EXEC sys.sp_updatestats;';
EXEC sys.sp_executesql @sql;
GO


/* ============================================================================
   DATABASE  MilkTrack
   compatibility level 110
   ============================================================================ */
USE [MilkTrack];
GO

-- USER_TABLE            dbo.ScaleTicket                             modify_date 2022-05-11
CREATE TABLE dbo.ScaleTicket
( TicketId        bigint IDENTITY(1,1) NOT NULL,
  TicketNo        char(11)       NOT NULL,
  HaulerId        int            NOT NULL,
  TruckNo         varchar(12)    NOT NULL,
  RouteId         int            NOT NULL,
  ProducerId      int            NOT NULL,
  WeighInTime     datetime       NOT NULL,
  WeighOutTime    datetime       NULL,
  GrossLb         int            NOT NULL,
  TareLb          int            NULL,
  NetLb           AS (GrossLb - TareLb) PERSISTED,
  TemperatureF    decimal(4,1)   NULL,
  SiloId          smallint       NULL,
  AntibioticResult char(1)       NULL,   -- N negative, P positive, I inhibited / retest
  StatusCode      char(2)        NOT NULL DEFAULT ('OP'),
  RawScaleString  varchar(200)   NULL,
  CONSTRAINT PK_ScaleTicket PRIMARY KEY CLUSTERED (TicketId) );
CREATE UNIQUE INDEX UX_ScaleTicket_No ON dbo.ScaleTicket (TicketNo);
CREATE INDEX IX_ScaleTicket_TruckOut ON dbo.ScaleTicket (TruckNo, WeighOutTime) INCLUDE (ProducerId, NetLb, SiloId, StatusCode);
GO

-- USER_TABLE            dbo.ComponentTest                           modify_date 2019-03-22
CREATE TABLE dbo.ComponentTest
( TestId bigint IDENTITY(1,1) NOT NULL CONSTRAINT PK_ComponentTest PRIMARY KEY,
  TicketId bigint NOT NULL, ProducerId int NOT NULL, ComponentCode char(3) NOT NULL,  -- FAT PRO OSO SCC
  ResultValue decimal(9,4) NOT NULL, TestedAt datetime NOT NULL, InstrumentId smallint NOT NULL );
GO

-- CLR_TABLE_VALUED_FUNCTIONdbo.fn_ParseScaleString                     modify_date 2017-06-14
CREATE FUNCTION dbo.fn_ParseScaleString (@raw nvarchar(200))
RETURNS TABLE (GrossLb int, TruckNo nvarchar(12), ScaleId int, StableFlag bit)
AS EXTERNAL NAME ScaleTicketParser.[FrioDraw.Scale.Parser].ParseIndicator;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_InsertScaleTicket                   modify_date 2022-05-11
CREATE PROCEDURE dbo.usp_InsertScaleTicket
    @RawScaleString varchar(200), @HaulerId int, @RouteId int, @ProducerId int, @TicketNo char(11) OUTPUT
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @GrossLb int, @TruckNo varchar(12), @Stable bit;
SELECT @GrossLb = GrossLb, @TruckNo = TruckNo, @Stable = StableFlag FROM dbo.fn_ParseScaleString(@RawScaleString);
IF @Stable = 0 OR @GrossLb IS NULL
    THROW 50110, 'Scale indicator not stable - reweigh', 1;
SET @TicketNo = 'R' + CONVERT(char(6), GETDATE(), 12) + RIGHT('000' + CAST(NEXT VALUE FOR dbo.sqTicket AS varchar(4)), 4);
INSERT dbo.ScaleTicket (TicketNo, HaulerId, TruckNo, RouteId, ProducerId, WeighInTime, GrossLb, RawScaleString)
VALUES (@TicketNo, @HaulerId, @TruckNo, @RouteId, @ProducerId, GETDATE(), @GrossLb, @RawScaleString);
GO

-- SQL_STORED_PROCEDURE  dbo.usp_AssignSilo                          modify_date 2023-01-19
CREATE PROCEDURE dbo.usp_AssignSilo @TicketId bigint, @SiloId smallint OUTPUT
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @lb int = (SELECT GrossLb - 26500 FROM dbo.ScaleTicket WHERE TicketId = @TicketId);
SELECT TOP (1) @SiloId = s.SiloId
FROM   dbo.Silo s
JOIN   dbo.SiloMovement mv ON mv.SiloId = s.SiloId AND mv.MovementTime >= s.LastCipTime
LEFT JOIN dbo.SiloHold h   ON h.SiloId = s.SiloId AND h.ReleasedAt IS NULL
WHERE  s.ProductCode = 'RAW' AND h.SiloId IS NULL AND s.LastCipTime > DATEADD(HOUR, -72, GETDATE())
GROUP  BY s.SiloId, s.CapacityLb
HAVING s.CapacityLb - SUM(mv.QtyLb) >= @lb
ORDER  BY s.CapacityLb - SUM(mv.QtyLb);
IF @SiloId IS NULL THROW 50121, 'No silo with sufficient headroom', 1;
UPDATE dbo.ScaleTicket SET SiloId = @SiloId, StatusCode = 'AS' WHERE TicketId = @TicketId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_TankerQueue                         modify_date 2021-10-04
CREATE PROCEDURE dbo.usp_TankerQueue @BayGroup char(1) = NULL
AS
SET NOCOUNT ON;
SELECT t.TicketNo, t.TruckNo, h.HaulerName, r.RouteCode, t.WeighInTime, DATEDIFF(MINUTE, t.WeighInTime, GETDATE()) AS WaitMin,
       t.AntibioticResult, t.SiloId, t.StatusCode
FROM   dbo.ScaleTicket t
JOIN   dbo.Hauler h ON h.HaulerId = t.HaulerId
JOIN   dbo.Route r  ON r.RouteId = t.RouteId
WHERE  t.StatusCode IN ('OP','AS','TS') AND t.WeighInTime > DATEADD(HOUR, -18, GETDATE())
  AND (@BayGroup IS NULL OR r.BayGroup = @BayGroup)
ORDER  BY t.WeighInTime;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetOpenTickets                      modify_date 2021-10-04
CREATE PROCEDURE dbo.usp_GetOpenTickets @HaulerId int = NULL
AS
SET NOCOUNT ON;
SELECT t.TicketId, t.TicketNo, t.TruckNo, p.ProducerName, t.GrossLb, t.TemperatureF, t.AntibioticResult
FROM   dbo.ScaleTicket t
JOIN   dbo.Producer p ON p.ProducerId = t.ProducerId
LEFT JOIN dbo.LabSample ls ON ls.TicketId = t.TicketId AND ls.SampleType = 'TK'
WHERE  t.WeighOutTime IS NULL AND (@HaulerId IS NULL OR t.HaulerId = @HaulerId)
ORDER  BY t.TicketId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_RecordAntibioticTest                modify_date 2020-07-30
CREATE PROCEDURE dbo.usp_RecordAntibioticTest @TicketId bigint, @Result char(1), @KitLot varchar(20), @TestedBy int
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
BEGIN TRAN;
    UPDATE dbo.ScaleTicket SET AntibioticResult = @Result, StatusCode = CASE @Result WHEN 'N' THEN 'TS' ELSE 'RJ' END WHERE TicketId = @TicketId;
    INSERT dbo.AntibioticTest (TicketId, Result, KitLot, TestedBy, TestedAt) VALUES (@TicketId, @Result, @KitLot, @TestedBy, GETDATE());
COMMIT;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_SiloLevels                          modify_date 2021-10-04
CREATE PROCEDURE dbo.usp_SiloLevels
AS
SET NOCOUNT ON;
SELECT s.SiloId, s.SiloName, s.ProductCode, s.CapacityLb, SUM(mv.QtyLb) AS OnHandLb, s.LastCipTime
FROM   dbo.Silo s
LEFT JOIN dbo.SiloMovement mv ON mv.SiloId = s.SiloId AND mv.MovementTime >= s.LastCipTime
WHERE  s.IsActive = 1
GROUP  BY s.SiloId, s.SiloName, s.ProductCode, s.CapacityLb, s.LastCipTime
ORDER  BY s.SiloId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetProducer                         modify_date 2016-04-09
CREATE PROCEDURE dbo.usp_GetProducer
    @ProducerId int
AS
SET NOCOUNT ON;
SELECT ProducerId,
       ProducerNo,
       ProducerName,
       PermitNo,
       County,
       StateCode,
       IsActive,
       StartDate
FROM   dbo.Producer
WHERE  ProducerId = @ProducerId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetHauler                           modify_date 2016-04-09
CREATE PROCEDURE dbo.usp_GetHauler
    @HaulerId int
AS
SET NOCOUNT ON;
SELECT HaulerId,
       HaulerName,
       DotNumber,
       Phone,
       IsActive
FROM   dbo.Hauler
WHERE  HaulerId = @HaulerId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetLabSample                        modify_date 2018-09-12
CREATE PROCEDURE dbo.usp_GetLabSample
    @SampleId bigint
AS
SET NOCOUNT ON;
SELECT SampleId,
       TicketId,
       SampleType,
       CollectedAt,
       BottleNo,
       InstrumentFileId
FROM   dbo.LabSample
WHERE  SampleId = @SampleId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_WashTagLookup                       modify_date 2018-09-12
CREATE PROCEDURE dbo.usp_WashTagLookup
    @TruckNo varchar(12)
AS
SET NOCOUNT ON;
SELECT WashTagId,
       TruckNo,
       WashedAt,
       WashStation,
       SealNo
FROM   dbo.WashTag
WHERE  TruckNo = @TruckNo
  AND  WashedAt > DATEADD(HOUR, -72, GETDATE());
GO

-- SQL_SCALAR_FUNCTION   dbo.fn_ComponentAvg                         modify_date 2016-04-09
CREATE FUNCTION dbo.fn_ComponentAvg (@ProducerId int, @Code char(3), @From datetime, @To datetime) RETURNS decimal(9,4)
AS
BEGIN
    DECLARE @v decimal(9,4);
    SELECT @v = AVG(ResultValue) FROM dbo.ComponentTest
    WHERE ProducerId = @ProducerId AND ComponentCode = @Code AND TestedAt >= @From AND TestedAt < @To;
    RETURN ISNULL(@v, 0);
END
GO

-- SQL_STORED_PROCEDURE  dbo.usp_ComponentAverages                   modify_date 2020-12-01
CREATE PROCEDURE dbo.usp_ComponentAverages @From datetime, @To datetime
AS
SET NOCOUNT ON;
SELECT p.ProducerId, p.ProducerNo, p.ProducerName,
       dbo.fn_ComponentAvg(p.ProducerId, 'FAT', @From, @To) AS Butterfat,
       dbo.fn_ComponentAvg(p.ProducerId, 'PRO', @From, @To) AS Protein,
       dbo.fn_ComponentAvg(p.ProducerId, 'OSO', @From, @To) AS OtherSolids,
       dbo.fn_ComponentAvg(p.ProducerId, 'SCC', @From, @To) AS SomaticCells
FROM   dbo.Producer p WHERE p.IsActive = 1;
GO

-- SQL_STORED_PROCEDURE  rpt.usp_ShiftIntakeSummary                  modify_date 2022-02-17
CREATE PROCEDURE rpt.usp_ShiftIntakeSummary @From datetime, @To datetime
AS
SET NOCOUNT ON;
SELECT CAST(t.WeighInTime AS date) AS IntakeDate,
       CASE WHEN DATEPART(HOUR, t.WeighInTime) BETWEEN 6 AND 17 THEN 'D' ELSE 'N' END AS ShiftCode,
       COUNT(*) AS Loads, SUM(t.NetLb) AS NetLb, AVG(t.TemperatureF) AS AvgTempF,
       AVG(DATEDIFF(MINUTE, t.WeighInTime, t.WeighOutTime) * 1.0) AS AvgTurnMin,
       SUM(CASE WHEN t.StatusCode = 'RJ' THEN 1 ELSE 0 END) AS Rejected
FROM   dbo.ScaleTicket t
WHERE  t.WeighInTime >= @From AND t.WeighInTime < @To
GROUP  BY CAST(t.WeighInTime AS date), CASE WHEN DATEPART(HOUR, t.WeighInTime) BETWEEN 6 AND 17 THEN 'D' ELSE 'N' END
ORDER  BY IntakeDate, ShiftCode;
GO

-- SQL_STORED_PROCEDURE  rpt.usp_IntakeVsForecast                    modify_date 2023-06-06
CREATE PROCEDURE rpt.usp_IntakeVsForecast @WeekStart date
AS
SET NOCOUNT ON;
SELECT f.ForecastDate, f.ForecastLb, x.ActualLb, x.ActualLb - f.ForecastLb AS VarianceLb
FROM   FrioDW.dbo.FactMilkForecast f
LEFT JOIN ( SELECT CAST(WeighInTime AS date) AS d, SUM(NetLb) AS ActualLb FROM dbo.ScaleTicket
            WHERE WeighInTime >= @WeekStart AND WeighInTime < DATEADD(DAY, 7, @WeekStart) GROUP BY CAST(WeighInTime AS date) ) x ON x.d = f.ForecastDate
WHERE  f.ForecastDate >= @WeekStart AND f.ForecastDate < DATEADD(DAY, 7, @WeekStart)
ORDER  BY f.ForecastDate;
GO

-- SQL_STORED_PROCEDURE  rpt.usp_RejectedLoads12Mo                   modify_date 2020-07-30
CREATE PROCEDURE rpt.usp_RejectedLoads12Mo
AS
SET NOCOUNT ON;
SELECT p.ProducerNo, p.ProducerName, COUNT(*) AS Loads, SUM(CASE WHEN t.StatusCode='RJ' THEN 1 ELSE 0 END) AS Rejected, SUM(CASE WHEN t.StatusCode='RJ' THEN t.NetLb ELSE 0 END) AS RejectedLb
FROM   dbo.ScaleTicket t JOIN dbo.Producer p ON p.ProducerId = t.ProducerId
WHERE  t.WeighInTime >= DATEADD(MONTH, -12, GETDATE())
GROUP  BY p.ProducerNo, p.ProducerName HAVING SUM(CASE WHEN t.StatusCode='RJ' THEN 1 ELSE 0 END) > 0;
GO

-- SQL_STORED_PROCEDURE  rpt.usp_HaulerScorecard                     modify_date 2021-03-15
CREATE PROCEDURE rpt.usp_HaulerScorecard @Month date
AS
SET NOCOUNT ON;
SELECT h.HaulerName, COUNT(*) AS Loads, AVG(t.TemperatureF) AS AvgTempF, MAX(t.TemperatureF) AS MaxTempF,
       PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY DATEDIFF(MINUTE, t.WeighInTime, t.WeighOutTime)) OVER (PARTITION BY h.HaulerName) AS MedianTurnMin
INTO   #s
FROM   dbo.ScaleTicket t JOIN dbo.Hauler h ON h.HaulerId = t.HaulerId
WHERE  t.WeighInTime >= @Month AND t.WeighInTime < DATEADD(MONTH, 1, @Month)
GROUP  BY h.HaulerName, t.WeighInTime, t.WeighOutTime;
SELECT HaulerName, SUM(Loads) AS Loads, AVG(AvgTempF) AS AvgTempF, MAX(MaxTempF) AS MaxTempF, MAX(MedianTurnMin) AS MedianTurnMin FROM #s GROUP BY HaulerName;
GO


/* ============================================================================
   DATABASE  ProducerPay
   compatibility level 120, TDE
   ============================================================================ */
USE [ProducerPay];
GO

-- USER_TABLE            dbo.SettlementTicket                        modify_date 2020-10-26
CREATE TABLE dbo.SettlementTicket
( SettlementTicketId bigint IDENTITY(1,1) NOT NULL,
  PayPeriod       char(7)        NOT NULL,          -- yyyy-mm
  ProducerId      int            NOT NULL,
  TruckNo         varchar(12)    NOT NULL,
  WeighOutTime    datetime2(7)   NOT NULL,
  NetLb           int            NOT NULL,
  SplitPct        decimal(5,2)   NOT NULL DEFAULT (100),
  AssignedTo      int            NULL,
  ImportedAt      datetime2(0)   NOT NULL DEFAULT (SYSDATETIME()),
  CONSTRAINT PK_SettlementTicket PRIMARY KEY CLUSTERED (PayPeriod, SettlementTicketId) );
CREATE INDEX IX_SettlementTicket_Truck ON dbo.SettlementTicket (TruckNo, WeighOutTime);
GO

-- USER_TABLE            dbo.SettlementLine                          modify_date 2020-10-26
CREATE TABLE dbo.SettlementLine
( RunId int NOT NULL, SettlementTicketId bigint NOT NULL, ProducerId int NOT NULL, NetCwt decimal(12,4) NOT NULL,
  ButterfatLb decimal(12,4) NOT NULL, ProteinLb decimal(12,4) NOT NULL, OtherSolidsLb decimal(12,4) NOT NULL,
  SccAdj decimal(9,5) NOT NULL, GrossPay money NOT NULL,
  CONSTRAINT PK_SettlementLine PRIMARY KEY (RunId, SettlementTicketId) );
GO

-- SQL_STORED_PROCEDURE  dbo.usp_ImportTickets                       modify_date 2020-10-26
CREATE PROCEDURE dbo.usp_ImportTickets @PayPeriod char(7)
AS
/* Runs daily 04:40 - job PPAY - Import tickets. Split loads are halved by route office after import. */
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @from datetime = CAST(@PayPeriod + '-01' AS datetime);
INSERT dbo.SettlementTicket (PayPeriod, ProducerId, TruckNo, WeighOutTime, NetLb)
SELECT @PayPeriod, t.ProducerId, t.TruckNo, t.WeighOutTime, t.NetLb
FROM   MilkTrack.dbo.ScaleTicket t
WHERE  t.WeighOutTime >= @from AND t.WeighOutTime < DATEADD(MONTH, 1, @from) AND t.StatusCode = 'CL'
  AND  t.WeighOutTime > (SELECT ISNULL(MAX(LastWeighOut), '19000101') FROM dbo.ImportWatermark WHERE PayPeriod = @PayPeriod);
UPDATE dbo.ImportWatermark SET LastWeighOut = (SELECT MAX(WeighOutTime) FROM MilkTrack.dbo.ScaleTicket WHERE StatusCode = 'CL'), UpdatedAt = SYSDATETIME() WHERE PayPeriod = @PayPeriod;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_BuildSettlement                     modify_date 2023-11-08
CREATE PROCEDURE dbo.usp_BuildSettlement @PayPeriod char(7), @RunType char(1), @RunId int OUTPUT   -- T trial, F final
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
INSERT dbo.SettlementRun (PayPeriod, RunType, StartedAt, StartedBy) VALUES (@PayPeriod, @RunType, SYSDATETIME(), SUSER_SNAME());
SET @RunId = SCOPE_IDENTITY();

INSERT dbo.SettlementLine (RunId, SettlementTicketId, ProducerId, NetCwt, ButterfatLb, ProteinLb, OtherSolidsLb, SccAdj, GrossPay)
SELECT @RunId, st.SettlementTicketId, st.ProducerId,
       st.NetLb * st.SplitPct / 10000.0,

… (the rest is in the original file)
```

## FRDSQLT1\_ERRORLOG.txt

[Open the file](inputs/FRDSQLT1_ERRORLOG.txt) · text, 159 KB

```
��2026-02-27 18:02:11.37 Server      Microsoft SQL Server 2022 (RTM-CU21) (KB5065865) - 16.0.4215.2 (X64) 
	Aug 11 2025 13:24:21 
	Copyright (C) 2022 Microsoft Corporation
	Developer Edition (64-bit) on Windows Server 2022 Standard 10.0 <X64> (Build 20348: ) (Hypervisor)

2026-02-27 18:02:11.44 Server      UTC adjustment: -6:00
2026-02-27 18:02:11.48 Server      (c) Microsoft Corporation.
2026-02-27 18:02:11.55 Server      All rights reserved.
2026-02-27 18:02:11.63 Server      Server process ID is 4312.
2026-02-27 18:02:11.68 Server      System Manufacturer: 'VMware, Inc.', System Model: 'VMware7,1'.
2026-02-27 18:02:11.72 Server      Authentication mode is MIXED.
2026-02-27 18:02:11.80 Server      Logging SQL Server messages in file 'D:\MSSQL16.MSSQLSERVER\MSSQL\Log\ERRORLOG'.
2026-02-27 18:02:11.86 Server      The service account is 'FRD\svc_sqltest'. This is an informational message; no user action is required.
2026-02-27 18:02:11.90 Server      Registry startup parameters: 
	 -d D:\MSSQL16.MSSQLSERVER\MSSQL\DATA\master.mdf
	 -e D:\MSSQL16.MSSQLSERVER\MSSQL\Log\ERRORLOG
	 -l D:\MSSQL16.MSSQLSERVER\MSSQL\DATA\mastlog.ldf
2026-02-27 18:02:11.93 Server      Command Line Startup Parameters:
	 -s "MSSQLSERVER"
2026-02-27 18:02:11.96 Server      SQL Server detected 16 sockets with 1 cores per socket and 1 logical processors per socket, 16 total logical processors; using 16 logical processors based on SQL Server licensing. This is an informational message; no user action is required.
2026-02-27 18:02:12.04 Server      SQL Server is starting at normal priority base (=7). This is an informational message only. No user action is required.
2026-02-27 18:02:12.11 Server      Detected 196607 MB of RAM. This is an informational message; no user action is required.
2026-02-27 18:02:12.14 Server      Using conventional memory in the memory manager.
2026-02-27 18:02:12.21 Server      Database Instant File Initialization: enabled. For security and performance considerations see the topic 'Database Instant File Initialization' in SQL Server Books Online. This is an informational message only. No user action is required.
2026-02-27 18:02:12.29 Server      Query Store settings initialized with enabled = 1, 
2026-02-27 18:02:12.35 Server      Node configuration: node 0: CPU mask: 0x000000000000ffff:0 Active CPU mask: 0x000000000000ffff:0. This message provides a description of the NUMA configuration for this computer. This is an informational message only. No user action is required.
2026-02-27 18:02:12.40 Server      Using dynamic lock allocation.  Initial allocation of 2500 Lock blocks and 5000 Lock Owner blocks per node.  This is an informational message only.  No user action is required.
2026-02-27 18:02:12.51 spid9s      Starting up database 'master'.
2026-02-27 18:02:12.57 spid9s      Resource governor reconfiguration succeeded.
2026-02-27 18:02:12.62 spid9s      SQL Server Audit is starting the audits. This is an informational message. No user action is required.
2026-02-27 18:02:12.78 spid9s      Server name is 'FRDSQLT1'. This is an informational message only. No user action is required.
2026-02-27 18:02:12.90 spid9s      Starting up database 'mssqlsystemresource'.
2026-02-27 18:02:13.01 spid9s      The resource database build version is 16.00.4215. This is an informational message only. No user action is required.
2026-02-27 18:02:13.16 spid9s      Starting up database 'model'.
2026-02-27 18:02:13.26 spid9s      Clearing tempdb database.
2026-02-27 18:02:13.41 spid9s      Starting up database 'tempdb'.
2026-02-27 18:02:13.55 spid9s      The tempdb database has 8 data file(s).
2026-02-27 18:02:13.62 Server      A self-generated certificate was successfully loaded for encryption.
2026-02-27 18:02:13.70 Server      Server is listening on [ 'any' <ipv4> 1433] accept sockets 1.
2026-02-27 18:02:13.78 Server      Server is listening on [ 127.0.0.1 <ipv4> 1434] accept sockets 1.
2026-02-27 18:02:13.86 Server      Dedicated admin connection support was established for listening locally on port 1434.
2026-02-27 18:02:13.97 Server      The SQL Server Network Interface library successfully registered the Service Principal Name (SPN) [ MSSQLSvc/FRDSQLT1.friodrawdairy.coop:1433 ] for the SQL Server service.
2026-02-27 18:02:14.01 spid9s      SQL Server is now ready for client connections. This is an informational message; no user action is required.
2026-02-27 18:02:14.97 spid9s      Recovery is complete. This is an informational message only. No user action is required.
2026-02-27 18:02:17.55 spid58      Configuration option 'show advanced options' changed from 0 to 1. Run the RECONFIGURE statement to install.
2026-02-27 18:02:23.55 spid58      Configuration option 'max server memory (MB)' changed from 2147483647 to 163840. Run the RECONFIGURE statement to install.
2026-02-27 18:02:27.11 spid58      Configuration option 'max degree of parallelism' changed from 8 to 8. Run the RECONFIGURE statement to install.
2026-02-27 18:02:31.12 spid58      Configuration option 'cost threshold for parallelism' changed from 5 to 30. Run the RECONFIGURE statement to install.
2026-02-27 18:02:35.69 spid58      Configuration option 'optimize for ad hoc workloads' changed from 0 to 1. Run the RECONFIGURE statement to install.
2026-02-27 18:02:41.67 spid58      Configuration option 'clr enabled' changed from 0 to 1. Run the RECONFIGURE statement to install.
2026-02-27 18:02:45.52 spid58      Configuration option 'cross db ownership chaining' changed from 0 to 1. Run the RECONFIGURE statement to install.
2026-02-27 20:55:00.27 Backup      Database was restored: Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), first LSN: 195617:66752:37, last LSN: 195640:18139:1, number of dump devices: 8, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_full_1.bak', ...}). Informational message. No user action required.
2026-02-27 22:22:00.85 Backup      Database was restored: Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), first LSN: 386824:58688:37, last LSN: 386847:25000:1, number of dump devices: 8, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_full_1.bak', ...}). Informational message. No user action required.
2026-02-28 00:00:00.38 spid27s     This instance of SQL Server has been using a process ID of 4312 since 2/27/2026 6:02:12 PM (local) 2/28/2026 12:02:12 AM (UTC). This is an informational message only; no user action is required.
2026-02-28 02:29:00.15 Backup      Database was restored: Database: LotTrace, creation date(time): 2016/04/09(21:14:08), first LSN: 578031:19554:37, last LSN: 578054:63061:1, number of dump devices: 8, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\LotTrace_full_1.bak', ...}). Informational message. No user action required.
2026-02-28 09:54:00.99 Backup      Database was restored: Database: FrioDW, creation date(time): 2016/04/09(21:14:08), first LSN: 769238:43727:37, last LSN: 769261:68941:1, number of dump devices: 8, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\FrioDW_full_1.bak', ...}). Informational message. No user action required.
2026-02-28 12:00:00.19 spid27s     This instance of SQL Server has been using a process ID of 4312 since 2/27/2026 6:02:12 PM (local) 2/28/2026 12:02:12 AM (UTC). This is an informational message only; no user action is required.
2026-02-28 13:16:00.91 Backup      Database changes were restored. Database: MilkTrack, number of dump devices: 1. Informational message only. No user action is required.
2026-02-28 13:23:00.82 Backup      Database changes were restored. Database: ProducerPay, number of dump devices: 1. Informational message only. No user action is required.
2026-02-28 13:50:00.84 Backup      Database changes were restored. Database: LotTrace, number of dump devices: 1. Informational message only. No user action is required.
2026-02-28 15:15:00.46 Backup      Database changes were restored. Database: FrioDW, number of dump devices: 1. Informational message only. No user action is required.
2026-02-28 16:01:00.18 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281245.trn'}). This is an informational message. No user action is required.
2026-02-28 16:02:00.32 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281300.trn'}). This is an informational message. No user action is required.
2026-02-28 16:03:00.17 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281315.trn'}). This is an informational message. No user action is required.
2026-02-28 16:04:00.59 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281330.trn'}). This is an informational message. No user action is required.
2026-02-28 16:05:00.28 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281345.trn'}). This is an informational message. No user action is required.
2026-02-28 16:06:00.95 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281400.trn'}). This is an informational message. No user action is required.
2026-02-28 16:07:00.12 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281415.trn'}). This is an informational message. No user action is required.
2026-02-28 16:08:00.50 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281430.trn'}). This is an informational message. No user action is required.
2026-02-28 16:09:00.62 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281445.trn'}). This is an informational message. No user action is required.
2026-02-28 16:10:00.20 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281500.trn'}). This is an informational message. No user action is required.
2026-02-28 16:11:00.85 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281515.trn'}). This is an informational message. No user action is required.
2026-02-28 16:12:00.28 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281530.trn'}). This is an informational message. No user action is required.
2026-02-28 16:13:00.20 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281545.trn'}). This is an informational message. No user action is required.
2026-02-28 16:14:00.90 Backup      Log was restored. Database: MilkTrack, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\MilkTrack_202602281600.trn'}). This is an informational message. No user action is required.
2026-02-28 16:14:25.55 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281245.trn'}). This is an informational message. No user action is required.
2026-02-28 16:14:51.65 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281300.trn'}). This is an informational message. No user action is required.
2026-02-28 16:15:17.51 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281315.trn'}). This is an informational message. No user action is required.
2026-02-28 16:15:42.43 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281330.trn'}). This is an informational message. No user action is required.
2026-02-28 16:16:08.53 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281345.trn'}). This is an informational message. No user action is required.
2026-02-28 16:16:34.25 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281400.trn'}). This is an informational message. No user action is required.
2026-02-28 16:17:00.45 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281415.trn'}). This is an informational message. No user action is required.
2026-02-28 16:17:25.40 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281430.trn'}). This is an informational message. No user action is required.
2026-02-28 16:17:51.11 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281445.trn'}). This is an informational message. No user action is required.
2026-02-28 16:18:17.92 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281500.trn'}). This is an informational message. No user action is required.
2026-02-28 16:18:42.46 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281515.trn'}). This is an informational message. No user action is required.
2026-02-28 16:19:08.02 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281530.trn'}). This is an informational message. No user action is required.
2026-02-28 16:19:34.43 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281545.trn'}). This is an informational message. No user action is required.
2026-02-28 16:20:00.70 Backup      Log was restored. Database: ProducerPay, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\ProducerPay_202602281600.trn'}). This is an informational message. No user action is required.
2026-02-28 16:21:21.58 Backup      Log was restored. Database: LotTrace, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\LotTrace_202602281245.trn'}). This is an informational message. No user action is required.
2026-02-28 16:22:42.56 Backup      Log was restored. Database: LotTrace, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\LotTrace_202602281300.trn'}). This is an informational message. No user action is required.
2026-02-28 16:24:04.90 Backup      Log was restored. Database: LotTrace, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\LotTrace_202602281315.trn'}). This is an informational message. No user action is required.
2026-02-28 16:25:25.02 Backup      Log was restored. Database: LotTrace, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\LotTrace_202602281330.trn'}). This is an informational message. No user action is required.
2026-02-28 16:26:47.49 Backup      Log was restored. Database: LotTrace, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\LotTrace_202602281345.trn'}). This is an informational message. No user action is required.
2026-02-28 16:28:08.42 Backup      Log was restored. Database: LotTrace, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\LotTrace_202602281400.trn'}). This is an informational message. No user action is required.
2026-02-28 16:29:30.66 Backup      Log was restored. Database: LotTrace, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\LotTrace_202602281415.trn'}). This is an informational message. No user action is required.
2026-02-28 16:30:51.79 Backup      Log was restored. Database: LotTrace, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\LotTrace_202602281430.trn'}). This is an informational message. No user action is required.
2026-02-28 16:32:12.37 Backup      Log was restored. Database: LotTrace, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\LotTrace_202602281445.trn'}). This is an informational message. No user action is required.
2026-02-28 16:33:34.65 Backup      Log was restored. Database: LotTrace, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\LotTrace_202602281500.trn'}). This is an informational message. No user action is required.
2026-02-28 16:34:55.08 Backup      Log was restored. Database: LotTrace, creation date(time): 2016/04/09(21:14:08), number of dump devices: 1, device information: (FILE=1, TYPE=DISK: {'\\frdbk01\rehearsal2\LotTrace_202602281515.trn'}). This is an informational message. No user action is required.

… (the rest is in the original file)
```

## FW\_CR-2026-0117\_downtime\_limits.eml

[Open the file](inputs/FW_CR-2026-0117_downtime_limits.eml) · email, 4 KB

```
From: Madison Begay <madison.begay@friodrawdairy.coop>
To: Ngozi Pruitt <ngozi.pruitt@friodrawdairy.coop>
Cc: Tamika Brooks <tamika.brooks@friodrawdairy.coop>
Date: Fri, 06 Mar 2026 15:21:08 -0600
Subject: FW: CR-2026-0117: how long can each area be without the system?

Ngozi, Tamika,

All three owners have answered. Their replies are below in full. Please treat the limits as firm. Anything beyond them has to go back to the owner concerned.

Madison Begay
Change Office

-----Original Message-----
From: Andre Freeman
Sent: Friday, March 6, 2026 2:48 PM
To: Madison Begay
Subject: RE: CR-2026-0117: how long can each area be without the system?

Madison,

We can receive milk on paper tickets. I have done it and so have both night leads. The trouble is not the writing, it is the bay. Every load needs the antibiotic strip read and signed before it pumps, and on paper the silo headroom is worked out by hand, so trucks stack up in the yard.

In spring flush, which for us is March through the end of May, three hours is the most I will agree to. After that I have milk over temperature sitting on the road. From June 1 I can live with four and a half hours. The clock runs from when the scale house goes to paper until it is back on the system, whichever system that turns out to be. Keying in the paper tickets afterward is our problem, not yours.

Midnight to five on a Sunday is the quietest stretch of the week, so that is when I would start if it were me.

One other thing. The dispatch plan has to be on the board by 5:30 in the morning, seven days a week. The drivers leave at 5:45. We went out on the previous day's plan once in 2023 and paid for eleven loads sent to the wrong bay. I am not doing that again.

Andre

-----Original Message-----
From: Ruth Munoz
Sent: Thursday, March 5, 2026 9:12 AM
To: Madison Begay
Subject: RE: CR-2026-0117: how long can each area be without the system?

Madison,

LotTrace can only be down while the packaging lines are down for sanitation, Saturday 10:00 pm to Sunday 6:00 am. Cold storage ships until 10:00 pm. The make room keeps running through the night and can write vat records on paper for that one shift. If the lines start on Sunday without case labels we cannot pack, and the cheese does not wait.

If I have a say in what gets faster, it is the handhelds. An operator scans a lot every few seconds and any pause is felt straight away. They are fine today. Please keep them that way.

Ruth

-----Original Message-----
From: Bonnie Contreras
Sent: Wednesday, March 4, 2026 4:30 PM
To: Madison Begay
Subject: RE: CR-2026-0117: how long can each area be without the system?

Madison,

Producer Payroll can be without the system for a whole weekend, provided it is outside the freeze dates on your calendar. Those dates do not move. The final settlement is a regulated payment and 312 producer families plan around it. Please do not ask me to run settlement on a system that has been live for a day and a half without showing me first that it pays the same as the old one.

Bonnie

-----Original Message-----
From: Madison Begay
Sent: Wednesday, March 4, 2026 10:40 AM
To: Andre Freeman; Ruth Munoz; Bonnie Contreras
Subject: CR-2026-0117: how long can each area be without the system?

All,

Information Systems will be moving the production databases to a new server. For the plan, please tell me the longest your area can be without the system, when in the week that would be, and anything that must be ready at a fixed time.

Thank you,
Madison
```

## Operations\_calendar\_2026\_rev6.xlsx

[Open the file](inputs/Operations_calendar_2026_rev6.xlsx) · Excel workbook, 13 KB

**Sheet: Daily**

| Operations calendar, March to September 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Kept by M. Begay, Change Office. Rev 6, 4 March 2026. |   |   |   |   |   |
| date | day | milk loads (forecast) | packaging lines down for sanitation | change freeze | events |
| 2026-03-09 | Mon | 106 |   |   |   |
| 2026-03-10 | Tue | 105 |   |   |   |
| 2026-03-11 | Wed | 110 |   |   |   |
| 2026-03-12 | Thu | 106 |   | F2 Final settlement |   |
| 2026-03-13 | Fri | 110 |   | F2 Final settlement |   |
| 2026-03-14 | Sat | 109 | 22:00 - 06:00 Sun | F2 Final settlement |   |
| 2026-03-15 | Sun | 100 | until 06:00 | F2 Final settlement |   |
| 2026-03-16 | Mon | 111 |   | F2 Final settlement |   |
| 2026-03-17 | Tue | 108 |   | F2 Final settlement |   |
| 2026-03-18 | Wed | 111 |   |   |   |
| 2026-03-19 | Thu | 109 |   |   |   |
| 2026-03-20 | Fri | 109 |   |   |   |
| 2026-03-21 | Sat | 112 | 22:00 - 06:00 Sun |   |   |
| 2026-03-22 | Sun | 109 | until 06:00 |   |   |
| 2026-03-23 | Mon | 111 |   | F3 Advance payment |   |
| 2026-03-24 | Tue | 112 |   | F3 Advance payment |   |
| 2026-03-25 | Wed | 116 |   | F3 Advance payment |   |
| 2026-03-26 | Thu | 119 |   | F3 Advance payment |   |
| 2026-03-27 | Fri | 116 |   |   |   |
| 2026-03-28 | Sat | 115 | 22:00 - 06:00 Sun |   |   |
| 2026-03-29 | Sun | 113 | until 06:00 |   |   |
| 2026-03-30 | Mon | 113 |   |   |   |
| 2026-03-31 | Tue | 120 |   |   |   |
| 2026-04-01 | Wed | 116 |   | F1 Month-end close |   |
| 2026-04-02 | Thu | 115 |   | F1 Month-end close |   |
| 2026-04-03 | Fri | 116 |   | F1 Month-end close | Good Friday, offices closed |
| 2026-04-04 | Sat | 118 | 22:00 - 06:00 Sun | F1 Month-end close |   |
| 2026-04-05 | Sun | 115 | until 06:00 | F1 Month-end close | Easter |
| 2026-04-06 | Mon | 117 |   | F1 Month-end close |   |
| 2026-04-07 | Tue | 121 |   | F1 Month-end close |   |
| 2026-04-08 | Wed | 122 |   | F1 Month-end close |   |
| 2026-04-09 | Thu | 120 |   |   |   |
| 2026-04-10 | Fri | 122 |   |   |   |
| 2026-04-11 | Sat | 119 | 22:00 - 06:00 Sun |   |   |
| 2026-04-12 | Sun | 112 | until 06:00 | F2 Final settlement |   |
| 2026-04-13 | Mon | 121 |   | F2 Final settlement |   |
| 2026-04-14 | Tue | 125 |   | F2 Final settlement | Boiler 2 inspection |
| 2026-04-15 | Wed | 123 |   | F2 Final settlement |   |
| 2026-04-16 | Thu | 123 |   | F2 Final settlement |   |
| 2026-04-17 | Fri | 125 |   | F2 Final settlement |   |
| 2026-04-18 | Sat | 125 | 22:00 - 06:00 Sun |   |   |
| 2026-04-19 | Sun | 117 | until 06:00 |   |   |
| 2026-04-20 | Mon | 128 |   |   | SQF recertification audit on site |
| 2026-04-21 | Tue | 128 |   |   | SQF recertification audit on site |
| 2026-04-22 | Wed | 125 |   |   | SQF recertification audit on site |
| 2026-04-23 | Thu | 128 |   | F3 Advance payment | SQF recertification audit on site |
| 2026-04-24 | Fri | 128 |   | F3 Advance payment | SQF recertification audit on site |
| 2026-04-25 | Sat | 131 | 22:00 - 06:00 Sun | F3 Advance payment |   |
| 2026-04-26 | Sun | 123 | until 06:00 | F3 Advance payment |   |
| 2026-04-27 | Mon | 127 |   |   |   |
| 2026-04-28 | Tue | 133 |   |   |   |
| 2026-04-29 | Wed | 126 |   |   |   |
| 2026-04-30 | Thu | 128 |   |   |   |
| 2026-05-01 | Fri | 130 |   | F1 Month-end close |   |
| 2026-05-02 | Sat | 125 | 22:00 - 06:00 Sun | F1 Month-end close |   |
| 2026-05-03 | Sun | 120 | until 06:00 | F1 Month-end close |   |
| 2026-05-04 | Mon | 123 |   | F1 Month-end close |   |

… (149 more rows in the original file)

**Sheet: Freeze codes**

| Change freezes |   |   |   |
|---|---|---|---|
| A freeze covers the whole of each day listed, midnight to midnight. |   |   |   |
| code | systems | days | set by |
| F1 Month-end close | ProducerPay and any system it reads | 1st to 8th of each month | Controller |
| F2 Final settlement | ProducerPay and any system it reads | 12th to 17th of each month (July: 11th to 17th) | Controller |
| F3 Advance payment | ProducerPay and any system it reads | 23rd to 26th of each month | Controller |
| F4 Fiscal year-end | All Tier 1 and Tier 2 systems | 26 June to 10 July | Controller |

**Sheet: Leave and cover**

| Information systems, leave and on-call |   |   |   |
|---|---|---|---|
| person | role | leave booked | on-call weekends |
| Tamika Brooks | Senior Database Architect | 6-10 April; 27-31 July | 18 Apr, 16 May, 20 Jun, 18 Jul |
| Frank Luna | Database Administrator | 1-4 May; 19-28 June (approved 12 Jan) | 4 Apr, 2 May, 6 Jun, 4 Jul |
| Carl Guzman | Infrastructure Engineer | 13-17 July | 25 Apr, 23 May, 27 Jun, 25 Jul |
| Help desk | Rota |   | Every weekend |

## Rehearsal\_2\_summary.docx

[Open the file](inputs/Rehearsal_2_summary.docx) · Word document, 37 KB

#### Rehearsal 2: summary of results

To: Ngozi Pruitt  
From: Carl Guzman, Infrastructure Engineer  
Copy: Frank Luna, Tamika Brooks  
Date: 4 March 2026  
Reference: CR-2026-0117

##### Headline

At compatibility level 160 the week of 9 to 15 February ran in 427 hours of total query time on SQL Server 2022, against 671 hours in production. That is a reduction of 36 percent. All four databases improved and no statement ended in error.

##### What was done

Production was captured with Query Store and an event session from 9 to 15 February. The February final settlement fell in that week. Full-size copies of the four databases were restored to FRDSQLT1 on 27 February and the same calls were replayed three times, so that execution counts match production. The databases were put back to the same starting point before each replay.

| **Run** | **Where**            | **Setting**                                                                  |
|---------|----------------------|------------------------------------------------------------------------------|
| R0      | FRDSQL01, production | SQL Server 2016, baseline                                                    |
| R1      | FRDSQLT1             | SQL Server 2022, compatibility level as restored                             |
| R2      | FRDSQLT1             | SQL Server 2022, compatibility level 160                                     |
| R3      | FRDSQLT1             | SQL Server 2022, compatibility level 160, LEGACY_CARDINALITY_ESTIMATION = ON |

##### Total query time, hours

| **Database** | **R0** | **R1** | **R2** | **R3** | **R2 against R0** |
|--------------|--------|--------|--------|--------|-------------------|
| MilkTrack    | 210.0  | 189.9  | 156.5  | 119.7  | -25%              |
| ProducerPay  | 20.4   | 18.6   | 13.8   | 14.3   | -32%              |
| LotTrace     | 260.0  | 234.2  | 137.0  | 180.1  | -47%              |
| FrioDW       | 180.2  | 140.2  | 120.1  | 138.8  | -33%              |
| All four     | 670.6  | 582.8  | 427.4  | 453.0  | -36%              |

Statement detail is in rehearsal2_query_compare.csv, one row for each statement and run. avg_rowcount is rows returned or written per execution.

##### Observations

- A few MilkTrack statements were slower in R2. The gain elsewhere is many times larger.

- The settlement build took about 14 minutes in R2 against 38 minutes in production.

- The scale indicator interface and the linked servers are not reachable from the test network. Ticket entry was replayed from the captured INSERT, after the scale string had been parsed.

- Step timings are in rehearsal_step_timings.csv. The rollback was rehearsed against FRDSQLT2 and took 50 minutes.

##### Suggestion

Move all four databases in one night and set compatibility level 160 on all of them before users are released, so that the business sees the improvement on the first day. The long weekend of 23 to 25 May would suit my team. If the limits are tight, log shipping can be reversed after the move so that FRDSQL01 stays ready as a standby for the 72 hours.

## VM\_build\_record\_CR-2026-0117.pdf

[Open the file](inputs/VM_build_record_CR-2026-0117.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
VM build record, CR-2026-0117, rev 2, 2 March 2026
Page 1
FRIO DRAW DAIRY PRODUCERS, INC. | INFRASTRUCTURE
Virtual machine build record
CR-2026-0117. Built by C. Guzman, 18 to 26 February 2026, from template tmpl-win2022-std rev 9. Hosts:
FRDESX05 and FRDESX06, vSphere 8.0, 2 x 32-core processors, 1,024 GB each.
FRDSQL11 - production, Friona
Item
Value
vCPU
16
Virtual sockets
16
Cores per socket
1
CPU hot add
Enabled
Memory
192 GB, fully reserved
Operating system
Windows Server 2022 Standard, 21H2, patched 24 February 2026
Address
10.20.4.41
Volumes (64 KB allocation unit)
C: 120 GB system
D: 100 GB instance root
E: 3,200 GB SQLData
J: 2,600 GB SQLDataDW
L: 800 GB SQLLog
T: 400 GB TempDB (8 data files planned)
X: 2,400 GB Staging
Controllers
4 x PVSCSI. E, J, L and T on separate controllers
Host placement
DRS rule: keep on FRDESX05. Power plan High performance
Service accounts
FRD\svc_sql11 (engine), FRD\svc_sqlagt11 (agent). "Perform volume
maintenance tasks" granted to engine account
SQL Server
Not installed. Media and product key with database team
Handed over
26 February 2026. Vault reference SQL-0117

--- page 2 of 2 ---
VM build record, CR-2026-0117, rev 2, 2 March 2026
Page 2
FRDSQL12 - disaster recovery, Amarillo co-location
Item
Value
vCPU
8
Virtual sockets
8
Cores per socket
1
CPU hot add
Enabled
Memory
128 GB
Operating system
Windows Server 2022 Standard, 21H2
Address
10.60.4.41
Volumes
D: 100 GB, E: 3,200 GB, J: 2,600 GB, L: 800 GB, T: 200 GB, X: 1,200 GB
Service accounts
FRD\svc_sql11, FRD\svc_sqlagt11
SQL Server
Not installed
Handed over
2 March 2026
FRDSQLT1 - test, Friona
Item
Value
vCPU
16
Virtual sockets
16
Cores per socket
1
Memory
192 GB
Volumes
As FRDSQL11
Purpose
Rehearsal target. Same storage pool and same host type as FRDSQL11
Note
FRDSQLT2 (SQL Server 2016) holds the copy used for the rollback rehearsal
Link between sites
Item
Value
Circuit
Friona plant to Amarillo co-location, 200 Mbit/s, carrier reference PTC-88213
Share for database traffic
Limited by policy on the router to 120 Mbit/s at all hours. Rest is voice, plant
cameras and file replication
Round trip
7 ms
Current database use
Log shipping FRDSQL01 to FRDSQLDR, 4 to 9 Mbit/s average
Courier
Encrypted disk shuttle to Amarillo can be booked with two working days of notice.
Same-day delivery, weekdays only
Remaining on existing hosts
FRDSQL01 (Friona) and FRDSQLDR (Amarillo) stay powered on and licensed until Enterprise Data Systems
releases them. Hardware support on FRDSQL01 is paid to 31 January 2027.
```

## rehearsal2\_query\_compare.csv

[Open the file](inputs/rehearsal2_query_compare.csv) · CSV table, 487 KB

| run\_id | database\_name | query\_id | query\_hash | object\_name | statement\_no | execution\_count | avg\_duration\_ms | avg\_cpu\_time\_ms | avg\_logical\_reads | avg\_rowcount | last\_dop | ce\_version | execution\_mode | plan\_attributes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R0 | FrioDW | 367 | 0x278F777CE3E67D02 | rpt.usp\_MilkSupplyForecast | 22 | 46 | 833075.705 | 4132055.496 | 31989574 | 22 | 8 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 401 | 0x8C5116DD49C150D8 | rpt.usp\_MilkSupplyForecast | 25 | 27 | 47461.371 | 235408.401 | 1912197 | 13 | 8 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 801 | 0xD1FA9414A3426784 | dbo.usp\_GetDate | 20 | 673 | 1856.644 | 1571.57 | 38169 | 29 | 1 | 130 | Row |   |
| R0 | FrioDW | 724 | 0xE97E5335050F6279 |   | 0 | 299 | 269.998 | 257.317 | 12201 | 10 | 1 | 130 | Row |   |
| R0 | FrioDW | 775 | 0x464FE7B6DB03BE32 | dbo.usp\_GetDate | 18 | 274 | 1888.235 | 1180.089 | 32308 | 14 | 1 | 130 | Row |   |
| R0 | FrioDW | 510 | 0x3D50CDDEED86C93A |   | 0 | 840 | 759.153 | 464.167 | 31626 | 3 | 1 | 130 | Row |   |
| R0 | FrioDW | 483 | 0x45A4617450B61148 |   | 0 | 275 | 35812.956 | 177632.261 | 1995464 | 40 | 8 | 130 | Row |   |
| R0 | FrioDW | 698 | 0x670AC8DA516FACD5 |   | 0 | 259 | 1716.504 | 1505.729 | 65576 | 42 | 1 | 130 | Row |   |
| R0 | FrioDW | 229 | 0xB92A9F99489E0A97 | rpt.usp\_CheeseYieldTrend | 13 | 61 | 67012.714 | 332383.061 | 3370625 | 13 | 8 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 395 | 0x321F39AA5AC1AC70 | rpt.usp\_ProducerQuality13Mo | 19 | 10 | 1172207.944 | 5814151.4 | 20888883 | 4 | 8 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 798 | 0x5C24A5F6AC926A64 | rpt.usp\_RefreshExtracts | 24 | 3745 | 107.183 | 101.155 | 4373 | 5 | 1 | 130 | Row |   |
| R0 | FrioDW | 626 | 0xA03B8E55364A2EE7 |   | 0 | 1989 | 599.915 | 380.363 | 11950 | 613 | 1 | 130 | Row |   |
| R0 | FrioDW | 516 | 0xE2E5141122BA3C14 | dbo.usp\_Audit | 12 | 1269 | 688.735 | 451.535 | 19575 | 88 | 1 | 130 | Row |   |
| R0 | FrioDW | 497 | 0xF5BF4BEE2EE9E9C5 | dbo.usp\_Audit | 11 | 44 | 776.029 | 690.748 | 26477 | 0 | 1 | 130 | Row |   |
| R0 | FrioDW | 616 | 0xC4ACFF138D59B9EC |   | 0 | 414 | 258.308 | 215.95 | 6392 | 11 | 1 | 130 | Row |   |
| R0 | FrioDW | 242 | 0x3825DBCED3410CC2 | rpt.usp\_ProducerQuality13Mo | 13 | 114 | 59924.72 | 148613.305 | 1152002 | 10 | 4 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 359 | 0x3357E36B5325A8E5 | rpt.usp\_MilkSupplyForecast | 21 | 55 | 4217.873 | 10460.325 | 252604 | 180 | 4 | 130 | Mixed | StorageType="ColumnStore" |
| R0 | FrioDW | 725 | 0x05BEB0049D8D868B | rpt.usp\_RefreshExtracts | 20 | 8 | 77870.342 | 386236.895 | 2965413 | 18 | 8 | 130 | Row |   |
| R0 | FrioDW | 789 | 0x06238A16C76E23EF |   | 0 | 121 | 8575.054 | 42532.266 | 358363 | 15 | 8 | 130 | Row |   |
| R0 | FrioDW | 344 | 0xF1C3A843FCC24B7B | rpt.usp\_CheeseYieldTrend | 17 | 132 | 18916.331 | 46912.5 | 453071 | 56 | 4 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 258 | 0x3ACC27753064E672 | rpt.usp\_ProducerQuality13Mo | 14 | 9 | 466661.528 | 1157320.589 | 15018581 | 17 | 4 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 523 | 0x3B39D679E5B82C81 |   | 0 | 122 | 15471.404 | 38369.081 | 437921 | 14 | 4 | 130 | Row |   |
| R0 | FrioDW | 585 | 0xCACF79E961528EBD | rpt.usp\_RefreshExtracts | 14 | 529 | 365.678 | 271.689 | 5820 | 7 | 1 | 130 | Row |   |
| R0 | FrioDW | 684 | 0x32BB7A95335B303D | dbo.usp\_Audit | 21 | 15422 | 106.445 | 97.449 | 1684 | 197 | 1 | 130 | Row |   |
| R0 | FrioDW | 545 | 0x58A30E6CD513EA7A |   | 0 | 14 | 28131.259 | 69765.522 | 1488849 | 184 | 4 | 130 | Row |   |
| R0 | FrioDW | 623 | 0xA3D477C9CA85E1CC | dbo.usp\_Audit | 17 | 2762 | 963.412 | 749.336 | 37768 | 0 | 1 | 130 | Row |   |
| R0 | FrioDW | 562 | 0x81688671795A9407 |   | 0 | 4141 | 174.513 | 153.509 | 7360 | 9 | 1 | 130 | Row |   |
| R0 | FrioDW | 538 | 0xB54CB12474A9269D | dbo.usp\_GetDate | 12 | 268 | 11820.549 | 29314.962 | 550681 | 155 | 4 | 130 | Row |   |
| R0 | FrioDW | 707 | 0x0966F985E33CB944 | rpt.usp\_RefreshExtracts | 18 | 117 | 2062.426 | 1589.64 | 90666 | 5 | 1 | 130 | Row |   |
| R0 | FrioDW | 705 | 0xBC86CF7A89D5F416 |   | 0 | 158 | 581.255 | 391.107 | 19884 | 173 | 1 | 130 | Row |   |
| R0 | FrioDW | 351 | 0x91D2CEF924018155 | rpt.usp\_CustomerServiceLevel | 18 | 78 | 16786.55 | 41630.643 | 975421 | 1106 | 4 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 264 | 0x02B2F0C140045D75 | rpt.usp\_CustomerServiceLevel | 15 | 13 | 923469.909 | 4580410.748 | 22283965 | 37 | 8 | 130 | Mixed | StorageType="ColumnStore" |
| R0 | FrioDW | 678 | 0xB41FE107ED64A287 | dbo.usp\_GetDate | 16 | 1501 | 598.765 | 556.257 | 11538 | 277 | 1 | 130 | Row |   |
| R0 | FrioDW | 309 | 0x2D92A2058DFADBB3 | rpt.usp\_MilkSupplyForecast | 19 | 9 | 401651.374 | 1992190.817 | 14416049 | 8 | 8 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 636 | 0xCA91B4717CEB82FF |   | 0 | 2700 | 736.523 | 678.703 | 20623 | 8 | 1 | 130 | Row |   |
| R0 | FrioDW | 730 | 0x4E84DC1976E85BEC |   | 0 | 109 | 83390.003 | 206807.207 | 3585835 | 1 | 4 | 130 | Row |   |
| R0 | FrioDW | 528 | 0xDF4C60A08D6B66EE |   | 0 | 1637 | 447.288 | 334.197 | 22188 | 591 | 1 | 130 | Row |   |
| R0 | FrioDW | 168 | 0x09451BCB5C748988 | etl.usp\_RebuildAggregates | 5 | 7 | 900000.0 | 5600000.0 | 4680000 | 88200 | 8 | 130 | Mixed | StorageType="ColumnStore" |
| R0 | FrioDW | 338 | 0x7083A6EB7FB1E38E | rpt.usp\_MilkSupplyForecast | 20 | 70 | 7682.672 | 38106.051 | 203505 | 16 | 8 | 130 | Mixed | StorageType="ColumnStore" |
| R0 | FrioDW | 537 | 0x0791AFB39908D7ED | dbo.usp\_Audit | 13 | 1791 | 4118.11 | 10212.913 | 126994 | 10 | 4 | 130 | Row |   |
| R0 | FrioDW | 660 | 0x72007373C9E0537D |   | 0 | 75 | 1229.735 | 955.047 | 38178 | 26 | 1 | 130 | Row |   |
| R0 | FrioDW | 614 | 0xF12F9CA48389B945 |   | 0 | 2618 | 602.637 | 401.815 | 29356 | 12 | 1 | 130 | Row |   |
| R0 | FrioDW | 405 | 0xA23B682A22BC3902 | rpt.usp\_MilkSupplyForecast | 27 | 10 | 31833.32 | 157893.268 | 1830705 | 7 | 8 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 751 | 0x3EE94439F8967C6F |   | 0 | 149 | 11968.539 | 59363.954 | 646777 | 2 | 8 | 130 | Row |   |
| R0 | FrioDW | 602 | 0xD970BAE771E42A6E |   | 0 | 2302 | 290.708 | 245.692 | 5063 | 59 | 1 | 130 | Row |   |
| R0 | FrioDW | 447 | 0xAB0BE3EA72896711 | rpt.usp\_ProducerQuality13Mo | 22 | 572 | 18013.767 | 44674.141 | 878041 | 61 | 4 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 324 | 0xA2DB4624FF47026F | rpt.usp\_ProducerQuality13Mo | 16 | 34 | 31790.454 | 78840.327 | 1763295 | 6 | 4 | 130 | Mixed | StorageType="ColumnStore" |
| R0 | FrioDW | 671 | 0x7BC006A1B488FD22 | dbo.usp\_Audit | 20 | 161 | 1075.652 | 877.128 | 41650 | 20 | 1 | 130 | Row |   |
| R0 | FrioDW | 781 | 0x283DD1DAD4F3EC33 | rpt.usp\_RefreshExtracts | 22 | 260 | 10611.347 | 52632.283 | 261920 | 10 | 8 | 130 | Row |   |
| R0 | FrioDW | 197 | 0x4B853895DB223851 | rpt.usp\_MilkSupplyForecast | 11 | 6 | 302382.312 | 749908.134 | 15172068 | 11 | 4 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 182 | 0xA92E121575A88745 | etl.usp\_LoadDimLot | 1 | 7 | 370000.0 | 352000.0 | 1924000 | 21800 | 1 | 130 | Row |   |
| R0 | FrioDW | 407 | 0x2BD4C0243151FEC8 | rpt.usp\_ProducerQuality13Mo | 21 | 11 | 296441.71 | 1470350.879 | 4579696 | 1408 | 8 | 130 | Mixed | StorageType="ColumnStore" |
| R0 | FrioDW | 370 | 0xC8F39ADC4EC91B66 | rpt.usp\_ProducerQuality13Mo | 17 | 10 | 135765.677 | 336698.88 | 7047423 | 55 | 4 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 664 | 0x0DE49F40E9352304 | dbo.usp\_Audit | 19 | 1008 | 1592.468 | 1291.544 | 34610 | 15 | 1 | 130 | Row |   |
| R0 | FrioDW | 504 | 0xE0ACBA24315B038A | dbo.usp\_GetDate | 11 | 9943 | 990.502 | 657.037 | 29387 | 0 | 1 | 130 | Row |   |
| R0 | FrioDW | 654 | 0xD441EF5355654715 |   | 0 | 2677 | 318.53 | 217.181 | 18976 | 67 | 1 | 130 | Row |   |
| R0 | FrioDW | 165 | 0xB0A5B16BD006D435 | etl.usp\_LoadFactSettlement | 2 | 7 | 310000.0 | 290000.0 | 1612000 | 3697 | 1 | 130 | Row |   |
| R0 | FrioDW | 457 | 0x8BF0050070C628B1 | rpt.usp\_CheeseYieldTrend | 22 | 5 | 3099671.765 | 15374371.953 | 171354871 | 6 | 8 | 130 | Batch | StorageType="ColumnStore" |
| R0 | FrioDW | 713 | 0xD2E29A4DE2D5EFBE |   | 0 | 196 | 11779.408 | 29212.933 | 375774 | 4 | 4 | 130 | Row |   |

… (4,567 more rows in the original file)

## rehearsal\_step\_timings.csv

[Open the file](inputs/rehearsal_step_timings.csv) · CSV table, 6 KB

| rehearsal | step\_no | step | database | target\_host | start | end | minutes | backup\_gb | note |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 1 | Full backup | MilkTrack | FRDSQLT1 | 2026-02-21 08:00 | 2026-02-21 09:01 | 61 | 171 | Single file. Not repeated |
| R1 | 2 | Copy to new host | MilkTrack | FRDSQLT1 | 2026-02-21 09:01 | 2026-02-21 09:32 | 31 | 171 |   |
| R1 | 3 | Restore full | MilkTrack | FRDSQLT1 | 2026-02-21 09:32 | 2026-02-21 11:09 | 97 |   | Instant file initialization was off. Corrected for rehearsal 2 |
| R1 | 4 | Restore full | ProducerPay | FRDSQLT1 | 2026-02-21 11:09 | 2026-02-21 11:09 | 0 |   | Failed, msg 33111. Certificate not on the test host. Rehearsal stopped |
| R2 | 1 | Full backup, 8 files | MilkTrack | FRDSQLT1 | 2026-02-27 18:40 | 2026-02-27 19:28 | 48 | 171 |   |
| R2 | 2 | Copy to new host | MilkTrack | FRDSQLT1 | 2026-02-27 19:28 | 2026-02-27 19:59 | 31 | 171 |   |
| R2 | 3 | Restore full WITH NORECOVERY | MilkTrack | FRDSQLT1 | 2026-02-27 19:59 | 2026-02-27 20:55 | 56 | 171 |   |
| R2 | 4 | Full backup, 8 files | ProducerPay | FRDSQLT1 | 2026-02-27 20:55 | 2026-02-27 21:21 | 26 | 204 | TDE, backup does not shrink |
| R2 | 5 | Copy to new host | ProducerPay | FRDSQLT1 | 2026-02-27 21:21 | 2026-02-27 21:58 | 37 | 204 |   |
| R2 | 6 | Restore full WITH NORECOVERY | ProducerPay | FRDSQLT1 | 2026-02-27 21:58 | 2026-02-27 22:22 | 24 | 204 |   |
| R2 | 7 | Full backup, 8 files | LotTrace | FRDSQLT1 | 2026-02-27 22:22 | 2026-02-27 23:50 | 88 | 322 |   |
| R2 | 8 | Copy to new host | LotTrace | FRDSQLT1 | 2026-02-27 23:50 | 2026-02-28 00:48 | 58 | 322 |   |
| R2 | 9 | Restore full WITH NORECOVERY | LotTrace | FRDSQLT1 | 2026-02-28 00:48 | 2026-02-28 02:29 | 101 | 322 |   |
| R2 | 10 | Full backup, 8 files | FrioDW | FRDSQLT1 | 2026-02-28 02:29 | 2026-02-28 04:49 | 140 | 760 | Switched to FULL recovery on the test copy for the log step |
| R2 | 11 | Copy to new host | FrioDW | FRDSQLT1 | 2026-02-28 04:49 | 2026-02-28 07:06 | 137 | 760 |   |
| R2 | 12 | Restore full WITH NORECOVERY | FrioDW | FRDSQLT1 | 2026-02-28 07:06 | 2026-02-28 09:54 | 168 | 760 |   |
| R2 | 13 | Differential backup | MilkTrack | FRDSQLT1 | 2026-02-28 13:00 | 2026-02-28 13:07 | 7 | 14 | About 20 h after the full |
| R2 | 14 | Copy and restore differential | MilkTrack | FRDSQLT1 | 2026-02-28 13:07 | 2026-02-28 13:16 | 9 | 14 |   |
| R2 | 15 | Differential backup | ProducerPay | FRDSQLT1 | 2026-02-28 13:16 | 2026-02-28 13:19 | 3 | 5 | About 20 h after the full |
| R2 | 16 | Copy and restore differential | ProducerPay | FRDSQLT1 | 2026-02-28 13:19 | 2026-02-28 13:23 | 4 | 5 |   |
| R2 | 17 | Differential backup | LotTrace | FRDSQLT1 | 2026-02-28 13:23 | 2026-02-28 13:35 | 12 | 31 | About 20 h after the full |
| R2 | 18 | Copy and restore differential | LotTrace | FRDSQLT1 | 2026-02-28 13:35 | 2026-02-28 13:50 | 15 | 31 |   |
| R2 | 19 | Differential backup | FrioDW | FRDSQLT1 | 2026-02-28 13:50 | 2026-02-28 14:28 | 38 | 96 | About 20 h after the full |
| R2 | 20 | Copy and restore differential | FrioDW | FRDSQLT1 | 2026-02-28 14:28 | 2026-02-28 15:15 | 47 | 96 |   |
| R2 | 21 | Catch-up log restores, 15-min files | MilkTrack | FRDSQLT1 | 2026-02-28 16:00 | 2026-02-28 16:14 | 14 |   | Done with users still working |
| R2 | 22 | Catch-up log restores, 15-min files | ProducerPay | FRDSQLT1 | 2026-02-28 16:14 | 2026-02-28 16:20 | 6 |   | Done with users still working |
| R2 | 23 | Catch-up log restores, 15-min files | LotTrace | FRDSQLT1 | 2026-02-28 16:20 | 2026-02-28 16:39 | 19 |   | Done with users still working |
| R2 | 24 | Catch-up log restores, 15-min files | FrioDW | FRDSQLT1 | 2026-02-28 16:39 | 2026-02-28 17:12 | 33 |   | Done with users still working |
| R2 | 25 | Stop applications and jobs, drain sessions | (all) | FRDSQLT1 | 2026-03-01 08:00 | 2026-03-01 08:20 | 20 |   | Walk-through with help desk. Same whether one database or four |
| R2 | 26 | Tail-log backup, copy, restore | MilkTrack | FRDSQLT1 | 2026-03-01 08:20 | 2026-03-01 08:24 | 4 |   |   |
| R2 | 27 | Tail-log backup, copy, restore | ProducerPay | FRDSQLT1 | 2026-03-01 08:24 | 2026-03-01 08:26 | 2 |   |   |
| R2 | 28 | Tail-log backup, copy, restore | LotTrace | FRDSQLT1 | 2026-03-01 08:26 | 2026-03-01 08:31 | 5 |   |   |
| R2 | 29 | Tail-log backup, copy, restore | FrioDW | FRDSQLT1 | 2026-03-01 08:31 | 2026-03-01 08:42 | 11 |   |   |
| R2 | 30 | Recover and version upgrade 852 to 957 | MilkTrack | FRDSQLT1 | 2026-03-01 08:42 | 2026-03-01 08:45 | 3 |   |   |
| R2 | 31 | Recover and version upgrade 852 to 957 | ProducerPay | FRDSQLT1 | 2026-03-01 08:45 | 2026-03-01 08:47 | 2 |   |   |
| R2 | 32 | Recover and version upgrade 852 to 957 | LotTrace | FRDSQLT1 | 2026-03-01 08:47 | 2026-03-01 08:51 | 4 |   |   |
| R2 | 33 | Recover and version upgrade 852 to 957 | FrioDW | FRDSQLT1 | 2026-03-01 08:51 | 2026-03-01 08:57 | 6 |   |   |
| R2 | 34 | CHECKDB PHYSICAL\_ONLY | MilkTrack | FRDSQLT1 | 2026-03-01 08:57 | 2026-03-01 09:19 | 22 |   |   |
| R2 | 35 | CHECKDB PHYSICAL\_ONLY | ProducerPay | FRDSQLT1 | 2026-03-01 09:19 | 2026-03-01 09:27 | 8 |   |   |
| R2 | 36 | CHECKDB PHYSICAL\_ONLY | LotTrace | FRDSQLT1 | 2026-03-01 09:27 | 2026-03-01 10:06 | 39 |   | MilkTrack and LotTrace also tried side by side: 62 min for the pair, no gain, storage is the limit |
| R2 | 37 | CHECKDB PHYSICAL\_ONLY | FrioDW | FRDSQLT1 | 2026-03-01 10:06 | 2026-03-01 11:17 | 71 |   |   |
| R2 | 38 | Logins, owners, jobs, linked servers, keys | (all) | FRDSQLT1 | 2026-03-01 11:17 | 2026-03-01 11:32 | 15 |   | Same whether one database or four |
| R2 | 39 | Business validation script | MilkTrack | FRDSQLT1 | 2026-03-01 11:32 | 2026-03-01 11:57 | 25 |   | Business owners work at the same time |
| R2 | 40 | Business validation script | ProducerPay | FRDSQLT1 | 2026-03-01 11:32 | 2026-03-01 11:52 | 20 |   | Business owners work at the same time |
| R2 | 41 | Business validation script | LotTrace | FRDSQLT1 | 2026-03-01 11:32 | 2026-03-01 12:02 | 30 |   | Business owners work at the same time |
| R2 | 42 | Business validation script | FrioDW | FRDSQLT1 | 2026-03-01 11:32 | 2026-03-01 12:17 | 45 |   | Business owners work at the same time |
| R2 | 43 | Repoint client alias, flush DNS, two hard-coded hosts | (all) | FRDSQLT1 | 2026-03-01 12:17 | 2026-03-01 12:32 | 15 |   | Same whether one database or four |
| R2 | 44 | Start applications, first sign-ins | (all) | FRDSQLT1 | 2026-03-01 12:32 | 2026-03-01 12:52 | 20 |   | Same whether one database or four |
| R2 | 45 | ROLLBACK: recover databases on FRDSQL01 copy | (all) | FRDSQLT2 | 2026-03-01 14:30 | 2026-03-01 14:42 | 12 |   | From the tail-log state. Same whether one database or four |
| R2 | 46 | ROLLBACK: repoint alias | (all) | FRDSQLT2 | 2026-03-01 14:42 | 2026-03-01 14:55 | 13 |   |   |
| R2 | 47 | ROLLBACK: start applications, first sign-ins | (all) | FRDSQLT2 | 2026-03-01 14:55 | 2026-03-01 15:20 | 25 |   |   |
