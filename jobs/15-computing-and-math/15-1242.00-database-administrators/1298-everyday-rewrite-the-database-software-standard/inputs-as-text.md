# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DBS-ST-03\_Database\_Software\_Standard\_v2.1.docx

[Open the file](inputs/DBS-ST-03_Database_Software_Standard_v2.1.docx) · Word document, 40 KB

| **Document no.** | DBS-ST-03                                  | **Version**     | 2.1                   |
|------------------|--------------------------------------------|-----------------|-----------------------|
| **Status**       | Approved                                   | **Effective**   | January 15, 2024      |
| **Owner**        | Manager, Database Administration           | **Approved by** | IT Steering Committee |
| **Applies to**   | All business units, stores and contractors | **Next review** | January 2026          |

#### 1. Purpose

This standard says which database software Ash Creek Markets uses, how new database software is requested, and how it may be used once installed.

#### 2. Scope

2.1 This standard covers database servers, cloud database services and database client tools used for company business, on company equipment or on a vendor's.

2.2 It applies to employees, contractors and vendors who install, administer or connect to company databases.

2.3 Backup and recovery are covered by DBS-ST-05. Patching is covered by DBS-ST-07. Database accounts and privileges are covered by IAM-ST-02. Those standards are not repeated here.

#### 3. Definitions

| **Term**          | **Meaning**                                                                                           |
|-------------------|-------------------------------------------------------------------------------------------------------|
| Database software | A database engine, a managed cloud database, or a tool used to query, administer or move data in one. |
| Production        | Any database that the business relies on for daily operations.                                        |
| Non-production    | Development, test, QA and training databases.                                                         |
| Edition           | The vendor's packaging of a product, which sets its features and license terms.                       |

#### 4. Approved database software

4.1 Only software listed in Appendix A may be installed for new work.

4.2 A version is approved for as long as the vendor offers any form of support for it.

4.3 Database Administration keeps Appendix A and updates it as needed.

4.4 Each database server has an entry in the database inventory before it goes live. The entry names the application, the owning team and the data class.

#### 5. Requesting and acquiring software

5.1 Purchases of database software of \$10,000 or more are submitted to the Manager, Database Administration, for approval. Free, open source and trial software does not need a request.

5.2 Purchases are placed through Procurement on a purchase order.

5.3 Licenses are registered to Ash Creek Markets, Inc. and not to an individual.

5.4 Installation media and license keys are kept in the software library. Keys are not stored in email, tickets or shared folders.

#### 6. Using database software

6.1 Database software is installed by Database Administration or, for client tools, by the Service Desk. Local administrator rights are not granted so that a user can install a database tool.

6.2 Software is used within its license terms.

6.3 SQL Server Developer Edition is used for development and test. It may be used for a production pilot of up to 12 months.

6.4 SQL Server Express may be used for small applications.

6.5 Production and non-production databases do not share a server instance.

6.6 Connection strings and scripts do not contain passwords in clear text. Credentials are held in the company vault.

6.7 Software that is no longer used is uninstalled, its inventory entry is closed and its license is returned to the pool within 30 days.

#### 7. Protecting information

7.1 Data is handled according to its class under INF-ST-01, Data Classification Standard.

7.2 Production data may be copied to a non-production database when needed to troubleshoot or test. The copy should be removed when the work is finished.

7.3 Connections to databases holding Confidential or Restricted data are encrypted in transit.

7.4 Query results and exports holding Confidential or Restricted data are saved only to company-managed locations and are deleted when no longer needed.

7.5 Storage that held company data is wiped or destroyed under INF-ST-04 before it is reused or disposed of.

#### 8. Responsibilities

| **Role**                         | **Responsibility**                                                       |
|----------------------------------|--------------------------------------------------------------------------|
| Manager, Database Administration | Owns this standard and Appendix A. Approves requests.                    |
| Database administrators          | Install, configure and inventory database software.                      |
| Procurement                      | Places orders and keeps purchase records.                                |
| Application owners               | Name the data class of each database. Plan upgrades before support ends. |
| All users                        | Use only approved software, within its license.                          |

#### 9. Exceptions

9.1 Exceptions are requested by email to the Manager, Database Administration, who may grant them.

9.2 An exception stays in force until it is no longer needed.

#### 10. Compliance and review

10.1 Database Administration checks the inventory against this standard once a year.

10.2 Use of database software outside this standard may lead to removal of the software, loss of access or disciplinary action under HR-POL-11.

10.3 This standard is reviewed every two years.

#### Revision history

| **Version** | **Date**         | **Author**              | **Change**                                               |
|-------------|------------------|-------------------------|----------------------------------------------------------|
| 1.0         | March 2, 2018    | Database Administration | First issue                                              |
| 2.0         | June 14, 2021    | Database Administration | Added cloud databases. Approved list moved to Appendix A |
| 2.1         | January 15, 2024 | Database Administration | Appendix A refreshed                                     |

#### Appendix A. Approved database software

As of January 15, 2024.

