# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Database\_Inventory\_2026-03-13.xlsx

[Open the file](inputs/Database_Inventory_2026-03-13.xlsx) · Excel workbook, 15 KB

**Sheet: Databases**

| ID | System | Business owner | Environment | Status | Engine | Version | Edition | Host | Location | Cores | Size (GB) | Application type | Tier | In service since | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DB-101 | Lodestar WMS - Little Rock DC | Warehouse Operations | PROD | Active | Oracle Database | 19c (19.27) | Enterprise | LRORAP01 | Little Rock data center | 16 | 2840 | Packaged | 1 | 2014-08 | Vendor-certified stack only |
| DB-102 | Lodestar WMS - Little Rock DC | Warehouse Operations | DR | Active | Oracle Database | 19c (19.27) | Enterprise | CNORAR02 | Conway colocation | 16 | 2840 | Packaged | 1 | 2014-08 | Standby |
| DB-103 | Lodestar WMS - Little Rock DC | Warehouse Operations | TEST | Active | Oracle Database | 19c (19.27) | Enterprise | LRORAT03 | Little Rock data center | 4 | 852 | Packaged | 1 | 2014-08 |   |
| DB-104 | Lodestar WMS - Little Rock DC | Warehouse Operations | DEV | Active | Oracle Database | 19c (19.27) | Enterprise | LRORAD04 | Little Rock data center | 2 | 180 | Packaged | 1 | 2014-08 |   |
| DB-105 | Lodestar WMS - Monroe DC | Warehouse Operations | PROD | Active | Oracle Database | 19c (19.27) | Enterprise | LRORAP05 | Little Rock data center | 12 | 1910 | Packaged | 1 | 2015-03 |   |
| DB-106 | Lodestar WMS - Monroe DC | Warehouse Operations | DR | Active | Oracle Database | 19c (19.27) | Enterprise | CNORAR06 | Conway colocation | 12 | 1910 | Packaged | 1 | 2015-03 | Standby |
| DB-107 | Lodestar WMS - Monroe DC | Warehouse Operations | TEST | Active | Oracle Database | 19c (19.27) | Enterprise | LRORAT07 | Little Rock data center | 3 | 573 | Packaged | 1 | 2015-03 |   |
| DB-108 | Lodestar WMS - Fort Smith DC | Warehouse Operations | PROD | Active | Oracle Database | 19c (19.27) | Enterprise | LRORAP08 | Little Rock data center | 8 | 1240 | Packaged | 1 | 2017-06 |   |
| DB-109 | Lodestar WMS - Fort Smith DC | Warehouse Operations | DR | Active | Oracle Database | 19c (19.27) | Enterprise | CNORAR09 | Conway colocation | 8 | 1240 | Packaged | 1 | 2017-06 | Standby |
| DB-110 | Lodestar WMS - Fort Smith DC | Warehouse Operations | TEST | Active | Oracle Database | 19c (19.27) | Enterprise | LRORAT10 | Little Rock data center | 2 | 372 | Packaged | 1 | 2017-06 |   |
| DB-111 | RouteLine TMS (transportation) | Transportation | PROD | Active | Oracle Database | 19c (19.25) | Enterprise | LRORAP11 | Little Rock data center | 8 | 960 | Packaged | 1 | 2016-02 |   |
| DB-112 | RouteLine TMS (transportation) | Transportation | DR | Active | Oracle Database | 19c (19.25) | Enterprise | CNORAR12 | Conway colocation | 8 | 960 | Packaged | 1 | 2016-02 | Standby |
| DB-113 | RouteLine TMS (transportation) | Transportation | TEST | Active | Oracle Database | 19c (19.25) | Enterprise | LRORAT13 | Little Rock data center | 2 | 288 | Packaged | 1 | 2016-02 |   |
| DB-114 | Lodestar Labor Management | Warehouse Operations | PROD | Active | Oracle Database | 19c (19.25) | Enterprise | LRORAP14 | Little Rock data center | 4 | 310 | Packaged | 2 | 2017-06 |   |
| DB-115 | Lodestar Labor Management | Warehouse Operations | TEST | Active | Oracle Database | 19c (19.25) | Enterprise | LRORAT15 | Little Rock data center | 2 | 93 | Packaged | 2 | 2017-06 |   |
| DB-116 | VDB - vendor deals and billbacks | Procurement | PROD | Active | Oracle Database | 19c (19.21) | Enterprise | LRORAP16 | Little Rock data center | 8 | 720 | In-house | 2 | 2014-11 | About 140 PL/SQL packages |
| DB-117 | VDB - vendor deals and billbacks | Procurement | DR | Active | Oracle Database | 19c (19.21) | Enterprise | CNORAR17 | Conway colocation | 8 | 720 | In-house | 2 | 2014-11 | Standby |
| DB-118 | VDB - vendor deals and billbacks | Procurement | TEST | Active | Oracle Database | 19c (19.21) | Enterprise | LRORAT18 | Little Rock data center | 2 | 216 | In-house | 2 | 2014-11 |   |
| DB-119 | LRPROD - order entry, billing, member A/R, purchasing | Finance / Procurement | PROD | Active | Db2 for i | IBM i 7.4 | n/a | LRIBIP01 | Little Rock data center | 6 | 4930 | In-house | 1 | 2009-04 | RPG and SQL; high-availability copy at Conway |
| DB-120 | LRPROD - order entry, billing, member A/R, purchasing | Finance / Procurement | DR | Active | Db2 for i | IBM i 7.4 | n/a | CNIBIR02 | Conway colocation | 6 | 4930 | In-house | 1 | 2009-04 | Standby |
| DB-121 | LRPROD - order entry, billing, member A/R, purchasing | Finance / Procurement | TEST | Active | Db2 for i | IBM i 7.4 | n/a | LRIBIT03 | Little Rock data center | 1 | 1479 | In-house | 1 | 2009-04 |   |
| DB-122 | LRRETL - retail host pricing, store accounting | Retail Services | PROD | Active | Db2 for i | IBM i 7.4 | n/a | LRIBIP04 | Little Rock data center | 2 | 1120 | In-house | 1 | 2011-09 |   |
| DB-123 | LRRETL - retail host pricing, store accounting | Retail Services | TEST | Active | Db2 for i | IBM i 7.4 | n/a | LRIBIT05 | Little Rock data center | 1 | 336 | In-house | 1 | 2011-09 |   |
| DB-124 | MRDW - enterprise data warehouse | Finance / Analytics | PROD | Active | SQL Server | 2016 SP3 | Enterprise | LRSQLP01 | Little Rock data center | 16 | 6810 | In-house | 2 | 2017-05 | About 310 report users; nightly load from LRPROD, WMS, POS |
| DB-125 | MRDW - enterprise data warehouse | Finance / Analytics | TEST | Active | SQL Server | 2016 SP3 | Developer | LRSQLT02 | Little Rock data center | 4 | 2043 | In-house | 2 | 2017-05 |   |
| DB-126 | Reporting Services catalog | Finance / Analytics | PROD | Active | SQL Server | 2016 SP3 | Standard | LRSQLP03 | Little Rock data center | 4 | 85 | Packaged | 3 | 2017-05 | Goes with MRDW |
| DB-127 | PriceBook - retail pricing and promotions | Retail Services | PROD | Active | SQL Server | 2016 SP3 | Standard | LRSQLP04 | Little Rock data center | 8 | 640 | In-house | 1 | 2017-10 |   |
| DB-128 | PriceBook - retail pricing and promotions | Retail Services | DR | Active | SQL Server | 2016 SP3 | Standard | CNSQLR05 | Conway colocation | 8 | 640 | In-house | 1 | 2017-10 | Standby |
| DB-129 | PriceBook - retail pricing and promotions | Retail Services | TEST | Active | SQL Server | 2016 SP3 | Developer | LRSQLT06 | Little Rock data center | 2 | 192 | In-house | 1 | 2017-10 |   |
| DB-130 | POS transaction log collector | Retail Services | PROD | Active | SQL Server | 2016 SP3 | Standard | LRSQLP07 | Little Rock data center | 8 | 2270 | In-house | 2 | 2018-01 | 262 stores sending |
| DB-131 | POS transaction log collector | Retail Services | TEST | Active | SQL Server | 2016 SP3 | Developer | LRSQLT08 | Little Rock data center | 2 | 681 | In-house | 2 | 2018-01 |   |
| DB-132 | Time and attendance | Human Resources | PROD | Active | SQL Server | 2016 SP2 | Standard | LRSQLP09 | Little Rock data center | 4 | 140 | Packaged | 2 | 2016-12 |   |
| DB-133 | Time and attendance | Human Resources | TEST | Active | SQL Server | 2016 SP2 | Developer | LRSQLT10 | Little Rock data center | 2 | 42 | Packaged | 2 | 2016-12 |   |
| DB-134 | Document imaging (PODs, invoices) | Finance | PROD | Active | SQL Server | 2016 SP3 | Standard | LRSQLP11 | Little Rock data center | 4 | 3150 | Packaged | 2 | 2017-02 |   |
| DB-135 | Fleet maintenance and fuel | Transportation | PROD | Active | SQL Server | 2016 SP3 | Standard | LRSQLP12 | Little Rock data center | 4 | 210 | Packaged | 2 | 2018-04 |   |
| DB-136 | Produce inspection | Warehouse Operations | PROD | Active | SQL Server | 2016 SP3 | Standard | LRSQLP13 | Little Rock data center | 4 | 95 | In-house | 3 | 2018-09 |   |
| DB-137 | Credit and collections workbench | Finance | PROD | Active | SQL Server | 2016 SP3 | Standard | LRSQLP14 | Little Rock data center | 4 | 180 | In-house | 2 | 2018-11 |   |
| DB-138 | Credit and collections workbench | Finance | TEST | Active | SQL Server | 2016 SP3 | Developer | LRSQLT15 | Little Rock data center | 2 | 54 | In-house | 2 | 2018-11 |   |
| DB-139 | Shelf tag and label print | Retail Services | PROD | Active | SQL Server | 2014 SP3 | Standard | LRSQLP16 | Little Rock data center | 4 | 40 | Packaged | 3 | 2015-07 | Print vendor out of business; rewrite requested 2024 |
| DB-140 | Direct-store-delivery settlement | Finance | PROD | Active | SQL Server | 2017 CU31 | Standard | LRSQLP17 | Little Rock data center | 4 | 330 | In-house | 2 | 2018-12 |   |
| DB-141 | Direct-store-delivery settlement | Finance | TEST | Active | SQL Server | 2017 CU31 | Developer | LRSQLT18 | Little Rock data center | 2 | 99 | In-house | 2 | 2018-12 |   |
| DB-142 | EDI translator | Procurement | PROD | Active | SQL Server | 2017 CU31 | Standard | LRSQLP19 | Little Rock data center | 8 | 890 | Packaged | 1 | 2019-02 |   |
| DB-143 | EDI translator | Procurement | DR | Active | SQL Server | 2017 CU31 | Standard | CNSQLR20 | Conway colocation | 8 | 890 | Packaged | 1 | 2019-02 | Standby |
| DB-144 | EDI translator | Procurement | TEST | Active | SQL Server | 2017 CU31 | Developer | LRSQLT21 | Little Rock data center | 2 | 267 | Packaged | 1 | 2019-02 |   |
| DB-145 | Patronage and member equity | Finance | PROD | Active | SQL Server | 2017 CU31 | Standard | LRSQLP22 | Little Rock data center | 4 | 120 | In-house | 2 | 2019-06 |   |
| DB-146 | Patronage and member equity | Finance | TEST | Active | SQL Server | 2017 CU31 | Developer | LRSQLT23 | Little Rock data center | 2 | 36 | In-house | 2 | 2019-06 |   |
| DB-147 | IT service desk | IT | PROD | Active | SQL Server | 2017 CU31 | Standard | LRSQLP24 | Little Rock data center | 4 | 75 | Packaged | 3 | 2019-03 |   |
| DB-148 | Financials - GL, AP, fixed assets | Finance | PROD | Active | SQL Server | 2019 CU29 | Enterprise | LRSQLP25 | Little Rock data center | 8 | 1460 | Packaged | 1 | 2020-10 |   |
| DB-149 | Financials - GL, AP, fixed assets | Finance | DR | Active | SQL Server | 2019 CU29 | Enterprise | CNSQLR26 | Conway colocation | 8 | 1460 | Packaged | 1 | 2020-10 | Standby |
| DB-150 | Financials - GL, AP, fixed assets | Finance | TEST | Active | SQL Server | 2019 CU29 | Developer | LRSQLT27 | Little Rock data center | 2 | 438 | Packaged | 1 | 2020-10 |   |
| DB-151 | HR and payroll | Human Resources | PROD | Active | SQL Server | 2019 CU29 | Standard | LRSQLP28 | Little Rock data center | 8 | 390 | Packaged | 1 | 2020-10 |   |
| DB-152 | HR and payroll | Human Resources | DR | Active | SQL Server | 2019 CU29 | Standard | CNSQLR29 | Conway colocation | 8 | 390 | Packaged | 1 | 2020-10 | Standby |
| DB-153 | HR and payroll | Human Resources | TEST | Active | SQL Server | 2019 CU29 | Developer | LRSQLT30 | Little Rock data center | 2 | 117 | Packaged | 1 | 2020-10 |   |
| DB-154 | Item master hub | Procurement | PROD | Active | SQL Server | 2019 CU29 | Standard | LRSQLP31 | Little Rock data center | 8 | 260 | In-house | 1 | 2021-02 | Feeds WMS, PriceBook, portal |
| DB-155 | Item master hub | Procurement | DR | Active | SQL Server | 2019 CU29 | Standard | CNSQLR32 | Conway colocation | 8 | 260 | In-house | 1 | 2021-02 | Standby |
| DB-156 | Item master hub | Procurement | TEST | Active | SQL Server | 2019 CU29 | Developer | LRSQLT33 | Little Rock data center | 2 | 78 | In-house | 1 | 2021-02 |   |
| DB-157 | Refrigeration and energy monitoring | Facilities | PROD | Active | SQL Server | 2019 CU27 | Standard | LRSQLP34 | Little Rock data center | 4 | 540 | Packaged | 2 | 2021-05 |   |
| DB-158 | Badge and door access | Facilities | PROD | Active | SQL Server | 2019 CU27 | Standard | LRSQLP35 | Little Rock data center | 4 | 60 | Packaged | 3 | 2020-07 |   |
| DB-159 | Food safety audits | Quality Assurance | PROD | Active | SQL Server | 2019 CU29 | Standard | LRSQLP36 | Little Rock data center | 4 | 110 | Packaged | 2 | 2021-09 |   |

