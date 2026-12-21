# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DBS-ST-03\_Database\_Software\_Standard\_v3.0\_Draft.docx

[Open the file](output/DBS-ST-03_Database_Software_Standard_v3.0_Draft.docx) · Word document, 48 KB

| **Document no.** | DBS-ST-03                                           | **Version**     | 3.0                                       |
|------------------|-----------------------------------------------------|-----------------|-------------------------------------------|
| **Status**       | Draft for approval                                  | **Effective**   | February 1, 2027                          |
| **Owner**        | Manager, Database Services                          | **Approved by** | Technology Governance Committee (pending) |
| **Applies to**   | All business units, stores, contractors and vendors | **Next review** | February 1, 2028                          |

#### 1. Purpose

This standard says which database software Ash Creek Markets uses, how to request something new, and how database software must be used and protected once it is installed.

“Must” and “must not” are rules. “May” means it is allowed. If you cannot follow a rule, you need an approved exception under section 9.

| **If you want to know**                                    | **Go to**                             |
|------------------------------------------------------------|---------------------------------------|
| Whether the database or tool you have is allowed           | Appendix A                            |
| How to get something new, including a free tool or a trial | Clause 5.1 and the form in Appendix B |
| Whether you may copy production data for a test            | Clauses 7.2 and 7.6 to 7.8            |
| When something that is not allowed has to be fixed or gone | Clause 10.5                           |
| What to do if you cannot meet a rule                       | Section 9                             |

#### 2. Scope

2.1 This standard covers database servers, cloud database services, Microsoft Access files, and the tools, drivers, extensions and script sets used with them. It covers them whenever they are used for company business, on company equipment or on a vendor’s.

2.2 It applies to employees, contractors and vendors who request, buy, install, administer or connect to company databases.

2.3 Backup and recovery are covered by DBS-ST-05. Patching is covered by DBS-ST-07. Database accounts and privileges are covered by IAM-ST-02. Those standards are not repeated here.

2.4 Databases sealed inside store equipment that the vendor maintains and we cannot reach, such as registers, scales and fuel controllers, are not covered. The servers behind that equipment are covered.

#### 3. Definitions

| **Term**             | **Meaning**                                                                                                                                                                                                                                                                           |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Application owner    | The person in the owning team who answers for an application and its data.                                                                                                                                                                                                            |
| Client tool          | A tool, driver, extension or script set used to query, administer or move data in a database.                                                                                                                                                                                         |
| Data class           | Public, Internal, Confidential or Restricted, as defined in INF-ST-01. For example, customer names and phone numbers are Confidential. Prescription records, Social Security numbers and payroll records are Restricted. A database takes the class of the most sensitive data in it. |
| Database software    | A database engine, a managed cloud database, a Microsoft Access file, or a client tool.                                                                                                                                                                                               |
| Edition              | The vendor’s packaging of a product, which sets its features and license terms.                                                                                                                                                                                                       |
| In-house application | An application we built, or one where we chose the database ourselves.                                                                                                                                                                                                                |
| Masked data          | Data changed under clauses 7.6 and 7.7 so that the real values cannot be seen or recovered. Masked data is Internal.                                                                                                                                                                  |
| Non-production       | Development, test, QA and training databases.                                                                                                                                                                                                                                         |
| Option or pack       | An extra feature of a database product that needs its own license.                                                                                                                                                                                                                    |
| Production           | Any database that the business relies on for daily operations. A disaster recovery (DR) copy is production. So is a pilot that handles real business work.                                                                                                                            |
| Purchased package    | An application we bought that comes with, or needs, a particular database.                                                                                                                                                                                                            |
| Security fixes end   | The last date the vendor or project supplies security fixes for a version under the support we hold. Extra support we could buy but have not bought does not count.                                                                                                                   |
| Three-year cost      | License, support and hosting for three years, added together.                                                                                                                                                                                                                         |

#### 4. Approved database software

4.1 Only a product and version marked Approved in Appendix A may be installed for new work, and only within the limits shown there. Software that is not in Appendix A must not be installed until a request for it is approved under section 5.

4.2 Every version of a database product has one status. It is set by the time from the effective date of this standard to the date the version’s security fixes end.

| **Status**           | **Time until security fixes end**                        | **What it means for you**                                                                                                     |
|----------------------|----------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| **Approved**         | 24 months or more, or a managed service with no end date | You may use it for new and existing work.                                                                                     |
| **Contained**        | At least 12 months but less than 24                      | What is already running may stay. Nothing new may be built on it.                                                             |
| **Retire**           | Less than 12 months, or already past                     | Nothing new may be built on it. What is running must be moved to an Approved version, or removed, by the date in clause 10.5. |
| **Under evaluation** | Database Services has not finished evaluating it         | Only Database Services may run it, and it must not hold company data.                                                         |

4.3 Database Services keeps Appendix A. It must rate every version again at each annual review (clause 10.3).

4.4 Every database must have an entry in the database inventory before it goes live. The entry must name the application, the owning team and the data class.

4.5 SQL Server, Azure SQL Database and PostgreSQL are the products for anything we build or choose ourselves. In-house applications must use one of these three. Microsoft Access is allowed only within clause 6.8.

4.6 Oracle Database, MySQL, MariaDB and MongoDB may be used only where a purchased package requires them. They must not be used under an in-house application.

4.7 Any other database engine is a new product. It must not be installed or subscribed to until the Technology Governance Committee approves it.

4.8 A client tool is Approved only if all three of these are true:

- The vendor or project still supports it.

- We hold a license that fits how we use it.

- Information Security has passed it.

Otherwise its status is Retire if it was once approved or came with our standard image, or Not permitted if it was not. A Retire or Not permitted tool must not be installed, and must be removed by the date in clause 10.5.

4.9 The number of installs of a tool must not exceed the number of seats we own.

#### 5. Requesting and acquiring software

