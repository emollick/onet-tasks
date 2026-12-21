# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_PMIG\_IT\_Planning\_Questionnaire\_Response.docx

[Open the file](inputs/01_PMIG_IT_Planning_Questionnaire_Response.docx) · Word document, 39 KB

#### Information Technology Planning Questionnaire

Company response for the financial condition examination as of December 31, 2025  
Prairie Meridian Mutual Insurance Company, Prairie Meridian Casualty Company, Kaskaskia Indemnity Company  
Completed by John Adams, Chief Information Officer. Coordinated by Agnieszka Wheeler, Internal Audit.  
Submitted June 19, 2026; section 7 revised July 24, 2026.

##### 1. Organization and governance

| **No.** | **Question**                                              | **Response**                                                                                                                                                                                                                                                                                                                                                                                                     |
|---------|-----------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.1     | Describe the IT organization.                             | 84 employees in five groups: Infrastructure, Policy Systems, Claims Systems, Data Warehouse, and Security. Systems Programming for the IBM i partition is one person, Billy Myers. The CIO reports to the Chief Operating Officer. Organization chart supplied, ref. IT-01.                                                                                                                                      |
| 1.2     | Is there an IT steering committee?                        | Yes. It meets every other month. 2025 minutes supplied, ref. IT-02.                                                                                                                                                                                                                                                                                                                                              |
| 1.3     | List major IT projects, 2023 to 2026.                     | \(a\) Commercial claims conversion, CLM/400 to ClaimVista, cutover 11/13/2023. (b) Claims mart rebuild, 11/2023, to take the new ClaimVista feed. (c) Commercial policy conversion, PMS/400 to Atlas PAS, at renewal from 10/1/2025; complete when the last PMS/400 term expires 9/30/2026. (d) Release tool replacement for ClaimVista, in service 7/14/2025. (e) Retirement of the IBM i partition, 9/30/2026. |
| 1.4     | Has internal audit reviewed IT in the examination period? | Yes. Four reviews. The 2025 review of the data warehouse (IA-25-09) was rated Effective. The test agreed claims mart totals to Schedule P and to the general ledger at 12/31/2024 and 6/30/2025, without exception.                                                                                                                                                                                              |

##### 2. Service organizations

| **No.** | **Question**                                                                             | **Response**                                                                                                                                                                                                         |
|---------|------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2.1     | List service organizations that process transactions significant to financial reporting. | Northbridge Asset Servicing: investment accounting (CustodyOne). Corvane Claims Services: workers' compensation claims for KIC since April 2019.                                                                     |
| 2.2     | Are SOC reports obtained and reviewed?                                                   | Yes, both. SOC 1 Type 2 reports are in hand. Both opinions are unqualified. See file 12.                                                                                                                             |
| 2.3     | How are complementary user entity controls addressed?                                    | Northbridge: Treasury compares holdings to custodian statements monthly and reviews user access each quarter; evidence supplied, ref. IT-11. Corvane: the Claims VP reviews the monthly bordereau for large changes. |

##### 3. Logical access

| **No.** | **Question**                       | **Response**                                                                                                                                                                                                                                     |
|---------|------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3.1     | How is access granted and removed? | By ticket approved by the department head. Removal is driven by a nightly HR feed.                                                                                                                                                               |
| 3.2     | How often is user access reviewed? | Semi-annually for all financially significant applications. Of 40 leavers tested by Internal Audit in 2025, two kept Atlas PAS inquiry access for more than five days. Neither signed in after leaving. The HR feed was corrected in April 2025. |
| 3.3     | Who holds privileged access?       | Eleven administrators across all platforms. Passwords are vaulted and sessions are recorded.                                                                                                                                                     |

##### 4. Change management

| **No.** | **Question**                                         | **Response**                                                                                                                   |
|---------|------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| 4.1     | Describe the change process.                         | Request, build, test, business approval, migration by IT Operations. The log of production changes for 2025 is file 11.        |
| 4.2     | Are development and production separated?            | Yes, for all packaged and in-house applications.                                                                               |
| 4.3     | Can a developer move their own change to production? | No. Migration is carried out by IT Operations. The release tools enforce this. There were no exceptions in 2025.               |
| 4.4     | How are emergency changes handled?                   | Operations migrates on verbal approval. Written approval follows by the next business day. One such change in 2025, Atlas PAS. |

##### 5. Operations and continuity

| **No.** | **Question**                                      | **Response**                                                                                                                                                 |
|---------|---------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5.1     | Describe backup arrangements.                     | Nightly incremental and weekly full, replicated to a second site. IBM i partition: weekly full to tape. Tapes leave with the partition lessor at retirement. |
| 5.2     | Was disaster recovery tested?                     | Yes, October 2025. Recovery of ClaimVista took 6 hours against a target of 8.                                                                                |
| 5.3     | Describe record retention in claims applications. | Claim files: ten years after closing. Online transaction detail follows the storage settings of each application; see file 02.                               |

##### 6. Data and reporting

| **No.** | **Question**                                          | **Response**                                                                                                                                                                                                                |
|---------|-------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 6.1     | What is the source of Schedule P?                     | The claims mart in the Meridian Data Warehouse, through SchP_Cube.xlsx. The same workbook supplies triangles to the appointed actuary.                                                                                      |
| 6.2     | How is claims mart data validated?                    | Record counts and dollar totals are compared with the source feed at each load. Each quarter Statutory Reporting agrees the mart to Schedule P and to the general ledger. There have been no differences since the rebuild. |
| 6.3     | How is premium mart data validated?                   | At each quarter-end, against registers printed by Atlas PAS and PMS/400 before the warehouse load. See file 10.                                                                                                             |
| 6.4     | List spreadsheets significant to financial reporting. | PoolCalc.xlsx and SchP_Cube.xlsx. Both are on a restricted share with version history.                                                                                                                                      |

##### 7. Support for the examination

| **No.** | **Question**                                              | **Response**                                                                                                                                                                             |
|---------|-----------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7.1     | Who coordinates examiner requests?                        | Agnieszka Wheeler. Please send all requests to her, including those for Corvane.                                                                                                         |
| 7.2     | Can the Company supply data in the format examiners need? | Yes. Delimited text with a header row, through the secure file exchange. The Company prefers the Meridian Data Warehouse as the single source, because one request is easier to support. |
| 7.3     | Are there periods when extracts cannot be run?            | Yes. See the note at the top of the application inventory, file 02.                                                                                                                      |

## 02\_PMIG\_Application\_Inventory\_Rev3.xlsx

[Open the file](inputs/02_PMIG_Application_Inventory_Rev3.xlsx) · Excel workbook, 12 KB

**Sheet: Applications**

| Prairie Meridian Insurance Group - Application inventory |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Prepared by IT for the financial condition examination as of 12/31/2025. Rev. 3, 7/24/2026. |   |   |   |   |   |   |   |   |
| No extracts are run for outside parties from 9/28/2026 through 10/16/2026 (third-quarter close), all applications. |   |   |   |   |   |   |   |   |
| ID | Application | Function | Platform | In production | Owner | History retained | Extract lead time | Notes |
| A1 | Atlas PAS | Policy administration: personal lines (all); commercial policies effective 10/1/2025 and later | Vendor package, hosted in Naperville data center | 03/2021 (personal)<br>10/2025 (commercial) | Underwriting Systems | Full transaction history | 10 business days |   |
| A2 | PMS/400 | Policy administration: commercial policies effective before 10/1/2025 | IBM i partition, RPG, in-house | 1994 | Systems Programming (B. Myers) | Full transaction history | 5 business days, subject to programmer time | Last policy term expires 9/30/2026. Partition lease ends 9/30/2026 and will not be renewed; storage is returned to the lessor. |
| A3 | CLM/400 | Commercial claims (PMM, PMC) to cutover on 11/13/2023; read-only since | Same IBM i partition as PMS/400 | 1998 | Systems Programming (B. Myers) | Payment and reserve transactions, 1998 to 11/12/2023 | 5 business days, subject to programmer time | Goes with the partition on 9/30/2026. No archive copy is planned; converted balances are in ClaimVista. |
| A4 | ClaimVista | Claims: personal lines since 2019; commercial lines since 11/13/2023 | Vendor package, private cloud | 06/2019<br>11/2023 (commercial) | Claims Systems | Payment and reserve transactions from go-live; loads from CLM/400 carried as balances | 10 business days | Annual storage job runs Labor Day weekend (next: 9/5/2026). Payment-level rows on claims closed more than 24 months move to cold storage; vendor restore takes 30 business days. |
| A5 | CompTrack | Workers' compensation claims (KIC), administered by Corvane Claims Services | Corvane | 04/2019 | Corvane (contract: Claims VP) | Payments: full history. Reserves: current balance is overwritten; month-end images kept nine months, deleted on the last day of the ninth month | 15 business days, through the Company | Right-to-audit clause in services agreement, section 11. |
| A6 | Meridian Data Warehouse (MDW) | Reporting: claims mart, premium mart, agency mart | SQL Server, on premises | 01/2017; claims mart rebuilt 11/2023 | Data Warehouse (M. Lopez) | Month-end snapshots from 01/2024 | 5 business days | Source for statutory, actuarial and reinsurance reporting. |
| A7 | ReCede | Ceded reinsurance administration | Vendor package, on premises | 02/2018 | Reinsurance Accounting | Full history | 10 business days | Treaty table on next tab. |
| A8 | BillPoint | Billing and collections; uncollected premium aging | Vendor package, on premises | 09/2015 | Premium Accounting | Full invoice and cash history | 10 business days | Produces aging report BP-470 for nonadmitted premium. |
| A9 | Ledgerline | General ledger and statutory ledgers | Vendor package, on premises | 01/2012 | Statutory Reporting (R. Silva) | Full history | 5 business days |   |
| A10 | CustodyOne | Investment accounting and custody records | Northbridge Asset Servicing (service organization) | 07/2014 | Treasury | Full history | 5 business days | SOC 1 obtained annually. |
| E1 | PoolCalc.xlsx | Intercompany pooling allocation | Excel | 2022 | Statutory Reporting (R. Silva) | Quarter-end copies | 2 business days | Pool: PMM 72%, PMC 18%, KIC 10%. |
| E2 | SchP\_Cube.xlsx | Schedule P and loss development triangles | Excel, query to MDW claims mart | 2018 | Statutory Reporting (R. Silva) | Year-end copies | 2 business days | Year-end 2025 refresh run 1/8/2026. |

**Sheet: Interfaces**

| Interface inventory |   |   |   |   |   |
|---|---|---|---|---|---|
| ID | From | To | Frequency | Content | Automated control |
| IF-01 | Atlas PAS | MDW premium mart | Nightly | Policy transactions | Record count and premium hash total |
| IF-02 | PMS/400 | MDW premium mart | Nightly | Policy transactions | Record count and premium hash total |
| IF-03 | ClaimVista | MDW claims mart | Nightly | Claim header, paid, recovery, case | Record count and dollar total |
| IF-04 | CompTrack | MDW claims mart | Monthly | Corvane bordereau, month-end balances. File for a month arrives about the 20th of the next month and loads that night. | Record count and dollar total |
| IF-05 | ClaimVista | Ledgerline | Daily | Paid loss, paid expense, case reserve change by company and line | Dollar total |
| IF-06 | MDW claims mart | Ledgerline | Monthly | Workers' compensation paid and case totals | Dollar total |
| IF-07 | MDW claims mart | SchP\_Cube.xlsx | Quarterly | Paid and case by line and ACC\_YR | None; refreshed by Statutory Reporting |
| IF-08 | SchP\_Cube.xlsx | Appointed actuary | Year-end, mid-year | Paid and incurred triangles | Agreed to Schedule P |
| IF-09 | MDW claims mart | ReCede | Monthly | Claim number, line, ACC\_YR, paid, case. ReCede picks the treaty year from ACC\_YR. | Record count |
| IF-10 | ReCede | Ledgerline | Monthly | Ceded premium, ceded paid, ceded case | Dollar total |
| IF-11 | Atlas PAS, PMS/400 | BillPoint | Nightly | Policy, pay plan, installment schedule | Record count and dollar total |
| IF-12 | BillPoint | Ledgerline | Daily | Cash, receivable | Dollar total |
| IF-13 | CustodyOne | Ledgerline | Monthly | Holdings, income, gains and losses | Dollar total |
| IF-14 | Corvane | ClaimVista | As needed | Large-loss notice: workers' compensation claims at or above \$250,000 incurred are keyed by the Home Office Claims unit for reserve committee | None |

**Sheet: ReCede treaty table**

| Casualty excess of loss - treaty parameters held in ReCede |   |   |   |   |
|---|---|---|---|---|
| Contracts incept January 1. Defense and cost containment is included in ultimate net loss. Line 17.2 and workers' compensation are ceded under separate contracts. |   |   |   |   |
| Treaty years | Basis | Lines (annual statement) | Retention, each occurrence | Upper limit, each occurrence |
| 2016 - 2019 (and prior years) | Losses occurring | 05.2, 17.1, 19.4 | 250000 | 5000000 |
| 2020 - 2022 | Losses occurring | 05.2, 17.1, 19.4 | 500000 | 5000000 |
| 2023 - 2025 | Losses occurring | 05.2, 17.1, 19.4 | 750000 | 5000000 |

