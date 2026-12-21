# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LinenPoint\_Interface\_and\_Report\_Inventory.xlsx

[Open the file](output/LinenPoint_Interface_and_Report_Inventory.xlsx) · Excel workbook, 19 KB

**Sheet: Read first**

| LinenPoint interface and report inventory |   |   |
|---|---|---|
| Red Mesa Linen Service. Companion to SOW BF-2026-0417. As of September 15, 2026. |   |   |
| One line for every LaundryTrak interface and report: what happens to it, who owns it at Red Mesa, and what is still open. Filter on "What happens" to see a group. |   |   |
| Interfaces | Lines | What it means |
| LinenPoint standard | 5 | Standard connection, included in SOW section 3. |
| Brightfold builds | 5 | Configured interface B-1 to B-5, included in SOW section 3. |
| RFID option | 1 | Needs Option 1, RFID Linen Pool. Not ordered yet. |
| Red Mesa builds | 4 | Brightfold delivers the B-6 extract. Red Mesa IT builds the output from it. |
| Retire | 1 | Not carried forward. |
| Total | 16 |   |
| Reports | Lines | What it means |
| LinenPoint library | 27 | In use. Replaced by the standard report named on the line. |
| Custom report | 10 | In use with no library match. These ten are the proposed list under SOW section 4 and use the full allowance. |
| RFID option | 3 | In use. Comes with Option 1, RFID Linen Pool. |
| Power BI | 2 | In use. Red Mesa IT provides it in Power BI. |
| Retire | 21 | Not carried forward. 19 were not run in the last 12 months. R-314 and R-418 are in use and their departments can do without them. |
| Total | 63 |   |
| Waiting on the Red Mesa steering committee, September 24, 2026: the RFID option, the 18 handhelds, the ten custom reports, and the go-live date. "First needed" is given relative to go-live so it holds for any date. |   |   |
| Red Mesa ref. is the issue or decision number in our scope and impact statement. |   |   |
| Red Mesa owner is the steering committee member for that department until the department names someone for daily questions. |   |   |
| IF-14 to IF-16 are new numbers. They were running but missing from the 2025 interface list. |   |   |
| RML-LT01 also runs seven jobs that are not interfaces: billing roll, report scheduler, reindex, temp purge, server backup, and two Windows maintenance tasks. They stop when the server is retired. Scheduled reports are marked on the Reports tab. |   |   |

**Sheet: Interfaces**

| Interfaces, LaundryTrak to LinenPoint |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 16 lines, as of September 15, 2026. From and To show the LinenPoint side. "Today" columns show LaundryTrak. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Interface | From | To | Method today | Frequency today | LT01 job | What happens | Replaced by | Built by | Red Mesa owner | Department | First needed | Notes | Open item | Open item owner |
| IF-01 | Soil and clean scales, Plant 1 | 4 floor scales | LinenPoint Soil &amp; Clean Weigh | Serial over TCP | Real time | None | LinenPoint standard | Scale gateway (SOW 3) | Brightfold | Maria Snyder | Production | Go-live | Gateway stores up to 8 hours of readings if the line drops. Indicators were replaced in 2022. | None |   |
| IF-02 | Soil and clean scales, Plant 2 | 2 floor scales | LinenPoint Soil &amp; Clean Weigh | Serial over TCP | Real time | None | LinenPoint standard | Scale gateway (SOW 3) | Brightfold | Maria Snyder | Production | Go-live | Same gateway setup as Plant 1. Plant 2 has one internet line. | Backup internet line for Plant 2 to be priced | Walter Lane |
| IF-03 | Invoice batch | LinenPoint Billing | Sage 100 | Flat file | Nightly, 12:15 AM | LT7\_SageInv\_Out | Brightfold builds | B-1 | Brightfold | Cynthia Harris | Accounting | Go-live | AR summary by invoice, GL by property class. Keep both. | LaundryTrak also feeds Sage until February billing is closed. Confirm invoice numbers cannot overlap | Debra Stephens |
| IF-04 | Payments and credit hold | Sage 100 | LinenPoint Billing | Flat file | Nightly, 5:00 AM | LT7\_SagePay\_In | Brightfold builds | B-2 | Brightfold | Cynthia Harris | Accounting | Go-live | The hold flag stops pack-out today. | Confirm the hold flag still stops pack-out in LinenPoint | Debra Stephens |
| IF-05 | EDI 810 invoices | LinenPoint Billing | 4 resort groups via VAN | X12 810 | Nightly, 1:00 AM | LT7\_EDI810 | Brightfold builds | B-3 | Brightfold | Debra Stephens | Billing | Go-live | Marisol, Corvane, Lucent Bay, Alderley. All four are in the SOW. | None |   |
| IF-06 | Delivery summary email | LinenPoint Routes &amp; Mobile Delivery | 23 properties | Email with PDF and CSV | Daily, 6:00 AM | LT7\_DelivSummary\_Email | Brightfold builds | B-4 | Brightfold | Jeanette Morgan | Customer Service | Go-live | Addresses are kept in props.txt on RML-LT01. Keep both the PDF and the CSV. | Clean address list to be supplied | Jeanette Morgan |
| IF-07 | Route handhelds | LinenPoint Routes &amp; Mobile Delivery | Driver handhelds | Cradle sync | Start and end of shift | None | LinenPoint standard | Mobile delivery app (SOW 3) | Brightfold | Duane Davis | Distribution | Go-live | Changes from end-of-shift sync to posting at each stop. 28 TC52 in service can run the app (5 need an Android update first). 18 TC51 in service cannot. | Confirm how the TC52 and TC53 post over cellular. 18 replacements are not ordered yet | Walter Lane |
| IF-08 | RFID tunnel readers | TagServer (Plant 1) | LinenPoint RFID Linen Pool | SQL insert | Every 5 minutes | None | RFID option | Option 1 tag reader connection | Brightfold | Maria Snyder | Linen Control | Go-live | SQL insert has to be replaced, since LinenPoint allows no direct database connection. TagServer keeps 30 days of raw reads. Pool balances are only in LaundryTrak and must convert. | Option 1 not ordered yet. Order is due by October 30, 2026 | Walter Lane |
| IF-09 | Next-day stops | LinenPoint Routes &amp; Mobile Delivery | FleetRoute (telematics) | SFTP, CSV | Nightly, 2:30 AM | LT7\_FleetRoute\_Out | Brightfold builds | B-5 | Brightfold | Duane Davis | Distribution | Go-live |   | None |   |
| IF-10 | Data warehouse load | B-6 extract | RMLDW on RML-SQL02 | SSIS, reads LaundryTrak tables | Nightly, 3:00 AM | LT7\_DW\_Copy | Red Mesa builds | B-6, then Red Mesa load | Brightfold (B-6), Red Mesa IT (load) | Walter Lane | Executive, IT | Go-live | Feeds the Power BI operations dashboard, used every morning. | Extract layout, delivery time and SFTP folder to be confirmed | Walter Lane |
| IF-11 | Bank lockbox | Bank | None | Flat file | Off since June 2023 | LT7\_Lockbox\_In (disabled) | Retire | None | None | Cynthia Harris | Accounting | Not needed | Not used since the bank changed in 2023. | None |   |
| IF-12 | Cart label printing | LinenPoint Pack-Out &amp; Cart | 11 Zebra label printers | Direct IP print | Real time | None | LinenPoint standard | Cart label print agent (SOW 3) | Brightfold | Maria Snyder | Production | Go-live | 7 printers at Plant 1, 4 at Plant 2. Printing stops if the internet is down. | Paper procedure for an outage | Maria Snyder |
| IF-13 | Sign-on | Red Mesa identity provider | LinenPoint | LDAP to Active Directory | At logon | None | LinenPoint standard | SAML single sign-on (SOW 3) | Brightfold | Walter Lane | IT | Testing | Named users only. Station operators use a personal PIN, not the shared station login. | Confirm a SAML identity provider is in place | Walter Lane |
| IF-14 | Pounds by operator and shift, for payroll | B-6 extract | Payroll folder on RML-FS01 | CSV file | Weekly, Monday 3:30 AM | LT7\_LbsShift\_PR | Red Mesa builds | B-6, then Red Mesa file | Brightfold (B-6), Red Mesa IT (file) | Samantha Luna | HR and Payroll | First Monday after go-live | Not on the 2025 list. Covers the prior week. Weekly incentive pay is loaded from this file. The file due on go-live morning still comes from LaundryTrak. | Confirm B-6 carries operator, shift and pounds, and arrives before the Monday run | Walter Lane |
| IF-15 | Monthly pounds and gallons file | B-6 extract | Marisol and Lucent Bay | SFTP | Monthly, 1st at 5:00 AM | LT7\_H2O\_per\_lb | Red Mesa builds | B-6, then Red Mesa file | Brightfold (B-6), Red Mesa IT (file) | Jeanette Morgan | Customer Service | 1st of the month after go-live | Not on the 2025 list. Used for the two resorts’ sustainability reports. The file covering the last LaundryTrak month still comes from LaundryTrak. | Find the source of the gallons figure and the receiving contacts | Walter Lane |
| IF-16 | Billing Recon.xlsm | B-6 extract | Billing workbook | Direct connection to the LaundryTrak database | Refreshed every morning | None | Red Mesa builds | B-6, then Red Mesa load | Brightfold (B-6), Red Mesa IT (load) | Debra Stephens | Billing | Go-live | Not on the 2025 list. Set up in 2019. Matches weights and counts to tickets. LinenPoint allows no direct connection, so it has to read the loaded extract. | Extract layout to be confirmed, then rebuild the queries | Walter Lane |

