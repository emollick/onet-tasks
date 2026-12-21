# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PR-2026-037\_Committee\_Estimate.docx

[Open the file](output/PR-2026-037_Committee_Estimate.docx) · Word document, 40 KB

Request PR-2026-037, for the Technology Steering Committee, January 14, 2027. Requested by Cynthia Yang, Contribution Accounting, with Frank Ivanova, Payroll Audit. Sponsor: Jeffrey Delgado, CFO.

[TABLE]

#### What was asked for

One place, refreshed every night, that shows which employers are behind, by fund, local and month; what they reported, owed and paid; and what happened with damages, interest and payroll audits. Today that comes from eleven spreadsheets and a separate audit database. The month-end delinquency reports take two people about six working days, and the funds’ numbers do not always agree.

#### What it takes, and when it is ready

|                                                        | **Phase 1**                                                                                                                                 | **Phase 2**                                                                                              | **Both phases**                       |
|--------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|---------------------------------------|
| Ready                                                  | June 21, 2027                                                                                                                               | August 30, 2027                                                                                          |                                       |
| What people get                                        | Delinquency dashboard with counsel status, employer profile, damages and interest register, unposted receipts list, trustee monthly summary | Payroll audit tracker, hours drop-off report, and hours, contributions and receipts back to January 2020 | All eight needs and all seven reports |
| Who gets it                                            | Contribution Accounting (17), Finance and Legal (6); trustees (28) by emailed PDF                                                           | Payroll Audit (9)                                                                                        |                                       |
| Hours to build                                         | 588                                                                                                                                         | 264                                                                                                      | 852                                   |
| Hours for requirements, testing, coordination, release | 312                                                                                                                                         | 140                                                                                                      | 452                                   |
| Contingency hours, 20%                                 | 180                                                                                                                                         | 81                                                                                                       | 261                                   |
| **Total hours**                                        | **1,080**                                                                                                                                   | **485**                                                                                                  | **1,565**                             |
| Cost before contingency                                | \$77,569                                                                                                                                    | \$34,327                                                                                                 | \$111,896                             |
| Contingency, 20%                                       | \$15,514                                                                                                                                    | \$6,865                                                                                                  | \$22,379                              |
| **Cost to approve**                                    | **\$93,082**                                                                                                                                | **\$41,193**                                                                                             | **\$134,275**                         |
| **Against the \$110,000**                              | **\$16,918 left**                                                                                                                           |                                                                                                          | **\$24,275 over**                     |

All of it is internal staff time at the 2027 rates. Rounding can make a column differ by 1.

#### Why it does not all fit by June 30

One person, Tariq Morgan, builds the data loads, and he is on the claims feed upgrade through February 26. The full request needs 627 of his hours. He has 563 free from March 1 to June 30, and users still need two weeks to test after that. So Priority 1 goes first. Frank has agreed to come second, which means he picks this summer’s audits the way he does today.

We looked at two other ways. One single release would finish everything on August 9 for the same cost, but leave Cynthia with nothing for the July trustee meetings. An agency developer would add about \$8,800 and still leave too few hours for reports and testing before June 30.

#### What it costs every year afterward

|                                                                   | **Phase 1 only** | **Both phases** |
|-------------------------------------------------------------------|------------------|-----------------|
| Power BI licenses: 24 more users at \$168 (16 of them in Phase 1) | \$2,688          | \$4,032         |
| Support: about 85 hours a year of our staff time (59 for Phase 1) | \$5,176          | \$7,501         |
| **Total each year**                                               | **\$7,864**      | **\$11,533**    |

This is on top of the \$134,275, and it needs its own budget line: the \$110,000 covers project staff time only. In 2027 it would be about \$7,600, for part of the year. No new servers or storage are needed. Trustees receive a PDF, so they need no license.

#### What we assumed

- We start January 25. Cynthia signs off the Phase 1 details by February 26, and Frank signs off his by May 28.

- Contribution Accounting can spare people to test June 7 to 18, which overlaps remittance posting. Payroll Audit can do the same August 16 to 27, during field audits.

- Those two departments decide the employer names and numbers that do not match between systems. Their time is not in this price.

- Month-end balances are kept exactly as they stood from June 2027 on. Earlier months can be recalculated, but may not match what was printed then.

#### What is left out

- An employer portal, reciprocity hours from other areas, withdrawal liability, and replacing the payroll audit database.

- Unposted lockbox deposits from before we go live, and emailing the trustee PDFs, which Contribution Accounting will do.

- For January 2020 to June 2022: amounts owed at the agreement rate, damages and interest, counsel status and month-end balances. The old files hold only employers, hours, contributions and receipts.

#### What could move the date or the number

- **Phase 1 has one week to spare.** Lose one week and it is ready June 28. Lose two and it is July 6, past June 30 but ahead of the trustee meetings. Lose three and it is July 21, because we do not release from the 10th to the 20th. The likeliest causes are the claims upgrade running late or Tariq being out. He has no backup.

- **Contingency.** Once the details are signed off, our guide lowers it to 10%, for a total of \$123,085. Even if none is used, both phases come to \$111,896, still over \$110,000.

- **Sources that arrive as files or are kept by hand**: the bank file, counsel’s workbook and the payroll audit database. These have run 40% over our standard hours on past projects. That is already in the price, but a changed layout would add to it.

- **Added reports.** Each one costs \$1,500 to \$5,400. A fuller trustee summary than we have assumed would add about \$2,400.

## PR-2026-037\_Estimate\_Workbook.xlsx

[Open the file](output/PR-2026-037_Estimate_Workbook.xlsx) · Excel workbook, 99 KB

**Sheet: Summary**