5.1 Every request for database software must be made on the form in Appendix B, whatever the price. That includes free, open source and trial software, cloud services, drivers and extensions. The request must be approved before anyone buys, downloads, signs up for or installs the software. Send the form to Database Services at dba@ashcreekmarkets.com.

5.2 Purchases must be placed through Procurement on a purchase order. Personal cards and expense reports must not be used.

5.3 Licenses must be registered to Ash Creek Markets, Inc. and not to an individual.

5.4 Installation media and license keys must be kept in the software library. Keys must not be stored in email, tickets or shared folders.

5.5 Every request is tested on cost, on data and on whether it is a new database engine. It goes to the highest lane that any one test puts it in. For example, a free tool that will read prescription records goes to lane 3.

| **Lane** | **Three-year cost**          | **Data it will store, read or send** | **Other test**      | **Who approves**                                                         | **Target**           |
|----------|------------------------------|--------------------------------------|---------------------|--------------------------------------------------------------------------|----------------------|
| **1**    | Up to \$5,000                | Public or Internal                   |                     | Manager, Database Services                                               | 5 business days      |
| **2**    | Over \$5,000, up to \$50,000 | Confidential                         |                     | All three: Manager, Database Services; Information Security; Procurement | 15 business days     |
| **3**    | Over \$50,000                | Restricted                           | New database engine | Technology Governance Committee, after lane 2 review                     | Next monthly meeting |

5.6 More seats or cores of a product already approved in Appendix A, for the same use, still need a request. It is judged on cost alone.

5.7 Only Procurement may accept license terms for the company. That includes click-through terms and the terms of free tiers.

5.8 Before Procurement signs a contract for database software, the contract must include:

- a cap on price increases at renewal

- the return of our data when we leave

- at least 30 days’ notice of any license audit.

5.9 Where a vendor will host the software, or the software sends our data to a vendor, Information Security must have all of these before the request is approved:

- a SOC 2 Type II report less than 12 months old

- single sign-on with multi-factor authentication (MFA)

- encryption in transit with TLS 1.2 or later

- our data kept in the United States

- a commitment to tell us of a breach within 72 hours

- a commitment to delete our data within 30 days of the contract ending, and to confirm it in writing.

5.10 Software must be downloaded only from the publisher’s site or our software library. The person who downloads it must check the publisher’s hash or signature before it is installed.

#### 6. Using database software

6.1 Database software must be installed by Database Services or, for client tools, by the Service Desk. Local administrator rights must not be granted so that a user can install a database tool.

6.2 Software must be used within its license terms.

6.3 SQL Server Developer Edition must be used for non-production only. There is no allowance for pilots.

6.4 SQL Server Express may be used in production only where the database holds Public or Internal data and nothing more sensitive.

6.5 Production and non-production databases must not share a server instance.

6.6 Connection strings and scripts must not contain passwords in clear text. Credentials must be held in the company vault.

6.7 Within 30 days of software no longer being used, it must be uninstalled, its inventory entry closed and its license returned to the pool.

6.8 A Microsoft Access file must hold only Public or Internal data.

6.9 An option or pack must not be turned on in any environment unless we already hold a license for it.

6.10 Each edition must be used only where Appendix A allows it. An edition that is not listed there needs a request.

#### 7. Protecting information

7.1 Data must be handled according to its class under INF-ST-01, Data Classification Standard.

7.2 Confidential or Restricted data must not be held in a non-production database unless it has been masked first. It must be masked before it leaves production. This applies to every copy, including one made to troubleshoot or test.

7.3 Connections to databases holding Confidential or Restricted data must be encrypted in transit with TLS 1.2 or later.

7.4 Query results and exports holding Confidential or Restricted data must be saved only to company-managed locations and must be deleted when no longer needed.

7.5 Storage that held company data must be wiped or destroyed under INF-ST-04 before it is reused or disposed of.

7.6 These must be masked:

- names, street addresses, phone numbers and email addresses

- dates of birth

- Social Security, driver’s license and bank account numbers

- prescription, loyalty and employee numbers

- photos

- any other value that is Confidential or Restricted under INF-ST-01, such as card tokens, supplier costs, unpublished promotions and lease terms.

Free-text notes must be cleared.

7.7 Masking must be one-way. It must not be possible to turn masked data back into the original. A lookup table that links the two must not be kept in non-production.

7.8 A database administrator must run the masking. Before the copy is opened to testers, the application owner must check it and sign that the masking was done. The sign-off must give the date the copy will be removed or replaced, and the copy must be removed or replaced by then. Database Services must keep the sign-off with the inventory entry.

7.9 Restricted data must be encrypted at rest in every environment. The encryption may be in the database, the file or the volume.

7.10 Patient data must not go to any vendor until a business associate agreement with that vendor is signed. Support cases count. Trace files, dumps and screenshots sent to a vendor are patient data if a patient’s details are in them.

#### 8. Responsibilities

| **Role**                        | **Responsibility**                                                                                                                                                                                                           |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Technology Governance Committee | Approves this standard and lane 3 requests. Receives the exceptions register each quarter.                                                                                                                                   |
| Chief Information Officer       | Approves exceptions that involve Restricted data.                                                                                                                                                                            |
| Manager, Database Services      | Owns this standard and Appendix A. Approves lane 1 and, with others, lane 2 requests. Approves exceptions that do not involve Restricted data, jointly with the Information Security Manager. Keeps the exceptions register. |
| Database administrators         | Install, configure and inventory database software. Run masking. Reconcile installs and options to licenses.                                                                                                                 |
| Information Security Manager    | Reviews client tools and vendor security evidence. Approves lane 2 requests with others. Approves exceptions jointly as above, and comments on those that involve Restricted data.                                           |
| Privacy Officer                 | Comments on exceptions that involve Restricted data.                                                                                                                                                                         |
| Procurement                     | Accepts license terms, places orders and keeps purchase and license records. Approves lane 2 requests with others.                                                                                                           |
| Service Desk                    | Installs approved client tools.                                                                                                                                                                                              |
| Application owners              | Name the data class of each database. Move off Retire versions by the date in clause 10.5. Check and sign for masking.                                                                                                       |
| All users                       | Use only approved software, within its license and this standard.                                                                                                                                                            |

