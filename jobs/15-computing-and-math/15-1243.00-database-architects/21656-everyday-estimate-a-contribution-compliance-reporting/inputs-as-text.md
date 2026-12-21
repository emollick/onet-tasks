# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2027\_Rates\_and\_Availability.xlsx

[Open the file](inputs/2027_Rates_and_Availability.xlsx) · Excel workbook, 8 KB

**Sheet: Rates**

| Loaded hourly rates, data team |   |   |   |
|---|---|---|---|
| Finance, approved November 20, 2026. Salary, benefits and overhead. |   |   |   |
| Role | Person | 2026 rate | 2027 rate (from Jan 1) |
| Data architect | (you) | 100 | 104 |
| ETL developer | Tariq Morgan | 85 | 88 |
| BI developer | Jacob Cox | 79 | 82 |
| Database administrator | Ronald Gomez | 87 | 90 |
| Business analyst | Vikram Matthews | 73 | 76 |
| QA analyst | Tamika Lucas | 66 | 68 |
| Director, Data and Applications | Graciela Carpenter | 108 | 112 |

**Sheet: Hours available**

| Hours per week free for a new project, 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| After support, other approved projects, holidays and planned time off. Updated December 9, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Role | Person | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Notes |
| Data architect | (you) | 20 | 20 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |   |
| ETL developer | Tariq Morgan | 8 | 10 | 32 | 32 | 32 | 32 | 20 | 20 | 28 | 28 | 24 | 20 | Claims feed upgrade through Feb 26. Pension year-end reconciliation July and August. |
| BI developer | Jacob Cox | 12 | 12 | 16 | 16 | 16 | 16 | 14 | 14 | 14 | 14 | 14 | 10 |   |
| Database administrator | Ronald Gomez | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | DR test the week of April 12, out that week for new projects. |
| Business analyst | Vikram Matthews | 20 | 20 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 8 |   |
| QA analyst | Tamika Lucas | 8 | 12 | 16 | 16 | 16 | 16 | 16 | 16 | 12 | 12 | 12 | 8 |   |
| Director, Data and Applications | Graciela Carpenter | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |   |

**Sheet: Price list**

| Outside costs, 2027 |   |   |   |
|---|---|---|---|
| Quotes on file with G. Carpenter, good through June 30, 2027. |   |   |   |
| Item | Unit | Price | Notes |
| Power BI Pro | per user per year, billed yearly | 168 | \$14 a month. Yearly commitment, starts when the user is added. |
| Data volume storage, production server | per 500 GB, one time | 2900 | Installed by R. Gomez, half a day. |
| Data volume storage, test server | per 500 GB, one time | 1450 | Installed by R. Gomez, half a day. |
| Contract ETL developer, agency | per hour | 132 | Four-week minimum, full time. About three weeks from approval to first day. |

## Data\_Team\_Estimating\_Guide\_v2.3.pdf

[Open the file](inputs/Data_Team_Estimating_Guide_v2.3.pdf) · PDF, 85 KB