**Sheet: Trial extract fields**

| Field list for the trial extracts |   |   |
|---|---|---|
| Commercial lines claims reported on or after 1/1/2016, all companies, direct basis before pooling. BillPoint: commercial direct-bill open items. All valued 12/31/2025. |   |   |
| File | Field | Meaning |
| ClaimVista (file 06) | claim\_no | A = brought over from CLM/400; V = opened in ClaimVista; N = notice record |
| ClaimVista (file 06) | co\_cd | PMM, PMC, KIC |
| ClaimVista (file 06) | asl | Annual statement line |
| ClaimVista (file 06) | policy\_form | Base form number |
| ClaimVista (file 06) | clm\_typ\_cd | C = claim; N = notice |
| ClaimVista (file 06) | loss\_dt | Date of loss. For A claims, loaded from the CLM/400 master |
| ClaimVista (file 06) | rpt\_dt | Date first reported to the Company |
| ClaimVista (file 06) | status / close\_dt | O = open, C = closed; date closed |
| ClaimVista (file 06) | conv\_ind | Y = brought over at cutover |
| ClaimVista (file 06) | conv\_bal\_paid | Paid to 11/12/2023 on converted claims, posted as one entry dated 11/13/2023. Included in paid\_loss and paid\_dcc |
| ClaimVista (file 06) | paid\_loss, paid\_dcc | Cumulative paid, before recoveries |
| ClaimVista (file 06) | recov\_amt | Salvage and subrogation received, cumulative |
| ClaimVista (file 06) | case\_loss, case\_dcc | Case reserve at 12/31/2025 |
| ClaimVista (file 06) | ext\_ref | Outside administrator claim number |
| CompTrack (file 07) | ct\_claim | Corvane claim number, KIC-yy-nnnnn. MDW holds it as WCyynnnnn |
| CompTrack (file 07) | juris | Jurisdiction state |
| CompTrack (file 07) | paid\_ind, paid\_med | Cumulative indemnity and medical paid |
| CompTrack (file 07) | exp\_legal | Defense counsel |
| CompTrack (file 07) | exp\_medcc | Medical bill review and network charges |
| CompTrack (file 07) | exp\_admin | Corvane claim handling and adjusting fees, charged to the file |
| CompTrack (file 07) | case\_ind, case\_med, case\_exp | Case reserves from the 12/31/2025 month-end image |
| MDW claims mart (file 08) | claim\_no | Source claim number |
| MDW claims mart (file 08) | load\_src | CNV, CV or CT; see mapping specification |
| MDW claims mart (file 08) | acc\_yr | Accident year, derived; see mapping specification |
| MDW claims mart (file 08) | paid\_loss | Cumulative paid, net of salvage and subrogation |
| MDW claims mart (file 08) | paid\_dcc, case\_loss, case\_dcc | As named |
| BillPoint (file 09) | pay\_plan / inst\_no | Installments in plan; installment sequence. The full schedule is recorded at policy issue |
| BillPoint (file 09) | inst\_due\_dt | Contract due date of the installment |
| BillPoint (file 09) | inst\_amt, open\_bal | Billed amount; unpaid balance |
| BillPoint (file 09) | last\_inv\_dt | Date of most recent invoice. A past-due account is re-invoiced when the collector releases a new notice |
| BillPoint (file 09) | reinv\_cnt | Number of re-invoices |
| BillPoint (file 09) | age\_days | Run date less last\_inv\_dt |
| BillPoint (file 09) | age\_bucket | From age\_days; feeds BP-470 |

## 03\_MDW\_Claims\_Mart\_Mapping\_Spec\_v1.9.pdf

