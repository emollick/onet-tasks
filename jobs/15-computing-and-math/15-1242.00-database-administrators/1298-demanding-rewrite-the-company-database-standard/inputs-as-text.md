# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DBS-STD-02\_Database\_Standard\_v2.3.docx

[Open the file](inputs/DBS-STD-02_Database_Standard_v2.3.docx) · Word document, 40 KB

| Document    | DBS-STD-02                                               |
|-------------|----------------------------------------------------------|
| Version     | 2.3                                                      |
| Effective   | March 18, 2019                                           |
| Owner       | Director, Database Services                              |
| Approved by | Architecture and Standards Board                         |
| Next review | March 2020                                               |
| Applies to  | All databases run by or for Dowd-Myers Food Stores, Inc. |

#### 1. Purpose

This standard sets out how databases are chosen, built, run and protected at Dowd-Myers. It supports the Information Classification Policy (IS-POL-04).

#### 2. Scope

2.1 The standard applies to production, quality assurance and development databases in Charlotte and Raleigh, and to databases in stores and distribution centers.

2.2 It does not apply to spreadsheets or to Microsoft Access files used by one person.

#### 3. Roles

3.1 Database Services builds and runs databases and keeps the inventory.

3.2 The information owner classifies the data when a database is requested. Database Services records the class the owner gives.

3.3 Application teams request changes through the service desk.

#### 4. Platforms

4.1 New databases use a platform from the table below. Version shown is the minimum.

| **Platform**                                | **Minimum version** | **Used for**                                     |
|---------------------------------------------|---------------------|--------------------------------------------------|
| Oracle Database Enterprise Edition          | 12.1                | Finance, HR, pharmacy, warehouse, data warehouse |
| Oracle Database Standard Edition 2          | 12.1                | Store and field applications                     |
| Microsoft SQL Server Standard or Enterprise | 2012                | Store systems, digital, corporate                |
| MySQL Community                             | 5.6                 | Public and internal websites                     |

4.2 Oracle Enterprise Edition is the default for finance, HR and pharmacy. Standard Edition is used elsewhere.

4.3 Oracle databases in production may run as virtual machines on ORA-VC1.

4.4 SQL Server Developer Edition or Express Edition may be used for any internal database under 300 GB in order to save license cost.

#### 5. Performance and monitoring

5.1 Every production database is registered in the monitoring console.

5.2 The on-call DBA reviews alerts each morning by 08:00.

5.3 An AWR report and an ADDM report are taken every Sunday from each production Oracle database, whatever its edition, and filed on the performance share. HRIS, Finance and Pharmacy receive a copy.

5.4 Standby databases may be opened read only for reporting so that load is taken off production.

#### 6. Test and development copies

6.1 QA databases are refreshed with a full copy of production every quarter so that testing is realistic.

6.2 Development databases may be cloned from QA on request.

6.3 QA and development databases are classed as Internal.

6.4 Where a team wants masked data, names and telephone numbers are scrambled after the refresh.

#### 7. Protecting information

7.1 Restricted information is encrypted with Transparent Data Encryption where available.

7.2 Where Transparent Data Encryption is not available, encryption in the storage array is enough.

7.3 Key files are kept in the database software home.

7.4 Payment card numbers may be stored if they are encrypted. The card security code may be kept until the order is settled and is then removed.

7.5 Social Security numbers are hashed with SHA-1 before they leave the HR system. Hashed numbers are not Restricted.

7.6 Connections that carry Restricted information use TLS 1.0 or later, or Oracle native network encryption.

7.7 Passwords are not stored in scripts. Shared DBA accounts are allowed for batch jobs.

7.8 Audit trails for logins and DBA activity are kept for 90 days.

#### 8. Getting software

8.1 Licensed database software is bought through Purchasing.

8.2 Software that is free of charge needs no request and may be installed by the team that needs it.

8.3 Optional database features may be switched on by the DBA when an application needs them.

8.4 The reseller confirms the license quantity.

8.5 Hosted database services are bought by the business department that uses them.

#### 9. Backup and retention

9.1 Full backup weekly, incremental daily, archive logs every 30 minutes.

9.2 Backups go to disk in Charlotte and are copied to Raleigh the next day.

9.3 A restore test is done once a year for each Tier 1 database.

9.4 Backups of every database are kept for 35 days. Year-end backups are kept for seven years.

9.5 Databases no longer in use stay powered on until the owner asks for removal.

#### 10. Exceptions

10.1 A department that cannot meet this standard writes to the Director, Database Services, who may allow an exception.

10.2 Exceptions are kept in the exception log.

#### 11. Review

11.1 This standard is reviewed each year.

#### Appendix A. Revision history

| **Version** | **Date**   | **Change**                                                          |
|-------------|------------|---------------------------------------------------------------------|
| 1.0         | 2011-05-02 | First issue                                                         |
| 2.0         | 2015-09-14 | Virtualization allowed; SQL Server 2012 added                       |
| 2.1         | 2016-11-07 | Standard Edition 2 replaces Standard Edition One                    |
| 2.2         | 2018-02-19 | SHA-1 hashing for extracts                                          |
| 2.3         | 2019-03-18 | MySQL added; section 7.4 for catering go-live; section 8 simplified |

## FIN-PRO-11\_Software\_Acquisition\_Procedure.pdf