… (more columns in the original file)

**Sheet: Reports**

| LaundryTrak reports |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 63 lines. Usage is September 2025 through August 2026. Library matches are from SOW Exhibit A. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LT7 no. | Report | Department | Red Mesa owner | Runs, 12 mo. | Last run | Scheduled today | What happens | Replaced by | Built by | First needed | Notes | Open item | Open item owner | Due | Red Mesa ref. |
| R-101 | Daily Pounds Processed by Plant | Production | Maria Snyder | 412 | 2026-08-31 | Yes | LinenPoint library | LP-110 Production Summary | Brightfold | Go-live |   | Send recipients and run time | Walter Lane | 2026-10-30 | Issue 13 |
| R-102 | Soil Weight by Customer | Production | Maria Snyder | 365 | 2026-08-31 | Yes | LinenPoint library | LP-112 Soil Receipts by Account | Brightfold | Go-live |   | Send recipients and run time | Walter Lane | 2026-10-30 | Issue 13 |
| R-103 | Clean Weight by Customer | Production | Maria Snyder | 365 | 2026-08-31 | Yes | LinenPoint library | LP-113 Clean Weight by Account | Brightfold | Go-live |   | Send recipients and run time | Walter Lane | 2026-10-30 | Issue 13 |
| R-104 | Washer Load Log | Production | Maria Snyder | 188 | 2026-08-30 | No | LinenPoint library | LP-118 Load Detail | Brightfold | Go-live |   | None |   |   |   |
| R-105 | Ironer Line Output | Production | Maria Snyder | 0 | 2023-08-23 | No | Retire | None | None | Not needed | Not run in the last 12 months. | None |   |   |   |
| R-107 | Pounds per Operator Hour by Shift | Production | Maria Snyder | 731 | 2026-08-31 | Yes | Custom report | Custom report, SOW section 4 | Brightfold | Go-live | Run twice a day, at shift level. Runs on a schedule today. | Agree how pounds are credited to operators, then supply a sample | Walter Lane | 2026-10-16 | Issue 5 |
| R-109 | Finishing Backlog | Production | Maria Snyder | 243 | 2026-08-31 | No | LinenPoint library | LP-131 Work in Process | Brightfold | Go-live |   | None |   |   |   |
| R-112 | Rewash Rate by Wash Formula | Production | Maria Snyder | 52 | 2026-08-26 | Yes | Custom report | Custom report, SOW section 4 | Brightfold | Go-live | By wash formula, weekly. Runs on a schedule today. | Supply a sample and definition | Maria Snyder | 2026-10-16 | Issue 8 |
| R-113 | Dryer Cycle Exceptions | Production | Maria Snyder | 0 | 2019-08-06 | No | Retire | None | None | Not needed | Not run in the last 12 months. | None |   |   |   |
| R-118 | Soil to Clean Weight Variance | Production | Maria Snyder | 248 | 2026-08-31 | No | Custom report | Custom report, SOW section 4 | Brightfold | Go-live | Used to find scale problems and missing carts. | Supply a sample and definition | Maria Snyder | 2026-10-16 | Issue 8 |
| R-121 | Mending Tickets Open | Production | Maria Snyder | 0 | 2023-04-09 | No | Retire | None | None | Not needed | Not run in the last 12 months. | None |   |   |   |
| R-122 | Mending Cost Recap | Production | Maria Snyder | 0 | 2023-11-11 | No | Retire | None | None | Not needed | Not run in the last 12 months. | None |   |   |   |
| R-201 | Route Manifest | Distribution | Duane Davis | 2196 | 2026-08-31 | Yes | LinenPoint library | LP-201 Route Manifest | Brightfold | Go-live |   | Send recipients and run time | Walter Lane | 2026-10-30 | Issue 13 |
| R-202 | Stop Detail by Route | Distribution | Duane Davis | 640 | 2026-08-31 | No | LinenPoint library | LP-203 Stop Detail | Brightfold | Go-live |   | None |   |   |   |
| R-203 | Driver Settlement | Distribution | Duane Davis | 261 | 2026-08-31 | Yes | LinenPoint library | LP-207 Driver Day Close | Brightfold | Go-live |   | Send recipients and run time | Walter Lane | 2026-10-30 | Issue 13 |
| R-204 | Cart Return Aging by Route | Distribution | Duane Davis | 51 | 2026-08-31 | No | Custom report | Custom report, SOW section 4 | Brightfold | Go-live | Ages carts not yet returned, by route. | Open cart balances are not named in SOW section 5. Confirm they convert | Walter Lane | 2026-10-23 | Issue 11 |
| R-206 | Missed Stop Log | Distribution | Duane Davis | 97 | 2026-08-26 | No | LinenPoint library | LP-209 Stop Exceptions | Brightfold | Go-live |   | None |   |   |   |
| R-208 | Route Profitability | Distribution | Duane Davis | 0 | 2023-01-28 | No | Retire | None | None | Not needed | Not run in the last 12 months. LP-220 Route Margin exists if ever wanted. No setup or testing. | None |   |   |   |
| R-209 | Vehicle Load Weight | Distribution | Duane Davis | 365 | 2026-08-31 | Yes | LinenPoint library | LP-136 Load Weight by Vehicle | Brightfold | Go-live |   | Send recipients and run time | Walter Lane | 2026-10-30 | Issue 13 |
| R-210 | Holiday Route Swap Sheet | Distribution | Duane Davis | 0 | 2024-12-06 | No | Retire | None | None | Not needed | Not run in the last 12 months. | Confirm it can go. Seasonal, last run December 2024 | Duane Davis | 2026-10-16 | Issue 8 |
| R-211 | Short Delivery Exceptions by Route | Distribution | Duane Davis | 301 | 2026-08-31 | No | Custom report | Custom report, SOW section 4 | Brightfold | Go-live |   | Supply a sample and definition | Duane Davis | 2026-10-16 | Issue 8 |
| R-215 | Dock Door Load Sequence | Distribution | Duane Davis | 364 | 2026-08-31 | Yes | Custom report | Custom report, SOW section 4 | Brightfold | Go-live | The dock loads from this sheet. Needed on the first night. Runs on a schedule today. | Supply a sample and definition | Duane Davis | 2026-10-16 | Issue 8 |
| R-217 | Handheld Sync Errors | Distribution | Duane Davis | 143 | 2026-08-28 | No | LinenPoint library | LP-290 Device Sync Log | Brightfold | Go-live | Device sync changes with the mobile app (IF-07). | None |   |   |   |
| R-301 | Customer Master List | Customer Service | Jeanette Morgan | 22 | 2026-08-05 | No | LinenPoint library | LP-301 Account List | Brightfold | Go-live |   | None |   |   |   |
| R-302 | Contract Price List | Customer Service | Jeanette Morgan | 31 | 2026-08-05 | No | LinenPoint library | LP-304 Contract Pricing | Brightfold | Go-live |   | None |   |   |   |
| R-303 | Delivery History by Property | Customer Service | Jeanette Morgan | 884 | 2026-08-31 | No | LinenPoint library | LP-215 Delivery History | Brightfold | Go-live | Shows the 24 months that convert. Older years come from the Red Mesa archive. | None |   |   |   |
| R-305 | Open Service Requests | Customer Service | Jeanette Morgan | 255 | 2026-08-31 | Yes | LinenPoint library | LP-310 Service Cases | Brightfold | Go-live |   | Send recipients and run time | Walter Lane | 2026-10-30 | Issue 13 |
| R-306 | Quote Worksheet | Sales | Jeanette Morgan | 0 | 2024-08-04 | No | Retire | None | None | Not needed | Not run in the last 12 months. LP-315 Quote exists if ever wanted. No setup or testing. | None |   |   |   |
| R-307 | Contract Expiration | Sales | Jeanette Morgan | 12 | 2026-08-08 | Yes | LinenPoint library | LP-306 Contract Renewals | Brightfold | Go-live |   | Send recipients and run time | Walter Lane | 2026-10-30 | Issue 13 |
| R-309 | Property Par vs Delivered | Customer Service | Jeanette Morgan | 212 | 2026-08-31 | No | Custom report | Custom report, SOW section 4 | Brightfold | Go-live | Shows a property running low. | Par levels are not named in SOW section 5. Confirm they convert | Walter Lane | 2026-10-23 | Issue 11 |
| R-311 | Stockroom Issue Slip | Customer Service | Jeanette Morgan | 0 | 2019-06-11 | No | Retire | None | None | Not needed | Not run in the last 12 months. | None |   |   |   |
| R-312 | Customer Mailing Labels | Customer Service | Jeanette Morgan | 0 | 2019-10-09 | No | Retire | None | None | Not needed | Not run in the last 12 months. | None |   |   |   |
| R-314 | Event Linen Add-On Recap | Customer Service | Jeanette Morgan | 47 | 2026-08-30 | No | Retire | None | None | Not needed | In use, but repeats what is keyed in the event sheet. Customer Service can do without it. | None |   |   |   |
| R-401 | Invoice Register | Billing | Debra Stephens | 61 | 2026-08-25 | No | LinenPoint library | LP-401 Invoice Register | Brightfold | First month-end |   | None |   |   |   |
| R-402 | Invoice Print | Billing | Debra Stephens | 1466 | 2026-08-31 | No | LinenPoint library | LP-400 Invoice | Brightfold | Go-live |   | None |   |   |   |
| R-403 | Unbilled Deliveries | Billing | Debra Stephens | 148 | 2026-08-30 | No | LinenPoint library | LP-405 Unbilled Activity | Brightfold | Go-live |   | None |   |   |   |
| R-404 | AR Aging | Accounting | Cynthia Harris | 104 | 2026-08-31 | Yes | LinenPoint library | LP-420 Receivables Aging | Brightfold | Go-live |   | Send recipients and run time | Walter Lane | 2026-10-30 | Issue 13 |
| R-405 | Sales Tax by Jurisdiction | Accounting | Cynthia Harris | 12 | 2026-08-07 | No | LinenPoint library | LP-430 Tax Summary | Brightfold | First month-end |   | None |   |   |   |
| R-406 | Minimum Pound Shortfall Worksheet | Billing | Debra Stephens | 12 | 2026-08-09 | No | Custom report | Custom report, SOW section 4 | Brightfold | First month-end | Invoices cannot go out without it. | Minimum-pound terms are not named in SOW section 5. Confirm they convert | Walter Lane | 2026-10-23 | Issue 11 |
| R-407 | Statement Print | Billing | Debra Stephens | 12 | 2026-08-10 | No | LinenPoint library | LP-402 Statement | Brightfold | First month-end |   | None |   |   |   |
| R-408 | Lockbox Exceptions | Accounting | Cynthia Harris | 0 | 2024-04-12 | No | Retire | None | None | Not needed | Not run in the last 12 months. | None |   |   |   |
| R-409 | Customer Credit Hold List | Accounting | Cynthia Harris | 250 | 2026-08-31 | Yes | LinenPoint library | LP-424 Accounts on Hold | Brightfold | Go-live | Pairs with IF-04. | Send recipients and run time | Walter Lane | 2026-10-30 | Issue 13 |
| R-410 | Price Change Audit | Accounting | Cynthia Harris | 14 | 2026-08-07 | No | LinenPoint library | LP-308 Price Change History | Brightfold | Go-live |   | None |   |   |   |
| R-411 | Fuel and Energy Surcharge Worksheet | Billing | Debra Stephens | 12 | 2026-08-03 | No | Custom report | Custom report, SOW section 4 | Brightfold | First month-end | Invoices cannot go out without it. | Surcharge terms are not named in SOW section 5. Confirm they convert | Walter Lane | 2026-10-23 | Issue 11 |
| R-413 | Commission by Rep | Sales | Jeanette Morgan | 0 | 2020-12-14 | No | Retire | None | None | Not needed | Not run in the last 12 months. LP-440 Sales by Rep exists if ever wanted. No setup or testing. | None |   |   |   |
| R-415 | Volume Rebate Accrual, Year-End | Accounting | Cynthia Harris | 1 | 2026-01-14 | No | Custom report | Custom report, SOW section 4 | Brightfold | First January after go-live | Run once a year, in January. Drives the resort rebate checks. | Rebate terms are not named in SOW section 5. Confirm they convert | Walter Lane | 2026-10-23 | Issue 11 |
| R-416 | GL Distribution | Accounting | Cynthia Harris | 24 | 2026-08-07 | No | LinenPoint library | LP-435 GL Summary | Brightfold | First month-end |   | None |   |   |   |
| R-418 | Credit Memos by Reason | Billing | Debra Stephens | 26 | 2026-08-04 | No | Retire | None | None | Not needed | In use, but only to check the recon workbook. Billing can do without it. | The report can go, but the six credit reason codes must carry over | Debra Stephens | 2026-10-16 | Issue 9 |
| R-419 | Invoice Print (old form) | Billing | Debra Stephens | 0 | 2019-10-14 | No | Retire | None | None | Not needed | Not run in the last 12 months. LP-400 Invoice exists if ever wanted. No setup or testing. | None |   |   |   |
| R-421 | Finance Charge Recap | Accounting | Cynthia Harris | 0 | 2020-04-01 | No | Retire | None | None | Not needed | Not run in the last 12 months. LP-426 Finance Charges exists if ever wanted. No setup or testing. | None |   |   |   |
| R-422 | Revenue by Property Class | Executive | Delia Wood | 2 | 2026-04-09 | No | Power BI | Power BI view on the warehouse | Red Mesa IT | Go-live | Nothing for Brightfold to build. | Depends on the new warehouse load (IF-10) | Walter Lane | 2026-10-23 | Issue 10 |
| R-501 | Monthly Sales Summary | Executive | Delia Wood | 14 | 2026-08-04 | No | LinenPoint library | LP-501 Sales Summary | Brightfold | Go-live |   | None |   |   |   |
| R-502 | Year over Year Pounds | Executive | Delia Wood | 0 | 2024-10-04 | No | Retire | None | None | Not needed | Not run in the last 12 months. LP-116 Pounds Trend exists if ever wanted. No setup or testing. | None |   |   |   |
| R-509 | Weekly Ops Flash | Executive | Delia Wood | 52 | 2026-08-31 | Yes | Power BI | Power BI view on the warehouse | Red Mesa IT | Go-live | Nothing for Brightfold to build. | Depends on the new warehouse load (IF-10) | Walter Lane | 2026-10-23 | Issue 10 |
| R-510 | Board Packet Cover | Executive | Delia Wood | 0 | 2024-03-06 | No | Retire | None | None | Not needed | Not run in the last 12 months. | None |   |   |   |
| R-601 | Pool Inventory by Property | Linen Control | Maria Snyder | 118 | 2026-08-28 | Yes | RFID option | LP-601 Pool Balance | Brightfold | Go-live | Runs on a schedule today. | Option 1 not ordered yet. Order is due by October 30, 2026 | Walter Lane | 2026-10-30 | Decision 2 |
| R-603 | Customer-Owned Goods Loss Statement | Linen Control | Maria Snyder | 36 | 2026-08-12 | No | RFID option | LP-604 Loss Statement | Brightfold | First month-end | Monthly statement to Marisol, Corvane and Lucent Bay. Required by contract. | Option 1 not ordered yet. Order is due by October 30, 2026 | Walter Lane | 2026-10-30 | Decision 2 |