… (34 more rows in the original file)

**Sheet: Key**

| Extracted | March 13, 2026, N. Fowler |
|---|---|
| Coverage | One row per database instance (per partition for IBM i), all sites |
| Environment | PROD production; DR standby copy; TEST; DEV |
| Tier | 1 = stops shipping, ordering, payroll or the close within a day. 2 = serious after a day or two. 3 = can wait a week. |
| Application type | Packaged = bought, and the vendor decides which databases it supports. In-house = we wrote it. |
| Status | Retired rows stay on the list for 12 months. |
| Support dates | Not kept here. See the lifecycle table in the vendor watch log. |

## Database\_Spend\_and\_Renewals.xlsx

[Open the file](inputs/Database_Spend_and_Renewals.xlsx) · Excel workbook, 11 KB

**Sheet: Spend by year**

| Database software and cloud spend, calendar years, dollars |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Line | 2022 actual | 2023 actual | 2024 actual | 2025 budget | 2025 actual | 2026 budget | Comment |
| Oracle support | 412000 | 436700 | 467300 | 504700 | 504700 | 545100 | Goes up 8% a year under the current terms |
| Microsoft SQL Server (Software Assurance) | 101800 | 103400 | 112900 | 114000 | 113600 | 118200 | Inside the Enterprise Agreement. All production cores covered, so new versions are included |
| IBM i software maintenance | 84200 | 86700 | 89300 | 92000 | 92000 | 95700 |   |
| PostgreSQL support subscription | 0 | 18000 | 24000 | 36000 | 36000 | 48000 | Priced by number of servers |
| MongoDB Enterprise Advanced | 36000 | 37100 | 38200 | 39700 | 39700 | 41300 |   |
| Azure database services | 11400 | 22800 | 38600 | 48000 | 64900 | 84000 | Managed databases plus the two VMs. 2025 overrun: test copies left running, storage growth |
| Monitoring, backup and replication tools | 71000 | 73500 | 76100 | 79400 | 79400 | 82200 |   |
| Total | 716400 | 778200 | 846400 | 913800 | 930300 | 1014500 |   |
| Staff, servers and storage are not in these figures. MySQL is the free community edition. |   |   |   |   |   |   |   |