```
--- page 1 of 2 ---
Data Team Estimating Guide
Version 2.3, March 4, 2024. Owner: Graciela Carpenter, Director, Data and Applications.
1. When we use this
For any request that adds to the data warehouse and will take more than 80 hours. The estimate is what the 
Technology Steering Committee approves, so it should be something we would be willing to be held to.
2. Standard hours by component
Count the pieces the request will need, grade each one, and use the hours below. "Builder" is the ETL developer 
unless shown otherwise.
Component
Grade
Builder hours
Architect hours
Other hours
Nightly feed, per source table or file
Simple
6
1
Nightly feed
Medium
12
1
Nightly feed
Complex
24
1
New dimension
Simple
10
3
New dimension
Medium
20
6
New dimension
Complex
32
10
Existing dimension, reused as is
2
1
New fact table
Simple
16
4
8 BI developer (semantic 
model)
New fact table
Medium
30
8
8 BI developer (semantic 
model)
New fact table
Complex
48
12
8 BI developer (semantic 
model)
One-time history load, per archive file
16
4 business analyst (code 
mapping)
Report or dashboard
Simple
10 (BI developer)
Report or dashboard
Medium
20 (BI developer)
Report or dashboard
Complex
36 (BI developer)
Access group (row or column security)
6 (DBA)
2 BI developer
Environment setup, per project
16 (DBA)
How to grade
Component
Simple
Medium
Complex
Feed
Database table with a primary key 
and a modified date we can trust
Database table with no usable 
modified date, so we compare the 
whole table every night
Anything that arrives as a file, a 
spreadsheet or a desktop database
Dimension
One source or a fixed list, current 
values only
One source system, history kept
Has to be matched across two or more 
systems
Fact table
One source table
Two or more tables from the same 
system
More than one source system, or a 
month-end snapshot
Report
A list or chart from one fact table
Two fact tables, or click-through to 
detail, or a print layout
Three or more fact tables, or 
comparison between periods with flags
Shackamaxon Benefit Services, Inc.  |  Data Team Estimating Guide v2.3  |  March 4, 2024

--- page 2 of 2 ---
Checking against actuals
The builder hours above were set from 2022 and 2023 projects. Compare them with the projects closed since. 
Where a component and grade has run more than 15% over or under across those projects taken together, 
multiply the builder hours by the ratio, rounded to the nearest 0.05. The log tracks builder hours only.
3. Hours added on top
Percentages are of total component hours, all roles, after any adjustment for actuals.
Activity
Add
Done by
Detailed requirements
12%
Business analyst
Testing and reconciliation to source
25%
QA analyst
Coordination and status
10%
Director, Data and Applications
Release and documentation
6%
Half DBA, half architect
4. Contingency
What we know
Add to all hours
Sources profiled, detailed requirements signed off
10%
Sources profiled, requirements not yet signed off
20%
One or more sources not profiled
35%
Show contingency on its own line. The committee approves the figure with contingency in it.
5. Cost

Use the loaded rates for the year the work is done. Internal time is charged to the requesting department.

Software and licenses: only what has to be added. Power BI Pro is needed for anyone who logs in to a 
report. People who only get a PDF do not need it.

Storage: allow three times the raw size of the source data (staging, fact tables, indexes). Both servers should 
still have at least 20% of the data volume free afterward. If not, price more storage.

Yearly running cost: licenses, plus support at 10% of component hours at the ETL developer rate.
6. Schedule

Requirements and design come first, then build. Five weeks is usual when the sources have been profiled.

Schedule on hours with contingency included, against the hours each person really has. On most projects the 
ETL developer sets the length of the build.

Testing runs alongside the build. Allow two more weeks for user acceptance after the last piece is built.

No production releases from the 10th to the 20th of any month (remittance posting).
7. What goes to the committee
Two pages at most, readable by someone outside IT: what was asked for, what it will take in hours and dollars, 
when it will be ready, what it costs each year afterward, what we assumed, what is left out, what could move the 
number, and what we recommend. The workbook stays with the data team as backup.
Shackamaxon Benefit Services, Inc.  |  Data Team Estimating Guide v2.3  |  March 4, 2024
```

## PR-2026-037\_Intake\_Notes.docx

[Open the file](inputs/PR-2026-037_Intake_Notes.docx) · Word document, 39 KB

#### Intake notes: PR-2026-037, Employer Contribution Compliance Reporting

Thursday, December 3, 2026, 10:00 to 11:40, 4th floor conference room. Updated December 8 with follow-up answers.  
Cynthia Yang, Frank Ivanova, Tariq Morgan, Vikram Matthews (notes). Jacob Cox for the report part.

##### What they want to count

Walked through the needs one at a time and wrote down what one row would mean to them.