… (6 more rows in the original file)

## LinenPoint\_Scope\_and\_Impact\_Statement.docx

[Open the file](output/LinenPoint_Scope_and_Impact_Statement.docx) · Word document, 97 KB

Red Mesa Linen Service. LaundryTrak 7 replacement, CR-2026-11, SOW BF-2026-0417. Steering committee, September 24, 2026.

**January 4 does not work, and the signed SOW does not cover everything we use today.** We recommend going live Monday, March 1, 2027. The missing pieces we can price add **\$38,030** one time, against a contingency of **\$25,000**, and **\$1,444** a month.

##### What the committee has to decide

|     | **Decision and recommendation**                                                                                                        | **One-time** | **Per month** | **Needed by**         |
|-----|----------------------------------------------------------------------------------------------------------------------------------------|--------------|---------------|-----------------------|
| 1   | **Move go-live to March 1.** January 4 hits Distribution’s New Year’s and CES blackout and year-end close, and splits a billing month. | \$0          | \$0           | Oct 16, then \$12,500 |
| 2   | **Order RFID Linen Pool.** Three resort contracts require the monthly loss statement it produces.                                      | \$18,500     | \$1,150       | Oct 30                |
| 3   | **Replace 18 driver handhelds.** They cannot run the new app. Order once Brightfold settles the cellular question below.               | \$19,530     | \$0           | Sep 24                |
| 4   | **Add 7 named users.** 92 people use LaundryTrak screens. The SOW covers 85.                                                           | \$0          | \$294         | Sep 24                |
| 5   | **Keep seven years of records in our own archive.** Brightfold converts only two.                                                      | \$0          | \$0           | Sep 24                |
| 6   | **Use all ten custom reports, and have IT build four outputs** that the SOW leaves to us.                                              | \$0          | \$0           | Oct 30                |
| 7   | **Add \$38,030 to the approved budget** and hold the contingency for the costs not yet priced.                                         |              |               | Sep 24                |
|     | **Added cost, if all are approved**                                                                                                    | **\$38,030** | **\$1,444**   |                       |