**Sheet: Oracle support detail**

| Oracle support by system, 2026 renewal |   |   |   |   |
|---|---|---|---|---|
| System | Processor licenses | 2026 support (\$) | Ordering document | Comment |
| Lodestar WMS - Little Rock DC | 8 | 162300 | OD-2014-0611 |   |
| VDB - vendor deals and billbacks | 4 | 71300 | OD-2014-0611 | Same order as WMS Little Rock. Oracle can reprice what stays if we drop part of an order |
| Lodestar WMS - Monroe DC | 6 | 118900 | OD-2015-0129 |   |
| RouteLine TMS (transportation) | 4 | 76800 | OD-2015-1204 |   |
| Lodestar WMS - Fort Smith DC | 4 | 79300 | OD-2017-0418 |   |
| Lodestar Labor Management | 2 | 36500 | OD-2017-0418 |   |
| Total | 28 | 545100 |   |   |
| Standby copies at Conway are covered in the figures above. |   |   |   |   |

**Sheet: Renewals and quotes**

| Dates and open quotes, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Date | Vendor | Item | Amount (\$) | In 2026 budget? | Comment |
| 2026-05-31 | Oracle | Annual support renewal, all four orders | 545100 | Yes | Notice of any change due 30 days before |
| 2026-07-14 | Microsoft (reseller quote 2026-0388) | SQL Server 2016 Extended Security Updates, first year: 16 Enterprise cores, 40 Standard cores | 138440 | No | 8 Enterprise two-core packs at 10,480; 20 Standard two-core packs at 2,730. Optional. Only needed for servers still on 2016 after July 14 |
| 2026-09-30 | IBM | IBM i software maintenance renewal | 95700 | Yes |   |
| 2026-10-01 | IBM (business partner estimate) | IBM i 7.4 service extension, first year, both partitions | 38500 | No | Optional. Only needed if we are still on 7.4 after September 30 |
| 2026-12-31 | Microsoft | Enterprise Agreement ends (three-year term) |   | n/a | Renewal talks start in August. Covers SQL Server, Azure and Office |

## Database\_Trends\_Briefing\_Fall\_2025.pptx

[Open the file](inputs/Database_Trends_Briefing_Fall_2025.pptx) · PowerPoint slides, 64 KB

**Slide 1**

Database trends and what they mean for us

Executive Committee briefing, Fall 2025 edition  
Denise Marquez, CIO  \|  September 18, 2025

*Speaker notes:* Twice-yearly briefing. Next edition in March, after the January survey results are out.

---

**Slide 2**

Four shifts are worth your attention

PostgreSQL is becoming a normal choice. Half of mid-size distributors now run this free, open source database somewhere.  
Managed cloud databases are growing from a small base. Most companies our size still run most of their databases in their own data center.  
Reporting is moving to the cloud faster than operations. A third of peers now do their main reporting on a cloud platform.  
AI search is mostly talk so far. Nine percent of peers have it in production.

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  September 2025

2

Peers = wholesale distributors with 1,000-4,999 employees (57 companies). We have about 2,150 employees. Source: WDTX Data Platform Survey, January 2025.

*Speaker notes:* Peer group throughout is the 1,000 to 4,999 employee band of the WDTX survey, because that is where we sit. Members choose whether to answer, so treat the numbers as a good indication and not as exact.

---

**Slide 3**

PostgreSQL has gone from a third of peers to half in two years

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  September 2025

3

(chart)

For us  
4 of our 44 production databases run on it.  
Lot traceability went live on it in July 2024 and has been stable.  
Only one of our database administrators is trained on it.

Source: WDTX survey, 1,000-4,999 employees. 48, 52 and 57 companies.

*Speaker notes:* SQL Server and Oracle are not going away: 89 percent and 47 percent of peers run them. What is changing is what people pick for new work. 32 percent now default to PostgreSQL for applications they write, up from 15 percent in 2023.

---

**Slide 4**

Most peers still run most of their databases in-house

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  September 2025

4

(chart)

For us  
One of our production databases is on a managed service: the vendor portal.  
Two more run on servers we manage in Azure.  
Azure is running ahead of its 2025 budget. Test copies are part of it.

Source: WDTX survey, January 2025, 57 companies with 1,000-4,999 employees.

*Speaker notes:* The survey question was reworded this year, so the cloud numbers cannot be compared with earlier years. 47 percent of peers have at least one database on a managed service.

---

**Slide 5**

Reporting is leaving the data center faster than operations

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  September 2025

5

(chart)

For us  
MRDW, our warehouse, is on SQL Server in Little Rock and holds about 6.5 TB.  
It serves about 300 report users.  
We will watch, and spend nothing yet.

Source: WDTX survey, 1,000-4,999 employees. Remaining peers report straight from operational systems.

*Speaker notes:* Our warehouse works and nobody is complaining. We see no reason to move it only because others are moving.

---

**Slide 6**

AI search has many pilots and few working systems

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  September 2025

6

(chart)

For us  
Best first use: helping stores find items.  
Peers are split on where to keep the data: 8 use a dedicated vector database and 8 use one they already had.  
We propose one small pilot in the first half of 2026.

Source: WDTX survey, 1,000-4,999 employees. 52 and 57 companies.

*Speaker notes:* Vector search finds things by meaning instead of by exact words. It needs a place to store the numbers it works from. Some companies buy a dedicated product. Others use features inside a database they already have.

---

**Slide 7**

Our position on each trend

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  September 2025

7