| **Subject**                      | **One row is...**                                             | **Where it comes from**                                                                    | **Notes**                                                                                           |
|----------------------------------|---------------------------------------------------------------|--------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| Hours and contributions reported | one employer, member, fund, classification, work month        | TrustPoint: REMIT_HDR, REMIT_DTL, priced with CONTRIB_RATE                                 | They want contributions owed at the agreement rate next to what the employer wrote down.            |
| Receipts                         | one receipt applied to one employer, fund, work month         | TrustPoint: CASH_RCPT, RCPT_ALLOC. Bank: lockbox file                                      | The lockbox line has to be matched to the TrustPoint receipt. Anything with no match is "unposted". |
| Damages and interest             | one assessment                                                | TrustPoint: LD_ASSESS                                                                      | Assessed, waived, collected and reason code are all on the one row.                                 |
| Delinquency position             | one employer, fund, work month, as it stood at each month end | Worked out from reported hours and receipts (TrustPoint), plus counsel's referral workbook | Has to be kept month by month. Cynthia: "I need to reprint March the way March looked."             |
| Payroll audit findings           | one finding on one audit                                      | PayrollAudit.accdb: tblAudit, tblFinding                                                   | Billed and paid amounts sit on the finding.                                                         |

##### How they want to slice it

| **By**                     | **Notes**                                                                                                                                                                   |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Employer                   | TrustPoint employer no. is the master. Counsel's workbook uses company name, the Access file uses EIN, ContribMaster has its own numbers. Tariq will need a matching table. |
| Bargaining agreement       | From EMPLOYER_AGREEMENT. Rates and terms change, usually every May 1, and old months must keep the old terms.                                                               |
| Work classification        | Journeyman, apprentice by period, foreman etc. Short TrustPoint list. Current description is fine.                                                                          |
| Delinquency stage          | Current, 30, 60, 90+, referred. Fixed list, Cynthia owns it.                                                                                                                |
| Fund, local, member, month | Same ones we use in the eligibility reports.                                                                                                                                |
| Auditor                    | Frank's nine people, from tblAudit. Current name and assigned funds are fine. Only matters for need 6 and the audit tracker.                                                |

##### Other answers

- Refresh: nightly is enough. Nobody needs it during the day.

- Lockbox file already lands on our SFTP server each morning for cash posting, so no new bank setup. We would pick up a copy.

- Counsel (Brandt & Moyerman) emails the referral workbook on the first business day of the month. Same layout since 2023. They do type in it by hand.

- ContribMaster archive: three files, January 2020 to June 2022, already on our file server. Loaded once, never refreshed. Old classification codes need mapping; Frank has a list.

- Unposted lockbox history before go-live is not needed.

- Frank keeps entering audits in Access. Replacing it is not part of this.

- Frank can hold off on need 7 until the older years are in. He would rather have both together.

- Power BI is the tool. Jacob: two layouts (E and F) need a look from Cynthia early.

##### Came up, not part of this request

- Employer self-service portal.

- Reciprocity hours from other areas' funds. Cynthia may put in a separate request next fall.

- Withdrawal liability estimates for the pension funds. The actuary does these.

## PR-2026-037\_Project\_Request.docx

[Open the file](inputs/PR-2026-037_Project_Request.docx) · Word document, 39 KB

| **Request no.**       | PR-2026-037                                                      |
|-----------------------|------------------------------------------------------------------|
| **Project name**      | Employer Contribution Compliance Reporting                       |
| **Requested by**      | Cynthia Yang, Director, Contribution Accounting                  |
| **Also speaking for** | Frank Ivanova, Payroll Audit Manager                             |
| **Submitted**         | November 12, 2026; revised December 8, 2026 after intake meeting |
| **Executive sponsor** | Jeffrey Delgado, Chief Financial Officer                         |
| **Decision by**       | Technology Steering Committee, January 14, 2027                  |

#### 1. What is the problem?

We collect contributions from about 2,900 active employers for 14 benefit funds. Every employer owes a report of hours worked and the money to go with it by the 15th of the following month. Today we work out who is late by exporting from TrustPoint into eleven spreadsheets, and Frank's team keeps its own Access database for payroll audits. Month-end delinquency reports for the trustees take two people about six working days. The numbers do not always agree from one fund's report to the next, and two boards of trustees have now asked why.