| PR-2026-037: Employer Contribution Compliance Reporting, estimate |   |   |   |   |
|---|---|---|---|---|
| Every figure on this page is a formula. Blue cells on a pale yellow background, on the other tabs, are the ones to change. |   |   |   |   |
|   | Phase 1 | Phase 2 | Both phases | Note |
| Released to users | 2027-06-21 | 2027-08-30 | 2027-08-30 | Cynthia asked for June 30, 2027 |
| Hours before contingency | 899.946 | 404.226 | 1304.17 |   |
| Contingency hours | 179.989 | 80.8452 | 260.834 |   |
| Hours to approve | 1079.94 | 485.071 | 1565.01 |   |
| Cost before contingency | 77568.5 | 34327.2 | 111896 |   |
| Contingency cost | 15513.7 | 6865.44 | 22379.1 |   |
| Cost to approve | 93082.3 | 41192.6 | 134275 | Internal staff time at 2027 rates |
| Against the \$110,000 | 16917.7 |   | -24274.9 | Phase 1 fits. Both phases do not. |
| New storage or servers |   |   | 0 | Both servers stay above 20% free |
| Each year: licenses | 2688 | 1344 | 4032 | Adds 24 Power BI Pro users |
| Each year: support | 5176.16 | 2324.96 | 7501.12 | 10% of component hours at the ETL developer rate |
| Each year: total | 7864.16 | 3668.96 | 11533.1 | Not in the cost to approve. Not budgeted yet |
| Priority 1: delinquency, hours, receipts, damages, trustee summary. Priority 2: payroll audit, hours drop-off, years back to 2020. |   |   |   |   |
| Checks |   |   |   |   |
| Check | Result |   |   |   |
| Hours by person equal hours by kind of work | OK |   |   |   |
| Cost by person equals cost by kind of work | OK |   |   |   |
| Tariq's build order covers all his component hours | OK |   |   |   |
| Every line found its hours in the guide | OK |   |   |   |
| Everyone has the hours in their window | OK |   |   |   |
| Phase 1 released by June 30 | OK |   |   |   |
| Both servers stay at least 20% free | OK |   |   |   |
| Tabs |   |   |   |   |
| Inputs | Rates, free hours, percentages, dates, prices |   |   |   |
| Components | The 41 pieces, graded, with hours |   |   |   |
| Hours and cost | By person, by kind of work, by type |   |   |   |
| Schedule | Milestones, build order, who has the hours |   |   |   |
| Yearly and storage | Licenses, support, server space |   |   |   |
| Options and what-ifs | Alternatives, contingency, scope changes, slips |   |   |   |
| Scope | What arrives when |   |   |   |
| Assumptions and notes | Judgment calls and sources |   |   |   |
| Guide and actuals, Calendar, Actuals log | Backup |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change the blue cells. Everything else in the workbook follows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rates and free hours per week, 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Role | Person | 2027 rate | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Notes |
| Data architect | Data architect | 104 | 20 | 20 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |   |
| ETL developer | Tariq Morgan | 88 | 8 | 10 | 32 | 32 | 32 | 32 | 20 | 20 | 28 | 28 | 24 | 20 | Claims feed upgrade through Feb 26. Pension year-end reconciliation July and August. |
| BI developer | Jacob Cox | 82 | 12 | 12 | 16 | 16 | 16 | 16 | 14 | 14 | 14 | 14 | 14 | 10 |   |
| Database administrator | Ronald Gomez | 90 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | DR test the week of April 12, out that week for new projects. |
| Business analyst | Vikram Matthews | 76 | 20 | 20 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 8 |   |
| QA analyst | Tamika Lucas | 68 | 8 | 12 | 16 | 16 | 16 | 16 | 16 | 16 | 12 | 12 | 12 | 8 |   |
| Director, Data and Applications | Graciela Carpenter | 112 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |   |
| Percentages and project settings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setting | Value | Source or note |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Detailed requirements | 0.12 | Guide section 3. Business analyst. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Testing and reconciliation to source | 0.25 | Guide section 3. QA analyst. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coordination and status | 0.1 | Guide section 3. Director. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Release and documentation | 0.06 | Guide section 3. Half DBA, half architect. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Contingency | 0.2 | Guide section 4: sources profiled, requirements not yet signed off. 10% once signed off, 35% if a source were not profiled. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Money set aside | 110000 | Request form section 5. GL 6140-220. Internal staff time only. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yearly support, share of component hours | 0.1 | Guide section 5. At the ETL developer rate. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Project start | 2027-01-25 | Monday after approval on January 14. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weeks for requirements and design | 5 | Guide section 6: usual when sources are profiled. Ends February 26, the day Tariq comes off the claims feed upgrade. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weeks the build starts late | 0 | What-if. Try 1, 2 or 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weeks of user acceptance | 2 | Guide section 6. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of Tariq on Phase 2 during Phase 1 acceptance | 0.5 | Judgment. The other half is kept free for fixes. 100% brings Phase 2 a week earlier with no cover. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No releases from day of month | 10 | Guide section 6, remittance posting. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No releases through day of month | 20 | Guide section 6. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DBA out from | 2027-04-12 | Availability sheet: DR test week. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DBA out through | 2027-04-16 | Availability sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Contract ETL developer, per hour | 132 | Price list. Four-week minimum, full time, about three weeks to first day. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Power BI Pro, per user per year | 168 | Price list. Yearly commitment from the day the user is added. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Storage, times raw source size | 3 | Guide section 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Least free space afterward | 0.2 | Guide section 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Production storage, per 500 GB | 2900 | Price list, one time. Needed only if the storage check fails. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test storage, per 500 GB | 1450 | Price list, one time. Needed only if the storage check fails. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Holidays a release should avoid (federal calendar, assumed) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2027-05-31 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2027-07-05 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2027-09-06 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2027-10-11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2027-11-11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2027-11-25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2027-12-24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2027-12-31 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Components**