| Trend | Position | Why | We would change this if |
|---|---|---|---|
| PostgreSQL for applications we write | Trial | Good fit, but only one person here can run it | A second administrator is trained and lot traceability runs a full year with no major outage (then Adopt) |
| Managed cloud databases | Trial | Right for small new systems. Cost control is unproven | Azure database spend finishes a year within 10% of budget (then Adopt) |
| Cloud data warehouse or lakehouse | Watch | Our warehouse works | More peers report from the cloud than in-house, or MRDW has to move anyway (then Trial) |
| Vector search inside a database we own | Watch | Features are new | It ships in a regular release of one of our engines and a business owner asks for it (then Trial) |
| Dedicated vector database | Trial | One pilot for item search, first half of 2026 | Peers start to leave them (then Hold) |
| Moving packaged applications off Oracle | Hold | The vendors only support certain databases | Lodestar or RouteLine supports another database and the numbers work |
| Db2 for i (LRPROD) | Watch | Reliable. RPG skills are getting scarce | IBM sets an end for the platform, or we can no longer staff it |

Adopt = use by default.  Trial = one or two real uses, with a limit.  Watch = follow it, spend nothing.  Hold = do not start.

*Speaker notes:* Adopt and Trial are the only two that cost money. Hold means we would turn down a proposal unless something in the last column happens.

---

**Slide 8**

Six predictions to check in the spring

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  September 2025

8

| No. | Prediction | How we will check |
|---|---|---|
| 1 | PostgreSQL will be in production at more than 55% of peers | WDTX survey, January 2026 (51% in 2025) |
| 2 | At least 20% of peers will run or pilot a dedicated vector database | WDTX survey, January 2026 (8 of 57, or 14%, in 2025) |
| 3 | SQL Server 2025 will be released by year-end with vector search built in | Microsoft announcement |
| 4 | More peers will do their main reporting in the cloud than on-premises | WDTX survey, January 2026 (33% against 53% in 2025) |
| 5 | A managed cloud service will be the main home for at least 25% of peers | WDTX survey, January 2026 (14% in 2025) |
| 6 | Oracle will keep its December 2029 support date for version 19c | Oracle lifecycle policy |

Peers = 1,000-4,999 employees.

*Speaker notes:* We are putting these in writing so you can hold us to them in March.

## Exec\_Committee\_Questions.eml

[Open the file](inputs/Exec_Committee_Questions.eml) · email, 2 KB

```
From: Denise Marquez <denise.marquez@maumelleriverwholesale.example>
To: Graciela Gilbert <graciela.gilbert@maumelleriverwholesale.example>
Date: Thu, 12 Mar 2026 16:52:09 -0500
Subject: Database briefing for March 26 - what they are asking

Graciela,

We are on the Executive Committee agenda for Thursday, March 26, 9:40, twenty
minutes including questions. I asked everyone what they want out of it.
Pasting what came back so nothing gets lost in my retelling.

Tamika (CEO):
"Last time I left knowing what the industry is doing but not whether we are
behind. Are companies our size really in the cloud now? Are we late, early or
about right?"

Joseph (CFO):
"Every article I read says companies are leaving Oracle for Postgres because
it's free. Oracle is our biggest database bill and it goes up 8% a year. What
would we actually save, and is anyone our size really doing it? Also tell me
about anything that could hit us this year that is not in the budget."

Willie (COO):
"I had a vendor in last month selling a vector database for AI product search,
$140K a year. He says we will be left behind without it. Stores do complain
they can't find items. Do we need this?"

Josiah (Internal Audit):
"Which of our databases lose vendor support this year, and how many already
have? I'd like a number I can put in my report, and which ones would hurt."

They liked the September deck. The complaints were that it was light on what it
means for us, and nobody has told them whether the predictions came true.
Tamika reads the slides the night before, so they need to make sense without
me talking.

Nobody is expecting to approve a project on the 26th. If there is something
they will have to decide later in the year, I want them to hear it from us now.

Thanks,
Denise

Denise Marquez
Chief Information Officer
Maumelle River Wholesale Grocers, Inc.
Little Rock, Arkansas
```

## Vendor\_Watch\_Log\_Sep2025-Mar2026.docx

[Open the file](inputs/Vendor_Watch_Log_Sep2025-Mar2026.docx) · Word document, 37 KB

#### Vendor watch log, September 2025 to March 2026

Kept by Nicole Fowler, Data Platforms. Last updated March 13, 2026. Dates are from the vendors' own lifecycle pages and release notices. Comments are mine.

##### 1. Lifecycle dates for what we run

| **Engine and version**         | **Vendor or community support ends** | **What comes after**                                   | **Comment**                                               |
|--------------------------------|--------------------------------------|--------------------------------------------------------|-----------------------------------------------------------|
| SQL Server 2014                | July 9, 2024 (already ended)         | Paid Extended Security Updates to July 2027            | We did not buy them. One server left                      |
| SQL Server 2016                | July 14, 2026                        | Paid Extended Security Updates, up to three more years | Quote is in Hannah's file                                 |
| SQL Server 2017                | October 12, 2027                     |                                                        |                                                           |
| SQL Server 2019                | January 8, 2030                      |                                                        | Security fixes only since February 28, 2025               |
| SQL Server 2022                | January 11, 2033                     |                                                        |                                                           |
| Oracle Database 19c            | December 31, 2029 (Premier Support)  | Extended Support to December 31, 2032                  | Dates have not moved since the last briefing              |
| IBM i 7.4 (includes Db2 for i) | September 30, 2026                   | Paid service extension                                 | 7.5 and 7.6 are current. No end date announced for either |
| PostgreSQL 14                  | November 12, 2026                    | None from the community                                | Version upgrade is free                                   |
| PostgreSQL 16                  | November 9, 2028                     |                                                        |                                                           |
| PostgreSQL 17                  | November 8, 2029                     |                                                        | Azure Flexible Server follows the community dates         |
| MySQL 8.0                      | April 30, 2026                       | None for the community edition                         | 8.4 is the long-term release                              |
| MongoDB 8.0                    | October 31, 2029                     |                                                        |                                                           |
| Azure SQL Database             | No version end date                  |                                                        | Microsoft keeps it current                                |

##### 2. Announcements worth keeping

| **Date**         | **What happened**                                                                                                                                                                                     | **Source type**           | **Comment**                                                                                             |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|---------------------------------------------------------------------------------------------------------|
| May 1, 2025      | Redis 8 released with an open source license option (AGPL) again, a year after Redis left its old open source license and the Valkey fork started under the Linux Foundation.                         | Vendor, press             | From before the last briefing but left out of it. We do not run Redis. Second license turn in 14 months |
| May to June 2025 | Databricks bought Neon (serverless PostgreSQL). Snowflake bought Crunchy Data (PostgreSQL). IBM closed its purchase of DataStax.                                                                      | Vendor, press             | Also left out last time. Both big cloud warehouse vendors now own a PostgreSQL business                 |
| Sep 25, 2025     | PostgreSQL 18 released. New asynchronous I/O, easier major-version upgrades.                                                                                                                          | Community release         | Supported to November 2030                                                                              |
| Oct 14, 2025     | Oracle announced Oracle AI Database 26ai, which replaces 23ai as the long-term release. Vector search is included at no extra charge.                                                                 | Vendor                    | 19c dates unchanged                                                                                     |
| Oct 20, 2025     | AWS Northern Virginia outage, most of a day. Started with a DNS fault affecting the DynamoDB database service.                                                                                        | Press, vendor post-mortem | We have nothing in AWS. Our punch-out catalog partner was down                                          |
| Oct 29, 2025     | Azure Front Door outage, about eight hours, after a bad configuration change.                                                                                                                         | Press, vendor post-mortem | Vendor portal and store audit app could not be reached. The databases themselves stayed up              |
| Nov 13, 2025     | PostgreSQL 13 reached end of life.                                                                                                                                                                    | Community                 | None here                                                                                               |
| Nov 18, 2025     | SQL Server 2025 generally available. Has a built-in vector data type and vector functions; the vector index is still labeled preview. Standard Edition limit raised to 32 cores and 256 GB of memory. | Vendor                    | Our Software Assurance includes it                                                                      |
| Nov 18, 2025     | Microsoft previewed Azure HorizonDB, a new PostgreSQL service for large workloads.                                                                                                                    | Vendor                    | Preview only. Third PostgreSQL offering from Microsoft                                                  |
| Dec 2, 2025      | Amazon made vector storage in S3 generally available.                                                                                                                                                 | Vendor                    | Vector storage turning into a basic cloud feature                                                       |
| Dec 8, 2025      | IBM agreed to buy Confluent (Kafka data streaming) for about \$11 billion.                                                                                                                            | Vendor, press             | Not a customer                                                                                          |
| Jan 2026         | Oracle made 26ai available for on-premises Linux servers.                                                                                                                                             | Vendor                    | Until now on-premises customers had to stay on 19c unless they bought Oracle hardware                   |

