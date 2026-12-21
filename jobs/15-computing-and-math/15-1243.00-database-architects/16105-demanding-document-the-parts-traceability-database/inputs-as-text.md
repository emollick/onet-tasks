# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DM-STD-014\_Documenting\_Database\_Schemas\_rev3.docx

[Open the file](inputs/DM-STD-014_Documenting_Database_Schemas_rev3.docx) · Word document, 39 KB

#### DM-STD-014 Documenting Database Schemas

| Revision   | 3, effective 9 February 2026                                       |
|------------|--------------------------------------------------------------------|
| Owner      | Olga Watkins, Data Governance                                      |
| Replaces   | Rev 2 (2021), which allowed Visio arrow diagrams                   |
| Applies to | Any schema description that leaves the team that owns the database |

##### 1 What gets documented

The database as it stands in production on the as-of date printed on the sheet. Not the design as it was meant to be, and not the next release.

Show what the production database will accept. Where people intend something narrower, or the data says something different, that goes in the relationship list and the notes.

Relationships that only the code relies on are part of the schema and are documented with the rest.

Staging, backup, log and history tables are listed in the dictionary with a reason and are not drawn.

##### 2 Notation

Diagrams are drawn in Information Engineering notation (IE, crow's foot). IDEF1X, Chen, Barker, UML class diagrams and Visio arrows are not accepted for new work.

This standard does not reprint the symbol set. Use the published one, including identifying and non-identifying relationships and subtypes. Anything on the sheet that is not in the published set is defined in the legend.

- Minimum and maximum are shown at both ends of every line.

- Every line carries a verb phrase, read from parent to child.

- When two lines join the same pair of tables, each shows the role it plays.

- People print these on the plotter by the plan room, which is black and white. Somebody holding that print has to be able to tell which relationships the database itself guarantees and which it does not.

##### 3 Sheets

| Item                     | Rule                                                                                                                                                                   |
|--------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| File                     | One PDF, vector, all sheets the same size                                                                                                                              |
| Size                     | 11 x 17 in, landscape                                                                                                                                                  |
| Smallest text            | 7 point at printed size                                                                                                                                                |
| Sheet 1                  | Overview for people who do not work with databases. The main things the business keeps track of and how they connect, in business words. It need not show every table. |
| Other sheets             | One per subject area, with every column, its type, whether it may be empty, and its key role                                                                           |
| Tables per sheet         | No more than 12 at home on a sheet. Each table has exactly one home sheet.                                                                                             |
| Tables from other sheets | Shown as a small box with the name, key and home sheet number, so that no relationship is left off the drawing                                                         |
| Lines                    | Do not run through boxes or text                                                                                                                                       |
| Title block              | Database, subject area, as-of date, release, sheet number and count, author                                                                                            |
| Legend                   | On every sheet                                                                                                                                                         |

##### 4 Dictionary workbook

One .xlsx with at least these three tabs. One row per item, filter on, header frozen.

- Tables: schema and table, business name, definition, what one row stands for, home sheet, rows counted and where counted, drawn or not and why.

- Columns: table, order, column, type and length, may be empty, key role, default, definition, unit or code set, notes. A definition says what the value means to the business. Repeating the column name in longer words is not a definition.

- Relationships: constraint name if there is one, parent, child, the columns or expression they join on, verb phrase, minimum and maximum at each end, identifying or not, delete rule, whether production enforces it and how, and the number of rows found that break it.

Descriptions stored in the database are a starting point. Whoever signs the dictionary is answerable for what it says.

##### 5 Review

Data Governance reads the overview first, then traces ten relationships of its own choosing from the sheet to the dictionary and back to the scripts. All three have to agree.

##### Revision history

| Rev | Date        | Change                                                                             |
|-----|-------------|------------------------------------------------------------------------------------|
| 1   | 14 Mar 2016 | First issue. B. Begay                                                              |
| 2   | 8 Nov 2021  | Dictionary moved from Word to Excel                                                |
| 3   | 9 Feb 2026  | IE only. Black and white rule added after the Juniata audit. Table limit per sheet |

## QA\_copy\_readme.txt

[Open the file](inputs/QA_copy_readme.txt) · text, 1 KB

```
TRACE QA copy, SQLite
---------------------
Source      PGHSQL-TRC01\PROD, database TRACE
Taken       Mon 6 July 2026, 05:10 ET
File        TRACE_QA_copy_20260706.sqlite
Asked for   REQ0048813 (R. Williams)
Made by     subset job TRC-SUB-02, B. Sanders

What it is
  A cut-down copy for people without a login to the server. About 6,700 units
  out of 2.3 million, with everything attached to them. The job follows every link
  in both directions, so if a row points at something that is not here, it is not in
  production either. All rows for recalls RC-2025-003, RC-2026-004 and RC-2026-005
  are in, start to finish.

What is different from the server
  - SQLite has no schemas, so core.Unit is core_Unit, qa.Recall is qa_Recall, etc.
  - Only tables and data come across. No keys, checks, indexes, views, procs, triggers.
  - hr_Employee is a copy of the rows behind the hr.Employee synonym. The real table
    is in HRMASTER and belongs to HR.
  - Person names are masked. Ids, badge numbers and serials are not.
  - Dates and times are text, copied as stored. bit comes over as 0/1.
  - char columns keep their padding.
  - Types shown are the types on the server the morning the copy was taken.
```

## TRACE\_ERD\_2019\_v3.1.pdf

[Open the file](inputs/TRACE_ERD_2019_v3.1.pdf) · PDF, 4 KB

```
TRACE  data model
v3.1   March 2019   M. Peters   (release 5.2)      main tables only, key fields only
Supplier
SupplierId PK
SupplierName
HeatLot
HeatLotId PK
SupplierId
HeatNo
PourDt
ReceivedDt
Recall
RecallId PK
RecallNo
HeatLotId
Nonconformance
NcrId PK
UnitId
HeatLotId
DispositionCd
Part
PartNo PK
PartDesc
PartClassCd
LotConsumption
UnitId PK
HeatLotId PK
ConsumedDt
Unit
UnitId PK
SerialNo
PartNo
BuiltDt
WorkOrderId
CurrentCustomerId
UnitGenealogy
ParentUnitId PK
ChildUnitId PK
AssembledDt PK
WorkOrder
WorkOrderId PK
PartNo
OrderQty
ValveUnit
UnitId PK
BrakeTypeCd
WheelsetUnit
UnitId PK
WheelDiaIn
BearingUnit
UnitId PK
BearingClassCd
TestRun
TestRunId PK
UnitId
ProcedureNo
RevNo
TesterId
TestProcedure
ProcedureNo PK
RevNo PK
Installation
InstallationId PK
UnitId
CarId
PositionCd
InstalledDt
Car
CarId PK
ReportingMark
CarNumber
OwnerCustomerId
Shipment
ShipmentId PK
CustomerId
CarrierId
ShippedDt
Carrier
CarrierId PK
CarrierNm
Customer
CustomerId PK
CustomerName
WarrantyClaim
ClaimId PK
UnitId
CustomerId
FailureDt
1
N
1
N
1
N
1
N
1
N
1
N
1
N
1
N
1
N
1
N
1
N
1
N
1
1
1
N
1
N
1
N
1
N
1
N
1
N
1
N
X
one of
1
N
1 = one    N = many    arrow points to the many side
Not shown: code tables, users, sites, shop visits, return authorizations, holds
File: \\pghfs02\entapps\TRACE\docs\TRACE_v3_1.vsd
```

## TRACE\_QA\_copy\_20260706.sqlite

[Open the file](inputs/TRACE_QA_copy_20260706.sqlite) · SQLite database, 3.2 MB

**Table: core\_BearingUnit** (1,120 rows)

| UnitId | BearingClassCd | GreaseTypeCd | LateralPlayIn |
|---|---|---|---|
| 117264 | F | AR2 | 0.0145 |
| 116498 | F |   | 0.0137 |
| 118948 | F |   | 0.0161 |
| 117691 | F |   | 0.0139 |
| 122480 | F | AR2 | 0.0153 |
| 120642 | F |   | 0.0166 |
| 129458 | F | AR1 | 0.0016 |
| 129632 | F | AR2 | 0.0136 |
| 136259 | F | AR2 | 0.0162 |
| 137318 | F | AR2 | 0.003 |
| 141708 | F | AR2 | 0.0084 |
| 140485 | F | AR2 | 0.0038 |
| 143495 | F |   | 0.0032 |
| 145782 | F | AR2 | 0.0027 |
| 146990 | F |   | 0.0169 |

… (1,105 more rows in the original file)

**Table: core\_HeatLot** (222 rows)

| HeatLotId | SupplierId | HeatNo | MaterialSpecCd | PourDt | ReceivedDt | ReceivedSiteCd | ReceivedByUserId | CertDocNo | LegacyLotId |
|---|---|---|---|---|---|---|---|---|---|
| 2026 | 1 | 166755 | DI6545 | 2015-12-20 | 2016-01-11 | TCRK | 4 | MTR-2016-7177 | 368 |
| 2051 | 4 | W91203 | CLSC | 2015-12-20 | 2016-01-14 | GRNS | 6 | MTR-2016-6243 | 5027 |
| 2064 | 3 | 163265 | AXF | 2015-12-22 | 2016-01-16 | GRNS | 6 | MTR-2016-8029 | 4122 |
| 2103 | 1 | 167886 | DI6545 | 2016-01-26 | 2016-02-22 | TCRK | 2 | MTR-2016-9903 | 5457 |
| 2115 | 7 | 161774 | DI6545 | 2016-02-27 | 2016-03-20 | TCRK | 18 | MTR-2016-1907 | 8155 |
| 2130 | 4 | W52805 | CLSC | 2016-02-25 | 2016-03-23 | GRNS | 24 | MTR-2016-7169 | 146 |
| 2146 | 5 | 167662 | DI6545 | 2016-03-30 | 2016-04-29 | TCRK | 9 | MTR-2016-7212 | 5710 |
| 2155 | 6 | 162016 | AXF | 2016-04-17 | 2016-05-04 | GRNS | 31 | MTR-2016-6832 | 2507 |
| 2161 | 5 | 163816 | DI6545 | 2016-05-03 | 2016-05-24 | TCRK | 21 | MTR-2016-5525 | 4691 |
| 2178 | 1 | 161115 | DI6545 | 2016-05-09 | 2016-06-18 | TCRK | 31 |   | 5539 |
| 2203 | 6 | 161115 | GI30 | 2016-06-09 | 2016-06-25 | TCRK | 4 | MTR-2016-2148 | 8666 |
| 2237 | 1 | 169061 | DI6545 | 2016-07-08 | 2016-07-23 | TCRK | 27 | MTR-2016-9304 | 992 |
| 2281 | 4 | W70099 | CLSC | 2016-07-06 | 2016-07-26 | GRNS | 32 | MTR-2016-1860 | 3480 |
| 2326 | 5 | 162566 | DI6545 | 2016-08-14 | 2016-09-03 | TCRK | 4 | MTR-2016-6479 | 2940 |
| 2361 | 7 | 165937 | DI6545 | 2016-09-11 | 2016-10-12 | TCRK | 15 | MTR-2016-6162 | 5688 |

… (207 more rows in the original file)

**Table: core\_SensorUnit** (172 rows)

| UnitId | FirmwareVer | RadioId | BatteryInstallDt |
|---|---|---|---|
| 1670304 | 2.2.0 | 1B95CECE2D58 | 2023-10-16 |
| 1709606 | 2.1.4 | 1317842D028B |   |
| 1711613 | 2.2.0 | 8FFDBC0C0F8F | 2023-12-11 |
| 1712938 | 2.2.0 | A051291A2FAE | 2023-12-13 |
| 1713522 | 2.3.1 | 04350D0772C8 |   |
| 1722002 | 2.3.1 | A96DC01E8575 | 2023-12-29 |
| 1726652 | 2.3.1 | 34A40A476D0C | 2024-01-03 |
| 1726627 | 2.3.1 | 9DDDD70DC956 | 2024-01-03 |
| 1744185 | 2.1.4 | 82171E61E156 | 2024-01-22 |
| 1752711 | 2.2.0 | 2DD3986FBE6E |   |
| 1753108 | 2.1.4 | CE4707E08772 |   |
| 1756933 | 2.1.4 | 1C6AB957AEB4 | 2024-02-27 |
| 1759261 | 2.2.0 | 79F0823E75F0 | 2024-03-03 |
| 1758894 | 2.2.0 | 07D2FA7904BE | 2024-03-01 |
| 1765012 | 2.1.4 | 5B7808BFAFCB | 2024-03-12 |

… (157 more rows in the original file)

**Table: core\_Unit** (6,687 rows)

| UnitId | SerialNo | PartNo | RevCd | MfgSiteCd | BuiltDt | WorkOrderId | CurrentCustomerId | CreatedDt |
|---|---|---|---|---|---|---|---|---|
| 112271 | 1600002 | CB-1102 | A | TCRK | 2016-02-11 |   | 0 | 2016-02-11 06:38:55.642 |
| 112698 | 1600001 | CB-1101 | A | TCRK | 2016-02-15 |   | 0 | 2016-02-15 11:55:15.993 |
| 113178 | 1600001 | CB-1102 | A | TCRK | 2016-02-18 |   | 0 | 2016-02-18 07:12:29.977 |
| 113752 | 1600004 | CB-1102 | A | TCRK | 2016-02-24 |   | 0 | 2016-02-24 07:20:39.865 |
| 114296 | 1600003 | CB-1101 | A | TCRK | 2016-02-24 |   | 0 | 2016-02-24 08:37:27.497 |
| 114931 | 1600001 | EP-4100-1 | A | TCRK | 2016-02-24 | 61014 | 0 | 2016-02-24 10:10:06.621 |
| 115552 | 1600007 | CB-1102 | A | TCRK | 2016-02-24 |   | 0 | 2016-02-24 15:35:45.788 |
| 115847 | 1600003 | CB-1102 | A | TCRK | 2016-02-24 |   | 0 | 2016-02-24 16:47:10.099 |
| 116053 | 1600001 | AX-7012 | A | GRNS | 2016-02-26 |   | 0 | 2016-02-26 08:26:17.908 |
| 116075 | 1600001 | WH-38-CN | A | GRNS | 2016-02-27 |   | 0 | 2016-02-27 14:58:20.911 |
| 116183 | 1600005 | CB-1101 | A | TCRK | 2016-02-29 |   | 0 | 2016-02-29 10:13:21.733 |
| 116498 | 1600002 | RB-F-65 | A | GRNS | 2016-02-29 | 61029 | 0 | 2016-02-29 11:28:20.227 |
| 116576 | 1600005 | CB-1102 | A | TCRK | 2016-02-29 |   | 0 | 2016-02-29 14:02:15.885 |
| 117171 | 1600004 | CB-1101 | A | TCRK | 2016-02-29 |   | 0 | 2016-02-29 14:43:12.843 |
| 117204 | 1600002 | WH-38-CN | A | GRNS | 2016-02-29 |   | 0 | 2016-02-29 17:29:08.704 |

… (6,672 more rows in the original file)

**Table: core\_UnitGenealogy** (5,383 rows)

| ParentUnitId | ChildUnitId | AssembledDt | RemovedDt | PositionCd | AssembledByUserId |
|---|---|---|---|---|---|
| 118377 | 112698 | 2016-03-02 |   | BODY | 27 |
| 120443 | 118377 | 2016-03-03 |   | SVC | 28 |
| 114931 | 113178 | 2016-02-24 |   | BODY | 16 |
| 120443 | 114931 | 2016-03-03 | 2026-06-30 | EMG | 10 |
| 121559 | 116075 | 2016-03-03 |   | WL | 5 |
| 121559 | 117204 | 2016-03-03 |   | WR | 12 |
| 121559 | 116053 | 2016-03-03 |   | AX | 26 |
| 121559 | 117264 | 2016-03-03 |   | BL | 39 |
| 121559 | 116498 | 2016-03-03 |   | BR | 29 |
| 123083 | 120745 | 2016-03-07 |   | WL | 37 |
| 123083 | 120140 | 2016-03-07 |   | WR | 5 |
| 123083 | 122949 | 2016-03-07 |   | AX | 7 |
| 123083 | 118948 | 2016-03-07 |   | BL | 19 |
| 123083 | 117691 | 2016-03-07 |   | BR | 13 |
| 123940 | 122817 | 2016-03-08 |   | WL | 16 |

… (5,368 more rows in the original file)

**Table: core\_UnitStatus** (6,687 rows)

| UnitId | StatusCd | LocationSiteCd | ChangedByUserId | ChangedDt | SysStartTime | SysEndTime |
|---|---|---|---|---|---|---|
| 120443 | INST |   | 36 | 2016-06-02 14:09:28.703 | 2016-06-02 18:09:28.705 | 9999-12-31 23:59:59.999 |
| 118377 | ASSY | TCRK | 31 | 2016-03-04 20:55:17.113 | 2016-03-05 01:55:17.122 | 9999-12-31 23:59:59.999 |
| 112698 | ASSY | TCRK | 15 | 2016-02-19 18:33:37.480 | 2016-02-19 23:33:37.488 | 9999-12-31 23:59:59.999 |
| 114931 | STK | TCRK | 13 | 2016-02-25 13:56:50.716 | 2016-02-25 18:56:50.720 | 9999-12-31 23:59:59.999 |
| 113178 | ASSY | TCRK | 14 | 2016-02-24 20:43:10.891 | 2016-02-25 01:43:10.898 | 9999-12-31 23:59:59.999 |
| 121559 | INST |   | 24 | 2016-04-08 14:41:51.683 | 2016-04-08 18:41:51.684 | 9999-12-31 23:59:59.999 |
| 116075 | ASSY | GRNS | 32 | 2016-03-03 20:01:12.474 | 2016-03-04 01:01:12.481 | 9999-12-31 23:59:59.999 |
| 117204 | ASSY | GRNS | 33 | 2016-03-02 20:23:40.590 | 2016-03-03 01:23:40.591 | 9999-12-31 23:59:59.999 |
| 116053 | ASSY | GRNS | 36 | 2016-03-03 20:48:25.876 | 2016-03-04 01:48:25.878 | 9999-12-31 23:59:59.999 |
| 117264 | ASSY | GRNS | 31 | 2016-03-03 19:40:48.022 | 2016-03-04 00:40:48.026 | 9999-12-31 23:59:59.999 |
| 116498 | ASSY | GRNS | 4 | 2016-03-02 20:00:24.173 | 2016-03-03 01:00:24.177 | 9999-12-31 23:59:59.999 |
| 123083 | INST |   | 29 | 2025-02-12 12:45:10.419 | 2025-02-12 17:45:10.422 | 9999-12-31 23:59:59.999 |
| 120745 | ASSY | GRNS | 7 | 2016-03-09 20:25:06.098 | 2016-03-10 01:25:06.099 | 9999-12-31 23:59:59.999 |
| 120140 | ASSY | GRNS | 4 | 2016-03-08 19:05:11.208 | 2016-03-09 00:05:11.214 | 9999-12-31 23:59:59.999 |
| 122949 | ASSY | GRNS | 21 | 2016-03-07 18:29:50.754 | 2016-03-07 23:29:50.762 | 9999-12-31 23:59:59.999 |

… (6,672 more rows in the original file)

**Table: core\_UnitStatusHistory** (6,687 rows)

| UnitId | StatusCd | LocationSiteCd | ChangedByUserId | ChangedDt | SysStartTime | SysEndTime |
|---|---|---|---|---|---|---|
| 120443 | WIP | TCRK | 36 | 2016-03-03 10:17:07.865 | 2016-03-03 15:17:07.867 | 2016-06-02 18:09:28.703 |
| 118377 | WIP | TCRK | 31 | 2016-03-02 17:28:56.124 | 2016-03-02 22:28:56.127 | 2016-03-05 01:55:17.113 |
| 112698 | WIP | TCRK | 15 | 2016-02-15 11:55:15.993 | 2016-02-15 16:55:15.997 | 2016-02-19 23:33:37.480 |
| 114931 | WIP | TCRK | 13 | 2016-02-24 10:10:06.621 | 2016-02-24 15:10:06.628 | 2016-02-25 18:56:50.716 |
| 113178 | WIP | TCRK | 14 | 2016-02-18 07:12:29.977 | 2016-02-18 12:12:29.978 | 2016-02-25 01:43:10.891 |
| 121559 | WIP | GRNS | 24 | 2016-03-03 14:15:16.445 | 2016-03-03 19:15:16.446 | 2016-04-08 18:41:51.683 |
| 116075 | WIP | GRNS | 32 | 2016-02-27 14:58:20.911 | 2016-02-27 19:58:20.916 | 2016-03-04 01:01:12.474 |
| 117204 | WIP | GRNS | 33 | 2016-02-29 17:29:08.704 | 2016-02-29 22:29:08.706 | 2016-03-03 01:23:40.590 |
| 116053 | WIP | GRNS | 36 | 2016-02-26 08:26:17.908 | 2016-02-26 13:26:17.912 | 2016-03-04 01:48:25.876 |
| 117264 | WIP | GRNS | 31 | 2016-03-01 07:02:46.876 | 2016-03-01 12:02:46.884 | 2016-03-04 00:40:48.022 |
| 116498 | WIP | GRNS | 4 | 2016-02-29 11:28:20.227 | 2016-02-29 16:28:20.232 | 2016-03-03 01:00:24.173 |
| 123083 | WIP | GRNS | 29 | 2016-03-07 07:10:53.645 | 2016-03-07 12:10:53.651 | 2025-02-12 17:45:10.419 |
| 120745 | WIP | GRNS | 7 | 2016-03-03 11:53:43.680 | 2016-03-03 16:53:43.683 | 2016-03-10 01:25:06.098 |
| 120140 | WIP | GRNS | 4 | 2016-03-03 08:22:08.216 | 2016-03-03 13:22:08.224 | 2016-03-09 00:05:11.208 |
| 122949 | WIP | GRNS | 21 | 2016-03-05 14:08:17.264 | 2016-03-05 19:08:17.266 | 2016-03-07 23:29:50.754 |

… (6,672 more rows in the original file)

**Table: core\_ValveUnit** (1,848 rows)

| UnitId | BrakeTypeCd | PortionCd | COTSDueDt |
|---|---|---|---|
| 120443 | STD |   | 2028-03-01 |
| 118377 | STD | S |   |
| 114931 | STD | E |   |
| 128383 | LNG |   | 2028-03-01 |
| 125968 | STD | S |   |
| 125755 | STD | E |   |
| 128970 | STD |   | 2028-03-01 |
| 127311 | STD | S |   |
| 123541 | STD | E |   |
| 130500 | LNG |   | 2028-03-01 |
| 124369 | STD | S |   |
| 124945 | STD | E |   |
| 130254 | STD |   | 2028-03-01 |
| 127703 | STD | S |   |
| 125498 | STD | E |   |

… (1,833 more rows in the original file)

**Table: core\_WheelsetUnit** (560 rows)

| UnitId | WheelDiaIn | BackToBackMm | GaugeCd | MountPressDt |
|---|---|---|---|---|
| 121559 | 37.994 | 53.112 | STD | 2016-03-03 |
| 123083 | 37.996 | 53.144 | STD | 2016-03-07 |
| 123940 | 35.977 | 53.187 | STD | 2016-03-08 |
| 129709 | 38.015 | 53.306 | STD | 2016-03-16 |
| 137756 | 37.952 | 53.295 | STD | 2016-03-31 |
| 140915 | 36.049 | 53.352 | STD | 2016-04-04 |
| 145628 | 38.023 | 53.204 | STD | 2016-04-11 |
| 148151 | 37.969 | 53.157 | STD | 2016-04-14 |
| 149404 | 36.006 | 53.306 | STD | 2016-04-15 |
| 152354 | 37.996 | 53.269 | STD | 2016-04-22 |
| 156277 | 37.952 | 53.121 | STD | 2016-05-02 |
| 160164 | 35.973 | 53.253 | STD | 2016-05-12 |
| 162815 | 38.071 | 53.2 | STD | 2016-05-16 |
| 163346 | 36.044 | 53.241 | STD | 2016-05-16 |
| 165393 | 36.097 | 53.138 | STD | 2016-05-18 |

… (545 more rows in the original file)

**Table: dbo\_Unit\_bak\_20240311** (400 rows)

| UnitId | SerialNo | PartNo | RevCd | MfgSiteCd | BuiltDt | WorkOrderId | CurrentCustomerId |
|---|---|---|---|---|---|---|---|
| 120443 | 1600001 | BV-4100-20 | A | TCRK | 2016-03-03 | 61004 | 108 |
| 118377 | 1600001 | SP-4100-1 | A | TCRK | 2016-03-02 | 61006 | 0 |
| 112698 | 1600001 | CB-1101 | A | TCRK | 2016-02-15 |   | 0 |
| 114931 | 1600001 | EP-4100-1 | A | TCRK | 2016-02-24 | 61014 | 0 |
| 113178 | 1600001 | CB-1102 | A | TCRK | 2016-02-18 |   | 0 |
| 121559 | 1600001 | WS-38-125 | A | GRNS | 2016-03-03 | 61015 | 104 |
| 116075 | 1600001 | WH-38-CN | A | GRNS | 2016-02-27 |   | 0 |
| 117204 | 1600002 | WH-38-CN | A | GRNS | 2016-02-29 |   | 0 |
| 116053 | 1600001 | AX-7012 | A | GRNS | 2016-02-26 |   | 0 |
| 117264 | 1600001 | RB-F-65 | A | GRNS | 2016-03-01 | 61023 | 0 |
| 116498 | 1600002 | RB-F-65 | A | GRNS | 2016-02-29 | 61029 | 0 |
| 123083 | 1600002 | WS-38-125 | A | GRNS | 2016-03-07 | 61015 | 101 |
| 120745 | 1600003 | WH-38-CN | A | GRNS | 2016-03-03 |   | 0 |
| 120140 | 1600004 | WH-38-CN | A | GRNS | 2016-03-03 |   | 0 |
| 122949 | 1600002 | AX-7012 | A | GRNS | 2016-03-05 |   | 0 |

… (385 more rows in the original file)

**Table: dbo\_tmpHeatFix** (9 rows)

| OldHeatNo | NewHeatNo | SupplierId |
|---|---|---|
| 166755 | 166755A | 1 |
| W91203 | W91203A | 4 |
| 163265 | 163265A | 3 |
| 167886 | 167886A | 1 |
| 161774 | 161774A | 7 |
| W52805 | W52805A | 4 |
| 167662 | 167662A | 5 |
| 162016 | 162016A | 6 |
| 163816 | 163816A | 5 |

**Table: eng\_BomLine** (47 rows)

| ParentPartNo | ParentRevCd | LineNo | ChildPartNo | QtyPer | FindNo |
|---|---|---|---|---|---|
| BV-4100-20 | A | 10 | SP-4100-1 | 1 | 1 |
| BV-4100-20 | A | 20 | EP-4100-1 | 1 | 2 |
| BV-4100-20 | B | 10 | SP-4100-1 | 1 | 1 |
| BV-4100-20 | B | 20 | EP-4100-1 | 1 | 2 |
| BV-4100-24 | A | 10 | SP-4100-1 | 1 | 1 |
| BV-4100-24 | A | 20 | EP-4100-1 | 1 | 2 |
| BV-4100-24 | B | 10 | SP-4100-1 | 1 | 1 |
| BV-4100-24 | B | 20 | EP-4100-1 | 1 | 2 |
| BV-5200-10 | A | 10 | SP-5200-1 | 1 | 1 |
| BV-5200-10 | A | 20 | EP-5200-1 | 1 | 2 |
| BV-5200-10 | B | 10 | SP-5200-1 | 1 | 1 |
| BV-5200-10 | B | 20 | EP-5200-1 | 1 | 2 |
| BV-5200-10 | C | 10 | SP-5200-1 | 1 | 1 |
| BV-5200-10 | C | 20 | EP-5200-1 | 1 | 2 |
| SP-4100-1 | A | 10 | CB-1101 | 1 | 1 |

… (32 more rows in the original file)

**Table: eng\_Part** (22 rows)

| PartNo | PartDesc | PartClassCd | UomCd | SmartInd | FamilyId | DrawingNo | StatusCd |
|---|---|---|---|---|---|---|---|
| BV-4100-20 | Control valve, freight, std | VLV | EA | 0 | 310 | D-60210 | A |
| BV-4100-24 | Control valve, freight, long car | VLV | EA | 0 | 312 | D-60217 | A |
| BV-5200-10 | Control valve, truck mounted | VLV | EA | 0 | 355 | D-60224 | A |
| SP-4100-1 | Service portion, 4100 | PTN | EA | 0 | 312 | D-60231 | A |
| EP-4100-1 | Emergency portion, 4100 | PTN | EA | 0 | 310 | D-60238 | A |
| SP-5200-1 | Service portion, 5200 | PTN | EA | 0 | 355 | D-60245 | A |
| EP-5200-1 | Emergency portion, 5200 | PTN | EA | 0 | 340 | D-60252 | A |
| CB-1101 | Body casting, service 4100 | CST | EA | 0 | 340 | D-60259 | A |
| CB-1102 | Body casting, emergency 4100 | CST | EA | 0 | 312 | D-60266 | A |
| CB-1201 | Body casting, service 5200 | CST | EA | 0 | 340 | D-60273 | A |
| CB-1202 | Body casting, emergency 5200 | CST | EA | 0 | 355 | D-60280 | A |
| WS-36-100 | Wheelset 36 in, 100 ton | WST | EA | 0 | 340 | D-60287 | A |
| WS-38-125 | Wheelset 38 in, 125 ton | WST | EA | 0 | 340 | D-60294 | A |
| WH-36-CN | Wheel 36 in curved plate | WHL | EA | 0 | 312 | D-60301 | A |
| WH-38-CN | Wheel 38 in curved plate | WHL | EA | 0 | 340 | D-60308 | A |

… (7 more rows in the original file)

**Table: eng\_PartProcedure** (14 rows)

| PartNo | ProcedureNo | RevNo | SampleRatePct |
|---|---|---|---|
| BV-4100-20 | TP-0118 | 3 | 100 |
| BV-4100-24 | TP-0118 | 3 | 100 |
| BV-5200-10 | TP-0118 | 3 | 100 |
| SP-4100-1 | TP-0122 | 2 | 100 |
| EP-4100-1 | TP-0122 | 2 | 100 |
| SP-5200-1 | TP-0122 | 2 | 100 |
| EP-5200-1 | TP-0122 | 2 | 100 |
| WS-36-100 | TP-0131 | 3 | 100 |
| WS-38-125 | TP-0131 | 3 | 100 |
| RB-F-65 | TP-0140 | 2 | 10 |
| RB-K-65 | TP-0140 | 2 | 10 |
| RB-K-65S | TP-0140 | 2 | 10 |
| SM-200 | TP-0155 | 3 | 100 |
| SA-2300 | TP-0160 | 3 | 100 |

**Table: eng\_PartRevision** (46 rows)

| PartNo | RevCd | EffectiveDt | SupersededDt | EcoNo | ApprovedByUserId |
|---|---|---|---|---|---|
| BV-4100-20 | A | 2015-06-01 | 2019-02-11 |   | 7 |
| BV-4100-20 | B | 2019-02-11 |   | ECO-11201 | 13 |
| BV-4100-24 | A | 2015-06-01 | 2019-02-11 |   | 8 |
| BV-4100-24 | B | 2019-02-11 |   | ECO-11232 | 18 |
| BV-5200-10 | A | 2015-06-01 | 2019-02-11 |   | 11 |
| BV-5200-10 | B | 2019-02-11 | 2023-09-18 | ECO-11263 | 23 |
| BV-5200-10 | C | 2023-09-18 |   | ECO-11264 | 13 |
| SP-4100-1 | A | 2015-06-01 | 2019-02-11 |   | 28 |
| SP-4100-1 | B | 2019-02-11 | 2023-09-18 | ECO-11294 | 4 |
| SP-4100-1 | C | 2023-09-18 |   | ECO-11295 | 24 |
| EP-4100-1 | A | 2015-06-01 | 2019-02-11 |   | 17 |
| EP-4100-1 | B | 2019-02-11 | 2023-09-18 | ECO-11325 | 11 |
| EP-4100-1 | C | 2023-09-18 |   | ECO-11326 | 28 |
| SP-5200-1 | A | 2015-06-01 | 2019-02-11 |   | 10 |
| SP-5200-1 | B | 2019-02-11 |   | ECO-11356 | 24 |

… (31 more rows in the original file)

**Table: eng\_TestCharacteristic** (32 rows)

| ProcedureNo | RevNo | CharSeq | CharName | LowerLimit | UpperLimit | UomCd |
|---|---|---|---|---|---|---|
| TP-0118 | 1 | 1 | Brake pipe leakage | 0 | 3 | psi/m |
| TP-0118 | 1 | 2 | Service application time | 8 | 14 | s |
| TP-0118 | 1 | 3 | Emergency build-up | 70 | 80 | psi |
| TP-0118 | 2 | 1 | Brake pipe leakage | 0 | 3 | psi/m |
| TP-0118 | 2 | 2 | Service application time | 8 | 14 | s |
| TP-0118 | 2 | 3 | Emergency build-up | 70 | 80 | psi |
| TP-0118 | 3 | 1 | Brake pipe leakage | 0 | 3 | psi/m |
| TP-0118 | 3 | 2 | Service application time | 8 | 14 | s |
| TP-0118 | 3 | 3 | Emergency build-up | 70 | 80 | psi |
| TP-0122 | 1 | 1 | Slide valve leakage | 0 | 2 | psi/m |
| TP-0122 | 1 | 2 | Release time | 4 | 9 | s |
| TP-0122 | 2 | 1 | Slide valve leakage | 0 | 2 | psi/m |
| TP-0122 | 2 | 2 | Release time | 4 | 9 | s |
| TP-0131 | 1 | 1 | Press fit tonnage | 75 | 160 | ton |
| TP-0131 | 1 | 2 | Run-out | 0 | 0.0625 | in |

… (17 more rows in the original file)

**Table: eng\_TestProcedure** (16 rows)

| ProcedureNo | RevNo | ProcedureTitle | EffectiveDt | RetiredDt | BenchTypeCd |
|---|---|---|---|---|---|
| TP-0118 | 1 | Control valve single car rack test | 2015-06-01 | 2020-01-12 | AIR |
| TP-0118 | 2 | Control valve single car rack test | 2020-01-13 | 2024-06-02 | AIR |
| TP-0118 | 3 | Control valve single car rack test | 2024-06-03 |   | AIR |
| TP-0122 | 1 | Portion bench test | 2015-06-01 | 2020-01-12 | AIR |
| TP-0122 | 2 | Portion bench test | 2020-01-13 |   | AIR |
| TP-0131 | 1 | Wheelset press and back-to-back | 2015-06-01 | 2020-01-12 | BORE |
| TP-0131 | 2 | Wheelset press and back-to-back | 2020-01-13 | 2024-06-02 | BORE |
| TP-0131 | 3 | Wheelset press and back-to-back | 2024-06-03 |   | BORE |
| TP-0140 | 1 | Bearing spin test | 2015-06-01 | 2020-01-12 | SPIN |
| TP-0140 | 2 | Bearing spin test | 2020-01-13 |   | SPIN |
| TP-0155 | 1 | Sensor function test | 2015-06-01 | 2020-01-12 | ELEC |
| TP-0155 | 2 | Sensor function test | 2020-01-13 | 2024-06-02 | ELEC |
| TP-0155 | 3 | Sensor function test | 2024-06-03 |   | ELEC |
| TP-0160 | 1 | Slack adjuster stroke | 2015-06-01 | 2020-01-12 | AIR |
| TP-0160 | 2 | Slack adjuster stroke | 2020-01-13 | 2024-06-02 | AIR |

… (1 more rows in the original file)

**Table: field\_Car** (470 rows)

| CarId | ReportingMark | CarNumber | CarTypeCd | OwnerCustomerId | BuiltYr |
|---|---|---|---|---|---|
| 7068 | GBKX | 650072 | TNK | 108 | 2004 |
| 7092 | NLCX | 6297 | GON | 106 | 1997 |
| 7331 | PUGX | 369445 | GON | 103 | 2002 |
| 7582 | GBKX | 130476 | TNK | 108 | 2008 |
| 7887 | GBKX | 7341 | FLT | 108 | 2015 |
| 8017 | NLCX | 21437 | BOX | 106 | 2012 |
| 8348 | TFKX | 34403 | FLT | 101 | 2001 |
| 8608 | TFKX | 7027 | TNK | 101 | 2013 |
| 8842 | PUGX | 59451 | GON | 103 | 2007 |
| 8876 | GBKX | 553852 | HOP | 108 | 2004 |
| 8969 | PUGX | 2338 | HOP | 107 | 2006 |
| 9019 | NLCX | 9238 | FLT | 106 | 2005 |
| 9114 | TFKX | 499013 | TNK | 105 | 2007 |
| 9476 | GBKX | 91483 | GON | 108 | 2004 |
| 9536 | PUGX | 93238 | GON | 103 | 2007 |

… (455 more rows in the original file)

**Table: field\_InspectionReport** (1,260 rows)

| InspectionReportId | SourceRailroadNm | CarInitial | CarNo | InspectedDt | DefectCd | PositionCd | RemarkTxt | LoadedDt | NcrNo |
|---|---|---|---|---|---|---|---|---|---|
| 3 | Heartland Western Railway | BRAX | 70870 | 2023-07-02 | HOT | AX3 | brake does not release | 2023-07-03 03:49:27.472 |   |
| 106 | Delmar Coastal Railroad | DLC | 704419 | 2023-07-03 | LEAK | AX3 |   | 2023-07-04 02:54:47.539 |   |
| 496 | Heartland Western Railway | GBKX | 314790 | 2023-07-04 |   | AX3 | OK TO MOVE | 2023-07-05 02:29:41.164 |   |
| 1319 | Lake &amp; Mon Valley Railroad | GBKX | 345896 | 2023-07-04 | LEAK | AX3 | leak at pipe bracket | 2023-07-05 03:47:01.847 |   |
| 1826 | Heartland Western Railway | DLC | 150305 | 2023-07-05 |   | BV | brake does not release | 2023-07-06 01:33:47.107 |   |

… (the rest is in the original file)

## TRACE\_prod\_code\_20260612.sql

[Open the file](inputs/TRACE_prod_code_20260612.sql) · SQL code, 14 KB

```
USE [TRACE]
GO
/****** Scripted from PGHSQL-TRC01\PROD, database TRACE    Script Date: 6/12/2026 7:51:40 AM ******/
/****** Generate Scripts: functions, views, stored procedures, triggers ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

/****** Object:  UserDefinedFunction [field].[fn_CarNumber] ******/
CREATE FUNCTION [field].[fn_CarNumber] (@CarNo char(6))
RETURNS int
WITH SCHEMABINDING
AS
BEGIN
    -- roads send it zero filled, blank filled, left or right. anything with a letter comes back NULL
    RETURN TRY_CONVERT(int, NULLIF(LTRIM(RTRIM(@CarNo)), ''));
END
GO

/****** Object:  View [core].[vw_CurrentStatus] ******/
CREATE VIEW [core].[vw_CurrentStatus]
AS
SELECT  u.UnitId, u.PartNo, u.SerialNo, s.StatusCd, cv.CodeDesc AS StatusDesc, s.LocationSiteCd, s.ChangedDt
FROM    core.Unit u
LEFT JOIN core.UnitStatus s   ON s.UnitId = u.UnitId
LEFT JOIN ref.CodeValue cv    ON cv.CodeSetNm = 'UNIT_STAT' AND cv.CodeVal = s.StatusCd
GO

/****** Object:  View [core].[vw_UnitLabel] ******/
CREATE VIEW [core].[vw_UnitLabel]
AS
SELECT  u.UnitId, u.PartNo, u.RevCd, u.SerialNo, p.PartDesc, p.PartClassCd,
        v.BrakeTypeCd, v.PortionCd, v.COTSDueDt,
        w.WheelDiaIn, w.BackToBackMm,
        b.BearingClassCd, b.GreaseTypeCd,
        x.RadioId, x.FirmwareVer
FROM    core.Unit u
JOIN    eng.Part p               ON p.PartNo = u.PartNo
LEFT JOIN core.ValveUnit v       ON v.UnitId = u.UnitId
LEFT JOIN core.WheelsetUnit w    ON w.UnitId = u.UnitId
LEFT JOIN core.BearingUnit b     ON b.UnitId = u.UnitId
LEFT JOIN core.SensorUnit x      ON x.UnitId = u.UnitId
GO

/****** Object:  View [field].[vw_CurrentInstallation] ******/
CREATE VIEW [field].[vw_CurrentInstallation]
AS
SELECT  i.InstallationId, i.UnitId, u.PartNo, u.SerialNo, i.CarId, c.ReportingMark, c.CarNumber,
        i.PositionCd, i.InstalledDt, i.InstalledSiteCd, c.OwnerCustomerId
FROM    field.Installation i
JOIN    core.Unit u  ON u.UnitId = i.UnitId
JOIN    field.Car c  ON c.CarId  = i.CarId
WHERE   i.RemovedDt IS NULL
GO

/****** Object:  View [field].[vw_InspectionCar] ******/
CREATE VIEW [field].[vw_InspectionCar]
AS
SELECT  r.InspectionReportId, r.SourceRailroadNm, r.InspectedDt, r.DefectCd, r.PositionCd, r.RemarkTxt,
        r.CarInitial, r.CarNo, c.CarId, c.OwnerCustomerId
FROM    field.InspectionReport r
LEFT JOIN field.Car c
       ON  c.ReportingMark = RTRIM(r.CarInitial)
       AND c.CarNumber     = field.fn_CarNumber(r.CarNo)
GO

/****** Object:  View [ops].[vw_TestRunDetail] ******/
CREATE VIEW [ops].[vw_TestRunDetail]
AS
SELECT  t.TestRunId, t.UnitId, t.SiteCd, t.ProcedureNo, t.RevNo, tp.ProcedureTitle,
        t.TestedDt, t.ResultCd, e.LastNm AS TesterLastNm, e.FirstNm AS TesterFirstNm,
        rd.CharSeq, tc.CharName, rd.ReadingVal, tc.LowerLimit, tc.UpperLimit, tc.UomCd, rd.PassInd
FROM    ops.TestRun t
LEFT JOIN hr.Employee e            ON e.BadgeNo = t.TesterId
LEFT JOIN eng.TestProcedure tp     ON tp.ProcedureNo = t.ProcedureNo AND tp.RevNo = t.RevNo
LEFT JOIN ops.TestReading rd       ON rd.TestRunId = t.TestRunId
LEFT JOIN eng.TestCharacteristic tc ON tc.ProcedureNo = t.ProcedureNo AND tc.RevNo = t.RevNo AND tc.CharSeq = rd.CharSeq
GO

/****** Object:  View [qa].[vw_OpenHold] ******/
CREATE VIEW [qa].[vw_OpenHold]
AS
SELECT  h.HoldId, h.SubjectTypeCd, h.ReasonTxt, h.PlacedDt, pu.DisplayNm AS PlacedBy,
        u.PartNo, u.SerialNo, l.HeatNo, s.ShipmentNo
FROM    qa.Hold h
JOIN    sec.AppUser pu       ON pu.UserId = h.PlacedByUserId
LEFT JOIN core.Unit u        ON h.SubjectTypeCd = 'U' AND u.UnitId     = h.SubjectId
LEFT JOIN core.HeatLot l     ON h.SubjectTypeCd = 'L' AND l.HeatLotId  = h.SubjectId
LEFT JOIN ops.Shipment s     ON h.SubjectTypeCd = 'S' AND s.ShipmentId = h.SubjectId
WHERE   h.ReleasedDt IS NULL
GO

/****** Object:  View [qa].[vw_ActionList] ******/
CREATE VIEW [qa].[vw_ActionList]
AS
SELECT  n.NcrNo, n.DefectCd, a.ActionSeq, a.ActionTxt, o.DisplayNm AS ActionOwner, o.LoginNm, a.DueDt
FROM    qa.NcrAction a
JOIN    qa.Nonconformance n  ON n.NcrId = a.NcrId
JOIN    sec.AppUser o        ON o.UserId = a.OwnerId
WHERE   a.DoneDt IS NULL
GO

/****** Object:  StoredProcedure [core].[usp_UnitCreate] ******/
CREATE PROCEDURE [core].[usp_UnitCreate]
    @PartNo varchar(18), @SerialNo varchar(20), @SiteCd char(4), @BuiltDt date, @WorkOrderId int = NULL,
    @BrakeTypeCd varchar(4) = NULL, @PortionCd char(1) = NULL,
    @WheelDiaIn decimal(6,3) = NULL, @BackToBack decimal(8,3) = NULL,
    @BearingClassCd varchar(4) = NULL, @LateralPlayIn decimal(6,4) = NULL,
    @FirmwareVer varchar(12) = NULL, @RadioId varchar(16) = NULL,
    @UnitId int OUTPUT
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @Class varchar(4), @Smart bit, @Rev varchar(3);
SELECT @Class = PartClassCd, @Smart = SmartInd FROM eng.Part WHERE PartNo = @PartNo;
SELECT TOP (1) @Rev = RevCd FROM eng.PartRevision WHERE PartNo = @PartNo AND EffectiveDt <= @BuiltDt ORDER BY EffectiveDt DESC;

BEGIN TRAN;
    INSERT core.Unit (SerialNo, PartNo, RevCd, MfgSiteCd, BuiltDt, WorkOrderId)
    VALUES (@SerialNo, @PartNo, @Rev, @SiteCd, @BuiltDt, @WorkOrderId);
    SET @UnitId = SCOPE_IDENTITY();

    IF @Class IN ('VLV','PTN')
        INSERT core.ValveUnit (UnitId, BrakeTypeCd, PortionCd, COTSDueDt)
        VALUES (@UnitId, @BrakeTypeCd, @PortionCd, CASE WHEN @Class = 'VLV' THEN DATEADD(year, 12, @BuiltDt) END);

    IF @Class = 'WST'
        INSERT core.WheelsetUnit (UnitId, WheelDiaIn, BackToBackMm, GaugeCd, MountPressDt)
        VALUES (@UnitId, @WheelDiaIn, @BackToBack, 'STD', @BuiltDt);

    IF @Class = 'BRG'
        INSERT core.BearingUnit (UnitId, BearingClassCd, LateralPlayIn)
        VALUES (@UnitId, @BearingClassCd, @LateralPlayIn);

    IF @Class = 'SNS' OR @Smart = 1
        INSERT core.SensorUnit (UnitId, FirmwareVer, RadioId, BatteryInstallDt)
        VALUES (@UnitId, @FirmwareVer, @RadioId, @BuiltDt);
COMMIT;
GO

/****** Object:  StoredProcedure [core].[usp_ComponentFit] ******/
CREATE PROCEDURE [core].[usp_ComponentFit]
    @ParentUnitId int, @ChildUnitId int, @FitDt date, @PositionCd varchar(4), @UserId int
AS
SET NOCOUNT ON;
INSERT core.UnitGenealogy (ParentUnitId, ChildUnitId, AssembledDt, PositionCd, AssembledByUserId)
VALUES (@ParentUnitId, @ChildUnitId, @FitDt, @PositionCd, @UserId);
UPDATE core.UnitStatus SET StatusCd = 'ASSY', ChangedByUserId = @UserId, ChangedDt = SYSDATETIME() WHERE UnitId = @ChildUnitId;
GO

/****** Object:  StoredProcedure [core].[usp_ComponentRemove] ******/
CREATE PROCEDURE [core].[usp_ComponentRemove]
    @ParentUnitId int, @ChildUnitId int, @RemoveDt date, @UserId int
AS
SET NOCOUNT ON;
UPDATE core.UnitGenealogy SET RemovedDt = @RemoveDt
WHERE  ParentUnitId = @ParentUnitId AND ChildUnitId = @ChildUnitId AND RemovedDt IS NULL;
UPDATE core.UnitStatus SET StatusCd = 'SHOP', ChangedByUserId = @UserId, ChangedDt = SYSDATETIME() WHERE UnitId = @ChildUnitId;
GO

/****** Object:  StoredProcedure [ops].[usp_BenchTestPost] ******/
CREATE PROCEDURE [ops].[usp_BenchTestPost]
    @UnitId int, @SiteCd char(4), @ProcedureNo varchar(12), @WorkOrderId int, @OpSeq smallint, @BadgeScan int, @ResultCd char(1), @TestRunId int OUTPUT
AS
SET NOCOUNT ON;
DECLARE @Rev smallint = (SELECT MAX(RevNo) FROM eng.TestProcedure WHERE ProcedureNo = @ProcedureNo AND RetiredDt IS NULL);
INSERT ops.TestRun (UnitId, SiteCd, ProcedureNo, RevNo, WorkOrderId, OpSeq, TesterId, TestedDt, ResultCd)
VALUES (@UnitId, @SiteCd, @ProcedureNo, @Rev, @WorkOrderId, @OpSeq, @BadgeScan, SYSDATETIME(), @ResultCd);
SET @TestRunId = SCOPE_IDENTITY();
GO

/****** Object:  StoredProcedure [ops].[usp_ServiceTestPost] ******/
CREATE PROCEDURE [ops].[usp_ServiceTestPost]
    @UnitId int, @SiteCd char(4), @ProcedureTxt varchar(12), @RevNo smallint = NULL, @BadgeScan int, @ResultCd char(1), @TestRunId int OUTPUT
AS
SET NOCOUNT ON;
-- service centers key the procedure by hand, rev only if it is on the card
INSERT ops.TestRun (UnitId, SiteCd, ProcedureNo, RevNo, TesterId, TestedDt, ResultCd)
VALUES (@UnitId, @SiteCd, UPPER(@ProcedureTxt), @RevNo, @BadgeScan, SYSDATETIME(), @ResultCd);
SET @TestRunId = SCOPE_IDENTITY();
GO

/****** Object:  StoredProcedure [field].[usp_UnitInstall] ******/
CREATE PROCEDURE [field].[usp_UnitInstall]
    @UnitId int, @CarId int, @PositionCd varchar(4), @InstalledDt date, @SiteCd char(4), @UserId int
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
BEGIN TRAN;
    INSERT field.Installation (UnitId, CarId, PositionCd, InstalledDt, InstalledSiteCd)
    VALUES (@UnitId, @CarId, @PositionCd, @InstalledDt, @SiteCd);
    UPDATE u SET CurrentCustomerId = c.OwnerCustomerId
    FROM core.Unit u JOIN field.Car c ON c.CarId = @CarId WHERE u.UnitId = @UnitId;
    UPDATE core.UnitStatus SET StatusCd = 'INST', LocationSiteCd = NULL, ChangedByUserId = @UserId, ChangedDt = SYSDATETIME() WHERE UnitId = @UnitId;
COMMIT;
GO

/****** Object:  StoredProcedure [field].[usp_ShopActionPost] ******/
CREATE PROCEDURE [field].[usp_ShopActionPost]
    @ShopVisitId int, @ActionCd varchar(4), @UnitId int = NULL, @ReplacementUnitId int = NULL, @LaborHrs decimal(5,2) = NULL
AS
SET NOCOUNT ON;
DECLARE @Seq smallint = ISNULL((SELECT MAX(ActionSeq) FROM field.ShopVisitAction WHERE ShopVisitId = @ShopVisitId), 0) + 1;
IF ISNULL(@ReplacementUnitId, 0) <> 0 AND NOT EXISTS (SELECT 1 FROM core.Unit WHERE UnitId = @ReplacementUnitId)
BEGIN
    ;THROW 50021, 'Replacement unit not on file.', 1;
END
INSERT field.ShopVisitAction (ShopVisitId, ActionSeq, ActionCd, UnitId, ReplacementUnitId, LaborHrs)
VALUES (@ShopVisitId, @Seq, @ActionCd, @UnitId, ISNULL(@ReplacementUnitId, 0), @LaborHrs);
GO

/****** Object:  StoredProcedure [field].[usp_RaUnitFind] ******/
CREATE PROCEDURE [field].[usp_RaUnitFind] @RaNo varchar(12)
AS
SET NOCOUNT ON;
SELECT r.RaNo, r.CustomerId, r.PartNo, r.SerialNo, u.UnitId, u.BuiltDt
FROM   field.ReturnAuth r
LEFT JOIN core.Unit u ON u.PartNo = r.PartNo AND u.SerialNo = r.SerialNo
WHERE  r.RaNo = @RaNo;
GO

/****** Object:  StoredProcedure [field].[usp_ClaimCreate] ******/
CREATE PROCEDURE [field].[usp_ClaimCreate]
    @CustomerId int, @UnitId int, @RaId int = NULL, @FailureDt date = NULL, @ReceivedDt date, @ClaimAmt decimal(10,2), @ClaimNo varchar(12)
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
BEGIN TRAN;
    IF @RaId IS NULL
    BEGIN
        INSERT field.ReturnAuth (RaNo, CustomerId, StatusCd, IssuedDt)
        VALUES ('PH-' + SUBSTRING(@ClaimNo, 4, 9), @CustomerId, 'PH', @ReceivedDt);
        SET @RaId = SCOPE_IDENTITY();
    END
    INSERT field.WarrantyClaim (ClaimNo, CustomerId, UnitId, ReturnAuthId, FailureDt, ReceivedDt, ClaimAmt, StatusCd)
    VALUES (@ClaimNo, @CustomerId, @UnitId, @RaId, COALESCE(@FailureDt, @ReceivedDt), @ReceivedDt, @ClaimAmt, 'N');
COMMIT;
GO

/****** Object:  StoredProcedure [qa].[usp_HoldPlace] ******/
CREATE PROCEDURE [qa].[usp_HoldPlace]
    @SubjectTypeCd char(1), @SubjectId int, @ReasonTxt varchar(120), @UserId int
AS
SET NOCOUNT ON;
IF   (@SubjectTypeCd = 'U' AND NOT EXISTS (SELECT 1 FROM core.Unit     WHERE UnitId     = @SubjectId))
  OR (@SubjectTypeCd = 'L' AND NOT EXISTS (SELECT 1 FROM core.HeatLot  WHERE HeatLotId  = @SubjectId))
  OR (@SubjectTypeCd = 'S' AND NOT EXISTS (SELECT 1 FROM ops.Shipment  WHERE ShipmentId = @SubjectId))
BEGIN
    ;THROW 50031, 'Nothing on file with that id.', 1;
END
INSERT qa.Hold (SubjectTypeCd, SubjectId, ReasonTxt, PlacedByUserId) VALUES (@SubjectTypeCd, @SubjectId, @ReasonTxt, @UserId);
GO

/****** Object:  StoredProcedure [qa].[usp_NcrActionAdd] ******/
CREATE PROCEDURE [qa].[usp_NcrActionAdd]
    @NcrId int, @ActionTxt varchar(200), @OwnerLogin varchar(40), @DueDt date
AS
SET NOCOUNT ON;
DECLARE @Owner int = (SELECT UserId FROM sec.AppUser WHERE LoginNm = @OwnerLogin AND ActiveInd = 1);
DECLARE @Seq smallint = ISNULL((SELECT MAX(ActionSeq) FROM qa.NcrAction WHERE NcrId = @NcrId), 0) + 1;
INSERT qa.NcrAction (NcrId, ActionSeq, ActionTxt, OwnerId, DueDt) VALUES (@NcrId, @Seq, @ActionTxt, @Owner, @DueDt);
GO

/****** Object:  StoredProcedure [qa].[usp_RecallExpand] ******/
CREATE PROCEDURE [qa].[usp_RecallExpand]
AS
SET NOCOUNT ON;
-- nightly 01:30. adds anything new, never takes anything off
INSERT qa.RecallUnit (RecallId, UnitId, AddedDt)
SELECT r.RecallId, lc.UnitId, CAST(SYSDATETIME() AS date)
FROM   qa.Recall r
JOIN   ops.LotConsumption lc ON lc.HeatLotId = r.HeatLotId
WHERE  r.ClosedDt IS NULL
AND    NOT EXISTS (SELECT 1 FROM qa.RecallUnit x WHERE x.RecallId = r.RecallId AND x.UnitId = lc.UnitId);
GO

/****** Object:  StoredProcedure [ops].[usp_PurgeOldWorkOrders] ******/
CREATE PROCEDURE [ops].[usp_PurgeOldWorkOrders] @KeepYears int = 7
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @Cut date = DATEADD(year, -@KeepYears, CAST(SYSDATETIME() AS date));
SELECT WorkOrderId INTO #wo FROM ops.WorkOrder WHERE ClosedDt < @Cut;
BEGIN TRAN;
    UPDATE t SET WorkOrderId = NULL, OpSeq = NULL FROM ops.TestRun t JOIN #wo w ON w.WorkOrderId = t.WorkOrderId;
    DELETE o FROM ops.WorkOrder o JOIN #wo w ON w.WorkOrderId = o.WorkOrderId;
COMMIT;
GO

/****** Object:  Trigger [core].[trg_Unit_InsertStatus] ******/
CREATE TRIGGER [core].[trg_Unit_InsertStatus] ON [core].[Unit]
AFTER INSERT
AS
SET NOCOUNT ON;
INSERT core.UnitStatus (UnitId, StatusCd, LocationSiteCd, ChangedByUserId)
SELECT i.UnitId, 'WIP', i.MfgSiteCd, ISNULL((SELECT UserId FROM sec.AppUser WHERE LoginNm = SUSER_SNAME()), 1) FROM inserted i;
GO
ALTER TABLE [core].[Unit] ENABLE TRIGGER [trg_Unit_InsertStatus]
GO

/****** Object:  Trigger [core].[trg_UnitGenealogy_OneParent] ******/
CREATE TRIGGER [core].[trg_UnitGenealogy_OneParent] ON [core].[UnitGenealogy]
AFTER INSERT, UPDATE
AS
SET NOCOUNT ON;
IF EXISTS (SELECT 1 FROM core.UnitGenealogy g
           WHERE g.RemovedDt IS NULL AND g.ChildUnitId IN (SELECT ChildUnitId FROM inserted)
           GROUP BY g.ChildUnitId HAVING COUNT(*) > 1)
BEGIN
    ROLLBACK TRAN;
    THROW 50011, 'Unit is already built into another assembly.', 1;
END
GO
ALTER TABLE [core].[UnitGenealogy] ENABLE TRIGGER [trg_UnitGenealogy_OneParent]
GO
```

## TRACE\_prod\_schema\_20260612.sql

[Open the file](inputs/TRACE_prod_schema_20260612.sql) · SQL code, 56 KB

```
USE [TRACE]
GO
/****** Scripted from PGHSQL-TRC01\PROD, database TRACE    Script Date: 6/12/2026 7:48:03 AM ******/
/****** Generate Scripts: schemas, tables, keys, checks, indexes, defaults, extended properties, synonyms ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE SCHEMA [core]
GO
CREATE SCHEMA [eng]
GO
CREATE SCHEMA [field]
GO
CREATE SCHEMA [hr]
GO
CREATE SCHEMA [ops]
GO
CREATE SCHEMA [qa]
GO
CREATE SCHEMA [ref]
GO
CREATE SCHEMA [sec]
GO
CREATE SCHEMA [stg]
GO
/****** Object:  Synonym [hr].[Employee]    Script Date: 6/12/2026 7:48:03 AM ******/
CREATE SYNONYM [hr].[Employee] FOR [HRMASTER].[dbo].[Employee]
GO
/****** Object:  Table [core].[UnitStatusHistory]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[UnitStatusHistory](
	[UnitId] [int] NOT NULL,
	[StatusCd] [varchar](4) NOT NULL,
	[LocationSiteCd] [char](4) NULL,
	[ChangedByUserId] [int] NOT NULL,
	[ChangedDt] [datetime2](3) NOT NULL,
	[SysStartTime] [datetime2](3) NOT NULL,
	[SysEndTime] [datetime2](3) NOT NULL
) ON [PRIMARY]
GO
/****** Object:  Table [core].[BearingUnit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[BearingUnit](
	[UnitId] [int] NOT NULL,
	[BearingClassCd] [varchar](4) NOT NULL,
	[GreaseTypeCd] [varchar](4) NULL,
	[LateralPlayIn] [decimal](6, 4) NOT NULL,
 CONSTRAINT [PK_BearingUnit] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [core].[HeatLot]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[HeatLot](
	[HeatLotId] [int] IDENTITY(1,1) NOT NULL,
	[SupplierId] [int] NOT NULL,
	[HeatNo] [varchar](16) NOT NULL,
	[MaterialSpecCd] [varchar](8) NOT NULL,
	[PourDt] [date] NULL,
	[ReceivedDt] [date] NOT NULL,
	[ReceivedSiteCd] [char](4) NOT NULL,
	[ReceivedByUserId] [int] NOT NULL,
	[CertDocNo] [varchar](24) NULL,
	[LegacyLotId] [int] NULL,
 CONSTRAINT [PK_HeatLot] PRIMARY KEY CLUSTERED 
(
	[HeatLotId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_HeatLot_SupplierHeat] UNIQUE NONCLUSTERED 
(
	[SupplierId] ASC,
	[HeatNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [core].[SensorUnit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[SensorUnit](
	[UnitId] [int] NOT NULL,
	[FirmwareVer] [varchar](12) NOT NULL,
	[RadioId] [varchar](16) NOT NULL,
	[BatteryInstallDt] [date] NULL,
 CONSTRAINT [PK_SensorUnit] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [core].[Unit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[Unit](
	[UnitId] [int] IDENTITY(1,1) NOT NULL,
	[SerialNo] [varchar](20) NOT NULL,
	[PartNo] [varchar](18) NOT NULL,
	[RevCd] [varchar](3) NOT NULL,
	[MfgSiteCd] [char](4) NOT NULL,
	[BuiltDt] [date] NOT NULL,
	[WorkOrderId] [int] NULL,
	[CurrentCustomerId] [int] NOT NULL,
	[CreatedDt] [datetime2](3) NOT NULL,
 CONSTRAINT [PK_Unit] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_Unit_PartSerial] UNIQUE NONCLUSTERED 
(
	[PartNo] ASC,
	[SerialNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [core].[UnitGenealogy]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[UnitGenealogy](
	[ParentUnitId] [int] NOT NULL,
	[ChildUnitId] [int] NOT NULL,
	[AssembledDt] [date] NOT NULL,
	[RemovedDt] [date] NULL,
	[PositionCd] [varchar](4) NULL,
	[AssembledByUserId] [int] NOT NULL,
 CONSTRAINT [PK_UnitGenealogy] PRIMARY KEY CLUSTERED 
(
	[ParentUnitId] ASC,
	[ChildUnitId] ASC,
	[AssembledDt] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [core].[UnitStatus]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[UnitStatus](
	[UnitId] [int] NOT NULL,
	[StatusCd] [varchar](4) NOT NULL,
	[LocationSiteCd] [char](4) NULL,
	[ChangedByUserId] [int] NOT NULL,
	[ChangedDt] [datetime2](3) NOT NULL,
	[SysStartTime] [datetime2](3) GENERATED ALWAYS AS ROW START NOT NULL,
	[SysEndTime] [datetime2](3) GENERATED ALWAYS AS ROW END NOT NULL,
 CONSTRAINT [PK_UnitStatus] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC
) ON [PRIMARY],
	PERIOD FOR SYSTEM_TIME ([SysStartTime], [SysEndTime])
) ON [PRIMARY]
WITH
(
SYSTEM_VERSIONING = ON ( HISTORY_TABLE = [core].[UnitStatusHistory] )
)
GO
/****** Object:  Table [core].[ValveUnit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[ValveUnit](
	[UnitId] [int] NOT NULL,
	[BrakeTypeCd] [varchar](4) NOT NULL,
	[PortionCd] [char](1) NULL,
	[COTSDueDt] [date] NULL,
 CONSTRAINT [PK_ValveUnit] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [core].[WheelsetUnit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[WheelsetUnit](
	[UnitId] [int] NOT NULL,
	[WheelDiaIn] [decimal](6, 3) NOT NULL,
	[BackToBackMm] [decimal](8, 3) NOT NULL,
	[GaugeCd] [varchar](4) NOT NULL,
	[MountPressDt] [date] NOT NULL,
 CONSTRAINT [PK_WheelsetUnit] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[Unit_bak_20240311]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[Unit_bak_20240311](
	[UnitId] [int] NOT NULL,
	[SerialNo] [varchar](20) NOT NULL,
	[PartNo] [varchar](18) NOT NULL,
	[RevCd] [varchar](3) NOT NULL,
	[MfgSiteCd] [char](4) NOT NULL,
	[BuiltDt] [date] NOT NULL,
	[WorkOrderId] [int] NULL,
	[CurrentCustomerId] [int] NOT NULL
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[tmpHeatFix]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[tmpHeatFix](
	[OldHeatNo] [varchar](16) NULL,
	[NewHeatNo] [varchar](16) NULL,
	[SupplierId] [int] NULL
) ON [PRIMARY]
GO
/****** Object:  Table [eng].[BomLine]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [eng].[BomLine](
	[ParentPartNo] [varchar](18) NOT NULL,
	[ParentRevCd] [varchar](3) NOT NULL,
	[LineNo] [smallint] NOT NULL,
	[ChildPartNo] [varchar](18) NOT NULL,
	[QtyPer] [decimal](9, 3) NOT NULL,
	[FindNo] [varchar](6) NULL,
 CONSTRAINT [PK_BomLine] PRIMARY KEY CLUSTERED 
(
	[ParentPartNo] ASC,
	[ParentRevCd] ASC,
	[LineNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [eng].[Part]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [eng].[Part](
	[PartNo] [varchar](18) NOT NULL,
	[PartDesc] [varchar](80) NOT NULL,
	[PartClassCd] [varchar](4) NOT NULL,
	[UomCd] [varchar](3) NOT NULL,
	[SmartInd] [bit] NOT NULL,
	[FamilyId] [int] NULL,
	[DrawingNo] [varchar](20) NULL,
	[LegacyPartNo] [varchar](18) NULL,
	[StatusCd] [varchar](4) NOT NULL,
 CONSTRAINT [PK_Part] PRIMARY KEY CLUSTERED 
(
	[PartNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [eng].[PartProcedure]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [eng].[PartProcedure](
	[PartNo] [varchar](18) NOT NULL,
	[ProcedureNo] [varchar](12) NOT NULL,
	[RevNo] [smallint] NOT NULL,
	[SampleRatePct] [decimal](5, 2) NOT NULL,
 CONSTRAINT [PK_PartProcedure] PRIMARY KEY CLUSTERED 
(
	[PartNo] ASC,
	[ProcedureNo] ASC,
	[RevNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [eng].[PartRevision]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [eng].[PartRevision](
	[PartNo] [varchar](18) NOT NULL,
	[RevCd] [varchar](3) NOT NULL,
	[EffectiveDt] [date] NOT NULL,
	[SupersededDt] [date] NULL,
	[EcoNo] [varchar](12) NULL,
	[ApprovedByUserId] [int] NOT NULL,
 CONSTRAINT [PK_PartRevision] PRIMARY KEY CLUSTERED 
(
	[PartNo] ASC,
	[RevCd] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [eng].[TestCharacteristic]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [eng].[TestCharacteristic](
	[ProcedureNo] [varchar](12) NOT NULL,
	[RevNo] [smallint] NOT NULL,
	[CharSeq] [smallint] NOT NULL,
	[CharName] [varchar](60) NOT NULL,
	[LowerLimit] [decimal](12, 4) NULL,
	[UpperLimit] [decimal](12, 4) NULL,
	[UomCd] [varchar](6) NOT NULL,
 CONSTRAINT [PK_TestCharacteristic] PRIMARY KEY CLUSTERED 
(
	[ProcedureNo] ASC,
	[RevNo] ASC,
	[CharSeq] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [eng].[TestProcedure]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [eng].[TestProcedure](
	[ProcedureNo] [varchar](12) NOT NULL,
	[RevNo] [smallint] NOT NULL,
	[ProcedureTitle] [varchar](80) NOT NULL,
	[EffectiveDt] [date] NOT NULL,
	[RetiredDt] [date] NULL,
	[BenchTypeCd] [varchar](4) NOT NULL,
 CONSTRAINT [PK_TestProcedure] PRIMARY KEY CLUSTERED 
(
	[ProcedureNo] ASC,
	[RevNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[Car]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[Car](
	[CarId] [int] IDENTITY(1,1) NOT NULL,
	[ReportingMark] [varchar](4) NOT NULL,
	[CarNumber] [int] NOT NULL,
	[CarTypeCd] [varchar](4) NOT NULL,
	[OwnerCustomerId] [int] NOT NULL,
	[BuiltYr] [smallint] NULL,
 CONSTRAINT [PK_Car] PRIMARY KEY CLUSTERED 
(
	[CarId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_Car_MarkNumber] UNIQUE NONCLUSTERED 
(
	[ReportingMark] ASC,
	[CarNumber] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[InspectionReport]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[InspectionReport](
	[InspectionReportId] [int] IDENTITY(1,1) NOT NULL,
	[SourceRailroadNm] [varchar](40) NOT NULL,
	[CarInitial] [char](4) NOT NULL,
	[CarNo] [char](6) NOT NULL,
	[InspectedDt] [date] NOT NULL,
	[DefectCd] [varchar](4) NULL,
	[PositionCd] [varchar](4) NULL,
	[RemarkTxt] [varchar](200) NULL,
	[LoadedDt] [datetime2](3) NOT NULL,
 CONSTRAINT [PK_InspectionReport] PRIMARY KEY CLUSTERED 
(
	[InspectionReportId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[Installation]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[Installation](
	[InstallationId] [int] IDENTITY(1,1) NOT NULL,
	[UnitId] [int] NOT NULL,
	[CarId] [int] NOT NULL,
	[PositionCd] [varchar](4) NOT NULL,
	[InstalledDt] [date] NOT NULL,
	[InstalledSiteCd] [char](4) NOT NULL,
	[RemovedDt] [date] NULL,
	[RemovalReasonCd] [varchar](4) NULL,
 CONSTRAINT [PK_Installation] PRIMARY KEY CLUSTERED 
(
	[InstallationId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[ReturnAuth]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[ReturnAuth](
	[ReturnAuthId] [int] IDENTITY(1,1) NOT NULL,
	[RaNo] [varchar](12) NOT NULL,
	[CustomerId] [int] NOT NULL,
	[PartNo] [varchar](18) NULL,
	[SerialNo] [varchar](20) NULL,
	[StatusCd] [varchar](4) NOT NULL,
	[IssuedDt] [date] NOT NULL,
	[ReceivedDt] [date] NULL,
 CONSTRAINT [PK_ReturnAuth] PRIMARY KEY CLUSTERED 
(
	[ReturnAuthId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_ReturnAuth_RaNo] UNIQUE NONCLUSTERED 
(
	[RaNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[ShopVisit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[ShopVisit](
	[ShopVisitId] [int] IDENTITY(1,1) NOT NULL,
	[CarId] [int] NOT NULL,
	[SiteCd] [char](4) NOT NULL,
	[InDt] [date] NOT NULL,
	[OutDt] [date] NULL,
	[InvoiceNo] [varchar](12) NULL,
 CONSTRAINT [PK_ShopVisit] PRIMARY KEY CLUSTERED 
(
	[ShopVisitId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[ShopVisitAction]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[ShopVisitAction](
	[ShopVisitId] [int] NOT NULL,
	[ActionSeq] [smallint] NOT NULL,
	[ActionCd] [varchar](4) NOT NULL,
	[UnitId] [int] NULL,
	[ReplacementUnitId] [int] NOT NULL,
	[LaborHrs] [decimal](5, 2) NULL,
 CONSTRAINT [PK_ShopVisitAction] PRIMARY KEY CLUSTERED 
(
	[ShopVisitId] ASC,
	[ActionSeq] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[WarrantyClaim]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[WarrantyClaim](
	[ClaimId] [int] IDENTITY(1,1) NOT NULL,
	[ClaimNo] [varchar](12) NOT NULL,
	[CustomerId] [int] NOT NULL,
	[UnitId] [int] NOT NULL,
	[ReturnAuthId] [int] NULL,
	[FailureDt] [date] NOT NULL,
	[ReceivedDt] [date] NOT NULL,
	[ClaimAmt] [decimal](10, 2) NOT NULL,
	[StatusCd] [varchar](4) NOT NULL,
 CONSTRAINT [PK_WarrantyClaim] PRIMARY KEY CLUSTERED 
(
	[ClaimId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_WarrantyClaim_ClaimNo] UNIQUE NONCLUSTERED 
(
	[ClaimNo] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_WarrantyClaim_ReturnAuth] UNIQUE NONCLUSTERED 
(
	[ReturnAuthId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[JobLog]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[JobLog](
	[JobLogId] [int] IDENTITY(1,1) NOT NULL,
	[JobNm] [varchar](60) NOT NULL,
	[StartedDt] [datetime2](3) NOT NULL,
	[EndedDt] [datetime2](3) NULL,
	[RowsTouched] [int] NULL,
	[MessageTxt] [varchar](400) NULL,
 CONSTRAINT [PK_JobLog] PRIMARY KEY CLUSTERED 
(
	[JobLogId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[LotConsumption]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[LotConsumption](
	[UnitId] [int] NOT NULL,
	[HeatLotId] [int] NOT NULL,
	[ConsumedDt] [date] NOT NULL,
	[QtyConsumed] [decimal](9, 3) NOT NULL,
	[UomCd] [varchar](3) NOT NULL,
 CONSTRAINT [PK_LotConsumption] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC,
	[HeatLotId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[Shipment]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[Shipment](
	[ShipmentId] [int] IDENTITY(1,1) NOT NULL,
	[ShipmentNo] [varchar](12) NOT NULL,
	[FromSiteCd] [char](4) NOT NULL,
	[CustomerId] [int] NOT NULL,
	[CarrierId] [int] NULL,
	[ShippedDt] [date] NULL,
	[BolNo] [varchar](20) NULL,
 CONSTRAINT [PK_Shipment] PRIMARY KEY CLUSTERED 
(
	[ShipmentId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_Shipment_No] UNIQUE NONCLUSTERED 
(
	[ShipmentNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[ShipmentUnit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[ShipmentUnit](
	[ShipmentId] [int] NOT NULL,
	[UnitId] [int] NOT NULL,
	[CartonNo] [varchar](12) NULL,
 CONSTRAINT [PK_ShipmentUnit] PRIMARY KEY CLUSTERED 
(
	[ShipmentId] ASC,
	[UnitId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[TestReading]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[TestReading](
	[TestRunId] [int] NOT NULL,
	[CharSeq] [smallint] NOT NULL,
	[ReadingVal] [decimal](12, 4) NOT NULL,
	[PassInd] [bit] NOT NULL,
 CONSTRAINT [PK_TestReading] PRIMARY KEY CLUSTERED 
(
	[TestRunId] ASC,
	[CharSeq] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[TestRun]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[TestRun](
	[TestRunId] [int] IDENTITY(1,1) NOT NULL,
	[UnitId] [int] NOT NULL,
	[SiteCd] [char](4) NOT NULL,
	[ProcedureNo] [varchar](12) NOT NULL,
	[RevNo] [smallint] NULL,
	[WorkOrderId] [int] NULL,
	[OpSeq] [smallint] NULL,
	[TesterId] [int] NOT NULL,
	[TestedDt] [datetime2](3) NOT NULL,
	[ResultCd] [char](1) NOT NULL,
 CONSTRAINT [PK_TestRun] PRIMARY KEY CLUSTERED 
(
	[TestRunId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[WorkCenter]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[WorkCenter](
	[WorkCenterId] [int] IDENTITY(1,1) NOT NULL,
	[SiteCd] [char](4) NOT NULL,
	[WorkCenterCd] [varchar](8) NOT NULL,
	[WorkCenterNm] [varchar](50) NOT NULL,
	[ActiveInd] [bit] NOT NULL,
 CONSTRAINT [PK_WorkCenter] PRIMARY KEY CLUSTERED 
(
	[WorkCenterId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_WorkCenter_SiteCode] UNIQUE NONCLUSTERED 
(
	[SiteCd] ASC,
	[WorkCenterCd] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[WorkOrder]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[WorkOrder](
	[WorkOrderId] [int] IDENTITY(1,1) NOT NULL,
	[WorkOrderNo] [varchar](12) NOT NULL,
	[SiteCd] [char](4) NOT NULL,
	[PartNo] [varchar](18) NOT NULL,
	[RevCd] [varchar](3) NOT NULL,
	[OrderQty] [int] NOT NULL,
	[StatusCd] [varchar](4) NOT NULL,
	[ErpSalesOrderNo] [varchar](10) NULL,
	[OpenedDt] [date] NOT NULL,
	[ClosedDt] [date] NULL,
 CONSTRAINT [PK_WorkOrder] PRIMARY KEY CLUSTERED 
(
	[WorkOrderId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_WorkOrder_No] UNIQUE NONCLUSTERED 
(
	[WorkOrderNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[WorkOrderOperation]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[WorkOrderOperation](
	[WorkOrderId] [int] NOT NULL,
	[OpSeq] [smallint] NOT NULL,
	[WorkCenterId] [int] NOT NULL,
	[OpDesc] [varchar](60) NOT NULL,
	[StdMinutes] [decimal](7, 2) NOT NULL,
	[CompletedDt] [datetime2](3) NULL,
 CONSTRAINT [PK_WorkOrderOperation] PRIMARY KEY CLUSTERED 
(
	[WorkOrderId] ASC,
	[OpSeq] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [qa].[Hold]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [qa].[Hold](
	[HoldId] [int] IDENTITY(1,1) NOT NULL,
	[SubjectTypeCd] [char](1) NOT NULL,
	[SubjectId] [int] NOT NULL,
	[ReasonTxt] [varchar](120) NOT NULL,
	[PlacedByUserId] [int] NOT NULL,
	[PlacedDt] [datetime2](3) NOT NULL,
	[ReleasedByUserId] [int] NULL,
	[ReleasedDt] [datetime2](3) NULL,
 CONSTRAINT [PK_Hold] PRIMARY KEY CLUSTERED 
(
	[HoldId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [qa].[NcrAction]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [qa].[NcrAction](
	[NcrId] [int] NOT NULL,
	[ActionSeq] [smallint] NOT NULL,
	[ActionTxt] [varchar](200) NOT NULL,
	[OwnerId] [int] NOT NULL,
	[DueDt] [date] NOT NULL,
	[DoneDt] [date] NULL,
 CONSTRAINT [PK_NcrAction] PRIMARY KEY CLUSTERED 
(
	[NcrId] ASC,
	[ActionSeq] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [qa].[Nonconformance]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [qa].[Nonconformance](
	[NcrId] [int] IDENTITY(1,1) NOT NULL,
	[NcrNo] [varchar](12) NOT NULL,
	[UnitId] [int] NULL,
	[HeatLotId] [int] NULL,
	[FoundSiteCd] [char](4) NOT NULL,

… (the rest is in the original file)
```

## TRACE\_release\_7.4.0\_deploy.sql

[Open the file](inputs/TRACE_release_7.4.0_deploy.sql) · SQL code, 4 KB

```
/* =====================================================================
   TRACE release 7.4.0        Change: CHG0091377
   Target : PGHSQL-TRC01\PROD  database TRACE
   Window : Sat 27 Jun 2026 22:00 - Sun 28 Jun 2026 02:00 ET
   Built by: W. Griffin       Run by: B. Sanders (DBA on call)
   ---------------------------------------------------------------------
   1  longer serial numbers
   2  installs done outside our shops
   3  carrier lookup retired
   4  recalls with more than one heat lot
   5  legacy warranty claims from the old Greensburg system
   6  genealogy backfill, Altoona paper records
   7  odds and ends
   8  drop the old recall column   ** pulled from this window, see bottom **
   ===================================================================== */
USE [TRACE]
GO
SET XACT_ABORT ON
GO

PRINT '1 serial number length'
ALTER TABLE core.Unit ALTER COLUMN SerialNo varchar(30) NOT NULL
GO

PRINT '2 installed site'
ALTER TABLE field.Installation DROP CONSTRAINT FK_Installation_Site
GO
ALTER TABLE field.Installation ALTER COLUMN InstalledSiteCd char(4) NULL
GO
ALTER TABLE field.Installation WITH CHECK ADD CONSTRAINT FK_Installation_Site FOREIGN KEY (InstalledSiteCd) REFERENCES ref.Site (SiteCd)
GO

PRINT '3 carrier'
ALTER TABLE ops.Shipment ADD CarrierNm varchar(60) NULL
GO
UPDATE s SET CarrierNm = c.CarrierNm FROM ops.Shipment s JOIN ref.Carrier c ON c.CarrierId = s.CarrierId
GO
ALTER TABLE ops.Shipment DROP CONSTRAINT FK_Shipment_Carrier
GO
ALTER TABLE ops.Shipment DROP COLUMN CarrierId
GO
DROP TABLE ref.Carrier
GO

PRINT '4 recall heat lots'
CREATE TABLE qa.RecallHeatLot (
    RecallId    int  NOT NULL,
    HeatLotId   int  NOT NULL,
    AddedDt     date NOT NULL,
    WithdrawnDt date NULL,
    CONSTRAINT PK_RecallHeatLot PRIMARY KEY CLUSTERED (RecallId, HeatLotId),
    CONSTRAINT FK_RecallHeatLot_Recall  FOREIGN KEY (RecallId)  REFERENCES qa.Recall (RecallId) ON DELETE CASCADE,
    CONSTRAINT FK_RecallHeatLot_HeatLot FOREIGN KEY (HeatLotId) REFERENCES core.HeatLot (HeatLotId)
)
GO
INSERT qa.RecallHeatLot (RecallId, HeatLotId, AddedDt) SELECT RecallId, HeatLotId, IssuedDt FROM qa.Recall
GO
-- screens write to the new table from 7.4 on and leave this one empty
ALTER TABLE qa.Recall DROP CONSTRAINT FK_Recall_HeatLot
GO
ALTER TABLE qa.Recall ALTER COLUMN HeatLotId int NULL
GO
ALTER TABLE qa.Recall WITH CHECK ADD CONSTRAINT FK_Recall_HeatLot FOREIGN KEY (HeatLotId) REFERENCES core.HeatLot (HeatLotId)
GO

PRINT '5 legacy claims'
-- stg.LegacyClaim was bulk loaded Friday, 118 rows
ALTER TABLE field.WarrantyClaim NOCHECK CONSTRAINT FK_WarrantyClaim_Unit
GO
INSERT field.ReturnAuth (RaNo, CustomerId, StatusCd, IssuedDt)
SELECT 'PH-L' + SUBSTRING(ClaimNo, 3, 8), CustomerId, 'PH', CAST(SYSDATETIME() AS date) FROM stg.LegacyClaim
GO
INSERT field.WarrantyClaim (ClaimNo, CustomerId, UnitId, ReturnAuthId, FailureDt, ReceivedDt, ClaimAmt, StatusCd)
SELECT l.ClaimNo, l.CustomerId, l.OldUnitId, r.ReturnAuthId, l.FailureDt, l.ReceivedDt, l.ClaimAmt, 'P'
FROM   stg.LegacyClaim l JOIN field.ReturnAuth r ON r.RaNo = 'PH-L' + SUBSTRING(l.ClaimNo, 3, 8)
GO
ALTER TABLE field.WarrantyClaim CHECK CONSTRAINT FK_WarrantyClaim_Unit
GO

PRINT '6 genealogy backfill'
DISABLE TRIGGER core.trg_UnitGenealogy_OneParent ON core.UnitGenealogy
GO
INSERT core.UnitGenealogy (ParentUnitId, ChildUnitId, AssembledDt, RemovedDt, PositionCd, AssembledByUserId)
SELECT b.ParentUnitId, b.ChildUnitId, b.AssembledDt, b.RemovedDt, b.PositionCd, 1
FROM   stg.AltoonaGenealogy b
WHERE  NOT EXISTS (SELECT 1 FROM core.UnitGenealogy g WHERE g.ParentUnitId = b.ParentUnitId AND g.ChildUnitId = b.ChildUnitId AND g.AssembledDt = b.AssembledDt)
GO
DROP TABLE stg.AltoonaGenealogy
GO

PRINT '7 odds and ends'
ALTER TABLE eng.Part DROP COLUMN LegacyPartNo
GO
ALTER TABLE field.InspectionReport ADD NcrNo varchar(12) NULL   -- typed in by the field desk when they open an NCR off a report
GO

/* 8  pulled from the window, reports still read it. goes in 7.5
ALTER TABLE qa.Recall DROP CONSTRAINT FK_Recall_HeatLot
GO
ALTER TABLE qa.Recall DROP COLUMN HeatLotId
GO
*/

PRINT '7.4.0 complete'
GO
/* run log
   22:06 start   22:07 step 1   22:09 step 2   22:15 step 3   22:16 step 4
   22:31 step 5  (118 + 118 rows)   22:48 step 6   22:49 step 7
   22:50 complete, app pools restarted, smoke test OK   B.S.
*/
```

## email\_Crystal\_recall\_example.eml

[Open the file](inputs/email_Crystal_recall_example.eml) · email, 2 KB

```
From: Crystal Morales <crystal.morales@brintonrail.com>
To: Randy Williams <randy.williams@brintonrail.com>
Cc: Evelyn Romero <evelyn.romero@brintonrail.com>
Date: Tue, 07 Jul 2026 09:18:00 -0400
Subject: Re: example for the TRACE write-up?

Hi Randy,

Yes please, use RC-2026-004, the valve body porosity one. It's the recall everybody here is living with so people will actually read it.

What I'd ask the database, if I could: which rail cars have metal from the recalled heats on them today, and whose cars are they? By whose I mean who owns the car, not who we sold the part to. Use the July 6 copy as "today". Reporting mark and number for each car, so I can hold it up against the list the shops have been building by hand. If a car is doubtful I want it on the list with a note. I would much rather look at a car we didn't need to than miss one.

And could somebody please show my inspectors how you get from a heat number to a car? Eleven of them, all good with a torch and a gauge, none of them have ever seen a database diagram. If the picture needs a manual they won't look at it.

Thanks!
Crystal

Crystal Morales
Manager, Field Quality
Brinton Rail Technologies, Turtle Creek Works


> On Jul 6, 2026, at 4:55 PM, Randy Williams wrote:
>
> Crystal, we're redoing the TRACE diagrams for the Corliss people and I'd
> like a real example in there. Got a recall you'd want us to use?
```

## email\_Wei\_TRACE\_handover.eml

[Open the file](inputs/email_Wei_TRACE_handover.eml) · email, 2 KB

```
From: Wei Griffin <wei.griffin@brintonrail.com>
To: Randy Williams <randy.williams@brintonrail.com>
Cc: Olga Watkins <olga.watkins@brintonrail.com>
Date: Thu, 02 Jul 2026 16:42:00 -0400
Subject: TRACE brain dump before I head out

Randy,

Here is what is in my head, since I'm on the Salt Lake cutover from Monday and won't be reading mail. Most of this is from memory so look at the scripts if something matters.

- Everything hangs off core.Unit. Valves, wheelsets, bearings and sensors each get a side table for their extra columns, and a unit is one of those or it's none of them (castings, wheels, axles, slack adjusters just sit in Unit).
- Serial numbers start over for each part number. People trip on that every time.
- UnitGenealogy is what's built into what. A component can only be in one assembly at a time, there's a trigger that stops you. When something comes out we fill in RemovedDt, we don't delete.
- Installation works the same way. Open row = on the car now.
- Customer 0 is a real row. It means nobody has it yet.
- Holds can be on a unit, a lot or a shipment. The K ones are kits, we stopped selling those and the kit table went away in 2022.
- Foreign keys: I went through the whole list in 2022 and they were in good shape then.
- All the timestamps are server time, so Eastern.
- Work orders get purged after seven years. Finance wanted that.
- Greensburg got the new mounting press in March 2021 and it feeds us directly. Before that the operators keyed the wheelset readings.
- stg is loading tables. Unit_bak and tmpHeatFix are mine, sorry, nobody reads them. JobLog is for the scheduler.
- FamilyId on Part is a PLM number. We have never had a table for it.
- Inspections come in from the railroads by EDI. We store the car initial and number however they sent it.

Marisol's 2019 drawing is the last one anybody made. It was right when she did it, more or less.

Good luck with it. Beatriz has my desk phone if the building is on fire.

Wei
```