| Component list |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per piece of work, graded by the guide (v2.3, section 2). Change a grade or a phase here. Phase "Out" drops the line from hours, cost and dates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Component | What it is | Grade | Phase | Serves needs | Source | Why this grade | Builder | Guide builder hours | Factor | Builder hours | Architect hours | Other hours | Other role | Total hours |
| F01 | Nightly feed | dbo.EMPLOYER | Simple | 1 | 1 to 8 | TrustPoint | Primary key and a modified date we can trust | ETL | 6 | 1 | 6 | 1 | 0 |   | 7 |
| F02 | Nightly feed | dbo.EMPLOYER\_AGREEMENT | Simple | 1 | 1, 2 | TrustPoint | Primary key and a modified date we can trust | ETL | 6 | 1 | 6 | 1 | 0 |   | 7 |
| F03 | Nightly feed | dbo.CONTRIB\_RATE | Simple | 1 | 2 | TrustPoint | Primary key and a modified date we can trust | ETL | 6 | 1 | 6 | 1 | 0 |   | 7 |
| F04 | Nightly feed | dbo.WORK\_CLASS | Simple | 1 | 2, 7 | TrustPoint | Primary key and a modified date we can trust | ETL | 6 | 1 | 6 | 1 | 0 |   | 7 |
| F05 | Nightly feed | dbo.REMIT\_HDR | Simple | 1 | 1, 2, 7 | TrustPoint | Primary key and a modified date we can trust | ETL | 6 | 1 | 6 | 1 | 0 |   | 7 |
| F06 | Nightly feed | dbo.REMIT\_DTL | Medium | 1 | 1, 2, 7 | TrustPoint | No date stamp on lines; compare the whole table (14.6 million rows) | ETL | 12 | 1 | 12 | 1 | 0 |   | 13 |
| F07 | Nightly feed | dbo.CASH\_RCPT | Simple | 1 | 1, 3 | TrustPoint | Primary key and a modified date we can trust | ETL | 6 | 1 | 6 | 1 | 0 |   | 7 |
| F08 | Nightly feed | dbo.RCPT\_ALLOC | Medium | 1 | 1, 3 | TrustPoint | Create date only; reallocations overwrite the row | ETL | 12 | 1 | 12 | 1 | 0 |   | 13 |
| F09 | Nightly feed | dbo.LD\_ASSESS | Simple | 1 | 4 | TrustPoint | Primary key and a modified date we can trust | ETL | 6 | 1 | 6 | 1 | 0 |   | 7 |
| F10 | Nightly feed | tblAudit | Complex | 2 | 6 | PayrollAudit.accdb | Desktop database; hand-typed EINs, 64 do not match | ETL | 24 | 1.4 | 33.6 | 1 | 0 |   | 34.6 |
| F11 | Nightly feed | tblFinding | Complex | 2 | 6 | PayrollAudit.accdb | Desktop database; 31 findings with no audit, some amounts as text | ETL | 24 | 1.4 | 33.6 | 1 | 0 |   | 34.6 |
| F12 | Nightly feed | Lockbox file LBX\_yyyymmdd.txt | Complex | 1 | 3 | Bank, SFTP | Arrives as a file | ETL | 24 | 1.4 | 33.6 | 1 | 0 |   | 34.6 |
| F13 | Nightly feed | Counsel referral workbook | Complex | 1 | 1 | Brandt &amp; Moyerman, email | Arrives as a spreadsheet; names only, 71 do not match | ETL | 24 | 1.4 | 33.6 | 1 | 0 |   | 34.6 |
| D01 | New dimension | Employer | Complex | 1 | 1 to 8 | TrustPoint, counsel, Access, ContribMaster | Has to be matched across systems. Already complex in Phase 1 because counsel uses names | ETL | 32 | 1 | 32 | 10 | 0 |   | 42 |
| D02 | New dimension | Bargaining agreement | Medium | 1 | 1, 2 | EMPLOYER\_AGREEMENT | One system, history kept (terms change each May 1) | ETL | 20 | 1 | 20 | 6 | 0 |   | 26 |
| D03 | New dimension | Work classification | Simple | 1 | 2, 7 | WORK\_CLASS | One source, current description is fine | ETL | 10 | 1 | 10 | 3 | 0 |   | 13 |
| D04 | New dimension | Delinquency stage | Simple | 1 | 1 | Fixed list, owned by Cynthia Yang | Fixed list | ETL | 10 | 1 | 10 | 3 | 0 |   | 13 |
| D05 | New dimension | Auditor | Simple | 2 | 6 | tblAudit | One source, current values only | ETL | 10 | 1 | 10 | 3 | 0 |   | 13 |
| D06 | Existing dimension, reused | Month (DimDate) | - | 1 | All | In warehouse | Reused as is | ETL | 2 | 1 | 2 | 1 | 0 |   | 3 |
| D07 | Existing dimension, reused | Fund (DimFund) | - | 1 | All | In warehouse | Reused as is | ETL | 2 | 1 | 2 | 1 | 0 |   | 3 |
| D08 | Existing dimension, reused | Local (DimLocal) | - | 1 | 1 | In warehouse | Reused as is | ETL | 2 | 1 | 2 | 1 | 0 |   | 3 |
| D09 | Existing dimension, reused | Member (DimMember) | - | 1 | 2 | In warehouse | Reused as is; same member ID as REMIT\_DTL | ETL | 2 | 1 | 2 | 1 | 0 |   | 3 |
| T01 | New fact table | Hours and contributions reported | Medium | 1 | 1, 2, 5, 7 | REMIT\_HDR, REMIT\_DTL, CONTRIB\_RATE | Several tables, one system | ETL | 30 | 1 | 30 | 8 | 8 | BI | 46 |
| T02 | New fact table | Receipts | Complex | 1 | 1, 3, 5 | CASH\_RCPT, RCPT\_ALLOC, lockbox | Two systems: the bank line has to find its TrustPoint receipt | ETL | 48 | 1 | 48 | 12 | 8 | BI | 68 |
| T03 | New fact table | Damages and interest | Simple | 1 | 4 | LD\_ASSESS | One source table | ETL | 16 | 1 | 16 | 4 | 8 | BI | 28 |
| T04 | New fact table | Delinquency position | Complex | 1 | 1, 5 | TrustPoint and counsel workbook | Month-end snapshot, and two systems | ETL | 48 | 1 | 48 | 12 | 8 | BI | 68 |
| T05 | New fact table | Payroll audit findings | Medium | 2 | 6 | tblAudit, tblFinding | Two tables, one system | ETL | 30 | 1 | 30 | 8 | 8 | BI | 46 |
| H01 | History load | CM\_EMPLOYER 2020 to 2022 | - | 2 | 8 | ContribMaster archive | Loaded once | ETL | 16 | 1.25 | 20 | 0 | 4 | BA | 24 |
| H02 | History load | CM\_REMIT 2020 to 2022 | - | 2 | 7, 8 | ContribMaster archive | Loaded once; 212 old classification codes | ETL | 16 | 1.25 | 20 | 0 | 4 | BA | 24 |
| H03 | History load | CM\_RECEIPT 2020 to 2022 | - | 2 | 8 | ContribMaster archive | Loaded once | ETL | 16 | 1.25 | 20 | 0 | 4 | BA | 24 |
| RA | Report | A. Delinquency dashboard | Complex | 1 | 1 | Delinquency, receipts, damages | Three fact tables on one page | BI | 36 | 1 | 36 | 0 | 0 |   | 36 |
| RB | Report | B. Employer profile | Medium | 1 | 2, 3 | Hours, receipts | Two fact tables | BI | 20 | 1 | 20 | 0 | 0 |   | 20 |
| RC | Report | C. Damages and interest register | Simple | 1 | 4 | Damages | List from one fact table | BI | 10 | 1 | 10 | 0 | 0 |   | 10 |
| RD | Report | D. Unposted receipts list | Simple | 1 | 3 | Receipts | List from one fact table | BI | 10 | 1 | 10 | 0 | 0 |   | 10 |
| RE | Report | E. Trustee monthly summary | Medium | 1 | 5 | Delinquency, hours, receipts | Graded as a print layout. Complex if Cynthia wants all three subjects on the page; see Options and what-ifs | BI | 20 | 1 | 20 | 0 | 0 |   | 20 |
| RF | Report | F. Hours drop-off report | Complex | 2 | 7 | Hours | Year against year, with flags | BI | 36 | 1 | 36 | 0 | 0 |   | 36 |
| RG | Report | G. Payroll audit tracker | Medium | 2 | 6 | Audit findings | Click through to detail | BI | 20 | 1 | 20 | 0 | 0 |   | 20 |
| S01 | Access group | Contribution Accounting | - | 1 | 1 to 5 | 17 people | Everything, with member detail | DBA | 6 | 1 | 6 | 0 | 2 | BI | 8 |
| S02 | Access group | Finance and Legal | - | 1 | 1, 3, 4 | 6 people | Everything except member detail | DBA | 6 | 1 | 6 | 0 | 2 | BI | 8 |
| S03 | Access group | Payroll Audit | - | 2 | 6, 7, 8 | 9 people | Only the funds each auditor is assigned | DBA | 6 | 1 | 6 | 0 | 2 | BI | 8 |
| E01 | Environment setup | Environment setup | - | 1 | All | One per project | Once per project | DBA | 16 | 1 | 16 | 0 | 0 |   | 16 |
|   |   | Phase 1 |   |   |   |   |   |   |   |   | 479.2 | 73 | 36 |   | 588.2 |
|   |   | Phase 2 |   |   |   |   |   |   |   |   | 229.2 | 13 | 22 |   | 264.2 |
|   |   | Both phases |   |   |   |   |   |   |   |   | 708.4 | 86 | 58 |   | 852.4 |

… (more columns in the original file)

**Sheet: Hours and cost**