##### 3. Notices from our application vendors

| **Date**     | **Vendor**            | **What they said**                                                                                                                                               | **Systems**                           |
|--------------|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| Nov 6, 2025  | RouteLine             | TMS version 11 is certified on Oracle 19c and SQL Server 2022. Changing database is treated as a new implementation, billed as services.                         | RouteLine TMS                         |
| Jan 22, 2026 | Deltaform Analytics   | Report tool supports SQL Server 2016 through 2025, Snowflake, Databricks and Microsoft Fabric. SQL Server 2016 support will be dropped in the fall 2026 release. | MRDW reports                          |
| Feb 3, 2026  | Lodestar              | WMS and Labor Management 2026.1 are certified on Oracle 19c and 26ai only. PostgreSQL is "under evaluation," with no date.                                       | Three WMS sites, Labor Management     |
| Feb 19, 2026 | Fathomly (sales call) | Dedicated vector database for product search. Quoted \$140,000 a year, three-year term. Claims "every major distributor" will have one by 2027.                  | None. Came in through Willie's office |

## WDTX\_Data\_Platform\_Survey\_2023-2026.xlsx

[Open the file](inputs/WDTX_Data_Platform_Survey_2023-2026.xlsx) · Excel workbook, 26 KB

**Sheet: About**

| Wholesale Distribution Technology Exchange (WDTX) |   |
|---|---|
| Annual Data Platform Survey: trend tables, 2023-2026 waves |   |
| Member edition. Released February 27, 2026. Not for redistribution outside member companies. |   |
| Who answers | One IT leader or senior data professional per member company. Members choose whether to take part; the results are not weighted. |
| Who is in it | Wholesale distributors in the U.S. and Canada: grocery and foodservice, hardware and building products, electrical, industrial supply, pharmaceutical, other. |
| Fielded | January of each year. 2026 wave: January 5-30, 2026. |
| Responses | 142 (2023), 151 (2024), 163 (2025), 171 (2026). About 60% of companies in any one wave also answered the wave before. |
| Size bands | Headcount across the whole company. Under 1,000; 1,000-4,999; 5,000 and over. Base sizes are shown on every table. |
| Q1 | Check all that apply, so columns add to more than 100%. "Dedicated vector database" was added to the list in 2024. |
| Q3 | The wording changed in 2025. In 2023 and 2024 there was a single "Cloud" answer. From 2025 it is split into self-run on virtual machines and managed service, and "Evenly mixed" was added. Before 2025, companies with an even mix had to pick one of the other answers. |
| Q5b, Q7 | Asked only of those the question applies to. See the base line on each table. |
| Q6 | Reported for all sizes together because the base is small. |
| Percentages | Share of the base for that column. May not add to 100 because of rounding. A dash means the answer was not offered that year. |
| Questions | research@wdtx.example |

**Sheet: Q1 Engines in use**

| Q1. Which of these do you run in production today? (check all that apply) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All respondents | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 142 | 151 | 163 | 171 |   |   |   |   |
| Microsoft SQL Server | 123 | 130 | 139 | 145 | 0.8662 | 0.8609 | 0.8528 | 0.848 |
| Oracle Database | 56 | 58 | 59 | 59 | 0.3944 | 0.3841 | 0.362 | 0.345 |
| IBM Db2 for i | 57 | 57 | 58 | 55 | 0.4014 | 0.3775 | 0.3558 | 0.3216 |
| PostgreSQL (any distribution) | 42 | 55 | 74 | 94 | 0.2958 | 0.3642 | 0.454 | 0.5497 |
| MySQL / MariaDB | 62 | 65 | 68 | 68 | 0.4366 | 0.4305 | 0.4172 | 0.3977 |
| MongoDB or other document database | 25 | 30 | 33 | 35 | 0.1761 | 0.1987 | 0.2025 | 0.2047 |
| Redis / Valkey | 21 | 27 | 32 | 38 | 0.1479 | 0.1788 | 0.1963 | 0.2222 |
| Cloud data warehouse or lakehouse (Snowflake, Databricks, Fabric, BigQuery, Redshift) | 27 | 40 | 56 | 75 | 0.1901 | 0.2649 | 0.3436 | 0.4386 |
| Dedicated vector database (added 2024) | - | 3 | 9 | 8 | - | 0.0199 | 0.0552 | 0.0468 |
| Under 1,000 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 71 | 74 | 79 | 81 |   |   |   |   |
| Microsoft SQL Server | 58 | 60 | 63 | 64 | 0.8169 | 0.8108 | 0.7975 | 0.7901 |
| Oracle Database | 12 | 12 | 12 | 11 | 0.169 | 0.1622 | 0.1519 | 0.1358 |
| IBM Db2 for i | 27 | 26 | 26 | 24 | 0.3803 | 0.3514 | 0.3291 | 0.2963 |
| PostgreSQL (any distribution) | 15 | 19 | 26 | 33 | 0.2113 | 0.2568 | 0.3291 | 0.4074 |
| MySQL / MariaDB | 32 | 33 | 34 | 33 | 0.4507 | 0.4459 | 0.4304 | 0.4074 |
| MongoDB or other document database | 7 | 8 | 9 | 10 | 0.0986 | 0.1081 | 0.1139 | 0.1235 |
| Redis / Valkey | 4 | 6 | 7 | 9 | 0.0563 | 0.0811 | 0.0886 | 0.1111 |
| Cloud data warehouse or lakehouse (Snowflake, Databricks, Fabric, BigQuery, Redshift) | 8 | 12 | 18 | 25 | 0.1127 | 0.1622 | 0.2278 | 0.3086 |
| Dedicated vector database (added 2024) | - | 0 | 2 | 1 | - | 0 | 0.0253 | 0.0123 |
| 1,000-4,999 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 48 | 52 | 57 | 61 |   |   |   |   |
| Microsoft SQL Server | 44 | 47 | 51 | 54 | 0.9167 | 0.9038 | 0.8947 | 0.8852 |
| Oracle Database | 26 | 27 | 27 | 27 | 0.5417 | 0.5192 | 0.4737 | 0.4426 |
| IBM Db2 for i | 21 | 21 | 22 | 21 | 0.4375 | 0.4038 | 0.386 | 0.3443 |
| PostgreSQL (any distribution) | 15 | 21 | 29 | 38 | 0.3125 | 0.4038 | 0.5088 | 0.623 |
| MySQL / MariaDB | 19 | 20 | 21 | 21 | 0.3958 | 0.3846 | 0.3684 | 0.3443 |
| MongoDB or other document database | 9 | 11 | 12 | 12 | 0.1875 | 0.2115 | 0.2105 | 0.1967 |
| Redis / Valkey | 8 | 10 | 12 | 14 | 0.1667 | 0.1923 | 0.2105 | 0.2295 |
| Cloud data warehouse or lakehouse (Snowflake, Databricks, Fabric, BigQuery, Redshift) | 10 | 15 | 21 | 29 | 0.2083 | 0.2885 | 0.3684 | 0.4754 |
| Dedicated vector database (added 2024) | - | 1 | 3 | 3 | - | 0.0192 | 0.0526 | 0.0492 |
| 5,000+ employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 23 | 25 | 27 | 29 |   |   |   |   |
| Microsoft SQL Server | 21 | 23 | 25 | 27 | 0.913 | 0.92 | 0.9259 | 0.931 |
| Oracle Database | 18 | 19 | 20 | 21 | 0.7826 | 0.76 | 0.7407 | 0.7241 |
| IBM Db2 for i | 9 | 10 | 10 | 10 | 0.3913 | 0.4 | 0.3704 | 0.3448 |
| PostgreSQL (any distribution) | 12 | 15 | 19 | 23 | 0.5217 | 0.6 | 0.7037 | 0.7931 |
| MySQL / MariaDB | 11 | 12 | 13 | 14 | 0.4783 | 0.48 | 0.4815 | 0.4828 |
| MongoDB or other document database | 9 | 11 | 12 | 13 | 0.3913 | 0.44 | 0.4444 | 0.4483 |
| Redis / Valkey | 9 | 11 | 13 | 15 | 0.3913 | 0.44 | 0.4815 | 0.5172 |
| Cloud data warehouse or lakehouse (Snowflake, Databricks, Fabric, BigQuery, Redshift) | 9 | 13 | 17 | 21 | 0.3913 | 0.52 | 0.6296 | 0.7241 |
| Dedicated vector database (added 2024) | - | 2 | 4 | 4 | - | 0.08 | 0.1481 | 0.1379 |

