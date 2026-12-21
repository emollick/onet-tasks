# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DBS-STD-02\_Database\_Standard\_v3.0.docx

[Open the file](output/DBS-STD-02_Database_Standard_v3.0.docx) · Word document, 52 KB

| **Document**    | DBS-STD-02                                                                                                                    |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------|
| **Version**     | 3.0. Replaces version 2.3 in full                                                                                             |
| **Effective**   | May 8, 2026, on approval by the Board                                                                                         |
| **Owner**       | Director, Database Services                                                                                                   |
| **Approved by** | Architecture and Standards Board (for decision May 7, 2026)                                                                   |
| **Next review** | May 2027                                                                                                                      |
| **Sits under**  | IS-POL-04 Information Classification Policy, version 5.1                                                                      |
| **Read with**   | FIN-PRO-11 Software Acquisition Procedure, revision 8                                                                         |
| **Applies to**  | All databases run by or for Dowd-Myers Food Stores, Inc., and the people and suppliers who choose, build, use or support them |
| **Class**       | Internal. May be given to suppliers who need it                                                                               |

#### Start here

This standard says how we choose and get database software, what you may do with it, and how we protect what is in it. Most people need only two or three sections.

| **You are**           | **You want to**                                                     | **Read**                                                                                                          |
|-----------------------|---------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| **Application owner** | Get a new database or service, or find out what you must look after | Sections [2](#who-does-what), [3](#classify-the-data-first) and [5](#get-database-software), then Appendix A      |
| **Developer**         | Pick a platform, use a free tool, or get test data                  | Sections [4](#choose-a-platform), [6](#what-you-may-and-may-not-do-with-it) and [8](#test-and-development-copies) |
| **Purchasing or SAM** | Buy, renew or write an RFP                                          | Sections [5](#get-database-software) and [6](#what-you-may-and-may-not-do-with-it), then Appendix B               |
| **DBA**               | Build, encrypt, patch, back up or retire a database                 | All of it, mainly sections [6](#what-you-may-and-may-not-do-with-it) to [10](#keep-versions-supported)            |
| **Supplier**          | Know what we will ask of you                                        | Section [4](#choose-a-platform) and Appendix B                                                                    |

**Five rules that apply to everyone**

- Open a ticket before you buy, download or switch on anything, even if it is free. ([5.1](#r_ticket))

- What is in the database sets its class, not what the form says. ([3.1](#r_content))

- Restricted information is encrypted everywhere, including test copies and backups. ([7.1](#r_encrypt))

- Real Restricted information does not go into test or development. ([8.1](#r_notlive))

- Card security codes are never stored. ([7.13](#r_cvv))

Numbered paragraphs are the requirements. "Shall" marks a requirement and "should" marks advice. Tables are part of the requirement that refers to them.

#### Scope

1.  This standard shall apply to every database that holds company information: production, standby, test and development, in data centers, distribution centers and stores, and at any supplier who runs one for us.

2.  It shall also apply to anything that reads or writes a database: query tools, drivers, browser add-ins, containers, masking tools and AI assistants.

3.  It does not cover spreadsheets, or Microsoft Access files used by one person. IS-POL-04 still applies to what is in them.

4.  A new, copied, moved or upgraded database shall meet this standard from its first day. A database already in service that falls short shall have an approved exception (section [11](#exceptions)). Where IS-POL-04 itself is met, a dated plan agreed with Database Services is enough.

#### Who does what

Table 1. Roles

| **Role**                            | **Responsible for**                                                                                                                                               |
|-------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Information owner**               | A named manager in the business. Says what the data is for, who may see it and how long it is kept. Signs exceptions with the Chief Information Security Officer. |
| **Application team**                | Opens tickets, removes data the application does not need, and plans upgrades with the vendor.                                                                    |
| **Database Services**               | Rules on database software, builds and runs databases, encrypts them, and keeps the inventory.                                                                    |
| **Software Asset Management (SAM)** | Checks what we already own, confirms license counts, accepts terms and places orders.                                                                             |
| **Information Security**            | Scans content, reviews hosted services and outside connections, and keeps the exception log.                                                                      |
| **Privacy Officer**                 | Joins any decision that involves health information.                                                                                                              |
| **General Counsel's office**        | Accepts license terms alongside SAM. Issues, narrows and releases legal holds.                                                                                    |

5.  Every database shall have an information owner recorded in the inventory by name, not by department. When the owner leaves, the department shall name another within 30 days.

6.  Database Services shall record each database in the inventory before it goes live: owner, class and the reason for it, engine, edition, full version and patch level, server, license used, encryption at rest and on the network, where the key is kept, backup location, recovery tier and the date vendor support ends.

#### Classify the data first

The class decides which platform you may use and how it is protected, so settle it before you choose software.

Table 2. Information classes, from IS-POL-04

| **Class**        | **What you will find in a database**                                                                                                                                                                                          |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Restricted**   | Social Security and other government ID numbers, driver's license numbers, bank account numbers, full payment card numbers, and health information tied to a person, including prescriptions, immunizations and injury claims |
| **Confidential** | Cost files, customer contact details, loyalty history, lease terms, payment tokens, last four digits of a card                                                                                                                |
| **Internal**     | Item file, work orders, shelf plans                                                                                                                                                                                           |
| **Public**       | Recipes, store hours, published menus                                                                                                                                                                                         |

7.  A database shall take the class of the most sensitive item found in it. Free text, notes and logs count. What the intake form says is a starting point only.

8.  Information Security shall scan each production database before it goes live and once a year after that. Where the tool cannot read the engine, or the data is in image files, the information owner and Database Services shall look at a sample by hand and record what they saw.

9.  A person shall confirm the class and record the reason. A scan tool's rating is not enough by itself. A pattern that appears in every row may be an item or loyalty number, and one real Social Security number in a notes field makes the database Restricted.

10. A production database whose content nobody has checked shall be handled as Restricted until somebody has.

11. A copy, extract, standby or backup shall keep the class of its source until every Restricted item has been removed, or replaced so that it cannot be turned back.

12. A Social Security, driver's license, account or card number that has been hashed or encrypted shall keep its class. These numbers are short enough for a computer to try every one and match the hash.

#### Choose a platform

Work down this list and stop at the first one that fits: an existing database that already does the job; a new database on capacity we already license; a platform in Table [3](#tbl_platforms) that needs no license; a purchase.

Table 3. Approved platforms for new databases

| **Platform**                          | **Version**        | **Vendor support ends** | **Use it for**                                                                               | **Restricted information?**                                                                                              |
|---------------------------------------|--------------------|-------------------------|----------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| **SQL Server Standard or Enterprise** | 2022               | Jan 2033                | Purchased applications and line-of-business systems. Runs on the licensed SQL Server cluster | Yes. Transparent Data Encryption (TDE)                                                                                   |
| **PostgreSQL Community**              | 17                 | Nov 2029                | New applications we build                                                                    | Yes. Approved file encryption agent                                                                                      |
| **Oracle Enterprise Edition**         | 19c                | Dec 2029                | Applications whose vendor requires it                                                        | Yes. File encryption agent on file systems; TDE only where SAM has recorded the Advanced Security option for that server |
| **Oracle Standard Edition 2**         | 19c                | Dec 2029                | Applications that require Oracle but no Enterprise option                                    | Yes. File encryption agent. TDE is not part of this edition                                                              |
| **MySQL Community**                   | 8.4 LTS            | Apr 2032                | Public and internal websites                                                                 | No                                                                                                                       |
| **MongoDB Community**                 | 8.0                | Oct 2029                | Document data behind our own application servers                                             | No                                                                                                                       |
| **SQL Server Express**                | 2022               | Jan 2033                | Small local databases, up to 10 GB each                                                      | No. TDE is not part of this edition                                                                                      |
| **SQL Server Developer**              | Same as production | Same as production      | Test and development only                                                                    | No                                                                                                                       |

13. New databases shall use a platform and version in Table [3](#tbl_platforms). Anything else shall wait until Database Services has added it to the table.

14. Restricted information shall be kept only on a platform whose row says "Yes".

15. Oracle software shall be installed only on servers that Database Services has set aside for Oracle. Licenses can be counted on every host in a virtual cluster, so one small Oracle guest on a shared cluster can cost as much as the whole cluster.

16. Oracle Standard Edition 2 shall run only on a server whose chassis takes no more than two processors. Empty sockets count.

17. The requester should choose the lowest edition that meets the need. Finance, HR and pharmacy systems do not get a higher edition by default.

#### Get database software

Table 4. What to attach to your ticket

| **Type**                         | **Attach**                                                                                                               | **Watch for**                                                                         |
|----------------------------------|--------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| **Paid license or subscription** | Quote, the vendor's definition of what is counted, and a quantity worksheet                                              | Cluster counting, options, yearly support, minimum quantities                         |
| **Free or open source**          | Link to the license text, version, date support ends                                                                     | Free for individuals or small companies only. Free for testing but not for production |
| **Hosted service**               | Terms, security questionnaire, list of data it will hold. With health information, a signed business associate agreement | Free plans, sign-up terms, where the data goes, how we get it back                    |
| **Trial or browser add-in**      | The same as the paid or hosted version                                                                                   | Trials that send live data to the vendor                                              |

18. Nobody shall buy, subscribe to, renew, download, install or switch on database software or a database tool, at any price including free, until Database Services has ruled on a service desk ticket. Trials and browser add-ins are included.

19. Database Services shall rule within 10 business days of a complete ticket and shall record the reason on the ticket.

20. SAM shall check whether we already own what is needed before any quote is accepted.

21. SAM shall confirm the license quantity on a worksheet filed with the ticket before an order is placed. The worksheet shall show the contract's definition, the servers, the count and who counted. A reseller's figure is not a confirmation. The number of virtual CPUs is not a count unless the contract says so.

22. Only SAM or the General Counsel's office shall accept license or service terms. Nobody else shall click "I agree" for the company.

23. Spending shall be approved as FIN-PRO-11 section 3 requires, on the first-year cost including support. One need is one purchase.

24. A hosted database or service shall not receive company data until the Information Security review is complete and SAM or the General Counsel's office has accepted the terms. The supplier shall meet Appendix B.

25. No health information shall go to a supplier until a business associate agreement is signed. A vendor's statement that it is "HIPAA certified" does not replace the agreement or the review.

26. Free, starter and trial plans of hosted services shall not be used for Confidential or Restricted information.

27. Letters, calls, questionnaires and offers of a license review from a vendor shall go to SAM unanswered.

#### What you may and may not do with it

Table 5. Uses allowed and not allowed

| **Software**                                    | **You may**                                                                                                         | **You may not**                                                                                                                                 |
|-------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| **SQL Server Developer**                        | Build and test, and let business users carry out acceptance testing                                                 | Run anything people rely on for daily work, including dashboards and reports                                                                    |
| **SQL Server Express**                          | Run small production databases that hold no Restricted information                                                  | Use it to avoid a license for a database that will outgrow 10 GB                                                                                |
| **Oracle Enterprise Edition options and packs** | Use an option only on servers where SAM has recorded a license for it                                               | Use AWR, ADDM or ASH reports, SQL Tuning Advisor, TDE, Data Redaction, Active Data Guard or any other option because it happens to be installed |
| **Oracle Standard Edition 2**                   | Use Statspack for performance reports                                                                               | Use the Diagnostics or Tuning Pack. They cannot be licensed for this edition                                                                    |
| **Oracle Database Express Edition or Free**     | Ask. Not approved today                                                                                             | Install it on store, office or production machines. The vendor provides no support or patches                                                   |
| **MySQL Community**                             | Run our own internal and public websites                                                                            | Build it into something we give or sell to others without a ruling from the General Counsel's office                                            |
| **MongoDB Community**                           | Run it behind our own applications. Internal use does not oblige us to publish our code                             | Offer the database itself as a service to people outside the company                                                                            |
| **Java on database and ETL servers**            | Use the supported OpenJDK build that Database Services names                                                        | Install Oracle's own Java without a ruling. It is priced on all employees, not on the people who use it                                         |
| **Container tools**                             | Use the open source tool SAM has approved, with images of platforms in Table [3](#tbl_platforms) and generated data | Use Docker Desktop's free plan. It is not offered to companies of our size                                                                      |
| **Query tools**                                 | Use the packaged tool SAM provides, under your own read-only account                                                | Save result sets that contain Restricted information, or turn on features that send data or queries outside                                     |
| **AI assistants and browser add-ins**           | Use ones that Information Security has reviewed and SAM has accepted                                                | Send table names, queries or result rows to an outside service that has not been through section [5](#get-database-software)                    |

28. Database software and tools shall be used only as Table [5](#tbl_maymaynot) and the recorded license allow.

29. A DBA shall not switch on an option, pack or edition feature until the ticket shows the license SAM has recorded for that server. "Installed" does not mean "licensed".

30. On every Oracle database, the setting CONTROL_MANAGEMENT_PACK_ACCESS shall match the packs SAM has recorded for that server, and shall be NONE where there are none.

31. An Oracle standby shall be either mounted and applying changes, or open for reading with apply stopped. Both at once is Active Data Guard, which needs its own license.

32. Database Services and SAM shall compare the features, editions and quantities in use with what we own: every quarter for Oracle, once a year for everything else, and before any renewal. Both shall sign the result.

33. Test, development and standby copies shall be licensed in the same way as production unless the edition or contract says otherwise.

#### Protect Restricted information

##### Encryption at rest

34. Restricted information shall be encrypted at rest in every environment: production, standby, test and development. The check is simple. A data file, disk image or backup copied off the server cannot be read on another machine.

35. The method shall be the one shown for that platform in Table [3](#tbl_platforms). Encryption that works only inside a storage array, virtual machine datastore or backup appliance does not count.

36. Image and document files that belong to the database shall be encrypted in the same way as the database.

37. Backups and exports shall already be encrypted when they leave the server.

38. Database Services shall prove it when encryption is switched on and once a year after that, by copying a data file and a backup to another machine, trying to open them, and filing the result.

##### Keys

39. Keys shall be kept in the company key manager or vault. They shall not be kept in the database software home, on the database server's own disks without other protection, or in the same backup as the data.

40. Database Services shall change master keys once a year, and within five business days when a key may have been exposed or a person who could reach it has left.

##### On the network

41. Every connection that carries Restricted information shall use TLS 1.2 or later, or Oracle native network encryption set to REQUIRED with AES-256. This includes replication to a standby, backup traffic and links between our own buildings.

##### Who gets in, and the record of it

42. Each person shall use their own named account. A batch job shall use a service account that has a named owner and that people do not log in with. Shared DBA accounts are not allowed.

43. The information owner shall confirm the list of people with access every six months. Access shall be removed within one business day of someone leaving or changing jobs.

44. Logins, failed logins, changes to privileges, DBA activity, and reads of Restricted information from outside the application shall be logged. Logs shall be kept for one year, or longer where the Privacy Officer requires it, in a place DBAs cannot change. The latest 90 days shall be searchable at once.

45. Passwords and keys shall not appear in scripts, source code, tickets or chat.

##### Payment cards

46. The card security code, PIN and full magnetic stripe or chip data shall never be stored once a payment is authorized, encrypted or not, for any length of time. This includes notes, logs and test data.

47. Full payment card numbers shall not be stored in any database. Applications that need to charge a card again shall keep the payment gateway's token. The last four digits may be kept.

##### Social Security and other ID numbers

48. Social Security numbers shall be stored only where a law requires them, such as payroll, tax, garnishment and injury claims. Every other system shall use the associate, vendor or customer number.

49. Social Security numbers shall not be sent to the data warehouse or any other downstream system, in clear, hashed or encrypted form, unless that system meets [7.15](#r_ssn).

##### Where it leaks

50. Request and payload logging shall be off in production. When it is needed to trace a fault, the ticket shall carry an end date no more than 14 days away and card, ID and health fields shall be masked before they are written.

51. Screens with a free-text field should warn users not to type card or ID numbers, and should block card numbers where the application can.

52. Restricted information shall not go to an outside company until the Information Security review is complete and the agreements the law requires are signed.

53. The information owner shall set how long Restricted information is kept and name the law, contract or business need. It shall be deleted when that time is up, unless a legal hold applies.

54. Anyone who finds Restricted information where it does not belong shall tell the Security Operations desk the same day.

#### Test and development copies

55. Test and development databases shall not hold real Restricted information. Use generated data first, and a masked copy only where generated data will not do.

56. Masking shall replace every Restricted field with made-up values that cannot be turned back or matched to production, before anyone on the test team can open the copy. Scrambling names and telephone numbers is not enough.

57. For health information, masking shall also replace names, addresses, birth and service dates, telephone numbers, email addresses, health plan numbers and prescription numbers. The Privacy Officer shall approve the result in writing.

58. Information Security shall scan the masked copy before it is opened to anyone. The result shall be filed with the inventory.

59. A copy that has not passed that scan shall keep the class of its source. Section [7](#protect-restricted-information) applies to it in full, and only people cleared for the production data shall have access.

60. Copies shall be refreshed when a project asks, not on a calendar. Development copies shall be made from masked test copies, never from production.

61. Every test or development copy shall have an owner and a deletion date no more than 12 months away.

#### Run, back up and retire

62. Every production database shall be in the monitoring console before it goes live. The on-call DBA shall review alerts by 08:00 each day.

63. Database Services shall keep a weekly performance report for each production database, made with tools licensed for that edition: Query Store on SQL Server, Statspack on Oracle unless SAM has recorded the Diagnostics Pack for that server.

64. Security patches the vendor rates critical shall be applied within 30 days. All others shall be applied within 90 days.

65. Databases shall have a full backup every week, an incremental every day and log backups every 30 minutes, with a copy at the second site by the next day. Where an engine has no incremental backup, a daily full backup shall be taken. A local store database that can be rebuilt from its source is exempt if the inventory says so.

66. Backups shall be kept for 35 days. A year-end backup shall be kept for longer only where the information owner names the law or contract that requires it, and for no more than that period.

67. Database Services shall carry out a test restore once a year, and file the result, for every Tier 1 production database and every one that holds Restricted information. Tier 1 means that an outage stops stores, pharmacies, distribution centers or pay.

68. When the General Counsel's office issues a legal hold, Database Services shall stop every purge, refresh and backup expiry that touches the held records the same business day and confirm it in writing. Only the General Counsel's office can narrow or release a hold, and only in writing.

69. A legal hold does not suspend section [7](#protect-restricted-information). If held records contain something this standard says shall not be kept, Database Services shall tell the General Counsel's office which field it is, what is in it and why it matters, and shall leave it unchanged until the office replies in writing.

70. A database with no logins for 90 days shall be reviewed with its information owner. Keeping it "just in case" is not a reason.

71. A database that is no longer needed shall be retired within 90 days: confirm that no hold or retention rule applies, destroy the data so that it cannot be recovered, let its backups expire, release the license and close the inventory entry.

#### Keep versions supported

72. Every database and the operating system under it shall run a version for which its vendor still issues security patches.

73. Database Services and the application team shall agree a replacement plan 12 months before vendor support ends. The old version shall be replaced at least 90 days before that date.

74. Database Services shall check the versions and dates in Table [3](#tbl_platforms) every January and July.

75. Contracts for purchased applications shall require the vendor to support a database version that itself has at least 12 months of vendor support left.

#### Exceptions

76. An exception shall be approved by the Chief Information Security Officer and the information owner together. Database Services advises and does not approve.

77. It shall name the gap, the substitute protection, the person responsible and the end date.

78. It shall last no more than 180 days and may be renewed once. After that the database meets the standard or is taken out of service.

79. There shall be no exception to a requirement set by law, or by a contract with the payment card brands or our card processor. That includes [7.13](#r_cvv). An exception cannot allow us to use software beyond its license.

80. Information Security shall review the log each month and tell the information owner 30 days before an exception ends. The log is class Confidential.

#### How we check

Table 6. Checks and evidence

| **What is checked**                                                                                           | **Evidence**                                     | **Who**                                 | **How often**                               |
|---------------------------------------------------------------------------------------------------------------|--------------------------------------------------|-----------------------------------------|---------------------------------------------|
| **Inventory complete, owner named, class confirmed ([2.1](#r_owner), [2.2](#r_inventory), [3.3](#r_person))** | Inventory, with scan result and reason for class | Database Services, Information Security | Every quarter                               |
| **Restricted information encrypted ([7.1](#r_encrypt) to [7.4](#r_backupenc))**                               | Record of the copy-off test ([7.5](#r_prove))    | Database Services                       | Every year                                  |
| **Keys apart from data ([7.6](#r_keys))**                                                                     | Key location and backup contents list            | Information Security                    | Every year                                  |
| **Licenses match use ([6.3](#r_packparam), [6.5](#r_compare))**                                               | Signed comparison                                | Database Services, SAM                  | Every quarter for Oracle; yearly for others |
| **Test copies clean ([8.2](#r_mask) to [8.4](#r_maskscan))**                                                  | Scan result for each copy                        | Information Security                    | At each refresh                             |
| **Access current ([7.10](#r_review))**                                                                        | Owner's signed list                              | Information owner                       | Every six months                            |
| **Versions and patches ([9.3](#r_patch), [10.1](#r_supported))**                                              | Version report against Table [3](#tbl_platforms) | Database Services                       | Every quarter                               |
| **Restores work ([9.6](#r_restore))**                                                                         | Restore test record                              | Database Services                       | Every year                                  |
| **Exceptions current ([11.3](#r_exc180))**                                                                    | Exception log                                    | Information Security                    | Every month                                 |

81. Database Services shall give Internal Audit these records on request. Associates who ignore this standard may face discipline under IS-POL-04.

82. This standard shall be reviewed every year and when IS-POL-04 or FIN-PRO-11 changes.

#### Appendix A. Request checklist

Paste this into your service desk ticket. A ticket with every line answered is complete, and the 10 business days in 5.2 start then.

| **Question**                                                                                                     | **Your answer** |
|------------------------------------------------------------------------------------------------------------------|-----------------|
| What do you need to do? Describe the need, not the product.                                                      |                 |
| Product, edition and version you have in mind, if any                                                            |                 |
| Paid, free or open source, hosted, trial or add-in?                                                              |                 |
| Who is the information owner? Give a name.                                                                       |                 |
| What data will it hold, read or send? List the fields.                                                           |                 |
| Does any field hold an ID, driver's license, bank, card or health item? Include notes, logs and uploaded images. |                 |
| Will any of it leave the company? To whom?                                                                       |                 |
| How many people, servers and locations? How much data in three years?                                            |                 |
| Production, test or both? Where will the test data come from?                                                    |                 |
| If it stops, what stops with it, and how soon does it hurt?                                                      |                 |
| How long must the data be kept, and which law or contract says so?                                               |                 |
| Date you need it, and what happens if it is late                                                                 |                 |
| Attached: the documents in Table [4](#tbl_steps) for this type                                                   |                 |

#### Appendix B. Requirements for suppliers

Purchasing attaches this standard to requests for proposals. Suppliers answer each line "Yes", "No" or "Partly", with evidence. Lines B1 to B5 apply to every product that uses a database. Lines B6 to B15 also apply when you host our data.

| **No.** | **Requirement**                                                                                                                                      | **Answer and evidence** |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| **B1**  | State the database engine, edition and version you need, and every option or pack. Your product shall run on a version in Table [3](#tbl_platforms). |                         |
| **B2**  | Support a newer database version at least 12 months before the old one leaves vendor support ([10.4](#r_appvendor)).                                 |                         |
| **B3**  | Give the license metric, its full definition and how you counted the quantity. State whether test and standby copies are charged for.                |                         |
| **B4**  | Work with TLS 1.2 or later, named accounts and the encryption methods in Table [3](#tbl_platforms).                                                  |                         |
| **B5**  | Do not store card security codes or full card numbers. Use our payment gateway's tokens ([7.13](#r_cvv), [7.14](#r_pan)).                            |                         |
| **B6**  | List every data field you hold or receive, where it is stored, and every subcontractor who can reach it. Keep our data in the United States.         |                         |
| **B7**  | Encrypt our data at rest, in backups and on every network, and keep the keys apart from the data.                                                    |                         |
| **B8**  | Do not use our live data in test, demonstration or training systems, or to train AI models.                                                          |                         |
| **B9**  | Give each person a named account with multi-factor sign-in, keep access logs for one year and share them when we ask.                                |                         |
| **B10** | Sign a business associate agreement before you receive any health information.                                                                       |                         |
| **B11** | Supply an independent security assessment less than 12 months old and a completed security questionnaire.                                            |                         |
| **B12** | Tell us within 24 hours of finding that our data may have been lost or exposed.                                                                      |                         |
| **B13** | Back up our data daily, keep a copy at a second site, and show us a restore test less than 12 months old.                                            |                         |

… (the rest is in the original file)

## DBS-STD-02\_v3.0\_Compliance\_Workbook.xlsx

[Open the file](output/DBS-STD-02_v3.0_Compliance_Workbook.xlsx) · Excel workbook, 70 KB

**Sheet: Summary**

| DBS-STD-02 v3.0: compliance workbook |   |   |
|---|---|---|
| Confidential. For Database Services, Information Security, Internal Audit and Legal only. Not for the intranet or suppliers. April 23, 2026. |   |   |
| Where we stand | Count | What it means |
| Databases in the inventory | 53 | One line covers the 118 identical store installs |
| Really hold Restricted information | 26 | Includes the checkout log (APPEVT), assumed until someone opens it |
| Declared Restricted by their owners | 9 | Two of these, POSHQ and FUELPRD, are not |
| Wrong class on the form | 21 | 19 go up, 2 come down |
| Restricted and not encrypted | 23 | 13 on agent servers, 6 with SQL Server TDE, 4 by removing the data. Live ones done by July 25 |
| Hold card numbers | 4 | CATPRD, CATQA, COUPONARC, STORERPT. The two catering ones also hold security codes |
| Use software beyond our license | 14 | 12 stop, 2 are bought (pharmacy) |
| Vendor support ended, or ending without a finished plan | 14 | 6 have ended, 3 end April 30, 5 more by January 2027 |
| Real data in test copies | 8 | One, CATQA, is under legal hold and stays locked |
| Have no named person as owner | 38 | Catering is the urgent one |
| Requests approved | 6 | 4 of them with changes |
| Requests declined | 9 | 7 get another way to do the job, at no cost |
| To spend this year | 295720 | Oracle encryption for pharmacy, and seven encryption agents |
| Left of \$300,000 | 4280 | No room for back support if Oracle asks for it |
| Cannot wait for the Board: by April 24 |   |   |
| •  Stop backup expiry for catering. The legal hold covers backups. Nothing in the file says the 35-day cycle was stopped, so it may still be deleting them. (Linda) |   |   |
| •  Send Doris the card-field request on the Catering hold sheet. (Linda) |   |   |
| •  Switch off the unlicensed Oracle packs on 11 databases. (Linda) |   |   |
| •  Remove the 11 offshore contractors from HCMQA, and lock HCMDEV and CATQA. (Patricia, Linda) |   |   |
| •  Switch off checkout request logging in APPEVT. (Tamika) |   |   |
| •  Tell Enterprise Analytics no on QueryPilot. They wanted it by April 20. (Linda) |   |   |
| •  Nobody answers Oracle's "health check" offer. (Zachary, Doris) |   |   |
| Sheets |   |   |
| Databases |   | All 53: real class, gaps, fix, who and when |
| Checks |   | The same, as a grid |
| Requests |   | 15 rulings, with replies ready to send |
| Spending |   | What we buy, what we do not, next year, and possible bills |
| Encryption agents |   | Which server gets one |
| Oracle licenses |   | Use against ownership, and the count behind the order |
| Exceptions |   | 11 closed, 9 to sign |
| Actions |   | Every step in date order |
| Catering hold |   | Draft request to Doris |
| Audit findings |   | Answer to each of Curtis's six |
| What changed |   | v2.3 rule by rule |
| Judgment calls |   | Assumptions and reasons |

**Sheet: Databases**

| Every database against DBS-STD-02 v3.0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Confidential. For Database Services, Information Security, Internal Audit and Legal only. Not for the intranet or suppliers. Numbers in brackets are paragraphs of v3.0. F- numbers are scan findings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Database | Use | Platform and version | Server | Information owner | Declared class | Real class | How we know | Where it falls short | How it gets encrypted | What we do, by date | Who | Finished by | Priority |
| D001 | HCMPRD | PROD | Oracle Enterprise 19.24 | cltorav11 | Patricia Vandenberg, HRIS | Restricted | Restricted | SSNs, bank accounts and driver's licenses confirmed (F-0001, F-0002, F-0007, F-0008) | Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>Unlicensed Oracle Diagnostics and Tuning Packs in use (6.1)<br>19.24 dates from early to mid 2024 (9.3) | File encryption agent on cltorav11 | Apr 24: Switch off the unlicensed Oracle packs (set pack access to NONE) and stop the Sunday AWR and ADDM reports. Use Statspack. Do not delete old reports or usage history.<br>Jun 6: Install a file encryption agent, encrypt data files, logs and exports, send backups out already encrypted, and … | Linda Snyder | 2026-06-06 | 1 Urgent |
| D002 | FINPRD | PROD | Oracle Enterprise 19.24 | cltorav12 | Corporate Accounting | Restricted | Restricted | 21.4% of vendor tax IDs are valid SSNs; vendor bank accounts (F-0011, F-0012) | Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>Unlicensed Oracle Diagnostics Pack in use (6.1)<br>19.24 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person (2.1) | File encryption agent on cltorav12 | Apr 24: Switch off the unlicensed Oracle packs (set pack access to NONE) and stop the Sunday AWR and ADDM reports. Use Statspack. Do not delete old reports or usage history.<br>Jul 18: Install the agent, encrypt, move to encrypted backups, and patch. Saturday, clear of close days WD1-WD5. | Linda Snyder | 2026-07-18 | 1 Urgent |
| D003 | MDMPRD | PROD | Oracle Enterprise 19.24 | cltorav13 | Merchandising Systems | Internal | Internal | The card and SSN hits are case GTINs and vendor item numbers. They pass the check at the rate random numbers do (F-0018, F-0019) | Unlicensed Oracle Diagnostics Pack in use (6.1)<br>19.24 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person (2.1) | Not required | Apr 24: Switch off the unlicensed Oracle packs (set pack access to NONE) and stop the Sunday AWR and ADDM reports. Use Statspack. Do not delete old reports or usage history.<br>Jul 11: Apply the current patch. | Linda Snyder | 2026-07-11 | 2 Fix by plan date |
| D004 | WHSPRD | PROD | Oracle Enterprise 19.24 | cltorav14 | Distribution | Internal | Internal | Card and SSN hits are pallet and seal numbers (F-0022, F-0023) | Unlicensed Oracle Diagnostics Pack in use (6.1)<br>19.24 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person (2.1) | Not required | Apr 24: Switch off the unlicensed Oracle packs (set pack access to NONE) and stop the Sunday AWR and ADDM reports. Use Statspack. Do not delete old reports or usage history.<br>Aug 23: Apply the current patch on the warehouses' closed day. | Linda Snyder | 2026-08-23 | 2 Fix by plan date |
| D005 | PRCPRD | PROD | Oracle Enterprise 19.24 | cltorav13 | Pricing Strategy | Confidential | Confidential | Cost files. Card and SSN hits are offer codes and vendor references (F-0026, F-0027) | Unlicensed Oracle Diagnostics Pack in use (6.1)<br>19.24 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person (2.1) | Not required | Apr 24: Switch off the unlicensed Oracle packs (set pack access to NONE) and stop the Sunday AWR and ADDM reports. Use Statspack. Do not delete old reports or usage history.<br>Jul 11: Apply the current patch. | Linda Snyder | 2026-07-11 | 2 Fix by plan date |
| D006 | EDWPRD | PROD | Oracle Enterprise 19.24 | cltorav15 | Enterprise Analytics | Confidential | Restricted | SSNs hashed with SHA-1 can be recovered by trying every number (F-0030). The tool rated this "Info". Loyalty, token and associate number hits are false alarms. Confidential once the hash is gone | Declared Confidential, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>Unlicensed Oracle Diagnostics Pack in use; Tuning Pack used until Nov 2025 (6.1)<br>19.24 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person … | Remove the data. No agent needed | Apr 24: Switch off the unlicensed Oracle packs (set pack access to NONE) and stop the Sunday AWR and ADDM reports. Use Statspack. Do not delete old reports or usage history.<br>May 29: Drop SSN\_SHA1 from DIM\_ASSOCIATE, rebuild the table so no old blocks remain, and stop the nightly feed sending it. … | Linda Snyder | 2026-08-08 | 1 Urgent |
| D007 | REPRD | PROD | Oracle Enterprise 19.24 | cltorav13 | Real Estate | Confidential | Confidential | Lease terms. The SSN hits are parcel numbers (F-0042) | Unlicensed Oracle Diagnostics Pack in use (6.1)<br>19.24 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person (2.1) | Not required | Apr 24: Switch off the unlicensed Oracle packs (set pack access to NONE) and stop the Sunday AWR and ADDM reports. Use Statspack. Do not delete old reports or usage history.<br>Jul 11: Apply the current patch. | Linda Snyder | 2026-07-11 | 2 Fix by plan date |
| D008 | HCMQA | QA | Oracle Enterprise 19.24 | cltorav21 | Patricia Vandenberg, HRIS | Internal | Restricted | Not scanned. Full copy of HCMPRD, so it holds the same SSNs and bank accounts | Declared Internal, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>19.24 dates from early to mid 2024 (9.3)<br>Real Restricted data in test (8.1)<br>11 offshore contractors can see live payroll data (8.5) | Agent on cltorav21 until masked | Apr 24: Remove access for the 11 offshore contractors and anyone not cleared for production. Cancel the next quarterly refresh.<br>Jun 13: Install the agent, encrypt database and backups, and patch.<br>Aug 28: Replace with a masked copy that passes the scan. | Patricia Vandenberg<br>Linda Snyder | 2026-08-28 | 1 Urgent |
| D009 | HCMDEV | DEV | Oracle Enterprise 19.24 | cltorav21 | Patricia Vandenberg, HRIS | Internal | Restricted | Not scanned. Clone of HCMQA | Declared Internal, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>19.24 dates from early to mid 2024 (9.3)<br>Real Restricted data in test (8.1) | Delete the copy | Apr 24: Lock all accounts.<br>May 15: Delete the database and its backups. Development gets a new clone from masked HCMQA after August 28. | Linda Snyder | 2026-05-15 | 1 Urgent |
| D010 | FINQA | QA | Oracle Enterprise 19.24 | cltorav22 | Corporate Accounting | Confidential | Restricted | Not scanned. Full copy of FINPRD | Declared Confidential, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>19.24 dates from early to mid 2024 (9.3)<br>Real Restricted data in test (8.1)<br>Owner is a department, not a person (2.1) | Agent on cltorav22 until masked | Apr 24: Cancel the quarterly refresh. Limit access to people cleared for production.<br>May 22: Pilot the file encryption agent here, with one of the six spares. Prove a copied data file and backup cannot be opened. Patch.<br>Aug 28: Replace with a masked copy that passes the scan. | Corporate Accounting (name needed)<br>Linda Snyder | 2026-08-28 | 1 Urgent |
| D011 | MDMQA | QA | Oracle Enterprise 19.24 | cltorav22 | Merchandising Systems | Internal | Internal | Not scanned. Copy of MDMPRD, which is Internal | 19.24 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person (2.1) | Not required | May 22: Apply the current patch. | Linda Snyder | 2026-05-22 | 3 Routine patching |
| D012 | WHSQA | QA | Oracle Enterprise 19.24 | cltorav23 | Distribution | Internal | Internal | Not scanned. Vendor test data and part of WHSPRD, which is Internal | 19.24 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person (2.1) | Not required | May 29: Apply the current patch. | Linda Snyder | 2026-05-29 | 3 Routine patching |
| D013 | EDWQA | QA | Oracle Enterprise 19.24 | cltorav23 | Enterprise Analytics | Confidential | Restricted | Not scanned. Holds every dimension in full, so it has the same hashed SSNs | Declared Confidential, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>19.24 dates from early to mid 2024 (9.3)<br>Real Restricted data in test (8.1)<br>Owner is a department, not a person (2.1) | Remove the data. No agent needed | May 29: Drop SSN\_SHA1 and rebuild the table on the same weekend as EDWPRD. Patch. Delete older exports and backups by July 3, then reclass to Confidential. | Linda Snyder | 2026-05-29 | 1 Urgent |
| D014 | PRCDEV | DEV | Oracle Enterprise 19.24 | cltorav22 | Pricing Strategy | Internal | Internal | Not scanned. Generated data | 19.24 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person (2.1) | Not required | May 22: Apply the current patch. | Linda Snyder | 2026-05-22 | 3 Routine patching |
| D015 | RXQA | QA | Oracle Enterprise 19.24 | cltorav24 | Martha Crabtree, Privacy and Pharmacy Compliance | Internal | Restricted | Only names and phones were scrambled. Birth dates, addresses, plan numbers, prescription numbers and diagnosis codes are still real (F-0044 to F-0050). This copy is not cleared | Declared Internal, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>19.24 dates from early to mid 2024 (9.3)<br>Real Restricted data in test (8.1) | Agent on cltorav24 until masked | Apr 24: Stop treating RXQA as cleared. Limit access to people cleared for RXPRD. Say whether any copy has gone outside the company.<br>Jun 13: Install the agent, encrypt database and backups, and patch.<br>Aug 28: Rewrite the mask script to cover every field in 8.3, run it, scan, and get the … | Martha Crabtree<br>Linda Snyder | 2026-08-28 | 1 Urgent |
| D016 | RXPRD | PROD | Oracle Enterprise + RAC 19.24 | cltrx01, cltrx02 | Martha Crabtree, Privacy and Pharmacy Compliance | Restricted | Restricted | Prescriptions and patient details (F-0051 to F-0060). Prescription numbers are not SSNs | Key is in the same backup as the server (7.6)<br>Encryption option (Advanced Security) in use without a license (6.1)<br>19.24 dates from early to mid 2024 (9.3) | TDE, already on. Must be licensed: storage is ASM, which the agent does not support | May 1: Take the key wallet out of the nightly server backup.<br>May 27: Place the Advanced Security order: 16 licenses for these two servers. See Spending.<br>Jun 30: Move the master key to the key manager and change it. If the key manager cannot serve Oracle, keep the wallet on a separate … | Linda Snyder<br>Zachary Mensah | 2026-08-29 | 1 Urgent |
| D017 | RXDR | DR | Oracle Enterprise 19.24 | rdudr01 | Martha Crabtree, Privacy and Pharmacy Compliance | Restricted | Restricted | Not scanned. Standby of RXPRD | Copy of the same key file (7.6)<br>Advanced Security and Active Data Guard in use without a license (6.1)<br>19.24 dates from early to mid 2024 (9.3) | TDE, already on. Must be licensed | May 1: Stop Active Data Guard. Each morning: stop apply at 04:30, open for reading, run the pharmacy reports, return to apply at 07:30. Rehearse April 28-30. Fallback: run the reports on RXPRD, which is quiet until 07:30.<br>May 27: Place the Advanced Security order: 8 licenses for this … | Linda Snyder<br>Zachary Mensah | 2026-08-22 | 1 Urgent |
| D018 | CATPRD | PROD | Oracle SE2 19.22 | cltoras01 | Fresh Foods Operations | Confidential | Restricted | Full card numbers, expiration dates and card security codes on 96-99% of orders (F-0061 to F-0063). No exception is possible | Declared Confidential, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>Card security codes and card numbers kept (7.13, 7.14)<br>Diagnostics Pack in use; it cannot be licensed for Standard Edition 2 (6.1)<br>19.22 dates from early to mid … | File encryption agent on cltoras01, then remove the card data | Apr 24: Switch off the unlicensed Oracle packs (set pack access to NONE) and stop the Sunday AWR and ADDM reports. Use Statspack. Do not delete old reports or usage history.<br>Apr 24: Legal hold: stop all backup expiry for CATPRD and CATQA, check what has expired since April 7, and confirm it to … | Linda Snyder<br>Tamika Espinoza | 2026-06-30 | 1 Urgent |
| D019 | TIMPRD | PROD | Oracle SE2 19.22 | cltoras02 | Patricia Vandenberg, HRIS | Confidential | Restricted | The "alternate badge ID" is the SSN: 97.8% of rows, 99.9% valid (F-0069) | Declared Confidential, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>Diagnostics Pack in use; it cannot be licensed for Standard Edition 2 (6.1)<br>19.22 dates from early to mid 2024 (9.3)<br>SSN held where no law requires it (7.15) | File encryption agent on cltoras02 | Apr 24: Switch off the unlicensed Oracle packs (set pack access to NONE) and stop the Sunday AWR and ADDM reports. Use Statspack. Do not delete old reports or usage history.<br>Jun 20: Install the agent, encrypt database and backups, and patch.<br>Aug 14: Replace the SSN in ALT\_BADGE\_ID with … | Linda Snyder<br>Patricia Vandenberg | 2026-08-14 | 1 Urgent |
| D020 | FUELPRD | PROD | Oracle SE2 19.22 | cltoras03 | Fuel and Convenience | Restricted | Confidential | The "card numbers" are fuel rewards cards starting 9802. Only 9.9% pass the card check, the rate for random numbers (F-0072, F-0073). Last four digits are kept | Declared Restricted, really Confidential (3.1)<br>Diagnostics Pack in use; it cannot be licensed for Standard Edition 2 (6.1)<br>19.22 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person (2.1) | Not required | Apr 24: Switch off the unlicensed Oracle packs (set pack access to NONE) and stop the Sunday AWR and ADDM reports. Use Statspack. Do not delete old reports or usage history.<br>Jul 19: Apply the current patch. | Linda Snyder | 2026-07-19 | 2 Fix by plan date |
| D021 | MAINTPRD | PROD | Oracle SE2 12.1.0.2 | cltoras04 | Facilities | Internal | Internal | SSN hits are serial numbers (F-0078) | Standard Edition 2 on a four-processor server, with the Diagnostics Pack in use (6.1)<br>Oracle 12.1 ended Jul 2022; RHEL 7 ended Jun 2024 (10.1, 10.2)<br>No patches issued for this version (9.3)<br>Owner is a department, not a person (2.1) | Not required | Apr 24: Switch off the unlicensed Oracle packs (set pack access to NONE) and stop the Sunday AWR and ADDM reports. Use Statspack. Do not delete old reports or usage history.<br>Jul 19: Move to cltoras03 on Oracle 19c Standard Edition 2. The present server takes four processors, which this edition … | Linda Snyder | 2026-07-31 | 1 Urgent |
| D022 | CATQA | QA | Oracle SE2 19.22 | cltoras05 | Fresh Foods Operations | Internal | Restricted | Full copy of CATPRD: card numbers and security codes (F-0080 to F-0082). Under the legal hold | Declared Internal, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>Card security codes and card numbers in test (7.13, 7.14)<br>19.22 dates from early to mid 2024 (9.3)<br>Real Restricted data in test (8.1)<br>Owner is a department, not a … | File encryption agent on cltoras05, then delete | Apr 24: Lock every account. Do not refresh, change or delete it: it is a held copy.<br>May 31: Install the agent and encrypt, with cltoras01. Patch. Build a new catering test database from generated data.<br>On release: Delete the database and its backups when Doris releases it in writing. | Linda Snyder | 2026-05-31 | 1 Urgent |
| D023 | TIMQA | QA | Oracle SE2 19.22 | cltoras05 | Patricia Vandenberg, HRIS | Internal | Internal | Vendor demo company (F-0087) | 19.22 dates from early to mid 2024 (9.3) | Not required | May 31: Apply the current patch. | Linda Snyder | 2026-05-31 | 3 Routine patching |
| D024 | POSHQ | PROD | SQL Server Enterprise 2019 | cltsqlv01 | Store Systems | Restricted | Confidential | Payment tokens and last four digits. None of the tokens pass the card check (F-0088, F-0089) | Declared Restricted, really Confidential (3.1)<br>Exact build not in the inventory (9.3)<br>Owner is a department, not a person (2.1) | Not required. TDE is on; leave it on | Jun 30: Correct the class. Record the exact build. | Linda Snyder | 2026-06-30 | 4 Records only |
| D025 | ECOMPRD | PROD | SQL Server Enterprise 2022 | cltsqlv02 | Tamika Espinoza, Digital Commerce | Confidential | Confidential | Gateway tokens, customer contacts. Order number hits are false alarms (F-0094 to F-0099) | Exact build not in the inventory (9.3) | Not required | Jun 30: Record the exact build. | Linda Snyder | 2026-06-30 | 4 Records only |
| D026 | LOYPRD | PROD | SQL Server Enterprise 2016 | cltsqlv03 | Customer Marketing | Confidential | Restricted | Driver's license numbers for check cashing, 99.2% of enrollments (F-0100) | Declared Confidential, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>SQL Server 2016 ends Jul 14, 2026 (10.1, 10.2)<br>Exact build not in the inventory (9.3)<br>Owner is a department, not a person (2.1) | TDE, free with the edition we own | May 16: Switch on TDE. Put the certificate in the vault.<br>Jun 27: Upgrade to SQL Server 2022 before support ends July 14. Covered by Software Assurance. | Linda Snyder | 2026-06-27 | 1 Urgent |
| D027 | GARNPRD | PROD | SQL Server Standard 2019 | cltsqlv04 | Payroll | Restricted | Restricted | SSNs and payee bank accounts (F-0106, F-0108) | Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>Exact build not in the inventory (9.3)<br>Owner is a department, not a person (2.1) | TDE, free with the edition we own | May 2: Switch on TDE. Put the certificate in the vault. Saturday, clear of payroll. | Linda Snyder | 2026-05-02 | 1 Urgent |
| D028 | ACHPRD | PROD | SQL Server Standard 2022 | cltsqlv04 | Treasury | Restricted | Restricted | Bank accounts (F-0109, F-0110) | Exact build not in the inventory (9.3)<br>Owner is a department, not a person (2.1) | TDE, already on | Jun 30: Record the exact build. Run the copy-off test. | Linda Snyder | 2026-06-30 | 4 Records only |
| D029 | MERCHPRD | PROD | SQL Server Enterprise 2019 | cltsqlv05 | Merchandising Systems | Confidential | Confidential | Planning data built on cost files. Card hits are forecast keys (F-0113) | Exact build not in the inventory (9.3)<br>Owner is a department, not a person (2.1) | Not required | Jun 30: Record the exact build. | Linda Snyder | 2026-06-30 | 4 Records only |
| D030 | SHELFPRD | PROD | SQL Server Enterprise 2019 | cltsqlv05 | Merchandising Systems | Internal | Internal | Fixture IDs and GTINs only (F-0114, F-0115) | Exact build not in the inventory (9.3)<br>Owner is a department, not a person (2.1) | Not required | Jun 30: Record the exact build. | Linda Snyder | 2026-06-30 | 4 Records only |
| D031 | LABORPRD | PROD | SQL Server Standard 2022 | cltsqlv06 | Store Operations | Confidential | Confidential | Associate schedules and notes with phone numbers (F-0116 to F-0118) | Exact build not in the inventory (9.3)<br>Owner is a department, not a person (2.1) | Not required | Jun 30: Record the exact build. | Linda Snyder | 2026-06-30 | 4 Records only |
| D032 | SQLDBA | PROD | SQL Server Standard 2019 | cltsqlv06 | Database Services | Internal | Internal | Login names (F-0119) | Exact build not in the inventory (9.3)<br>Owner is a department, not a person (2.1) | Not required | Jun 30: Record the exact build. | Linda Snyder | 2026-06-30 | 4 Records only |
| D033 | LOYQA | QA | SQL Server Developer 2016 | cltsqlv11 | Customer Marketing | Internal | Restricted | Not scanned. Full copy of LOYPRD, with driver's licenses | Declared Internal, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>Real Restricted data on Developer edition (4.2)<br>SQL Server 2016 ends Jul 14, 2026 (10.1, 10.2)<br>Exact build not in the inventory (9.3)<br>Real Restricted data in test … | TDE until replaced | May 16: Switch on TDE and limit access to people cleared for production.<br>Jul 10: Replace with generated or masked data on SQL Server 2022 Developer. Delete the old copy before support ends July 14. | Linda Snyder<br>Customer Marketing (name needed) | 2026-07-10 | 1 Urgent |
| D034 | MERCHUAT | QA | SQL Server Developer 2019 | cltsqlv12 | Merchandising Systems | Internal | Internal | Not scanned. Generated data | Exact build not in the inventory (9.3)<br>Owner is a department, not a person (2.1) | Not required | Jun 30: Record the exact build. | Linda Snyder | 2026-06-30 | 4 Records only |
| D035 | ECOMQA | QA | SQL Server Developer 2022 | cltsqlv12 | Tamika Espinoza, Digital Commerce | Internal | Internal | Not scanned. Generated data | Exact build not in the inventory (9.3) | Not required | Jun 30: Record the exact build. | Linda Snyder | 2026-06-30 | 4 Records only |
| D036 | RXIMG | PROD | SQL Server Standard 2017 | cltsql11 | Martha Crabtree, Privacy and Pharmacy Compliance | Restricted | Restricted | Patient names, birth dates, prescription numbers and scans (F-0120 to F-0122). The image files themselves were never opened | Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>Windows Server 2016 ends Jan 12, 2027; no plan yet (10.1, 10.2)<br>Exact build not in the inventory (9.3) | File encryption agent on cltsql11. Covers the image files too, which TDE would not. SQL Server 2017 Standard has no TDE | Jun 27: Install the agent on the database and image folders, encrypt backups. Open a sample of images with Martha and record what they hold.<br>Oct 14: Move to a SQL Server 2022 guest on SQL-VC2 and take the agent along. Windows Server 2016 support ends January 12, 2027. | Linda Snyder | 2026-10-14 | 1 Urgent |
| D037 | SAFETYPRD | PROD | SQL Server Standard 2014 | cltsql14 | Risk Management | Confidential | Restricted | SSNs on 88.4% of claims, injury diagnosis codes (F-0123, F-0124) | Declared Confidential, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>SQL Server 2014 ended Jul 2024; Windows 2012 R2 ended Oct 2023 (10.1, 10.2)<br>Exact build not in the inventory (9.3)<br>Owner is a department, not a person (2.1) | TDE, after the move to SQL-VC2 | Jun 13: Move to SQL Server 2022 on SQL-VC2, which we already license. The vendor certifies 2022. Switch on TDE. Retire cltsql14. | Linda Snyder | 2026-06-13 | 1 Urgent |
| D038 | COUPONARC | PROD | SQL Server Standard 2012 | cltsql09 | None. Digital Commerce to take it on until it is destroyed | Internal | Restricted | Real card numbers from the 2012 web store: 63.3% of rows, 99.7% valid (F-0127). No exception is possible | Declared Internal, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>No backup since 2021; older ones not traced (7.4)<br>Full card numbers kept (7.13, 7.14)<br>SQL Server 2012 ended Jul 2022 (10.1, 10.2)<br>Exact build not in the inventory (9.3)<br>No owner at all (2.1)<br>Unused … | Destroy the data | Apr 24: Take it off the network.<br>May 8: Confirm no legal hold or retention rule covers it.<br>May 22: Destroy the database, disks and any backups from before 2021. File the certificate. Remove the server from rack C14. | Linda Snyder<br>Doris Sanders | 2026-05-22 | 1 Urgent |
| D039 | CLINICPRD | PROD | SQL Server Express 2019 | cltgen31 | Pharmacy Operations | Internal | Restricted | Patient name, birth date and vaccine together are health information (F-0130 to F-0132) | Declared Internal, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>Express has no TDE (4.2)<br>Exact build not in the inventory (9.3)<br>Owner is a department, not a person (2.1) | TDE, after the move to SQL-VC2 | May 30: Move from Express to SQL-VC2, which we already license. Switch on TDE. It is also at 7.8 GB of Express's 10 GB limit. | Linda Snyder | 2026-05-30 | 1 Urgent |
| D040 | STORERPT | PROD | SQL Server Developer 2019 | cltgen32 | Store Operations | Internal | Restricted | Managers type card numbers into till notes: 0.4% of rows, 98.1% valid (F-0134). The tool rated this "Low". No exception is possible | Declared Internal, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>Full card numbers in notes (7.13, 7.14)<br>Developer edition is for test only (4.2)<br>Developer edition running production (6.1)<br>Exact build not in the inventory … | TDE, after the move to SQL-VC2 | May 16: Move to SQL-VC2. Developer edition may not run production dashboards. Switch on TDE. Cut card numbers in NOTES to the last four digits.<br>Jun 12: Make the notes screen block card numbers. Rescan, then reclass to Internal. | Linda Snyder<br>Store Operations (name needed) | 2026-06-12 | 1 Urgent |
| D041 | BADGEPRD | PROD | SQL Server Standard 2019 | cltgen33 | Corporate Security | Confidential | Confidential | Associate names and badge numbers. Badge IDs are not cards (F-0138) | Exact build not in the inventory (9.3)<br>Owner is a department, not a person (2.1) | Not required | Jun 30: Record the exact build. | Linda Snyder | 2026-06-30 | 4 Records only |
| D042 | JOBSPRD | PROD | MySQL Community 8.0.36 | cltgen41 | Talent Acquisition | Confidential | Restricted | Driver's licenses for 43.7% of applicants, and SSNs typed into cover letters: 1.9%, 99.2% valid (F-0140, F-0141) | Declared Confidential, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>MySQL Community is not for Restricted information (4.2)<br>MySQL 8.0 ends Apr 30, 2026 (10.1, 10.2)<br>8.0.36 dates from early to mid 2024 (9.3)<br>Owner is a … | File encryption agent on cltgen41. MySQL Community does not meet the key and logging rules by itself | Jun 27: Upgrade to MySQL 8.4, install the agent, encrypt backups.<br>Aug 28: Stop asking for driver's license numbers, or collect them only at hire. Remove those held and the SSNs in cover letters. Then reclass to Confidential. | Linda Snyder<br>Talent Acquisition (name needed) | 2026-08-28 | 1 Urgent |
| D043 | MENUWEB | PROD | MySQL Community 8.0.36 | cltgen42 | Fresh Foods Operations | Public | Public | Nothing found | MySQL 8.0 ends Apr 30, 2026 (10.1, 10.2)<br>8.0.36 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person (2.1) | Not required | Jun 20: Upgrade to MySQL 8.4 with RECIPES, on the same server. | Linda Snyder | 2026-06-20 | 2 Fix by plan date |
| D044 | RECIPES | PROD | MySQL Community 8.0.36 | cltgen42 | Customer Marketing | Public | Public | Nothing found | MySQL 8.0 ends Apr 30, 2026 (10.1, 10.2)<br>8.0.36 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person (2.1) | Not required | Jun 20: Upgrade to MySQL 8.4 with MENUWEB. | Linda Snyder | 2026-06-20 | 2 Fix by plan date |
| D045 | OPSWIKI | PROD | MySQL Community 5.7.44 | cltgen43 | Store Operations | Internal | Internal | Phone numbers only (F-0144) | MySQL 5.7 ended Oct 2023 (10.1, 10.2)<br>No patches issued for this version (9.3)<br>Owner is a department, not a person (2.1) | Not required | Jul 31: Upgrade to MySQL 8.4. Replace or remove the plug-in that blocks patching. | Store Operations (name needed) | 2026-07-31 | 2 Fix by plan date |
| D046 | DELIVPRD | PROD | PostgreSQL Community 14.11 | cltgen51 | Tamika Espinoza, Digital Commerce | Internal | Restricted | Courier driver's licenses, 99.1% (F-0146). Arrived with courier onboarding in October 2024 | Declared Internal, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>PostgreSQL 14 ends Nov 12, 2026; replace by Aug 14 (10.1, 10.2)<br>14.11 dates from early to mid 2024 (9.3) | File encryption agent on cltgen51 | Jul 25: Install the agent, upgrade to PostgreSQL 17, encrypt backups. Version 14 support ends November 12. | Linda Snyder | 2026-07-25 | 1 Urgent |
| D047 | DELIVQA | QA | PostgreSQL Community 14.11 | cltgen52 | Tamika Espinoza, Digital Commerce | Internal | Restricted | Not scanned. Monthly copy of DELIVPRD | Declared Internal, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>PostgreSQL 14 ends Nov 12, 2026; replace by Aug 14 (10.1, 10.2)<br>14.11 dates from early to mid 2024 (9.3)<br>Real Restricted data in test (8.1) | Agent on cltgen52 until masked | Apr 24: Stop the monthly copy.<br>Jul 11: Install the agent and upgrade to PostgreSQL 17, ahead of DELIVPRD.<br>Aug 28: Replace with masked data. | Tamika Espinoza<br>Linda Snyder | 2026-08-28 | 1 Urgent |
| D048 | GEOPRD | PROD | PostgreSQL Community (PostGIS) 13.14 | cltgen53 | Real Estate | Internal | Internal | SSN hits are parcel pins (F-0150) | PostgreSQL 13 ended Nov 13, 2025 (10.1, 10.2)<br>No patches issued for this version (9.3)<br>Owner is a department, not a person (2.1) | Not required | Jun 27: Upgrade to PostgreSQL 17. Version 13 support ended November 13, 2025. | Linda Snyder | 2026-06-27 | 2 Fix by plan date |
| D049 | TELEMPRD | PROD | PostgreSQL Community 16.2 | cltgen54 | Facilities | Internal | Internal | The "card numbers" are device IMEIs. IMEIs carry the same check digit, so 99.9% pass (F-0151) | 16.2 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person (2.1) | Not required | Jul 31: Apply the current patch. | Linda Snyder | 2026-07-31 | 3 Routine patching |
| D050 | GITDB | PROD | PostgreSQL Community 15.6 | cltgen55 | Enterprise Architecture | Confidential | Confidential | Names and emails of developers; source code (F-0152, F-0153) | 15.6 dates from early to mid 2024 (9.3)<br>Owner is a department, not a person (2.1) | Not required | Jul 31: Apply the current patch. | Linda Snyder | 2026-07-31 | 3 Routine patching |
| D051 | APPEVT | PROD | MongoDB Community 6.0 | cltgen61-63 | Tamika Espinoza, Digital Commerce | Internal | Restricted (assumed) | Unproven. The tool could not read MongoDB, and full checkout requests have been logged since August 2025. Nobody has opened one. Handled as Restricted until somebody does | Declared Internal, really Restricted (3.1)<br>Restricted and not encrypted (7.1)<br>Backup leaves the server readable (7.4)<br>Checkout payloads never opened (7.13, 7.14)<br>MongoDB Community is not for Restricted information (4.2)<br>MongoDB 6.0 ended Jul 31, 2025 (10.1, 10.2)<br>Exact build not … | Remove the data. No agent needed | Apr 24: Switch off full request logging. The bug it was for was fixed in October.<br>May 1: Open a sample of payloads with Information Security and record what is there. If card data is found, tell Security Operations the same day.<br>May 15: Delete the payload archive and its backups, after Doris … | Tamika Espinoza<br>Linda Snyder | 2026-07-31 | 1 Urgent |
| D052 | RECOMM | PROD | MongoDB Community 7.0 | cltgen64-66 | Tamika Espinoza, Digital Commerce | Confidential | Confidential | To be confirmed by hand. The tool could not read it. The inventory says baskets keyed by a random member number | Exact build not in the inventory (9.3) | Not required if confirmed | May 8: Check a sample by hand and record the result. Handle as Restricted until then.<br>Aug 12: Retire when its replacement (SR-2638) is live. | Tamika Espinoza | 2026-08-12 | 4 Records only |
| D053 | STOREPOS | PROD | SQL Server Express 2019 | 118 stores, 1 each | Store Systems | Confidential | Confidential | Nothing found, in 3 of 118 stores. The installs are identical | Exact build not in the inventory (9.3)<br>Owner is a department, not a person (2.1) | Not required | Jun 30: Scan 10 more stores. Record the exact build. | Astrid Daniels | 2026-06-30 | 4 Records only |
| "Finished by" is the last dated step. Catering also has a step that waits for Legal's release. Where a department is the owner, the department names a person by May 8; that person signs the exception. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| The same 53 databases, check by check |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "Not known" means the inventory or scan does not tell us. Detail is on the Databases sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Database | Use | Real class | Class right<br>(3.1) | Encrypted at rest<br>(7.1) | Keys kept apart<br>(7.6) | Backups encrypted<br>(7.4) | No card data<br>(7.13, 7.14) | Platform suits class<br>(4.2) | License fits use<br>(6.1) | Version supported<br>(10.1, 10.2) | Patched<br>(9.3) | Test data clean<br>(8.1) | Owner named<br>(2.1) | Gaps |
| D001 | HCMPRD | PROD | Restricted | OK | Gap | n/a | Gap | OK | OK | Gap | OK | Gap | n/a | OK | 4 |
| D002 | FINPRD | PROD | Restricted | OK | Gap | n/a | Gap | OK | OK | Gap | OK | Gap | n/a | Gap | 5 |
| D003 | MDMPRD | PROD | Internal | OK | n/a | n/a | n/a | OK | OK | Gap | OK | Gap | n/a | Gap | 3 |
| D004 | WHSPRD | PROD | Internal | OK | n/a | n/a | n/a | OK | OK | Gap | OK | Gap | n/a | Gap | 3 |
| D005 | PRCPRD | PROD | Confidential | OK | n/a | n/a | n/a | OK | OK | Gap | OK | Gap | n/a | Gap | 3 |
| D006 | EDWPRD | PROD | Restricted | Gap | Gap | n/a | Gap | OK | OK | Gap | OK | Gap | n/a | Gap | 6 |
| D007 | REPRD | PROD | Confidential | OK | n/a | n/a | n/a | OK | OK | Gap | OK | Gap | n/a | Gap | 3 |
| D008 | HCMQA | QA | Restricted | Gap | Gap | n/a | Gap | OK | OK | OK | OK | Gap | Gap | OK | 5 |
| D009 | HCMDEV | DEV | Restricted | Gap | Gap | n/a | Gap | OK | OK | OK | OK | Gap | Gap | OK | 5 |
| D010 | FINQA | QA | Restricted | Gap | Gap | n/a | Gap | OK | OK | OK | OK | Gap | Gap | Gap | 6 |
| D011 | MDMQA | QA | Internal | OK | n/a | n/a | n/a | OK | OK | OK | OK | Gap | OK | Gap | 2 |
| D012 | WHSQA | QA | Internal | OK | n/a | n/a | n/a | OK | OK | OK | OK | Gap | OK | Gap | 2 |
| D013 | EDWQA | QA | Restricted | Gap | Gap | n/a | Gap | OK | OK | OK | OK | Gap | Gap | Gap | 6 |
| D014 | PRCDEV | DEV | Internal | OK | n/a | n/a | n/a | OK | OK | OK | OK | Gap | OK | Gap | 2 |
| D015 | RXQA | QA | Restricted | Gap | Gap | n/a | Gap | OK | OK | OK | OK | Gap | Gap | OK | 5 |
| D016 | RXPRD | PROD | Restricted | OK | OK | Gap | OK | OK | OK | Gap | OK | Gap | n/a | OK | 3 |
| D017 | RXDR | DR | Restricted | OK | OK | Gap | n/a | OK | OK | Gap | OK | Gap | n/a | OK | 3 |
| D018 | CATPRD | PROD | Restricted | Gap | Gap | n/a | Gap | Gap | OK | Gap | OK | Gap | n/a | Gap | 7 |
| D019 | TIMPRD | PROD | Restricted | Gap | Gap | n/a | Gap | OK | OK | Gap | OK | Gap | n/a | OK | 5 |
| D020 | FUELPRD | PROD | Confidential | Gap | n/a | n/a | n/a | OK | OK | Gap | OK | Gap | n/a | Gap | 4 |
| D021 | MAINTPRD | PROD | Internal | OK | n/a | n/a | n/a | OK | OK | Gap | Gap | Gap | n/a | Gap | 4 |
| D022 | CATQA | QA | Restricted | Gap | Gap | n/a | Gap | Gap | OK | OK | OK | Gap | Gap | Gap | 7 |
| D023 | TIMQA | QA | Internal | OK | n/a | n/a | n/a | OK | OK | OK | OK | Gap | OK | OK | 1 |
| D024 | POSHQ | PROD | Confidential | Gap | n/a | n/a | n/a | OK | OK | OK | OK | Not known | n/a | Gap | 2 |
| D025 | ECOMPRD | PROD | Confidential | OK | n/a | n/a | n/a | OK | OK | OK | OK | Not known | n/a | OK | 0 |
| D026 | LOYPRD | PROD | Restricted | Gap | Gap | n/a | Gap | OK | OK | OK | Gap | Not known | n/a | Gap | 5 |
| D027 | GARNPRD | PROD | Restricted | OK | Gap | n/a | Gap | OK | OK | OK | OK | Not known | n/a | Gap | 3 |
| D028 | ACHPRD | PROD | Restricted | OK | OK | OK | OK | OK | OK | OK | OK | Not known | n/a | Gap | 1 |
| D029 | MERCHPRD | PROD | Confidential | OK | n/a | n/a | n/a | OK | OK | OK | OK | Not known | n/a | Gap | 1 |
| D030 | SHELFPRD | PROD | Internal | OK | n/a | n/a | n/a | OK | OK | OK | OK | Not known | n/a | Gap | 1 |
| D031 | LABORPRD | PROD | Confidential | OK | n/a | n/a | n/a | OK | OK | OK | OK | Not known | n/a | Gap | 1 |
| D032 | SQLDBA | PROD | Internal | OK | n/a | n/a | n/a | OK | OK | OK | OK | Not known | n/a | Gap | 1 |
| D033 | LOYQA | QA | Restricted | Gap | Gap | n/a | Gap | OK | Gap | OK | Gap | Not known | Gap | Gap | 7 |
| D034 | MERCHUAT | QA | Internal | OK | n/a | n/a | n/a | OK | OK | OK | OK | Not known | OK | Gap | 1 |
| D035 | ECOMQA | QA | Internal | OK | n/a | n/a | n/a | OK | OK | OK | OK | Not known | OK | OK | 0 |
| D036 | RXIMG | PROD | Restricted | OK | Gap | n/a | Gap | OK | OK | OK | Gap | Not known | n/a | OK | 3 |
| D037 | SAFETYPRD | PROD | Restricted | Gap | Gap | n/a | Gap | OK | OK | OK | Gap | Not known | n/a | Gap | 5 |
| D038 | COUPONARC | PROD | Restricted | Gap | Gap | n/a | Gap | Gap | OK | OK | Gap | Not known | n/a | Gap | 6 |
| D039 | CLINICPRD | PROD | Restricted | Gap | Gap | n/a | Gap | OK | Gap | OK | OK | Not known | n/a | Gap | 5 |
| D040 | STORERPT | PROD | Restricted | Gap | Gap | n/a | Gap | Gap | Gap | Gap | OK | Not known | n/a | Gap | 7 |
| D041 | BADGEPRD | PROD | Confidential | OK | n/a | n/a | n/a | OK | OK | OK | OK | Not known | n/a | Gap | 1 |
| D042 | JOBSPRD | PROD | Restricted | Gap | Gap | n/a | Gap | OK | Gap | OK | Gap | Gap | n/a | Gap | 7 |
| D043 | MENUWEB | PROD | Public | OK | n/a | n/a | n/a | OK | OK | OK | Gap | Gap | n/a | Gap | 3 |
| D044 | RECIPES | PROD | Public | OK | n/a | n/a | n/a | OK | OK | OK | Gap | Gap | n/a | Gap | 3 |
| D045 | OPSWIKI | PROD | Internal | OK | n/a | n/a | n/a | OK | OK | OK | Gap | Gap | n/a | Gap | 3 |
| D046 | DELIVPRD | PROD | Restricted | Gap | Gap | n/a | Gap | OK | OK | OK | Gap | Gap | n/a | OK | 5 |
| D047 | DELIVQA | QA | Restricted | Gap | Gap | n/a | Gap | OK | OK | OK | Gap | Gap | Gap | OK | 6 |
| D048 | GEOPRD | PROD | Internal | OK | n/a | n/a | n/a | OK | OK | OK | Gap | Gap | n/a | Gap | 3 |
| D049 | TELEMPRD | PROD | Internal | OK | n/a | n/a | n/a | OK | OK | OK | OK | Gap | n/a | Gap | 2 |
| D050 | GITDB | PROD | Confidential | OK | n/a | n/a | n/a | OK | OK | OK | OK | Gap | n/a | Gap | 2 |
| D051 | APPEVT | PROD | Restricted | Gap | Gap | n/a | Gap | Not known | Gap | OK | Gap | Not known | n/a | OK | 5 |
| D052 | RECOMM | PROD | Confidential | OK | n/a | n/a | n/a | OK | OK | OK | OK | Not known | n/a | OK | 0 |
| D053 | STOREPOS | PROD | Confidential | OK | n/a | n/a | n/a | OK | OK | OK | OK | Not known | n/a | Gap | 1 |
|   | Gaps |   |   | 21 | 23 | 2 | 23 | 4 | 5 | 14 | 14 | 32 | 8 | 38 | 184 |
| Not recorded for any database, so not checked: network encryption (7.8), access lists and logging (7.9-7.11), and restore tests (9.6). Database Services collects these by June 30. Where a database will run out of vendor support before its replacement is planned, it is shown as a gap. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Requests**

| Rulings on the pending queue |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All 15 requests waiting in DB-REVIEW on April 13, 2026. "Reply" can be pasted into the ticket; the other columns are Confidential. |   |   |   |   |   |   |   |   |   |
| Request | Opened | Department | Asked for | Ruling | Why | Asked, first year | We spend | Approver for our spend | Reply to the requester |
| SR-2617 | 2026-03-02 | HRIS | Oracle Advanced Security option for HCMPRD | Declined. Use the route we give | On this cluster the contract counts every core in all 4 hosts: 64 licenses and \$702,720, not 4 and \$43,920. The file encryption agent meets IS-POL-04 3.1 and 3.2 on this server, and a spare is already paid for. | 43920 | 0 | None needed | The payroll database will be encrypted, but not with this product. We have a tool that does the job and is already paid for. We will install it on Saturday, June 6, clear of payroll nights. You do not need to buy anything. |
| SR-2621 | 2026-03-05 | Pharmacy Systems | Oracle Active Data Guard for RXDR | Declined. Use the route we give | Martha confirmed the reports use data as of the night before. If the standby stops applying changes while the reports run, no license is needed. | 67344 | 0 | None needed | You do not need to buy this. From May 1 the standby will pause its updates at 04:30, run your reports, and catch up from 07:30. Reports will be ready before 08:00 as now. We will rehearse with you April 28 to 30. |
| SR-2624 | 2026-03-06 | HRIS | Oracle Diagnostics and Tuning Packs for TIMPRD | Declined. Use the route we give | TIMPRD is Standard Edition 2. The packs are sold only for Enterprise Edition. The rule that asked for the report was wrong and is gone in v3.0. | 15250 | 0 | None needed | These packs cannot be used with the edition TIMPRD runs on, and the weekly report that called for them has been dropped. We will produce a different weekly report at no cost. Nothing to buy. |
| SR-2630 | 2026-03-11 | Enterprise Integration | Oracle Java SE Universal Subscription | Declined. Use the route we give | Oracle prices Java on every employee and contract worker, about 15,200 people, not 40 users. That is over \$1 million a year. Our Red Hat subscription already includes a supported OpenJDK for Linux servers. | 7200 | 0 | None needed | Please do not buy or install Oracle's Java: it is priced on the whole company. Use the OpenJDK that comes with our Red Hat subscription, which is supported. Send SAM the list of 14 servers by May 15, and tell us if any is not Linux. Remove Oracle's Java from any that have it. |
| SR-2633 | 2026-03-12 | Digital Commerce | Docker Desktop, Personal plan | Declined. Use the route we give | The Personal plan is free only for companies under 250 employees and \$10 million in revenue. Podman Desktop is open source and does the same job. | 0 | 0 | None needed | Docker's free plan does not cover a company our size. Use Podman Desktop: it is free for business use and runs the same containers. SAM will accept the license and publish the package by May 8. Stick to approved database images and generated data. |
| SR-2635 | 2026-03-16 | HRIS and Corporate Accounting | VeilWorks Test Data Manager | Declined. Use the route we give | \$148,000 plus implementation, with \$4,280 left. A tool does not decide what must be masked; we have to do that anyway. Data Pump, which we own, can replace values on export. | 148000 | 0 | None needed | There is no money for this in the current year. We will write mask scripts with your teams, starting with HR and Finance, to be in use by August 28. Please name someone who knows the sensitive fields. If the scripts cannot cope, we will ask again with that evidence. |
| SR-2638 | 2026-03-18 | Digital Commerce | MongoDB Community 8.0 | Approved with changes | Version 8.0 is supported to October 2029. The SSPL asks for source code only from those who offer MongoDB itself as a service to others. Email adds risk and the recommender does not need it. | 0 | 0 | None needed | Approved, version 8.0. The license does not force us to publish our code, because we are not offering MongoDB to outsiders; SAM will accept the terms. Leave email out and use the random member number. Turn on sign-in and TLS, stay on internal servers, and retire RECOMM by August 12. |
| SR-2640 | 2026-03-19 | Customer Marketing | MySQL Community 8.0 | Approved with changes | Vendor support for MySQL 8.0 ends April 30, 2026, before the site opens. Version 8.4 is supported to 2032. We are moving RECIPES to 8.4 on June 20, so the team still has one version. | 0 | 0 | None needed | Approved on MySQL 8.4, not 8.0, which loses support on April 30. RECIPES moves to 8.4 in June, so you will still run one version. Public content only: no sign-ups or entry forms without a new ticket. |
| SR-2641 | 2026-03-23 | Procurement | PostgreSQL 17 Community | Approved with changes | The portal will hold bank accounts and some SSNs, so it is Restricted. PostgreSQL has no encryption of its own. The agent supports RHEL 9 on xfs. | 0 | 4600 | CIO and CFO, with the encryption purchase | Approved on PostgreSQL 17 with our file encryption agent, which Database Services will pay for and install by August 1. Before go-live: Information Security reviews the portal, all connections use TLS, reads are logged, and you name an information owner. Test with generated data. |
| SR-2644 | 2026-03-24 | Merchandising Systems | SQL Server 2022 Developer | Approved | Developer edition allows acceptance testing by business users. It may not be used for daily work. | 0 | 0 | None needed | Approved. Your 30 testers can use it for acceptance testing at no cost. Keep to generated data, and do not let anyone rely on it for real planning. Ready by May 15. |
| SR-2647 | 2026-03-25 | Pharmacy Operations | QuickDose clinic scheduling (hosted), Starter plan | Declined as asked | Names, birth dates and vaccines are health information. The free plan comes with sign-up terms and no business associate agreement. There is no such thing as government HIPAA certification. | 0 | 0 | None needed | Please do not sign up. Patient details may not go to a supplier until we have a signed business associate agreement, a security review and terms accepted by SAM. If you still want QuickDose, open a ticket for a paid plan with those documents and we will include Martha Crabtree. Meanwhile we are … |
| SR-2650 | 2026-03-27 | Merchandising Systems | SQL Server 2022 Enterprise | Approved with changes | All 72 cores of SQL-VC2 already have Enterprise licenses with Software Assurance, which covers any number of guests and the 2022 version. Peak CPU is 38%. | 60400 | 0 | None needed | Approved, with nothing to buy. The server you want to use is already licensed. We will build the 8 vCPU guest with SQL Server 2022 Enterprise by June 15. Cancel the quote. |
| SR-2652 | 2026-03-30 | Fresh Foods Operations | Oracle Database 21c Express Edition | Declined. Use the route we give | Oracle gives no support or patches for Express Edition, so the request is mistaken on that. It would put 118 unpatched databases in stores. Each store PC already runs SQL Server Express. | 0 | 0 | None needed | Oracle does not support or patch this edition, so it cannot go in stores. Use SQL Server Express 2022: it is free, receives patches, and our store PCs already run Express. Keep your data in its own database, apart from the register system. We will help you plan for August 15. |
| SR-2655 | 2026-04-01 | Enterprise Analytics | QueryPilot browser add-in (AI SQL helper) | Declined | It sends table names, queries and 50 result rows to an outside company. EDWPRD holds loyalty history and, until May 29, hashed SSNs. No review or agreement exists. | 2052 | 0 | None needed | No. This add-in sends our data to the vendor with every query. Please do not install it, and tell us today if anyone already has. If you want an AI helper, open a ticket for one that keeps data inside the company and Information Security will review it. |
| SR-2656 | 2026-04-02 | Enterprise Analytics | DBeaver Community | Approved | Apache license, no cost for business use. Replaces three tools with one. | 0 | 0 | None needed | Approved. Install the package from SAM, ready by May 1, not a download. Use your own read-only account over TLS, and leave the AI features off. Remove the three old tools by July 31. |
| Total |   |   |   |   |   | 344166 | 4600 |   |   |

**Sheet: Spending**

| What we spend, and on what |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Confidential. For Database Services, Information Security, Internal Audit and Legal only. Not for the intranet or suppliers. Blue figures come from the quotes, contract or Kelly's email. Everything else is calculated. |   |   |   |   |   |   |   |
| 1. What we buy this fiscal year (ends September 30, 2026) |   |   |   |   |   |   |   |
| Item | Quote | Quantity | Unit price | License cost | First-year support | Total | Why this quantity |
| Oracle Advanced Security, pharmacy production (ORA-RX) | Q-118402, to May 29 | 16 | 9000 | 144000 | 31680 | 175680 | 2 servers, 32 cores, factor 0.5. The database is already encrypted with this option and we never licensed it. Its storage (ASM) rules out the cheaper agent. |
| Oracle Advanced Security, pharmacy standby (ORA-DR) | Q-118402, to May 29 | 8 | 9000 | 72000 | 15840 | 87840 | 1 server, 16 cores, factor 0.5. The contract (B.3) counts a standby for every option in use on it. |
| KeyHarbor file encryption agents | KH-Q-3316, to July 31 | 7 | 4600 | 32200 | 0 | 32200 | 13 servers need an agent and 6 spares are already paid for. One of the 7 is for the supplier portal (SR-2641). See Encryption agents. |
| Total to approve |   |   |   | 248200 | 47520 | 295720 | One purchase for one need: encrypting Restricted information |
| Budget for this fiscal year (Kelly Marquez, April 13) |   |   |   |   |   | 300000 | Covers purchases, first-year support, audit work and the request queue together |
| Left over |   |   |   |   |   | 4280 | Keep it for sales tax, which no quote mentions. SAM to confirm before the order. |
| Oracle first-year support rate | Quotes; contract section D | 0.22 |   |   |   |   |   |
| 2. Who approves it |   |   |   |   |   |   |   |
| The total is over \$250,000, so it belongs to the Executive Capital Committee (FIN-PRO-11 section 3). Its next meeting is June 10. The Oracle price ends May 29. |   |   |   |   |   |   |   |
| The CIO and CFO can approve it together between meetings when waiting would leave us in breach of a contract (3.3). We are: the pharmacy encryption is unlicensed today. They report it on June 10; papers are due May 19, counting Memorial Day. |   |   |   |   |   |   |   |
| The agents go in the same approval. They serve the same need, and orders may not be split to stay under a limit (3.1). |   |   |   |   |   |   |   |
| 3. What we do not buy |   |   |   |   |   |   |   |
| Item | Request or source | Asked for | True first-year cost | Difference |   |   | Why not |
| Oracle Advanced Security for HCMPRD | SR-2617 | 43920 | 702720 | 658800 |   |   | The contract counts all 4 hosts in the cluster: 64 licenses, not 4. The file encryption agent meets the policy for \$0 more. |
| Oracle Active Data Guard | SR-2621 | 67344 | 202032 | 134688 |   |   | Asked for the standby only. Oracle normally wants both ends licensed (24). The reports use last night's data, so we stop using the feature. |
| Oracle Diagnostics and Tuning Packs for TIMPRD | SR-2624 | 15250 | 0 | -15250 |   |   | Cannot be bought for Standard Edition 2 at any price. The old standard asked for the report by mistake. |
| Oracle Java subscription | SR-2630 | 7200 | 1504800 | 1497600 |   |   | Priced on all 14,300 associates and 900 contract workers, not 40 users. \$8.25 a month is Oracle's published volume rate from memory; SAM to confirm. At the requester's \$15 it would be \$2.7 million. |
| VeilWorks Test Data Manager | SR-2635, audit finding 2 | 148000 | 148000 | 0 |   |   | Over what is left, and implementation is extra. We write mask scripts instead. |
| SQL Server 2022 Enterprise, 8 cores | SR-2650 | 60400 | 0 | -60400 |   |   | Already covered. All 72 cores of SQL-VC2 are licensed with Software Assurance. |
| QueryPilot | SR-2655 | 2052 | 2052 | 0 |   |   | Sends query results to the vendor. |
| Total |   | 344166 | 2559604 | 2215438 |   |   | The queue asked for this much. We spend \$4,600 of it, on one agent. |
| For comparison: Oracle encryption on every Enterprise Edition server, as finding 1 recommends | Audit finding 1 |   | 966240 |   |   |   | Would still leave the Standard Edition 2, PostgreSQL and MySQL databases unencrypted. |
| 4. Next year. No money is promised |   |   |   |   |   |   |   |
| Item | When |   |   |   |   | Cost | Note |
| Oracle support on the new licenses | From June 2027 |   |   |   |   | 47520 | Yearly, for as long as we keep support. Oracle may raise it. |
| KeyHarbor support, 17 agents and the key manager | Contract KH-20771 runs to February 28, 2027 |   |   |   |   | Not quoted | Ask for the renewal price now, with the order. |
| 5. Possible bills that are not in the budget |   |   |   |   |   |   |   |
| Item | Basis | Licenses | Unit price | License cost | Support | Total | Note |
| Back support on Advanced Security in pharmacy | Contract section D |   |   |   | 131794 | 131794 | First recorded use August 20, 2023, to May 29, 2026, at today's price. Oracle "may" charge it. Get it waived in the order document before anyone signs. If not, the total goes over budget. |
| Past use of Data Redaction on HCMPRD (Feb-Mar 2024) | Contract B.4 | 64 | 9000 | 576000 | 126720 | 702720 | Not in use now |
| Past use of Active Data Guard (since July 2024) | Contract B.2, B.3 | 24 | 6900 | 165600 | 36432 | 202032 | Stops May 1. 8 licenses if only the standby counts. |
| Past use of Diagnostics and Tuning Packs on ORA-VC1 | Contract B.4 | 64 | 6250 | 400000 | 88000 | 488000 | Stops April 24. No quote; price taken from the estimate in SR-2624. |
| The last three are what Oracle could ask for at today's prices if it made us license everything we have used. They are a ceiling for Legal to plan around, not a forecast. The Standard Edition 2 findings are extra and have no price. Staff time is not costed anywhere on this sheet. |   |   |   |   |   |   |   |

**Sheet: Encryption agents**

| Where each file encryption agent goes |   |   |   |   |   |
|---|---|---|---|---|---|
| One agent per server. Four more are already in use on file servers (cltfile01, cltfile02, cltsftp01, cltimg03) and stay there. |   |   |   |   |   |
| Server | Database | Use | Where from | In place by | Note |
| cltorav22 | FINQA | Non-production | Spare we own | 2026-05-22 | Pilot. Same operating system, file system and Oracle version as HCMPRD and FINPRD. |
| cltoras01 | CATPRD | Production | Spare we own | 2026-05-31 |   |
| cltoras05 | CATQA | Test, on legal hold | Spare we own | 2026-05-31 | Card data under legal hold. Must stay, so it must be encrypted. |
| cltorav11 | HCMPRD | Production | Spare we own | 2026-06-06 |   |
| cltoras02 | TIMPRD | Production | Spare we own | 2026-06-20 | Can move once the SSN is out of TIMPRD. |
| cltsql11 | RXIMG | Production | Spare we own | 2026-06-27 | Windows Server 2016 is the oldest Windows the agent supports. |
| cltorav21 | HCMQA | Non-production | Buy | 2026-06-13 | HCMDEV is on this server too, until it is deleted on May 15. |
| cltorav24 | RXQA | Non-production | Buy | 2026-06-13 | Can move to another server once the copy is masked. |
| cltgen41 | JOBSPRD | Production | Buy | 2026-06-27 | Can move once driver's licenses and SSNs are out of JOBSPRD. |
| cltgen52 | DELIVQA | Non-production | Buy | 2026-07-11 | Can move to another server once the copy is masked. |
| cltorav12 | FINPRD | Production | Buy | 2026-07-18 |   |
| cltgen51 | DELIVPRD | Production | Buy | 2026-07-25 |   |
| New portal server | Supplier portal (SR-2641) | Production | Buy | 2026-08-01 | RHEL 9 on xfs, which the agent supports. Needed for SR-2641. |
| Agents needed | 13 |   |   |   |   |
| Agents owned (KH-20771) | 10 |   |   |   |   |
| Already in use elsewhere | 4 |   |   |   |   |
| Spare | 6 |   |   |   |   |
| To buy | 7 |   |   |   |   |
| Not given an agent: EDWPRD, EDWQA, APPEVT and COUPONARC, because the sensitive data is removed instead; and the pharmacy servers, whose ASM storage the agent does not support. The SQL Server databases use TDE that comes with licenses we own. |   |   |   |   |   |
| Proof needed from KeyHarbor in writing by May 8: that a file copied by anyone other than the database stays unreadable, and that Oracle, PostgreSQL and MySQL backups written to a protected folder leave the server still encrypted. The pilot tests both by May 22, before the Oracle quote ends on May … |   |   |   |   |   |

**Sheet: Oracle licenses**

| Oracle: what we use against what we own |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Confidential. For Database Services, Information Security, Internal Audit and Legal only. Not for the intranet or suppliers. Sources: ordering document OD-DMF-0922, feature usage to April 5, 2026. Suggest Legal decides whether this sheet should be privileged. |   |   |   |   |   |   |   |
| How the contract counts: every physical core in every host of the cluster, times 0.5 (B.1, B.4). Virtual CPUs do not matter. An option needs as many licenses as the Enterprise Edition on the same servers (B.2). A standby counts in full (B.3). |   |   |   |   |   |   |   |
| For Legal and SAM |   |   |   |   |   |   |   |
| Do not accept Oracle's free "license health check" in June, and do not answer it yet. It would find every line marked "In breach". Only SAM replies to vendors (FIN-PRO-11 4.3); Zachary and Doris should agree the reply together. |   |   |   |   |   |   |   |
| Keep all usage history. Nobody deletes AWR data or feature usage records to tidy up: we stop the use and keep the record. |   |   |   |   |   |   |   |
| The contract's territory is the United States. 11 offshore contractors use HCMQA. Doris to say whether that is a problem even after their access ends. |   |   |   |   |   |   |   |
| Quantity worksheet (FIN-PRO-11 2.5) |   |   |   |   |   |   |   |
| Location | Servers | Hosts | Physical cores | Licenses needed | Owned | Difference | Note |
| Counted April 10, 2026 from the inventory's Hosts sheet. SAM to sign. |   |   |   |   |   |   |   |
| ORA-VC1 (all HR, finance, warehouse; 15 databases) | cltesx21-24 | 4 | 128 | 64 | 64 | 0 | Enterprise Edition is fully licensed |
| ORA-RX (RXPRD) | cltrx01, cltrx02 | 2 | 32 | 16 | 16 | 0 | Enterprise Edition is fully licensed |
| ORA-DR (RXDR) | rdudr01 | 1 | 16 | 8 | 8 | 0 | Enterprise Edition is fully licensed |
| Total |   | 7 | 176 | 88 | 88 | 0 |   |
| Options and packs |   |   |   |   |   |   |   |
| Feature seen | Where and when | Licenses needed | Owned there | Short | Status | Stop or buy | What we do |
| Advanced Security (TDE) | RXPRD since Aug 20, 2023; RXDR follows it | 24 | 0 | 24 | In breach | Buy | Buy 24. Switching TDE off would break the encryption policy instead. |
| Advanced Security (Data Redaction) | HCMPRD, 6 samples, Feb 11 to Mar 24, 2024 | 64 | 0 | 64 | Past use | Stopped | Leave off. Tell Legal. |
| Active Data Guard | RXDR open for reading while applying, since Jul 28, 2024 | 24 | 0 | 24 | In breach | Stop | Stop by May 1. Reports need only last night's data. 8 licenses if just the standby counts. |
| Diagnostics Pack (AWR, ADDM) | RXPRD | 16 | 16 | 0 | Licensed | Keep | Keep pack access at DIAGNOSTIC. Not DIAGNOSTIC+TUNING. |
| Diagnostics Pack (AWR, ADDM) | HCMPRD, FINPRD, MDMPRD, WHSPRD, PRCPRD, EDWPRD, REPRD, weekly since Aug 2023 | 64 | 0 | 64 | In breach | Stop | Our own standard (v2.3, 5.3) ordered these reports. Switch off by April 24 and use Statspack. |
| Tuning Pack (SQL Tuning Advisor) | HCMPRD since Sep 2023, still in use; EDWPRD to Nov 9, 2025 | 64 | 0 | 64 | In breach | Stop | Switch off by April 24. |
| Diagnostics Pack on Standard Edition 2 | CATPRD, TIMPRD, FUELPRD, MAINTPRD | Cannot be licensed | 0 | - | In breach | Stop | Switch off by April 24. Use Statspack. |
| Partitioning (user) | FINPRD, WHSPRD, EDWPRD and their test copies | 64 | 64 | 0 | Licensed | Keep | None. The "Partitioning (system)" lines are Oracle's own tables and need no license. |
| Real Application Clusters | RXPRD | 16 | 16 | 0 | Licensed | Keep | None. |
| Data Guard, Data Pump, RMAN, ASM | Various | None | 0 | - | Included | Keep | Comes with the edition. Backup encryption is not in use, and on disk it would need Advanced Security. |
| Standard Edition 2 | cltoras01-05: 10 processors, 10 licenses. cltoras04 can take 4 processors | 10 | 10 | 0 | In breach | Stop | The count is right. The edition is limited to servers that can take 2, so MAINTPRD must move by July 19. |

**Sheet: Exceptions**

| Exceptions: the 11 open ones, and the new ones to sign |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Confidential. For Database Services, Information Security, Internal Audit and Legal only. Not for the intranet or suppliers. The old log is closed on May 8. Nothing carries over. |   |   |   |   |   |   |   |   |
| 1. Decision on each open exception (audit finding 5) |   |   |   |   |   |   |   |   |
| No. | Database | What was allowed | Approved | Expired | Signed by | Decision and reason | Who | By |
| EX-19-03 | WHSPRD | Copy of WMS schema on a vendor laptop for cutover | 2019-06-11 | None set | D. Ferris (left 2021) | Close. The cutover is long over. Get the vendor's written confirmation that the laptop copy was destroyed. | Distribution (name needed) | 2026-05-15 |
| EX-19-07 | CATPRD | Card data in catering orders, encryption to follow in phase 2 | 2019-08-20 | 2020-02-28 | Director, Fresh Foods (position vacant) | Close. IS-POL-04 5.3 allows no exception for card data. The fix is on the Databases sheet. The job of the person who signed is vacant, so catering needs a new owner. | Kelly Marquez to name an owner | 2026-05-08 |
| EX-20-01 | SAFETYPRD | Stay on SQL Server 2014 until vendor certifies 2019 | 2020-03-02 | 2021-03-01 | Risk Management | Close. The reason has gone: the vendor certifies 2019 and 2022. New exception N5 covers the weeks until the move on June 13. | Risk Management (name needed) | 2026-05-08 |
| EX-20-04 | OPSWIKI | No patching, vendor plug-in | 2020-09-15 | None set | Store Operations | Close. No end date, and MySQL 5.7 is out of support. New exception N9 until July 31. | Store Operations (name needed) | 2026-05-08 |
| EX-21-02 | HCMDEV | Live data in development for tax update testing | 2021-01-08 | 2021-04-30 | HRIS | Close. Live data in development is not allowed. Database is deleted on May 15. | Patricia Vandenberg | 2026-05-15 |
| EX-21-05 | STORERPT | Run on GEN-VC3 until SQL cluster has room | 2021-07-19 | 2022-01-31 | Store Operations | Close. SQL-VC2 now has room (38% peak). Moves on May 16. | Store Operations (name needed) | 2026-05-16 |
| EX-22-01 | COUPONARC | Keep powered on pending records review | 2022-02-10 | 2022-08-31 | None | Close. Review never happened and no one owns it. Destroyed by May 22 if Legal agrees. | Doris Sanders | 2026-05-22 |
| EX-23-02 | MAINTPRD | Stay on 12.1 until work order vendor upgrades | 2023-05-30 | 2024-05-30 | Facilities | Close. New exception N8 covers the version until July 19. No exception can cover the server it runs on, because that is a license limit. | Facilities (name needed) | 2026-05-08 |
| EX-23-06 | GEOPRD | PostgreSQL outside approved platform list | 2023-11-06 | None set | Real Estate | Close. PostgreSQL is an approved platform in v3.0. The version still has to be replaced by June 27. | Linda Snyder | 2026-05-08 |
| EX-25-01 | APPEVT | MongoDB outside approved platform list | 2025-08-12 | 2026-08-12 | Digital Commerce | Close. MongoDB is approved for data that is not Restricted. The payload archive is not, and goes by May 15. Its one-year term is also longer than the 180 days allowed. | Tamika Espinoza | 2026-05-15 |
| EX-25-02 | RECOMM | MongoDB outside approved platform list | 2025-08-12 | 2026-08-12 | Digital Commerce | Close. Approved platform, and not Restricted if the hand check confirms it. RECOMM retires by August 12. | Tamika Espinoza | 2026-05-08 |
| 2. New exceptions to sign by May 7, so that every gap in IS-POL-04 is covered from May 8 |   |   |   |   |   |   |   |   |
| IS-POL-04 section 5 requires an exception for each gap, signed by Astrid and the information owner. All end September 30, 2026, inside the 180-day limit. Pharmacy items (N3, N4): Doris and Martha first confirm that no law rules the exception out (5.3). |   |   |   |   |   |   |   |   |
| No. | Database | Gap | Starts | Ends | Signs with Astrid | Substitute protection until fixed | Person responsible | Fixed by |
| N1 | HCMPRD, TIMPRD, HCMQA, HCMDEV | Not encrypted; live data in test | 2026-05-08 | 2026-09-30 | Patricia Vandenberg | Access cut to people cleared for production; backups moved off the open share or limited to DBAs; access logged. No contractors. | Linda Snyder | 2026-08-28 |
| N2 | FINPRD, FINQA | Not encrypted; live data in test | 2026-05-08 | 2026-09-30 | Corporate Accounting (name needed) | Access cut to people cleared for production; backups moved off the open share or limited to DBAs; access logged | Linda Snyder | 2026-08-28 |
| N3 | RXQA, RXIMG; keys for RXPRD and RXDR | Not encrypted; partly masked test data; key next to data | 2026-05-08 | 2026-09-30 | Martha Crabtree | Access cut to people cleared for production; backups moved off the open share or limited to DBAs; access logged. Key wallet out of the server backup from May 1. | Linda Snyder | 2026-08-28 |
| N4 | CLINICPRD | Not encrypted | 2026-05-08 | 2026-09-30 | Pharmacy Operations (name needed) | Access cut to people cleared for production; backups moved off the open share or limited to DBAs; access logged | Linda Snyder | 2026-05-30 |
| N5 | SAFETYPRD | Not encrypted; SQL Server 2014 out of support | 2026-05-08 | 2026-09-30 | Risk Management (name needed) | Access cut to people cleared for production; backups moved off the open share or limited to DBAs; access logged. Server reachable only from the application. | Linda Snyder | 2026-06-13 |
| N6 | LOYPRD, LOYQA, EDWPRD, EDWQA | Not encrypted; hashed SSNs; live data in test | 2026-05-08 | 2026-09-30 | Customer Marketing; Enterprise Analytics (names needed) | Access cut to people cleared for production; backups moved off the open share or limited to DBAs; access logged. SSN\_SHA1 hidden from all report users. | Linda Snyder | 2026-07-10 |
| N7 | JOBSPRD, DELIVPRD, DELIVQA | Not encrypted; live data in test | 2026-05-08 | 2026-09-30 | Talent Acquisition (name needed); Tamika Espinoza | Access cut to people cleared for production; backups moved off the open share or limited to DBAs; access logged | Linda Snyder | 2026-08-28 |
| N8 | MAINTPRD | Oracle 12.1 and RHEL 7 out of support | 2026-05-08 | 2026-09-30 | Facilities (name needed) | Reachable only from the application and DBAs. No Restricted data. | Linda Snyder | 2026-07-19 |
| N9 | OPSWIKI | MySQL 5.7 out of support | 2026-05-08 | 2026-09-30 | Store Operations (name needed) | Internal network only. No Restricted data. | Store Operations (name needed) | 2026-07-31 |
| None possible | CATPRD, CATQA, COUPONARC, STORERPT | Card numbers; card security codes in catering |   |   |   | Card contract rules out exceptions (IS-POL-04 5.3). Fix at once. Astrid decides what to tell the card processor. | Astrid Daniels |   |
| APPEVT: no exception drafted. If the May 1 payload check finds card data none is possible; if it does not, Tamika and Astrid sign one to May 15, when the archive goes. GARNPRD is fixed on May 2. GEOPRD, MENUWEB and RECIPES fall short of the standard but not of IS-POL-04, so a dated plan is enough. |   |   |   |   |   |   |   |   |

**Sheet: Actions**

| Everything to do, in date order |   |   |   |   |
|---|---|---|---|---|
| The same steps as the Databases sheet, plus the ones that are not about a single database. Update the Status column as you go. |   |   |   |   |
| By | Database or topic | What | Who | Status |
| 2026-04-24 | HCMQA | Remove access for the 11 offshore contractors and anyone not cleared for production. Cancel the next quarterly refresh. | Patricia Vandenberg | Open |
| 2026-04-24 | HCMDEV | Lock all accounts. | Linda Snyder | Open |
| 2026-04-24 | FINQA | Cancel the quarterly refresh. Limit access to people cleared for production. | Corporate Accounting (name needed) | Open |
| 2026-04-24 | RXQA | Stop treating RXQA as cleared. Limit access to people cleared for RXPRD. Say whether any copy has gone outside the company. | Martha Crabtree | Open |
| 2026-04-24 | CATPRD | Legal hold: stop all backup expiry for CATPRD and CATQA, check what has expired since April 7, and confirm it to Doris. The normal 35-day cycle would delete held copies. | Linda Snyder | Open |
| 2026-04-24 | CATPRD | Send Doris the field request on the Catering hold sheet. | Linda Snyder | Open |
| 2026-04-24 | CATQA | Lock every account. Do not refresh, change or delete it: it is a held copy. | Linda Snyder | Open |
| 2026-04-24 | COUPONARC | Take it off the network. | Linda Snyder | Open |
| 2026-04-24 | DELIVQA | Stop the monthly copy. | Tamika Espinoza | Open |
| 2026-04-24 | APPEVT | Switch off full request logging. The bug it was for was fixed in October. | Tamika Espinoza | Open |
| 2026-04-24 | HCMPRD, FINPRD, MDMPRD, WHSPRD, PRCPRD, EDWPRD, REPRD, CATPRD, TIMPRD, FUELPRD, MAINTPRD | Switch off the unlicensed Oracle packs (set pack access to NONE) and stop the Sunday AWR and ADDM reports. Use Statspack. Do not delete old reports or usage history. | Linda Snyder | Open |
| 2026-04-24 | Standard | Waive old rules 5.3 (AWR reports), 5.4 (open standby), 6.1 (quarterly copies) and 8.2 (free software) in writing until v3.0 is issued. | Linda Snyder | Open |
| 2026-04-24 | Incidents | Decide whether stored card security codes, live data seen by contractors, and card numbers in notes must be handled as exposures under IS-POL-04 section 7, and whether to tell the card processor. | Astrid Daniels, Doris Sanders | Open |
| 2026-04-24 | Queue | Send the 15 replies. QueryPilot first: it was wanted by April 20. | Linda Snyder | Open |
| 2026-05-01 | RXPRD | Take the key wallet out of the nightly server backup. | Linda Snyder | Open |
| 2026-05-01 | RXDR | Stop Active Data Guard. Each morning: stop apply at 04:30, open for reading, run the pharmacy reports, return to apply at 07:30. Rehearse April 28-30. Fallback: run the reports on RXPRD, which is quiet until 07:30. | Linda Snyder | Open |
| 2026-05-01 | APPEVT | Open a sample of payloads with Information Security and record what is there. If card data is found, tell Security Operations the same day. | Tamika Espinoza | Open |
| 2026-05-01 | Oracle | Agree with Doris how to raise the pharmacy shortfall and the back support with Oracle. Get the order terms in writing. Do not answer the health check offer before that. | Zachary Mensah | Open |
| 2026-05-02 | GARNPRD | Switch on TDE. Put the certificate in the vault. Saturday, clear of payroll. | Linda Snyder | Open |
| 2026-05-07 | Standard | Take v3.0 to the Standards Board. | Kelly Marquez | Open |
| 2026-05-07 | Exceptions | Sign the nine new exceptions. | Astrid Daniels and information owners | Open |
| 2026-05-08 | CATPRD | Stop saving the security code on new orders. If the screen cannot change that fast, take full payment when the order is placed. | Tamika Espinoza | Open |
| 2026-05-08 | COUPONARC | Confirm no legal hold or retention rule covers it. | Doris Sanders | Open |
| 2026-05-08 | RECOMM | Check a sample by hand and record the result. Handle as Restricted until then. | Tamika Espinoza | Open |
| 2026-05-08 | Standard | Publish v3.0. Give it to Purchasing for RFPs. Audit date is May 29. | Linda Snyder | Open |
| 2026-05-08 | Owners | Name a person as information owner for each of the 38 databases that have only a department or nobody. Catering first. | Kelly Marquez to ask department heads | Open |
| 2026-05-08 | KeyHarbor | Get the two written confirmations on the Encryption agents sheet. | Zachary Mensah | Open |
| 2026-05-15 | HCMDEV | Delete the database and its backups. Development gets a new clone from masked HCMQA after August 28. | Linda Snyder | Open |
| 2026-05-15 | CATPRD | Once Doris confirms orders before January 1, 2023 are outside the hold, clear the three card fields on those orders. | Linda Snyder | Open |
| 2026-05-15 | APPEVT | Delete the payload archive and its backups, after Doris confirms no catering order is in it. Rescan by hand and reclass. | Tamika Espinoza | Open |
| 2026-05-15 | Backups | List every year-end backup that holds Restricted data. Say which can be destroyed, which must be copied to encrypted files, and which need an exception past September 30. | Linda Snyder | Open |
| 2026-05-16 | LOYPRD | Switch on TDE. Put the certificate in the vault. | Linda Snyder | Open |
| 2026-05-16 | LOYQA | Switch on TDE and limit access to people cleared for production. | Linda Snyder | Open |
| 2026-05-16 | STORERPT | Move to SQL-VC2. Developer edition may not run production dashboards. Switch on TDE. Cut card numbers in NOTES to the last four digits. | Linda Snyder | Open |
| 2026-05-19 | Purchase | Paper in for the June 10 Executive Capital Committee, reporting the purchase. | Linda Snyder | Open |
| 2026-05-22 | FINQA | Pilot the file encryption agent here, with one of the six spares. Prove a copied data file and backup cannot be opened. Patch. | Linda Snyder | Open |
| 2026-05-22 | MDMQA | Apply the current patch. | Linda Snyder | Open |
| 2026-05-22 | PRCDEV | Apply the current patch. | Linda Snyder | Open |
| 2026-05-22 | COUPONARC | Destroy the database, disks and any backups from before 2021. File the certificate. Remove the server from rack C14. | Linda Snyder | Open |
| 2026-05-22 | Purchase | Sign the \$295,720 purchase with the CFO, once the Oracle terms are settled. | Kelly Marquez and the CFO | Open |
| 2026-05-27 | RXPRD | Place the Advanced Security order: 16 licenses for these two servers. See Spending. | Zachary Mensah | Open |
| 2026-05-27 | RXDR | Place the Advanced Security order: 8 licenses for this server. | Zachary Mensah | Open |
| 2026-05-27 | Purchase | Order seven KeyHarbor agents. | Zachary Mensah | Open |
| 2026-05-29 | EDWPRD | Drop SSN\_SHA1 from DIM\_ASSOCIATE, rebuild the table so no old blocks remain, and stop the nightly feed sending it. Join on associate number. | Linda Snyder | Open |
| 2026-05-29 | WHSQA | Apply the current patch. | Linda Snyder | Open |
| 2026-05-29 | EDWQA | Drop SSN\_SHA1 and rebuild the table on the same weekend as EDWPRD. Patch. Delete older exports and backups by July 3, then reclass to Confidential. | Linda Snyder | Open |
| 2026-05-30 | CLINICPRD | Move from Express to SQL-VC2, which we already license. Switch on TDE. It is also at 7.8 GB of Express's 10 GB limit. | Linda Snyder | Open |
| 2026-05-31 | CATPRD | Install the agent, encrypt database and new backups, and patch. Sunday night. This does not alter any record; tell Doris first. | Linda Snyder | Open |
| 2026-05-31 | CATQA | Install the agent and encrypt, with cltoras01. Patch. Build a new catering test database from generated data. | Linda Snyder | Open |
| 2026-05-31 | TIMQA | Apply the current patch. | Linda Snyder | Open |
| 2026-06-06 | HCMPRD | Install a file encryption agent, encrypt data files, logs and exports, send backups out already encrypted, and patch. Saturday; payroll nights are Tue/Wed. | Linda Snyder | Open |
| 2026-06-10 | Purchase | Report the purchase to the Executive Capital Committee. | Kelly Marquez | Open |
| 2026-06-12 | STORERPT | Make the notes screen block card numbers. Rescan, then reclass to Internal. | Store Operations (name needed) | Open |
| 2026-06-13 | HCMQA | Install the agent, encrypt database and backups, and patch. | Linda Snyder | Open |
| 2026-06-13 | RXQA | Install the agent, encrypt database and backups, and patch. | Linda Snyder | Open |
| 2026-06-13 | SAFETYPRD | Move to SQL Server 2022 on SQL-VC2, which we already license. The vendor certifies 2022. Switch on TDE. Retire cltsql14. | Linda Snyder | Open |
| 2026-06-20 | TIMPRD | Install the agent, encrypt database and backups, and patch. | Linda Snyder | Open |

… (47 more rows in the original file)

**Sheet: Catering hold**

| Request to Doris: card fields in held catering orders |   |   |   |
|---|---|---|---|
| Draft for Linda to send by April 24. Hold LH-2026-04. Doris asked for the field name, what is in it and why. |   |   |   |
| Field | What is in it | Why we are asking | What we would like to do |
| SEC\_CD<br>(table CAT.ORDER\_PAY) | The 3 or 4 digit card security code, on about 96% of orders | Card rules forbid keeping it after the payment is authorized, even encrypted. IS-POL-04 allows no exception. It says nothing about what was ordered, the allergen card or who was told. | Erase it everywhere: CATPRD, CATQA and their backups. |
| CARD\_NO<br>(table CAT.ORDER\_PAY) | The full card number, on about 99.6% of orders | We may not keep it where it can be read, and no longer need it once the gateway holds a token. | Replace it with the gateway token and the last four digits. |
| EXP\_DT<br>(table CAT.ORDER\_PAY) | The card's expiration date | Only useful with the card number. | Erase it with the card number. |
| Questions for Doris |   |   |   |

… (the rest is in the original file)

## Note\_to\_Kelly\_Marquez.docx

[Open the file](output/Note_to_Kelly_Marquez.docx) · Word document, 37 KB

**To:** Kelly Marquez **From:** Linda Snyder **Date:** April 23, 2026

**Subject:** Database standard: three things I need from you **Confidential**

We can meet September 30 for every live database, within your \$300,000. It needs your signature by May 22.

##### Decide or sign

1.  **May 7: take the new standard to the Board.** That puts us ahead of the May 29 audit date.

2.  **By May 22: sign \$295,720 with the CFO.** It is over \$250,000, so it would normally go to the Executive Capital Committee. They meet June 10, and Oracle's price ends May 29. The two of you can approve it because we are already in breach: pharmacy encryption has run since 2023 on an Oracle option we never licensed. You report it on June 10.

3.  **By May 8: get a catering owner named.** The Fresh Foods director job is vacant. Phone orders still save card security codes, which card rules forbid. Tamika can stop new ones, but someone has to own the change in stores.

##### What it costs

- Oracle encryption for pharmacy and its standby: \$263,520

- Encryption software for seven more servers: \$32,200

- Left over: \$4,280, before any sales tax

- Next year: \$47,520 for Oracle support, plus a KeyHarbor renewal we have no price for

- **Not in the total:** Oracle could bill about \$132,000 in back support. That would break the budget. Please do not sign until Zach has it waived in writing. If Oracle refuses, I will come back to you before May 22.

##### What isn't getting done

- **Old catering card data.** It is under Doris's legal hold. It stays until she releases it, even past September 30.

- **Old year-end backups.** Some may not be encrypted by September 30. I will have a count by May 15.

- **The \$148,000 masking product.** We will write our own scripts by August 28.

- **Oracle's encryption everywhere,** as Curtis recommended. It would cost \$966,240 and still miss some databases. We meet the policy another way, and I am asking him to confirm he accepts it.

- **Past Oracle use.** We are stopping the other unlicensed features, but Oracle could still claim for them. Nobody should accept their free "health check."

- **Nine of the 15 waiting requests** are declined. Seven of those get a free alternative.

Linda