| **Product**                  | **Versions**                 | **Notes**                         |
|------------------------------|------------------------------|-----------------------------------|
| Microsoft SQL Server         | 2014, 2016, 2017, 2019, 2022 | 2012 until applications are moved |
| Oracle Database              | 19c                          | 12.1 for pharmacy history         |
| PostgreSQL                   | 12, 13, 14, 15               |                                   |
| MySQL                        | 5.7, 8.0                     |                                   |
| MariaDB                      | 10.6                         |                                   |
| MongoDB                      | 5.0, 6.0                     |                                   |
| SQL Server Management Studio | 19                           |                                   |
| Azure Data Studio            | Any                          |                                   |
| Oracle SQL Developer         | Any                          |                                   |
| Toad for Oracle              | Any                          | Licensed users                    |
| SQL Toolbelt                 | Any                          | Licensed users                    |
| pgAdmin                      | 4                            |                                   |

## DBS-ST-03\_comments\_2026-12-04.eml

[Open the file](inputs/DBS-ST-03_comments_2026-12-04.eml) · email, 4 KB

```
From: Clyde Gardner <cgardner@ashcreekmarkets.com>
To: Ronald Stewart <rstewart@ashcreekmarkets.com>
Cc: DBA Team <dba@ashcreekmarkets.com>
Date: Fri, 04 Dec 2026 15:52:10 -0500
Subject: DBS-ST-03 v3.0: comments back, with my answers

Ronald,

Everyone replied. Their words are below, shortened a bit, and my answer is under each. Nothing here changes what the committee decided on the 19th.

KAVITA (Procurement)
1. Put the request form in the standard as an appendix, one page. I need: requester, team and cost center; product, edition and version; what it's for; how it's licensed and how many; three-year cost split into license, support and hosting; where it runs; highest data class; date security fixes end; whether an approved product could do the job, and if not why; and signatures for whichever lane it is.
2. Only Procurement accepts license terms for the company. That includes click-through terms and free tiers. No personal cards, no expense reports.
3. Before we sign, I want renewal increases capped, our data back when we leave, and at least 30 days' notice of any license audit.
4. If we want three more Toad seats, tell me before the March 1 renewal.
-> Yes to 1, 2 and 3, they go in. On 4, the gap list should show Toad as a choice: drop to six or buy three.

ELIJAH (Information Security)
1. Tool reviews are finished. Passed: SSMS, Oracle SQL Developer, Toad, SQL Toolbelt, DBeaver Community, pgAdmin, Compass, the Hallengren scripts, First Responder Kit, ODBC Driver 18. Refused: QuerySprint, because it sends result rows out and they have no security report. I didn't review Navicat since we don't own it. Azure Data Studio and Native Client 11 fail because no one patches them.
2. For anything hosted by a vendor, or that sends our data to one, I need these before approval: SOC 2 Type II report less than 12 months old, single sign-on with MFA, TLS 1.2 or later, data kept in the US, notice to us within 72 hours of a breach, and deletion of our data within 30 days of the contract ending, confirmed in writing.
3. Download only from the publisher's site or our software library, and check the hash or signature.
-> Yes to all.

AGNIESZKA (Privacy)
1. No patient data to any vendor until a business associate agreement is signed. People forget support cases: trace files, dumps and screenshots count.
2. Say what gets masked. My list: names, street address, phone, email, date of birth, Social Security, driver's license and bank account numbers, prescription number, loyalty number, employee number, photos. Clear free-text notes. It has to be one-way, with no lookup table kept in non-production.
3. The application owner signs that masking was checked before the copy is opened up to testers.
-> Yes to all. A DBA runs the masking, the application owner signs, and we keep the sign-off with the inventory entry.

DAVID (Pharmacy Systems)
1. DispensePoint is certified on Oracle only. Does the product rule kill it?
2. QA uses real claims to test against the claims switch. Masked data gets rejected. Can QA be left out?
3. DispensePoint 7 history has to stay readable for record retention.
-> 1: No. It's a purchased package, so Oracle 19c is fine. 2: No carve-out in the standard. He can file an exception. Until one is approved, the February date holds. 3: The records have to stay, Oracle 12.1 doesn't. Same April date as the others.

THOMAS (Store Systems)
1. Do the registers and scales count?
2. Bottle redemption runs on Express. Do I have to move it?
-> 1: Sealed devices are out, the servers behind them are in, so the scale server counts. 2: No, it's Internal data.

One of my own: we said "reconcile at least twice a year" to audit. Make it April and October, installs and options against licenses, with the result to Kavita.

Clyde

Clyde Gardner
Manager, Database Services
Ash Creek Markets, Inc.  |  Bridgeport, CT
```

## Database\_Inventory\_2026-12-01.xlsx

[Open the file](inputs/Database_Inventory_2026-12-01.xlsx) · Excel workbook, 16 KB

**Sheet: Instances**