##### What we get, and what we do not

| **We get**                                                                                                                      | **We do not get**                                                                           |
|---------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| Weighing, pack-out, routes, mobile delivery, billing and reporting for both plants, with Sage 100, EDI and FleetRoute connected | RFID tracking of resort and house linen, unless decision 2 passes                           |
| Delivery signatures posted at the stop, not the next morning, once cellular is settled                                          | Customer portal, route optimizer, mending or stockroom                                      |
| Two years of delivery and invoice history in the new system                                                                     | Direct connections to the database. Anything that reads LaundryTrak today has to be rebuilt |

##### Who it lands on

**274 of our 311 employees.** 167 use the system: 92 on screens, 44 drivers, 31 station operators. The other 107 are production employees whose incentive pay is calculated from its pounds. Drivers get a new app and two hours of training. The dock door sheet is one of the ten custom reports and has to work on the first night.

##### Two costs we cannot price yet

- **Cellular for the handhelds.** Posting at the stop needs it, and it is not in the budget. Our current models appear to be Wi-Fi only.

- **Backup internet at Plant 2.** LinenPoint is hosted. If that plant’s single line drops, pack-out and cart labels stop. It was down five hours in June.

#### 1. Objectives

These are the five results in the capital request, with today’s numbers. Two target dates and the proof-of-delivery percentage are our proposals, because the request does not set them.