**Sheet: Q2 Default for new apps**

| Q2. What is your default database for new applications you build yourselves? (one answer) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All respondents | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 142 | 151 | 163 | 171 |   |   |   |   |
| Microsoft SQL Server | 84 | 84 | 84 | 77 | 0.5915 | 0.5563 | 0.5153 | 0.4503 |
| PostgreSQL | 18 | 30 | 44 | 61 | 0.1268 | 0.1987 | 0.2699 | 0.3567 |
| Oracle Database | 13 | 11 | 8 | 7 | 0.0915 | 0.0728 | 0.0491 | 0.0409 |
| Other, or no standard | 27 | 26 | 27 | 26 | 0.1901 | 0.1722 | 0.1656 | 0.152 |
| Under 1,000 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 71 | 74 | 79 | 81 |   |   |   |   |
| Microsoft SQL Server | 44 | 44 | 45 | 42 | 0.6197 | 0.5946 | 0.5696 | 0.5185 |
| PostgreSQL | 7 | 11 | 16 | 22 | 0.0986 | 0.1486 | 0.2025 | 0.2716 |
| Oracle Database | 2 | 2 | 1 | 1 | 0.0282 | 0.027 | 0.0127 | 0.0123 |
| Other, or no standard | 18 | 17 | 17 | 16 | 0.2535 | 0.2297 | 0.2152 | 0.1975 |
| 1,000-4,999 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 48 | 52 | 57 | 61 |   |   |   |   |
| Microsoft SQL Server | 29 | 29 | 28 | 25 | 0.6042 | 0.5577 | 0.4912 | 0.4098 |
| PostgreSQL | 7 | 12 | 18 | 26 | 0.1458 | 0.2308 | 0.3158 | 0.4262 |
| Oracle Database | 6 | 5 | 4 | 3 | 0.125 | 0.0962 | 0.0702 | 0.0492 |
| Other, or no standard | 6 | 6 | 7 | 7 | 0.125 | 0.1154 | 0.1228 | 0.1148 |
| 5,000+ employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 23 | 25 | 27 | 29 |   |   |   |   |
| Microsoft SQL Server | 11 | 11 | 11 | 10 | 0.4783 | 0.44 | 0.4074 | 0.3448 |
| PostgreSQL | 4 | 7 | 10 | 13 | 0.1739 | 0.28 | 0.3704 | 0.4483 |
| Oracle Database | 5 | 4 | 3 | 3 | 0.2174 | 0.16 | 0.1111 | 0.1034 |
| Other, or no standard | 3 | 3 | 3 | 3 | 0.1304 | 0.12 | 0.1111 | 0.1034 |

**Sheet: Q3 Where they run**

| Q3. Where do most of your production databases run? (one answer; wording changed in 2025, see About) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All respondents | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 142 | 151 | 163 | 171 |   |   |   |   |
| On-premises | 90 | 89 | 79 | 73 | 0.6338 | 0.5894 | 0.4847 | 0.4269 |
| Colocation / hosted | 21 | 20 | 18 | 17 | 0.1479 | 0.1325 | 0.1104 | 0.0994 |
| Cloud (2023-24 wording) | 31 | 42 | - | - | 0.2183 | 0.2781 | - | - |
| Cloud: self-run on virtual machines | - | - | 26 | 24 | - | - | 0.1595 | 0.1404 |
| Cloud: managed database service | - | - | 26 | 39 | - | - | 0.1595 | 0.2281 |
| Evenly mixed | - | - | 14 | 18 | - | - | 0.0859 | 0.1053 |
| Under 1,000 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 71 | 74 | 79 | 81 |   |   |   |   |
| On-premises | 45 | 44 | 40 | 37 | 0.6338 | 0.5946 | 0.5063 | 0.4568 |
| Colocation / hosted | 10 | 10 | 9 | 8 | 0.1408 | 0.1351 | 0.1139 | 0.0988 |
| Cloud (2023-24 wording) | 16 | 20 | - | - | 0.2254 | 0.2703 | - | - |
| Cloud: self-run on virtual machines | - | - | 11 | 10 | - | - | 0.1392 | 0.1235 |
| Cloud: managed database service | - | - | 14 | 20 | - | - | 0.1772 | 0.2469 |
| Evenly mixed | - | - | 5 | 6 | - | - | 0.0633 | 0.0741 |
| 1,000-4,999 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 48 | 52 | 57 | 61 |   |   |   |   |
| On-premises | 31 | 31 | 28 | 26 | 0.6458 | 0.5962 | 0.4912 | 0.4262 |
| Colocation / hosted | 7 | 7 | 6 | 6 | 0.1458 | 0.1346 | 0.1053 | 0.0984 |
| Cloud (2023-24 wording) | 10 | 14 | - | - | 0.2083 | 0.2692 | - | - |
| Cloud: self-run on virtual machines | - | - | 10 | 9 | - | - | 0.1754 | 0.1475 |
| Cloud: managed database service | - | - | 8 | 13 | - | - | 0.1404 | 0.2131 |
| Evenly mixed | - | - | 5 | 7 | - | - | 0.0877 | 0.1148 |
| 5,000+ employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 23 | 25 | 27 | 29 |   |   |   |   |
| On-premises | 14 | 14 | 11 | 10 | 0.6087 | 0.56 | 0.4074 | 0.3448 |
| Colocation / hosted | 4 | 3 | 3 | 3 | 0.1739 | 0.12 | 0.1111 | 0.1034 |
| Cloud (2023-24 wording) | 5 | 8 | - | - | 0.2174 | 0.32 | - | - |
| Cloud: self-run on virtual machines | - | - | 5 | 5 | - | - | 0.1852 | 0.1724 |
| Cloud: managed database service | - | - | 4 | 6 | - | - | 0.1481 | 0.2069 |
| Evenly mixed | - | - | 4 | 5 | - | - | 0.1481 | 0.1724 |
| Q3b. Do you run any production database on a managed cloud service? (asked from 2025) |   |   |   |   |   |   |   |   |
| All respondents | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | - | - | 163 | 171 |   |   |   |   |
| Yes, at least one | - | - | 76 | 98 | - | - | 0.4663 | 0.5731 |
| Under 1,000 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | - | - | 79 | 81 |   |   |   |   |
| Yes, at least one | - | - | 29 | 38 | - | - | 0.3671 | 0.4691 |
| 1,000-4,999 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | - | - | 57 | 61 |   |   |   |   |
| Yes, at least one | - | - | 27 | 36 | - | - | 0.4737 | 0.5902 |
| 5,000+ employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | - | - | 27 | 29 |   |   |   |   |
| Yes, at least one | - | - | 20 | 24 | - | - | 0.7407 | 0.8276 |