We would like one place, refreshed every night, where everybody sees the same employer, the same month and the same balance.

#### 2. What do you need to be able to do?

Priority 1 = we need it by June 30, before summer field audits and the July trustee meetings. Priority 2 = we need it, but it can follow.

| **No.** | **Need**                                                                                                                                                                | **Who**                          | **Priority** |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------|--------------|
| 1       | See which employers are delinquent, by fund, local and month, and how far along: current, 30, 60, 90+, referred to counsel. Includes where counsel is on each referral. | Contribution Accounting, Legal   | 1            |
| 2       | See hours reported and contributions owed at the agreement rate, down to the member when we need to.                                                                    | Contribution Accounting          | 1            |
| 3       | See money received and how it was applied, including lockbox deposits that came in but are not posted yet.                                                              | Contribution Accounting, Finance | 1            |
| 4       | Track liquidated damages and interest: assessed, waived, collected, and the waiver reason.                                                                              | Contribution Accounting, Legal   | 1            |
| 5       | Give each board of trustees a clean monthly summary for its fund.                                                                                                       | Trustees (14 boards)             | 1            |
| 6       | Follow payroll audits from opening to collection: which auditor, what was found, what was billed, what was paid.                                                        | Payroll Audit                    | 2            |
| 7       | Spot employers whose reported hours have dropped off against the year before, so we can pick audit targets.                                                             | Payroll Audit                    | 2            |
| 8       | Go back to January 2020. TrustPoint starts in July 2022; the older years are in the ContribMaster archive files.                                                        | Payroll Audit, Legal             | 2            |

#### 3. Reports and screens

| **Report**                       | **What is on it**                                                                                                                                      | **Priority** |
|----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| A. Delinquency dashboard         | Balances by stage, fund and local. Click an employer to see the delinquency history, receipts to date, and damages and interest owed, all on one page. | 1            |
| B. Employer profile              | One employer, last 24 months: hours and contributions reported next to money received.                                                                 | 1            |
| C. Damages and interest register | Plain list of assessments and waivers, can be filtered and exported.                                                                                   | 1            |
| D. Unposted receipts list        | Plain list of lockbox money not yet applied.                                                                                                           | 1            |
| E. Trustee monthly summary       | One page per fund, laid out for print, PDF, emailed to the 28 trustees by our office.                                                                  | 1            |
| F. Hours drop-off report         | This year against last year by employer and classification, flagged when hours fall more than a set percentage.                                        | 2            |
| G. Payroll audit tracker         | Open and closed audits by auditor; click an audit to see its findings.                                                                                 | 2            |

#### 4. Who will use it?

| **Group**               | **Named users** | **Already have Power BI Pro** | **What they may see**                                          | **Priority** |
|-------------------------|-----------------|-------------------------------|----------------------------------------------------------------|--------------|
| Contribution Accounting | 17              | 4                             | Everything, including member detail                            | 1            |
| Finance and Legal       | 6               | 3                             | Everything except member-level detail                          | 1            |
| Payroll Audit           | 9               | 1                             | Only the funds each auditor is assigned to, with member detail | 2            |
| Trustees                | 28              | none                          | PDF by email only, no login                                    | 1            |

#### 5. Timing and money

| **Wanted by**           | June 30, 2027                                                                                                                              |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| **Why that date**       | Summer field audits start July 6. Six trustee boards meet in the second half of July.                                                      |
| **Money set aside**     | \$110,000, Contribution Accounting 2027 projects line (GL 6140-220). Covers internal staff time charged to the project, at the 2027 rates. |
| **Yearly running cost** | Not budgeted yet. Please tell us what to expect.                                                                                           |

#### 6. Data sensitivity

Member names, TrustPoint member IDs and hours. No Social Security numbers are needed. No health information.

#### 7. Status