| **Objective**                                      | **Where we stand today**                                                                                | **Target**                                                                                      | **How we will measure it**                                                   |
|----------------------------------------------------|---------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| **Off LaundryTrak before support ends**            | Everything runs on it. Three outages, 19 hours in all, in the 12 months before the June request         | LinenPoint live March 1. LaundryTrak closed by March 31, 2027                                   | Last LaundryTrak invoice posted and the archive accepted by the CFO          |
| **Half the credits for weight and count disputes** | \$10,103 a month. 212 credits, \$121,236, September 2025 through August 2026                            | \$5,050 a month or less within six months, so by August 31, 2027                                | Average of June, July and August 2027 posted credits, reason codes WT and CT |
| **Faster billing close**                           | 6.4 business days on average. March 6, April 7, May 6, June 6, July 7                                   | 3 business days, by the August 2027 billing month (proposed)                                    | Business days from month-end to the last invoice, from Billing’s calendar    |
| **Same-day proof of delivery**                     | None. Handhelds sync at the end of the shift and Customer Service sees it the next morning              | 95% of stops visible the same day by the end of April 2027 (proposed)                           | Stops closed and visible that day, divided by stops run                      |
| **What departments rely on keeps working**         | Signed SOW covers 10 of 15 live interfaces. 44 of 63 reports are in use. 27 have a standard replacement | All 15 interfaces work. All 44 reports are replaced, or dropped with the department’s agreement | Department sign-off in acceptance testing, line by line from the workbook    |

The credit figure leaves out 14 voided credits and all other reasons. Posted credits for every reason total \$15,499 a month. Weight and count credits moved between \$7,878 and \$13,268 a month over the year, so one good month will not prove the target.

The last objective is the one at risk. The signed SOW does not meet it alone. It is met if decisions 2 through 6 pass and IT finishes its part.

#### 2. Scope

##### In scope for Brightfold, under the signed SOW

| **Area**        | **What is included**                                                                                                     |
|-----------------|--------------------------------------------------------------------------------------------------------------------------|
| **Modules**     | Customer & Contract, Soil & Clean Weigh, Pack-Out & Cart, Routes & Mobile Delivery, Billing & Credits, Reporting         |
| **Connections** | Scales, mobile app, cart labels and single sign-on. Six configured interfaces, including a nightly extract of all tables |
| **Reports**     | The standard library and up to ten custom reports. Our list is due October 30                                            |
| **Data**        | Active customers and contracts, current prices, open receivables, and 24 months of deliveries and invoices               |
| **People**      | 85 named users, 50 mobile devices, unlimited stations. Three days of training for up to twelve of our trainers           |
| **Support**     | Four weeks after go-live                                                                                                 |

##### In scope for us

- Scale gateway installation and cabling at both plants (\$9,500, budgeted).

- Training everyone beyond the twelve trainers (\$16,000 backfill, budgeted).

- Four outputs built from the nightly extract: the data warehouse load, the payroll pounds file, the resort sustainability file and the data behind Billing’s recon workbook.

- The seven-year archive, two Power BI views, the internet service at each plant, and acceptance testing.

##### In use today and not in the SOW

Each of these needs a decision or a Red Mesa owner. The last four were missing from our interface list or left to us by the SOW.