**Sheet: Q4 24-month plans**

| Q4. For each engine you run, what do you expect over the next 24 months? (2026 wave, base = companies running it) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All respondents | Base | Increase use | Hold steady | Reduce use | Retire it | Increase % | Hold % | Reduce % | Retire % |
| Microsoft SQL Server | 145 | 22 | 96 | 24 | 3 | 0.1517 | 0.6621 | 0.1655 | 0.0207 |
| Oracle Database | 59 | 4 | 31 | 18 | 6 | 0.0678 | 0.5254 | 0.3051 | 0.1017 |
| IBM Db2 for i | 55 | 0 | 33 | 14 | 8 | 0 | 0.6 | 0.2545 | 0.1455 |
| PostgreSQL | 94 | 66 | 26 | 2 | 0 | 0.7021 | 0.2766 | 0.0213 | 0 |
| MySQL / MariaDB | 68 | 4 | 43 | 16 | 5 | 0.0588 | 0.6324 | 0.2353 | 0.0735 |
| Cloud data warehouse or lakehouse | 75 | 48 | 22 | 5 | 0 | 0.64 | 0.2933 | 0.0667 | 0 |
| 1,000-4,999 employees | Base | Increase use | Hold steady | Reduce use | Retire it | Increase % | Hold % | Reduce % | Retire % |
| Microsoft SQL Server | 54 | 9 | 35 | 9 | 1 | 0.1667 | 0.6481 | 0.1667 | 0.0185 |
| Oracle Database | 27 | 2 | 14 | 8 | 3 | 0.0741 | 0.5185 | 0.2963 | 0.1111 |
| IBM Db2 for i | 21 | 0 | 12 | 6 | 3 | 0 | 0.5714 | 0.2857 | 0.1429 |
| PostgreSQL | 38 | 27 | 10 | 1 | 0 | 0.7105 | 0.2632 | 0.0263 | 0 |
| MySQL / MariaDB | 21 | 1 | 13 | 5 | 2 | 0.0476 | 0.619 | 0.2381 | 0.0952 |
| Cloud data warehouse or lakehouse | 29 | 19 | 8 | 2 | 0 | 0.6552 | 0.2759 | 0.069 | 0 |

**Sheet: Q5 AI and vector search**

| Q5. Where are you with AI-assisted or semantic (vector) search on company data? (asked from 2024) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All respondents | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | - | 151 | 163 | 171 |   |   |   |   |
| In production | - | 3 | 13 | 35 | - | 0.0199 | 0.0798 | 0.2047 |
| Pilot or proof of concept | - | 20 | 37 | 50 | - | 0.1325 | 0.227 | 0.2924 |
| Considering | - | 48 | 53 | 48 | - | 0.3179 | 0.3252 | 0.2807 |
| No plans | - | 80 | 60 | 38 | - | 0.5298 | 0.3681 | 0.2222 |
| Under 1,000 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | - | 74 | 79 | 81 |   |   |   |   |
| In production | - | 0 | 2 | 8 | - | 0 | 0.0253 | 0.0988 |
| Pilot or proof of concept | - | 6 | 13 | 20 | - | 0.0811 | 0.1646 | 0.2469 |
| Considering | - | 22 | 26 | 27 | - | 0.2973 | 0.3291 | 0.3333 |
| No plans | - | 46 | 38 | 26 | - | 0.6216 | 0.481 | 0.321 |
| 1,000-4,999 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | - | 52 | 57 | 61 |   |   |   |   |
| In production | - | 1 | 5 | 14 | - | 0.0192 | 0.0877 | 0.2295 |
| Pilot or proof of concept | - | 7 | 14 | 20 | - | 0.1346 | 0.2456 | 0.3279 |
| Considering | - | 17 | 20 | 17 | - | 0.3269 | 0.3509 | 0.2787 |
| No plans | - | 27 | 18 | 10 | - | 0.5192 | 0.3158 | 0.1639 |
| 5,000+ employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | - | 25 | 27 | 29 |   |   |   |   |
| In production | - | 2 | 6 | 13 | - | 0.08 | 0.2222 | 0.4483 |
| Pilot or proof of concept | - | 7 | 10 | 10 | - | 0.28 | 0.3704 | 0.3448 |
| Considering | - | 9 | 7 | 4 | - | 0.36 | 0.2593 | 0.1379 |
| No plans | - | 7 | 4 | 2 | - | 0.28 | 0.1481 | 0.069 |
| Q5b. Where are the vectors kept? (base = in production or pilot; main method) |   |   |   |   |   |   |   |   |
| All respondents | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | - | 23 | 50 | 85 |   |   |   |   |
| Dedicated vector database | - | 9 | 19 | 15 | - | 0.3913 | 0.38 | 0.1765 |
| Vector features in a database engine already in use | - | 8 | 20 | 49 | - | 0.3478 | 0.4 | 0.5765 |
| Cloud search or AI service | - | 6 | 11 | 21 | - | 0.2609 | 0.22 | 0.2471 |
| Under 1,000 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | - | 6 | 15 | 28 |   |   |   |   |
| Dedicated vector database | - | 2 | 5 | 3 | - | 0.3333 | 0.3333 | 0.1071 |
| Vector features in a database engine already in use | - | 2 | 6 | 16 | - | 0.3333 | 0.4 | 0.5714 |
| Cloud search or AI service | - | 2 | 4 | 9 | - | 0.3333 | 0.2667 | 0.3214 |
| 1,000-4,999 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | - | 8 | 19 | 34 |   |   |   |   |
| Dedicated vector database | - | 3 | 8 | 6 | - | 0.375 | 0.4211 | 0.1765 |
| Vector features in a database engine already in use | - | 3 | 8 | 22 | - | 0.375 | 0.4211 | 0.6471 |
| Cloud search or AI service | - | 2 | 3 | 6 | - | 0.25 | 0.1579 | 0.1765 |
| 5,000+ employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | - | 9 | 16 | 23 |   |   |   |   |
| Dedicated vector database | - | 4 | 6 | 6 | - | 0.4444 | 0.375 | 0.2609 |
| Vector features in a database engine already in use | - | 3 | 6 | 11 | - | 0.3333 | 0.375 | 0.4783 |
| Cloud search or AI service | - | 2 | 4 | 6 | - | 0.2222 | 0.25 | 0.2609 |

**Sheet: Q6 Leaving a commercial DB**