#### 9. Exceptions

9.1 An exception must be requested in writing from the Manager, Database Services. The request must give:

- the reason

- the controls that will reduce the risk in the meantime (compensating controls)

- one named owner

- an end date no more than 12 months out.

9.2 An exception ends on its end date. It may be renewed once, for no more than 12 months, with the same approvals.

9.3 The Chief Information Officer approves any exception that involves Restricted data, after Information Security and Privacy have commented. The Manager, Database Services and the Information Security Manager jointly approve all others.

9.4 Database Services must keep a register of exceptions and report it to the Technology Governance Committee each quarter.

9.5 All exceptions granted under earlier versions of this standard end on February 1, 2027. Anyone who still needs one must make a new request.

9.6 Asking for an exception does not pause a rule. The rule and its date apply until the exception is approved in writing.

#### 10. Compliance and review

10.1 Database Services must check the inventory against this standard once a year.

10.2 Use of database software outside this standard may lead to removal of the software, loss of access or disciplinary action under HR-POL-11.

10.3 This standard must be reviewed every year, with the result effective each February 1. It must be reviewed sooner if a vendor changes its support dates or license terms.

10.4 Every April and October, Database Services must reconcile installs and options in use to the licenses we hold, and send the result to Procurement.

10.5 Anything already in place on February 1, 2027 that does not meet this standard must be corrected by the date below. If more than one line applies, each keeps its own date. Anything installed on or after February 1, 2027 must meet this standard from its first day.

| **If, on February 1, 2027, you have**                                                          | **Close by**                                     |
|------------------------------------------------------------------------------------------------|--------------------------------------------------|
| An option or pack turned on without a license                                                  | February 1, 2027                                 |
| Unmasked Confidential or Restricted data in non-production                                     | February 26, 2027                                |
| Restricted data that is not encrypted at rest                                                  | March 31, 2027                                   |
| Developer Edition in production, or Express in production with Confidential or Restricted data | March 31, 2027                                   |
| A tool that is unlicensed, over its seat count, unsupported or refused by Information Security | March 31, 2027                                   |
| A Retire version whose security fixes have already ended, with Restricted data                 | April 30, 2027                                   |
| An Access file holding Confidential or Restricted data                                         | June 30, 2027                                    |
| A Retire version whose security fixes have already ended, with any other data                  | July 30, 2027                                    |
| A Retire version whose security fixes are still running                                        | The date its security fixes end (see Appendix A) |
| Oracle Database, MySQL, MariaDB or MongoDB under an in-house application                       | December 31, 2027                                |

#### Revision history

[TABLE]

#### Appendix A. Approved database software

As of February 1, 2027. Vendor dates checked December 1, 2026. Statuses are explained in clauses 4.2 and 4.8. If a product, version or edition is not listed here, it is not approved. Send a request (Appendix B).

##### A.1 Database products

| **Product**            | **Version**   | **Status**       | **Security fixes end** | **Limits**                                                                                               |
|------------------------|---------------|------------------|------------------------|----------------------------------------------------------------------------------------------------------|
| **SQL Server**         | 2012          | Retire           | July 12, 2022          | Move off by April 30, 2027 (Restricted data) or July 30, 2027 (all other data).                          |
| **SQL Server**         | 2014          | Retire           | July 9, 2024           | Move off by April 30, 2027 (Restricted data) or July 30, 2027 (all other data).                          |
| **SQL Server**         | 2016          | Retire           | July 14, 2026          | Move off by April 30, 2027 (Restricted data) or July 30, 2027 (all other data).                          |
| **SQL Server**         | 2017          | Retire           | October 12, 2027       | Move off by October 12, 2027.                                                                            |
| **SQL Server**         | 2019          | Approved         | January 8, 2030        | Edition limits in A.2.                                                                                   |
| **SQL Server**         | 2022          | Approved         | January 11, 2033       | Edition limits in A.2.                                                                                   |
| **SQL Server**         | 2025          | Under evaluation | January 6, 2036        | Database Services only. No company data.                                                                 |
| **Azure SQL Database** | Managed       | Approved         | No end date            | General Purpose tier.                                                                                    |
| **PostgreSQL**         | 13            | Retire           | November 13, 2025      | Move off by April 30, 2027 (Restricted data) or July 30, 2027 (all other data).                          |
| **PostgreSQL**         | 14            | Retire           | November 12, 2026      | Move off by April 30, 2027 (Restricted data) or July 30, 2027 (all other data).                          |
| **PostgreSQL**         | 15            | Retire           | November 11, 2027      | Move off by November 11, 2027.                                                                           |
| **PostgreSQL**         | 16            | Contained        | November 9, 2028       | Existing databases only.                                                                                 |
| **PostgreSQL**         | 17            | Approved         | November 8, 2029       | None.                                                                                                    |
| **PostgreSQL**         | 18            | Approved         | November 14, 2030      | None.                                                                                                    |
| **Oracle Database**    | 12.1          | Retire           | July 31, 2022          | Purchased packages only. Move off by April 30, 2027 (Restricted data) or July 30, 2027 (all other data). |
| **Oracle Database**    | 19c           | Approved         | December 31, 2029      | Purchased packages only. Edition limits in A.2.                                                          |
| **MySQL**              | 5.7           | Retire           | October 31, 2023       | Purchased packages only. Move off by April 30, 2027 (Restricted data) or July 30, 2027 (all other data). |
| **MySQL**              | 8.0           | Retire           | April 30, 2026         | Purchased packages only. Move off by April 30, 2027 (Restricted data) or July 30, 2027 (all other data). |
| **MySQL**              | 8.4 LTS       | Approved         | April 30, 2029         | Purchased packages only.                                                                                 |
| **MariaDB**            | 10.6          | Retire           | July 6, 2026           | Purchased packages only. Move off by April 30, 2027 (Restricted data) or July 30, 2027 (all other data). |
| **MariaDB**            | 10.11         | Contained        | February 16, 2028      | Purchased packages only. Existing databases only.                                                        |
| **MongoDB**            | 7.0           | Retire           | August 31, 2027        | Purchased packages only. Move off by August 31, 2027.                                                    |
| **MongoDB**            | 8.0           | Approved         | October 31, 2029       | Purchased packages only.                                                                                 |
| **Microsoft Access**   | Microsoft 365 | Approved         | No end date            | Public or Internal data only.                                                                            |