| Hours by person, and cost |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 2027 loaded rates. Percentages on top follow guide section 3. Contingency is on its own line. |   |   |   |   |   |   |   |   |   |
| Phase 1 |   |   |   |   |   |   |   |   |   |
| Person | Component hours | Added activities | Hours before contingency | Contingency hours | Hours to plan on | 2027 rate | Cost before contingency | Contingency cost | Cost to approve |
| Tariq Morgan, ETL developer | 355.2 | 0 | 355.2 | 71.04 | 426.24 | 88 | 31257.6 | 6251.52 | 37509.1 |
| Data architect | 73 | 17.646 | 90.646 | 18.1292 | 108.775 | 104 | 9427.18 | 1885.44 | 11312.6 |
| Jacob Cox, BI developer | 132 | 0 | 132 | 26.4 | 158.4 | 82 | 10824 | 2164.8 | 12988.8 |
| Ronald Gomez, Database administrator | 28 | 17.646 | 45.646 | 9.1292 | 54.7752 | 90 | 4108.14 | 821.628 | 4929.77 |
| Vikram Matthews, Business analyst | 0 | 70.584 | 70.584 | 14.1168 | 84.7008 | 76 | 5364.38 | 1072.88 | 6437.26 |
| Tamika Lucas, QA analyst | 0 | 147.05 | 147.05 | 29.41 | 176.46 | 68 | 9999.4 | 1999.88 | 11999.3 |
| Graciela Carpenter, Director, Data and Applications | 0 | 58.82 | 58.82 | 11.764 | 70.584 | 112 | 6587.84 | 1317.57 | 7905.41 |
| Total | 588.2 | 311.746 | 899.946 | 179.989 | 1079.94 |   | 77568.5 | 15513.7 | 93082.3 |
| Phase 2 |   |   |   |   |   |   |   |   |   |
| Person | Component hours | Added activities | Hours before contingency | Contingency hours | Hours to plan on | 2027 rate | Cost before contingency | Contingency cost | Cost to approve |
| Tariq Morgan, ETL developer | 167.2 | 0 | 167.2 | 33.44 | 200.64 | 88 | 14713.6 | 2942.72 | 17656.3 |
| Data architect | 13 | 7.926 | 20.926 | 4.1852 | 25.1112 | 104 | 2176.3 | 435.261 | 2611.56 |
| Jacob Cox, BI developer | 66 | 0 | 66 | 13.2 | 79.2 | 82 | 5412 | 1082.4 | 6494.4 |
| Ronald Gomez, Database administrator | 6 | 7.926 | 13.926 | 2.7852 | 16.7112 | 90 | 1253.34 | 250.668 | 1504.01 |
| Vikram Matthews, Business analyst | 12 | 31.704 | 43.704 | 8.7408 | 52.4448 | 76 | 3321.5 | 664.301 | 3985.8 |
| Tamika Lucas, QA analyst | 0 | 66.05 | 66.05 | 13.21 | 79.26 | 68 | 4491.4 | 898.28 | 5389.68 |
| Graciela Carpenter, Director, Data and Applications | 0 | 26.42 | 26.42 | 5.284 | 31.704 | 112 | 2959.04 | 591.808 | 3550.85 |
| Total | 264.2 | 140.026 | 404.226 | 80.8452 | 485.071 |   | 34327.2 | 6865.44 | 41192.6 |
| Both phases |   |   |   |   |   |   |   |   |   |
| Person | Component hours | Added activities | Hours before contingency | Contingency hours | Hours to plan on | 2027 rate | Cost before contingency | Contingency cost | Cost to approve |
| Tariq Morgan, ETL developer | 522.4 | 0 | 522.4 | 104.48 | 626.88 | 88 | 45971.2 | 9194.24 | 55165.4 |
| Data architect | 86 | 25.572 | 111.572 | 22.3144 | 133.886 | 104 | 11603.5 | 2320.7 | 13924.2 |
| Jacob Cox, BI developer | 198 | 0 | 198 | 39.6 | 237.6 | 82 | 16236 | 3247.2 | 19483.2 |
| Ronald Gomez, Database administrator | 34 | 25.572 | 59.572 | 11.9144 | 71.4864 | 90 | 5361.48 | 1072.3 | 6433.78 |
| Vikram Matthews, Business analyst | 12 | 102.288 | 114.288 | 22.8576 | 137.146 | 76 | 8685.89 | 1737.18 | 10423.1 |
| Tamika Lucas, QA analyst | 0 | 213.1 | 213.1 | 42.62 | 255.72 | 68 | 14490.8 | 2898.16 | 17389 |
| Graciela Carpenter, Director, Data and Applications | 0 | 85.24 | 85.24 | 17.048 | 102.288 | 112 | 9546.88 | 1909.38 | 11456.3 |
| Total | 852.4 | 451.772 | 1304.17 | 260.834 | 1565.01 |   | 111896 | 22379.1 | 134275 |
| Same figures by kind of work |   |   |   |   |   |   |   |   |   |
| Kind of work | Phase 1 hours | Phase 2 hours | Total hours | Phase 1 cost | Phase 2 cost | Total cost |   |   |   |
| Build: feeds, tables, reports, security | 588.2 | 264.2 | 852.4 | 52193.6 | 22929.6 | 75123.2 |   |   |   |
| Detailed requirements | 70.584 | 31.704 | 102.288 | 5364.38 | 2409.5 | 7773.89 |   |   |   |
| Testing and reconciliation to source | 147.05 | 66.05 | 213.1 | 9999.4 | 4491.4 | 14490.8 |   |   |   |
| Coordination and status | 58.82 | 26.42 | 85.24 | 6587.84 | 2959.04 | 9546.88 |   |   |   |
| Release and documentation | 35.292 | 15.852 | 51.144 | 3423.32 | 1537.64 | 4960.97 |   |   |   |
| Subtotal | 899.946 | 404.226 | 1304.17 | 77568.5 | 34327.2 | 111896 |   |   |   |
| Contingency | 179.989 | 80.8452 | 260.834 | 15513.7 | 6865.44 | 22379.1 |   |   |   |
| Total to approve | 1079.94 | 485.071 | 1565.01 | 93082.3 | 41192.6 | 134275 |   |   |   |
| Component hours by type |   |   |   |   |   |   |   |   |   |
| Type | Phase 1 pieces | Phase 2 pieces | Phase 1 hours | Phase 2 hours | Total hours |   |   |   |   |
| Nightly feed | 11 | 2 | 144.2 | 69.2 | 213.4 |   |   |   |   |
| New dimension | 4 | 1 | 94 | 13 | 107 |   |   |   |   |
| Existing dimension, reused | 4 | 0 | 12 | 0 | 12 |   |   |   |   |
| New fact table | 4 | 1 | 210 | 46 | 256 |   |   |   |   |
| History load | 0 | 3 | 0 | 72 | 72 |   |   |   |   |
| Report | 5 | 2 | 96 | 56 | 152 |   |   |   |   |
| Access group | 2 | 1 | 16 | 8 | 24 |   |   |   |   |
| Environment setup | 1 | 0 | 16 | 0 | 16 |   |   |   |   |
| Total | 31 | 10 | 588.2 | 264.2 | 852.4 |   |   |   |   |

**Sheet: Schedule**