| **What**                                  | **Who relies on it**                                                    | **How we propose to close it**   | **Cost**                     |
|-------------------------------------------|-------------------------------------------------------------------------|----------------------------------|------------------------------|
| RFID pool tracking and the loss statement | Linen Control. Marisol, Corvane and Lucent Bay by contract              | Order Option 1                   | \$18,500 and \$1,150 a month |
| Handhelds on Android 8.1                  | Drivers. 18 of the 46 in service are TC51s that cannot reach Android 11 | Buy 18 TC53s at \$1,085          | \$19,530                     |
| Named users above 85                      | 7 of 92 people active since August 12                                   | Add 7 at \$42                    | \$294 a month                |
| Records older than 24 months              | Accounting. Resort contracts require seven years                        | Build our own searchable archive | \$0 to Brightfold            |
| Weekly pounds by operator and shift       | Payroll. Incentive pay for 138 people                                   | IT builds from the extract       | \$0 to Brightfold            |
| Monthly pounds and gallons file           | Marisol and Lucent Bay                                                  | IT builds from the extract       | \$0 to Brightfold            |
| Billing Recon.xlsm                        | Billing, every morning                                                  | IT builds from the extract       | \$0 to Brightfold            |
| Data warehouse and Power BI               | Executive, every morning                                                | IT rewrites the load             | \$0 to Brightfold            |

We have not put a cost on IT’s own hours. Issue 4 covers that.

##### Out of scope

- **Customer Portal and Route Optimizer.** Both are priced options in the SOW and can be ordered after things settle.

- **Mending and Stockroom.** LinenPoint has neither. The sewing room stopped using Mending in 2022 and Stockroom was never rolled out.

- **The bank lockbox file.** Off since 2023, when we changed banks.

- **Sage 100 and FixLog replacement.** Both stay as they are.

- **Retiring RML-SQL02.** It also hosts the data warehouse and FixLog. RML-LT01 can be retired.

- **21 reports.** 19 had no runs in 12 months. Departments can do without the other two, Event Linen Add-On Recap and Credit Memos by Reason.

#### 3. Interfaces and data

The companion workbook has one line for each interface and report. This is the summary. Where the 2025 interface list and the LT01 job list differ, we used the job list.

| **Interfaces**            | **Count** | **Which**                                                                                                                                    |
|---------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------------------|
| Covered by the SOW        | 10        | Scales at each plant, handhelds, cart labels, sign-on, Sage invoices, Sage payments and credit hold, EDI, delivery summary email, FleetRoute |
| Needs the RFID option     | 1         | Tunnel readers at Plant 1                                                                                                                    |
| We build from the extract | 4         | Data warehouse, payroll pounds file, sustainability file, Billing Recon.xlsm                                                                 |
| Retired                   | 1         | Bank lockbox                                                                                                                                 |
| **Total**                 | **16**    | **13 from the 2025 list and 3 found since**                                                                                                  |

| **Reports**                | **Count** | **Which**                                                  |
|----------------------------|-----------|------------------------------------------------------------|
| Standard LinenPoint report | 27        | Matched in SOW Exhibit A                                   |
| Custom report              | 10        | Listed below                                               |
| Comes with the RFID option | 3         | Pool inventory, loss statement, tag read exceptions        |
| Power BI                   | 2         | Weekly Ops Flash, Revenue by Property Class                |
| Retired                    | 21        | 19 not run in 12 months, 2 that departments can do without |
| **Total**                  | **63**    |                                                            |

##### The ten custom reports

| **Department**       | **Report**                                                                                    | **First needed**           |
|----------------------|-----------------------------------------------------------------------------------------------|----------------------------|
| **Production**       | Pounds per Operator Hour by Shift, Rewash Rate by Wash Formula, Soil to Clean Weight Variance | Go-live                    |
| **Distribution**     | Cart Return Aging, Short Delivery Exceptions, Dock Door Load Sequence                         | Go-live                    |
| **Customer Service** | Property Par vs Delivered                                                                     | Go-live                    |
| **Billing**          | Minimum Pound Shortfall, Fuel and Energy Surcharge. Invoices cannot go out without them       | March billing, early April |
| **Accounting**       | Volume Rebate Accrual, Year-End                                                               | January 2028               |

This uses the full allowance. An eleventh report costs \$1,250. With a March 1 go-live, January 2027 rebates still run in LaundryTrak, so the rebate report is the one to defer if something more urgent turns up before October 30.

##### Data

- **History.** LinenPoint will hold two years. Older records and closed customers do not convert. LaundryTrak holds data back to 2011, so seven years can be kept if we copy it before shutdown.

- **Pool balances.** They exist only in LaundryTrak. TagServer keeps 30 days of raw reads. Without Option 1 there is nowhere for the balances to go.

- **Items the SOW does not name.** Par levels, open cart balances, and minimum-pound, surcharge and rebate terms. Five custom reports need them (issue 11).

- **First files after go-live.** The payroll file due Monday, March 1 covers the last LaundryTrak week and comes from LaundryTrak. The first one from LinenPoint is due March 8. The sustainability file follows the same pattern, with the first LinenPoint file due April 1.

##### When the internet is down

LaundryTrak runs in our building at Plant 1. LinenPoint does not. Scales keep up to 8 hours of readings, and the driver app works offline. Pack-out screens and cart labels need a live connection. Plant 1 has LTE failover, tested July 22. Plant 2 has one cable line, which was down five hours on June 11. We recommend a backup line at Plant 2 before testing starts, and a paper procedure for both plants.

#### 4. What changes for each department

| **Department**       | **Staff** | **Use it** | **What changes**                                                                                                                                                                                              | **Training hours** |
|----------------------|-----------|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| **Production**       | 182       | 57         | 26 supervisors, leads and schedulers move to new screens. 31 station operators stop sharing a login and use personal PINs. 107 more are paid incentive from its pounds. Pack-out depends on the internet line | 135                |
| **Distribution**     | 63        | 59         | 44 drivers use a new app that posts at the stop. 15 office and dock staff move to new screens. 18 handhelds are replaced and 5 need an Android update                                                         | 148                |
| **Customer Service** | 13        | 13         | Delivery proof the same day. Par vs Delivered is rebuilt. The delivery email list needs a cleanup                                                                                                             | 52                 |
| **Linen Control**    | 9         | 9          | If Option 1 is ordered, new pool screens and loss statement. If not, no system for tagged linen                                                                                                               | 36                 |
| **Accounting**       | 6         | 6          | New source for Sage entries, aging and tax. Old invoices are looked up in the archive                                                                                                                         | 24                 |
| **Billing**          | 5         | 5          | New invoicing. The recon workbook is rebuilt. February is finished in LaundryTrak while March starts in LinenPoint                                                                                            | 20                 |
| **Sales**            | 5         | 5          | New customer, pricing and quote screens                                                                                                                                                                       | 20                 |
| **Maintenance**      | 17        | 4          | Four leads move to new screens. FixLog does not change                                                                                                                                                        | 16                 |
| **IT**               | 4         | 4          | Four extract outputs, Power BI views, archive, sign-on and support                                                                                                                                            | 16                 |
| **Executive**        | 3         | 3          | Power BI looks the same. Two reports move into it                                                                                                                                                             | 12                 |
| **HR and Payroll**   | 4         | 2          | The Monday pounds file comes from a new source. Union notice is needed before go-live                                                                                                                         | 8                  |
| **Total**            | **311**   | **167**    |                                                                                                                                                                                                               | **487**            |