| Database inventory, as of 12/01/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ID | Server / instance | Env | Product | Version | Edition | Cores | Size GB | Application | Package / in-house | Data class held | Owning team | Encryption at rest | Non-prod data source | Oracle options in use | Oracle options licensed |
| DB-101 | BPT-ORA-01 | Prod | Oracle Database | 19c | Enterprise | 8 | 1480 | DispensePoint 9 (pharmacy dispensing) | Package | Restricted | Pharmacy Systems | TDE |   | Advanced Security, Diagnostics Pack, Tuning Pack | Advanced Security |
| DB-102 | SHL-ORA-01 | DR | Oracle Database | 19c | Enterprise | 8 | 1480 | DispensePoint 9 (pharmacy dispensing) | Package | Restricted | Pharmacy Systems | TDE |   | Advanced Security | Advanced Security |
| DB-103 | BPT-ORA-02 | QA | Oracle Database | 19c | Enterprise | 4 | 1390 | DispensePoint 9 (pharmacy dispensing) | Package | Restricted | Pharmacy Systems | TDE | Full prod copy | Advanced Security | Advanced Security |
| DB-104 | BPT-ORA-03 | Dev | Oracle Database | 19c | Standard Edition 2 | 4 | 60 | DispensePoint 9 (pharmacy dispensing) | Package | Internal | Pharmacy Systems | None | Masked copy | None | None |
| DB-105 | BPT-ORA-04 | Prod | Oracle Database | 12.1.0.2 | Standard Edition 2 | 4 | 610 | DispensePoint 7 history (read-only) | Package | Restricted | Pharmacy Systems | Volume (LUKS) |   | None | None |
| DB-106 | BPT-SQL-21 | Prod | SQL Server | 2022 | Standard | 4 | 85 | Immunization scheduling | Package | Restricted | Pharmacy Systems | TDE |   |   |   |
| DB-107 | BPT-SQL-22 | QA | SQL Server | 2022 | Developer | 4 | 20 | Immunization scheduling | Package | Internal | Pharmacy Systems | None | Masked copy |   |   |
| DB-108 | BPT-SQL-23 | Prod | SQL Server | 2016 | Standard | 4 | 48 | Rx pickup notifications | In-house | Restricted | Pharmacy Systems | None |   |   |   |
| DB-109 | BPT-PG-05 | Prod | PostgreSQL | 14 | Community | 4 | 36 | Controlled-substance reporting extract | In-house | Restricted | Pharmacy Systems | Volume (LUKS) |   |   |   |
| DB-110 | BPT-PG-06 | Dev | PostgreSQL | 14 | Community | 2 | 5 | Controlled-substance reporting extract | In-house | Internal | Pharmacy Systems | None | Synthetic |   |   |
| DB-111 | BPT-SQL-01 | Prod | SQL Server | 2019 | Enterprise | 16 | 4200 | POS central sales | Package | Confidential | Store Systems | TDE |   |   |   |
| DB-112 | SHL-SQL-01 | DR | SQL Server | 2019 | Enterprise | 16 | 4200 | POS central sales | Package | Confidential | Store Systems | TDE |   |   |   |
| DB-113 | BPT-SQL-02 | QA | SQL Server | 2019 | Developer | 8 | 3900 | POS central sales | Package | Confidential | Store Systems | None | Full prod copy |   |   |
| DB-114 | BPT-SQL-03 | Dev | SQL Server | 2019 | Developer | 4 | 120 | POS central sales | Package | Internal | Store Systems | None | Synthetic |   |   |
| DB-115 | BPT-SQL-04 | Prod | SQL Server | 2022 | Standard | 8 | 310 | Pricing &amp; promotions | In-house | Confidential | Store Systems | TDE |   |   |   |
| DB-116 | BPT-SQL-05 | QA | SQL Server | 2022 | Developer | 4 | 140 | Pricing &amp; promotions | In-house | Internal | Store Systems | None | Masked copy |   |   |
| DB-117 | BPT-SQL-06\\SCALES | Prod | SQL Server | 2014 | Express | 2 | 4 | Deli scale &amp; label management | Package | Internal | Store Systems | None |   |   |   |
| DB-118 | BPT-MA-01 | Prod | MariaDB | 10.11 | Community | 4 | 22 | Electronic shelf labels | Package | Internal | Store Systems | None |   |   |   |
| DB-119 | BPT-MA-02 | QA | MariaDB | 10.11 | Community | 2 | 3 | Electronic shelf labels | Package | Internal | Store Systems | None | Vendor sample |   |   |
| DB-120 | BPT-MY-01 | Prod | MySQL | 8.0 | Community | 2 | 15 | Digital signage | Package | Internal | Store Systems | None |   |   |   |
| DB-121 | BPT-SQL-07 | Prod | SQL Server | 2019 | Standard | 4 | 190 | Store scheduling &amp; timeclock | Package | Confidential | Store Systems | TDE |   |   |   |
| DB-122 | BPT-SQL-08 | QA | SQL Server | 2019 | Developer | 4 | 75 | Store scheduling &amp; timeclock | Package | Internal | Store Systems | None | Masked copy |   |   |
| DB-123 | BPT-SQL-10 | Prod | SQL Server | 2017 | Standard | 4 | 64 | Gift card ledger | Package | Confidential | Store Systems | None |   |   |   |
| DB-124 | BPT-SQL-11\\BOTTLE | Prod | SQL Server | 2022 | Express | 2 | 2 | Bottle redemption counts | In-house | Internal | Store Systems | None |   |   |   |
| DB-125 | BPT-SQL-11\\CATER | Prod | SQL Server | 2019 | Express | 2 | 6 | Catering orders | In-house | Confidential | Store Systems | None |   |   |   |
| DB-126 | BPT-PG-07 | Prod | PostgreSQL | 15 | Community | 4 | 240 | Self-checkout exception review | Package | Confidential | Store Systems | Volume (LUKS) |   |   |   |
| DB-127 | BPT-SQL-12 | Prod | SQL Server | 2022 | Developer | 4 | 28 | Cash office reconciliation | In-house | Confidential | Store Systems | None |   |   |   |
| DB-128 | BPT-PG-01 | Prod | PostgreSQL | 17 | Community | 8 | 720 | Loyalty accounts | In-house | Confidential | Digital &amp; Loyalty | Volume (LUKS) |   |   |   |
| DB-129 | SHL-PG-01 | DR | PostgreSQL | 17 | Community | 8 | 720 | Loyalty accounts | In-house | Confidential | Digital &amp; Loyalty | Volume (LUKS) |   |   |   |
| DB-130 | BPT-PG-02 | QA | PostgreSQL | 17 | Community | 4 | 690 | Loyalty accounts | In-house | Confidential | Digital &amp; Loyalty | None | Full prod copy |   |   |
| DB-131 | BPT-PG-03 | Dev | PostgreSQL | 18 | Community | 4 | 12 | Loyalty accounts | In-house | Internal | Digital &amp; Loyalty | None | Synthetic |   |   |
| DB-132 | BPT-MO-01 | Prod | MongoDB | 7.0 | Community | 4 | 95 | Online ordering | In-house | Confidential | Digital &amp; Loyalty | Volume (LUKS) |   |   |   |
| DB-133 | BPT-MO-02 | QA | MongoDB | 7.0 | Community | 2 | 30 | Online ordering | In-house | Internal | Digital &amp; Loyalty | None | Masked copy |   |   |
| DB-134 | BPT-MY-02 | Prod | MySQL | 8.4 | Community | 2 | 9 | Recipe &amp; nutrition | In-house | Internal | Digital &amp; Loyalty | None |   |   |   |
| DB-135 | BPT-MY-04 | Dev | MySQL | 8.4 | Community | 2 | 4 | Recipe &amp; nutrition | In-house | Internal | Digital &amp; Loyalty | None | Synthetic |   |   |
| DB-136 | az-coupons-prd | Prod | Azure SQL Database | Managed | General Purpose | 4 | 55 | Digital coupons | In-house | Confidential | Digital &amp; Loyalty | TDE |   |   |   |
| DB-137 | az-coupons-qa | QA | Azure SQL Database | Managed | General Purpose | 2 | 18 | Digital coupons | In-house | Internal | Digital &amp; Loyalty | TDE | Masked copy |   |   |
| DB-138 | BPT-MY-05 | Prod | MySQL | 8.4 | Community | 2 | 11 | Weekly circular CMS | Package | Public | Digital &amp; Loyalty | None |   |   |   |
| DB-139 | BPT-PG-04 | Prod | PostgreSQL | 16 | Community | 2 | 14 | Customer feedback surveys | In-house | Confidential | Digital &amp; Loyalty | None |   |   |   |
| DB-140 | BPT-SQL-13 | Prod | SQL Server | 2022 | Enterprise | 12 | 1150 | Warehouse management | Package | Internal | Supply Chain Systems | TDE |   |   |   |
| DB-141 | SHL-SQL-13 | DR | SQL Server | 2022 | Enterprise | 12 | 1150 | Warehouse management | Package | Internal | Supply Chain Systems | TDE |   |   |   |
| DB-142 | BPT-SQL-14 | QA | SQL Server | 2022 | Developer | 4 | 400 | Warehouse management | Package | Internal | Supply Chain Systems | None | Masked copy |   |   |
| DB-143 | BPT-SQL-15 | Prod | SQL Server | 2017 | Enterprise | 8 | 330 | Supplier EDI | Package | Confidential | Supply Chain Systems | TDE |   |   |   |
| DB-144 | BPT-SQL-16 | QA | SQL Server | 2017 | Developer | 4 | 40 | Supplier EDI | Package | Internal | Supply Chain Systems | None | Vendor sample |   |   |
| DB-145 | BPT-PG-08 | Prod | PostgreSQL | 16 | Community | 4 | 180 | Perishables forecasting | In-house | Internal | Supply Chain Systems | None |   |   |   |
| DB-146 | BPT-PG-09 | Dev | PostgreSQL | 13 | Community | 2 | 8 | Perishables forecasting | In-house | Internal | Supply Chain Systems | None | Synthetic |   |   |
| DB-147 | BPT-SQL-17 | Prod | SQL Server | 2019 | Standard | 4 | 70 | Truck routing | Package | Internal | Supply Chain Systems | None |   |   |   |
| DB-148 | BPT-SQL-18 | Prod | SQL Server | 2019 | Standard | 4 | 12 | Dock appointments | In-house | Internal | Supply Chain Systems | None |   |   |   |
| DB-149 | BPT-MO-03 | Prod | MongoDB | 8.0 | Community | 4 | 44 | Lot traceability &amp; recall | Package | Internal | Supply Chain Systems | None |   |   |   |
| DB-150 | BPT-MA-03 | Prod | MariaDB | 10.6 | Community | 2 | 60 | Refrigeration monitoring | Package | Internal | Facilities | None |   |   |   |
| DB-151 | BPT-SQL-19\\BADGE | Prod | SQL Server | 2019 | Express | 2 | 7 | Badge access | Package | Confidential | Facilities | None |   |   |   |
| DB-152 | BPT-SQL-30 | Prod | SQL Server | 2022 | Enterprise | 8 | 520 | HR &amp; payroll | Package | Restricted | Corporate Applications | TDE |   |   |   |
| DB-153 | SHL-SQL-30 | DR | SQL Server | 2022 | Enterprise | 8 | 520 | HR &amp; payroll | Package | Restricted | Corporate Applications | TDE |   |   |   |
| DB-154 | BPT-SQL-31 | QA | SQL Server | 2022 | Developer | 4 | 505 | HR &amp; payroll | Package | Restricted | Corporate Applications | None | Full prod copy |   |   |
| DB-155 | BPT-SQL-32 | Dev | SQL Server | 2022 | Developer | 4 | 90 | HR &amp; payroll | Package | Internal | Corporate Applications | None | Masked copy |   |   |
| DB-156 | BPT-SQL-33 | Prod | SQL Server | 2019 | Enterprise | 8 | 980 | Finance ERP | Package | Confidential | Corporate Applications | TDE |   |   |   |
| DB-157 | SHL-SQL-33 | DR | SQL Server | 2019 | Enterprise | 8 | 980 | Finance ERP | Package | Confidential | Corporate Applications | TDE |   |   |   |
| DB-158 | BPT-SQL-34 | QA | SQL Server | 2019 | Developer | 4 | 300 | Finance ERP | Package | Internal | Corporate Applications | None | Masked copy |   |   |