| Schedule |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Hours with contingency, against the hours each person has free (guide section 6). Day-by-day arithmetic is on the Calendar tab. |   |   |   |   |   |   |   |
| Milestones |   |   |   |   |   |   |   |
| Milestone | Who |   | Phase 1 | Phase 2 | How it is worked out |   |   |
| Requirements and design starts | Vikram, data architect |   | 2027-01-25 | 2027-03-01 | Phase 2 requirements run March to May so the build can start without a gap |   |   |
| Requirements signed off by | Cynthia (Phase 1), Frank (Phase 2) |   | 2027-02-26 | 2027-05-28 | Phase 2: a week before the build needs it |   |   |
| Build starts | Tariq |   | 2027-03-01 | 2027-06-07 | Phase 2 starts as Phase 1 goes to acceptance, at half time |   |   |
| Tariq's last table is loaded | Tariq |   | 2027-06-01 | 2027-08-11 | Hours with contingency used up against free hours, day by day |   |   |
| Last report finished | Jacob |   | 2027-06-04 | 2027-08-13 | Friday of the same week |   |   |
| User acceptance starts | Cynthia (1), Frank (2) |   | 2027-06-07 | 2027-08-16 | The following Monday |   |   |
| User acceptance ends | Cynthia (1), Frank (2) |   | 2027-06-18 | 2027-08-27 | Two weeks |   |   |
| Released to users | Ronald |   | 2027-06-21 | 2027-08-30 | Next working day outside the 10th to the 20th |   |   |
| Tariq's build order |   |   |   |   |   |   |   |
| Piece | Type | ID | Hours with contingency | Running total, by phase | Loaded by | Phase | Why here |
| Month (DimDate) | Existing dimension, reused | D06 | 2.4 | 2.4 | 2027-03-01 | 1 |   |
| Fund (DimFund) | Existing dimension, reused | D07 | 2.4 | 4.8 | 2027-03-01 | 1 |   |
| Local (DimLocal) | Existing dimension, reused | D08 | 2.4 | 7.2 | 2027-03-02 | 1 |   |
| Member (DimMember) | Existing dimension, reused | D09 | 2.4 | 9.6 | 2027-03-02 | 1 |   |
| dbo.EMPLOYER | Nightly feed | F01 | 7.2 | 16.8 | 2027-03-03 | 1 |   |
| dbo.EMPLOYER\_AGREEMENT | Nightly feed | F02 | 7.2 | 24 | 2027-03-04 | 1 |   |
| dbo.CONTRIB\_RATE | Nightly feed | F03 | 7.2 | 31.2 | 2027-03-05 | 1 |   |
| dbo.WORK\_CLASS | Nightly feed | F04 | 7.2 | 38.4 | 2027-03-08 | 1 |   |
| dbo.REMIT\_HDR | Nightly feed | F05 | 7.2 | 45.6 | 2027-03-10 | 1 |   |
| dbo.REMIT\_DTL | Nightly feed | F06 | 14.4 | 60 | 2027-03-12 | 1 |   |
| Counsel referral workbook | Nightly feed | F13 | 40.32 | 100.32 | 2027-03-22 | 1 | Early, so counsel names can be matched to employers |
| Employer | New dimension | D01 | 38.4 | 138.72 | 2027-03-30 | 1 |   |
| Bargaining agreement | New dimension | D02 | 24 | 162.72 | 2027-04-05 | 1 |   |
| Work classification | New dimension | D03 | 12 | 174.72 | 2027-04-07 | 1 |   |
| Hours and contributions reported | New fact table | T01 | 36 | 210.72 | 2027-04-14 | 1 | First subject Jacob can work with |
| dbo.CASH\_RCPT | Nightly feed | F07 | 7.2 | 217.92 | 2027-04-16 | 1 |   |
| dbo.RCPT\_ALLOC | Nightly feed | F08 | 14.4 | 232.32 | 2027-04-20 | 1 |   |
| Delinquency stage | New dimension | D04 | 12 | 244.32 | 2027-04-22 | 1 |   |
| Delinquency position | New fact table | T04 | 57.6 | 301.92 | 2027-05-05 | 1 | Cynthia's must-have comes before the lockbox work |
| dbo.LD\_ASSESS | Nightly feed | F09 | 7.2 | 309.12 | 2027-05-06 | 1 |   |
| Damages and interest | New fact table | T03 | 19.2 | 328.32 | 2027-05-11 | 1 |   |
| Lockbox file LBX\_yyyymmdd.txt | Nightly feed | F12 | 40.32 | 368.64 | 2027-05-19 | 1 | Last, so a late bank file cannot hold up delinquency |
| Receipts | New fact table | T02 | 57.6 | 426.24 | 2027-06-01 | 1 | Finishes Phase 1 |
| tblAudit | Nightly feed | F10 | 40.32 | 40.32 | 2027-06-22 | 2 | Frank's audits first |
| tblFinding | Nightly feed | F11 | 40.32 | 80.64 | 2027-06-30 | 2 |   |
| Auditor | New dimension | D05 | 12 | 92.64 | 2027-07-05 | 2 |   |
| Payroll audit findings | New fact table | T05 | 36 | 128.64 | 2027-07-16 | 2 |   |
| CM\_EMPLOYER 2020 to 2022 | History load | H01 | 24 | 152.64 | 2027-07-26 | 2 | Older years last; report F goes out with them |
| CM\_REMIT 2020 to 2022 | History load | H02 | 24 | 176.64 | 2027-08-03 | 2 |   |
| CM\_RECEIPT 2020 to 2022 | History load | H03 | 24 | 200.64 | 2027-08-11 | 2 |   |
| Does everyone have the hours? |   |   |   |   |   |   |   |
| Person | Window | Phase | From | To | Hours needed | Hours free | Result |
| Tariq Morgan | Build | 1 | 2027-03-01 | 2027-06-04 | 426.24 | 448 | Fits, 95% of free hours |
| Tariq Morgan | Build, half time during Phase 1 acceptance | 2 | 2027-06-07 | 2027-08-13 | 200.64 | 211.2 | Fits, 95% of free hours |
| Jacob Cox | Layouts from late March, then reports | 1 | 2027-03-22 | 2027-06-04 | 158.4 | 176 | Fits, 90% of free hours |
| Jacob Cox | Reports | 2 | 2027-06-07 | 2027-08-13 | 79.2 | 147.2 | Fits, 54% of free hours |
| Data architect | Design, then support through acceptance | 1 | 2027-01-25 | 2027-06-18 | 108.775 | 292 | Fits, 37% of free hours |
| Data architect | Design and support | 2 | 2027-03-01 | 2027-08-27 | 25.1112 | 312 | Fits, 8% of free hours |
| Ronald Gomez | Setup, security, release | 1 | 2027-01-25 | 2027-06-21 | 54.7752 | 161.6 | Fits, 34% of free hours |
| Ronald Gomez | Security, release | 2 | 2027-06-22 | 2027-08-30 | 16.7112 | 80 | Fits, 21% of free hours |
| Vikram Matthews | Requirements | 1 | 2027-01-25 | 2027-02-26 | 84.7008 | 100 | Fits, 85% of free hours |
| Vikram Matthews | Requirements, then code mapping | 2 | 2027-03-01 | 2027-08-13 | 52.4448 | 288 | Fits, 18% of free hours |
| Tamika Lucas | Testing beside the build, and acceptance | 1 | 2027-03-01 | 2027-06-18 | 176.46 | 256 | Fits, 69% of free hours |
| Tamika Lucas | Testing beside the build, and acceptance | 2 | 2027-06-21 | 2027-08-27 | 79.26 | 160 | Fits, 50% of free hours |
| Graciela Carpenter | Throughout | 1 | 2027-01-25 | 2027-06-21 | 70.584 | 106 | Fits, 67% of free hours |
| Graciela Carpenter | Throughout | 2 | 2027-06-22 | 2027-08-30 | 31.704 | 50 | Fits, 63% of free hours |