| **Step**                         | **Who**                      | **Date**                 |
|----------------------------------|------------------------------|--------------------------|
| Intake meeting held              | Vikram Matthews              | 12/3/2026                |
| Request complete                 | Cynthia Yang                 | 12/8/2026                |
| Source profile done              | Vikram Matthews              | 12/8/2026                |
| Detailed requirements signed off | Cynthia Yang / Frank Ivanova | After committee approval |

## PR-2026-037\_Source\_Profile.xlsx

[Open the file](inputs/PR-2026-037_Source_Profile.xlsx) · Excel workbook, 10 KB

**Sheet: Nightly sources**

| PR-2026-037: source tables and files to be refreshed |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Profiled December 4 to 8, 2026, V. Matthews. Row counts as of the December 4 nightly copy. TrustPoint data begins July 2022. |   |   |   |   |   |   |   |   |
| System | Table or file | Rows | Columns | Columns needed | Avg bytes per row | Key | Modified date we can use? | What I found |
| TrustPoint (SQL Server) | dbo.EMPLOYER | 3412 | 41 | 16 | 388 | EMPLOYER\_NO | Yes, LAST\_UPD\_DT | 38 EINs appear on two employer numbers (mergers, name changes). EIN blank on 11 closed employers. |
| TrustPoint (SQL Server) | dbo.EMPLOYER\_AGREEMENT | 5268 | 29 | 14 | 244 | AGREEMENT\_ID | Yes, LAST\_UPD\_DT | Start and end dates filled in throughout. |
| TrustPoint (SQL Server) | dbo.CONTRIB\_RATE | 18944 | 17 | 11 | 132 | RATE\_ID | Yes, LAST\_UPD\_DT | One row per agreement, fund, classification, effective date. No gaps or overlaps found. |
| TrustPoint (SQL Server) | dbo.WORK\_CLASS | 186 | 9 | 5 | 96 | CLASS\_CD | Yes, LAST\_UPD\_DT | 22 inactive codes. |
| TrustPoint (SQL Server) | dbo.REMIT\_HDR | 412307 | 33 | 15 | 276 | REMIT\_ID | Yes, LAST\_UPD\_DT | Amended reports carry the original REMIT\_ID in AMENDS\_ID. About 2.1% are amendments. |
| TrustPoint (SQL Server) | dbo.REMIT\_DTL | 14618420 | 26 | 13 | 212 | REMIT\_ID + LINE\_NO | No | No date stamp on lines. Lines on an unposted report can be edited in place. |
| TrustPoint (SQL Server) | dbo.CASH\_RCPT | 148216 | 24 | 12 | 228 | RCPT\_ID | Yes, LAST\_UPD\_DT | Lockbox receipts carry the bank trace no. in BANK\_REF. Missing on 0.4%. |
| TrustPoint (SQL Server) | dbo.RCPT\_ALLOC | 893540 | 15 | 9 | 118 | RCPT\_ID + ALLOC\_NO | No | Has CREATE\_DT but not a change date. Reallocations overwrite the row. |
| TrustPoint (SQL Server) | dbo.LD\_ASSESS | 61077 | 28 | 17 | 256 | ASSESS\_ID | Yes, LAST\_UPD\_DT | Waiver reason blank on 312 waived rows, all before 2023. |
| PayrollAudit.accdb (Access, S: drive) | tblAudit | 2140 | 37 | 19 | 410 | AuditID | No | Keyed to employer by EIN, typed by hand. 64 EINs do not match TrustPoint as entered. Auditor name is a text column. |
| PayrollAudit.accdb (Access, S: drive) | tblFinding | 9873 | 22 | 14 | 305 | FindingID | No | 31 findings with no parent audit. Amounts stored as text in 2019 and earlier. |
| Bank lockbox file (fixed width, SFTP) | LBX\_yyyymmdd.txt | 412 | 14 | 9 | 120 | Bank trace no. + date | n/a, new file daily | Row count is for a typical mid-month day. Header, detail and trailer records. About 29,000 detail lines a year. |
| Counsel referral workbook (Excel, email) | Referrals\_MMYYYY.xlsx | 487 | 18 | 11 | 290 | None | n/a, whole workbook monthly | Company name only, no employer number or EIN. 71 names do not match TrustPoint as typed. Stage column has some free text. |