… (14 more rows and more columns in the original file)

**Sheet: Tools**

| Database tools and drivers found by endpoint scan, 11/30/2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| ID | Tool | Version | Publisher | License | Installs | Seats owned | Used by | How it came in | Vendor support | Notes |
| TL-01 | SQL Server Management Studio | 21 | Microsoft | Free, Microsoft terms | 38 |   | All | Download | Supported |   |
| TL-02 | Azure Data Studio | 1.52 | Microsoft | Free, MIT | 17 |   | Digital &amp; Loyalty, Corporate Applications | Download | Retired by Microsoft 2/28/2026 |   |
| TL-03 | Oracle SQL Developer | 24.3 | Oracle | Free, Oracle terms | 11 |   | Pharmacy Systems, Database Services | Download | Supported |   |
| TL-04 | Toad for Oracle Professional | 2025 | Quest | Named user subscription | 9 | 6 | Pharmacy Systems, Database Services | PO 4471902 | Supported | Renews 3/1/2027 |
| TL-05 | SQL Toolbelt Essentials | Current | Redgate | Named user subscription | 4 | 5 | Database Services | PO 4468330 | Supported | Renews 8/15/2027 |
| TL-06 | DBeaver Community | 25.3 | DBeaver Corp | Open source, Apache 2.0 | 22 |   | Digital &amp; Loyalty, Supply Chain Systems | Download | Supported |   |
| TL-07 | pgAdmin 4 | 9 | pgAdmin Dev. Team | Open source, PostgreSQL License | 14 |   | Digital &amp; Loyalty, Supply Chain Systems | Download | Supported |   |
| TL-08 | MongoDB Compass | 1.46 | MongoDB, Inc. | Free, SSPL | 5 |   | Digital &amp; Loyalty | Download | Supported |   |
| TL-09 | Navicat Premium | 17 | PremiumSoft | 14-day trial, reinstalled | 3 | 0 | Digital &amp; Loyalty | Download | Supported | No purchase on file |
| TL-10 | QuerySprint extension for SSMS | 2.8 | QuerySprint Labs | Free tier | 8 | 0 | Corporate Applications | Browser sign-up | Supported | Sends query text and first 50 result rows to vendor cloud |
| TL-11 | SQL Server Maintenance Solution (Hallengren) | 2025 | Ola Hallengren | Open source, MIT | 31 |   | Database Services | Download | Supported | Server-side scripts |
| TL-12 | First Responder Kit | 2025 | Brent Ozar Unlimited | Open source, MIT | 26 |   | Database Services | Download | Supported | Server-side scripts |
| TL-13 | Microsoft ODBC Driver for SQL Server | 18 | Microsoft | Free, Microsoft terms | 112 |   | All | Image | Supported |   |
| TL-14 | SQL Server Native Client | 11.0 | Microsoft | Free, Microsoft terms | 19 |   | Corporate Applications, Store Systems | Image | Ended 7/12/2022 | On application servers |