“Purchased packages only” also means that a MySQL, MariaDB, MongoDB or Oracle database under an in-house application must be moved by December 31, 2027, or by the date above if that is earlier.

##### A.2 Editions

| **Product**                 | **Edition**        | **Production and DR**             | **Non-production**                |
|-----------------------------|--------------------|-----------------------------------|-----------------------------------|
| **SQL Server**              | Enterprise         | Yes                               | Yes                               |
| **SQL Server**              | Standard           | Yes                               | Yes                               |
| **SQL Server**              | Developer          | No                                | Yes                               |
| **SQL Server**              | Express            | Only with Public or Internal data | Yes                               |
| **Azure SQL Database**      | General Purpose    | Yes                               | Yes                               |
| **Oracle Database 19c**     | Enterprise         | Yes, for purchased packages       | Yes, for purchased packages       |
| **Oracle Database 19c**     | Standard Edition 2 | Yes, for purchased packages       | Yes, for purchased packages       |
| **PostgreSQL**              | Community          | Yes                               | Yes                               |
| **MySQL, MariaDB, MongoDB** | Community          | Yes, for purchased packages       | Yes, for purchased packages       |
| **Microsoft Access**        | Microsoft 365      | Only with Public or Internal data | Only with Public or Internal data |

Every “Yes” is subject to the version’s status in A.1. Options and packs may be turned on only if we hold a license for them (clause 6.9). Non-production data must be masked (clause 7.2).

##### A.3 Client tools, drivers and scripts

| **Tool**                                         | **Version** | **Status**    | **Limits**                                                                      |
|--------------------------------------------------|-------------|---------------|---------------------------------------------------------------------------------|
| **SQL Server Management Studio**                 | 21          | Approved      | Each extension needs its own request.                                           |
| **Oracle SQL Developer**                         | 24.3        | Approved      | None.                                                                           |
| **Toad for Oracle Professional**                 | 2025        | Approved      | Named users with a seat only.                                                   |
| **SQL Toolbelt Essentials**                      | Current     | Approved      | Named users with a seat only.                                                   |
| **DBeaver Community**                            | 25.3        | Approved      | None.                                                                           |
| **pgAdmin 4**                                    | 9           | Approved      | None.                                                                           |
| **MongoDB Compass**                              | 1.46        | Approved      | None.                                                                           |
| **SQL Server Maintenance Solution (Hallengren)** | 2025        | Approved      | Database Services only. Runs on servers.                                        |
| **First Responder Kit**                          | 2025        | Approved      | Database Services only. Runs on servers.                                        |
| **Microsoft ODBC Driver for SQL Server**         | 18          | Approved      | None.                                                                           |
| **Azure Data Studio**                            | 1.52        | Retire        | Remove by March 31, 2027. Use SQL Server Management Studio, pgAdmin or DBeaver. |
| **SQL Server Native Client**                     | 11.0        | Retire        | Remove by March 31, 2027. Use ODBC Driver 18.                                   |
| **Navicat Premium**                              | 17          | Not permitted | Remove by March 31, 2027. Use DBeaver, pgAdmin or MongoDB Compass.              |
| **QuerySprint extension for SSMS**               | 2.8         | Not permitted | Remove by March 31, 2027. There is no approved replacement.                     |

#### Appendix B. Database software request

One form for every request, whatever the price. Send it to Database Services at dba@ashcreekmarkets.com. Do not buy, download, sign up for or install anything until it is approved.

| **Requester** |     | **Date**                |     |
|---------------|-----|-------------------------|-----|
| **Team**      |     | **Cost center**         |     |
| **Product**   |     | **Edition and version** |     |

[TABLE]

| **Three-year cost**    | **License** | **Support** | **Hosting** | **Total** |
|------------------------|-------------|-------------|-------------|-----------|
| **Amount, US dollars** |             |             |             |           |

Lane (the highest any one test gives) ☐ 1: up to \$5,000, Public or Internal data ☐ 2: over \$5,000 to \$50,000, or Confidential data ☐ 3: over \$50,000, Restricted data or a new database engine

| **Lane** | **Approver**                                | **Approve or decline** | **Name and signature** | **Date** |
|----------|---------------------------------------------|------------------------|------------------------|----------|
| **All**  | **Manager, Database Services**              |                        |                        |          |
| **2, 3** | **Information Security**                    |                        |                        |          |
| **2, 3** | **Procurement**                             |                        |                        |          |
| **3**    | **Technology Governance Committee (Chair)** |                        |                        |          |

## DBS-ST-03\_v3.0\_Gap\_List.xlsx

[Open the file](output/DBS-ST-03_v3.0_Gap_List.xlsx) · Excel workbook, 17 KB

**Sheet: Gap list**