**Training.** Hours use Brightfold’s guide: 4 for a named user, 2 for a driver, 1 for a station operator. They leave out the three days each trainer spends in class. The \$16,000 budget works out to about \$33 for each learner hour. Samantha should confirm that is enough (issue 15).

**Incentive pay.** 138 hourly production employees are paid from the weekly pounds file, including the 31 station operators. If the file is missing or wrong, they are paid wrong that week. The union contract requires 30 days written notice before we change how pounds are recorded, and personal PINs may do that. For March 1, notice should go out January 15 and no later than January 29.

##### How we counted

- **People.** Headcount is as of September 1. The 92 named users are individuals with an enabled LaundryTrak account used since August 12. Two IT staff have two accounts each and count once. By department the 92 match the headcount where everyone uses the system.

- **Handhelds.** Counted September 2: 46 in service, 4 spares and 2 dead. Of the 23 TC51s, 18 are in service. Every working TC52 runs Android 13, or Android 10 with an update pending.

#### 5. Go-live timing

**We recommend Monday, March 1, 2027.** It is the only first of the month that clears every department’s dates and the SOW limit of March 31.

(picture: Timeline of go-live candidates January 4, February 1, March 1 and April 1 against Distribution blackout dates, the year-end close and audit, and the end of LaundryTrak support. Only March 1 is clear.)

| **Go-live**    | **Billing: first of a month** | **Accounting: not January 1 to February 12** | **Distribution: not a blackout date** | **Support and SOW: by March 31** |
|----------------|-------------------------------|----------------------------------------------|---------------------------------------|----------------------------------|
| **January 4**  | No                            | No                                           | No, December 26 to January 10         | Yes                              |
| **February 1** | Yes                           | No, auditors on site                         | Yes                                   | Yes                              |
| **March 1**    | Yes                           | Yes                                          | Yes                                   | Yes                              |
| **April 1**    | Yes                           | Yes                                          | Yes                                   | No                               |

**What it costs.** The move is free if Brightfold has written notice by October 16. We should send it by October 2. The subscription starts two months later, which defers \$13,700, less two more months of LaundryTrak maintenance. We still need the maintenance figure to show the net.

**What we give up.** We get one move. If March 1 slips, no other first of the month is left before LaundryTrak support ends. We would have to go live mid-month by March 31, with Brightfold’s agreement, or run LaundryTrak without support. The February 25 go or no-go matters.

##### Proposed schedule

| **Milestone**                                    | **SOW date**     | **With March 1** | **Note**                                                                                  |
|--------------------------------------------------|------------------|------------------|-------------------------------------------------------------------------------------------|
| **Kickoff**                                      | Sep 28           | Sep 28           | No change                                                                                 |
| **Configuration and data mapping**               | Oct 5 to 30      | Oct 5 to 30      | Hold. Report list and RFID order due October 30                                           |
| **Interface and report build**                   | Nov 2 to 25      | Nov 2 to 25      | Hold, so IT gets the extract early. Leave Distribution alone November 1 to 7 and 16 to 22 |
| **IT builds, gateways, handhelds, Plant 2 line** | Not in SOW       | By Jan 22        | No driver changes December 26 to January 10                                               |
| **Acceptance testing**                           | Nov 30 to Dec 11 | Jan 25 to Feb 5  | Auditors are on site. Choose testers with Cynthia                                         |
| **Trainer sessions on site**                     | Dec 15 to 17     | Feb 8 to 10      | An exact eight-week move would land on February 11, a Distribution blackout date          |
| **Parallel billing**                             | Dec 14 to 31     | Feb 8 to 25      | Uses February deliveries                                                                  |
| **Staff training**                               | Not in SOW       | Feb 11 to 26     | Distribution from February 16                                                             |
| **Go or no-go**                                  | Not in SOW       | Feb 25           | Testing and parallel billing signed off                                                   |
| **Cutover weekend**                              | Jan 2 and 3      | Feb 27 and 28    |                                                                                           |
| **Go-live**                                      | Jan 4            | Mar 1            |                                                                                           |
| **February billing finished in LaundryTrak**     | Not in SOW       | About Mar 9      | At the current pace of six to seven business days                                         |
| **Brightfold support ends**                      | Jan 31           | Mar 28           | Ask to extend through the first close, about April 9                                      |

The dates in the third column need Brightfold’s agreement, apart from the go-live date itself (issue 3).

#### 6. Open issues

Dates are when the owner has an answer. Names after the owner are who they need.