… (3 more rows in the original file)

**Sheet: Yearly and storage**

| Yearly running cost, licenses and storage |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Guide section 5. Prices from the 2027 price list, good through June 30, 2027. |   |   |   |   |   |   |   |
| Power BI Pro licenses to add |   |   |   |   |   |   |   |
| Group | Named users | Already have Pro | Logs in? | To add | Phase | Yearly cost | Note |
| Contribution Accounting | 17 | 4 | Yes | 13 | 1 | 2184 |   |
| Finance and Legal | 6 | 3 | Yes | 3 | 1 | 504 |   |
| Payroll Audit | 9 | 1 | Yes | 8 | 2 | 1344 | Added in August, after the quote lapses on June 30 |
| Trustees | 28 | 0 | No | 0 | 1 | 0 | PDF by email only, no license needed |
| Total | 60 | 8 |   | 24 |   | 4032 |   |
| Yearly running cost |   |   |   |   |   |   |   |
|   | Phase 1 only | Phase 2 adds | Both phases | Note |   |   |   |
| Power BI Pro licenses | 2688 | 1344 | 4032 | New money out the door |   |   |   |
| Support, hours | 58.82 | 26.42 | 85.24 | Component hours after the actuals adjustment, without contingency |   |   |   |
| Support, cost | 5176.16 | 2324.96 | 7501.12 | Internal time, at the 2027 ETL developer rate |   |   |   |
| Total each year | 7864.16 | 3668.96 | 11533.1 |   |   |   |   |
| In 2027 (part year) | 5439.16 | 2133.85 | 7573.01 | Licenses billed for a full year when added; support from each release date |   |   |   |
| Storage: raw size of the source data |   |   |   |   |   |   |   |
| Table or file | Rows | Bytes per row | Phase | Raw GB |   |   |   |
| dbo.EMPLOYER | 3412 | 388 | 1 | 0.0013 |   |   |   |
| dbo.EMPLOYER\_AGREEMENT | 5268 | 244 | 1 | 0.0013 |   |   |   |
| dbo.CONTRIB\_RATE | 18944 | 132 | 1 | 0.0025 |   |   |   |
| dbo.WORK\_CLASS | 186 | 96 | 1 | 0 |   |   |   |
| dbo.REMIT\_HDR | 412307 | 276 | 1 | 0.1138 |   |   |   |
| dbo.REMIT\_DTL | 14618420 | 212 | 1 | 3.0991 |   |   |   |
| dbo.CASH\_RCPT | 148216 | 228 | 1 | 0.0338 |   |   |   |
| dbo.RCPT\_ALLOC | 893540 | 118 | 1 | 0.1054 |   |   |   |
| dbo.LD\_ASSESS | 61077 | 256 | 1 | 0.0156 |   |   |   |
| tblAudit | 2140 | 410 | 2 | 0.0009 |   |   |   |
| tblFinding | 9873 | 305 | 2 | 0.003 |   |   |   |
| LBX\_yyyymmdd.txt (one year) | 29000 | 120 | 1 | 0.0035 |   |   |   |
| Referrals\_MMYYYY.xlsx | 487 | 290 | 1 | 0.0001 |   |   |   |
| CM\_EMPLOYER\_2020\_2022.csv | 3655 | 296 | 2 | 0.0011 |   |   |   |
| CM\_REMIT\_2020\_2022.csv | 7954112 | 164 | 2 | 1.3045 |   |   |   |
| CM\_RECEIPT\_2020\_2022.csv | 81930 | 172 | 2 | 0.0141 |   |   |   |
| Raw total, GB |   |   |   | 4.7001 |   |   |   |
| Space to allow, GB |   |   |   | 14.1002 |   |   |   |
| Storage: room on the servers |   |   |   |   |   |   |   |
| Server | Data volume GB | Used GB | Free GB after | Free share after | Enough? | One-time cost | Note |
| Production, SBS-DWPRD01 | 1500 | 1120 | 365.9 | 0.2439 | Yes | 0 | Full three times raw size, all 16 sources |
| Test, SBS-DWTST01 | 600 | 440 | 145.9 | 0.2432 | Yes | 0 | A full test load of both phases fits |

**Sheet: Options and what-ifs**

| Options and what-ifs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| What we looked at, and how far the number moves. |   |   |   |   |   |   |
| Options |   |   |   |   |   |   |
| Option | Hours | Cost | Against \$110,000 | Priority 1 ready | Everything ready | Our view |
| 1. Two phases, Priority 1 first (recommended) | 1565.01 | 134275 | -24274.9 | 2027-06-21 | 2027-08-30 | Meets June 30 for everything Cynthia marked Priority 1. Frank has agreed to come second. |
| 2. Everything in one release | 1565.01 | 134275 | -24274.9 | 2027-08-09 | 2027-08-09 | Same cost. All of it lands sooner than option 1 finishes, but Cynthia has nothing for June 30 or the July trustee meetings. |
| 3. Phase 1 only | 1079.94 | 93082.3 | 16917.7 | 2027-06-21 | Not delivered | Inside the money set aside. No payroll audit, no hours drop-off report, nothing before July 2022. |
| 4. Add an agency ETL developer for Phase 2 work | 1565.01 | 143103 | -33103 | 2027-06-21 | Not before July | Costs more and still does not make June 30 safe: see the two lines below. |
| Option 4: Jacob, hours needed March 1 to June 4, and hours free | 237.6 | 224 | Short, even starting reports on the first day of the build |   |   |   |
| Option 4: Tamika, hours needed March 1 to June 18, and hours free | 255.72 | 256 | Every free hour used, nothing to spare |   |   |   |
| Why it does not all fit by June 30 |   |   |   |   |   |   |
| Tariq's hours needed for everything, with contingency | 626.88 |   |   |   |   |   |
| His free hours, March 1 to June 30, with no time left for acceptance | 563.2 |   |   |   |   |   |
| Short by | 63.68 |   |   |   |   |   |
| If the contingency turns out different |   |   |   |   |   |   |
| Contingency | Share | Phase 1 cost | Phase 2 cost | Total cost | Against \$110,000 | When |
| None of it used | 0 | 77568.5 | 34327.2 | 111896 | -1895.74 | Best case. Still over the money set aside for both phases |
| Requirements signed off | 0.1 | 85325.4 | 37759.9 | 123085 | -13085.3 | Guide rate once Cynthia and Frank sign. Re-forecast then |
| This estimate | 0.2 | 93082.3 | 41192.6 | 134275 | -24274.9 | Sources profiled, requirements not yet signed off |
| A source we had not profiled | 0.35 | 104718 | 46341.7 | 151059 | -41059.2 | Would apply if a new source were added unseen |
| If the scope changes (cost with added activities and contingency) |   |   |   |   |   |   |
| Change | Component hours | Cost | Note |   |   |   |
| One more simple report | 10 | 1501.68 |   |   |   |   |
| One more medium report | 20 | 3003.36 |   |   |   |   |
| One more complex report | 36 | 5406.05 |   |   |   |   |
| Trustee summary turns out complex, not medium | 16 | 2402.69 | If each page draws on hours, receipts and delinquency |   |   |   |
| One more file or spreadsheet source | 34.6 | 5464.13 |   |   |   |   |
| Guide hours used without the actuals adjustment | -50.4 | -7931.35 | What the 2024 guide alone would have missed, all of it on files, spreadsheets, Access and archives |   |   |   |
| If Phase 1 slips |   |   |   |   |   |   |
| Weeks lost, build or acceptance | Acceptance ends | Released | What it means |   |   |   |
| 0 | 2027-06-18 | 2027-06-21 | Plan |   |   |   |
| 1 | 2027-06-25 | 2027-06-28 | Still by June 30. This is all the slack there is |   |   |   |
| 2 | 2027-07-02 | 2027-07-06 | Misses June 30, ahead of the trustee meetings in the second half of July |   |   |   |
| 3 | 2027-07-09 | 2027-07-21 | Pushed past the July posting window, into the trustee meetings |   |   |   |