**Sheet: Archive files**

| PR-2026-037: archive files, loaded once |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| On \\\\sbs-file02\\archive\\contribmaster. Extracted at the July 2022 conversion, no changes since. |   |   |   |   |   |   |
| System | File | Rows | Columns | Avg bytes per row | Covers | What I found |
| ContribMaster archive | CM\_EMPLOYER\_2020\_2022.csv | 3655 | 22 | 296 | Jan 2020 to Jun 2022 | CM employer number. Crosswalk to TrustPoint number exists for all but 57 (closed before conversion). |
| ContribMaster archive | CM\_REMIT\_2020\_2022.csv | 7954112 | 19 | 164 | Jan 2020 to Jun 2022 | Old classification codes (212 of them). Hours and dollars tie to the 2022 conversion totals. |
| ContribMaster archive | CM\_RECEIPT\_2020\_2022.csv | 81930 | 16 | 172 | Jan 2020 to Jun 2022 | Receipts already split by fund and month. |

**Sheet: Already in warehouse**

| SBS\_DW: what is there now |   |   |   |   |
|---|---|---|---|---|
| From R. Gomez, December 7, 2026. |   |   |   |   |
| Object | Type | Rows | Description | Used by |
| DimDate | Dimension | 14610 | One row per day, 2000 to 2039, with month and plan-year columns | All marts |
| DimFund | Dimension | 14 | From TrustPoint FUND, refreshed nightly | All marts |
| DimLocal | Dimension | 47 | From TrustPoint LOCAL\_UNION, refreshed nightly | Eligibility, Pension |
| DimMember | Dimension | 96204 | From TrustPoint MEMBER, history kept, refreshed nightly. Member ID is the same one used on REMIT\_DTL | All marts |
| DimPlan | Dimension | 58 | Benefit plan options | Eligibility, Claims |
| DimProvider | Dimension | 41877 | Network and non-network providers | Claims |
| FactEligibilityMonth | Fact | 3904115 | Member, fund, plan, month | Eligibility |
| FactClaimLine | Fact | 21877940 | Paid claim lines | Claims |
| FactPensionCredit | Fact | 1266031 | Member, plan year | Pension |

**Sheet: Servers**

| Warehouse servers, data volume |   |   |   |   |   |
|---|---|---|---|---|---|
| From R. Gomez, December 7, 2026. Test holds a full copy of production structures with a full load of any mart under development. |   |   |   |   |   |
| Server | Use | Database version | Data volume (GB) | Used (GB) | Free (GB) |
| SBS-DWPRD01 | Production warehouse | SQL Server 2022 Standard | 1500 | 1120 | 380 |
| SBS-DWTST01 | Development and test | SQL Server 2022 Developer | 600 | 440 | 160 |
| SSIS runs on the production server. Access and Excel drivers are already installed on both. Neither server is due for replacement in 2027. |   |   |   |   |   |

## Project\_Actuals\_Log.xlsx

[Open the file](inputs/Project_Actuals_Log.xlsx) · Excel workbook, 9 KB

**Sheet: Actuals**

