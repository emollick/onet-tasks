# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Application\_vendor\_statements\_Apr2026.pdf

[Open the file](inputs/Application_vendor_statements_Apr2026.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
NESC application vendor statements, April 2026
Page 1
Application vendor platform statements
Collected January to April 2026 by Nathan Wells, database administration, Ninnescah Education Service Center
Each vendor was asked the same questions: which database versions do you support, do you support PostgreSQL,
will you keep selling a version we can host, and is there anything coming that changes what database we need. The
answers are in the vendors' words, shortened only to remove greetings.
Cornerpost SIS
From: Cornerpost Software, Customer Platform Team. Received: Apr 7, 2026
Release we run
24.4
Databases supported
SQL Server 2019, 2022
PostgreSQL
No. Not on our roadmap.
Hosting
Customer-hosted edition continues with no end date. Cornerpost hosting is optional.
Anything coming
SQL Server 2025 will be certified with release 27.1, expected in the first quarter of 2027. Please
stay on 2019 or 2022 until then. Our plain-language reporting add-on, out this fall, runs in the
Cornerpost cloud and reads from your nightly export. It needs no new database on your side.
PlanBridge IEP
From: PlanBridge, Support Operations. Received: Apr 9, 2026
Release we run
8.4
Databases supported
Release 8: SQL Server 2014, 2016. Release 9: SQL Server 2019, 2022
PostgreSQL
No.
Hosting
Customer-hosted edition continues.
Anything coming
Release 9 has been available since November 2025 at no charge to customers on maintenance.
Release 8 is supported through December 31, 2026. The move from 8.4 to 9 includes a
one-way schema change, and we ask customers to do it outside the IEP renewal season
(February to May).
RouteWise
From: RouteWise Systems, Product Management. Received: Apr 16, 2026
Release we run
11.2
Databases supported
SQL Server 2017, 2019, 2022
PostgreSQL
Under study. No date.
Hosting
Customer-hosted edition continues.
Anything coming
We expect to support SQL Server 2025 during 2027. PostgreSQL has been requested by
several customers. We have made no commitment and would not advise budgeting around it.

--- page 2 of 3 ---
NESC application vendor statements, April 2026
Page 2
FixTrack Work Orders
From: FixTrack, Technical Services. Received: Apr 3, 2026
Release we run
5.2
Databases supported
SQL Server 2016, 2017, 2019, 2022; PostgreSQL 14 to 17
PostgreSQL
Yes, since release 5.0.
Hosting
Customer-hosted edition continues.
Anything coming
About a third of our customer-hosted sites now run on PostgreSQL. A conversion tool ships with
the product. Most sites of your size finish over a weekend.
Papertrail Imaging
From: Papertrail Records, Support Desk. Received: Apr 21, 2026
Release we run
2023.2
Databases supported
SQL Server 2019, 2022
PostgreSQL
No.
Hosting
Customer-hosted edition continues.
Anything coming
No change to database support is planned for 2026 or 2027.
SubLine
From: SubLine Staffing Software, Customer Success. Received: Apr 10, 2026
Release we run
6.8
Databases supported
SQL Server 2019, 2022
PostgreSQL
No.
Hosting
Customer-hosted edition supported through December 31, 2027. After that, SubLine hosting
only.
Anything coming
Customers moving to SubLine hosting keep their history. No database license is needed once
you have moved. Hosting quotes are issued six months before your move date.
Ledgerline K12 Finance
From: Ledgerline, Office of the Product Director. Received: Jan 12, 2026 (customer letter)
Release we run
19.3
Databases supported
Oracle Database 19c
PostgreSQL
No.
Hosting
On-premises edition ends June 30, 2028. After that, Ledgerline Cloud only.
Anything coming
We will support Oracle 19c for on-premises customers until that date and will not certify a later
Oracle release. Migration slots for Ledgerline Cloud are offered by fiscal year. Customers with a
July 1, 2028 start should reserve a slot by June 30, 2027. Subscription pricing will be quoted at
reservation.

--- page 3 of 3 ---
NESC application vendor statements, April 2026
Page 3
TrayCount
From: TrayCount Food Service, Engineering. Received: Apr 2, 2026
Release we run
7.1
Databases supported
Release 7.1: MySQL 8.0. Release 7.3: MySQL 8.0, 8.4
PostgreSQL
No.
Hosting
Customer-hosted edition continues.
Anything coming
Release 7.3 shipped in February 2026 and certifies MySQL 8.4 LTS. It is a free update. Our
meal-count forecasting feature uses machine learning and runs in our cloud. Nothing is installed
at the customer site.
Shelfmark ILS
From: Shelfmark Library Systems, Product Team. Received: Apr 14, 2026
Release we run
14.6
Databases supported
PostgreSQL 14 to 17
PostgreSQL
Already PostgreSQL only.
Hosting
Customer-hosted edition continues.
Anything coming
PostgreSQL 18 will be added in release 15 this winter. The "search by meaning" option in
release 14 stores its vectors in the same PostgreSQL database using the pgvector extension. It
is off unless you turn it on. No separate product is needed.
```

## Database\_Outlook\_2025.docx

[Open the file](inputs/Database_Outlook_2025.docx) · Word document, 61 KB

For the Member Council, meeting of June 12, 2025  
Nathan Wells, database administrator, Ninnescah Education Service Center

#### In brief

Nothing in the database market calls for new money in FY26. Two things need decisions within the coming year: how we handle three products that lose vendor support during 2026, and whether new in-house work should go to managed cloud databases by default. PostgreSQL is growing among agencies like ours, but few of our application vendors support it yet.

#### Ratings

Act: needs money or staff time in the coming fiscal year. Plan: decide in the coming year, spend in the two years after. Watch: no spending, we report back next spring.

| **Trend**                                  | **2025 rating** | **Why**                                                                                              |
|--------------------------------------------|-----------------|------------------------------------------------------------------------------------------------------|
| **Vendor support end dates**               | Plan            | MySQL 8.0, SQL Server 2016 and PostgreSQL 14 all end during 2026.                                    |
| **License prices**                         | Plan            | SQL Server prices rise every year. Half of the agencies that reported a 2024 renewal saw 7% or more. |
| **Managed cloud databases**                | Plan            | Adoption is climbing. We have one small database there and like it.                                  |
| **PostgreSQL and other open source**       | Watch           | More agencies run it each survey. Our vendors decide most of this for us.                            |
| **Vendors hosting their own applications** | Watch           | Common elsewhere. None of our vendors has set a date.                                                |
| **AI and vector search**                   | Watch           | Very early. No district has asked for it.                                                            |

#### What other agencies are doing

The latest figures are still from the 2024 RETX survey (129 agencies, against 111 in 2022). Nearly every agency runs SQL Server. The share with at least one PostgreSQL database went from 31% to 47%. The share using a managed cloud database went from 24% to 41%.

(picture)

*Share of agencies with at least one production database of each kind. RETX survey, all sizes.*

Having one PostgreSQL database is not the same as leaving SQL Server. PostgreSQL was 11% of all production databases in 2024, up from 6%.

#### What it means here

We run 31 production databases, and 20 of them are SQL Server. Most sit under applications we buy, so we run what the vendor supports. The open question is the handful of systems our own developers built, above all the Longview assessment warehouse, which uses the costly Enterprise edition.

SQL Server 2016 stops getting fixes on July 14, 2026, and MySQL 8.0 in April 2026. Both dates fall before FY27 is two weeks old. We will ask the vendors for their upgrade paths this fall.

#### What we will report next year

- Results of the 2026 RETX survey.

- Written platform statements from each application vendor.

- How much of the license increase is price and how much is our own growth.

- Whether anyone is moving back from the cloud.

## Database\_cost\_FY22-FY27.xlsx

[Open the file](inputs/Database_cost_FY22-FY27.xlsx) · Excel workbook, 11 KB

**Sheet: By year**

| Database license, support and hosting cost |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Ninnescah Education Service Center, Business Services. Fiscal year runs July 1 to June 30. FY27 is the renewal quote, not yet approved. |   |   |   |   |   |   |   |   |
| Fiscal year | Line | Unit | Quantity | Unit price | Amount | Vendor | PO or quote | Note |
| FY22 | SQL Server Standard, core subscription | 2-core pack, 1 yr | 42 | 980 | 41160 | Plains Public Software Consortium | PO 21-1104 |   |
| FY22 | SQL Server Enterprise, core subscription | 2-core pack, 1 yr | 12 | 3760 | 45120 | Plains Public Software Consortium | PO 21-1104 |   |
| FY22 | Oracle Database SE2, annual support | processor, 1 yr | 2 | 3850 | 7700 | Oracle America | PO 21-1109 |   |
| FY23 | SQL Server Standard, core subscription | 2-core pack, 1 yr | 42 | 1030 | 43260 | Plains Public Software Consortium | PO 22-1141 |   |
| FY23 | SQL Server Enterprise, core subscription | 2-core pack, 1 yr | 12 | 3950 | 47400 | Plains Public Software Consortium | PO 22-1141 |   |
| FY23 | Oracle Database SE2, annual support | processor, 1 yr | 2 | 4004 | 8008 | Oracle America | PO 22-1146 |   |
| FY24 | SQL Server Standard, core subscription | 2-core pack, 1 yr | 50 | 1133 | 56650 | Plains Public Software Consortium | PO 23-1178 | SISP05, ENRP01 and SUBP01 added |
| FY24 | SQL Server Enterprise, core subscription | 2-core pack, 1 yr | 16 | 4345 | 69520 | Plains Public Software Consortium | PO 23-1178 | Warehouse query server grown from 8 to 16 cores |
| FY24 | Oracle Database SE2, annual support | processor, 1 yr | 2 | 4324 | 8648 | Oracle America | PO 23-1183 |   |
| FY24 | Open-source database support, 24x5 | flat, 1 yr | 1 | 9600 | 9600 | Tallgrass Open Systems | PO 23-1189 | Covers PostgreSQL, MySQL and MariaDB |
| FY24 | Azure databases and database VM | flat, 1 yr | 1 | 3140 | 3140 | Microsoft Azure via consortium | usage | Part year |
| FY25 | SQL Server Standard, core subscription | 2-core pack, 1 yr | 50 | 1215 | 60750 | Plains Public Software Consortium | PO 24-1215 | SISP06 took over the packs from retired SISP00 |
| FY25 | SQL Server Enterprise, core subscription | 2-core pack, 1 yr | 16 | 4660 | 74560 | Plains Public Software Consortium | PO 24-1215 |   |
| FY25 | Oracle Database SE2, annual support | processor, 1 yr | 2 | 4670 | 9340 | Oracle America | PO 24-1220 |   |
| FY25 | Open-source database support, 24x5 | flat, 1 yr | 1 | 9600 | 9600 | Tallgrass Open Systems | PO 24-1226 |   |
| FY25 | Azure databases and database VM | flat, 1 yr | 1 | 6870 | 6870 | Microsoft Azure via consortium | usage |   |
| FY26 | SQL Server Standard, core subscription | 2-core pack, 1 yr | 50 | 1310 | 65500 | Plains Public Software Consortium | PO 25-1252 |   |
| FY26 | SQL Server Enterprise, core subscription | 2-core pack, 1 yr | 16 | 5020 | 80320 | Plains Public Software Consortium | PO 25-1252 |   |
| FY26 | Oracle Database SE2, annual support | processor, 1 yr | 2 | 5044 | 10088 | Oracle America | PO 25-1257 |   |
| FY26 | Open-source database support, 24x5 | flat, 1 yr | 1 | 10200 | 10200 | Tallgrass Open Systems | PO 25-1263 |   |
| FY26 | Azure databases and database VM | flat, 1 yr | 1 | 7420 | 7420 | Microsoft Azure via consortium | usage | Actual through April, last two months estimated |
| FY27 | SQL Server Standard, core subscription | 2-core pack, 1 yr | 50 | 1415 | 70750 | Plains Public Software Consortium | Q-88414 |   |
| FY27 | SQL Server Enterprise, core subscription | 2-core pack, 1 yr | 16 | 5420 | 86720 | Plains Public Software Consortium | Q-88414 |   |
| FY27 | Oracle Database SE2, annual support | processor, 1 yr | 2 | 5447 | 10894 | Oracle America | Q-88419 |   |
| FY27 | Open-source database support, 24x5 | flat, 1 yr | 1 | 10500 | 10500 | Tallgrass Open Systems | Q-88425 |   |
| FY27 | Azure databases and database VM | flat, 1 yr | 1 | 7900 | 7900 | Microsoft Azure via consortium | estimate | Estimate, usage based |

**Sheet: Summary**

| Amount by fiscal year |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Line | FY22 | FY23 | FY24 | FY25 | FY26 | FY27 quote |
| SQL Server Standard, core subscription | 41160 | 43260 | 56650 | 60750 | 65500 | 70750 |
| SQL Server Enterprise, core subscription | 45120 | 47400 | 69520 | 74560 | 80320 | 86720 |
| Oracle Database SE2, annual support | 7700 | 8008 | 8648 | 9340 | 10088 | 10894 |
| Open-source database support, 24x5 | 0 | 0 | 9600 | 9600 | 10200 | 10500 |
| Azure databases and database VM | 0 | 0 | 3140 | 6870 | 7420 | 7900 |
| SQL Server and Oracle | 93980 | 98668 | 134818 | 144650 | 155908 | 168364 |
| All database lines | 93980 | 98668 | 147558 | 161120 | 173528 | 186764 |
| Prices are the consortium education rates. Staff time, servers and storage are not in this file. |   |   |   |   |   |   |
| Prepared by Bernice Nakamura, Business Services, May 6, 2026. |   |   |   |   |   |   |

## Database\_industry\_notes\_2025-26.docx

[Open the file](inputs/Database_industry_notes_2025-26.docx) · Word document, 38 KB

Kept by Scott Rogers, database administration, Ninnescah Education Service Center. Last updated May 4, 2026. These are our own short notes on vendor announcements and published surveys.

#### 1. Vendor support end dates

From the vendors' published lifecycle pages. "Final" is the last date for free or already-paid security fixes.

| **Product**             | **Released** | **Mainstream / premier ends** | **Final**    | **Note**                                                         |
|-------------------------|--------------|-------------------------------|--------------|------------------------------------------------------------------|
| **SQL Server 2016**     | Jun 2016     | Jul 13, 2021                  | Jul 14, 2026 | Extended Security Updates sold separately for up to 3 more years |
| **SQL Server 2017**     | Sep 2017     | Oct 11, 2022                  | Oct 12, 2027 |                                                                  |
| **SQL Server 2019**     | Nov 2019     | Feb 28, 2025                  | Jan 8, 2030  |                                                                  |
| **SQL Server 2022**     | Nov 2022     | Jan 11, 2028                  | Jan 11, 2033 |                                                                  |
| **SQL Server 2025**     | Nov 2025     | Jan 6, 2031                   | Jan 6, 2036  |                                                                  |
| **Oracle Database 19c** | 2019         | Dec 31, 2029                  | Dec 31, 2032 | Extended support is an added fee                                 |
| **MySQL 8.0**           | Apr 2018     |                               | Apr 2026     | Passed                                                           |
| **MySQL 8.4 LTS**       | Apr 2024     | Apr 2029                      | Apr 2032     |                                                                  |
| **MariaDB 10.6**        | Jul 2021     |                               | Jul 6, 2026  |                                                                  |
| **MariaDB 11.4**        | May 2024     |                               | May 2029     |                                                                  |
| **PostgreSQL 14**       | Sep 2021     |                               | Nov 12, 2026 | Community supports each major release for 5 years                |
| **PostgreSQL 16**       | Sep 2023     |                               | Nov 9, 2028  |                                                                  |
| **PostgreSQL 17**       | Sep 2024     |                               | Nov 8, 2029  |                                                                  |
| **PostgreSQL 18**       | Sep 2025     |                               | Nov 14, 2030 |                                                                  |

#### 2. Announcements and published surveys

**Mar 2024 to May 2025. Redis license.** Redis dropped its open-source license in March 2024. The Linux Foundation started the Valkey fork within days and the big cloud providers backed it. In May 2025 Redis 8 added an AGPL option. We do not run Redis. Worth remembering that "open source" owned by one company can change terms. PostgreSQL has no single owner.

**May 14, 2025. Databricks to buy Neon.** About \$1 billion for a managed PostgreSQL company.

**Jun 2, 2025. Snowflake to buy Crunchy Data.** Second PostgreSQL purchase by a large analytics vendor in three weeks.

**Jul 2025. Stack Overflow Developer Survey 2025.** PostgreSQL used by 55.6% of those answering, up from 48.7% the year before. MySQL 40.5%, SQL Server 30.1%. These are developers worldwide in all industries, self-selected, and they can tick more than one.

**Sep 25, 2025. PostgreSQL 18 released.** New asynchronous I/O, easier major-version upgrades because planner statistics are kept. Vector search is still the pgvector extension, not core.

**Oct 14, 2025. Oracle AI Database 26ai.** Replaces 23ai as the name of the current long-term release. AI vector search is included at no extra charge. 19c stays supported, see the table.

**Nov 18, 2025. SQL Server 2025 released.** Vector data type and embedding functions built in, some pieces still preview. Standard edition limit raised to 32 cores and 256 GB buffer pool (2016 through 2022 Standard: 24 cores, 128 GB). Resource Governor now in Standard. Web edition dropped.

**Jan 12, 2026. Ledgerline customer letter.** On-premises K12 Finance ends June 30, 2028. Full text is with the application vendor statements.

**Apr 14, 2026. RETX survey.** 2026 file released. We answered as R-117. Our answers match the inventory as of March 1.

**Apr 30, 2026. MySQL 8.0.** Out of support. Four of our production instances are still on it. Tallgrass will answer questions on 8.0 but cannot supply fixes.

#### 3. Our renewal terms

SQL Server core subscription: one-year terms through the consortium, renewed each July 1. Pack counts and editions can be lowered at renewal with 30 days' notice, not mid-year. The subscription covers any version still in support, including SQL Server 2025. It does not include Extended Security Updates.

Oracle support: annual, renewed each July 1. Tallgrass open-source support: annual, flat fee, any number of instances.

## NESC\_database\_inventory\_2026-04-30.xlsx

[Open the file](inputs/NESC_database_inventory_2026-04-30.xlsx) · Excel workbook, 11 KB

**Sheet: Instances**

| Ninnescah Education Service Center: database inventory |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Export of April 30, 2026. Data GB is allocated data files, not backups. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Instance | Env | Status | Engine | Version | Edition | Cores | RAM GB | Data GB | Location | Application | App source | Department | Districts using | In service | Notes |
| SISP01 | PROD | Active | SQL Server | 2019 CU32 (15.0.4430.1) | Standard | 8 | 96 | 612 | Wichita DC | Cornerpost SIS | Vendor: Cornerpost Software | Student Information | 9 | 2021 |   |
| SISP02 | PROD | Active | SQL Server | 2019 CU32 (15.0.4430.1) | Standard | 8 | 96 | 548 | Wichita DC | Cornerpost SIS | Vendor: Cornerpost Software | Student Information | 8 | 2021 |   |
| SISP03 | PROD | Active | SQL Server | 2019 CU32 (15.0.4430.1) | Standard | 8 | 96 | 577 | Wichita DC | Cornerpost SIS | Vendor: Cornerpost Software | Student Information | 7 | 2021 |   |
| SISP04 | PROD | Active | SQL Server | 2019 CU32 (15.0.4430.1) | Standard | 8 | 96 | 431 | Wichita DC | Cornerpost SIS | Vendor: Cornerpost Software | Student Information | 5 | 2021 |   |
| SISP05 | PROD | Active | SQL Server | 2022 (16.0.4215.2) | Standard | 8 | 96 | 389 | Wichita DC | Cornerpost SIS | Vendor: Cornerpost Software | Student Information | 3 | 2024 | Added for districts that joined in FY24-FY25 |
| SISP06 | PROD | Active | SQL Server | 2022 (16.0.4215.2) | Standard | 8 | 96 | 274 | Wichita DC | Cornerpost SIS | Vendor: Cornerpost Software | Student Information | 2 | 2024 |   |
| SISRPT1 | PROD | Active | SQL Server | 2019 CU32 (15.0.4430.1) | Standard | 8 | 128 | 1340 | Wichita DC | Cornerpost SIS | Vendor: Cornerpost Software | Student Information | 34 | 2021 | Reporting copy, refreshed nightly |
| IEPP01 | PROD | Active | SQL Server | 2016 SP3 (13.0.6460.7) | Standard | 4 | 48 | 188 | Wichita DC | PlanBridge IEP | Vendor: PlanBridge | Special Education | 17 | 2017 | App at release 8.4 |
| IEPP02 | PROD | Active | SQL Server | 2016 SP3 (13.0.6460.7) | Standard | 4 | 48 | 171 | Wichita DC | PlanBridge IEP | Vendor: PlanBridge | Special Education | 14 | 2017 | App at release 8.4 |
| RTEP01 | PROD | Active | SQL Server | 2017 CU31 (14.0.3495.9) | Standard | 4 | 32 | 96 | Wichita DC | RouteWise | Vendor: RouteWise Systems | Transportation | 12 | 2019 |   |
| RTEP02 | PROD | Active | SQL Server | 2017 CU31 (14.0.3495.9) | Standard | 4 | 32 | 83 | Wichita DC | RouteWise | Vendor: RouteWise Systems | Transportation | 10 | 2019 |   |
| FIXP01 | PROD | Active | SQL Server | 2016 SP3 (13.0.6460.7) | Standard | 4 | 24 | 41 | Wichita DC | FixTrack Work Orders | Vendor: FixTrack | Facilities | 21 | 2018 | App at release 5.2 |
| LVWP01 | PROD | Active | SQL Server | 2016 SP3 (13.0.6460.7) | Enterprise | 16 | 192 | 2870 | Wichita DC | Longview assessment warehouse | In-house | Data &amp; Assessment | 34 | 2017 | Load and history. Ent bought for memory over the 2016 Std cap; columnstore and partitioning in use, no other Ent-only features |
| LVWP02 | PROD | Active | SQL Server | 2016 SP3 (13.0.6460.7) | Enterprise | 16 | 192 | 1960 | Wichita DC | Longview assessment warehouse | In-house | Data &amp; Assessment | 34 | 2017 | Query side, dashboards. Same build as LVWP01 |
| HUBP01 | PROD | Active | SQL Server | 2019 CU32 (15.0.4430.1) | Standard | 8 | 64 | 322 | Wichita DC | State Reporting Hub | In-house | Data &amp; Assessment | 34 | 2022 | State submissions. \~140 T-SQL procs |
| ENRP01 | PROD | Active | SQL Server | 2022 (16.0.4215.2) | Standard | 4 | 32 | 77 | Wichita DC | Enrollment &amp; parent forms | In-house | Student Information | 26 | 2023 |   |
| HLPP01 | PROD | Active | SQL Server | 2016 SP3 (13.0.6460.7) | Standard | 4 | 24 | 38 | Wichita DC | Service desk | In-house | Technology | 34 | 2018 | Built by us, small schema |
| IMGP01 | PROD | Active | SQL Server | 2019 CU32 (15.0.4430.1) | Standard | 4 | 48 | 904 | Wichita DC | Papertrail Imaging | Vendor: Papertrail Records | Business Services | 19 | 2020 | Images on file share, index only in DB |
| SUBP01 | PROD | Active | SQL Server | 2022 (16.0.4215.2) | Standard | 4 | 32 | 52 | Azure VM | SubLine | Vendor: SubLine Staffing Software | Human Resources | 23 | 2024 | License brought to Azure |
| pdreg-sql | PROD | Active | Azure SQL Database | managed service | GP serverless |   |   | 12 | Azure managed | Training registration | In-house | Professional Learning | 34 | 2024 | Billed by vCore-second |
| FINP01 | PROD | Active | Oracle | 19c (19.28) | SE2 | 8 | 96 | 740 | Wichita DC | Ledgerline K12 Finance | Vendor: Ledgerline | Business Services | 18 | 2019 | 1 socket |
| FINP02 | PROD | Active | Oracle | 19c (19.28) | SE2 | 8 | 96 | 655 | Wichita DC | Ledgerline K12 Finance | Vendor: Ledgerline | Business Services | 16 | 2019 | 1 socket |
| TRAP01 | PROD | Active | MySQL | 8.0.44 | Community | 4 | 32 | 118 | Wichita DC | TrayCount | Vendor: TrayCount Food Service | Nutrition Services | 13 | 2020 | App at release 7.1 |
| TRAP02 | PROD | Active | MySQL | 8.0.44 | Community | 4 | 32 | 104 | Wichita DC | TrayCount | Vendor: TrayCount Food Service | Nutrition Services | 11 | 2020 | App at release 7.1 |
| TRAP03 | PROD | Active | MySQL | 8.0.44 | Community | 4 | 32 | 87 | Wichita DC | TrayCount | Vendor: TrayCount Food Service | Nutrition Services | 7 | 2021 | App at release 7.1 |
| WEBP01 | PROD | Active | MySQL | 8.0.44 | Community | 4 | 16 | 29 | Wichita DC | District website CMS | In-house | Communications | 22 | 2020 |   |
| MONP01 | PROD | Active | MariaDB | 10.6.23 | Community | 4 | 16 | 61 | Wichita DC | Zabbix monitoring | In-house | Technology | 0 | 2022 | Internal use |
| ILSP01 | PROD | Active | PostgreSQL | 14.20 | Community | 4 | 32 | 143 | Wichita DC | Shelfmark ILS | Vendor: Shelfmark Library Systems | Library Services | 15 | 2022 |   |
| ILSP02 | PROD | Active | PostgreSQL | 14.20 | Community | 4 | 32 | 126 | Wichita DC | Shelfmark ILS | Vendor: Shelfmark Library Systems | Library Services | 12 | 2022 |   |
| APIP01 | PROD | Active | PostgreSQL | 16.11 | Community | 4 | 32 | 88 | Wichita DC | District data API | In-house | Technology | 31 | 2024 |   |
| roster-pg | PROD | Active | PostgreSQL | 16.11 | Flexible Server | 4 | 16 | 34 | Azure managed | Rostering sync | In-house | Technology | 29 | 2025 | Provider patches minor versions |
| SIST01 | TEST | Active | SQL Server | 2019 CU32 (15.0.4430.1) | Developer | 4 | 32 | 410 | Wichita DC | Cornerpost SIS | Vendor: Cornerpost Software | Student Information | 0 | 2021 |   |
| SIST02 | TEST | Active | SQL Server | 2022 (16.0.4215.2) | Developer | 4 | 32 | 280 | Wichita DC | Cornerpost SIS | Vendor: Cornerpost Software | Student Information | 0 | 2024 |   |
| SISTRN | TEST | Active | SQL Server | 2019 CU32 (15.0.4430.1) | Developer | 4 | 24 | 120 | Wichita DC | Cornerpost SIS | Vendor: Cornerpost Software | Student Information | 0 | 2021 | Training copy, reset each Aug |
| IEPT01 | TEST | Active | SQL Server | 2016 SP3 (13.0.6460.7) | Developer | 2 | 16 | 90 | Wichita DC | PlanBridge IEP | Vendor: PlanBridge | Special Education | 0 | 2017 |   |
| RTET01 | TEST | Active | SQL Server | 2017 CU31 (14.0.3495.9) | Developer | 2 | 16 | 60 | Wichita DC | RouteWise | Vendor: RouteWise Systems | Transportation | 0 | 2019 |   |
| LVWT01 | TEST | Active | SQL Server | 2016 SP3 (13.0.6460.7) | Developer | 8 | 64 | 900 | Wichita DC | Longview assessment warehouse | In-house | Data &amp; Assessment | 0 | 2017 |   |
| HUBT01 | TEST | Active | SQL Server | 2019 CU32 (15.0.4430.1) | Developer | 4 | 32 | 150 | Wichita DC | State Reporting Hub | In-house | Data &amp; Assessment | 0 | 2022 |   |
| FINT01 | TEST | Active | Oracle | 19c (19.28) | SE2 | 4 | 48 | 700 | Wichita DC | Ledgerline K12 Finance | Vendor: Ledgerline | Business Services | 0 | 2019 | Covered by FINP01 license, same host |
| TRAT01 | TEST | Active | MySQL | 8.0.44 | Community | 2 | 8 | 40 | Wichita DC | TrayCount | Vendor: TrayCount Food Service | Nutrition Services | 0 | 2020 |   |
| ILST01 | TEST | Active | PostgreSQL | 14.20 | Community | 2 | 8 | 60 | Wichita DC | Shelfmark ILS | Vendor: Shelfmark Library Systems | Library Services | 0 | 2022 |   |
| APIT01 | TEST | Active | PostgreSQL | 16.11 | Community | 2 | 8 | 20 | Wichita DC | District data API | In-house | Technology | 0 | 2024 |   |
| SISP00 | PROD | Retired | SQL Server | 2016 SP3 (13.0.6460.7) | Standard | 8 | 64 | 498 | Wichita DC | Cornerpost SIS | Vendor: Cornerpost Software | Student Information | 0 | 2017 | Retired 8/2024, VM deleted, row kept for records schedule |
| GRNP01 | PROD | Retired | MySQL | 8.0.44 | Community | 2 | 8 | 17 | Wichita DC | District website CMS | In-house | Communications | 0 | 2016 | Old grants site. Retired 1/2025 |

**Sheet: Read me**

- SQL Server core licenses cover active production only. Test and training run Developer edition.
- Cores are licensed cores on the VM (minimum 4 per VM).
- Standby copies: every Wichita production VM is replicated to the leased room in Hutchinson. Those copies are not listed.
- App source "In-house" means our own developers own the code or the configuration, so the engine is our choice.
- Districts using: number of member districts with live data in that instance. NESC serves 34 member districts.
- roster-pg and pdreg-sql are paid through the Azure bill, not the core agreement.
- Kept by Scott Rogers, database administration.

## RETX\_Data\_Platforms\_Survey\_2022-2026.xlsx

[Open the file](inputs/RETX_Data_Platforms_Survey_2022-2026.xlsx) · Excel workbook, 41 KB

**Sheet: About**

| Regional Education Technology Exchange (RETX) |   |   |   |
|---|---|---|---|
| Data Platforms Survey, 2022 / 2024 / 2026: member response file |   |   |   |
| Release 1.0, April 14, 2026 |   |   |   |
| What this is |   |   |   |
| Every second spring RETX asks regional education service agencies what databases they run for their member school districts. Agencies that answer get this anonymized response file. One row is one agency in one survey year. |   |   |   |
| Fieldwork: Feb 7 to Mar 18, 2022; Feb 5 to Mar 15, 2024; Feb 9 to Mar 20, 2026. |   |   |   |
| Counts are production database instances only, as of March 1 of the survey year. Test, training and standby copies are left out. Databases inside a product the vendor hosts are not counted either. |   |   |   |
| The same agency keeps the same resp\_id from year to year. Not every agency answers every year, and the mix of sizes shifts a little, so RETX suggests checking year-to-year changes against the agencies that answered all three. |   |   |   |
| Results are unweighted. Blank means the question was skipped or was not asked that year (see Codebook). |   |   |   |
| Your agency is R-117. |   |   |   |
| Questions about the file: Otis Romero, RETX survey coordinator. |   |   |   |
| Responses | 2022 | 2024 | 2026 |
| Band A, under 15 districts | 39 | 46 | 48 |
| Band B, 15 to 39 districts | 42 | 45 | 56 |
| Band C, 40 or more districts | 30 | 38 | 44 |
| All | 111 | 129 | 148 |
| Answered all three years | 80 |   |   |

**Sheet: Codebook**

| Column | Question or meaning | Values | Asked in |
|---|---|---|---|
| resp\_id | Agency identifier, the same in every survey year | R-nnn | All |
| wave | Survey year | 2022, 2024, 2026 | All |
| state | State | Two-letter code | All |
| size\_band | Size by member districts served | A under 15; B 15 to 39; C 40 or more | All |
| districts\_served | Member districts served | Number | All |
| prod\_instances | Total production database instances | Number; equals the sum of the n\_ columns | All |
| n\_sqlserver | Microsoft SQL Server, including Azure SQL | Number | All |
| n\_oracle | Oracle Database, any edition | Number | All |
| n\_mysql\_mariadb | MySQL or MariaDB, any edition or service | Number | All |
| n\_postgresql | PostgreSQL, including managed services and forks | Number | All |
| n\_other | Any other engine | Number | All |
| loc\_own\_dc | Instances in the agency's own or a leased data center | Number; the three loc\_ columns sum to prod\_instances | All |
| loc\_cloud\_vm | Instances on virtual machines in a public cloud | Number | All |
| loc\_cloud\_managed | Instances on a cloud provider's managed database service | Number | All |
| apps\_to\_saas\_24m | Applications moved to the application vendor's own hosting in the past 24 months | Number | All |
| moved\_back\_24m | Moved any database from a public cloud back to own data center in the past 24 months | Yes, No | 2024, 2026 |
| plan\_managed\_24m | Plan to start or expand use of managed cloud databases in the next 24 months | Yes, No, DK (don't know) | All |
| plan\_replace\_commercial\_24m | Plan to replace at least one SQL Server or Oracle database with an open-source engine in the next 24 months | Yes, No, DK | All |
| dba\_fte | Full-time-equivalent staff doing database administration | Number, quarter steps | All |
| vacancy\_90d | Had a database job open for more than 90 days in the past 24 months | Yes, No | All |
| renewal\_change\_pct | Like-for-like price change at the most recent SQL Server or Oracle renewal | Percent; blank if neither is used | All |
| vector\_use | Use of vector search or embeddings with agency data | No, Pilot, Production | 2024, 2026 |
| vector\_where | If Pilot or Production, where the vectors are kept | Existing DB; App vendor; Separate product | 2024, 2026 |

**Sheet: Responses**

| resp\_id | wave | state | size\_band | districts\_served | prod\_instances | n\_sqlserver | n\_oracle | n\_mysql\_mariadb | n\_postgresql | n\_other | loc\_own\_dc | loc\_cloud\_vm | loc\_cloud\_managed | apps\_to\_saas\_24m | moved\_back\_24m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-101 | 2022 | OK | B | 19 | 18 | 17 | 1 | 0 | 0 | 0 | 18 | 0 | 0 | 0 |   |
| R-106 | 2022 | OH | C | 44 | 60 | 48 | 0 | 7 | 5 | 0 | 51 | 9 | 0 | 0 |   |
| R-107 | 2022 | TX | B | 32 | 13 | 12 | 0 | 1 | 0 | 0 | 11 | 2 | 0 | 0 |   |
| R-110 | 2022 | WA | B | 27 | 23 | 23 | 0 | 0 | 0 | 0 | 14 | 2 | 7 | 1 |   |
| R-111 | 2022 | SD | B | 28 | 34 | 24 | 0 | 7 | 3 | 0 | 34 | 0 | 0 | 0 |   |
| R-114 | 2022 | MO | A | 8 | 11 | 8 | 0 | 2 | 1 | 0 | 11 | 0 | 0 | 1 |   |
| R-116 | 2022 | AR | B | 19 | 18 | 15 | 3 | 0 | 0 | 0 | 18 | 0 | 0 | 2 |   |
| R-117 | 2022 | KS | B | 34 | 23 | 16 | 2 | 5 | 0 | 0 | 23 | 0 | 0 | 0 |   |
| R-119 | 2022 | CO | A | 8 | 13 | 7 | 2 | 1 | 3 | 0 | 13 | 0 | 0 | 1 |   |
| R-121 | 2022 | MN | B | 26 | 17 | 11 | 0 | 0 | 3 | 3 | 12 | 0 | 5 | 0 |   |
| R-122 | 2022 | KS | B | 17 | 33 | 22 | 0 | 6 | 5 | 0 | 18 | 7 | 8 | 0 |   |
| R-125 | 2022 | WA | B | 24 | 17 | 17 | 0 | 0 | 0 | 0 | 17 | 0 | 0 | 0 |   |
| R-126 | 2022 | IL | C | 71 | 42 | 40 | 2 | 0 | 0 | 0 | 38 | 4 | 0 | 1 |   |
| R-127 | 2022 | OH | B | 33 | 25 | 18 | 0 | 5 | 0 | 2 | 25 | 0 | 0 | 0 |   |
| R-128 | 2022 | IA | C | 77 | 57 | 46 | 4 | 7 | 0 | 0 | 57 | 0 | 0 | 0 |   |
| R-131 | 2022 | MO | A | 10 | 5 | 5 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 1 |   |
| R-132 | 2022 | MI | A | 8 | 7 | 6 | 0 | 1 | 0 | 0 | 5 | 0 | 2 | 2 |   |
| R-134 | 2022 | WI | C | 88 | 29 | 28 | 0 | 0 | 0 | 1 | 21 | 8 | 0 | 0 |   |
| R-137 | 2022 | MO | C | 69 | 67 | 47 | 6 | 3 | 9 | 2 | 67 | 0 | 0 | 1 |   |
| R-140 | 2022 | MN | B | 32 | 23 | 15 | 0 | 5 | 3 | 0 | 23 | 0 | 0 | 1 |   |
| R-143 | 2022 | PA | A | 5 | 5 | 4 | 0 | 1 | 0 | 0 |   |   |   | 2 |   |
| R-145 | 2022 | IL | A | 11 | 5 | 4 | 0 | 0 | 1 | 0 | 4 | 1 | 0 | 1 |   |
| R-146 | 2022 | KS | B | 16 | 13 | 8 | 0 | 3 | 0 | 2 | 10 | 0 | 3 | 0 |   |
| R-148 | 2022 | NY | C | 83 | 47 | 46 | 1 | 0 | 0 | 0 | 47 | 0 | 0 | 0 |   |
| R-161 | 2022 | MN | A | 7 | 10 | 7 | 2 | 1 | 0 | 0 |   |   |   | 0 |   |
| R-162 | 2022 | WV | B | 27 | 24 | 16 | 3 | 3 | 0 | 2 | 22 | 2 | 0 | 1 |   |
| R-169 | 2022 | OR | C | 91 | 61 | 54 | 7 | 0 | 0 | 0 | 52 | 9 | 0 | 0 |   |
| R-175 | 2022 | IN | B | 23 | 20 | 15 | 0 | 2 | 0 | 3 | 20 | 0 | 0 | 2 |   |
| R-182 | 2022 | WV | A | 11 | 8 | 5 | 0 | 0 | 1 | 2 | 7 | 0 | 1 | 1 |   |
| R-189 | 2022 | OR | B | 17 | 12 | 10 | 0 | 2 | 0 | 0 | 12 | 0 | 0 | 1 |   |
| R-190 | 2022 | PA | A | 10 | 10 | 8 | 0 | 0 | 2 | 0 | 10 | 0 | 0 | 1 |   |
| R-194 | 2022 | CO | A | 14 | 4 | 3 | 0 | 1 | 0 | 0 | 3 | 1 | 0 | 1 |   |
| R-196 | 2022 | OH | A | 14 | 8 | 7 | 0 | 1 | 0 | 0 | 8 | 0 | 0 | 1 |   |
| R-198 | 2022 | IN | A | 10 | 6 | 5 | 0 | 1 | 0 | 0 | 6 | 0 | 0 | 0 |   |
| R-199 | 2022 | WV | A | 6 | 2 | 0 | 0 | 1 | 0 | 1 | 2 | 0 | 0 | 2 |   |
| R-202 | 2022 | CO | C | 86 | 39 | 27 | 4 | 2 | 6 | 0 | 35 | 0 | 4 | 0 |   |
| R-204 | 2022 | ND | C | 50 | 57 | 57 | 0 | 0 | 0 | 0 | 49 | 0 | 8 | 0 |   |
| R-209 | 2022 | WI | A | 9 | 11 | 9 | 2 | 0 | 0 | 0 | 11 | 0 | 0 | 1 |   |
| R-213 | 2022 | PA | C | 73 | 40 | 31 | 0 | 7 | 0 | 2 | 36 | 4 | 0 | 0 |   |
| R-216 | 2022 | TX | B | 15 | 21 | 12 | 1 | 5 | 0 | 3 | 21 | 0 | 0 | 0 |   |
| R-218 | 2022 | OK | B | 31 | 37 | 26 | 2 | 3 | 3 | 3 | 37 | 0 | 0 | 2 |   |
| R-220 | 2022 | IN | A | 6 | 7 | 5 | 0 | 2 | 0 | 0 | 7 | 0 | 0 | 1 |   |
| R-223 | 2022 | OH | C | 56 | 46 | 30 | 1 | 6 | 7 | 2 | 46 | 0 | 0 | 0 |   |
| R-225 | 2022 | OK | C | 88 | 40 | 32 | 0 | 8 | 0 | 0 | 40 | 0 | 0 | 0 |   |
| R-226 | 2022 | NE | A | 7 | 6 | 5 | 0 | 1 | 0 | 0 | 6 | 0 | 0 | 0 |   |
| R-227 | 2022 | SD | A | 13 | 9 | 6 | 0 | 2 | 0 | 1 | 9 | 0 | 0 | 1 |   |
| R-229 | 2022 | AR | B | 18 | 20 | 16 | 0 | 4 | 0 | 0 | 20 | 0 | 0 | 2 |   |
| R-242 | 2022 | WI | B | 18 | 4 | 0 | 0 | 4 | 0 | 0 | 0 | 4 | 0 | 1 |   |
| R-245 | 2022 | NE | A | 9 | 10 | 8 | 1 | 0 | 0 | 1 | 5 | 2 | 3 | 1 |   |
| R-248 | 2022 | ND | A | 12 | 5 | 3 | 0 | 1 | 1 | 0 |   |   |   | 1 |   |
| R-249 | 2022 | TX | A | 11 | 9 | 7 | 0 | 0 | 0 | 2 | 9 | 0 | 0 | 2 |   |
| R-254 | 2022 | MN | C | 56 | 37 | 31 | 0 | 0 | 6 | 0 | 37 | 0 | 0 | 2 |   |
| R-255 | 2022 | IA | B | 38 | 11 | 9 | 2 | 0 | 0 | 0 | 11 | 0 | 0 | 1 |   |
| R-258 | 2022 | TX | B | 28 | 26 | 20 | 0 | 6 | 0 | 0 | 26 | 0 | 0 | 0 |   |
| R-265 | 2022 | NE | C | 86 | 53 | 51 | 0 | 0 | 0 | 2 | 28 | 13 | 12 | 1 |   |
| R-267 | 2022 | OR | C | 59 | 36 | 30 | 2 | 4 | 0 | 0 | 36 | 0 | 0 | 0 |   |
| R-270 | 2022 | WA | C | 91 | 64 | 59 | 5 | 0 | 0 | 0 | 45 | 0 | 19 | 2 |   |
| R-272 | 2022 | WI | C | 80 | 64 | 41 | 0 | 11 | 12 | 0 | 44 | 0 | 20 | 2 |   |
| R-273 | 2022 | MN | A | 11 | 6 | 5 | 0 | 0 | 0 | 1 | 6 | 0 | 0 | 1 |   |

… (329 more rows and more columns in the original file)