[Open the file](inputs/03_MDW_Claims_Mart_Mapping_Spec_v1.9.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
MDW-SPEC-014 v1.9
Page 1
Meridian Data Warehouse: Claims Mart Mapping Specification
Document MDW-SPEC-014, version 1.9, March 3, 2025. Owner: Data Warehouse (M. Lopez). Internal.
1. Purpose and scope
This document describes how claim records from ClaimVista and from the Corvane workers' compensation
bordereau are loaded to table CLM_FACT. It covers commercial and personal lines. The premium and agency
marts are described in MDW-SPEC-006 and MDW-SPEC-009.
2. Sources
LOAD_SRC
Source
Staging table
Schedule
CV
ClaimVista, claims opened in ClaimVista
STG_CV_CLAIM
Nightly, 01:15
CNV
ClaimVista, claims brought over from CLM/400
on 11/13/2023. Header loaded once from the
conversion file; amounts refreshed nightly.
STG_CNV_CLAIM (header)
STG_CV_AMT (amounts)
Header once;
amounts nightly
CT
Corvane bordereau, month-end balances
STG_CORV_BDX
Monthly, on receipt
3. Record selection
select * from STG_CV_CLAIM where CLM_TYP_CD <> 'N' and CO_CD in ('PMM','PMC')
select * from STG_CNV_CLAIM where CLM_TYP_CD <> 'N'
select * from STG_CORV_BDX where BDX_PERIOD = (select max(BDX_PERIOD) from STG_CORV_BDX)
4. Field mapping
Target field
Source
Rule
CLAIM_NO
CV, CNV: CLAIM_NO
CT: CT_CLAIM
CT: drop "KIC-" and hyphens, prefix "WC". KIC-21-00412
becomes WC2100412.
CO_CD
Source company code
CT: constant KIC.
ASL
Source line code
CT: constant 16. CV, CNV: lookup LINE_XREF on policy
symbol.
RPT_DT
RPT_DT
Straight move.
ACC_YR
CV: LOSS_DT
CNV: RPT_DT
CT: INJURY_DT
YEAR() of the source date. See section 6, v1.4.
STATUS
Source status
O or C. Reopened claims show O.
PAID_LOSS
CV, CNV: PAID_LOSS - RECOV_AMT
CT: PAID_IND + PAID_MED
Cumulative, net of salvage and subrogation.
PAID_DCC
CV, CNV: PAID_DCC
CT: EXP_LEGAL + EXP_MEDCC +
EXP_ADMIN
Cumulative.
CASE_LOSS
CV, CNV: CASE_LOSS
CT: CASE_IND + CASE_MED
Balance at load.
CASE_DCC
CV, CNV: CASE_DCC
CT: CASE_EXP
Balance at load.
CAT_CD
CAT_CD
CV and CNV only. Default blank.
ADJ_OFC
OFFICE_CD
Lookup OFFICE_XREF.

--- page 2 of 2 ---
MDW-SPEC-014 v1.9
Page 2
5. Load controls
Each load compares record count and the sum of paid and case amounts with the trailer record of the source file. A
load that differs by more than $1.00 is rejected and the on-call developer is paged. Results are kept in
LOAD_AUDIT for 24 months.
Downstream users: statutory reporting (Schedule P cube), reinsurance (ReCede feed), actuarial, claims
management reporting.
6. Version history
Version
Date
Change
1.0
01/09/2017
First issue.
1.1
08/14/2018
Catastrophe code added.
1.2
05/02/2019
Corvane bordereau added.
1.3
11/13/2023
Rebuilt for ClaimVista commercial cutover. LOAD_SRC added.
1.4
11/27/2023
LOSS_DT is empty in the conversion file. ACC_YR for CNV taken from RPT_DT so that loads
can complete. Revisit after stabilization (ticket MDW-2291).
1.5
01/16/2024
Month-end snapshots started.
1.6
04/08/2024
KIC jurisdiction list extended.
1.7
09/23/2024
Adjusting office lookup.
1.8
12/02/2024
Index and partition changes. No mapping change.
1.9
03/03/2025
Annual review. No mapping change.
```

## 04\_Exam\_Planning\_Worksheet\_P-4.2.xlsx

[Open the file](inputs/04_Exam_Planning_Worksheet_P-4.2.xlsx) · Excel workbook, 12 KB

**Sheet: Overview**

| Examination planning worksheet - data and applications workstream |   |
|---|---|
| WP ref. P-4.2. Updated 8/5/2026. |   |
| Item | Detail |
| Examination | Prairie Meridian Insurance Group: Prairie Meridian Mutual Insurance Company (PMM, lead), Prairie Meridian Casualty Company (PMC), Kaskaskia Indemnity Company (KIC) |
| Type and as-of date | Full-scope, risk-focused financial condition examination as of December 31, 2025 |
| Client | Illinois Department of Insurance, contract FE-26-0117 |
| Group surplus, 12/31/2025 | \$183,600,000 |
| Planning materiality | \$6,000,000 |
| Tolerable error | \$3,000,000 |
| Approved hours, this workstream | 520 hours. Covers the ten data-dependent procedures and any application testing done to support them. The figure is fixed by contract. |
| Set aside from the 520 | 16 hours for examiner-in-charge review and Department status meetings |
| Scope rule (Department planning memorandum, 6/24/2026) | High inherent risk: full-scope approach. Moderate or low inherent risk: limited-scope approach may be used where the reasons are documented. |
| General IT review | Exhibit C work at group level is budgeted separately and is in progress (R. Stone). It is not charged here. |
| Key dates | Control testing starts 9/14/2026. Detail fieldwork 10/5/2026 to 11/20/2026. Corvane site visit 10/19/2026. Draft report 12/18/2026. |

**Sheet: Procedures**

| Procedures that depend on Company data |   |   |   |
|---|---|---|---|
| Ref | Key activity | Inherent risk | Objective |
| RV-1 | Reserves | High | Establish that claim data behind Schedule P and the reserve analysis are complete and accurate, in total and by line and accident year |
| RV-2 | Reserves | High | Build paid and case-incurred loss and DCC development triangles, year-ends 2016 to 2025, commercial lines, for the Department's actuary |
| RV-3 | Claims | High | Test claim payments and case reserves to claim files: authority, coverage, dates, amounts, coding |
| RV-4 | Claims | High | Test workers' compensation claims handled by Corvane |
| PR-1 | Premium | Moderate | Recompute written and unearned premium at 12/31/2025, all lines |
| PR-2 | Premium | Moderate | Recompute nonadmitted uncollected premium, commercial direct bill |
| RI-1 | Reinsurance | Moderate | Test ceded loss recoverables, paid and case, and treaty application |
| IN-1 | Investments | Moderate | Confirm existence, valuation and income of invested assets |
| GL-1 | Financial reporting | Moderate | Test journal entries, including entries made outside the subledgers |
| RP-1 | Related party | Low | Recompute intercompany pooling and settlement |

**Sheet: Approach hours**

| Planning hours by approach |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One approach is chosen for each procedure. Hours exclude the application testing on the next tab. Programmer hours are the Company's, not ours. |   |   |   |   |   |   |
| Extracts from source applications include follow-up questions and one rerun. |   |   |   |   |   |   |
| Ref | Approach | Description | Scope | Applications to be tested before reliance | Exam hours | CLM/400 or PMS/400 programmer hours |
| RV-1 | A | Agree MDW claims mart to Schedule P support | Full | MDW, ClaimVista | 22 | 0 |
| RV-1 | B | Agree source-system extracts to Schedule P support, 100% of claims by key | Full | None | 54 | 0 |
| RV-2 | A | Build triangles from MDW claims mart | Full | MDW, ClaimVista | 18 | 0 |
| RV-2 | B | Build triangles from transaction history: CLM/400, ClaimVista, CompTrack | Full | None | 62 | 52 |
| RV-3 | A | Reduced sample, relying on payment authority edit PA-110 and coding edits | Full | ClaimVista | 58 | 0 |
| RV-3 | B | Expanded sample, no reliance on controls | Full | None | 108 | 0 |
| RV-4 | A | Reduced sample from bordereau, relying on Corvane controls | Full | Corvane SOC 1 | 26 | 0 |
| RV-4 | B | Expanded sample on site at Corvane, drawn from CompTrack | Full | None | 64 | 0 |
| PR-1 | A | Reduced sample, relying on Atlas PAS rating and earning controls and on MDW | Full | Atlas PAS, MDW | 32 | 0 |
| PR-1 | B | Recompute 100% from MDW premium mart after agreeing it to source registers | Full | None | 56 | 0 |
| PR-1 | C | Recompute 100% from Atlas PAS and PMS/400 direct extracts | Full | None | 70 | 48 |
| PR-2 | A | Rely on BillPoint aging report BP-470 | Full | BillPoint | 10 | 0 |
| PR-2 | B | Re-age 100% of open items | Full | None | 28 | 0 |
| RI-1 | A | Reduced sample, relying on ReCede treaty application | Full | ReCede | 34 | 0 |
| RI-1 | B | Recompute cessions on all claims above retention and sample paid recoverables | Full | None | 60 | 0 |
| RI-1 | C | Five largest reinsurers only | Limited | None | 38 | 0 |
| IN-1 | A | Rely on service organization; confirm holdings in total | Full | CustodyOne SOC 1 | 18 | 0 |
| IN-1 | B | Position-level confirmation and pricing | Full | None | 50 | 0 |
| GL-1 | A | Reduced sample, relying on Ledgerline posting controls | Full | Ledgerline | 26 | 0 |
| GL-1 | B | Full-year analytics and expanded sample | Full | None | 48 | 0 |
| GL-1 | C | Top-side and manual entries to reserve, premium and ceded accounts only | Limited | None | 30 | 0 |
| RP-1 | A | Recompute all four quarters | Full | None | 22 | 0 |
| RP-1 | B | Recompute year-end settlement only | Limited | None | 10 | 0 |

**Sheet: Application testing**

| Hours to test an application before relying on it |   |
|---|---|
| Access, change management, operations and the application controls named in the approach. Charged to the 520. |   |
| Application | Hours (one time, whichever procedures use it) |
| ClaimVista | 44 |
| Atlas PAS | 26 |
| BillPoint | 22 |
| MDW | 38 |
| Ledgerline | 24 |
| ReCede | 20 |
| CustodyOne SOC 1 evaluation | 8 |
| Corvane SOC 1 evaluation | 10 |

**Sheet: Draft request (TC)**

| DRAFT - data request and approach, T. Castillo, 8/3/2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| One pull at the start of fieldwork. MDW already combines ClaimVista and CompTrack, so claims are asked for once. |   |   |   |   |   |
| Approach A for all ten procedures: 266 hours. Application testing, all eight: 192 hours. Total 458 of 520. |   |   |   |   |   |
| MDW claims agree to Schedule P support to the dollar in every line and accident year (file 10), so approach A looks supportable for reserves. |   |   |   |   |   |
| No. | Item | From | As of | Needed by | Procedures |
| 1 | Claims, all lines, with accident year, paid and case | MDW claims mart | 12/31/2025 | 10/5/2026 | RV-1, RV-2, RV-3, RV-4 |
| 2 | Schedule P support workpaper and triangles | SchP\_Cube.xlsx | 12/31/2025 | 10/5/2026 | RV-1, RV-2 |
| 3 | Premium and unearned premium detail | MDW premium mart | 12/31/2025 | 10/5/2026 | PR-1 |
| 4 | Aging report BP-470 | BillPoint | 12/31/2025 | 10/5/2026 | PR-2 |
| 5 | Ceded loss detail by treaty and reinsurer | ReCede | 12/31/2025 | 10/5/2026 | RI-1 |
| 6 | Holdings report; SOC 1 report | CustodyOne | 12/31/2025 | 10/5/2026 | IN-1 |
| 7 | Journal entries, full year | Ledgerline | 2025 | 10/5/2026 | GL-1 |
| 8 | Pooling workbook | PoolCalc.xlsx | 12/31/2025 | 10/5/2026 | RP-1 |
| 9 | Corvane SOC 1 report | Corvane | 2025 | Received | RV-4 |

## 05\_Walkthrough\_Notes\_P-4.3.docx

[Open the file](inputs/05_Walkthrough_Notes_P-4.3.docx) · Word document, 38 KB

#### Walkthrough notes: data and applications

Workpaper P-4.3. Prairie Meridian Insurance Group, Naperville, July 28 to 30, 2026  
Notes by Ravi Stone, IT examination specialist. Not yet shared with the Company.

##### Data warehouse: Mark Lopez, July 28

- Mark runs the mart with three developers. The claims mart was rebuilt over about ten weeks in fall 2023 to take the ClaimVista feed. He supplied the mapping specification (file 03) and said it is current.

- He is confident in the claims mart: "We agree to Schedule P to the dollar every quarter. Nobody has ever found a break." He would like all claim requests to go through him.

- The premium mart was not part of the rebuild. Policy effective, expiry and transaction dates come across unchanged from both policy systems. I traced ten policies, five from each system, and all dates and premiums agreed.

- Some warehouse changes are not formally approved. Mark calls these "housekeeping".

##### Legacy systems: Billy Myers, July 28

- Billy is the only person who can write extracts on the IBM i partition. He retires; last day is Friday, September 18. There is no replacement and no contractor on call.

- He can give the examination 20 hours a week starting Monday, August 24, and 16 in the week of Labor Day. He needs a written request five business days ahead.

- CLM/400 has every payment and reserve change, with dates, back to 1998. At cutover each claim went into ClaimVista as a single balance.

- He checked loss dates in ClaimVista against the CLM/400 master after cutover and fixed about 200 in early 2024. He believes ClaimVista is right now. "The warehouse people never asked me for them."

- I asked whether the partition could be kept past September 30. John Adams said the lease notice has been given, but he would look at a request in writing.

##### Claims: Home Office Claims unit, July 29

- ClaimVista stops a payment above the adjuster's authority (edit PA-110) and routes it to a supervisor. I saw this work in a live demonstration.

- The unit keys a notice for each large Corvane claim so the reserve committee can see it in one place. Corvane keeps handling and paying the claim.

- No one could show me an independent review of who migrates ClaimVista changes. The team was sure the new release tool prevents self-migration.

##### Workers' compensation: telephone call with Corvane, July 29

- Workers' compensation is on CompTrack, a platform Corvane acquired with another administrator in 2024. Their auto and general liability clients are on CasualtyPoint.

- Corvane charges the Company a handling fee per file and posts it to the claim.

- They are content to host us and will pull files from CompTrack. They asked that requests come through the Company.

##### Statutory Reporting: Robert Silva, July 30

- Robert walked me through the Schedule P cube. He selects line and ACC_YR and the workbook fills. There is no other source for accident year. The ledger has none.

- The year-end refresh was run January 8 and was not repeated. The annual statement was filed February 27.

- Uncollected premium over 90 days is taken straight from BP-470. Collectors use re-invoicing as a reminder letter.

##### Reinsurance Accounting, July 30

- ReCede applies retention and limit from the treaty table without manual steps. Change and access records looked clean. I recomputed three cessions from the amounts and year held in ReCede and all agreed.

## 06\_Trial\_ClaimVista\_Commercial\_20251231.csv

[Open the file](inputs/06_Trial_ClaimVista_Commercial_20251231.csv) · CSV table, 927 KB

| claim\_no | co\_cd | asl | policy\_no | policy\_form | clm\_typ\_cd | loss\_dt | rpt\_dt | status | close\_dt | conv\_ind | conv\_bal\_paid | paid\_loss | paid\_dcc | recov\_amt | case\_loss |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A16-10002 | PMM | 19.4 | CAP8122444 | CA 00 01 | C | 2015-12-19 | 2016-01-01 | C | 2017-12-10 | Y | 22716.26 | 21416.73 | 1299.53 | 0.00 | 0.00 |
| A16-10006 | PMM | 05.2 | CPK4406740 | CG 00 01 | C | 2015-07-07 | 2016-01-01 | C | 2017-10-25 | Y | 10775.85 | 9682.73 | 1093.12 | 0.00 | 0.00 |
| A16-10009 | PMM | 19.4 | CAP5273281 | CA 00 01 | C | 2015-12-18 | 2016-01-02 | C | 2017-06-14 | Y | 6490.40 | 5756.89 | 733.51 | 0.00 | 0.00 |
| A16-10013 | PMM | 19.4 | CAP5225771 | CA 00 01 | C | 2015-11-29 | 2016-01-02 | C | 2016-07-26 | Y | 17012.28 | 15484.08 | 1528.20 | 0.00 | 0.00 |
| A16-10015 | PMM | 05.1 | CPK4140277 | CP 00 10 | C | 2015-11-12 | 2016-01-02 | C | 2016-02-25 | Y | 5598.27 | 5296.70 | 301.57 | 0.00 | 0.00 |
| A16-10019 | PMC | 19.4 | CAP2326147 | CA 00 01 | C | 2015-11-30 | 2016-01-04 | C | 2018-03-08 | Y | 4893.36 | 4423.18 | 470.18 | 1051.31 | 0.00 |
| A16-10022 | PMM | 05.1 | CPK9174248 | CP 00 10 | C | 2015-12-29 | 2016-01-04 | C | 2016-05-02 | Y | 72665.47 | 66990.94 | 5674.53 | 0.00 | 0.00 |
| A16-10026 | PMC | 05.2 | CPK3707094 | CG 00 01 | C | 2015-02-28 | 2016-01-04 | C | 2018-05-04 | Y | 4839.68 | 4307.24 | 532.44 | 0.00 | 0.00 |
| A16-10028 | PMC | 17.1 | CGL4418639 | CG 00 01 | C | 2015-10-18 | 2016-01-04 | C | 2018-01-13 | Y | 103494.45 | 87462.53 | 16031.92 | 0.00 | 0.00 |
| A16-10029 | PMM | 17.1 | CGL4175926 | CG 00 01 | C | 2015-04-30 | 2016-01-04 | C | 2021-03-18 | Y | 71292.91 | 52413.42 | 18879.49 | 0.00 | 0.00 |
| A16-10032 | PMC | 19.4 | CAP3049566 | CA 00 01 | C | 2015-12-06 | 2016-01-05 | C | 2016-06-27 | Y | 40784.48 | 37444.35 | 3340.13 | 0.00 | 0.00 |
| A16-10034 | PMM | 05.1 | CPK1252986 | CP 00 10 | C | 2015-12-21 | 2016-01-05 | C | 2017-03-25 | Y | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| A16-10036 | PMC | 17.1 | CGL2394277 | CG 00 01 | C | 2015-10-03 | 2016-01-05 | C | 2016-07-30 | Y | 24625.29 | 20574.28 | 4051.01 | 0.00 | 0.00 |
| A16-10037 | PMM | 05.2 | CPK7716235 | CG 00 01 | C | 2015-07-31 | 2016-01-06 | C | 2021-10-23 | Y | 1616.50 | 1065.57 | 550.93 | 0.00 | 0.00 |
| A16-10038 | PMM | 19.4 | CAP5167173 | CA 00 01 | C | 2015-12-11 | 2016-01-07 | C | 2019-05-21 | Y | 1196.33 | 0.00 | 1196.33 | 0.00 | 0.00 |
| A16-10042 | PMC | 05.1 | CPK1750412 | CP 00 10 | C | 2015-11-27 | 2016-01-07 | C | 2018-01-02 | Y | 790.38 | 0.00 | 790.38 | 0.00 | 0.00 |
| A16-10044 | PMC | 05.2 | CPK8712531 | CG 00 01 | C | 2016-01-03 | 2016-01-07 | C | 2020-04-16 | Y | 89992.03 | 70789.08 | 19202.95 | 0.00 | 0.00 |
| A16-10047 | PMM | 05.2 | CPK5551151 | CG 00 01 | C | 2015-12-01 | 2016-01-07 | C | 2021-11-16 | Y | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| A16-10049 | PMM | 19.4 | CAP1144444 | CA 00 01 | C | 2016-01-01 | 2016-01-08 | C | 2017-04-12 | Y | 29176.52 | 27580.59 | 1595.93 | 0.00 | 0.00 |
| A16-10050 | PMC | 19.4 | CAP4476011 | CA 00 01 | C | 2015-12-03 | 2016-01-08 | C | 2020-06-01 | Y | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| A16-10054 | PMM | 17.1 | CGL2728852 | CG 00 01 | C | 2015-03-26 | 2016-01-08 | C | 2017-08-14 | Y | 119829.92 | 89499.47 | 30330.45 | 0.00 | 0.00 |
| A16-10056 | PMC | 17.2 | CMG5456358 | CG 00 02 | C | 2015-05-08 | 2016-01-08 | C | 2021-05-09 | Y | 39188.57 | 31514.96 | 7673.61 | 0.00 | 0.00 |
| A16-10060 | PMM | 19.4 | CAP6769969 | CA 00 01 | C | 2015-12-23 | 2016-01-09 | C | 2019-08-31 | Y | 1237.57 | 1172.56 | 65.01 | 0.00 | 0.00 |
| A16-10061 | PMM | 05.1 | CPK6907173 | CP 00 10 | C | 2016-01-04 | 2016-01-09 | C | 2017-06-14 | Y | 8760.75 | 7940.33 | 820.42 | 1899.56 | 0.00 |
| A16-10064 | PMC | 05.2 | CPK5862894 | CG 00 01 | C | 2015-11-15 | 2016-01-09 | C | 2021-02-10 | Y | 4853.84 | 4130.46 | 723.38 | 0.00 | 0.00 |
| A16-10068 | PMM | 05.2 | CPK4309045 | CG 00 01 | C | 2016-01-07 | 2016-01-09 | C | 2023-02-06 | Y | 8686.19 | 5680.41 | 3005.78 | 0.00 | 0.00 |
| A16-10072 | PMC | 17.1 | CGL8738330 | CG 00 01 | C | 2014-09-05 | 2016-01-09 | C | 2022-05-01 | Y | 36234.51 | 25904.30 | 10330.21 | 0.00 | 0.00 |
| A16-10074 | PMM | 17.1 | CGL2957033 | CG 00 01 | C | 2015-09-03 | 2016-01-12 | C | 2016-08-29 | Y | 25300.98 | 20809.30 | 4491.68 | 0.00 | 0.00 |
| A16-10075 | PMM | 17.2 | CMG5855015 | CG 00 02 | C | 2015-11-06 | 2016-01-12 | C | 2017-03-25 | Y | 41900.36 | 31390.65 | 10509.71 | 0.00 | 0.00 |
| A16-10077 | PMC | 05.2 | CPK4181188 | CG 00 01 | C | 2015-12-26 | 2016-01-13 | C | 2023-03-31 | Y | 7712.21 | 5648.62 | 2063.59 | 0.00 | 0.00 |
| A16-10081 | PMC | 17.1 | CGL8120701 | CG 00 01 | C | 2013-06-16 | 2016-01-15 | C | 2023-11-29 | Y | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| A16-10083 | PMM | 17.2 | CMG3596681 | CG 00 02 | C | 2014-10-26 | 2016-01-15 | C | 2018-08-19 | Y | 22140.14 | 16216.59 | 5923.55 | 0.00 | 0.00 |
| A16-10087 | PMM | 19.4 | CAP8306859 | CA 00 01 | C | 2015-12-05 | 2016-01-16 | C | 2017-05-16 | Y | 17952.28 | 17150.73 | 801.55 | 0.00 | 0.00 |
| A16-10088 | PMM | 05.1 | CPK5510642 | CP 00 10 | C | 2016-01-14 | 2016-01-16 | C | 2017-10-31 | Y | 11326.11 | 10715.22 | 610.89 | 0.00 | 0.00 |
| A16-10092 | PMM | 17.1 | CGL4729567 | CG 00 01 | C | 2016-01-02 | 2016-01-19 | C | 2024-04-30 | Y | 2195.82 | 1650.56 | 716.03 | 0.00 | 0.00 |
| A16-10095 | PMC | 19.4 | CAP7506060 | CA 00 01 | C | 2016-01-09 | 2016-01-20 | C | 2018-11-28 | Y | 11523.21 | 11026.40 | 496.81 | 0.00 | 0.00 |
| A16-10097 | PMM | 05.2 | CPK9174663 | CG 00 01 | C | 2015-07-07 | 2016-01-20 | C | 2020-02-12 | Y | 19628.96 | 16194.83 | 3434.13 | 0.00 | 0.00 |
| A16-10101 | PMM | 19.4 | CAP8913516 | CA 00 01 | C | 2015-12-29 | 2016-01-21 | C | 2019-08-24 | Y | 8239.57 | 7437.21 | 802.36 | 0.00 | 0.00 |
| A16-10102 | PMC | 17.1 | CGL9468401 | CG 00 01 | C | 2015-01-06 | 2016-01-21 | C | 2019-04-14 | Y | 428.58 | 0.00 | 428.58 | 0.00 | 0.00 |
| A16-10103 | PMM | 05.1 | CPK6097350 | CP 00 10 | C | 2016-01-21 | 2016-01-22 | C | 2018-05-12 | Y | 2332.17 | 2265.61 | 66.56 | 0.00 | 0.00 |
| A16-10107 | PMC | 05.2 | CPK1830864 | CG 00 01 | C | 2015-08-09 | 2016-01-22 | C | 2020-02-13 | Y | 11476.39 | 7787.76 | 3688.63 | 0.00 | 0.00 |
| A16-10108 | PMC | 19.4 | CAP3149830 | CA 00 01 | C | 2016-01-09 | 2016-01-23 | C | 2017-12-13 | Y | 78087.87 | 76484.27 | 1603.60 | 0.00 | 0.00 |
| A16-10110 | PMC | 05.2 | CPK2160402 | CG 00 01 | C | 2015-11-03 | 2016-01-23 | C | 2017-07-19 | Y | 4078.16 | 3725.35 | 352.81 | 0.00 | 0.00 |
| A16-10113 | PMM | 05.2 | CPK4102268 | CG 00 01 | C | 2015-09-12 | 2016-01-23 | C | 2017-03-16 | Y | 1037.36 | 0.00 | 1037.36 | 0.00 | 0.00 |
| A16-10117 | PMC | 19.4 | CAP8076258 | CA 00 01 | C | 2015-10-26 | 2016-01-25 | C | 2017-05-10 | Y | 46209.78 | 43051.28 | 3158.50 | 0.00 | 0.00 |
| A16-10119 | PMM | 05.1 | CPK5853202 | CP 00 10 | C | 2016-01-21 | 2016-01-25 | C | 2018-06-21 | Y | 1497.72 | 1423.54 | 74.18 | 412.37 | 0.00 |
| A16-10121 | PMM | 17.1 | CGL1505979 | CG 00 01 | C | 2013-11-26 | 2016-01-25 | C | 2017-11-02 | Y | 25476.14 | 16777.30 | 8698.84 | 0.00 | 0.00 |
| A16-10123 | PMM | 05.1 | CPK2519701 | CP 00 10 | C | 2016-01-15 | 2016-01-26 | C | 2019-01-09 | Y | 30660.69 | 28095.76 | 2564.93 | 0.00 | 0.00 |
| A16-10125 | PMM | 05.1 | CPK3536560 | CP 00 10 | C | 2016-01-12 | 2016-01-26 | C | 2016-07-03 | Y | 1414.09 | 1312.36 | 101.73 | 0.00 | 0.00 |
| A16-10127 | PMC | 19.4 | CAP5483334 | CA 00 01 | C | 2016-01-24 | 2016-01-27 | C | 2017-03-31 | Y | 45771.35 | 40819.31 | 4952.04 | 0.00 | 0.00 |
| A16-10130 | PMM | 05.2 | CPK6729050 | CG 00 01 | C | 2016-01-23 | 2016-01-27 | C | 2022-05-13 | Y | 25711.25 | 21504.55 | 4206.70 | 0.00 | 0.00 |
| A16-10133 | PMC | 19.4 | CAP8170203 | CA 00 01 | C | 2015-12-28 | 2016-01-28 | C | 2018-09-24 | Y | 921.36 | 0.00 | 921.36 | 0.00 | 0.00 |
| A16-10137 | PMM | 05.1 | CPK5407640 | CP 00 10 | C | 2016-01-03 | 2016-01-28 | C | 2018-01-19 | Y | 3431.45 | 3288.69 | 142.76 | 703.50 | 0.00 |
| A16-10138 | PMC | 05.1 | CPK9650884 | CP 00 10 | C | 2016-01-20 | 2016-01-28 | C | 2016-11-01 | Y | 17004.09 | 15412.52 | 1591.57 | 0.00 | 0.00 |
| A16-10142 | PMM | 17.2 | CMG7989372 | CG 00 02 | C | 2014-08-31 | 2016-01-28 | C | 2019-01-03 | Y | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| A16-10143 | PMM | 19.4 | CAP4770332 | CA 00 01 | C | 2015-11-08 | 2016-01-29 | C | 2018-04-04 | Y | 4310.79 | 3878.55 | 432.24 | 0.00 | 0.00 |
| A16-10145 | PMC | 17.1 | CGL9743306 | CG 00 01 | C | 2015-03-05 | 2016-01-29 | C | 2016-07-23 | Y | 6522.79 | 5378.96 | 1143.83 | 0.00 | 0.00 |
| A16-10147 | PMC | 05.1 | CPK9790719 | CP 00 10 | C | 2016-01-08 | 2016-01-30 | C | 2016-09-25 | Y | 8160.88 | 7226.40 | 934.48 | 0.00 | 0.00 |
| A16-10149 | PMC | 05.1 | CPK1032120 | CP 00 10 | C | 2016-01-16 | 2016-01-30 | C | 2016-10-17 | Y | 11069.96 | 9752.47 | 1317.49 | 0.00 | 0.00 |

… (8,090 more rows and more columns in the original file)

## 07\_Trial\_CompTrack\_WC\_20251231.csv

[Open the file](inputs/07_Trial_CompTrack_WC_20251231.csv) · CSV table, 128 KB

| ct\_claim | juris | loss\_dt | rpt\_dt | status | paid\_ind | paid\_med | exp\_legal | exp\_medcc | exp\_admin | case\_ind | case\_med | case\_exp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KIC-19-00002 | IN | 2019-04-01 | 2019-04-04 | C | 2890.70 | 3131.59 | 913.88 | 142.84 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00004 | IL | 2019-04-01 | 2019-04-06 | C | 198557.22 | 215103.65 | 28292.25 | 13644.55 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00005 | WI | 2019-04-04 | 2019-04-13 | C | 5924.99 | 6418.74 | 0.00 | 355.02 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00006 | WI | 2019-04-04 | 2019-04-20 | C | 0.00 | 2677.74 | 0.00 | 172.89 | 1640.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00007 | IL | 2019-04-18 | 2019-04-21 | C | 35318.21 | 38261.40 | 0.00 | 1319.09 | 2540.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00009 | MO | 2019-04-16 | 2019-04-22 | C | 2893.61 | 3134.74 | 787.71 | 156.91 | 1640.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00011 | MO | 2019-04-04 | 2019-04-23 | C | 60071.85 | 65077.84 | 3881.12 | 2176.48 | 2540.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00012 | WI | 2019-04-23 | 2019-04-25 | C | 18767.91 | 20331.90 | 2914.95 | 1292.73 | 4280.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00013 | MO | 2019-04-23 | 2019-04-26 | C | 7007.59 | 7591.56 | 557.05 | 244.05 | 3350.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00015 | WI | 2019-04-27 | 2019-04-27 | C | 82980.03 | 89895.04 | 17874.22 | 4867.72 | 1640.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00017 | IA | 2019-04-25 | 2019-04-28 | C | 0.00 | 3197.03 | 0.00 | 134.21 | 1640.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00018 | IL | 2019-04-15 | 2019-04-29 | C | 5199.48 | 5632.77 | 0.00 | 189.43 | 4340.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00019 | MO | 2019-04-26 | 2019-04-30 | C | 36156.00 | 39168.99 | 0.00 | 2639.40 | 2540.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00021 | IL | 2019-04-01 | 2019-05-01 | C | 0.00 | 922.72 | 0.00 | 32.64 | 385.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00023 | MO | 2019-04-22 | 2019-05-03 | C | 35001.62 | 37918.42 | 0.00 | 2619.67 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00024 | MO | 2019-04-01 | 2019-05-03 | C | 3636.67 | 3939.73 | 0.00 | 269.87 | 5150.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00025 | IL | 2019-04-17 | 2019-05-05 | C | 3638.45 | 3941.65 | 575.70 | 121.80 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00027 | IA | 2019-04-19 | 2019-05-07 | C | 14592.39 | 15808.43 | 0.00 | 872.66 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00028 | IN | 2019-04-24 | 2019-05-12 | C | 35240.56 | 38177.28 | 0.00 | 1936.31 | 3380.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00029 | IA | 2019-05-01 | 2019-05-13 | C | 20442.99 | 22146.57 | 5397.97 | 832.90 | 1640.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00030 | IN | 2019-05-12 | 2019-05-13 | C | 0.00 | 2616.43 | 0.00 | 102.59 | 385.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00031 | IL | 2019-05-14 | 2019-05-14 | C | 16052.00 | 17389.67 | 0.00 | 1150.85 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00032 | IL | 2019-05-10 | 2019-05-17 | C | 102233.49 | 110752.95 | 12097.20 | 5905.96 | 2540.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00033 | IA | 2019-05-13 | 2019-05-18 | C | 9598.59 | 10398.48 | 0.00 | 638.53 | 1640.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00034 | IL | 2019-05-18 | 2019-05-20 | C | 0.00 | 3040.68 | 0.00 | 169.39 | 1640.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00036 | MO | 2019-05-19 | 2019-05-22 | C | 47633.55 | 51603.01 | 0.00 | 1876.38 | 1640.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00037 | IL | 2019-05-18 | 2019-05-23 | C | 2547.01 | 2759.26 | 350.70 | 129.54 | 3350.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00038 | IN | 2019-04-18 | 2019-05-25 | C | 0.00 | 2549.21 | 0.00 | 177.99 | 1640.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00039 | IL | 2019-05-02 | 2019-05-26 | C | 76970.22 | 83384.41 | 11485.77 | 4433.58 | 3440.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00040 | WI | 2019-05-27 | 2019-05-28 | C | 2967.97 | 3215.30 | 0.00 | 157.56 | 1640.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00041 | WI | 2019-05-11 | 2019-05-30 | C | 9360.49 | 10140.53 | 1355.26 | 368.04 | 3350.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00043 | IL | 2019-05-25 | 2019-05-30 | C | 3646.30 | 3950.15 | 0.00 | 233.26 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00044 | IL | 2019-04-23 | 2019-05-30 | C | 3147.17 | 3409.43 | 0.00 | 183.22 | 3440.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00045 | IL | 2019-05-27 | 2019-05-31 | C | 2970.12 | 3217.63 | 722.16 | 219.06 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00047 | IL | 2019-05-30 | 2019-06-01 | C | 35179.74 | 38111.39 | 7135.26 | 1585.38 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00049 | MO | 2019-06-01 | 2019-06-07 | C | 11034.31 | 11953.84 | 0.00 | 746.70 | 4250.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00051 | IL | 2019-06-08 | 2019-06-08 | C | 3142.26 | 3404.12 | 0.00 | 125.62 | 2540.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00053 | IL | 2019-06-03 | 2019-06-08 | C | 1899.99 | 2058.33 | 0.00 | 122.21 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00055 | IN | 2019-06-04 | 2019-06-08 | C | 3772.72 | 4087.11 | 1050.31 | 243.19 | 3350.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00056 | IL | 2019-05-30 | 2019-06-09 | O | 10143.77 | 10989.08 | 3343.65 | 644.80 | 4340.00 | 2275.00 | 2475.00 | 750.00 |
| KIC-19-00057 | MO | 2019-06-11 | 2019-06-13 | C | 3914.01 | 4240.18 | 0.00 | 177.76 | 3350.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00058 | MO | 2019-06-12 | 2019-06-14 | C | 15456.73 | 16744.79 | 0.00 | 860.77 | 1640.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00059 | IL | 2019-06-14 | 2019-06-14 | C | 13673.75 | 14813.23 | 899.79 | 614.94 | 1640.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00060 | IL | 2019-05-23 | 2019-06-15 | C | 12180.78 | 13195.84 | 985.75 | 890.69 | 1640.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00061 | IL | 2019-05-11 | 2019-06-21 | C | 53500.95 | 57959.37 | 16047.09 | 3623.04 | 3380.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00062 | IN | 2019-06-06 | 2019-06-26 | C | 17023.81 | 18442.46 | 0.00 | 792.05 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00064 | WI | 2019-06-27 | 2019-06-27 | C | 9037.04 | 9790.13 | 1148.46 | 349.82 | 3350.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00065 | IL | 2019-05-06 | 2019-07-02 | C | 10556.74 | 11436.47 | 1665.82 | 534.79 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00066 | IA | 2019-06-25 | 2019-07-03 | C | 3868.21 | 4190.56 | 786.03 | 147.95 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00067 | IL | 2019-06-25 | 2019-07-04 | C | 9379.27 | 10160.88 | 2788.85 | 531.02 | 3350.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00068 | MO | 2019-06-23 | 2019-07-04 | C | 8211.55 | 8895.84 | 1345.22 | 584.08 | 4340.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00069 | IN | 2019-06-22 | 2019-07-06 | C | 11566.13 | 12529.97 | 2731.61 | 634.42 | 5150.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00071 | IN | 2019-07-11 | 2019-07-13 | C | 13651.96 | 14789.63 | 1065.07 | 662.17 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00072 | IL | 2019-07-11 | 2019-07-14 | C | 27694.80 | 30002.70 | 7645.88 | 1856.78 | 3380.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00073 | WI | 2019-06-15 | 2019-07-15 | C | 0.00 | 1146.30 | 0.00 | 79.04 | 385.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00074 | IL | 2019-07-12 | 2019-07-18 | C | 12288.89 | 13312.96 | 0.00 | 579.72 | 2480.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00076 | IA | 2019-06-15 | 2019-07-19 | C | 22176.30 | 24024.33 | 0.00 | 965.31 | 6050.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00078 | IL | 2019-06-20 | 2019-07-19 | C | 4555.03 | 4934.62 | 0.00 | 318.18 | 6050.00 | 0.00 | 0.00 | 0.00 |
| KIC-19-00080 | IN | 2019-07-03 | 2019-07-19 | C | 0.00 | 1443.46 | 0.00 | 90.30 | 385.00 | 0.00 | 0.00 | 0.00 |

… (1,341 more rows in the original file)

## 08\_Trial\_MDW\_ClaimsMart\_20251231.csv

[Open the file](inputs/08_Trial_MDW_ClaimsMart_20251231.csv) · CSV table, 629 KB

| claim\_no | load\_src | co\_cd | asl | acc\_yr | rpt\_dt | status | paid\_loss | paid\_dcc | case\_loss | case\_dcc |
|---|---|---|---|---|---|---|---|---|---|---|
| A16-10002 | CNV | PMM | 19.4 | 2016 | 2016-01-01 | C | 21416.73 | 1299.53 | 0.00 | 0.00 |
| A16-10006 | CNV | PMM | 05.2 | 2016 | 2016-01-01 | C | 9682.73 | 1093.12 | 0.00 | 0.00 |
| A16-10009 | CNV | PMM | 19.4 | 2016 | 2016-01-02 | C | 5756.89 | 733.51 | 0.00 | 0.00 |
| A16-10013 | CNV | PMM | 19.4 | 2016 | 2016-01-02 | C | 15484.08 | 1528.20 | 0.00 | 0.00 |
| A16-10015 | CNV | PMM | 05.1 | 2016 | 2016-01-02 | C | 5296.70 | 301.57 | 0.00 | 0.00 |
| A16-10019 | CNV | PMC | 19.4 | 2016 | 2016-01-04 | C | 3371.87 | 470.18 | 0.00 | 0.00 |
| A16-10022 | CNV | PMM | 05.1 | 2016 | 2016-01-04 | C | 66990.94 | 5674.53 | 0.00 | 0.00 |
| A16-10026 | CNV | PMC | 05.2 | 2016 | 2016-01-04 | C | 4307.24 | 532.44 | 0.00 | 0.00 |
| A16-10028 | CNV | PMC | 17.1 | 2016 | 2016-01-04 | C | 87462.53 | 16031.92 | 0.00 | 0.00 |
| A16-10029 | CNV | PMM | 17.1 | 2016 | 2016-01-04 | C | 52413.42 | 18879.49 | 0.00 | 0.00 |
| A16-10032 | CNV | PMC | 19.4 | 2016 | 2016-01-05 | C | 37444.35 | 3340.13 | 0.00 | 0.00 |
| A16-10034 | CNV | PMM | 05.1 | 2016 | 2016-01-05 | C | 0.00 | 0.00 | 0.00 | 0.00 |
| A16-10036 | CNV | PMC | 17.1 | 2016 | 2016-01-05 | C | 20574.28 | 4051.01 | 0.00 | 0.00 |
| A16-10037 | CNV | PMM | 05.2 | 2016 | 2016-01-06 | C | 1065.57 | 550.93 | 0.00 | 0.00 |
| A16-10038 | CNV | PMM | 19.4 | 2016 | 2016-01-07 | C | 0.00 | 1196.33 | 0.00 | 0.00 |
| A16-10042 | CNV | PMC | 05.1 | 2016 | 2016-01-07 | C | 0.00 | 790.38 | 0.00 | 0.00 |
| A16-10044 | CNV | PMC | 05.2 | 2016 | 2016-01-07 | C | 70789.08 | 19202.95 | 0.00 | 0.00 |
| A16-10047 | CNV | PMM | 05.2 | 2016 | 2016-01-07 | C | 0.00 | 0.00 | 0.00 | 0.00 |
| A16-10049 | CNV | PMM | 19.4 | 2016 | 2016-01-08 | C | 27580.59 | 1595.93 | 0.00 | 0.00 |
| A16-10050 | CNV | PMC | 19.4 | 2016 | 2016-01-08 | C | 0.00 | 0.00 | 0.00 | 0.00 |
| A16-10054 | CNV | PMM | 17.1 | 2016 | 2016-01-08 | C | 89499.47 | 30330.45 | 0.00 | 0.00 |
| A16-10056 | CNV | PMC | 17.2 | 2016 | 2016-01-08 | C | 31514.96 | 7673.61 | 0.00 | 0.00 |
| A16-10060 | CNV | PMM | 19.4 | 2016 | 2016-01-09 | C | 1172.56 | 65.01 | 0.00 | 0.00 |
| A16-10061 | CNV | PMM | 05.1 | 2016 | 2016-01-09 | C | 6040.77 | 820.42 | 0.00 | 0.00 |
| A16-10064 | CNV | PMC | 05.2 | 2016 | 2016-01-09 | C | 4130.46 | 723.38 | 0.00 | 0.00 |
| A16-10068 | CNV | PMM | 05.2 | 2016 | 2016-01-09 | C | 5680.41 | 3005.78 | 0.00 | 0.00 |
| A16-10072 | CNV | PMC | 17.1 | 2016 | 2016-01-09 | C | 25904.30 | 10330.21 | 0.00 | 0.00 |
| A16-10074 | CNV | PMM | 17.1 | 2016 | 2016-01-12 | C | 20809.30 | 4491.68 | 0.00 | 0.00 |
| A16-10075 | CNV | PMM | 17.2 | 2016 | 2016-01-12 | C | 31390.65 | 10509.71 | 0.00 | 0.00 |
| A16-10077 | CNV | PMC | 05.2 | 2016 | 2016-01-13 | C | 5648.62 | 2063.59 | 0.00 | 0.00 |
| A16-10081 | CNV | PMC | 17.1 | 2016 | 2016-01-15 | C | 0.00 | 0.00 | 0.00 | 0.00 |
| A16-10083 | CNV | PMM | 17.2 | 2016 | 2016-01-15 | C | 16216.59 | 5923.55 | 0.00 | 0.00 |
| A16-10087 | CNV | PMM | 19.4 | 2016 | 2016-01-16 | C | 17150.73 | 801.55 | 0.00 | 0.00 |
| A16-10088 | CNV | PMM | 05.1 | 2016 | 2016-01-16 | C | 10715.22 | 610.89 | 0.00 | 0.00 |
| A16-10092 | CNV | PMM | 17.1 | 2016 | 2016-01-19 | C | 1650.56 | 716.03 | 0.00 | 0.00 |
| A16-10095 | CNV | PMC | 19.4 | 2016 | 2016-01-20 | C | 11026.40 | 496.81 | 0.00 | 0.00 |
| A16-10097 | CNV | PMM | 05.2 | 2016 | 2016-01-20 | C | 16194.83 | 3434.13 | 0.00 | 0.00 |
| A16-10101 | CNV | PMM | 19.4 | 2016 | 2016-01-21 | C | 7437.21 | 802.36 | 0.00 | 0.00 |
| A16-10102 | CNV | PMC | 17.1 | 2016 | 2016-01-21 | C | 0.00 | 428.58 | 0.00 | 0.00 |
| A16-10103 | CNV | PMM | 05.1 | 2016 | 2016-01-22 | C | 2265.61 | 66.56 | 0.00 | 0.00 |
| A16-10107 | CNV | PMC | 05.2 | 2016 | 2016-01-22 | C | 7787.76 | 3688.63 | 0.00 | 0.00 |
| A16-10108 | CNV | PMC | 19.4 | 2016 | 2016-01-23 | C | 76484.27 | 1603.60 | 0.00 | 0.00 |
| A16-10110 | CNV | PMC | 05.2 | 2016 | 2016-01-23 | C | 3725.35 | 352.81 | 0.00 | 0.00 |
| A16-10113 | CNV | PMM | 05.2 | 2016 | 2016-01-23 | C | 0.00 | 1037.36 | 0.00 | 0.00 |
| A16-10117 | CNV | PMC | 19.4 | 2016 | 2016-01-25 | C | 43051.28 | 3158.50 | 0.00 | 0.00 |
| A16-10119 | CNV | PMM | 05.1 | 2016 | 2016-01-25 | C | 1011.17 | 74.18 | 0.00 | 0.00 |
| A16-10121 | CNV | PMM | 17.1 | 2016 | 2016-01-25 | C | 16777.30 | 8698.84 | 0.00 | 0.00 |
| A16-10123 | CNV | PMM | 05.1 | 2016 | 2016-01-26 | C | 28095.76 | 2564.93 | 0.00 | 0.00 |
| A16-10125 | CNV | PMM | 05.1 | 2016 | 2016-01-26 | C | 1312.36 | 101.73 | 0.00 | 0.00 |
| A16-10127 | CNV | PMC | 19.4 | 2016 | 2016-01-27 | C | 40819.31 | 4952.04 | 0.00 | 0.00 |
| A16-10130 | CNV | PMM | 05.2 | 2016 | 2016-01-27 | C | 21504.55 | 4206.70 | 0.00 | 0.00 |
| A16-10133 | CNV | PMC | 19.4 | 2016 | 2016-01-28 | C | 0.00 | 921.36 | 0.00 | 0.00 |
| A16-10137 | CNV | PMM | 05.1 | 2016 | 2016-01-28 | C | 2585.19 | 142.76 | 0.00 | 0.00 |
| A16-10138 | CNV | PMC | 05.1 | 2016 | 2016-01-28 | C | 15412.52 | 1591.57 | 0.00 | 0.00 |
| A16-10142 | CNV | PMM | 17.2 | 2016 | 2016-01-28 | C | 0.00 | 0.00 | 0.00 | 0.00 |
| A16-10143 | CNV | PMM | 19.4 | 2016 | 2016-01-29 | C | 3878.55 | 432.24 | 0.00 | 0.00 |
| A16-10145 | CNV | PMC | 17.1 | 2016 | 2016-01-29 | C | 5378.96 | 1143.83 | 0.00 | 0.00 |
| A16-10147 | CNV | PMC | 05.1 | 2016 | 2016-01-30 | C | 7226.40 | 934.48 | 0.00 | 0.00 |
| A16-10149 | CNV | PMC | 05.1 | 2016 | 2016-01-30 | C | 9752.47 | 1317.49 | 0.00 | 0.00 |

… (9,441 more rows in the original file)

## 09\_Trial\_BillPoint\_OpenItems\_20251231.csv

[Open the file](inputs/09_Trial_BillPoint_OpenItems_20251231.csv) · CSV table, 170 KB

| policy\_no | eff\_dt | pay\_plan | inst\_no | inst\_due\_dt | inst\_amt | open\_bal | last\_inv\_dt | reinv\_cnt | age\_days | age\_bucket |
|---|---|---|---|---|---|---|---|---|---|---|
| CAP5721109 | 2025-07-31 | 2 | 1 | 2025-07-31 | 6130.54 | 6130.54 | 2025-12-21 | 3 | 10 | 0-30 |
| CAP5721109 | 2025-07-31 | 2 | 2 | 2026-01-31 | 6130.54 | 6130.54 |   | 0 | 0 | NOT DUE |
| CAP6419331 | 2025-06-26 | 4 | 4 | 2026-03-26 | 2287.85 | 2287.85 |   | 0 | 0 | NOT DUE |
| CAP1308247 | 2025-03-18 | 10 | 10 | 2025-12-18 | 1472.20 | 1472.20 | 2025-11-28 | 0 | 33 | 31-60 |
| CPK9734533 | 2025-07-04 | 2 | 1 | 2025-07-04 | 3383.74 | 3383.74 | 2025-11-12 | 4 | 49 | 31-60 |
| CPK9734533 | 2025-07-04 | 2 | 2 | 2026-01-04 | 3383.74 | 3383.74 | 2025-12-15 | 0 | 0 | NOT DUE |
| CGL9125041 | 2025-06-22 | 4 | 4 | 2026-03-22 | 2626.49 | 2626.49 |   | 0 | 0 | NOT DUE |
| CPK7664263 | 2025-12-05 | 4 | 2 | 2026-03-05 | 2618.27 | 2618.27 |   | 0 | 0 | NOT DUE |
| CPK7664263 | 2025-12-05 | 4 | 3 | 2026-06-05 | 2618.27 | 2618.27 |   | 0 | 0 | NOT DUE |
| CPK7664263 | 2025-12-05 | 4 | 4 | 2026-09-05 | 2618.27 | 2618.27 |   | 0 | 0 | NOT DUE |
| CMG3510151 | 2025-06-22 | 4 | 4 | 2026-03-22 | 1542.75 | 1542.75 |   | 0 | 0 | NOT DUE |
| ATCPK1170612 | 2025-11-21 | 10 | 3 | 2026-01-21 | 3720.24 | 3720.24 |   | 0 | 0 | NOT DUE |
| ATCPK1170612 | 2025-11-21 | 10 | 4 | 2026-02-21 | 3720.24 | 3720.24 |   | 0 | 0 | NOT DUE |
| ATCPK1170612 | 2025-11-21 | 10 | 5 | 2026-03-21 | 3720.24 | 3720.24 |   | 0 | 0 | NOT DUE |
| ATCPK1170612 | 2025-11-21 | 10 | 6 | 2026-04-21 | 3720.24 | 3720.24 |   | 0 | 0 | NOT DUE |
| ATCPK1170612 | 2025-11-21 | 10 | 7 | 2026-05-21 | 3720.24 | 3720.24 |   | 0 | 0 | NOT DUE |
| ATCPK1170612 | 2025-11-21 | 10 | 8 | 2026-06-21 | 3720.24 | 3720.24 |   | 0 | 0 | NOT DUE |
| ATCPK1170612 | 2025-11-21 | 10 | 9 | 2026-07-21 | 3720.24 | 3720.24 |   | 0 | 0 | NOT DUE |
| ATCPK1170612 | 2025-11-21 | 10 | 10 | 2026-08-21 | 3720.24 | 3720.24 |   | 0 | 0 | NOT DUE |
| CAP3305920 | 2025-09-09 | 4 | 3 | 2026-03-09 | 9372.50 | 9372.50 |   | 0 | 0 | NOT DUE |
| CAP3305920 | 2025-09-09 | 4 | 4 | 2026-06-09 | 9372.50 | 9372.50 |   | 0 | 0 | NOT DUE |
| CAP3512486 | 2025-05-10 | 4 | 4 | 2026-02-10 | 35652.44 | 35652.44 |   | 0 | 0 | NOT DUE |
| CAP5277260 | 2025-05-25 | 4 | 4 | 2026-02-25 | 23651.66 | 23651.66 |   | 0 | 0 | NOT DUE |
| CAP6125704 | 2025-08-15 | 2 | 2 | 2026-02-15 | 25912.86 | 25912.86 |   | 0 | 0 | NOT DUE |
| CAP5328701 | 2025-10-09 | 10 | 3 | 2025-12-09 | 5542.72 | 5542.72 | 2025-11-19 | 0 | 42 | 31-60 |
| CAP5328701 | 2025-10-09 | 10 | 4 | 2026-01-09 | 5542.72 | 5542.72 | 2025-12-20 | 0 | 0 | NOT DUE |
| CAP5328701 | 2025-10-09 | 10 | 5 | 2026-02-09 | 5542.72 | 5542.72 |   | 0 | 0 | NOT DUE |
| CAP5328701 | 2025-10-09 | 10 | 6 | 2026-03-09 | 5542.72 | 5542.72 |   | 0 | 0 | NOT DUE |
| CAP5328701 | 2025-10-09 | 10 | 7 | 2026-04-09 | 5542.72 | 5542.72 |   | 0 | 0 | NOT DUE |
| CAP5328701 | 2025-10-09 | 10 | 8 | 2026-05-09 | 5542.72 | 5542.72 |   | 0 | 0 | NOT DUE |
| CAP5328701 | 2025-10-09 | 10 | 9 | 2026-06-09 | 5542.72 | 5542.72 |   | 0 | 0 | NOT DUE |
| CAP5328701 | 2025-10-09 | 10 | 10 | 2026-07-09 | 5542.72 | 5542.72 |   | 0 | 0 | NOT DUE |
| CAP4861503 | 2025-04-18 | 2 | 2 | 2025-10-18 | 64408.65 | 64408.65 | 2025-11-21 | 1 | 40 | 31-60 |
| CAP4122174 | 2025-08-17 | 4 | 3 | 2026-02-17 | 2221.11 | 2221.11 |   | 0 | 0 | NOT DUE |
| CAP4122174 | 2025-08-17 | 4 | 4 | 2026-05-17 | 2221.11 | 2221.11 |   | 0 | 0 | NOT DUE |
| CMG4020507 | 2025-02-05 | 10 | 10 | 2025-11-05 | 2541.30 | 1764.45 | 2025-11-02 | 0 | 59 | 31-60 |
| CGL1045384 | 2025-08-31 | 10 | 6 | 2026-01-31 | 1590.27 | 1590.27 |   | 0 | 0 | NOT DUE |
| CGL1045384 | 2025-08-31 | 10 | 7 | 2026-02-28 | 1590.27 | 1590.27 |   | 0 | 0 | NOT DUE |
| CGL1045384 | 2025-08-31 | 10 | 8 | 2026-03-31 | 1590.27 | 1590.27 |   | 0 | 0 | NOT DUE |
| CGL1045384 | 2025-08-31 | 10 | 9 | 2026-04-30 | 1590.27 | 1590.27 |   | 0 | 0 | NOT DUE |
| CGL1045384 | 2025-08-31 | 10 | 10 | 2026-05-31 | 1590.27 | 1590.27 |   | 0 | 0 | NOT DUE |
| CAP1323735 | 2025-07-17 | 4 | 2 | 2025-10-17 | 1040.67 | 1040.67 | 2025-12-03 | 1 | 28 | 0-30 |
| CAP1323735 | 2025-07-17 | 4 | 3 | 2026-01-17 | 1040.67 | 1040.67 | 2025-12-28 | 0 | 0 | NOT DUE |
| CAP1323735 | 2025-07-17 | 4 | 4 | 2026-04-17 | 1040.67 | 1040.67 |   | 0 | 0 | NOT DUE |
| CMG3958544 | 2025-02-07 | 4 | 2 | 2025-05-07 | 6534.46 | 6534.46 | 2025-11-28 | 4 | 33 | 31-60 |
| CMG3958544 | 2025-02-07 | 4 | 3 | 2025-08-07 | 6534.46 | 6534.46 | 2025-11-03 | 3 | 58 | 31-60 |
| CMG3958544 | 2025-02-07 | 4 | 4 | 2025-11-07 | 6534.46 | 6534.46 | 2025-11-05 | 0 | 56 | 31-60 |
| CPK3149974 | 2025-02-27 | 4 | 4 | 2025-11-27 | 680.98 | 434.75 | 2025-11-07 | 0 | 54 | 31-60 |
| CMG1773479 | 2025-04-26 | 4 | 4 | 2026-01-26 | 7136.21 | 7136.21 |   | 0 | 0 | NOT DUE |
| CMG6451769 | 2025-07-21 | 4 | 3 | 2026-01-21 | 8965.79 | 8965.79 |   | 0 | 0 | NOT DUE |
| CMG6451769 | 2025-07-21 | 4 | 4 | 2026-04-21 | 8965.79 | 8965.79 |   | 0 | 0 | NOT DUE |
| CPK8942363 | 2025-10-29 | 10 | 4 | 2026-01-29 | 729.86 | 729.86 |   | 0 | 0 | NOT DUE |
| CPK8942363 | 2025-10-29 | 10 | 5 | 2026-02-28 | 729.86 | 729.86 |   | 0 | 0 | NOT DUE |
| CPK8942363 | 2025-10-29 | 10 | 6 | 2026-03-29 | 729.86 | 729.86 |   | 0 | 0 | NOT DUE |
| CPK8942363 | 2025-10-29 | 10 | 7 | 2026-04-29 | 729.86 | 729.86 |   | 0 | 0 | NOT DUE |
| CPK8942363 | 2025-10-29 | 10 | 8 | 2026-05-29 | 729.86 | 729.86 |   | 0 | 0 | NOT DUE |
| CPK8942363 | 2025-10-29 | 10 | 9 | 2026-06-29 | 729.86 | 729.86 |   | 0 | 0 | NOT DUE |
| CPK8942363 | 2025-10-29 | 10 | 10 | 2026-07-29 | 729.86 | 729.86 |   | 0 | 0 | NOT DUE |
| CGL9630474 | 2025-06-10 | 10 | 8 | 2026-01-10 | 2811.03 | 2811.03 | 2025-12-21 | 0 | 0 | NOT DUE |

… (2,450 more rows in the original file)

## 10\_PMIG\_Statutory\_Reporting\_Tieouts.xlsx

[Open the file](inputs/10_PMIG_Statutory_Reporting_Tieouts.xlsx) · Excel workbook, 13 KB

**Sheet: Schedule P support**

| Schedule P support - commercial lines, direct, cumulative paid loss and DCC and case reserves by accident year |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Workpaper SR-25-31. Prepared by Statutory Reporting 1/12/2026, reviewed R. Silva 1/14/2026. Claims reported on or after 1/1/2016. Before pooling. |   |   |   |   |   |   |   |
| Source: SchP\_Cube.xlsx, refresh of 1/8/2026. Supplied to the appointed actuary 1/15/2026. |   |   |   |   |   |   |   |
| Line | Name | Accident year | Paid loss + DCC | Case loss + DCC | Case-incurred, Schedule P support | MDW claims mart | Difference |
| 05.1 | CMP, non-liability | 2015 &amp; prior | 0 | 0 | 0 | 0 | 0 |
| 05.1 | CMP, non-liability | 2016 | 2,100,642.67 | 0 | 2,100,642.67 | 2,100,642.67 | 0 |
| 05.1 | CMP, non-liability | 2017 | 4,130,791.32 | 0 | 4,130,791.32 | 4,130,791.32 | 0 |
| 05.1 | CMP, non-liability | 2018 | 3,192,930.32 | 0 | 3,192,930.32 | 3,192,930.32 | 0 |
| 05.1 | CMP, non-liability | 2019 | 4,113,513.37 | 0 | 4,113,513.37 | 4,113,513.37 | 0 |
| 05.1 | CMP, non-liability | 2020 | 5,136,826.30 | 5200 | 5,142,026.30 | 5,142,026.30 | 0 |
| 05.1 | CMP, non-liability | 2021 | 4,352,384.61 | 31450 | 4,383,834.61 | 4,383,834.61 | 0 |
| 05.1 | CMP, non-liability | 2022 | 3,559,388.87 | 0 | 3,559,388.87 | 3,559,388.87 | 0 |
| 05.1 | CMP, non-liability | 2023 | 3,146,363.64 | 89300 | 3,235,663.64 | 3,235,663.64 | 0 |
| 05.1 | CMP, non-liability | 2024 | 4,634,580.40 | 742500 | 5,377,080.40 | 5,377,080.40 | 0 |
| 05.1 | CMP, non-liability | 2025 | 1,354,362.31 | 2752300 | 4,106,662.31 | 4,106,662.31 | 0 |
| 05.2 | CMP, liability | 2015 &amp; prior | 0 | 0 | 0 | 0 | 0 |
| 05.2 | CMP, liability | 2016 | 5,689,360.73 | 7450 | 5,696,810.73 | 5,696,810.73 | 0 |
| 05.2 | CMP, liability | 2017 | 9,457,292.12 | 33450 | 9,490,742.12 | 9,490,742.12 | 0 |
| 05.2 | CMP, liability | 2018 | 7,217,601.52 | 88850 | 7,306,451.52 | 7,306,451.52 | 0 |
| 05.2 | CMP, liability | 2019 | 6,508,684.64 | 117000 | 6,625,684.64 | 6,625,684.64 | 0 |
| 05.2 | CMP, liability | 2020 | 7,715,509.46 | 236000 | 7,951,509.46 | 7,951,509.46 | 0 |
| 05.2 | CMP, liability | 2021 | 8,661,724.48 | 2345350 | 11,007,074.48 | 11,007,074.48 | 0 |
| 05.2 | CMP, liability | 2022 | 11,050,020.40 | 2485950 | 13,535,970.40 | 13,535,970.40 | 0 |
| 05.2 | CMP, liability | 2023 | 7,493,350.22 | 4327750 | 11,821,100.22 | 11,821,100.22 | 0 |
| 05.2 | CMP, liability | 2024 | 6,234,868.06 | 3984050 | 10,218,918.06 | 10,218,918.06 | 0 |
| 05.2 | CMP, liability | 2025 | 1,664,134.32 | 5436600 | 7,100,734.32 | 7,100,734.32 | 0 |
| 16 | Workers' compensation | 2019 | 6,743,943.33 | 61825 | 6,805,768.33 | 6,805,768.33 | 0 |
| 16 | Workers' compensation | 2020 | 7,123,551.34 | 94375 | 7,217,926.34 | 7,217,926.34 | 0 |
| 16 | Workers' compensation | 2021 | 6,906,584.41 | 165725 | 7,072,309.41 | 7,072,309.41 | 0 |
| 16 | Workers' compensation | 2022 | 6,186,987.10 | 187025 | 6,374,012.10 | 6,374,012.10 | 0 |
| 16 | Workers' compensation | 2023 | 6,147,708.68 | 1264500 | 7,412,208.68 | 7,412,208.68 | 0 |
| 16 | Workers' compensation | 2024 | 7,661,977.50 | 2439075 | 10,101,052.50 | 10,101,052.50 | 0 |
| 16 | Workers' compensation | 2025 | 2,909,819.40 | 4272200 | 7,182,019.40 | 7,182,019.40 | 0 |
| 17.1 | Other liability, occurrence | 2015 &amp; prior | 1225.56 | 9700 | 10925.6 | 10925.6 | 0 |
| 17.1 | Other liability, occurrence | 2016 | 8,642,368.93 | 66500 | 8,708,868.93 | 8,708,868.93 | 0 |
| 17.1 | Other liability, occurrence | 2017 | 6,582,535.91 | 201200 | 6,783,735.91 | 6,783,735.91 | 0 |
| 17.1 | Other liability, occurrence | 2018 | 7,213,404.91 | 279500 | 7,492,904.91 | 7,492,904.91 | 0 |
| 17.1 | Other liability, occurrence | 2019 | 11,536,802.60 | 385700 | 11,922,502.60 | 11,922,502.60 | 0 |
| 17.1 | Other liability, occurrence | 2020 | 9,758,094.19 | 1001450 | 10,759,544.19 | 10,759,544.19 | 0 |
| 17.1 | Other liability, occurrence | 2021 | 8,421,069.62 | 2946600 | 11,367,669.62 | 11,367,669.62 | 0 |
| 17.1 | Other liability, occurrence | 2022 | 9,401,067.30 | 7587600 | 16,988,667.30 | 16,988,667.30 | 0 |
| 17.1 | Other liability, occurrence | 2023 | 7,079,867.61 | 6969550 | 14,049,417.61 | 14,049,417.61 | 0 |
| 17.1 | Other liability, occurrence | 2024 | 3,156,444.31 | 5838700 | 8,995,144.31 | 8,995,144.31 | 0 |
| 17.1 | Other liability, occurrence | 2025 | 237167 | 3114500 | 3,351,667.19 | 3,351,667.19 | 0 |
| 17.2 | Other liability, claims-made | 2015 &amp; prior | 0 | 0 | 0 | 0 | 0 |
| 17.2 | Other liability, claims-made | 2016 | 3,282,834.03 | 3900 | 3,286,734.03 | 3,286,734.03 | 0 |
| 17.2 | Other liability, claims-made | 2017 | 4,463,292.57 | 1600 | 4,464,892.57 | 4,464,892.57 | 0 |
| 17.2 | Other liability, claims-made | 2018 | 3,005,426.45 | 32350 | 3,037,776.45 | 3,037,776.45 | 0 |
| 17.2 | Other liability, claims-made | 2019 | 4,304,322.33 | 37050 | 4,341,372.33 | 4,341,372.33 | 0 |
| 17.2 | Other liability, claims-made | 2020 | 5,903,648.93 | 494400 | 6,398,048.93 | 6,398,048.93 | 0 |
| 17.2 | Other liability, claims-made | 2021 | 5,370,499.10 | 354250 | 5,724,749.10 | 5,724,749.10 | 0 |
| 17.2 | Other liability, claims-made | 2022 | 4,175,756.92 | 447450 | 4,623,206.92 | 4,623,206.92 | 0 |
| 17.2 | Other liability, claims-made | 2023 | 4,712,299.18 | 2029600 | 6,741,899.18 | 6,741,899.18 | 0 |
| 17.2 | Other liability, claims-made | 2024 | 1,831,386.01 | 3098250 | 4,929,636.01 | 4,929,636.01 | 0 |
| 17.2 | Other liability, claims-made | 2025 | 167830 | 1503000 | 1,670,830.15 | 1,670,830.15 | 0 |
| 19.4 | Commercial auto liability | 2015 &amp; prior | 0 | 0 | 0 | 0 | 0 |
| 19.4 | Commercial auto liability | 2016 | 8,718,990.35 | 2100 | 8,721,090.35 | 8,721,090.35 | 0 |
| 19.4 | Commercial auto liability | 2017 | 7,669,759.88 | 7750 | 7,677,509.88 | 7,677,509.88 | 0 |
| 19.4 | Commercial auto liability | 2018 | 7,108,207.42 | 23000 | 7,131,207.42 | 7,131,207.42 | 0 |
| 19.4 | Commercial auto liability | 2019 | 8,202,809.49 | 200900 | 8,403,709.49 | 8,403,709.49 | 0 |

… (7 more rows in the original file)

**Sheet: Case reserve to GL**

| Case reserves at 12/31/2025 - general ledger to MDW |   |   |   |   |
|---|---|---|---|---|
| Workpaper SR-25-33. The ledger carries case reserves by company and line. |   |   |   |   |
| Line | Name | Ledgerline, account 2110 | MDW claims mart | Difference |
| 05.1 | CMP, non-liability | 3620750 | 3620750 | 0 |
| 05.2 | CMP, liability | 19062450 | 19062450 | 0 |
| 16 | Workers' compensation | 8484725 | 8484725 | 0 |
| 17.1 | Other liability, occurrence | 28401000 | 28401000 | 0 |
| 17.2 | Other liability, claims-made | 8001850 | 8001850 | 0 |
| 19.4 | Commercial auto liability | 19108800 | 19108800 | 0 |
| Total |   | 86679575 | 86679575 | 0 |

**Sheet: Premium mart to registers**

| MDW premium mart to source system registers, 12/31/2025 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Workpaper SR-25-18. Registers are printed by each policy system at year-end close, 12/31/2025 23:40, before the warehouse load. |   |   |   |   |   |   |   |   |   |
| Difference on 05.2: policy CPK4471926, reinstated 12/31 and loaded 1/2/2026. |   |   |   |   |   |   |   |   |   |
| Line | Name | Source system | Register | 2025 direct written, register | 2025 direct written, MDW | Difference | Unearned, register | Unearned, MDW | Difference |
| 01.1 | Fire | Atlas PAS | AT-REG-1231 | 3,184,220.40 | 3,184,220.40 | 0 | 1,602,118.75 | 1,602,118.75 | 0 |
| 04.0 | Homeowners | Atlas PAS | AT-REG-1231 | 38,911,604.11 | 38,911,604.11 | 0 | 20,244,871.06 | 20,244,871.06 | 0 |
| 05.1 | CMP, non-liability | PMS/400 | PM-REG-1231 | 9022417 | 9022417 | 0 | 3,104,227.18 | 3,104,227.18 | 0 |
| 05.1 | CMP, non-liability | Atlas PAS | AT-REG-1231 | 2,811,904.55 | 2,811,904.55 | 0 | 2,466,205.71 | 2,466,205.71 | 0 |
| 05.2 | CMP, liability | PMS/400 | PM-REG-1231 | 7618330 | 7616918 | -1412 | 2,597,114.36 | 2,596,408.36 | -706 |
| 05.2 | CMP, liability | Atlas PAS | AT-REG-1231 | 2,240,118.32 | 2,240,118.32 | 0 | 1,969,870.40 | 1,969,870.40 | 0 |
| 16 | Workers' compensation | PMS/400 | PM-REG-1231 | 11947206 | 11947206 | 0 | 4,061,886.91 | 4,061,886.91 | 0 |
| 16 | Workers' compensation | Atlas PAS | AT-REG-1231 | 3,105,622.45 | 3,105,622.45 | 0 | 2,702,918.36 | 2,702,918.36 | 0 |
| 17.1 | Other liability, occurrence | PMS/400 | PM-REG-1231 | 6904551 | 6904551 | 0 | 2,348,805.77 | 2,348,805.77 | 0 |
| 17.1 | Other liability, occurrence | Atlas PAS | AT-REG-1231 | 1,998,240.16 | 1,998,240.16 | 0 | 1,751,332.48 | 1,751,332.48 | 0 |
| 17.2 | Other liability, claims-made | PMS/400 | PM-REG-1231 | 3310884 | 3310884 | 0 | 1,129,664.20 | 1,129,664.20 | 0 |
| 17.2 | Other liability, claims-made | Atlas PAS | AT-REG-1231 | 921448 | 921448 | 0 | 806130 | 806130 | 0 |
| 19.2 | Private passenger auto liability | Atlas PAS | AT-REG-1231 | 31,870,552.93 | 31,870,552.93 | 0 | 9,115,380.22 | 9,115,380.22 | 0 |
| 19.4 | Commercial auto liability | PMS/400 | PM-REG-1231 | 8127662 | 8127662 | 0 | 2,766,410.93 | 2,766,410.93 | 0 |
| 19.4 | Commercial auto liability | Atlas PAS | AT-REG-1231 | 2,407,551.08 | 2,407,551.08 | 0 | 2,110,602.37 | 2,110,602.37 | 0 |
| 21.1 | Private passenger auto physical damage | Atlas PAS | AT-REG-1231 | 22,406,119.87 | 22,406,119.87 | 0 | 6,478,330.09 | 6,478,330.09 | 0 |
| Total |   |   |   | 156,788,431.47 | 156,787,019.47 | -1412 | 65,255,869.01 | 65,255,163.01 | -706 |

**Sheet: BP-470 summary**

| Aging report BP-470 - commercial direct bill, 12/31/2025 |   |   |   |
|---|---|---|---|
| Workpaper SR-25-22. Run 12/31/2025. |   |   |   |
| Bucket | Open items | Open balance | Nonadmitted in annual statement |
| NOT DUE | 2183 | 9,454,779.41 | 0 |
| 0-30 | 94 | 493233 | 0 |
| 31-60 | 174 | 927763 | 0 |
| 61-90 | 20 | 129561 | 0 |
| OVER 90 | 38 | 249388 | 249388 |
| Total | 2509 | 11,254,723.53 | 249388 |

## 11\_Production\_Change\_Log\_2025.csv

[Open the file](inputs/11_Production_Change_Log_2025.csv) · CSV table, 30 KB

| change\_no | application | title | type | migrated\_dt | developer\_id | approver\_id | migrated\_by |
|---|---|---|---|---|---|---|---|
| CHG-25-0001 | Atlas PAS | Territory table update IA | Minor | 2025-01-03 | E48802 | E18170 | E50342 |
| CHG-25-0002 | Atlas PAS | Territory table update IN | Minor | 2025-01-06 | E42885 | E18170 | E50117 |
| CHG-25-0003 | ClaimVista | Add attorney rep indicator | Standard | 2025-01-07 | E44232 | E12326 | E50388 |
| CHG-25-0004 | MDW | Agency mart column add | Standard | 2025-01-09 | E43829 | E14474 | E50388 |
| CHG-25-0005 | MDW | Premium mart index rebuild | Standard | 2025-01-09 | E44133 |   | E50388 |
| CHG-25-0006 | ReCede | Schedule F report layout | Standard | 2025-01-13 | E44696 | E18556 | E50117 |
| CHG-25-0007 | Atlas PAS | Territory table update IL | Minor | 2025-01-17 | E43383 | E14278 | E50342 |
| CHG-25-0008 | ClaimVista | Add attorney rep indicator | Minor | 2025-01-20 | E44164 | E12177 | E50117 |
| CHG-25-0009 | ClaimVista | Catastrophe code table update | Standard | 2025-01-20 | E44232 | E12177 | E50388 |
| CHG-25-0010 | Ledgerline | Allocation table Q1 | Standard | 2025-01-20 | E45265 | E16388 | E50117 |
| CHG-25-0011 | MDW | Claims mart: add catastrophe code | Minor | 2025-01-23 | E43829 |   | E50117 |
| CHG-25-0012 | ReCede | Vendor patch 10.9.9 | Standard | 2025-01-24 | E44696 | E18556 | E50388 |
| CHG-25-0013 | BillPoint | Refund threshold | Standard | 2025-01-27 | E41039 | E19826 | E50388 |
| CHG-25-0014 | BillPoint | Vendor patch 10.6.8 | Standard | 2025-01-27 | E45586 | E19826 | E50342 |
| CHG-25-0015 | ReCede | Schedule F report layout | Minor | 2025-01-27 | E44696 | E18556 | E50117 |
| CHG-25-0016 | ClaimVista | Catastrophe code table update | Standard | 2025-01-29 | E45140 | E12326 | E50117 |
| CHG-25-0017 | ClaimVista | Coverage code table refresh | Standard | 2025-01-30 | E44940 | E12177 | E50342 |
| CHG-25-0018 | Atlas PAS | Commercial conversion build 11.8.2 | Standard | 2025-02-03 | E44896 | E14278 | E50342 |
| CHG-25-0019 | ClaimVista | Fix duplicate payment warning text | Minor | 2025-02-03 | E46339 | E12326 | E50342 |
| CHG-25-0020 | MDW | Report subscription change | Standard | 2025-02-03 | E43829 | E12635 | E50342 |
| CHG-25-0021 | Atlas PAS | Earning routine regression fix | Minor | 2025-02-05 | E43383 | E18170 | E50117 |
| CHG-25-0022 | Atlas PAS | Agent portal link | Standard | 2025-02-06 | E44896 | E18170 | E50117 |
| CHG-25-0023 | Ledgerline | Vendor patch 12.9.3 | Minor | 2025-02-06 | E42428 | E16388 | E50342 |
| CHG-25-0024 | Atlas PAS | Form library update | Standard | 2025-02-07 | E44896 | E18170 | E50388 |
| CHG-25-0025 | ClaimVista | Add attorney rep indicator | Minor | 2025-02-10 | E46339 | E12177 | E50342 |
| CHG-25-0026 | ClaimVista | Update reserve reason codes | Standard | 2025-02-10 | E44232 | E12326 | E50342 |
| CHG-25-0027 | MDW | Claims mart: add catastrophe code | Standard | 2025-02-10 | E49311 | E14474 | E50342 |
| CHG-25-0028 | ClaimVista | Fix duplicate payment warning text | Standard | 2025-02-12 | E44940 | E12177 | E50117 |
| CHG-25-0029 | MDW | Job schedule change | Standard | 2025-02-12 | E49311 | E14474 | E50117 |
| CHG-25-0030 | Atlas PAS | Earning routine regression fix | Standard | 2025-02-17 | E42885 | E14278 | E50342 |
| CHG-25-0031 | ClaimVista | Correct letter template 357 | Standard | 2025-02-17 | E44940 | E12177 | E50388 |
| CHG-25-0032 | Atlas PAS | Agent portal link | Standard | 2025-02-18 | E42885 | E14278 | E50117 |
| CHG-25-0033 | ClaimVista | Vendor certificate renewal | Standard | 2025-02-19 | E44164 | E12177 | E50117 |
| CHG-25-0034 | Atlas PAS | Rate table update IL | Standard | 2025-02-24 | E48802 | E18170 | E50388 |
| CHG-25-0035 | Atlas PAS | Vendor patch 12.0.2 | Standard | 2025-02-24 | E42885 | E14278 | E50117 |
| CHG-25-0036 | ClaimVista | Coverage code table refresh | Minor | 2025-02-24 | E46339 | E12177 | E50388 |
| CHG-25-0037 | Ledgerline | Statutory report line mapping | Standard | 2025-02-24 | E46267 | E12437 | E50117 |
| CHG-25-0038 | BillPoint | Commission statement fix | Minor | 2025-02-25 | E49145 | E12250 | E50342 |
| CHG-25-0039 | BillPoint | Vendor patch 10.3.8 | Standard | 2025-02-25 | E41464 | E12250 | E50342 |
| CHG-25-0040 | MDW | Premium mart index rebuild | Standard | 2025-02-25 | E47366 | E14474 | E50342 |
| CHG-25-0041 | ClaimVista | Catastrophe code table update | Minor | 2025-02-27 | E44232 | E12326 | E50117 |
| CHG-25-0042 | Ledgerline | Statutory report line mapping | Standard | 2025-02-27 | E46267 | E12437 | E50388 |
| CHG-25-0043 | Atlas PAS | Agent portal link | Standard | 2025-02-28 | E48802 | E18170 | E50342 |
| CHG-25-0044 | BillPoint | Pay plan table update | Minor | 2025-03-03 | E41039 | E12250 | E50388 |
| CHG-25-0045 | BillPoint | Pay plan table update | Standard | 2025-03-03 | E41464 | E12250 | E50388 |
| CHG-25-0046 | BillPoint | Vendor patch 7.3.9 | Standard | 2025-03-03 | E49202 | E19826 | E50117 |
| CHG-25-0047 | Atlas PAS | Earning routine regression fix | Standard | 2025-03-04 | E42885 | E14278 | E50388 |
| CHG-25-0048 | ClaimVista | Litigation diary rule change | Standard | 2025-03-04 | E44232 | E12177 | E50117 |
| CHG-25-0049 | MDW | Agency mart column add | Minor | 2025-03-04 | E43996 | E12635 | E50342 |
| CHG-25-0050 | Atlas PAS | Agent portal link | Standard | 2025-03-05 | E42885 | E14278 | E50117 |
| CHG-25-0051 | ClaimVista | Correct letter template 382 | Minor | 2025-03-07 | E44940 | E12177 | E50342 |
| CHG-25-0052 | ClaimVista | Coverage code table refresh | Standard | 2025-03-07 | E44232 | E12177 | E50388 |
| CHG-25-0053 | MDW | Claims mart: KIC state code list | Minor | 2025-03-07 | E49311 | E14474 | E50342 |
| CHG-25-0054 | Atlas PAS | Earning routine regression fix | Minor | 2025-03-10 | E42885 | E18170 | E50342 |
| CHG-25-0055 | Atlas PAS | Form library update | Standard | 2025-03-10 | E48802 | E18170 | E50388 |
| CHG-25-0056 | Atlas PAS | Form library update | Standard | 2025-03-10 | E45789 | E14278 | E50342 |
| CHG-25-0057 | ClaimVista | Correct letter template 354 | Standard | 2025-03-10 | E44940 | E12326 | E50342 |
| CHG-25-0058 | ClaimVista | Update reserve reason codes | Standard | 2025-03-10 | E45140 | E12326 | E50388 |
| CHG-25-0059 | ClaimVista | Update reserve reason codes | Standard | 2025-03-10 | E44164 | E12326 | E50388 |

… (296 more rows in the original file)

## 12\_SOC1\_Report\_Extracts\_IT-10.pdf

[Open the file](inputs/12_SOC1_Report_Extracts_IT-10.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
PMIG Internal Audit ref. IT-10
Page 1
Service Organization Control Reports: Extracts
Supplied by Prairie Meridian Insurance Group Internal Audit on June 19, 2026, ref. IT-10. Extracts of the sections
requested. Full reports are available for inspection in Naperville.
Part A. Corvane Claims Services, Inc.
Report on Corvane Claims Services, Inc.'s Description of Its Claims Administration System and on the
Suitability of the Design and Operating Effectiveness of Controls (SOC 1 Type 2), January 1, 2025 to
December 31, 2025
Section I. Independent service auditor's report (extract). We have examined the description of Corvane's claims
administration system for processing user entities' claims throughout the period January 1, 2025 to December 31,
2025. In our opinion, in all material respects, the description fairly presents the system that was designed and
implemented throughout the period; the controls related to the control objectives were suitably designed; and the
controls tested operated effectively throughout the period. Dellwood Kerr LLP, February 20, 2026.
Section III. Description of the system (extract). Corvane administers property and casualty claims for insurers
and self-insured employers from offices in Rosemont, Illinois and Omaha, Nebraska. In 2025 it handled about
61,000 new claims for 118 clients.
Claims are received by telephone, web form or employer file. Intake staff record the claim, confirm coverage with
the client, and assign an adjuster by line, jurisdiction and severity. Adjusters set reserves within authority limits held
in the system. Payments above an adjuster's limit are held for a supervisor. Checks and electronic payments are
issued each night from client-funded accounts.
The system described in this report is the CasualtyPoint platform, its supporting servers and the CasualtyPoint
payment interface. Corvane acquired Tallgrass Comp Administrators in March 2024. Claims on the platform
acquired in that transaction are administered by the same management team, under the same policies, and are
planned for inclusion in a later reporting period.
Data center hosting is provided by a subservice organization. The description uses the carve-out method for that
organization.
Section IV. Control objectives, controls and results (extract).
Objective
Control
Result
1. Claims set-up is authorized and
complete
Intake record reviewed against client coverage file.
Sample: 45
No exceptions
2. Reserves are within authority
System limits by adjuster grade. Sample: 25
configurations
No exceptions
3. Payments are authorized and
accurate
Supervisor release above limit. Sample: 60
1 exception: release recorded
one day after payment.
Management corrected the
routing.
4. Client reporting is complete and
accurate
Bordereau totals agreed to system totals. Sample: 12
months, 8 clients
No exceptions
5. Logical access is restricted
Quarterly access review. Sample: 2 quarters
No exceptions
6. Changes are authorized and tested
Ticket, test evidence and approval. Sample: 25
No exceptions
Complementary user entity controls. Clients are responsible for (1) funding accounts, (2) notifying Corvane of
changes in coverage, (3) reviewing bordereaux on receipt.

--- page 2 of 2 ---
PMIG Internal Audit ref. IT-10
Page 2
Part B. Northbridge Asset Servicing, N.A.
Report on Northbridge's Description of Its CustodyOne Investment Accounting and Custody System and
on the Suitability of the Design and Operating Effectiveness of Controls (SOC 1 Type 2), October 1, 2024 to
September 30, 2025
Section I. Independent service auditor's report (extract). In our opinion, in all material respects, the description
fairly presents the CustodyOne system as designed and implemented throughout the period October 1, 2024 to
September 30, 2025; the controls were suitably designed; and the controls tested operated effectively throughout
the period. Ames Rowland LLP, November 14, 2025.
Section III. Description of the system (extract). CustodyOne is the sole platform for insurance company clients. It
records trades, income, corporate actions, pricing and amortization, and produces statutory investment schedules.
The description includes the securities pricing and data center functions (inclusive method).
Section IV. Control objectives, controls and results (extract).
Objective
Control
Result
1. Trades are recorded completely and
accurately
Automated match to broker confirmation. Sample: 45
No exceptions
2. Securities are priced from approved
sources
Two-source comparison, tolerance report. Sample: 25
days
No exceptions
3. Holdings agree with depositories
Daily position comparison. Sample: 40 days
No exceptions
4. Income is accrued and collected
Accrual recomputation. Sample: 45
No exceptions
5. Logical access is restricted
Semi-annual access review. Sample: 1
1 exception: one transferred
employee kept inquiry access
for 12 days.
6. Changes are authorized and tested
Change ticket and approval. Sample: 25
No exceptions
Complementary user entity controls. Clients are responsible for (1) reviewing user access quarterly and (2)
comparing holdings reports with custodian statements monthly.
Letter from Northbridge management, January 9, 2026. "From October 1, 2025 through December 31, 2025,
there were no material changes to the CustodyOne system or its controls, and we are not aware of any matter that
would alter the conclusions in the report dated November 14, 2025. This letter is not a substitute for that report."
```