| Builder hours: guide against actual |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Projects since guide v2.3. From timesheets. Kept by T. Morgan. |   |   |   |   |   |   |   |   |   |
| Project | Name | Status | Closed | Component | Grade | Count | Guide hours | Actual hours | Comment |
| DT-24-06 | Pension credit mart | Closed | 2024-09-27 | Nightly feed | Simple | 6 | 36 | 37 |   |
| DT-24-06 | Pension credit mart | Closed | 2024-09-27 | Nightly feed | Medium | 2 | 24 | 22 |   |
| DT-24-06 | Pension credit mart | Closed | 2024-09-27 | New dimension | Simple | 2 | 20 | 21 |   |
| DT-24-06 | Pension credit mart | Closed | 2024-09-27 | New dimension | Medium | 1 | 20 | 19 |   |
| DT-24-06 | Pension credit mart | Closed | 2024-09-27 | Existing dimension, reused |   | 3 | 6 | 6 |   |
| DT-24-06 | Pension credit mart | Closed | 2024-09-27 | New fact table | Medium | 1 | 30 | 32 |   |
| DT-24-06 | Pension credit mart | Closed | 2024-09-27 | History load |   | 3 | 48 | 61 | Old plan codes did not map one to one |
| DT-24-06 | Pension credit mart | Closed | 2024-09-27 | Report | Simple | 2 | 20 | 18 |   |
| DT-24-06 | Pension credit mart | Closed | 2024-09-27 | Report | Medium | 2 | 40 | 43 |   |
| DT-24-06 | Pension credit mart | Closed | 2024-09-27 | Access group |   | 2 | 12 | 11 |   |
| DT-24-06 | Pension credit mart | Closed | 2024-09-27 | Environment setup |   | 1 | 16 | 15 |   |
| DT-24-11 | Provider network roster feed | Closed | 2024-12-13 | Nightly feed | Complex | 4 | 96 | 131 | Three networks, three layouts, one changed mid-project |
| DT-24-11 | Provider network roster feed | Closed | 2024-12-13 | Nightly feed | Simple | 2 | 12 | 11 |   |
| DT-24-11 | Provider network roster feed | Closed | 2024-12-13 | New dimension | Complex | 1 | 32 | 34 |   |
| DT-24-11 | Provider network roster feed | Closed | 2024-12-13 | New fact table | Simple | 1 | 16 | 15 |   |
| DT-24-11 | Provider network roster feed | Closed | 2024-12-13 | Report | Simple | 3 | 30 | 32 |   |
| DT-24-11 | Provider network roster feed | Closed | 2024-12-13 | Environment setup |   | 1 | 16 | 17 |   |
| DT-25-02 | Claims lag reporting | Closed | 2025-04-18 | Nightly feed | Simple | 5 | 30 | 31 |   |
| DT-25-02 | Claims lag reporting | Closed | 2025-04-18 | Nightly feed | Medium | 3 | 36 | 39 |   |
| DT-25-02 | Claims lag reporting | Closed | 2025-04-18 | New dimension | Simple | 1 | 10 | 9 |   |
| DT-25-02 | Claims lag reporting | Closed | 2025-04-18 | Existing dimension, reused |   | 4 | 8 | 9 |   |
| DT-25-02 | Claims lag reporting | Closed | 2025-04-18 | New fact table | Medium | 2 | 60 | 57 |   |
| DT-25-02 | Claims lag reporting | Closed | 2025-04-18 | New fact table | Complex | 1 | 48 | 51 | Month-end snapshot |
| DT-25-02 | Claims lag reporting | Closed | 2025-04-18 | Report | Medium | 3 | 60 | 58 |   |
| DT-25-02 | Claims lag reporting | Closed | 2025-04-18 | Report | Complex | 1 | 36 | 39 |   |
| DT-25-02 | Claims lag reporting | Closed | 2025-04-18 | Access group |   | 2 | 12 | 13 |   |
| DT-25-02 | Claims lag reporting | Closed | 2025-04-18 | Environment setup |   | 1 | 16 | 14 |   |
| DT-25-05 | Disability claims from Access | Closed | 2025-07-25 | Nightly feed | Complex | 3 | 72 | 104 | Hand-typed keys. Half the time was cleanup |
| DT-25-05 | Disability claims from Access | Closed | 2025-07-25 | New dimension | Simple | 2 | 20 | 19 |   |
| DT-25-05 | Disability claims from Access | Closed | 2025-07-25 | New dimension | Medium | 1 | 20 | 22 |   |
| DT-25-05 | Disability claims from Access | Closed | 2025-07-25 | Existing dimension, reused |   | 3 | 6 | 6 |   |
| DT-25-05 | Disability claims from Access | Closed | 2025-07-25 | New fact table | Medium | 1 | 30 | 28 |   |
| DT-25-05 | Disability claims from Access | Closed | 2025-07-25 | History load |   | 2 | 32 | 39 |   |
| DT-25-05 | Disability claims from Access | Closed | 2025-07-25 | Report | Simple | 2 | 20 | 21 |   |
| DT-25-05 | Disability claims from Access | Closed | 2025-07-25 | Report | Medium | 1 | 20 | 19 |   |
| DT-25-05 | Disability claims from Access | Closed | 2025-07-25 | Access group |   | 1 | 6 | 6 |   |
| DT-25-05 | Disability claims from Access | Closed | 2025-07-25 | Environment setup |   | 1 | 16 | 16 |   |
| DT-25-09 | COBRA and self-pay receipts | Closed | 2025-11-21 | Nightly feed | Simple | 4 | 24 | 23 |   |
| DT-25-09 | COBRA and self-pay receipts | Closed | 2025-11-21 | Nightly feed | Complex | 2 | 48 | 66 | Bank file |
| DT-25-09 | COBRA and self-pay receipts | Closed | 2025-11-21 | New dimension | Simple | 2 | 20 | 20 |   |
| DT-25-09 | COBRA and self-pay receipts | Closed | 2025-11-21 | New dimension | Complex | 1 | 32 | 31 |   |
| DT-25-09 | COBRA and self-pay receipts | Closed | 2025-11-21 | Existing dimension, reused |   | 3 | 6 | 7 |   |
| DT-25-09 | COBRA and self-pay receipts | Closed | 2025-11-21 | New fact table | Simple | 1 | 16 | 17 |   |
| DT-25-09 | COBRA and self-pay receipts | Closed | 2025-11-21 | New fact table | Complex | 1 | 48 | 46 |   |
| DT-25-09 | COBRA and self-pay receipts | Closed | 2025-11-21 | Report | Simple | 2 | 20 | 19 |   |
| DT-25-09 | COBRA and self-pay receipts | Closed | 2025-11-21 | Report | Complex | 1 | 36 | 35 |   |
| DT-25-09 | COBRA and self-pay receipts | Closed | 2025-11-21 | Access group |   | 2 | 12 | 12 |   |
| DT-25-09 | COBRA and self-pay receipts | Closed | 2025-11-21 | Environment setup |   | 1 | 16 | 16 |   |
| DT-26-01 | Vision and dental carrier files | Closed | 2026-04-10 | Nightly feed | Complex | 4 | 96 | 136 | Carrier spreadsheets, no keys on two of them |
| DT-26-01 | Vision and dental carrier files | Closed | 2026-04-10 | Nightly feed | Simple | 2 | 12 | 13 |   |
| DT-26-01 | Vision and dental carrier files | Closed | 2026-04-10 | New dimension | Medium | 2 | 40 | 41 |   |
| DT-26-01 | Vision and dental carrier files | Closed | 2026-04-10 | Existing dimension, reused |   | 4 | 8 | 8 |   |
| DT-26-01 | Vision and dental carrier files | Closed | 2026-04-10 | New fact table | Medium | 2 | 60 | 61 |   |
| DT-26-01 | Vision and dental carrier files | Closed | 2026-04-10 | History load |   | 3 | 48 | 60 |   |
| DT-26-01 | Vision and dental carrier files | Closed | 2026-04-10 | Report | Medium | 2 | 40 | 41 |   |
| DT-26-01 | Vision and dental carrier files | Closed | 2026-04-10 | Access group |   | 1 | 6 | 7 |   |
| DT-26-01 | Vision and dental carrier files | Closed | 2026-04-10 | Environment setup |   | 1 | 16 | 17 |   |

… (16 more rows in the original file)