| DBS-ST-03 v3.0 gap list |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 35 items (30 databases, 5 tools) with 40 gaps. Inventory as of December 1, 2026, measured against v3.0 as it takes effect February 1, 2027. Sorted on each item’s earliest date. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Confidential. Contains server names. Do not post with the standard or send to vendors. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Earliest close-by | ID | Database or tool | What it is | Env | Package or in-house | Data class | Owning team | What is wrong | v3.0 clause | What has to happen | Close by: gap 1 | Close by: gap 2 | Status |
| 2027-02-01 | DB-101 | BPT-ORA-01 | DispensePoint 9 (pharmacy dispensing)<br>Oracle Database 19c Enterprise | Prod | Package | Restricted | Pharmacy Systems | Diagnostics Pack and Tuning Pack are in use. We hold no license for either. | 6.9 | 1. Before February 1, set CONTROL\_MANAGEMENT\_PACK\_ACCESS to NONE on this database and switch off both packs for it in Oracle Enterprise Manager (OEM).<br>2. Stop the AWR and ADDM reports and SQL Tuning Advisor runs. Give on-call Statspack instead.<br>3. Check DBA\_FEATURE\_USAGE\_STATISTICS a week … | 2027-02-01 |   | Open |
| 2027-02-26 | DB-154 | BPT-SQL-31 | HR &amp; payroll<br>SQL Server 2022 Developer | QA | Package | Restricted | Corporate Applications | 1. Full, unmasked production copy with Restricted data in QA.<br>2. Restricted data is not encrypted at rest. | 1. 7.2<br>2. 7.9 | The January 2026 payroll test is over. Delete the copy with its backups and exports. Done by February 26, this closes both gaps.<br>If QA is still needed, reload it masked before the data leaves production, with the application owner’s sign-off (7.8). Masked data is Internal, so that also closes … | 2027-02-26 | 2027-03-31 | Open |
| 2027-02-26 | DB-103 | BPT-ORA-02 | DispensePoint 9 (pharmacy dispensing)<br>Oracle Database 19c Enterprise | QA | Package | Restricted | Pharmacy Systems | Full, unmasked production copy with Restricted data in QA. | 7.2 | Delete the unmasked copy made September 12, 2026, with its backups and exports. Reload from a copy masked before it leaves production. The application owner signs before testers get in (7.8).<br>DECISION: the claims switch rejects masked data. If Pharmacy Systems needs real claims, it must file an … | 2027-02-26 |   | Open |
| 2027-02-26 | DB-113 | BPT-SQL-02 | POS central sales<br>SQL Server 2019 Developer | QA | Package | Confidential | Store Systems | Full, unmasked production copy with Confidential data in QA. | 7.2 | Delete the unmasked copy and its backups. Stop the quarterly restore from the production backup and replace it with a load that is masked before it leaves production, including card tokens. The application owner signs before testers get in (7.8).<br>At 3.9 TB, start the masking job early. If it is … | 2027-02-26 |   | Open |
| 2027-02-26 | DB-130 | BPT-PG-02 | Loyalty accounts<br>PostgreSQL 17 Community | QA | In-house | Confidential | Digital &amp; Loyalty | Full, unmasked production copy with Confidential data in QA. | 7.2 | Delete the unmasked copy (412,000 member records) and its backups. Reload from a copy masked before it leaves production. The application owner signs before testers get in (7.8). If the masked load is not ready by February 26, empty the database by then and reload later. | 2027-02-26 |   | Open |
| 2027-02-26 | DB-163 | BPT-SQL-41 | Data warehouse<br>SQL Server 2022 Developer | Dev | In-house | Confidential | Corporate Applications | Full, unmasked production copy with Confidential data in Dev. | 7.2 | Delete the unmasked copy and its backups. Reload from a warehouse copy masked before it leaves production, or load a smaller masked subset. The application owner signs before developers get in (7.8).<br>At 2.7 TB, start early. If it is not ready by February 26, empty the database by then and reload … | 2027-02-26 |   | Open |
| 2027-03-31 | DB-108 | BPT-SQL-23 | Rx pickup notifications<br>SQL Server 2016 Standard | Prod | In-house | Restricted | Pharmacy Systems | 1. Restricted data is not encrypted at rest.<br>2. SQL Server 2016 is a Retire version. Security fixes ended July 14, 2026. | 1. 7.9<br>2. 4.2 | Move to SQL Server 2022 Standard with TDE turned on. Done by March 31, this closes both gaps.<br>If the move will be later than March 31, encrypt the volume (for example with BitLocker) by March 31. SQL Server 2016 Standard has no TDE. Then finish the move by April 30.<br>Extended Security Updates … | 2027-03-31 | 2027-04-30 | Open |
| 2027-03-31 | DB-125 | BPT-SQL-11\\CATER | Catering orders<br>SQL Server 2019 Express | Prod | In-house | Confidential | Store Systems | SQL Server Express in production holds Confidential data. | 6.4 | Move the catering database off Express. Choose one:<br>A. Move it to a SQL Server Standard instance. BPT-SQL-04 (2022 Standard, production, same team) is a candidate if capacity allows.<br>B. Upgrade this instance to Standard Edition in place. Standard is licensed for a minimum of four cores, so … | 2027-03-31 |   | Open |
| 2027-03-31 | DB-127 | BPT-SQL-12 | Cash office reconciliation<br>SQL Server 2022 Developer | Prod | In-house | Confidential | Store Systems | SQL Server Developer Edition is running a production application. | 6.3 | Take the application off Developer Edition. Choose one:<br>A. Move the 28 GB database to a licensed Standard instance. BPT-SQL-04 (2022 Standard, production, same team) is a candidate if capacity allows.<br>B. License four cores of SQL Server 2022 Standard and change the edition in place. First … | 2027-03-31 |   | Open |
| 2027-03-31 | DB-151 | BPT-SQL-19\\BADGE | Badge access<br>SQL Server 2019 Express | Prod | Package | Confidential | Facilities | SQL Server Express in production holds Confidential data. | 6.4 | Upgrade the instance to SQL Server 2019 Standard in place. Confirm with the badge vendor first. Standard is licensed for a minimum of four cores, so check the license pool. Version 2019 is Approved and may stay. | 2027-03-31 |   | Open |
| 2027-03-31 | TL-02 | Azure Data Studio | Client tool, version 1.52<br>Microsoft | Tool | n/a | n/a | Digital &amp; Loyalty<br>Corporate Applications | Retire tool. Microsoft stopped supporting it on February 28, 2026. 17 installs. | 4.8 | Uninstall all 17. Use SQL Server Management Studio for SQL Server and Azure SQL Database, and pgAdmin or DBeaver for PostgreSQL. Staff save their scripts, notebooks and connection lists first. Any other replacement needs a request. | 2027-03-31 |   | Open |
| 2027-03-31 | TL-04 | Toad for Oracle Professional | Client tool, version 2025<br>Quest | Tool | n/a | n/a | Pharmacy Systems<br>Database Services | Nine installs against six seats owned: three over. | 4.9 | DECISION: choose one.<br>A. Uninstall three. Oracle SQL Developer is Approved and free.<br>B. Buy three more seats. The request is judged on cost alone.<br>The subscription renews March 1, 2027 and Procurement needs the answer before then. For B, send the request by February 5 in case it goes to … | 2027-03-31 |   | Open |
| 2027-03-31 | TL-09 | Navicat Premium | Client tool, version 17<br>PremiumSoft | Tool | n/a | n/a | Digital &amp; Loyalty | Not permitted. We own no license, Information Security has not reviewed it, and three staff reinstall the 14-day trial to keep using it. | 4.8 | Uninstall all three and stop reinstalling the trial. Use DBeaver, pgAdmin or MongoDB Compass. Anyone who still needs Navicat sends a request: it must be reviewed by Information Security and bought before it is installed. | 2027-03-31 |   | Open |
| 2027-03-31 | TL-10 | QuerySprint extension for SSMS | Extension, version 2.8<br>QuerySprint Labs | Tool | n/a | n/a | Corporate Applications | Not permitted. Refused by Information Security: it sends query text and the first 50 result rows to the maker’s cloud, and the maker has no security report. Eight installs. | 4.8 | Stop using it now. Do not wait for March.<br>1. Report it to Information Security as a suspected exposure (INF-ST-01, section 5), listing the databases the eight users queried. This team runs payroll, claims and finance databases.<br>2. Do not uninstall or delete anything until Information Security … | 2027-03-31 |   | Open |
| 2027-03-31 | TL-14 | SQL Server Native Client | Driver, version 11.0<br>Microsoft | Tool | n/a | n/a | Corporate Applications<br>Store Systems | Retire driver. Microsoft support ended July 12, 2022. 19 installs on application servers. It came with our standard image. | 4.8 | List the applications and connection strings that use it on each server. Move ODBC connections to ODBC Driver 18. Driver 18 encrypts by default, so each database server needs a certificate the client trusts. Test, then uninstall.<br>Applications that connect through OLE DB need a different driver … | 2027-03-31 |   | Open |
| 2027-04-30 | DB-161 | BPT-MY-03 | Applicant tracking archive<br>MySQL 5.7 Community | Prod | In-house | Restricted | Corporate Applications | 1. MySQL 5.7 is a Retire version. Security fixes ended October 31, 2023.<br>2. MySQL is under an in-house application. It is allowed only where a purchased package requires it. | 1. 4.2<br>2. 4.6 | First ask HR and Legal whether the 2017 to 2022 applicant records still have to be kept.<br>If not, delete the archive under the retention rules and wipe the storage under INF-ST-04.<br>If so, move it to PostgreSQL 17 or SQL Server 2022, encrypted at rest.<br>Either one, done by April 30, closes … | 2027-04-30 | 2027-12-31 | Open |
| 2027-04-30 | DB-105 | BPT-ORA-04 | DispensePoint 7 history (read-only)<br>Oracle Database 12.1.0.2 Standard Edition 2 | Prod | Package | Restricted | Pharmacy Systems | Oracle Database 12.1.0.2 is a Retire version. Security fixes ended July 31, 2022. | 4.2 | Move the DispensePoint 7 history to Oracle 19c Standard Edition 2 and repoint the read-only application. First confirm with the DispensePoint vendor that version 7 runs on 19c and that our support covers the move.<br>If it does not, load the history into SQL Server 2022 or PostgreSQL 17 with a … | 2027-04-30 |   | Open |
| 2027-04-30 | DB-109 | BPT-PG-05 | Controlled-substance reporting extract<br>PostgreSQL 14 Community | Prod | In-house | Restricted | Pharmacy Systems | PostgreSQL 14 is a Retire version. Security fixes ended November 12, 2026. | 4.2 | Upgrade to PostgreSQL 17 on an encrypted volume. Rehearse on DB-110 first. Send a test file to the state monitoring program and confirm it is accepted before cutover. | 2027-04-30 |   | Open |
| 2027-04-30 | DB-159 | BPT-SQL-35 | Workers' comp &amp; incident claims<br>SQL Server 2016 Standard | Prod | Package | Restricted | Corporate Applications | SQL Server 2016 is a Retire version. Security fixes ended July 14, 2026. | 4.2 | Move to SQL Server 2022 Standard. Get the claims vendor’s supported release and a test date. Keep the volume encryption, or turn on TDE, at the new location.<br>Extended Security Updates are not an option: the committee declined them. | 2027-04-30 |   | Open |
| 2027-06-30 | DB-168 | BPTFS02 share<br>Garnish\_v3.accdb | Wage garnishment log<br>Microsoft Access (Microsoft 365) | Prod | In-house | Restricted | Corporate Applications | Access file holds Restricted data. | 6.8 | Move the log to the HR &amp; payroll package if it has a garnishment function, or else to SQL Server 2022 or Azure SQL Database, encrypted at rest. A request for new software would go to lane 3 (Restricted data), so allow for a committee meeting.<br>Check row counts, then delete Garnish\_v3.accdb. … | 2027-06-30 |   | Open |
| 2027-06-30 | DB-170 | BPTFS02 share<br>Incidents2019.accdb | Customer slip-and-fall log<br>Microsoft Access (Microsoft 365) | Prod | In-house | Confidential | Corporate Applications | Access file holds Confidential data. | 6.8 | Move the log to SQL Server 2022 or Azure SQL Database. Check row counts, then delete Incidents2019.accdb and any copies. Ask Legal first whether the original file must be held for open claims. | 2027-06-30 |   | Open |
| 2027-07-30 | DB-110 | BPT-PG-06 | Controlled-substance reporting extract<br>PostgreSQL 14 Community | Dev | In-house | Internal | Pharmacy Systems | PostgreSQL 14 is a Retire version. Security fixes ended November 12, 2026. | 4.2 | Upgrade to PostgreSQL 17. Do it before DB-109, which is due April 30, so it can serve as the rehearsal. | 2027-07-30 |   | Open |
| 2027-07-30 | DB-117 | BPT-SQL-06\\SCALES | Deli scale &amp; label management<br>SQL Server 2014 Express | Prod | Package | Internal | Store Systems | SQL Server 2014 is a Retire version. Security fixes ended July 9, 2024. | 4.2 | Schedule the vendor’s release that supports SQL Server 2022 and move to SQL Server 2022 Express. Express may stay, because the data is Internal. | 2027-07-30 |   | Open |
| 2027-07-30 | DB-120 | BPT-MY-01 | Digital signage<br>MySQL 8.0 Community | Prod | Package | Internal | Store Systems | MySQL 8.0 is a Retire version. Security fixes ended April 30, 2026. | 4.2 | Upgrade to MySQL 8.4 LTS. Get the signage vendor to confirm which release of its package supports 8.4. MySQL may stay, because a purchased package requires it. | 2027-07-30 |   | Open |
| 2027-07-30 | DB-146 | BPT-PG-09 | Perishables forecasting<br>PostgreSQL 13 Community | Dev | In-house | Internal | Supply Chain Systems | PostgreSQL 13 is a Retire version. Security fixes ended November 13, 2025. | 4.2 | Rebuild on PostgreSQL 17. Do not use 16: it is Contained, so nothing new may go on it. Production (DB-145) may stay on 16 for now, and this box becomes the test for its upgrade. | 2027-07-30 |   | Open |
| 2027-07-30 | DB-150 | BPT-MA-03 | Refrigeration monitoring<br>MariaDB 10.6 Community | Prod | Package | Internal | Facilities | MariaDB 10.6 is a Retire version. Security fixes ended July 6, 2026. | 4.2 | DECISION: ask the refrigeration vendor which databases its package supports.<br>MariaDB 10.11 is not a valid target. It is Contained, so nothing new may go on it, and no MariaDB version is Approved today.<br>A. If the vendor supports SQL Server or PostgreSQL, move to an Approved version of … | 2027-07-30 |   | Open |
| 2027-07-30 | DB-160 | BPT-SQL-09 | Lease management<br>SQL Server 2012 Standard | Prod | Package | Confidential | Corporate Applications | SQL Server 2012 is a Retire version. Security fixes ended July 12, 2022. | 4.2 | The vendor is out of business, so nobody will certify a new version.<br>1. Restore a copy on SQL Server 2022 Standard at compatibility level 110 and test it. Use a masked copy if the test is not in production.<br>2. If it works, Corporate Applications signs it off and moves it.<br>3. If it fails, … | 2027-07-30 |   | Open |
| 2027-08-31 | DB-132 | BPT-MO-01 | Online ordering<br>MongoDB 7.0 Community | Prod | In-house | Confidential | Digital &amp; Loyalty | 1. MongoDB 7.0 is a Retire version. Security fixes end August 31, 2027.<br>2. MongoDB is under an in-house application. It is allowed only where a purchased package requires it. | 1. 4.2<br>2. 4.6 | Move online ordering to PostgreSQL, SQL Server or Azure SQL Database. Done by August 31, this closes both gaps.<br>If the move will take longer, upgrade to MongoDB 8.0 by August 31. That closes gap 1 only. The move off MongoDB is still due December 31. | 2027-08-31 | 2027-12-31 | Open |
| 2027-08-31 | DB-133 | BPT-MO-02 | Online ordering<br>MongoDB 7.0 Community | QA | In-house | Internal | Digital &amp; Loyalty | 1. MongoDB 7.0 is a Retire version. Security fixes end August 31, 2027.<br>2. MongoDB is under an in-house application. It is allowed only where a purchased package requires it. | 1. 4.2<br>2. 4.6 | Same plan as DB-132, done first so it can be the test environment. Moving to the new product by August 31 closes both gaps. Upgrading to MongoDB 8.0 closes gap 1 only. | 2027-08-31 | 2027-12-31 | Open |
| 2027-10-12 | DB-123 | BPT-SQL-10 | Gift card ledger<br>SQL Server 2017 Standard | Prod | Package | Confidential | Store Systems | SQL Server 2017 is a Retire version. Security fixes end October 12, 2027. | 4.2 | Move to SQL Server 2022 Standard. Get the gift card vendor’s supported release and a test date. Check that our license covers 2022. | 2027-10-12 |   | Open |
| 2027-10-12 | DB-143 | BPT-SQL-15 | Supplier EDI<br>SQL Server 2017 Enterprise | Prod | Package | Confidential | Supply Chain Systems | SQL Server 2017 is a Retire version. Security fixes end October 12, 2027. | 4.2 | Move to SQL Server 2022 Enterprise, or Standard if no Enterprise-only features are used. Get the EDI vendor’s supported release. Upgrade DB-144 first. | 2027-10-12 |   | Open |
| 2027-10-12 | DB-144 | BPT-SQL-16 | Supplier EDI<br>SQL Server 2017 Developer | QA | Package | Internal | Supply Chain Systems | SQL Server 2017 is a Retire version. Security fixes end October 12, 2027. | 4.2 | Move to SQL Server 2022 Developer. Do it before DB-143 so the EDI package can be tested. Developer Edition is fine here, because this is QA. | 2027-10-12 |   | Open |
| 2027-11-11 | DB-126 | BPT-PG-07 | Self-checkout exception review<br>PostgreSQL 15 Community | Prod | Package | Confidential | Store Systems | PostgreSQL 15 is a Retire version. Security fixes end November 11, 2027. | 4.2 | Upgrade to PostgreSQL 17 or 18. Ask the self-checkout vendor which of the two its package supports and book the work. | 2027-11-11 |   | Open |
| 2027-12-31 | DB-134 | BPT-MY-02 | Recipe &amp; nutrition<br>MySQL 8.4 Community | Prod | In-house | Internal | Digital &amp; Loyalty | MySQL is under an in-house application. It is allowed only where a purchased package requires it. | 4.6 | Move recipe and nutrition (9 GB) to PostgreSQL, SQL Server or Azure SQL Database. Version 8.4 is in support, so the date is driven by the product rule only. | 2027-12-31 |   | Open |
| 2027-12-31 | DB-135 | BPT-MY-04 | Recipe &amp; nutrition<br>MySQL 8.4 Community | Dev | In-house | Internal | Digital &amp; Loyalty | MySQL is under an in-house application. It is allowed only where a purchased package requires it. | 4.6 | Move to the same product chosen for DB-134. Do this one first and use it to test the application changes. | 2027-12-31 |   | Open |