**Sheet: Field notes**

| What the columns mean |   |
|---|---|
| Column | Meaning |
| Env | Prod, DR, QA or Dev. DR is a standby copy of production. |
| Package / in-house | Package: the database belongs to an application we bought. In-house: we built the application or chose the database ourselves. |
| Data class held | Highest INF-ST-01 class of the data in the database today. Properly masked and synthetic data is Internal. |
| Encryption at rest | TDE: encrypted by the database engine. Volume: encrypted by the storage or operating system. None: not encrypted. |
| Non-prod data source | Full prod copy: unmasked restore. Masked copy: masked before load. Synthetic: generated. Vendor sample: shipped by the vendor. |
| Oracle options in use | From DBA\_FEATURE\_USAGE\_STATISTICS, checked 11/24/2026. |
| Seats owned | Filled in only where the license is counted by user. |
| Status | Decommissioned entries stay on the list for 12 months for audit. |
| Size GB | Data and log, rounded. |

## IA-2026-14\_Database\_Software\_Audit.pdf

[Open the file](inputs/IA-2026-14_Database_Software_Audit.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Internal Audit  IA-2026-14  Confidential
Page 1
Internal Audit Report IA-2026-14
Database Software: Acquisition and Use
Issued
October 30, 2026
Issued to
Ronald Stewart, Director, Data Platforms
Copies
Steven Myers, Elijah Howard, Kavita Thibodeaux
Prepared by
Charlotte Barnes, Manager, Internal Audit
Fieldwork
August 31 to September 25, 2026
Rating
Needs improvement
Scope
We tested whether database software is acquired, licensed and used under DBS-ST-03 v2.1, and whether that
standard is enough to protect information about our customers, pharmacy patients and 3,400 employees. We tested 20
instances and all database tools found by the endpoint scan. Instance names below are from that sample.
Findings
1  The standard allows unsupported versions. High. Clause 4.2 approves any version with "any form of support"
and sets no point at which teams must stop building on it. BPT-SQL-09 (SQL Server 2012), BPT-MY-03
(MySQL 5.7) and BPT-ORA-04 (Oracle 12.1) no longer get security fixes. Two of the three hold Restricted
data.
Agreed action: define version status by end of security fixes, and give every product and version on the list a status.
2  Editions are used outside their license or their limits. High. BPT-SQL-12 runs cash office reconciliation in
production on SQL Server Developer Edition. The vendor's terms do not allow that, and clause 6.3 does.
Express runs catering orders, which hold customer names and addresses, with no database encryption available
in that edition.
Agreed action: state where each edition may be used. Remove the pilot allowance.
3  Production data is copied to QA unmasked. High. BPT-SQL-31 holds a full HR and payroll copy, not
encrypted, made for a payroll test in January. BPT-PG-02 holds 412,000 loyalty members. Clause 7.2 allows
such copies and sets no removal date.
Agreed action: require masking before data leaves production, say what must be masked, and say who confirms it
was done.
4  Free and trial tools arrive without review. Medium. Clause 5.1 exempts them. Three staff use repeated trials of
Navicat. Eight use a query extension that sends query text and result rows to its maker. Neither was seen by
Information Security or Procurement.
Agreed action: put all database software through one request, whatever it costs.
5  License use is not checked. Medium. Toad for Oracle has nine installs against six seats. Diagnostics Pack and
Tuning Pack are in use on BPT-ORA-01 and no license for either is on file.
Agreed action: require a license before an option is turned on. Reconcile installs and options to licenses at least twice
a year.
6  Exceptions do not end. Medium. Four exceptions from 2022 to 2024 are open with no owner or end date. There
is no register.

--- page 2 of 2 ---
Internal Audit  IA-2026-14  Confidential
Page 2
Agreed action: set a maximum term, an approver and a register.
Management response
R. Stewart accepts all six findings. Version 3.0 of DBS-ST-03 will be published by January 29, 2027. Internal Audit
will test against it in the third quarter of 2027.
```

## INF-ST-01\_Data\_Classification\_v4.0.pdf

[Open the file](inputs/INF-ST-01_Data_Classification_v4.0.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
INF-ST-01 v4.0  Internal
Page 1
INF-ST-01 Data Classification Standard
Version
4.0
Effective
April 1, 2026
Owner
Elijah Howard, Information Security Manager
Privacy contact
Agnieszka Bishop, Privacy Officer
1. Classes
Class
What it is
Examples at Ash Creek
Public
Meant for anyone to see
Weekly circular, store hours, published recipes
Internal
For staff. Little harm if it gets out
Shelf prices in effect, delivery routes, item movement,
signage content, masked or synthetic data
Confidential
Harm to a customer, an employee or
the company if it gets out
Customer name, phone, email, address, loyalty number and
purchases. Employee photos and schedules. Card tokens.
Supplier costs, unpublished promotions, lease terms
Restricted
Law or contract sets how we protect
it, or exposure could lead to identity
theft or medical harm
Prescription and immunization records. Social Security,
driver's license and bank account numbers. Payroll and
garnishment records. Workers' compensation claims
A database takes the class of the most sensitive data in it.
2. Minimum protection
Control
Public
Internal
Confidential
Restricted
Encrypted at rest
(database, file or volume)
No
No
Recommended
Required
Encrypted in transit
No
Recommended
Required, TLS 1.2 or later
Required, TLS 1.2 or later
Use in non-production
Yes
Yes
Masked only, from
February 1, 2027
Masked only, from February
1, 2027
Sent to a vendor
Yes
Under contract
Contract with security
terms
Contract with security terms.
Business associate
agreement for patient data
Access
Open
Staff
Named roles
Named people, reviewed
quarterly
3. Card numbers
Ash Creek does not store full payment card numbers. Registers send them encrypted to the processor and
we keep the token. A full card number found in any database is reported to Information Security the same
day.

--- page 2 of 2 ---
INF-ST-01 v4.0  Internal
Page 2
4. Laws and rules behind the classes
Source
Covers
HIPAA Security Rule, 45 CFR Part 164 Subpart C
Patient data in pharmacy systems
Conn. Gen. Stat. § 42-471
Safeguarding personal information, and a published policy for
Social Security numbers
Conn. Gen. Stat. § 36a-701b
Notice of a breach of personal information
PCI DSS
Payment card data and the systems around it
5. Reporting
Suspected exposure of Confidential or Restricted data is reported to Information Security at
security@ashcreekmarkets.com or extension 4911 right away. Do not delete anything first.
```

## TGC\_Minutes\_2026-11-19.pdf

[Open the file](inputs/TGC_Minutes_2026-11-19.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Ash Creek Markets, Inc.  Technology Governance Committee  November 19, 2026
Page 1
Technology Governance Committee: Minutes
Date
Thursday, November 19, 2026, 1:00 to 2:35 PM, Room 4B, Bridgeport support center
Chair
Steven Myers, Chief Information Officer
Present
Ronald Stewart (Data Platforms), Clyde Gardner (Database Services), Elijah Howard (Information
Security), Agnieszka Bishop (Privacy), Kavita Thibodeaux (Procurement), David Boudreaux
(Pharmacy Systems), Thomas Dominguez (Store Systems), Charlotte Barnes (Internal Audit,
observer)
Next meeting
Thursday, December 17, 2026
1. Minutes of October 15
Approved without change.
2. Store network refresh
T. Dominguez: 19 of 27 stores done. The other eight move to after the holidays because of the register
freeze, November 20 to January 4. No decision needed.
3. Database Software Standard, DBS-ST-03
R. Stewart and C. Gardner took the committee through audit report IA-2026-14 and the inventory. The
committee agreed the decisions below for version 3.0. Final text comes back for approval on December
17. Version 3.0 is published by January 29, 2027 and takes effect February 1, 2027. Anything in v2.1 that
these decisions do not touch stands.
3.1  Version status. Each version is rated by the time from the effective date to the date its security fixes
end, under the support we hold (lifecycle register). 24 months or more: Approved. At least 12 but
less than 24 months: Contained, meaning what is running may stay but nothing new is built on it.
Less than 12 months, or already past: Retire. A version Database Services has not finished
evaluating is Under evaluation, and only Database Services may run it, without company data.
Managed services with no end date are Approved. Ratings are redone at each annual review.
3.2  Products. SQL Server, Azure SQL Database and PostgreSQL are the products for anything we build
or choose ourselves. Oracle Database, MySQL, MariaDB and MongoDB are allowed only where a
purchased package requires them. Any other database engine is a new product and needs this
committee.
3.3  Editions. Developer Edition is for non-production only, with no pilot allowance. Express may be used
in production only for Public or Internal data. Microsoft Access may hold only Public or Internal data.
DR counts as production.
3.4  Paid options. An option or pack may be turned on only if we hold a license for it, in every
environment.
3.5  Requests. Every request goes through the same form, whatever the price. That includes free, open
source and trial software, cloud services, drivers and extensions. Cost means three-year cost:
license, support and hosting. A request goes to the highest lane that any one test puts it in.

--- page 2 of 3 ---
Ash Creek Markets, Inc.  Technology Governance Committee  November 19, 2026
Page 2
Lane
Three-year cost
Data it will store,
read or send
Other test
Who approves
Target
1
Up to $5,000
Public or Internal
Manager, Database Services
5 business
days
2
Over $5,000, up to
$50,000
Confidential
Manager, Database
Services, Information
Security and Procurement
15 business
days
3
Over $50,000
Restricted
New
database
engine
This committee, after lane 2
review
Next monthly
meeting
More seats or cores of a product already on the approved list, for the same use, are judged on cost alone.
3.6  Non-production data. No Confidential or Restricted data in a non-production database unless it is
masked first. Restricted data is encrypted at rest in every environment.
3.7  Tools. A client tool, driver or script set is Approved if the vendor or project still supports it, we hold a
license that fits our use, and Information Security has passed it. Installs may not exceed the seats
we own. Otherwise it is Not permitted, or Retire if it was once approved or came with our standard
image.
3.8  Exceptions. In writing, with a reason, compensating controls, one named owner and an end date no
more than 12 months out. One renewal at most. The CIO approves any exception involving
Restricted data, after Information Security and Privacy have commented. The Manager, Database
Services and the Information Security Manager jointly approve the rest. Database Services keeps
the register and reports it here each quarter. All exceptions granted under earlier versions lapse on
February 1, 2027.
3.9  Dates for what we already have. These are the dates gaps must be closed. An item with several
gaps keeps a date for each.
Gap on February 1, 2027
Close by
Unlicensed option or pack turned on
February 1, 2027
Unmasked Confidential or Restricted data in non-production
February 26, 2027
Restricted data not encrypted at rest
March 31, 2027
Developer Edition in production, or Express in production with Confidential or Restricted
data
March 31, 2027
Tool that is unlicensed, over its seat count, unsupported or refused by Information
Security
March 31, 2027
Retire version, security fixes already ended, Restricted data
April 30, 2027
Access file holding Confidential or Restricted data
June 30, 2027
Retire version, security fixes already ended, all other data
July 30, 2027
Retire version, security fixes still running on February 1
The date its security fixes end
Oracle, MySQL, MariaDB or MongoDB under an in-house application
December 31, 2027
3.10  SQL Server 2016. K. Thibodeaux has a quote for Extended Security Updates. Declined. The money
goes to the moves.
3.11  Scope. Databases sealed inside store equipment that the vendor maintains and we cannot reach
(registers, scales, fuel controllers) are out. The servers behind them are in.

--- page 3 of 3 ---
Ash Creek Markets, Inc.  Technology Governance Committee  November 19, 2026
Page 3
3.12  Review. Every year, effective each February 1, and sooner if a vendor changes its support dates or
license terms.
4. Titles
For all IT standards: the IT Steering Committee became this committee in 2025, and Database
Administration is now Database Services. Update both wherever a standard is reissued.
5. Actions
Action
Owner
Due
Circulate decisions on DBS-ST-03 to affected teams, collect comments
C. Gardner
December 4
Version 3.0 final draft and gap list to the committee
R. Stewart
December 15
Store refresh dates for remaining eight stores
T. Dominguez
January 14
```

## Vendor\_Lifecycle\_Register\_2026-12-01.xlsx

[Open the file](inputs/Vendor_Lifecycle_Register_2026-12-01.xlsx) · Excel workbook, 7 KB

**Sheet: Lifecycle**

| Vendor lifecycle register, checked against vendor pages 12/01/2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Vendor | Product | Version | Security fixes end, under the support we hold | Basis | Database Services evaluation |
| Microsoft | SQL Server | 2012 | 2022-07-12 | Extended support end | Complete |
| Microsoft | SQL Server | 2014 | 2024-07-09 | Extended support end | Complete |
| Microsoft | SQL Server | 2016 | 2026-07-14 | Extended support end. ESU offered at extra cost, not purchased | Complete |
| Microsoft | SQL Server | 2017 | 2027-10-12 | Extended support end | Complete |
| Microsoft | SQL Server | 2019 | 2030-01-08 | Extended support end | Complete |
| Microsoft | SQL Server | 2022 | 2033-01-11 | Extended support end | Complete |
| Microsoft | SQL Server | 2025 | 2036-01-06 | Extended support end | In progress, target Q2 2027 |
| Microsoft | Azure SQL Database | Managed | No fixed date | No version end date, patched by Microsoft | Complete |
| Oracle | Oracle Database | 12.1.0.2 | 2022-07-31 | Extended Support end | Complete |
| Oracle | Oracle Database | 19c | 2029-12-31 | Premier Support end. Extended Support costs extra, not purchased | Complete |
| PostgreSQL Global Dev. Group | PostgreSQL | 13 | 2025-11-13 | Community final release | Complete |
| PostgreSQL Global Dev. Group | PostgreSQL | 14 | 2026-11-12 | Community final release | Complete |
| PostgreSQL Global Dev. Group | PostgreSQL | 15 | 2027-11-11 | Community final release | Complete |
| PostgreSQL Global Dev. Group | PostgreSQL | 16 | 2028-11-09 | Community final release | Complete |
| PostgreSQL Global Dev. Group | PostgreSQL | 17 | 2029-11-08 | Community final release | Complete |
| PostgreSQL Global Dev. Group | PostgreSQL | 18 | 2030-11-14 | Community final release | Complete |
| Oracle | MySQL | 5.7 | 2023-10-31 | End of life | Complete |
| Oracle | MySQL | 8.0 | 2026-04-30 | End of life | Complete |
| Oracle | MySQL | 8.4 LTS | 2029-04-30 | LTS premier period end | Complete |
| MariaDB Foundation | MariaDB | 10.6 | 2026-07-06 | Community maintenance end | Complete |
| MariaDB Foundation | MariaDB | 10.11 | 2028-02-16 | Community maintenance end | Complete |
| MongoDB, Inc. | MongoDB | 6.0 | 2025-07-31 | End of life. None left here | Complete |
| MongoDB, Inc. | MongoDB | 7.0 | 2027-08-31 | End of life | Complete |
| MongoDB, Inc. | MongoDB | 8.0 | 2029-10-31 | End of life | Complete |
| Microsoft | Microsoft Access | Microsoft 365 | No fixed date | Current with the Microsoft 365 subscription | Complete |