**Sheet: Scope**

| What each phase delivers |   |   |   |   |   |
|---|---|---|---|---|---|
| Needs, reports and user groups from the request form, with the date each arrives. |   |   |   |   |   |
| Needs |   |   |   |   |   |
| No. | Need | Who | Phase | Arrives | Note |
| 1 | See which employers are delinquent, by fund, local and month, with stage and counsel status | Contribution Accounting, Legal | 1 | 2027-06-21 | Counsel status refreshes monthly, when the workbook arrives |
| 2 | Hours reported and contributions owed at the agreement rate, down to the member | Contribution Accounting | 1 | 2027-06-21 |   |
| 3 | Money received and how applied, with unposted lockbox deposits | Contribution Accounting, Finance | 1 | 2027-06-21 | Unposted lockbox from go-live on |
| 4 | Liquidated damages and interest, with waiver reason | Contribution Accounting, Legal | 1 | 2027-06-21 | Waiver reason is blank on 312 old rows |
| 5 | Monthly summary for each board of trustees | Trustees, 14 boards | 1 | 2027-06-21 | In time for the July meetings |
| 6 | Payroll audits from opening to collection | Payroll Audit | 2 | 2027-08-30 | Frank agreed this can follow |
| 7 | Employers whose hours have dropped off | Payroll Audit | 2 | 2027-08-30 | Held for the older years, as Frank asked |
| 8 | Back to January 2020 | Payroll Audit, Legal | 2 | 2027-08-30 | Hours, contributions and receipts only: that is what the archive holds |
| Reports |   |   |   |   |   |
|   | Report | Grade | Phase | Arrives | Note |
|   | A. Delinquency dashboard | Complex | 1 | 2027-06-21 | Three fact tables on one page |
|   | B. Employer profile | Medium | 1 | 2027-06-21 | Two fact tables |
|   | C. Damages and interest register | Simple | 1 | 2027-06-21 | List from one fact table |
|   | D. Unposted receipts list | Simple | 1 | 2027-06-21 | List from one fact table |
|   | E. Trustee monthly summary | Medium | 1 | 2027-06-21 | Graded as a print layout. Complex if Cynthia wants all three subjects on the page; see Options and what-ifs |
|   | F. Hours drop-off report | Complex | 2 | 2027-08-30 | Year against year, with flags |
|   | G. Payroll audit tracker | Medium | 2 | 2027-08-30 | Click through to detail |
| User groups |   |   |   |   |   |
|   | Group | What they see | Phase | Arrives | Note |
|   | Contribution Accounting (17) | Everything, with member detail | 1 | 2027-06-21 |   |
|   | Finance and Legal (6) | Everything except member detail | 1 | 2027-06-21 |   |
|   | Payroll Audit (9) | Assigned funds only, with member detail | 2 | 2027-08-30 |   |
|   | Trustees (28) | PDF by email from Contribution Accounting | 1 | 2027-06-21 | No login, so no access group and no license |
|   | Phases here follow the request form. If you move a component on the Components tab, update this page to match. |   |   |   |   |

**Sheet: Assumptions and notes**

| Assumptions and notes for the data team |   |   |   |
|---|---|---|---|
| Judgment calls behind the numbers, and where each came from. |   |   |   |
|   | Subject | What we assumed or found | Source |
| 1 | Employer matching | Counted once, complex, in Phase 1: counsel uses names. The matching table is built with room for the Access EINs and ContribMaster numbers that arrive in Phase 2. | Intake notes; guide section 2 |
| 2 | People needed to settle mismatches | 71 counsel names, 64 audit EINs, 38 EINs on two employer numbers, and 57 closed employers with no crosswalk. Tariq builds the match; Contribution Accounting and Payroll Audit decide the ones it cannot. Their time is not priced. | Source profile |
| 3 | CONTRIB\_RATE | Counted as a feed, and used to price hours inside the hours table. Not a separate dimension. | Intake notes |
| 4 | Delinquency position | Complex on two counts: month-end snapshot and two systems. Worked from the TrustPoint receipt tables, so it does not wait for the lockbox. | Intake notes |
| 5 | "March the way March looked" | Holds from the first month-end after release (June 2027). Earlier month-ends can be recalculated, but TrustPoint overwrites reallocated receipts, so they may not match what was printed then. | Source profile, RCPT\_ALLOC |
| 6 | Older years | The archive has employers, remittances and receipts. It has no damages, no counsel stages, no month-end balances. We also assume no agreement rates before July 2022, so older years show contributions reported, not owed. | Source profile, archive files |
| 7 | Trustee summary | Graded medium, for its print layout. The form does not say what is on the page. Look at it with Cynthia in February. If it becomes complex, see Options and what-ifs. | Request form section 3; intake notes |
| 8 | Access groups | Three. Trustees do not log in. | Request form section 4 |
| 9 | Actuals | Complex feeds run 40% over guide and history loads 25% over, across closed projects. Every other component and grade is within 15%. Open project left out. | Guide section 2; actuals log |
| 10 | Contingency | 20%. It drops to 10% when detailed requirements are signed off, so re-forecast then. | Guide section 4 |
| 11 | Rates | 2027 for all work. If Phase 2 ran into 2028 the rate would change. | Rates sheet |
| 12 | Phase 2 start | Begins June 7 at half of Tariq's time, full time from June 21. His hours drop from 32 to 20 a week in July and August. | Judgment; availability sheet |
| 13 | If Phase 2 money comes later | Approval by April 30 still holds the Phase 2 date: Vikram needs about 38 hours in May for requirements and has 12 a week. | Hours and cost; availability sheet |
| 14 | Acceptance dates | Phase 1 acceptance (June 7 to 18) overlaps remittance posting from the 10th. Cynthia needs to name testers who can be spared. Phase 2 acceptance (August 16 to 27) falls in summer field audits, same question for Frank. | Guide section 6; request form section 5 |
| 15 | Claims feed upgrade | Open, with 51 of 110 guide hours logged. If it runs past February 26, our build starts late by the same amount. | Actuals log; availability sheet |
| 16 | One ETL developer | There is no cover for Tariq in this plan. | Availability sheet |
| 17 | What the \$110,000 covers | Internal staff time only, per the form. Licenses and yearly support are shown apart and have no budget yet. | Request form section 5 |
| 18 | Storage | About 14 GB needed. Both servers stay above 20% free. Nothing to buy. Lockbox sized at one year. | Source profile, servers |
| 19 | License quotes | Good through June 30, 2027. The eight Payroll Audit licenses are bought in August, so that price could change. | Price list |
| 20 | Left out | Employer portal, reciprocity hours, withdrawal liability, replacing the Access database, unposted lockbox history before go-live, emailing the trustee PDFs. | Intake notes |