[Open the file](inputs/FIN-PRO-11_Software_Acquisition_Procedure.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
FIN-PRO-11  Software Acquisition Procedure  |  Rev. 8  |  Internal
Page 1
Dowd-Myers Food Stores, Inc.
Software Acquisition Procedure
Procedure
FIN-PRO-11
Revision
8, effective October 1, 2025
Owner
Zachary Mensah, Manager, Software Asset Management
1. What counts as acquiring software
Buying, subscribing to, renewing, downloading or switching on software for company use, at any price,
including no price. A trial and a hosted service both count.
2. Steps
2.1 The requester opens a service desk ticket. Software Asset Management (SAM) checks whether the
company already owns what is needed.
2.2 Software that stores, queries or moves company data goes to the technical owner for a ruling. For
databases and database tools that is Database Services.
2.3 Hosted services and tools that send data outside the company also go to Information Security. If
health information is involved, the Privacy Officer is included.
2.4 Only SAM or the General Counsel's office accepts license terms for the company. Associates do
not accept click-through terms on the company's behalf.
2.5 SAM records the license metric, the quantity and how the quantity was counted, before an order is
placed.
3. Who approves the spending
First-year cost, including support
Approved by
Under $10,000
Department manager
$10,000 to $49,999
Director
$50,000 to $249,999
Chief Information Officer
$250,000 and over
Executive Capital Committee
3.1 One need is one purchase. Orders are not split to stay under a limit.
3.2 The Executive Capital Committee meets quarterly. Remaining 2026 meetings: June 10,
September 9, December 9. Papers are due 15 business days before.
3.3 Between meetings the Chief Information Officer and the Chief Financial Officer may approve a
purchase together when waiting would leave the company in breach of a law or a contract. The
purchase is reported at the next meeting.
4. After purchase
4.1 SAM files the contract and updates the entitlement list.
4.2 Each technical owner confirms once a year that installed software matches what is owned.

--- page 2 of 2 ---
FIN-PRO-11  Software Acquisition Procedure  |  Rev. 8  |  Internal
Page 2
Dowd-Myers Food Stores, Inc.
4.3 Letters, calls and questionnaires from a vendor about license use go to SAM. No one else replies.
Appendix A. Documents to attach to a ticket
Type
Attach
Paid license
Quote, metric definition, quantity worksheet
No-charge or open source
Link to license text, version, support end date
Hosted service
Terms, security questionnaire, data list; signed business associate agreement
where health information is involved
```

## IA-2025-31\_Database\_Controls\_Audit\_Report.pdf

[Open the file](inputs/IA-2025-31_Database_Controls_Audit_Report.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Internal Audit  |  IA-2025-31  |  Confidential
Page 1
Dowd-Myers Food Stores, Inc.
Internal Audit Report
Database Controls, report IA-2025-31
Issued
January 16, 2026
Audit manager
Curtis Brooks
Distribution
Kelly Marquez, Chief Information Officer; Linda Snyder, Director, Database Services;
Astrid Daniels, Chief Information Security Officer; Audit Committee
Fieldwork
October 20 to November 26, 2025
Summary
We looked at how the company sets and follows rules for its databases. We read DBS-STD-02,
sampled 14 production and 6 test databases, and interviewed database, application and purchasing
staff. The overall rating is Needs Significant Improvement. The standard has not been revised since
March 2019.
Management agreed to issue a revised standard by May 29, 2026, and to bring every database that
holds Restricted information into line with IS-POL-04 section 3.1 by September 30, 2026. Both dates
have been reported to the Audit Committee.
Finding 1. Restricted information is not encrypted in most databases sampled
Rating
High
What we found
Of 9 sampled databases that held Restricted information, 2 used database encryption. The
standard says encryption is used "where available", and no one could show us how
availability was decided.
Recommendation
Revise DBS-STD-02 to require Transparent Data Encryption (TDE) on all databases that
contain Restricted information.
Management
response
Agreed. Linda Snyder. Standard May 29, 2026. Databases September 30, 2026.
Finding 2. Live information is used in test databases
Rating
High
What we found
All 6 test databases sampled were refreshed from production. Two were open to contract
developers.
Recommendation
Stop using unmasked Restricted information in test and development. Consider buying a
data masking product.
Management
response
Agreed in principle. Method to be set in the revised standard.

--- page 2 of 2 ---
Internal Audit  |  IA-2025-31  |  Confidential
Page 2
Dowd-Myers Food Stores, Inc.
Finding 3. Database software past the end of vendor support
Rating
Medium
What we found
We found software no longer supported by its vendor. The standard lists minimum versions
and gives no date by which an older version must be replaced.
Recommendation
Set supported versions and a rule for replacing them ahead of the end of support.
Management
response
Agreed. Revised standard.
Finding 4. No check that database features and editions match what was bought
Rating
Medium
What we found
DBAs may switch on optional features. Purchasing relies on the reseller for quantity. Free
software is not recorded. SAM told us it had never compared Oracle's feature usage view
with the contract.
Recommendation
Require a license check before a feature, edition or product is used, and at least once a
year after that.
Management
response
Agreed. Linda Snyder and Zachary Mensah.
Finding 5. Exceptions do not end
Rating
Medium
What we found
The log holds 11 open exceptions. Six are past their end date and three never had one.
Two were signed by people no longer with the company.
Recommendation
Give every exception an end date, an owner and a substitute control. Close or renew all old
ones.
Management
response
Agreed. Revised standard, and a decision on each of the 11.
Finding 6. Classification depends on what the owner writes down
Rating
Medium
What we found
Database Services records the class given on the intake form. In 4 of 14 production
databases sampled we saw content that did not match.
Recommendation
Check content with a discovery tool and correct the inventory.
Management
response
Agreed. Astrid Daniels ran a scan in March 2026 and passed the results to Database
Services.
Follow-up
Internal Audit will test a sample of databases in October 2026. We accept a different control from the
one we recommend where management shows that it meets the policy.
```

## IS-POL-04\_Information\_Classification\_Policy.pdf

[Open the file](inputs/IS-POL-04_Information_Classification_Policy.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
IS-POL-04  Information Classification Policy  |  v5.1  |  Internal
Page 1
Dowd-Myers Food Stores, Inc.
Information Classification Policy
Policy
IS-POL-04
Version and date
5.1, effective January 12, 2026
Owner
Astrid Daniels, Chief Information Security Officer
Approved by
Executive Risk Committee
Applies to
All information held by or for Dowd-Myers Food Stores, Inc., about 14,300 associates
and 900 contract workers
1. Classes
Class
What it covers
Examples
Public
Approved for anyone
Recipes, store hours, published menus
Internal
Day-to-day business information; little
harm if it leaks
Item file, work orders, shelf plans
Confidential
Information that would harm the
company or embarrass a person
Cost files, customer contact details, loyalty history,
lease terms, payment tokens, last four digits of a card
Restricted
Information that a law or contract
requires us to protect, or that lets
someone steal an identity or money
Social Security and other government ID numbers,
driver's license numbers, bank account numbers, full
payment card numbers, health information that can be
tied to a person, including prescriptions,
immunizations and injury claims
2. Classifying a database
2.1 A database takes the class of the most sensitive item it holds. Free text counts.
2.2 The class comes from the content. The owner's statement on an intake form is a starting point and
does not change what the data is.
2.3 Copies, extracts, standbys and backups keep the class of their source until every Restricted item
has been removed or changed so that it cannot be turned back.
3. Handling Restricted information in databases
3.1 It is encrypted at rest, in every environment. A data file, disk image or backup that is copied off the
server must be unreadable to the person who has it. Encryption that works only inside the storage array
does not meet this.
3.2 Keys are kept apart from the data they open. They are not kept in the same backup as the data.
3.3 It is encrypted on every network, inside and outside the company.
3.4 Access is limited to people whose job needs it, under a named account, and is logged.
3.5 It is not kept longer than a law, a contract or a business need requires.
3.6 It is not sent to an outside company until the Information Security review is complete and the
agreements the law requires are signed.

--- page 2 of 2 ---
IS-POL-04  Information Classification Policy  |  v5.1  |  Internal
Page 2
Dowd-Myers Food Stores, Inc.
4. Standards under this policy
4.1 Departments issue standards that say how this policy is met on a given technology. A standard may
be stricter than this policy and may not be looser.
4.2 Standards are written with numbered requirements. "Shall" marks a requirement, "should" marks
advice. A requirement is worded so that someone can check whether it was met.
4.3 Standards and guidelines are class Internal. They are posted on the associate intranet and given to
suppliers who need them.
5. Exceptions
5.1 An exception is approved by the Chief Information Security Officer and the information owner
together. It names the gap, the substitute protection, the person responsible and the end date.
5.2 An exception lasts no more than 180 days. It may be renewed once.
5.3 There are no exceptions to a requirement set by law or by a contract with the payment card brands
or our card processor.
5.4 The exception log is class Confidential.
6. Legal holds
6.1 When the General Counsel's office issues a legal hold, the hold overrides retention schedules. Only
the General Counsel's office may narrow or release it, in writing.
7. Breaches of this policy
Report suspected loss or exposure of Restricted information to the Security Operations desk at once.
Associates who ignore this policy may face discipline.
```

## Oracle\_Ordering\_Document\_OD-DMF-0922.pdf

[Open the file](inputs/Oracle_Ordering_Document_OD-DMF-0922.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
OD-DMF-0922  |  Confidential
Page 1
Dowd-Myers Food Stores, Inc.
ORDERING DOCUMENT
OD-DMF-0922
Customer
Dowd-Myers Food Stores, Inc., Charlotte, North Carolina
Vendor
Oracle America, Inc.
Effective date
September 30, 2022
Governing agreement
Oracle Master Agreement US-OMA-734410
Territory
United States
A. Programs
Program
Metric
Quantity
License term
Oracle Database Enterprise Edition
Processor
88
Perpetual
Oracle Real Application Clusters
Processor
16
Perpetual
Oracle Partitioning
Processor
64
Perpetual
Oracle Diagnostics Pack
Processor
16
Perpetual
No other separately priced option or management pack is included in this order. Programs may be present in
the delivered software that Customer has not licensed.
B. Definitions and license rules
B.1 Processor is all processors where the Programs are installed or running. The number of licenses is the
total number of cores multiplied by the core processor licensing factor in the Oracle Processor Core Factor
Table in effect on the effective date, rounded up.
B.2 Options and packs. The number of licenses for an option or management pack must match the number
of licenses of the Oracle Database Enterprise Edition with which it is used, on the same servers.
B.3 Failover and standby. A standby database that is installed or running is licensed with the same metric
as the primary database, and for each option or pack in use on the standby.
B.4 Virtual servers. Customer runs Programs on VMware. The parties agree that where any Program,
including an option or pack, runs in a guest on a VMware cluster, Customer shall license every physical
processor of every host in that cluster. Guest settings such as virtual CPU count or host affinity do not
reduce the quantity. Clusters managed separately and sharing no hosts are counted separately.
B.5 Non-production. Programs used for test, quality assurance or development are licensed in the same way
as production.
C. Deployment at effective date
Location
Hosts
Cores
Factor
Processor licenses
Cluster ORA-VC1
4
128
0.5
64
ORA-RX
2
32
0.5
16
ORA-DR
1
16
0.5
8
Total
7
176
88

--- page 2 of 2 ---
OD-DMF-0922  |  Confidential
Page 2
Dowd-Myers Food Stores, Inc.
D. Support
First-year technical support is 22 percent of net license fees. Support may be renewed each year. If Customer
adds licenses for a Program already in use, support fees for the earlier period of use may be charged.
E. License review
On 45 days' written notice Oracle may review Customer's use of the Programs. Customer will give
reasonable help and will pay within 30 days for use above its licensed rights.
For Customer
For Oracle
Kelly Marquez, Chief Information Officer
September 28, 2022
Authorized signatory
September 30, 2022
```

## RE\_Catering\_order\_system\_hold\_LH-2026-04.eml

[Open the file](inputs/RE_Catering_order_system_hold_LH-2026-04.eml) · email, 2 KB

```
From: Doris Sanders <doris.sanders@dowdmyersfoods.com>
To: Tamika Espinoza <tamika.espinoza@dowdmyersfoods.com>, Linda Snyder <linda.snyder@dowdmyersfoods.com>
Cc: Astrid Daniels <astrid.daniels@dowdmyersfoods.com>
Date: Wed, 08 Apr 2026 16:42:10 -0400
Subject: RE: Catering order system - hold LH-2026-04

Tamika, Linda,

Thank you, that helps. The hold stands as written. Nobody deletes, overwrites or changes any catering order record created on or after January 1, 2023, or any copy or backup of one, until I say so in writing. The claim is about what was ordered, what was on the allergen card and who was told. I had not thought about what else might be in those records.

If somebody needs me to look at a particular field, send me the field name, what is in it and why you are asking. I will turn it around in a couple of days.

Doris Sanders
Associate General Counsel
Dowd-Myers Food Stores, Inc.


From: Tamika Espinoza
Sent: Wednesday, April 8, 2026 2:05 PM
To: Doris Sanders; Linda Snyder
Cc: Astrid Daniels
Subject: RE: Catering order system - hold LH-2026-04

Hi Doris,

My team looks after the phone-order screen, so here is how it works. The store takes the order by phone and keys the card. We charge the deposit straight away. The balance is charged when the customer picks up, which can be two or three weeks later, so the screen saves the card number, expiration and security code in the payment table and sends all three again at pickup. Nothing clears them afterwards. It has worked that way since go-live in March 2019.

There is one production database, a test copy from November, and the normal backups.

Tamika


From: Doris Sanders
Sent: Tuesday, April 7, 2026 10:18 AM
To: Linda Snyder; Tamika Espinoza
Subject: Catering order system - hold LH-2026-04

Linda, Tamika,

We have a customer injury claim over a catering order. Please keep every catering order record created on or after January 1, 2023, in the live system and in all copies and backups, and confirm that any automatic purge is off. How does the system store an order?

Doris
```

## RE\_Database\_standard\_money\_and\_dates.eml

[Open the file](inputs/RE_Database_standard_money_and_dates.eml) · email, 3 KB

```
From: Kelly Marquez <kelly.marquez@dowdmyersfoods.com>
To: Linda Snyder <linda.snyder@dowdmyersfoods.com>
Cc: Zachary Mensah <zachary.mensah@dowdmyersfoods.com>, Martha Crabtree <martha.crabtree@dowdmyersfoods.com>, Tamika Espinoza <tamika.espinoza@dowdmyersfoods.com>
Date: Mon, 13 Apr 2026 07:51:33 -0400
Subject: RE: Database standard - money and dates

Linda,

I found you $300,000 for database software in this fiscal year, which ends September 30. That is the whole amount for purchases and first-year support, for the audit work and for the request queue together. I cannot promise anything for next year.

I told the Audit Committee September 30 for the encryption and I do not want to go back and change it. If something has to wait, tell me what and why.

Kelly


From: Zachary Mensah
Sent: Friday, April 10, 2026 4:20 PM
To: Linda Snyder; Kelly Marquez
Cc: Martha Crabtree; Tamika Espinoza
Subject: RE: Database standard - money and dates

Linda,

Entitlements, quotes and the Oracle contract are in your folder. The Oracle quotes run out May 29 and the rep says the price will not be held past their year end on May 31. He has also offered us a free "license health check" in June. I have not answered him.

Zach


From: Tamika Espinoza
Sent: Friday, April 10, 2026 1:37 PM
To: Linda Snyder
Cc: Martha Crabtree; Zachary Mensah
Subject: RE: Database standard - money and dates

Hi Linda,

On APPEVT: we turned on full request logging for the checkout API last August to chase a timeout bug, and it is still on. The scan tool could not read Mongo. I don't believe there is anything sensitive in it but nobody has opened a payload to look. The bug was fixed in October.

Tamika


From: Martha Crabtree
Sent: Thursday, April 9, 2026 9:12 AM
To: Linda Snyder
Cc: Zachary Mensah; Tamika Espinoza
Subject: RE: Database standard - money and dates

Linda,

From the pharmacy side: all 84 pharmacies need the controlled-substance and will-call reports before they open at 8:00. They run on the standby today. The reports read data as of the night before, so they do not have to be up to the minute. RXPRD itself is quiet until about 7:30.

RXQA was masked after the last refresh, so I have been treating it as cleared.

Martha Crabtree
Privacy Officer and Director, Pharmacy Compliance


From: Linda Snyder
Sent: Wednesday, April 8, 2026 5:30 PM
To: Kelly Marquez; Zachary Mensah; Martha Crabtree; Tamika Espinoza
Subject: Database standard - money and dates

All, we are rewriting DBS-STD-02 this month. Send me anything I should know before we start: money, dates, odd systems.

Linda
```

## database\_inventory\_2026-04-10.xlsx

[Open the file](inputs/database_inventory_2026-04-10.xlsx) · Excel workbook, 17 KB

**Sheet: Databases**

| Dowd-Myers Food Stores, Inc. - Database inventory |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Database Services. As of 2026-04-10. Declared class is what the information owner put on the intake form. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DB ID | DB name | Engine | Edition | Version | Host / cluster | Server (VM) | vCPU / cores | Env | Application | Information owner | Declared class | Size GB | Data comes from | At-rest encryption (database / OS) | Key location |
| D001 | HCMPRD | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav11 | 8 | PROD | PeopleSoft HCM and payroll | Patricia Vandenberg, HRIS | Restricted | 1180 | System of record | None |   |
| D002 | FINPRD | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav12 | 8 | PROD | PeopleSoft Financials (GL, AP, 1099) | Corporate Accounting | Restricted | 2140 | System of record | None |   |
| D003 | MDMPRD | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav13 | 4 | PROD | Item and vendor master | Merchandising Systems | Internal | 610 | System of record | None |   |
| D004 | WHSPRD | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav14 | 12 | PROD | Warehouse management, 3 DCs | Distribution | Internal | 1900 | System of record | None |   |
| D005 | PRCPRD | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav13 | 4 | PROD | Retail pricing and promotions | Pricing Strategy | Confidential | 480 | System of record | None |   |
| D006 | EDWPRD | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav15 | 24 | PROD | Enterprise data warehouse | Enterprise Analytics | Confidential | 14200 | Nightly loads: HCMPRD (associate dim), FINPRD, POSHQ, LOYPRD, MDMPRD | None |   |
| D007 | REPRD | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav13 | 2 | PROD | Real estate and lease admin | Real Estate | Confidential | 88 | System of record | None |   |
| D008 | HCMQA | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav21 | 4 | QA | PeopleSoft HCM test | Patricia Vandenberg, HRIS | Internal | 1150 | Full copy of HCMPRD, quarterly. Last 2026-02-21 | None |   |
| D009 | HCMDEV | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav21 | 4 | DEV | PeopleSoft HCM development | Patricia Vandenberg, HRIS | Internal | 1090 | Clone of HCMQA, on request. Last 2025-10-04 | None |   |
| D010 | FINQA | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav22 | 4 | QA | PeopleSoft Financials test | Corporate Accounting | Confidential | 2020 | Full copy of FINPRD, quarterly. Last 2026-01-17 | None |   |
| D011 | MDMQA | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav22 | 2 | QA | Item master test | Merchandising Systems | Internal | 590 | Full copy of MDMPRD, quarterly | None |   |
| D012 | WHSQA | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav23 | 4 | QA | WMS test | Distribution | Internal | 420 | Vendor test set plus DC3 subset of WHSPRD | None |   |
| D013 | EDWQA | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav23 | 8 | QA | EDW test | Enterprise Analytics | Confidential | 2900 | 20% sample of every EDWPRD fact, all dimensions in full. Last 2026-03-07 | None |   |
| D014 | PRCDEV | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav22 | 2 | DEV | Pricing development | Pricing Strategy | Internal | 35 | Generated test data | None |   |
| D015 | RXQA | Oracle Database | Enterprise | 19.24 | ORA-VC1 | cltorav24 | 4 | QA | Pharmacy dispensing test | Martha Crabtree, Privacy and Pharmacy Compliance | Internal | 2650 | Data Pump from RXPRD, then mask script. Last 2026-03-14 | None |   |
| D016 | RXPRD | Oracle Database | Enterprise + RAC | 19.24 | ORA-RX | cltrx01, cltrx02 | 32 cores | PROD | Pharmacy dispensing, 84 pharmacies | Martha Crabtree, Privacy and Pharmacy Compliance | Restricted | 3900 | System of record | TDE tablespace (all RX\_\* tablespaces) | Auto-login wallet, /u01/app/oracle/admin/RXPRD/wallet on each node; /u01 is in the nightly OS backup |
| D017 | RXDR | Oracle Database | Enterprise | 19.24 | ORA-DR | rdudr01 | 16 cores | DR | Physical standby of RXPRD (Data Guard) | Martha Crabtree, Privacy and Pharmacy Compliance | Restricted | 3900 | Redo apply from RXPRD | TDE tablespace (as primary) | Copy of RXPRD wallet |
| D018 | CATPRD | Oracle Database | Standard Edition 2 | 19.22 | cltoras01 | cltoras01 | 16 cores | PROD | Catering, deli and cake orders | Fresh Foods Operations | Confidential | 64 | System of record; live since March 2019 | None |   |
| D019 | TIMPRD | Oracle Database | Standard Edition 2 | 19.22 | cltoras02 | cltoras02 | 16 cores | PROD | Time and attendance | Patricia Vandenberg, HRIS | Confidential | 310 | System of record; associate feed from HCMPRD nightly | None |   |
| D020 | FUELPRD | Oracle Database | Standard Edition 2 | 19.22 | cltoras03 | cltoras03 | 16 cores | PROD | Fuel centers (41 sites) and fuel rewards | Fuel and Convenience | Restricted | 145 | System of record | None |   |
| D021 | MAINTPRD | Oracle Database | Standard Edition 2 | 12.1.0.2 | cltoras04 | cltoras04 | 24 cores | PROD | Store maintenance work orders | Facilities | Internal | 72 | System of record | None |   |
| D022 | CATQA | Oracle Database | Standard Edition 2 | 19.22 | cltoras05 | cltoras05 | 16 cores | QA | Catering test | Fresh Foods Operations | Internal | 61 | Full copy of CATPRD, 2025-11-08 | None |   |
| D023 | TIMQA | Oracle Database | Standard Edition 2 | 19.22 | cltoras05 | cltoras05 | 16 cores | QA | Time and attendance test | Patricia Vandenberg, HRIS | Internal | 12 | Vendor demo company | None |   |
| D024 | POSHQ | SQL Server | Enterprise | 2019 | SQL-VC2 | cltsqlv01 | 16 | PROD | Store POS consolidation | Store Systems | Restricted | 5200 | Trickle feed from all stores | TDE | Certificate; copy in vault |
| D025 | ECOMPRD | SQL Server | Enterprise | 2022 | SQL-VC2 | cltsqlv02 | 12 | PROD | Online grocery and pickup | Tamika Espinoza, Digital Commerce | Confidential | 940 | System of record | None |   |
| D026 | LOYPRD | SQL Server | Enterprise | 2016 | SQL-VC2 | cltsqlv03 | 8 | PROD | Loyalty and check-cashing enrollment | Customer Marketing | Confidential | 1350 | System of record | None |   |
| D027 | GARNPRD | SQL Server | Standard | 2019 | SQL-VC2 | cltsqlv04 | 4 | PROD | Wage garnishment | Payroll | Restricted | 22 | HCMPRD extract plus court orders keyed by Payroll | None |   |
| D028 | ACHPRD | SQL Server | Standard | 2022 | SQL-VC2 | cltsqlv04 | 4 | PROD | ACH origination | Treasury | Restricted | 41 | System of record | TDE | Certificate; copy in vault |
| D029 | MERCHPRD | SQL Server | Enterprise | 2019 | SQL-VC2 | cltsqlv05 | 8 | PROD | Merchandise planning | Merchandising Systems | Confidential | 780 | MDMPRD, EDWPRD | None |   |
| D030 | SHELFPRD | SQL Server | Enterprise | 2019 | SQL-VC2 | cltsqlv05 | 8 | PROD | Shelf tag and planogram | Merchandising Systems | Internal | 210 | MDMPRD, PRCPRD | None |   |
| D031 | LABORPRD | SQL Server | Standard | 2022 | SQL-VC2 | cltsqlv06 | 4 | PROD | Labor scheduling | Store Operations | Confidential | 165 | TIMPRD (associate number, store, job code only) | None |   |
| D032 | SQLDBA | SQL Server | Standard | 2019 | SQL-VC2 | cltsqlv06 | 4 | PROD | DBA repository | Database Services | Internal | 18 | Collected from instances | None |   |
| D033 | LOYQA | SQL Server | Developer | 2016 | SQL-VC2 | cltsqlv11 | 4 | QA | Loyalty test | Customer Marketing | Internal | 1290 | Restore of LOYPRD backup, 2025-12-06 | None |   |
| D034 | MERCHUAT | SQL Server | Developer | 2019 | SQL-VC2 | cltsqlv12 | 4 | QA | Merchandise planning UAT | Merchandising Systems | Internal | 60 | Generated test data | None |   |
| D035 | ECOMQA | SQL Server | Developer | 2022 | SQL-VC2 | cltsqlv12 | 4 | QA | Online grocery test | Tamika Espinoza, Digital Commerce | Internal | 75 | Generated test data | None |   |
| D036 | RXIMG | SQL Server | Standard | 2017 | cltsql11 | cltsql11 | 8 cores | PROD | Prescription image index and scans | Martha Crabtree, Privacy and Pharmacy Compliance | Restricted | 2700 | System of record | None |   |
| D037 | SAFETYPRD | SQL Server | Standard | 2014 | cltsql14 | cltsql14 | 8 cores | PROD | Incident reports and workers' compensation | Risk Management | Confidential | 130 | System of record | None |   |
| D038 | COUPONARC | SQL Server | Standard | 2012 | cltsql09 | cltsql09 | 4 cores | PROD | Archive of the 2011-2013 web store | Not known | Internal | 190 | Static | None |   |
| D039 | CLINICPRD | SQL Server | Express | 2019 | GEN-VC3 | cltgen31 | 2 | PROD | Immunization clinic scheduling | Pharmacy Operations | Internal | 7.8 | System of record | None |   |
| D040 | STORERPT | SQL Server | Developer | 2019 | GEN-VC3 | cltgen32 | 8 | PROD | Store operations dashboards | Store Operations | Internal | 260 | POSHQ summaries; till exception notes keyed by store managers | None |   |
| D041 | BADGEPRD | SQL Server | Standard | 2019 | GEN-VC3 | cltgen33 | 4 | PROD | Badge access | Corporate Security | Confidential | 34 | System of record | None |   |
| D042 | JOBSPRD | MySQL | Community | 8.0.36 | GEN-VC3 | cltgen41 | 4 | PROD | Careers site and applications | Talent Acquisition | Confidential | 96 | System of record | None |   |
| D043 | MENUWEB | MySQL | Community | 8.0.36 | GEN-VC3 | cltgen42 | 2 | PROD | Deli and bakery menu site | Fresh Foods Operations | Public | 6 | System of record | None |   |
| D044 | RECIPES | MySQL | Community | 8.0.36 | GEN-VC3 | cltgen42 | 2 | PROD | Recipe site | Customer Marketing | Public | 19 | System of record | None |   |
| D045 | OPSWIKI | MySQL | Community | 5.7.44 | GEN-VC3 | cltgen43 | 2 | PROD | Store operations wiki | Store Operations | Internal | 8 | System of record | None |   |
| D046 | DELIVPRD | PostgreSQL | Community | 14.11 | GEN-VC3 | cltgen51 | 4 | PROD | Home delivery dispatch | Tamika Espinoza, Digital Commerce | Internal | 120 | System of record | None |   |
| D047 | DELIVQA | PostgreSQL | Community | 14.11 | GEN-VC3 | cltgen52 | 2 | QA | Home delivery test | Tamika Espinoza, Digital Commerce | Internal | 110 | pg\_dump of DELIVPRD, monthly | None |   |
| D048 | GEOPRD | PostgreSQL | Community (PostGIS) | 13.14 | GEN-VC3 | cltgen53 | 4 | PROD | Trade area and site maps | Real Estate | Internal | 240 | Census and purchased map layers | None |   |
| D049 | TELEMPRD | PostgreSQL | Community | 16.2 | GEN-VC3 | cltgen54 | 8 | PROD | Refrigeration telemetry | Facilities | Internal | 1750 | Store sensors | None |   |
| D050 | GITDB | PostgreSQL | Community | 15.6 | GEN-VC3 | cltgen55 | 4 | PROD | Source control service database | Enterprise Architecture | Confidential | 64 | System of record | None |   |
| D051 | APPEVT | MongoDB | Community | 6.0 | GEN-VC3 | cltgen61-63 | 4 | PROD | Mobile app events; checkout API payload archive | Tamika Espinoza, Digital Commerce | Internal | 880 | App and checkout API | None |   |
| D052 | RECOMM | MongoDB | Community | 7.0 | GEN-VC3 | cltgen64-66 | 4 | PROD | Product recommendations | Tamika Espinoza, Digital Commerce | Confidential | 210 | ECOMPRD and LOYPRD baskets, keyed by random member GUID | None |   |
| D053 | STOREPOS | SQL Server | Express | 2019 | Store back-office PCs | 118 stores, 1 each | 4 | PROD | POS local store-and-forward | Store Systems | Confidential | 4 | Lanes | None |   |

… (more columns in the original file)

**Sheet: Hosts**

| Hosts and clusters that run databases |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Capacity figures from monitoring, 90 days to 2026-04-10 |   |   |   |   |   |   |   |   |   |   |   |
| Host / cluster | Type | Hosts | Sockets per host (fitted / chassis maximum) | Cores per socket | Physical cores total | Processor | Operating system | Database storage | Peak CPU, last 90 days | Memory GB (total / in use) | Remarks |
| ORA-VC1 | VMware vSphere 8 cluster | cltesx21-24 (4) | 2 / 2 | 16 | 128 | Intel Xeon Gold | RHEL 8.10 guests | xfs on VMDK | 57% | 6,144 / 4,410 | Oracle guests only. DRS fully automated across all four hosts. |
| ORA-RX | Physical, 2-node RAC | cltrx01, cltrx02 | 2 / 2 | 8 | 32 | Intel Xeon Gold | RHEL 8.10 | Oracle ASM disk groups | 34% | 1,536 / 610 | Free in ASM: 9.8 TB |
| ORA-DR | Physical, Raleigh | rdudr01 | 2 / 2 | 8 | 16 | Intel Xeon Gold | RHEL 8.10 | Oracle ASM disk groups | 22% | 768 / 300 | Free in ASM: 8.1 TB |
| cltoras01 | Physical | 1 | 2 / 2 | 8 | 16 | Intel Xeon Silver | RHEL 8.10 | xfs | 18% | 256 / 96 |   |
| cltoras02 | Physical | 1 | 2 / 2 | 8 | 16 | Intel Xeon Silver | RHEL 8.10 | xfs | 41% | 256 / 128 |   |
| cltoras03 | Physical | 1 | 2 / 2 | 8 | 16 | Intel Xeon Silver | RHEL 8.10 | xfs | 12% | 256 / 64 |   |
| cltoras04 | Physical | 1 | 2 / 4 | 12 | 24 | Intel Xeon Gold | RHEL 7.9 | xfs | 6% | 512 / 64 | Reused virtualization host |
| cltoras05 | Physical | 1 | 2 / 2 | 8 | 16 | Intel Xeon Silver | RHEL 8.10 | xfs | 5% | 256 / 64 | Test server |
| SQL-VC2 | VMware vSphere 8 cluster | cltesx31-33 (3) | 2 / 2 | 12 | 72 | Intel Xeon Gold | Windows Server 2019 / 2022 guests | NTFS on VMDK | 38% | 4,608 / 2,240 | Dedicated to SQL Server |
| cltsql11 | Physical | 1 | 2 / 2 | 4 | 8 | Intel Xeon Silver | Windows Server 2016 | NTFS | 26% | 128 / 110 |   |
| cltsql14 | Physical | 1 | 2 / 2 | 4 | 8 | Intel Xeon Silver | Windows Server 2012 R2 | NTFS | 31% | 64 / 60 |   |
| cltsql09 | Physical | 1 | 1 / 2 | 4 | 4 | Intel Xeon E5 | Windows Server 2012 | NTFS | 1% | 32 / 9 | Rack C14, due for removal |
| GEN-VC3 | VMware vSphere 8 cluster | cltesx41-48 (8) | 2 / 2 | 24 | 384 | Intel Xeon Platinum | RHEL 9 and Windows Server 2022 guests | xfs / NTFS on VMDK | 44% | 12,288 / 8,020 | General server farm, about 310 guests |
| Store back-office PCs | Physical | 118 | 1 / 1 | 4 | 472 | Intel Core i5 | Windows 10 IoT LTSC 2021 | NTFS | n/a | 16 / n/a |   |

**Sheet: Open exceptions**

| Exceptions to DBS-STD-02 still open in the log |   |   |   |   |   |
|---|---|---|---|---|---|
| No. | Database | What was allowed | Approved | Expires | Signed for the business by |
| EX-19-03 | WHSPRD | Copy of WMS schema on a vendor laptop for cutover | 2019-06-11 | None set | D. Ferris (left 2021) |
| EX-19-07 | CATPRD | Card data in catering orders, encryption to follow in phase 2 | 2019-08-20 | 2020-02-28 | Director, Fresh Foods (position vacant) |
| EX-20-01 | SAFETYPRD | Stay on SQL Server 2014 until vendor certifies 2019 | 2020-03-02 | 2021-03-01 | Risk Management |
| EX-20-04 | OPSWIKI | No patching, vendor plug-in | 2020-09-15 | None set | Store Operations |
| EX-21-02 | HCMDEV | Live data in development for tax update testing | 2021-01-08 | 2021-04-30 | HRIS |
| EX-21-05 | STORERPT | Run on GEN-VC3 until SQL cluster has room | 2021-07-19 | 2022-01-31 | Store Operations |
| EX-22-01 | COUPONARC | Keep powered on pending records review | 2022-02-10 | 2022-08-31 | None |
| EX-23-02 | MAINTPRD | Stay on 12.1 until work order vendor upgrades | 2023-05-30 | 2024-05-30 | Facilities |
| EX-23-06 | GEOPRD | PostgreSQL outside approved platform list | 2023-11-06 | None set | Real Estate |
| EX-25-01 | APPEVT | MongoDB outside approved platform list | 2025-08-12 | 2026-08-12 | Digital Commerce |
| EX-25-02 | RECOMM | MongoDB outside approved platform list | 2025-08-12 | 2026-08-12 | Digital Commerce |

## oracle\_feature\_usage\_2026-04-05.csv

[Open the file](inputs/oracle_feature_usage_2026-04-05.csv) · CSV table, 40 KB

| DB\_NAME | DBID | VERSION | NAME | DETECTED\_USAGES | TOTAL\_SAMPLES | CURRENTLY\_USED | FIRST\_USAGE\_DATE | LAST\_USAGE\_DATE | DESCRIPTION |
|---|---|---|---|---|---|---|---|---|---|
| HCMPRD | 2935072617 | 19.24.0.0.0 | ADDM | 87 | 130 | TRUE | 2023-08-26 | 2026-04-05 | ADDM has been used. |
| HCMPRD | 2935072617 | 19.24.0.0.0 | AWR Report | 105 | 130 | TRUE | 2023-08-26 | 2026-04-05 | At least one Workload Repository Report has been created by the users |
| HCMPRD | 2935072617 | 19.24.0.0.0 | Automatic Workload Repository | 22 | 130 | FALSE | 2023-08-26 | 2026-02-22 | A manual Automatic Workload Repository (AWR) snapshot was taken in the last sample period. |
| HCMPRD | 2935072617 | 19.24.0.0.0 | Automatic Maintenance - Optimizer Statistics Gathering | 129 | 130 | TRUE | 2023-08-26 | 2026-04-05 | Automatic initiation of Optimizer Statistics Gathering |
| HCMPRD | 2935072617 | 19.24.0.0.0 | SQL Tuning Advisor | 37 | 130 | TRUE | 2023-09-17 | 2026-04-05 | SQL Tuning Advisor has been used. |
| HCMPRD | 2935072617 | 19.24.0.0.0 | Partitioning (system) | 130 | 130 | TRUE | 2023-08-26 | 2026-04-05 | Oracle Partitioning option is being used - there is at least one partitioned object created. |
| HCMPRD | 2935072617 | 19.24.0.0.0 | Partitioning (user) | 0 | 130 | FALSE |   |   | Oracle Partitioning option is being used - there is at least one user partitioned object created. |
| HCMPRD | 2935072617 | 19.24.0.0.0 | Transparent Data Encryption | 0 | 130 | FALSE |   |   | Transparent Database Encryption is being used. There is at least one column or tablespace that is encrypted. |
| HCMPRD | 2935072617 | 19.24.0.0.0 | Data Redaction | 6 | 130 | FALSE | 2024-02-11 | 2024-03-24 | Data redaction is used. |
| HCMPRD | 2935072617 | 19.24.0.0.0 | Data Guard | 0 | 130 | FALSE |   |   | Data Guard, a set of services, is being used to create, maintain, manage, and monitor one or more standby databases. |
| HCMPRD | 2935072617 | 19.24.0.0.0 | Active Data Guard - Real-Time Query on Physical Standby | 0 | 130 | FALSE |   |   | Active Data Guard, a set of services, is being used to enhance Data Guard |
| HCMPRD | 2935072617 | 19.24.0.0.0 | Real Application Clusters (RAC) | 0 | 130 | FALSE |   |   | Real Application Clusters (RAC) is configured. |
| HCMPRD | 2935072617 | 19.24.0.0.0 | Recovery Manager (RMAN) | 128 | 130 | TRUE | 2023-08-26 | 2026-04-05 | Recovery Manager (RMAN) is being used to backup the database. |
| HCMPRD | 2935072617 | 19.24.0.0.0 | Backup Encryption | 0 | 130 | FALSE |   |   | Encrypted backups are being used. |
| HCMPRD | 2935072617 | 19.24.0.0.0 | Oracle Utility Datapump (Export) | 5 | 130 | FALSE | 2023-08-26 | 2025-10-05 | Oracle Utility Datapump (Export) has been used. |
| HCMPRD | 2935072617 | 19.24.0.0.0 | Unified Audit | 130 | 130 | TRUE | 2023-08-26 | 2026-04-05 | Unified Auditing is in use. |
| FINPRD | 2835320116 | 19.24.0.0.0 | ADDM | 70 | 136 | TRUE | 2023-08-15 | 2026-04-05 | ADDM has been used. |
| FINPRD | 2835320116 | 19.24.0.0.0 | AWR Report | 129 | 136 | TRUE | 2023-08-15 | 2026-04-05 | At least one Workload Repository Report has been created by the users |
| FINPRD | 2835320116 | 19.24.0.0.0 | Automatic Workload Repository | 29 | 136 | FALSE | 2023-08-15 | 2026-02-03 | A manual Automatic Workload Repository (AWR) snapshot was taken in the last sample period. |
| FINPRD | 2835320116 | 19.24.0.0.0 | Automatic Maintenance - Optimizer Statistics Gathering | 135 | 136 | TRUE | 2023-08-15 | 2026-04-05 | Automatic initiation of Optimizer Statistics Gathering |
| FINPRD | 2835320116 | 19.24.0.0.0 | SQL Tuning Advisor | 0 | 136 | FALSE |   |   | SQL Tuning Advisor has been used. |
| FINPRD | 2835320116 | 19.24.0.0.0 | Partitioning (system) | 136 | 136 | TRUE | 2023-08-15 | 2026-04-05 | Oracle Partitioning option is being used - there is at least one partitioned object created. |
| FINPRD | 2835320116 | 19.24.0.0.0 | Partitioning (user) | 136 | 136 | TRUE | 2023-08-15 | 2026-04-05 | Oracle Partitioning option is being used - there is at least one user partitioned object created. |
| FINPRD | 2835320116 | 19.24.0.0.0 | Transparent Data Encryption | 0 | 136 | FALSE |   |   | Transparent Database Encryption is being used. There is at least one column or tablespace that is encrypted. |
| FINPRD | 2835320116 | 19.24.0.0.0 | Data Redaction | 0 | 136 | FALSE |   |   | Data redaction is used. |
| FINPRD | 2835320116 | 19.24.0.0.0 | Data Guard | 0 | 136 | FALSE |   |   | Data Guard, a set of services, is being used to create, maintain, manage, and monitor one or more standby databases. |
| FINPRD | 2835320116 | 19.24.0.0.0 | Active Data Guard - Real-Time Query on Physical Standby | 0 | 136 | FALSE |   |   | Active Data Guard, a set of services, is being used to enhance Data Guard |
| FINPRD | 2835320116 | 19.24.0.0.0 | Real Application Clusters (RAC) | 0 | 136 | FALSE |   |   | Real Application Clusters (RAC) is configured. |
| FINPRD | 2835320116 | 19.24.0.0.0 | Recovery Manager (RMAN) | 134 | 136 | TRUE | 2023-08-15 | 2026-04-05 | Recovery Manager (RMAN) is being used to backup the database. |
| FINPRD | 2835320116 | 19.24.0.0.0 | Backup Encryption | 0 | 136 | FALSE |   |   | Encrypted backups are being used. |
| FINPRD | 2835320116 | 19.24.0.0.0 | Oracle Utility Datapump (Export) | 15 | 136 | FALSE | 2023-08-15 | 2025-10-05 | Oracle Utility Datapump (Export) has been used. |
| FINPRD | 2835320116 | 19.24.0.0.0 | Unified Audit | 136 | 136 | TRUE | 2023-08-15 | 2026-04-05 | Unified Auditing is in use. |
| MDMPRD | 2059317502 | 19.24.0.0.0 | ADDM | 62 | 128 | TRUE | 2023-08-17 | 2026-04-05 | ADDM has been used. |
| MDMPRD | 2059317502 | 19.24.0.0.0 | AWR Report | 104 | 128 | TRUE | 2023-08-17 | 2026-04-05 | At least one Workload Repository Report has been created by the users |
| MDMPRD | 2059317502 | 19.24.0.0.0 | Automatic Workload Repository | 25 | 128 | FALSE | 2023-08-17 | 2026-02-01 | A manual Automatic Workload Repository (AWR) snapshot was taken in the last sample period. |
| MDMPRD | 2059317502 | 19.24.0.0.0 | Automatic Maintenance - Optimizer Statistics Gathering | 127 | 128 | TRUE | 2023-08-17 | 2026-04-05 | Automatic initiation of Optimizer Statistics Gathering |
| MDMPRD | 2059317502 | 19.24.0.0.0 | SQL Tuning Advisor | 0 | 128 | FALSE |   |   | SQL Tuning Advisor has been used. |
| MDMPRD | 2059317502 | 19.24.0.0.0 | Partitioning (system) | 128 | 128 | TRUE | 2023-08-17 | 2026-04-05 | Oracle Partitioning option is being used - there is at least one partitioned object created. |
| MDMPRD | 2059317502 | 19.24.0.0.0 | Partitioning (user) | 0 | 128 | FALSE |   |   | Oracle Partitioning option is being used - there is at least one user partitioned object created. |
| MDMPRD | 2059317502 | 19.24.0.0.0 | Transparent Data Encryption | 0 | 128 | FALSE |   |   | Transparent Database Encryption is being used. There is at least one column or tablespace that is encrypted. |
| MDMPRD | 2059317502 | 19.24.0.0.0 | Data Redaction | 0 | 128 | FALSE |   |   | Data redaction is used. |
| MDMPRD | 2059317502 | 19.24.0.0.0 | Data Guard | 0 | 128 | FALSE |   |   | Data Guard, a set of services, is being used to create, maintain, manage, and monitor one or more standby databases. |
| MDMPRD | 2059317502 | 19.24.0.0.0 | Active Data Guard - Real-Time Query on Physical Standby | 0 | 128 | FALSE |   |   | Active Data Guard, a set of services, is being used to enhance Data Guard |
| MDMPRD | 2059317502 | 19.24.0.0.0 | Real Application Clusters (RAC) | 0 | 128 | FALSE |   |   | Real Application Clusters (RAC) is configured. |
| MDMPRD | 2059317502 | 19.24.0.0.0 | Recovery Manager (RMAN) | 126 | 128 | TRUE | 2023-08-17 | 2026-04-05 | Recovery Manager (RMAN) is being used to backup the database. |
| MDMPRD | 2059317502 | 19.24.0.0.0 | Backup Encryption | 0 | 128 | FALSE |   |   | Encrypted backups are being used. |
| MDMPRD | 2059317502 | 19.24.0.0.0 | Oracle Utility Datapump (Export) | 13 | 128 | FALSE | 2023-08-17 | 2025-10-05 | Oracle Utility Datapump (Export) has been used. |
| MDMPRD | 2059317502 | 19.24.0.0.0 | Unified Audit | 128 | 128 | TRUE | 2023-08-17 | 2026-04-05 | Unified Auditing is in use. |
| WHSPRD | 3774571355 | 19.24.0.0.0 | ADDM | 94 | 124 | TRUE | 2023-08-16 | 2026-04-05 | ADDM has been used. |
| WHSPRD | 3774571355 | 19.24.0.0.0 | AWR Report | 98 | 124 | TRUE | 2023-08-16 | 2026-04-05 | At least one Workload Repository Report has been created by the users |
| WHSPRD | 3774571355 | 19.24.0.0.0 | Automatic Workload Repository | 22 | 124 | FALSE | 2023-08-16 | 2026-02-17 | A manual Automatic Workload Repository (AWR) snapshot was taken in the last sample period. |
| WHSPRD | 3774571355 | 19.24.0.0.0 | Automatic Maintenance - Optimizer Statistics Gathering | 123 | 124 | TRUE | 2023-08-16 | 2026-04-05 | Automatic initiation of Optimizer Statistics Gathering |
| WHSPRD | 3774571355 | 19.24.0.0.0 | SQL Tuning Advisor | 0 | 124 | FALSE |   |   | SQL Tuning Advisor has been used. |
| WHSPRD | 3774571355 | 19.24.0.0.0 | Partitioning (system) | 124 | 124 | TRUE | 2023-08-16 | 2026-04-05 | Oracle Partitioning option is being used - there is at least one partitioned object created. |
| WHSPRD | 3774571355 | 19.24.0.0.0 | Partitioning (user) | 124 | 124 | TRUE | 2023-08-16 | 2026-04-05 | Oracle Partitioning option is being used - there is at least one user partitioned object created. |
| WHSPRD | 3774571355 | 19.24.0.0.0 | Transparent Data Encryption | 0 | 124 | FALSE |   |   | Transparent Database Encryption is being used. There is at least one column or tablespace that is encrypted. |
| WHSPRD | 3774571355 | 19.24.0.0.0 | Data Redaction | 0 | 124 | FALSE |   |   | Data redaction is used. |
| WHSPRD | 3774571355 | 19.24.0.0.0 | Data Guard | 0 | 124 | FALSE |   |   | Data Guard, a set of services, is being used to create, maintain, manage, and monitor one or more standby databases. |
| WHSPRD | 3774571355 | 19.24.0.0.0 | Active Data Guard - Real-Time Query on Physical Standby | 0 | 124 | FALSE |   |   | Active Data Guard, a set of services, is being used to enhance Data Guard |

… (236 more rows in the original file)

## pending\_software\_requests.xlsx

[Open the file](inputs/pending_software_requests.xlsx) · Excel workbook, 7 KB

**Sheet: Pending**

| Software requests waiting for a database ruling |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Service desk queue DB-REVIEW, exported 2026-04-13 |   |   |   |   |   |   |   |   |
| Request | Opened | Department | Software | Quantity | First-year cost, USD | What it is for (requester's words) | Data it will touch | Wanted by |
| SR-2617 | 2026-03-02 | HRIS | Oracle Advanced Security option for HCMPRD | 4 processors | 43920 | Encrypt payroll database. VM has 8 vCPU, reseller halved it. 4 x \$9,000 plus 22% support. | SSN, bank accounts | 2026-06-01 |
| SR-2621 | 2026-03-05 | Pharmacy Systems | Oracle Active Data Guard for RXDR | 8 processors | 67344 | Morning reports run on the standby and SAM says we need this. 8 x \$6,900 plus 22% support. | Dispensing records | 2026-05-01 |
| SR-2624 | 2026-03-06 | HRIS | Oracle Diagnostics and Tuning Packs for TIMPRD | 2 processors | 15250 | Weekly AWR report required by the database standard. Budget estimate, no quote yet. | None new | 2026-06-01 |
| SR-2630 | 2026-03-11 | Enterprise Integration | Oracle Java SE Universal Subscription | 40 users at \$15 per month | 7200 | Commercial support for the JDK on 14 ETL servers, 40 people use them | None | 2026-05-15 |
| SR-2633 | 2026-03-12 | Digital Commerce | Docker Desktop, Personal plan | 22 developers | 0 | Local database containers for development. Free download. | Generated test data | ASAP |
| SR-2635 | 2026-03-16 | HRIS and Corporate Accounting | VeilWorks Test Data Manager | 1 subscription, 25 sources | 148000 | Audit asked for masked test data | All test copies | 2026-07-01 |
| SR-2638 | 2026-03-18 | Digital Commerce | MongoDB Community 8.0 | 3 servers | 0 | Replace RECOMM and serve the app home page, internal app servers only. Someone said the SSPL license would force us to publish our source code? | Member GUID, basket history, email | 2026-07-15 |
| SR-2640 | 2026-03-19 | Customer Marketing | MySQL Community 8.0 | 1 server | 0 | Holiday recipe microsite. Same version as RECIPES so the team knows it. | Public content | 2026-09-15 |
| SR-2641 | 2026-03-23 | Procurement | PostgreSQL 17 Community | 1 server, RHEL 9, xfs | 0 | Supplier self-service portal | Supplier bank accounts and tax IDs, some of them SSNs | 2026-08-01 |
| SR-2644 | 2026-03-24 | Merchandising Systems | SQL Server 2022 Developer | 1 server, 30 business testers | 0 | UAT for the planning upgrade, separate from production | Generated test data | 2026-05-15 |
| SR-2647 | 2026-03-25 | Pharmacy Operations | QuickDose clinic scheduling (hosted), Starter plan | 84 pharmacies | 0 | Replace CLINICPRD. Free plan, sign up online. Vendor site says it is HIPAA certified. | Patient name, birth date, phone, vaccine | 2026-08-01 |
| SR-2650 | 2026-03-27 | Merchandising Systems | SQL Server 2022 Enterprise | 8 cores (4 two-packs at \$15,100) | 60400 | New assortment planning server, 8 vCPU guest on SQL-VC2 | Item sales | 2026-06-15 |
| SR-2652 | 2026-03-30 | Fresh Foods Operations | Oracle Database 21c Express Edition | 118 store PCs | 0 | Prep label app, local database in each store. Free, vendor supports it. | Item and label text | 2026-08-15 |
| SR-2655 | 2026-04-01 | Enterprise Analytics | QueryPilot browser add-in (AI SQL helper) | 9 analysts at \$19 per month | 2052 | Writes SQL against EDWPRD. Sends table names, the query and the first 50 result rows to the vendor. | Whatever is queried | 2026-04-20 |
| SR-2656 | 2026-04-02 | Enterprise Analytics | DBeaver Community | 35 analysts | 0 | Replace three different query tools with one. Read-only accounts on EDWPRD. | None stored | 2026-05-01 |

## sensitive\_data\_scan\_2026-03.xlsx

[Open the file](inputs/sensitive_data_scan_2026-03.xlsx) · Excel workbook, 18 KB

**Sheet: Findings**

| Sensitive data discovery - March 2026 run |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Run 2026-03-23 to 2026-03-27 by Information Security. 10,000 rows sampled per column. Empty cells: check does not apply. |   |   |   |   |   |   |   |   |   |
| Finding | DB name | Table | Column | Data type | Detector | Hit rate % | Valid % of hits | Tool rating | Masked sample |
| F-0001 | HCMPRD | SYSADM.PS\_PERS\_NID | NATIONAL\_ID | VARCHAR2(20) | SSN | 99.8 | 99.9 | High | \*\*\*-\*\*-3308 |
| F-0002 | HCMPRD | SYSADM.PS\_DIR\_DEP\_DISTRIB | ACCOUNT\_EC | VARCHAR2(34) | BANK\_ACCT | 97.1 |   | High | \*\*\*\*\*7714 |
| F-0003 | HCMPRD | SYSADM.PS\_DIR\_DEP\_DISTRIB | BANK\_CD | VARCHAR2(11) | ABA\_ROUTING | 97.1 | 99.7 | High | 0531\*\*\*\*\* |
| F-0004 | HCMPRD | SYSADM.PS\_PERSON | BIRTHDATE | DATE | DOB | 100 |   | High | 19\*\*-\*\*-\*\* |
| F-0005 | HCMPRD | SYSADM.PS\_PERSONAL\_PHONE | PHONE | VARCHAR2(24) | PHONE | 94.4 |   | Info | 704-\*\*\*-\*\*61 |
| F-0006 | HCMPRD | SYSADM.PS\_ADDRESSES | ADDRESS1 | VARCHAR2(55) | STREET | 98.3 |   | Info |   |
| F-0007 | HCMPRD | SYSADM.PS\_DEP\_BEN\_NID | NATIONAL\_ID | VARCHAR2(20) | SSN | 88.9 | 99.8 | High | \*\*\*-\*\*-9120 |
| F-0008 | HCMPRD | SYSADM.PS\_DRIVERS\_LIC | DRIVERS\_LIC\_NBR | VARCHAR2(20) | DL\_NC\_SC\_VA | 91 |   | High | 0000\*\*\*\*2217 |
| F-0009 | HCMPRD | SYSADM.PS\_JOB | POSITION\_NBR | VARCHAR2(8) | NUMERIC\_8 | 100 |   | Info | 0001\*\*\*\* |
| F-0010 | HCMPRD | SYSADM.PS\_EMAIL\_ADDRESSES | EMAIL\_ADDR | VARCHAR2(70) | EMAIL | 83.8 |   | Info |   |
| F-0011 | FINPRD | SYSADM.PS\_VENDOR\_WTHD | TIN | VARCHAR2(20) | SSN | 21.4 | 99.6 | Medium | \*\*\*-\*\*-6052 |
| F-0012 | FINPRD | SYSADM.PS\_VNDR\_BANK\_ACCT | BANK\_ACCOUNT\_NUM | VARCHAR2(34) | BANK\_ACCT | 92.7 |   | High | \*\*\*\*\*\*0098 |
| F-0013 | FINPRD | SYSADM.PS\_VNDR\_BANK\_ACCT | BNK\_ID\_NBR | VARCHAR2(20) | ABA\_ROUTING | 92.7 | 99.8 | High | 0610\*\*\*\*\* |
| F-0014 | FINPRD | SYSADM.PS\_VENDOR\_ADDR | ADDRESS1 | VARCHAR2(55) | STREET | 97.7 |   | Info |   |
| F-0015 | FINPRD | SYSADM.PS\_VENDOR\_ADDR\_PHN | PHONE | VARCHAR2(24) | PHONE | 71.2 |   | Info |   |
| F-0016 | FINPRD | SYSADM.PS\_VOUCHER | INVOICE\_ID | VARCHAR2(30) | SSN | 6.3 | 88.1 | Medium | 4471\*\*\*\*\* |
| F-0017 | FINPRD | SYSADM.PS\_JRNL\_LN | LINE\_DESCR | VARCHAR2(30) | PAN | 0 |   | Low |   |
| F-0018 | MDMPRD | MDM.ITEM | CASE\_GTIN | CHAR(14) | PAN | 100 | 10.1 | High | 1004 18\*\* \*\*\*\* 41 |
| F-0019 | MDMPRD | MDM.ITEM\_XREF | VENDOR\_ITEM\_NO | VARCHAR2(18) | SSN | 61.6 | 88.8 | High | 7203\*\*\*\*\* |
| F-0020 | MDMPRD | MDM.VENDOR | CONTACT\_EMAIL | VARCHAR2(80) | EMAIL | 77.5 |   | Info |   |
| F-0021 | MDMPRD | MDM.VENDOR | CONTACT\_PHONE | VARCHAR2(24) | PHONE | 80.2 |   | Info |   |
| F-0022 | WHSPRD | WMS.PALLET | LPN\_SSCC | CHAR(18) | PAN | 100 | 9.9 | High | 0000 41\*\* \*\*\*\* \*\*27 |
| F-0023 | WHSPRD | WMS.TRAILER | SEAL\_NO | VARCHAR2(12) | SSN | 34.7 | 89.2 | Medium | 5502\*\*\*\*\* |
| F-0024 | WHSPRD | WMS.PICKER | PICKER\_NAME | VARCHAR2(60) | NAME | 96 |   | Info |   |
| F-0025 | WHSPRD | WMS.CARRIER | DISPATCH\_PHONE | VARCHAR2(24) | PHONE | 91.1 |   | Info |   |
| F-0026 | PRCPRD | PRC.PROMO | OFFER\_CODE | VARCHAR2(16) | PAN | 12.5 | 10.3 | Medium | 2026 04\*\* \*\*\*\* 0118 |
| F-0027 | PRCPRD | PRC.COST\_FILE | VENDOR\_REF | VARCHAR2(20) | SSN | 8.8 | 88.4 | Medium | 6180\*\*\*\*\* |
| F-0028 | PRCPRD | PRC.APPROVER | EMAIL | VARCHAR2(80) | EMAIL | 100 |   | Info |   |
| F-0029 | EDWPRD | DW.DIM\_ASSOCIATE | ASSOC\_NO | CHAR(9) | SSN | 100 | 0 | High | 0000\*\*\*\*\* |
| F-0030 | EDWPRD | DW.DIM\_ASSOCIATE | SSN\_SHA1 | CHAR(40) | HEX\_40 | 100 |   | Info | 9f2c…e1a7 |
| F-0031 | EDWPRD | DW.DIM\_ASSOCIATE | BIRTH\_YR | NUMBER(4) | YEAR | 100 |   | Info | 19\*\* |
| F-0032 | EDWPRD | DW.DIM\_ASSOCIATE | ASSOC\_NAME | VARCHAR2(80) | NAME | 100 |   | Info |   |
| F-0033 | EDWPRD | DW.DIM\_MEMBER | LOYALTY\_NO | CHAR(16) | PAN | 100 | 10 | High | 4400 81\*\* \*\*\*\* 2093 |
| F-0034 | EDWPRD | DW.DIM\_MEMBER | EMAIL | VARCHAR2(120) | EMAIL | 64.9 |   | Info |   |
| F-0035 | EDWPRD | DW.DIM\_MEMBER | ZIP5 | CHAR(5) | ZIP | 98.8 |   | Info |   |
| F-0036 | EDWPRD | DW.FACT\_BASKET | TENDER\_TOKEN | CHAR(16) | PAN | 71.4 | 0 | High | 4147 09\*\* \*\*\*\* 6630 |
| F-0037 | EDWPRD | DW.DIM\_ITEM | CASE\_GTIN | CHAR(14) | PAN | 100 | 10.1 | High | 1004 18\*\* \*\*\*\* 41 |
| F-0038 | EDWPRD | DW.DIM\_VENDOR | VENDOR\_NO | CHAR(9) | SSN | 100 | 0 | High | 0000\*\*\*\*\* |
| F-0039 | EDWPRD | DW.FACT\_LABOR | ASSOC\_NO | CHAR(9) | SSN | 100 | 0 | High | 0000\*\*\*\*\* |
| F-0040 | REPRD | LEASE.LANDLORD | CONTACT\_NAME | VARCHAR2(80) | NAME | 93.6 |   | Info |   |
| F-0041 | REPRD | LEASE.LANDLORD | PHONE | VARCHAR2(24) | PHONE | 90.1 |   | Info |   |
| F-0042 | REPRD | LEASE.PARCEL | PARCEL\_ID | VARCHAR2(20) | SSN | 17.9 | 88.7 | Medium | 1990\*\*\*\*\* |
| F-0043 | RXQA | RX.PATIENT | LAST\_NAME | VARCHAR2(40) | NAME | 3.1 |   | Info | Xqvtrm |
| F-0044 | RXQA | RX.PATIENT | DOB | DATE | DOB | 100 |   | High | 19\*\*-\*\*-\*\* |
| F-0045 | RXQA | RX.PATIENT | ADDR1 | VARCHAR2(60) | STREET | 98.9 |   | Info |   |
| F-0046 | RXQA | RX.PATIENT | PHONE1 | VARCHAR2(20) | PHONE | 0 |   | Info | 000-000-0000 |
| F-0047 | RXQA | RX.PATIENT\_INS | MEMBER\_ID | VARCHAR2(24) | HEALTH\_PLAN\_ID | 91.7 |   | High | W\*\*\*\*2841 |
| F-0048 | RXQA | RX.PRESCRIPTION | RX\_NO | NUMBER(9) | SSN | 100 | 88.9 | High | 6120\*\*\*\*\* |
| F-0049 | RXQA | RX.PRESCRIPTION | NDC | CHAR(11) | NDC | 100 |   | High | 00071-\*\*\*\*-\*\* |
| F-0050 | RXQA | RX.PRESCRIPTION | DX\_CD | VARCHAR2(8) | ICD10 | 22.7 |   | Medium | E11.\* |
| F-0051 | RXPRD | RX.PATIENT | LAST\_NAME | VARCHAR2(40) | NAME | 100 |   | Info |   |
| F-0052 | RXPRD | RX.PATIENT | DOB | DATE | DOB | 100 |   | High | 19\*\*-\*\*-\*\* |
| F-0053 | RXPRD | RX.PATIENT | ADDR1 | VARCHAR2(60) | STREET | 98.9 |   | Info |   |
| F-0054 | RXPRD | RX.PATIENT | PHONE1 | VARCHAR2(20) | PHONE | 96.2 |   | Info |   |
| F-0055 | RXPRD | RX.PATIENT\_INS | MEMBER\_ID | VARCHAR2(24) | HEALTH\_PLAN\_ID | 91.7 |   | High | W\*\*\*\*2841 |
| F-0056 | RXPRD | RX.PRESCRIPTION | RX\_NO | NUMBER(9) | SSN | 100 | 88.9 | High | 6120\*\*\*\*\* |
| F-0057 | RXPRD | RX.PRESCRIPTION | NDC | CHAR(11) | NDC | 100 |   | High | 00071-\*\*\*\*-\*\* |

… (96 more rows in the original file)

**Sheet: Coverage**

| Coverage by database |   |   |   |   |   |
|---|---|---|---|---|---|
| DB ID | DB name | Env | Result | Findings | Remark |
| D001 | HCMPRD | PROD | Scanned | 10 |   |
| D002 | FINPRD | PROD | Scanned | 7 |   |
| D003 | MDMPRD | PROD | Scanned | 4 |   |
| D004 | WHSPRD | PROD | Scanned | 4 |   |
| D005 | PRCPRD | PROD | Scanned | 3 |   |
| D006 | EDWPRD | PROD | Scanned | 11 |   |
| D007 | REPRD | PROD | Scanned | 3 |   |
| D008 | HCMQA | QA | Not scanned | 0 | Non-production, outside scan scope |
| D009 | HCMDEV | DEV | Not scanned | 0 | Non-production, outside scan scope |
| D010 | FINQA | QA | Not scanned | 0 | Non-production, outside scan scope |
| D011 | MDMQA | QA | Not scanned | 0 | Non-production, outside scan scope |
| D012 | WHSQA | QA | Not scanned | 0 | Non-production, outside scan scope |
| D013 | EDWQA | QA | Not scanned | 0 | Non-production, outside scan scope |
| D014 | PRCDEV | DEV | Not scanned | 0 | Non-production, outside scan scope |
| D015 | RXQA | QA | Scanned | 8 |   |
| D016 | RXPRD | PROD | Scanned | 10 |   |
| D017 | RXDR | DR | Not scanned | 0 | Standby of RXPRD |
| D018 | CATPRD | PROD | Scanned | 7 |   |
| D019 | TIMPRD | PROD | Scanned | 4 |   |
| D020 | FUELPRD | PROD | Scanned | 5 |   |
| D021 | MAINTPRD | PROD | Scanned | 3 |   |
| D022 | CATQA | QA | Scanned | 7 |   |
| D023 | TIMQA | QA | Scanned | 1 |   |
| D024 | POSHQ | PROD | Scanned | 6 |   |
| D025 | ECOMPRD | PROD | Scanned | 6 |   |
| D026 | LOYPRD | PROD | Scanned | 6 |   |
| D027 | GARNPRD | PROD | Scanned | 3 |   |
| D028 | ACHPRD | PROD | Scanned | 3 |   |
| D029 | MERCHPRD | PROD | Scanned | 2 |   |
| D030 | SHELFPRD | PROD | Scanned | 2 |   |
| D031 | LABORPRD | PROD | Scanned | 3 |   |
| D032 | SQLDBA | PROD | Scanned | 1 |   |
| D033 | LOYQA | QA | Not scanned | 0 | Non-production, outside scan scope |
| D034 | MERCHUAT | QA | Not scanned | 0 | Non-production, outside scan scope |
| D035 | ECOMQA | QA | Not scanned | 0 | Non-production, outside scan scope |
| D036 | RXIMG | PROD | Scanned | 3 |   |
| D037 | SAFETYPRD | PROD | Scanned | 4 |   |
| D038 | COUPONARC | PROD | Scanned | 3 |   |
| D039 | CLINICPRD | PROD | Scanned | 4 |   |
| D040 | STORERPT | PROD | Scanned | 3 |   |
| D041 | BADGEPRD | PROD | Scanned | 3 |   |
| D042 | JOBSPRD | PROD | Scanned | 4 |   |
| D043 | MENUWEB | PROD | Scanned | 0 |   |
| D044 | RECIPES | PROD | Scanned | 0 |   |
| D045 | OPSWIKI | PROD | Scanned | 2 |   |
| D046 | DELIVPRD | PROD | Scanned | 4 |   |
| D047 | DELIVQA | QA | Not scanned | 0 | Non-production, outside scan scope |
| D048 | GEOPRD | PROD | Scanned | 1 |   |
| D049 | TELEMPRD | PROD | Scanned | 1 |   |
| D050 | GITDB | PROD | Scanned | 2 |   |
| D051 | APPEVT | PROD | Failed | 0 | No connector for this engine |
| D052 | RECOMM | PROD | Failed | 0 | No connector for this engine |
| D053 | STOREPOS | PROD | Scanned | 0 | Stores 014, 052 and 109 only |

**Sheet: Run notes**

| Item | Meaning |
|---|---|
| Hit rate % | Share of sampled rows in which the detector's pattern appeared at least once. |
| Valid % of hits | PAN: share of hits that pass the mod-10 check. SSN: share of hits the Social Security Administration could have issued. ABA, DEA, NPI: share of hits with a correct check digit. Blank for detectors with no check. |
| Tool rating | Set by the tool from the hit rate. High is 50 and over, Medium is 5 to under 50, Low is under 5. Contact and generic detectors are always Info. |
| PAN detector | 13 to 19 digits, spaces and dashes ignored. |
| SSN detector | 9 digits, with or without dashes. |
| HEX\_40, NUMERIC\_n | Generic shape detectors. They describe the format and nothing else. |
| Free text | Scanned for PAN and SSN in columns up to 4,000 characters, plus MySQL text types. |
| Scope | All production databases the tool can connect to, and three test databases the application teams volunteered (RXQA, CATQA, TIMQA). |
| Images | Scanned image files behind RXIMG were not opened. |

## software\_entitlements\_and\_quotes.xlsx

[Open the file](inputs/software_entitlements_and_quotes.xlsx) · Excel workbook, 8 KB

**Sheet: Owned**

| Database-related software owned |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Software Asset Management, updated 2026-04-09 |   |   |   |   |   |   |   |
| Vendor | Product | Metric | Quantity | Contract | Support / SA through | Where used | Remarks |
| Oracle | Database Enterprise Edition | Processor | 64 | OD-DMF-0922 | 2027-05-31 | ORA-VC1 | See ordering document for how ORA-VC1 is counted |
| Oracle | Database Enterprise Edition | Processor | 16 | OD-DMF-0922 | 2027-05-31 | ORA-RX |   |
| Oracle | Database Enterprise Edition | Processor | 8 | OD-DMF-0922 | 2027-05-31 | ORA-DR |   |
| Oracle | Real Application Clusters | Processor | 16 | OD-DMF-0922 | 2027-05-31 | ORA-RX |   |
| Oracle | Partitioning | Processor | 64 | OD-DMF-0922 | 2027-05-31 | ORA-VC1 |   |
| Oracle | Diagnostics Pack | Processor | 16 | OD-DMF-0922 | 2027-05-31 | ORA-RX |   |
| Oracle | Database Standard Edition 2 | Processor (socket) | 10 | OD-DMF-0517 | 2027-05-31 | cltoras01-05 |   |
| Microsoft | SQL Server Enterprise Core | Core, sold in 2-packs | 72 | EA 8841207 | 2027-06-30 (SA active) | SQL-VC2 | Assigned to the 72 physical cores of cltesx31-33 |
| Microsoft | SQL Server 2017 Standard Core | Core, sold in 2-packs | 8 | Open license 2018 | No SA | cltsql11 |   |
| Microsoft | SQL Server 2014 Standard Core | Core, sold in 2-packs | 8 | Open license 2015 | No SA | cltsql14 |   |
| Microsoft | SQL Server 2012 Standard Core | Core, sold in 2-packs | 4 | Open license 2013 | No SA | cltsql09 |   |
| Microsoft | SQL Server 2019 Standard Core | Core, sold in 2-packs | 4 | EA 8841207 | 2027-06-30 (SA active) | cltgen33 (BADGEPRD) |   |
| Microsoft | SQL Server Developer | No charge | n/a | - | - | QA servers; cltgen32 |   |
| KeyHarbor | Transparent File Encryption agent | Server (OS instance) | 10 | KH-20771 | 2027-02-28 | 4 in use: cltfile01, cltfile02, cltsftp01, cltimg03 | Keys held in KeyHarbor manager, which is a separate appliance pair |
| KeyHarbor | Key Manager appliance | Pair | 1 | KH-20771 | 2027-02-28 | Charlotte / Raleigh | KMIP, up to 100 clients. Data Domain unit DD-CLT uses it today. |
| Data Domain | Encryption at rest license | Unit | 1 | PO 4471903 | 2028-01-31 | DD-CLT | On since 2022 |
| Queen City Merchant Services | Gateway token vault | Included in processing agreement | n/a | MSA 2023-118 | 2028-09-30 | POSHQ, ECOMPRD | Stored-card tokens for repeat charges at no added fee. One-time conversion of existing card numbers included, up to 2 million. |
| Red Hat | Enterprise Linux | Subscription | Site | RH-660418 | 2027-12-31 | All Linux servers |   |

**Sheet: Open quotes**

| Quotes in hand |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Prices are net of discount. Nothing here has been ordered. |   |   |   |   |   |   |   |
| Quote | Vendor | Product | Unit | Net unit price, USD | First-year support, % of net | Good through | Terms |
| Q-118402 | Oracle | Advanced Security option | Processor | 9000 | 0.22 | 2026-05-29 | Quantity to be confirmed by customer. Requires Enterprise Edition. |
| Q-118403 | Oracle | Active Data Guard option | Processor | 6900 | 0.22 | 2026-05-29 | Quantity to be confirmed by customer. Requires Enterprise Edition. |
| Q-118404 | Oracle | Database Enterprise Edition | Processor | 28500 | 0.22 | 2026-05-29 |   |
| KH-Q-3316 | KeyHarbor | Transparent File Encryption agent | Server (OS instance) | 4600 | 0 | 2026-07-31 | First-year support in price. Supports xfs, ext4 and NTFS on RHEL 8 and later and Windows Server 2016 and later, physical or virtual. Not supported on Oracle ASM or raw volumes. |
| VW-2026-0219 | VeilWorks | Test Data Manager, up to 25 sources | Annual subscription | 148000 | 0 | 2026-06-30 | Implementation services not included |
| MDB-77125 | MongoDB | Enterprise Advanced, 3-node set | Annual subscription | 58000 | 0 | 2026-06-30 | Per replica set |
| CDW-L-40118 | Microsoft | SQL Server 2022 Standard Core | 2-pack, with SA, first year | 4900 | 0 | 2026-05-31 |   |
| CDW-L-40119 | Microsoft | SQL Server 2022 Enterprise Core | 2-pack, with SA, first year | 15100 | 0 | 2026-05-31 |   |
| ORC-MY-5520 | Oracle | MySQL Enterprise Edition | Server, annual | 7500 | 0 | 2026-05-29 |   |