**Sheet: Notes**

| Notes to the gap list |   |   |   |
|---|---|---|---|
| How to read it |   |   |   |
| One line per database or tool. Where there are two gaps, they are numbered, and the clause and close-by date follow the same numbers. Close an item only when every gap on it is closed. |   |   |   |
| Every close-by date comes from clause 10.5 of v3.0. Two gaps can share one fix. Where that is so, the fix says it. |   |   |   |
| Yellow means the team has a decision to make first. |   |   |   |
| For most moves the fix names SQL Server 2022 or PostgreSQL 17. Both are Approved and already run production here. SQL Server 2019 and PostgreSQL 18 are also Approved. SQL Server 2025 is not available to teams: it is Under evaluation. |   |   |   |
| Gaps by date |   |   |   |
| Close by | Gaps | Items |   |
| February 1, 2027 | 1 | DB-101 |   |
| February 26, 2027 | 5 | DB-103, DB-113, DB-130, DB-154, DB-163 |   |
| March 31, 2027 | 10 | DB-108, DB-125, DB-127, DB-151, DB-154, TL-02, TL-04, TL-09, TL-10, TL-14 |   |
| April 30, 2027 | 5 | DB-105, DB-108, DB-109, DB-159, DB-161 |   |
| June 30, 2027 | 2 | DB-168, DB-170 |   |
| July 30, 2027 | 6 | DB-110, DB-117, DB-120, DB-146, DB-150, DB-160 |   |
| August 31, 2027 | 2 | DB-132, DB-133 |   |
| October 12, 2027 | 3 | DB-123, DB-143, DB-144 |   |
| November 11, 2027 | 1 | DB-126 |   |
| December 31, 2027 | 5 | DB-132, DB-133, DB-134, DB-135, DB-161 |   |
| Total | 40 | 35 items. An item with two gaps is counted at both dates. |   |
| Items by owning team |   |   |   |
| Team | Items | Which |   |
| Corporate Applications | 10 | DB-154, DB-159, DB-160, DB-161, DB-163, DB-168, DB-170, TL-02, TL-10, TL-14 |   |
| Database Services | 1 | TL-04 |   |
| Digital &amp; Loyalty | 7 | DB-130, DB-132, DB-133, DB-134, DB-135, TL-02, TL-09 |   |
| Facilities | 2 | DB-150, DB-151 |   |
| Pharmacy Systems | 7 | DB-101, DB-103, DB-105, DB-108, DB-109, DB-110, TL-04 |   |
| Store Systems | 8 | DB-113, DB-117, DB-120, DB-123, DB-125, DB-126, DB-127, TL-14 |   |
| Supply Chain Systems | 3 | DB-143, DB-144, DB-146 |   |
| Three tools are used by two teams each and appear under both. |   |   |   |
| Checked and not on the list |   |   |   |
| Item | ID | Why it is not a gap | Watch for |
| MariaDB 10.11, shelf labels | DB-118, DB-119 | Contained. It may stay, and a purchased package requires it. | Fixes end February 16, 2028, 15 days after the next yearly rating. Start with the vendor in 2027. |
| PostgreSQL 16 | DB-139, DB-145, DB-164 | Contained. It may stay. | Fixes end November 9, 2028. It will rate as Retire on February 1, 2028. |
| SQL Server 2025 | DB-166 | Under evaluation. Run by Database Services with synthetic data, as v3.0 allows. | No company data until it is rated Approved. |
| Bottle redemption on Express | DB-124 | Internal data, so Express is allowed in production. | Any customer data added here makes it a gap. |
| Access files with Internal data | DB-167, DB-169 | Access may hold Internal data. | Any customer or employee personal data added makes it a gap. |
| SQL Toolbelt | TL-05 | Four installs against five seats. |   |
| Confidential data without encryption at rest | DB-139 and parts of the list | INF-ST-01 recommends encryption for Confidential data but does not require it. It is required only for Restricted. |   |
| Decommissioned entries | DB-171, DB-172 | Both machines are deleted. |   |
| What the inventory cannot show |   |   |   |
| Subject | Clause | What is missing | Who can answer |
| Masking sign-offs | 7.8 | 9 non-production databases are recorded as masked copies: DB-104, DB-107, DB-116, DB-122, DB-133, DB-137, DB-142, DB-155, DB-158. The inventory does not show a sign-off, a removal date or the fields masked. | Application owners and Database Services |
| Encryption in transit | 7.3 | The inventory has no column for TLS. It is not known which Confidential and Restricted databases meet the rule. | Database Services |
| Passwords in scripts and connection strings | 6.6 | Not recorded. | Application owners |
| Open exceptions | 9.5 | Internal Audit found four from 2022 to 2024 with no owner or end date. They end February 1, 2027. Nothing supplied says what they cover, so no date here relies on one. | Database Services |
| Oracle Enterprise Manager and the product behind the SQL monitoring repository | 4.1, 4.8 | Both are in use according to the inventory (notes on DB-101 and application on DB-165), but neither is in the tool scan. They are not in Appendix A, so they need a request and an Information Security review. | Database Services |