| **No.** | **Issue**                                                                                                                                                                                                                                                                                                                                                             | **Owner**                                     | **Due**      |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|--------------|
| 1       | **Handhelds and cellular.** Same-day proof of delivery depends on each handheld posting over cellular. We believe Zebra sells the TC52 we own and the TC53 in the SOW as Wi-Fi models, but nothing in our records confirms it. Neither the SOW nor our budget includes cellular service or hotspots. Get a written answer and a price before any handheld is ordered. | Walter Lane, with Alice Hanson                | Oct 9, 2026  |
| 2       | **Plant 2 internet.** One cable line, no backup. Get a price, one-time and monthly, for a failover like the one at Plant 1. Bring it to the committee by October 16.                                                                                                                                                                                                  | Walter Lane                                   | Oct 9, 2026  |
| 3       | **Schedule details with the new date.** Ask Brightfold to hold configuration and build on their SOW dates, run trainer sessions February 8 to 10, and extend support through the first month-end close. The four weeks end March 28, before that close starts.                                                                                                        | Walter Lane, with Alice Hanson                | Oct 9, 2026  |
| 4       | **IT workload.** Four IT people have to build four extract outputs, two Power BI views and the archive, and also support testing. Produce a work plan with hours, and say what has to be bought if it does not fit.                                                                                                                                                   | Walter Lane                                   | Oct 9, 2026  |
| 5       | **How incentive pounds are credited.** Stations share one login today, yet the payroll file lists pounds by operator for 138 people. Find out how LaundryTrak assigns them, and agree the rule for LinenPoint.                                                                                                                                                        | Walter Lane, with Samantha Luna, Maria Snyder | Oct 16, 2026 |
| 6       | **Gallons in the sustainability file.** LaundryTrak weighs linen. We do not yet know where the gallons figure comes from, or who at Marisol and Lucent Bay receives the file.                                                                                                                                                                                         | Walter Lane, with Jeanette Morgan             | Oct 16, 2026 |
| 7       | **Single sign-on.** LinenPoint uses SAML. LaundryTrak uses LDAP to Active Directory. Confirm we have an identity provider that can do SAML.                                                                                                                                                                                                                           | Walter Lane                                   | Oct 16, 2026 |
| 8       | **Custom report samples.** Collect a sample and a written definition for each of the ten. Duane to confirm the Holiday Route Swap Sheet, last run December 2024, can go.                                                                                                                                                                                              | Walter Lane, with report owners               | Oct 16, 2026 |
| 9       | **Billing rules to set up.** Confirm a credit hold still stops pack-out, and that our six credit reason codes carry over. The credit objective cannot be measured without the codes.                                                                                                                                                                                  | Debra Stephens, with Cynthia Harris           | Oct 16, 2026 |
| 10      | **Data extract layout.** Confirm the B-6 files carry operator, shift and pounds, and arrive in time for the Monday payroll file. If they do not, order the payroll file from Brightfold (\$4,800) before build starts November 2. IT also has to set up the SFTP folder.                                                                                              | Walter Lane, with Alice Hanson                | Oct 23, 2026 |
| 11      | **Data the SOW does not name.** Par levels, open cart balances, minimum-pound terms, surcharge terms and rebate terms are not listed under data conversion. Five custom reports need them. Confirm what converts and what we key in.                                                                                                                                  | Walter Lane, with Alice Hanson                | Oct 23, 2026 |
| 12      | **February billing.** With a March 1 go-live, February invoices are still finished in LaundryTrak in early March. Write down how Billing runs both systems for that week or so, and how both feed Sage.                                                                                                                                                               | Debra Stephens, with Walter Lane              | Oct 30, 2026 |
| 13      | **User list and report recipients.** Department heads confirm the 92 people who need a login. Close the 17 accounts nobody has used since January. List who receives the 16 scheduled reports.                                                                                                                                                                        | Walter Lane, with department heads            | Oct 30, 2026 |
| 14      | **Delivery summary addresses.** Clean up the address list for the 23 properties before it moves.                                                                                                                                                                                                                                                                      | Jeanette Morgan                               | Oct 30, 2026 |
| 15      | **Trainers and backfill.** Name up to twelve trainers. Check that the \$16,000 backfill covers 487 learner hours plus three days for each trainer.                                                                                                                                                                                                                    | Samantha Luna, with department heads          | Oct 30, 2026 |
| 16      | **Testing during the audit.** Acceptance testing would run January 25 to February 5 with the auditors on site. Name Accounting and Billing testers who can be spared.                                                                                                                                                                                                 | Cynthia Harris, with Debra Stephens           | Oct 30, 2026 |
| 17      | **Union notice.** Send the 30-day written notice on personal PINs and incentive pounds. January 29 is the last business day that works for March 1.                                                                                                                                                                                                                   | Samantha Luna, with Maria Snyder              | Jan 15, 2027 |
| 18      | **Pack-out when the line is down.** Write and walk through a paper procedure for pack-out and cart labels at both plants.                                                                                                                                                                                                                                             | Maria Snyder, with Walter Lane                | Jan 22, 2027 |
| 19      | **Seven-year lookup.** IT loads a trial archive and Cynthia looks up old deliveries and invoices in it. The final copy follows February billing, by March 26.                                                                                                                                                                                                         | Walter Lane, with Cynthia Harris              | Jan 29, 2027 |
| 20      | **RML-SQL02.** It stays on after LaundryTrak because it hosts the data warehouse and FixLog. It is eleven years old. Bring a separate replacement request.                                                                                                                                                                                                            | Walter Lane                                   | Jan 29, 2027 |

#### 7. Decisions for the committee

The contingency is \$25,000 and none of it is spent. Costs use the SOW rates. Under the capital request, one-time cost above the approved total and any added monthly cost come back to this committee before anyone commits to it.

| **Decision**              | **Recommendation and the alternative**                                                                                                                                                                                        | **One-time** | **Per month** | **Of the \$25,000** |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|---------------|---------------------|
| **1. Go-live date**       | Move to March 1 and send notice by October 2. After October 16 the same move costs \$12,500, half the contingency. Keeping January 4 means going live against three departments’ dates                                        | \$0          | \$0           | 0%                  |
| **2. RFID Linen Pool**    | Order by October 30, when the price hold ends. Ordered later, it does not arrive with go-live. Without it we cannot produce a contract-required statement for three resorts, and we lose the pool balances                    | \$18,500     | \$1,150       | 74%                 |
| **3. Handhelds**          | Approve 18 TC53s with boot and cradle at \$1,085. Hold the order until issue 1 is answered. That leaves 46 in service and 1 spare, under the SOW limit of 50. If the answer is a different model, the price comes back here   | \$19,530     | \$0           | 78%                 |
| **4. Named users**        | Add 7 at \$42. The 92 already leaves out 17 enabled accounts nobody has used since January. Each person we can take off the list saves \$504 a year                                                                           | \$0          | \$294         | 0%                  |
| **5. Seven-year records** | Keep our own searchable archive, with Cynthia testing the lookup before LaundryTrak closes. Converting five more years costs \$11,000 and still leaves out closed customers                                                   | \$0          | \$0           | 0%                  |
| **6. Reports and files**  | Approve the ten custom reports. Have IT build the four outputs. If the extract cannot support the payroll file, buy that one for \$4,800 before November 2. Buying both the payroll and sustainability files would be \$9,600 | \$0          | \$0           | 0%                  |
| **Total for 2 to 4**      |                                                                                                                                                                                                                               | **\$38,030** | **\$1,444**   | **152%**            |

##### Decision 7: how to pay for it

RFID or the handhelds would fit in the contingency alone. Together they are \$13,030 more than it holds.

|                                       | **Approved today** | **A. Add to the budget (recommended)** | **B. Use contingency first** |
|---------------------------------------|--------------------|----------------------------------------|------------------------------|
| Implementation, gateways and backfill | \$143,500          | \$143,500                              | \$143,500                    |
| RFID and handhelds                    | \$0                | \$38,030                               | \$38,030                     |
| Contingency left                      | \$25,000           | \$25,000                               | \$0                          |

… (the rest is in the original file)