| Q6. If you finished moving a system off a commercial database in the last three years, how did it go? (2026 wave, all sizes) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Most recent completed move | Applications we wrote | Packaged applications | Total | Written % | Packaged % | Total % |
| Base (companies) | 21 | 13 | 34 |   |   |   |
| Cost against plan |   |   |   |   |   |   |
| On or under plan | 8 | 1 | 9 | 0.381 | 0.0769 | 0.2647 |
| Up to 25% over | 8 | 3 | 11 | 0.381 | 0.2308 | 0.3235 |
| More than 25% over | 5 | 9 | 14 | 0.2381 | 0.6923 | 0.4118 |
| Time against plan |   |   |   |   |   |   |
| On time or early | 7 | 1 | 8 | 0.3333 | 0.0769 | 0.2353 |
| Up to 6 months late | 8 | 4 | 12 | 0.381 | 0.3077 | 0.3529 |
| More than 6 months late | 6 | 8 | 14 | 0.2857 | 0.6154 | 0.4118 |
| Yearly savings against the business case |   |   |   |   |   |   |
| As planned or better | 9 | 1 | 10 | 0.4286 | 0.0769 | 0.2941 |
| Some savings, less than planned | 7 | 5 | 12 | 0.3333 | 0.3846 | 0.3529 |
| No savings, or costs went up | 2 | 5 | 7 | 0.0952 | 0.3846 | 0.2059 |
| Too early to say | 3 | 2 | 5 | 0.1429 | 0.1538 | 0.1471 |

**Sheet: Q7 Managed cloud cost**

| Q7. How does what you pay for managed cloud databases compare with the business case? (2026 wave, base = companies using one) |   |   |   |   |
|---|---|---|---|---|
| Answer | All count | 1,000-4,999 count | All % | 1,000-4,999 % |
| Base (companies) | 98 | 36 |   |   |
| Under | 11 | 4 | 0.1122 | 0.1111 |
| About on target | 37 | 13 | 0.3776 | 0.3611 |
| Up to 20% over | 30 | 11 | 0.3061 | 0.3056 |
| More than 20% over | 20 | 8 | 0.2041 | 0.2222 |

**Sheet: Q8 What holds you back**

| Q8. What most limits changes to your database platforms? (2026 wave, check up to three) |   |   |   |   |
|---|---|---|---|---|
| Answer | All count | 1,000-4,999 count | All % | 1,000-4,999 % |
| Base (companies) | 171 | 61 |   |   |
| Staff skills | 88 | 33 | 0.5146 | 0.541 |
| Application vendor only certifies certain databases | 71 | 29 | 0.4152 | 0.4754 |
| Cost of migrating | 79 | 27 | 0.462 | 0.4426 |
| Cloud running costs are hard to predict | 66 | 24 | 0.386 | 0.3934 |
| Security or compliance | 41 | 15 | 0.2398 | 0.2459 |
| Network or latency at warehouse sites | 29 | 12 | 0.1696 | 0.1967 |
| Nothing in particular | 17 | 4 | 0.0994 | 0.0656 |

**Sheet: Q9 Main analytics platform**

| Q9. What is your main platform for reporting and analytics? (one answer) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All respondents | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 142 | 151 | 163 | 171 |   |   |   |   |
| On-premises relational data warehouse | 92 | 88 | 80 | 68 | 0.6479 | 0.5828 | 0.4908 | 0.3977 |
| Cloud data warehouse or lakehouse | 18 | 31 | 49 | 70 | 0.1268 | 0.2053 | 0.3006 | 0.4094 |
| None / report from operational systems | 32 | 32 | 34 | 33 | 0.2254 | 0.2119 | 0.2086 | 0.193 |
| Under 1,000 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 71 | 74 | 79 | 81 |   |   |   |   |
| On-premises relational data warehouse | 40 | 40 | 38 | 34 | 0.5634 | 0.5405 | 0.481 | 0.4198 |
| Cloud data warehouse or lakehouse | 6 | 10 | 16 | 23 | 0.0845 | 0.1351 | 0.2025 | 0.284 |
| None / report from operational systems | 25 | 24 | 25 | 24 | 0.3521 | 0.3243 | 0.3165 | 0.2963 |
| 1,000-4,999 employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 48 | 52 | 57 | 61 |   |   |   |   |
| On-premises relational data warehouse | 35 | 33 | 30 | 25 | 0.7292 | 0.6346 | 0.5263 | 0.4098 |
| Cloud data warehouse or lakehouse | 7 | 12 | 19 | 28 | 0.1458 | 0.2308 | 0.3333 | 0.459 |
| None / report from operational systems | 6 | 7 | 8 | 8 | 0.125 | 0.1346 | 0.1404 | 0.1311 |
| 5,000+ employees | 2023 count | 2024 count | 2025 count | 2026 count | 2023 % | 2024 % | 2025 % | 2026 % |
| Base (companies) | 23 | 25 | 27 | 29 |   |   |   |   |
| On-premises relational data warehouse | 17 | 15 | 12 | 9 | 0.7391 | 0.6 | 0.4444 | 0.3103 |
| Cloud data warehouse or lakehouse | 5 | 9 | 14 | 19 | 0.2174 | 0.36 | 0.5185 | 0.6552 |
| None / report from operational systems | 1 | 1 | 1 | 1 | 0.0435 | 0.04 | 0.037 | 0.0345 |

## WDTX\_Roundtable\_Notes\_2026-02.docx

[Open the file](inputs/WDTX_Roundtable_Notes_2026-02.docx) · Word document, 35 KB

#### WDTX Winter Roundtable: notes from the data sessions

Dallas, February 10-11, 2026. Notes by Zachary Garcia and Nicole Fowler. Companies spoke under the group's usual rule: fine to use inside a member company with names, not to be passed outside.

##### Gulf Plains Foodservice (2,600 employees): moving off Oracle

- Moved 11 applications they wrote themselves from Oracle to PostgreSQL. Planned 14 months, took 26. The slow part was rewriting stored procedures and testing month-end, not moving the data.

- Savings are \$310,000 a year against \$480,000 in the business case. The gap is Oracle repricing the support on what they kept, plus a PostgreSQL support contract they had not planned on.

- Their warehouse and transportation systems stayed on Oracle. The vendors would not support anything else. Their data lead: "We didn't leave Oracle. We stopped adding to it."

##### Tri-Lakes Hardware Wholesale (1,400 employees): warehouse to the cloud

- Moved a 5 TB SQL Server warehouse to a cloud warehouse in 2024-25. First full year came in 35% over plan, mostly from analysts' queries that nobody had limits on. With quotas and automatic shutoff at night it is now about 5% over.

- Ran old and new side by side for five months. Would do finance reports last next time instead of first.

- Report users are happy with the speed. They say it did not reduce headcount and nobody should promise that.

##### Cumberland Grocers Alliance (3,900 employees): item search

- Bought a dedicated vector database in early 2024 for store item search ("gluten free pancake mix" finding the right items). Search worked well. Keeping item data in step between two systems did not.

- Turned it off in September 2025 and moved the vectors into the PostgreSQL database that already held the item file. About 60,000 items. Same search quality in their tests, and one less contract.

- What mattered most was cleaning up item descriptions first. That took four months.

##### Heard in the hallway

- Four of the nine people at our table have a PostgreSQL job open. Two have had it open for more than six months.

- Nobody at the table plans to replace Db2 for i in the next two years. Three said their last RPG programmer retires within five.

- Two companies have been asked by their cyber insurer for a list of unsupported databases at renewal. Ours has not asked yet. Our renewal is October 1.