**Sheet: Guide and actuals**

| Guide hours checked against actuals |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Guide v2.3 section 2, adjusted by its own rule: closed projects only, more than 15% off, ratio rounded to the nearest 0.05. |   |   |   |   |   |   |   |   |   |   |   |   |
| Component | Grade | Guide builder hours | Architect hours | Other hours | Other role | Closed: guide hrs | Closed: actual hrs | Actual / guide | More than 15% off? | Factor used | Adjusted builder hours | Note |
| Nightly feed | Simple | 6 | 1 | 0 |   | 156 | 155 | 0.9936 | No | 1 | 6 |   |
| Nightly feed | Medium | 12 | 1 | 0 |   | 84 | 86 | 1.0238 | No | 1 | 12 |   |
| Nightly feed | Complex | 24 | 1 | 0 |   | 312 | 437 | 1.4006 | Yes | 1.4 | 33.6 | Over on all four closed projects that had them: files, spreadsheets, Access. |
| New dimension | Simple | 10 | 3 | 0 |   | 70 | 69 | 0.9857 | No | 1 | 10 |   |
| New dimension | Medium | 20 | 6 | 0 |   | 120 | 120 | 1 | No | 1 | 20 |   |
| New dimension | Complex | 32 | 10 | 0 |   | 96 | 98 | 1.0208 | No | 1 | 32 |   |
| Existing dimension, reused | - | 2 | 1 | 0 |   | 42 | 44 | 1.0476 | No | 1 | 2 |   |
| New fact table | Simple | 16 | 4 | 8 | BI | 48 | 48 | 1 | No | 1 | 16 |   |
| New fact table | Medium | 30 | 8 | 8 | BI | 180 | 178 | 0.9889 | No | 1 | 30 |   |
| New fact table | Complex | 48 | 12 | 8 | BI | 144 | 147 | 1.0208 | No | 1 | 48 |   |
| History load | - | 16 | 0 | 4 | BA | 128 | 160 | 1.25 | Yes | 1.25 | 20 | Over on all three. Old codes did not map one to one. |
| Report | Simple | 10 | 0 | 0 |   | 120 | 119 | 0.9917 | No | 1 | 10 |   |
| Report | Medium | 20 | 0 | 0 |   | 200 | 199 | 0.995 | No | 1 | 20 |   |
| Report | Complex | 36 | 0 | 0 |   | 144 | 149 | 1.0347 | No | 1 | 36 |   |
| Access group | - | 6 | 0 | 2 | BI | 66 | 66 | 1 | No | 1 | 6 |   |
| Environment setup | - | 16 | 0 | 0 |   | 112 | 110 | 0.9821 | No | 1 | 16 |   |
| The open project (DT-26-07, claims feed upgrade) is left out: its hours are to date, not final. All seven closed projects closed after the guide was issued on March 4, 2024. |   |   |   |   |   |   |   |   |   |   |   |   |
| For the next version of the guide: 34 hours for a complex feed and 20 for a history load would match what we have been spending. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calendar**

| Calendar (working arithmetic) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per weekday. Free hours per week divided by five and spread evenly. Dates that run into 2028 use the 2027 hours. Holidays and time off are already out of the hours given. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Month | Architect | ETL | BI | DBA | BA | QA | Director | ETL, build from March | Running total | ETL, Phase 2 | Running total |
| 2027-01-25 | 1 | 4 | 1.6 | 2.4 | 1.6 | 4 | 1.6 | 1 | 0 | 0 | 0 | 0 |
| 2027-01-26 | 1 | 4 | 1.6 | 2.4 | 1.6 | 4 | 1.6 | 1 | 0 | 0 | 0 | 0 |
| 2027-01-27 | 1 | 4 | 1.6 | 2.4 | 1.6 | 4 | 1.6 | 1 | 0 | 0 | 0 | 0 |
| 2027-01-28 | 1 | 4 | 1.6 | 2.4 | 1.6 | 4 | 1.6 | 1 | 0 | 0 | 0 | 0 |
| 2027-01-29 | 1 | 4 | 1.6 | 2.4 | 1.6 | 4 | 1.6 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-01 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-02 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-03 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-04 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-05 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-08 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-09 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-10 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-11 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-12 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-15 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-16 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-17 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-18 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-19 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-22 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-23 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-24 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-25 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-02-26 | 2 | 4 | 2 | 2.4 | 1.6 | 4 | 2.4 | 1 | 0 | 0 | 0 | 0 |
| 2027-03-01 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 6.4 | 0 | 0 |
| 2027-03-02 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 12.8 | 0 | 0 |
| 2027-03-03 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 19.2 | 0 | 0 |
| 2027-03-04 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 25.6 | 0 | 0 |
| 2027-03-05 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 32 | 0 | 0 |
| 2027-03-08 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 38.4 | 0 | 0 |
| 2027-03-09 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 44.8 | 0 | 0 |
| 2027-03-10 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 51.2 | 0 | 0 |
| 2027-03-11 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 57.6 | 0 | 0 |
| 2027-03-12 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 64 | 0 | 0 |
| 2027-03-15 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 70.4 | 0 | 0 |
| 2027-03-16 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 76.8 | 0 | 0 |
| 2027-03-17 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 83.2 | 0 | 0 |
| 2027-03-18 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 89.6 | 0 | 0 |
| 2027-03-19 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 96 | 0 | 0 |
| 2027-03-22 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 102.4 | 0 | 0 |
| 2027-03-23 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 108.8 | 0 | 0 |
| 2027-03-24 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 115.2 | 0 | 0 |
| 2027-03-25 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 121.6 | 0 | 0 |
| 2027-03-26 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 128 | 0 | 0 |
| 2027-03-29 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 134.4 | 0 | 0 |
| 2027-03-30 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 140.8 | 0 | 0 |
| 2027-03-31 | 3 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 147.2 | 0 | 0 |
| 2027-04-01 | 4 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 153.6 | 0 | 0 |
| 2027-04-02 | 4 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 160 | 0 | 0 |
| 2027-04-05 | 4 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 166.4 | 0 | 0 |
| 2027-04-06 | 4 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 172.8 | 0 | 0 |
| 2027-04-07 | 4 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 179.2 | 0 | 0 |
| 2027-04-08 | 4 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 185.6 | 0 | 0 |
| 2027-04-09 | 4 | 2.4 | 6.4 | 3.2 | 1.6 | 2.4 | 3.2 | 1 | 6.4 | 192 | 0 | 0 |
| 2027-04-12 | 4 | 2.4 | 6.4 | 3.2 | 0 | 2.4 | 3.2 | 1 | 6.4 | 198.4 | 0 | 0 |
| 2027-04-13 | 4 | 2.4 | 6.4 | 3.2 | 0 | 2.4 | 3.2 | 1 | 6.4 | 204.8 | 0 | 0 |

… (263 more rows in the original file)

**Sheet: Actuals log**

| Project actuals log |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Copied unchanged from Project\_Actuals\_Log.xlsx (T. Morgan). |   |   |   |   |   |   |   |   |   |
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
