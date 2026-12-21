# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Brightfold\_SOW\_BF-2026-0417\_signed.pdf

[Open the file](inputs/Brightfold_SOW_BF-2026-0417_signed.pdf) · PDF, 13 KB

```
--- page 1 of 5 ---
SOW BF-2026-0417   Brightfold Software, Inc. and Red Mesa Linen Service
Page 1
Brightfold Software, Inc.
Statement of Work BF-2026-0417: LinenPoint implementation for Red Mesa Linen Service
Effective August 14, 2026, under Master Subscription Agreement MSA-1188. Brightfold implementation
manager: Alice Hanson. Customer project lead: Walter Lane.
1. Scope
Brightfold will configure LinenPoint for one tenant covering both Red Mesa plants, convert the data in section 5,
build the interfaces in section 3 and the reports in section 4, and support go-live. Work or modules not named in
this SOW are outside it.
2. Modules
Module
Status
Notes
Customer & Contract
Included
Soil & Clean Weigh
Included
Uses a Brightfold scale gateway at each plant
Pack-Out & Cart
Included
Includes cart labels
Routes & Mobile Delivery
Included
Android app. Signature and counts post when the stop is closed,
over cellular
Billing & Credits
Included
Pounds and counts flow from pack-out and delivery to the invoice
Reporting
Included
Standard library, plus custom reports under section 4
RFID Linen Pool
Option 1, not ordered
$18,500 one-time and $1,150 a month. Includes the tag reader
connection and the LP-600 reports. Price held to October 30,
2026. Delivered with go-live if ordered by that date
Customer Portal
Option 2, not ordered
$7,500 one-time and $425 a month
Route Optimizer
Option 3, not ordered
$12,000 one-time and $600 a month
Mending, Stockroom
Not offered
No equivalent in LinenPoint
3. Interfaces
Standard connections, included: scale gateway at each plant, mobile delivery app, cart label print agent, and
single sign-on for named users (SAML).
Configured interfaces, six included:
No.
Interface
Direction
B-1
Sage 100 invoice batch
Out, nightly
B-2
Sage 100 payments and credit hold
In, nightly
B-3
EDI 810 invoices, four trading partners
Out, nightly
B-4
Delivery summary email to properties
Out, daily
B-5
FleetRoute next-day stops
Out, nightly
B-6
Data extract, all tables, CSV files to Customer SFTP folder
Out, nightly
LinenPoint does not allow direct database, ODBC or linked-server connections. Customer may build its own
outputs from the B-6 extract. Loading the extract into Customer systems is Customer work.
4. Reports
The standard library is included. Brightfold will build up to ten custom reports from a list Customer supplies by
October 30, 2026. Exhibit A matches each LaundryTrak report to the LinenPoint library.

--- page 2 of 5 ---
SOW BF-2026-0417   Brightfold Software, Inc. and Red Mesa Linen Service
Page 2
5. Data conversion
Converted: active customers and contracts, current prices, open receivables, and 24 months of delivery and
invoice history. Older history and closed customers are not converted. If RFID Linen Pool is ordered, current tag
and pool balances are converted as part of the option.
6. Users, devices and training
The subscription covers 85 named users, 50 mobile devices and any number of fixed stations. Named users are
counted by person, not by account. Each station operator signs in with a personal PIN. Station operators, drivers
on the app and service accounts do not count as named users.
Mobile devices must run Android 11 or later.
Brightfold trains up to twelve Customer trainers over three days on site. Customer trains everyone else.
Recommended time per person: named user 4 hours, driver 2 hours, station operator 1 hour.
7. Schedule
Milestone
Dates
Kickoff
September 28, 2026
Configuration and data mapping
October 5 to October 30
Interface and report build
November 2 to November 25
User acceptance testing
November 30 to December 11
Parallel billing: December deliveries loaded to the test tenant and invoices compared
December 14 to December 31
Trainer sessions on site
December 15 to December 17
Cutover weekend
January 2 and 3, 2027
Go-live
Monday, January 4, 2027
Post go-live support
Four weeks from go-live
Customer may move go-live once, to any date through March 31, 2027, at no charge if Brightfold has written
notice by October 16, 2026. Later milestones move with it. After October 16 a move costs $12,500.
8. Fees
Item
Rate
Implementation, fixed fee
$118,000
Subscription, from go-live
$6,850 a month
Additional named user
$42 a month each
Additional mobile device
$12 a month each
Additional configured interface
$4,800 each
Additional custom report
$1,250 each
Additional history, per 12 months converted
$2,200
Zebra TC53 handheld with boot and cradle
$1,085 each
Additional trainer day on site
$1,900
9. Customer responsibilities and requirements
Customer provides internet service at each plant. The scale gateway stores up to 8 hours of readings if the
connection drops. Pack-out screens and label printing need a live connection. The mobile app works offline and
posts when it reconnects.

--- page 3 of 5 ---
SOW BF-2026-0417   Brightfold Software, Inc. and Red Mesa Linen Service
Page 3
Customer assigns an owner for each department, reviews converted data, and signs off acceptance testing and
parallel billing before cutover.
Brightfold ends support for LaundryTrak 7 on March 31, 2027. Customer may keep a read-only copy after that at
its own risk.
10. Changes
Changes to this SOW are made by written change order signed by both parties.
For Red Mesa Linen Service
For Brightfold Software, Inc.
Signed: Delia Wood, Chief Operating Officer
August 14, 2026
Signed: Alice Hanson, Implementation Manager
August 14, 2026

--- page 4 of 5 ---
SOW BF-2026-0417   Brightfold Software, Inc. and Red Mesa Linen Service
Page 4
Exhibit A. LaundryTrak reports and LinenPoint equivalents
"None" means there is no standard report that carries the same content. "Option 1" reports come with the RFID
Linen Pool module.
LT7 no.
LaundryTrak report
LinenPoint library report
R-101
Daily Pounds Processed by Plant
LP-110 Production Summary
R-102
Soil Weight by Customer
LP-112 Soil Receipts by Account
R-103
Clean Weight by Customer
LP-113 Clean Weight by Account
R-104
Washer Load Log
LP-118 Load Detail
R-105
Ironer Line Output
None
R-107
Pounds per Operator Hour by Shift
None
R-109
Finishing Backlog
LP-131 Work in Process
R-112
Rewash Rate by Wash Formula
None
R-113
Dryer Cycle Exceptions
None
R-118
Soil to Clean Weight Variance
None
R-121
Mending Tickets Open
None
R-122
Mending Cost Recap
None
R-201
Route Manifest
LP-201 Route Manifest
R-202
Stop Detail by Route
LP-203 Stop Detail
R-203
Driver Settlement
LP-207 Driver Day Close
R-204
Cart Return Aging by Route
None
R-206
Missed Stop Log
LP-209 Stop Exceptions
R-208
Route Profitability
LP-220 Route Margin
R-209
Vehicle Load Weight
LP-136 Load Weight by Vehicle
R-210
Holiday Route Swap Sheet
None
R-211
Short Delivery Exceptions by Route
None
R-215
Dock Door Load Sequence
None
R-217
Handheld Sync Errors
LP-290 Device Sync Log
R-301
Customer Master List
LP-301 Account List
R-302
Contract Price List
LP-304 Contract Pricing
R-303
Delivery History by Property
LP-215 Delivery History
R-305
Open Service Requests
LP-310 Service Cases
R-306
Quote Worksheet
LP-315 Quote
R-307
Contract Expiration
LP-306 Contract Renewals
R-309
Property Par vs Delivered
None
R-311
Stockroom Issue Slip
None
R-312
Customer Mailing Labels
None
R-314
Event Linen Add-On Recap
None
R-401
Invoice Register
LP-401 Invoice Register
R-402
Invoice Print
LP-400 Invoice
R-403
Unbilled Deliveries
LP-405 Unbilled Activity

--- page 5 of 5 ---
SOW BF-2026-0417   Brightfold Software, Inc. and Red Mesa Linen Service
Page 5
LT7 no.
LaundryTrak report
LinenPoint library report
R-404
AR Aging
LP-420 Receivables Aging
R-405
Sales Tax by Jurisdiction
LP-430 Tax Summary
R-406
Minimum Pound Shortfall Worksheet
None
R-407
Statement Print
LP-402 Statement
R-408
Lockbox Exceptions
None
R-409
Customer Credit Hold List
LP-424 Accounts on Hold
R-410
Price Change Audit
LP-308 Price Change History
R-411
Fuel and Energy Surcharge Worksheet
None
R-413
Commission by Rep
LP-440 Sales by Rep
R-415
Volume Rebate Accrual, Year-End
None
R-416
GL Distribution
LP-435 GL Summary
R-418
Credit Memos by Reason
None
R-419
Invoice Print (old form)
LP-400 Invoice
R-421
Finance Charge Recap
LP-426 Finance Charges
R-422
Revenue by Property Class
None
R-501
Monthly Sales Summary
LP-501 Sales Summary
R-502
Year over Year Pounds
LP-116 Pounds Trend
R-509
Weekly Ops Flash
None
R-510
Board Packet Cover
None
R-601
Pool Inventory by Property
LP-601 Pool Balance (Option 1)
R-603
Customer-Owned Goods Loss Statement
LP-604 Loss Statement (Option 1)
R-604
Tag Retirement List
LP-607 Retired Tags (Option 1)
R-605
Manual Pool Count Sheet
LP-602 Count Sheet (Option 1)
R-606
Tag Read Exceptions
LP-610 Read Exceptions (Option 1)
R-701
User Access List
LP-901 Users and Roles
R-702
Audit Trail
LP-905 Audit Log
R-703
Database Growth
None
```

## CR-2026-11\_LaundryTrak\_replacement.pdf

[Open the file](inputs/CR-2026-11_LaundryTrak_replacement.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
CR-2026-11   Red Mesa Linen Service   Internal
Page 1
Red Mesa Linen Service
Capital Request CR-2026-11: Replace LaundryTrak 7
Sponsor
Prepared
Reviewed by
Status
Delia Wood, Chief Operating Officer
June 18, 2026
Cynthia Harris, Chief Financial Officer
Approved July 9,
2026
Why now
LaundryTrak has run our weighing, routes and billing since 2011. Brightfold ends support for it on March 31,
2027, and the two servers it sits on are eleven years old. We had three outages in the past twelve months, 19
hours in all. The longest, on February 13, sent 22 trucks out with handwritten tickets.
Brightfold is moving its customers to LinenPoint, a hosted product. We looked at two others in the spring and
chose to stay with Brightfold.
What we expect to get
1. Off LaundryTrak before support ends on March 31, 2027.
2. Fewer credits for weight and count disputes. They run about $10,000 a month. We want that cut in half within
six months of go-live.
3. A faster billing close. It takes about six business days after month-end. The goal is three.
4. Proof of delivery that Customer Service can see the same day. Today it shows up the next morning.
5. Everything the departments rely on in LaundryTrak today keeps working.
Approved budget, one-time
Item
Amount
Brightfold implementation, fixed fee
$118,000
Scale gateway installation and cabling, both plants
$9,500
Shift backfill for training
$16,000
Contingency
$25,000
Total approved
$168,500
The LinenPoint subscription of $6,850 a month is in the 2027 operating budget and replaces LaundryTrak
maintenance.
Conditions
One-time cost above the approved total comes back to the steering committee before anyone commits to it. So
does any added monthly cost.
Contingency may be released by the sponsor and the CFO together.

--- page 2 of 2 ---
CR-2026-11   Red Mesa Linen Service   Internal
Page 2
Steering committee
Member
Role
Delia Wood
Chief Operating Officer, sponsor and chair
Cynthia Harris
Chief Financial Officer
Duane Davis
Director of Distribution
Maria Snyder
Director of Plant Operations (production, linen control, maintenance)
Jeanette Morgan
Customer Service and Sales Manager
Debra Stephens
Billing Supervisor
Samantha Luna
HR and Payroll Manager
Walter Lane
IT Director
```

## Credit\_memo\_log\_Sep25-Aug26.csv

[Open the file](inputs/Credit_memo_log_Sep25-Aug26.csv) · CSV table, 24 KB

| CreditNo | Date | AcctNo | Property | Plant | Reason | Amount | Status |
|---|---|---|---|---|---|---|---|
| CM-58212 | 2025-09-01 | 2211 | Pale Horse Station | P2 | DU | 809.40 | POSTED |
| CM-58213 | 2025-09-02 | 2153 | Lucent Bay Pools | P2 | WT | 425.11 | POSTED |
| CM-58215 | 2025-09-03 | 2203 | Kestrel Conference Hotel | P1 | RW | 275.57 | POSTED |
| CM-58216 | 2025-09-03 | 2153 | Lucent Bay Pools | P1 | CT | 251.68 | POSTED |
| CM-58217 | 2025-09-04 | 2178 | Juniper Flat Lodge | P2 | CT | 121.43 | POSTED |
| CM-58219 | 2025-09-05 | 2211 | Pale Horse Station | P2 | RW | 514.54 | POSTED |
| CM-58220 | 2025-09-06 | 2116 | Corvane Spa | P2 | WT | 1173.51 | POSTED |
| CM-58221 | 2025-09-06 | 2107 | Marisol Grand Villas | P1 | LL | 941.04 | POSTED |
| CM-58222 | 2025-09-11 | 2226 | Quill Hotel | P2 | RW | 163.63 | POSTED |
| CM-58223 | 2025-09-11 | 2226 | Quill Hotel | P2 | RW | 483.03 | POSTED |
| CM-58224 | 2025-09-11 | 2116 | Corvane Spa | P2 | WT | 886.08 | POSTED |
| CM-58225 | 2025-09-12 | 2130 | The Alderley | P1 | WT | 405.44 | POSTED |
| CM-58226 | 2025-09-12 | 2171 | Harrow &amp; Vine Hotel | P2 | CT | 227.91 | POSTED |
| CM-58227 | 2025-09-13 | 2178 | Juniper Flat Lodge | P1 | WT | 641.47 | POSTED |
| CM-58228 | 2025-09-14 | 2144 | Sandglass Hotel | P1 | CT | 824.36 | POSTED |
| CM-58230 | 2025-09-15 | 2122 | Copper Fern Suites | P1 | CT | 192.18 | POSTED |
| CM-58231 | 2025-09-16 | 2185 | Tamarack Suites | P1 | CT | 795.99 | POSTED |
| CM-58232 | 2025-09-16 | 2122 | Copper Fern Suites | P1 | CT | 222.38 | POSTED |
| CM-58233 | 2025-09-17 | 2116 | Corvane Spa | P2 | WT | 762.93 | POSTED |
| CM-58234 | 2025-09-18 | 2171 | Harrow &amp; Vine Hotel | P1 | WT | 617.08 | POSTED |
| CM-58235 | 2025-09-19 | 2185 | Tamarack Suites | P1 | CT | 189.17 | POSTED |
| CM-58236 | 2025-09-20 | 2130 | The Alderley | P2 | LL | 482.09 | POSTED |
| CM-58237 | 2025-09-20 | 2122 | Copper Fern Suites | P1 | CT | 902.48 | POSTED |
| CM-58238 | 2025-09-21 | 2185 | Tamarack Suites | P1 | CT | 741.66 | POSTED |
| CM-58239 | 2025-09-21 | 2178 | Juniper Flat Lodge | P1 | CT | 332.78 | POSTED |
| CM-58240 | 2025-09-22 | 2152 | Lucent Bay Resort | P2 | WT | 487.06 | POSTED |
| CM-58241 | 2025-09-23 | 2116 | Corvane Spa | P2 | CT | 477.77 | POSTED |
| CM-58242 | 2025-09-25 | 2160 | Ninth Street Inn | P1 | CT | 555.12 | POSTED |
| CM-58243 | 2025-09-25 | 2153 | Lucent Bay Pools | P1 | CT | 749.55 | POSTED |
| CM-58244 | 2025-09-25 | 2203 | Kestrel Conference Hotel | P2 | LL | 477.77 | POSTED |
| CM-58245 | 2025-09-27 | 2160 | Ninth Street Inn | P2 | WT | 806.84 | POSTED |
| CM-58246 | 2025-09-28 | 2107 | Marisol Grand Villas | P2 | CT | 477.58 | POSTED |
| CM-58247 | 2025-10-01 | 2185 | Tamarack Suites | P1 | DU | 795.25 | POSTED |
| CM-58248 | 2025-10-02 | 2160 | Ninth Street Inn | P1 | WT | 453.32 | POSTED |
| CM-58249 | 2025-10-03 | 2160 | Ninth Street Inn | P1 | LL | 423.98 | POSTED |
| CM-58250 | 2025-10-04 | 2185 | Tamarack Suites | P2 | CT | 537.24 | POSTED |
| CM-58251 | 2025-10-05 | 2107 | Marisol Grand Villas | P2 | CT | 783.19 | POSTED |
| CM-58252 | 2025-10-05 | 2160 | Ninth Street Inn | P2 | CT | 1353.86 | POSTED |
| CM-58253 | 2025-10-06 | 2226 | Quill Hotel | P2 | LL | 644.28 | POSTED |
| CM-58254 | 2025-10-07 | 2185 | Tamarack Suites | P2 | WT | 148.50 | POSTED |
| CM-58255 | 2025-10-08 | 2203 | Kestrel Conference Hotel | P2 | RW | 206.67 | POSTED |
| CM-58256 | 2025-10-08 | 2153 | Lucent Bay Pools | P2 | RW | 145.11 | POSTED |
| CM-58258 | 2025-10-09 | 2178 | Juniper Flat Lodge | P1 | PR | 96.03 | POSTED |
| CM-58259 | 2025-10-10 | 2115 | Corvane Resort | P2 | RW | 245.99 | POSTED |
| CM-58260 | 2025-10-10 | 2240 | Saltbrush Resort | P1 | CT | 837.98 | POSTED |
| CM-58262 | 2025-10-12 | 2104 | Marisol Grand Tower | P1 | CT | 358.84 | POSTED |
| CM-58263 | 2025-10-14 | 2178 | Juniper Flat Lodge | P2 | WT | 828.62 | POSTED |
| CM-58264 | 2025-10-14 | 2178 | Juniper Flat Lodge | P1 | WT | 484.43 | POSTED |
| CM-58266 | 2025-10-17 | 2185 | Tamarack Suites | P1 | WT | 1353.22 | POSTED |
| CM-58267 | 2025-10-17 | 2115 | Corvane Resort | P1 | PR | 148.00 | POSTED |
| CM-58268 | 2025-10-17 | 2219 | Verano Extended Stay | P2 | LL | 800.19 | POSTED |
| CM-58270 | 2025-10-18 | 2131 | The Alderley Banquets | P2 | LL | 596.48 | POSTED |
| CM-58271 | 2025-10-18 | 2144 | Sandglass Hotel | P1 | WT | 52.35 | POSTED |
| CM-58272 | 2025-10-19 | 2153 | Lucent Bay Pools | P2 | CT | 249.36 | POSTED |
| CM-58273 | 2025-10-19 | 2219 | Verano Extended Stay | P1 | DU | 490.73 | POSTED |
| CM-58274 | 2025-10-20 | 2152 | Lucent Bay Resort | P1 | CT | 560.36 | VOID |
| CM-58275 | 2025-10-20 | 2131 | The Alderley Banquets | P1 | CT | 578.72 | POSTED |
| CM-58277 | 2025-10-22 | 2240 | Saltbrush Resort | P1 | RW | 418.78 | POSTED |
| CM-58278 | 2025-10-24 | 2211 | Pale Horse Station | P2 | WT | 237.76 | POSTED |

… (320 more rows in the original file)

## Department\_sit-down\_notes.docx

[Open the file](inputs/Department_sit-down_notes.docx) · Word document, 39 KB

#### LaundryTrak replacement: department sit-downs

W. Lane, August 24 to September 3, 2026. Cleaned up from my notebook, one section per person.

##### Delia Wood, COO (Aug 24)

- Wants the go-live to be boring. "Nobody at a front desk should know we did this."

- Assumes we get everything LaundryTrak does now. I said I would check that against the SOW.

- Looks at Power BI every morning. The Weekly Ops Flash and Revenue by Property Class could both come out of there. She does not need either one rebuilt.

- Would like customers to have a portal someday. Not this project.

##### Duane Davis, Distribution (Aug 25)

- 44 drivers on three start times. The 15 people in the office and on the dock use the regular screens.

- Handhelds sync in the cradle at the end of the shift, so signed deliveries show up the next morning. He likes that the new app posts at the stop.

- Older handhelds are slow and he has been asking to replace them anyway.

- Uses Cart Return Aging, Short Delivery Exceptions and the Dock Door sheet. "The dock does not load without the door sheet."

- Would like route optimization. Agrees it can wait until the new system settles.

- No system changes on these dates. Trucks are maxed out and he cannot spare anyone:

| Dates                        | Reason                                 |
|------------------------------|----------------------------------------|
| Nov 1 to Nov 7, 2026         | SEMA                                   |
| Nov 16 to Nov 22, 2026       | Race week                              |
| Dec 26, 2026 to Jan 10, 2027 | New Year's and CES                     |
| Feb 11 to Feb 15, 2027       | Super Bowl and Presidents' Day weekend |
| Mar 18 to Mar 21, 2027       | Tournament opening weekend             |

##### Maria Snyder, Plant Operations (Aug 26)

- 31 station operators work the scales, pack-out and label stations. They share one login per station now. Personal PINs are new for them.

- Runs Pounds per Operator Hour twice a day. Also needs Rewash Rate by formula and the soil to clean variance, which is how they find scale problems and missing carts.

- Linen Control is nine people. They track tagged linen owned by three resorts: Marisol, Corvane and Lucent Bay. Those contracts call for a loss statement every month, and it comes out of the RFID Pool module. House linen is tracked there too.

- Sewing room quit using the Mending screens in 2022. They keep a clipboard and are happy with it.

- Plant 2 lost internet for five hours in June. They kept weighing but could not see orders. She asked what happens to pack-out when the system is not in our building.

- Maintenance work orders are in FixLog. It is slow and she would like something newer. I told her that is separate.

##### Jeanette Morgan, Customer Service and Sales (Aug 27)

- Half the morning calls are "did my linen get delivered." Same-day proof of delivery is what she wants most.

- Par vs Delivered is how they catch a property running low. Needs it on day one.

- The Event Add-On Recap repeats what they already key into the event sheet. Nobody would miss it.

- Marisol and Lucent Bay get a monthly file with pounds and gallons for their sustainability reports. She promised it to both of them. She was not sure who sends it. "It just goes."

- Delivery summary emails go to 23 properties. The address list needs a cleanup before we move it.

##### Debra Stephens, Billing (Aug 31)

- Close means the last invoice for the month is out. Business days after month-end, from her calendar:

| Billing month | Mar | Apr | May | Jun | Jul | Aug\* |
|---------------|-----|-----|-----|-----|-----|-------|
| Business days | 6   | 7   | 6   | 6   | 7   | open  |

\* August closes after I finish these notes.

- Most of that time goes to matching weights and counts to tickets. She does it in a workbook, Billing Recon.xlsm, that connects straight to the LaundryTrak database. She refreshes it every morning. IT set it up for her in 2019 and it is not on our interface list.

- Minimum Pound Shortfall and the Fuel and Energy Surcharge worksheet are run once a month. Invoices cannot go out without them.

- Runs Credit Memos by Reason only to check her workbook. Can live without it.

- Wants go-live on the first of a month. Billing months are calendar months, and splitting one across two systems means two invoices per customer.

- Credit reason codes: WT weight dispute, CT count short, PR price, RW rewash or quality, LL lost or damaged linen, DU duplicate invoice.

##### Cynthia Harris, CFO (Sept 1)

- Year-end close runs January 4 to 22. Auditors are here January 25 to February 12. She does not want billing or receivables to change systems from January 1 until the auditors leave.

- Resort contracts require us to keep delivery and invoice records for seven years. She needs to be able to look them up, not just have a backup tape.

- The Volume Rebate Accrual runs once a year, in January. It drives the rebate checks for the resort groups, so it has to exist by next January.

- Nobody has used the bank lockbox file since we changed banks in 2023.

- Wants a dollar figure on anything the SOW does not cover. The contingency is \$25,000 and she would like to see it last past October.

- Asked about moving off Sage 100. Not now, and not part of this.

##### Samantha Luna, HR and Payroll (Sept 3)

- 138 hourly production employees are on the incentive plan, and that includes the 31 station operators. Supervisors and leads are not on it.

- Each Monday she picks up a file of pounds by operator and shift from the Payroll folder and loads it for incentive pay. She did not know it came from LaundryTrak. If it is missing, 138 people are paid short that week.

- The union contract calls for 30 days written notice before we change how incentive pounds are recorded. She will send it once there is a date.

- Headcount on September 1, all sites:

| Department       | Employees |
|------------------|-----------|
| Production       | 182       |
| Linen Control    | 9         |
| Maintenance      | 17        |
| Distribution     | 63        |
| Customer Service | 13        |
| Sales            | 5         |
| Billing          | 5         |
| Accounting       | 6         |
| HR and Payroll   | 4         |
| IT               | 4         |
| Executive        | 3         |
| Total            | 311       |

##### IT, my own list

- RML-LT01 can be retired once LaundryTrak is read-only or archived. RML-SQL02 also has the data warehouse and FixLog on it, so it cannot just be switched off with LaundryTrak.

- The job list on LT01 is more current than our interface list.

- The warehouse load reads LaundryTrak tables. We would have to rewrite it for the new extract. That is us, not Brightfold.

## LT7\_report\_usage\_Sep25-Aug26.csv

[Open the file](inputs/LT7_report_usage_Sep25-Aug26.csv) · CSV table, 4 KB

| RptNo | ReportName | Module | OwnerDept | RunsLast12Mo | LastRun | Scheduled |
|---|---|---|---|---|---|---|
| R-101 | Daily Pounds Processed by Plant | Weigh | Production | 412 | 2026-08-31 17:43 | Y |
| R-102 | Soil Weight by Customer | Weigh | Production | 365 | 2026-08-31 07:32 | Y |
| R-103 | Clean Weight by Customer | Weigh | Production | 365 | 2026-08-31 04:04 | Y |
| R-104 | Washer Load Log | Weigh | Production | 188 | 2026-08-30 12:03 | N |
| R-105 | Ironer Line Output | Weigh | Production | 0 | 2023-08-23 15:55 | N |
| R-107 | Pounds per Operator Hour by Shift | Weigh | Production | 731 | 2026-08-31 05:27 | Y |
| R-109 | Finishing Backlog | Pack-Out | Production | 243 | 2026-08-31 12:40 | N |
| R-112 | Rewash Rate by Wash Formula | Weigh | Production | 52 | 2026-08-26 06:51 | Y |
| R-113 | Dryer Cycle Exceptions | Weigh | Production | 0 | 2019-08-06 08:15 | N |
| R-118 | Soil to Clean Weight Variance | Weigh | Production | 248 | 2026-08-31 12:59 | N |
| R-121 | Mending Tickets Open | Mending | Production | 0 | 2023-04-09 09:06 | N |
| R-122 | Mending Cost Recap | Mending | Production | 0 | 2023-11-11 09:48 | N |
| R-201 | Route Manifest | Routes | Distribution | 2196 | 2026-08-31 14:13 | Y |
| R-202 | Stop Detail by Route | Routes | Distribution | 640 | 2026-08-31 10:01 | N |
| R-203 | Driver Settlement | Routes | Distribution | 261 | 2026-08-31 17:56 | Y |
| R-204 | Cart Return Aging by Route | Routes | Distribution | 51 | 2026-08-31 07:10 | N |
| R-206 | Missed Stop Log | Routes | Distribution | 97 | 2026-08-26 06:44 | N |
| R-208 | Route Profitability | Routes | Distribution | 0 | 2023-01-28 12:48 | N |
| R-209 | Vehicle Load Weight | Pack-Out | Distribution | 365 | 2026-08-31 07:50 | Y |
| R-210 | Holiday Route Swap Sheet | Routes | Distribution | 0 | 2024-12-06 13:17 | N |
| R-211 | Short Delivery Exceptions by Route | Pack-Out | Distribution | 301 | 2026-08-31 08:55 | N |
| R-215 | Dock Door Load Sequence | Pack-Out | Distribution | 364 | 2026-08-31 16:51 | Y |
| R-217 | Handheld Sync Errors | Routes | Distribution | 143 | 2026-08-28 08:10 | N |
| R-301 | Customer Master List | Customer | Customer Service | 22 | 2026-08-05 17:06 | N |
| R-302 | Contract Price List | Customer | Customer Service | 31 | 2026-08-05 15:46 | N |
| R-303 | Delivery History by Property | Routes | Customer Service | 884 | 2026-08-31 05:49 | N |
| R-305 | Open Service Requests | Customer | Customer Service | 255 | 2026-08-31 16:00 | Y |
| R-306 | Quote Worksheet | Customer | Sales | 0 | 2024-08-04 16:05 | N |
| R-307 | Contract Expiration | Customer | Sales | 12 | 2026-08-08 16:59 | Y |
| R-309 | Property Par vs Delivered | Pack-Out | Customer Service | 212 | 2026-08-31 18:11 | N |
| R-311 | Stockroom Issue Slip | Stockroom | Customer Service | 0 | 2019-06-11 13:51 | N |
| R-312 | Customer Mailing Labels | Customer | Customer Service | 0 | 2019-10-09 16:11 | N |
| R-314 | Event Linen Add-On Recap | Pack-Out | Customer Service | 47 | 2026-08-30 12:21 | N |
| R-401 | Invoice Register | Billing | Billing | 61 | 2026-08-25 06:39 | N |
| R-402 | Invoice Print | Billing | Billing | 1466 | 2026-08-31 12:24 | N |
| R-403 | Unbilled Deliveries | Billing | Billing | 148 | 2026-08-30 12:27 | N |
| R-404 | AR Aging | Billing | Accounting | 104 | 2026-08-31 08:55 | Y |
| R-405 | Sales Tax by Jurisdiction | Billing | Accounting | 12 | 2026-08-07 12:14 | N |
| R-406 | Minimum Pound Shortfall Worksheet | Billing | Billing | 12 | 2026-08-09 13:35 | N |
| R-407 | Statement Print | Billing | Billing | 12 | 2026-08-10 10:27 | N |
| R-408 | Lockbox Exceptions | Billing | Accounting | 0 | 2024-04-12 15:54 | N |
| R-409 | Customer Credit Hold List | Billing | Accounting | 250 | 2026-08-31 14:58 | Y |
| R-410 | Price Change Audit | Customer | Accounting | 14 | 2026-08-07 17:48 | N |
| R-411 | Fuel and Energy Surcharge Worksheet | Billing | Billing | 12 | 2026-08-03 16:05 | N |
| R-413 | Commission by Rep | Billing | Sales | 0 | 2020-12-14 13:46 | N |
| R-415 | Volume Rebate Accrual, Year-End | Billing | Accounting | 1 | 2026-01-14 16:12 | N |
| R-416 | GL Distribution | Billing | Accounting | 24 | 2026-08-07 09:43 | N |
| R-418 | Credit Memos by Reason | Billing | Billing | 26 | 2026-08-04 16:05 | N |
| R-419 | Invoice Print (old form) | Billing | Billing | 0 | 2019-10-14 12:10 | N |
| R-421 | Finance Charge Recap | Billing | Accounting | 0 | 2020-04-01 07:00 | N |
| R-422 | Revenue by Property Class | Billing | Executive | 2 | 2026-04-09 10:03 | N |
| R-501 | Monthly Sales Summary | Billing | Executive | 14 | 2026-08-04 15:05 | N |
| R-502 | Year over Year Pounds | Weigh | Executive | 0 | 2024-10-04 07:23 | N |
| R-509 | Weekly Ops Flash | Weigh | Executive | 52 | 2026-08-31 12:27 | Y |
| R-510 | Board Packet Cover | Billing | Executive | 0 | 2024-03-06 16:28 | N |
| R-601 | Pool Inventory by Property | RFID Pool | Linen Control | 118 | 2026-08-28 14:52 | Y |
| R-603 | Customer-Owned Goods Loss Statement | RFID Pool | Linen Control | 36 | 2026-08-12 11:55 | N |
| R-604 | Tag Retirement List | RFID Pool | Linen Control | 0 | 2022-11-19 13:04 | N |
| R-605 | Manual Pool Count Sheet | RFID Pool | Linen Control | 0 | 2019-09-27 09:18 | N |

… (4 more rows in the original file)

## LT7\_user\_export\_2026-09-08.csv

[Open the file](inputs/LT7_user_export_2026-09-08.csv) · CSV table, 16 KB

| UserID | EmpNo | AcctType | Dept | Position | Site | Enabled | LastLogin | Created |
|---|---|---|---|---|---|---|---|---|
| CSR001 | 2373 | NAMED | Customer Service | CS Rep | P1 | Y | 2026-08-20 13:35 | 2012-08-02 |
| CSR002 | 2979 | NAMED | Customer Service | CS Rep | P1 | N | 2021-01-25 18:36 | 2020-08-03 |
| PRD001 | 2574 | NAMED | Production | Shift Supervisor | P2 | Y | 2026-08-30 12:12 | 2013-11-30 |
| CSR003 | 2037 | NAMED | Customer Service | Account Coordinator | P1 | Y | 2026-08-14 07:30 | 2019-08-31 |
| ITS001 | 1663 | NAMED | IT | Support Tech | Corp | Y | 2026-08-22 09:26 | 2017-09-09 |
| BIL001 | 2916 | NAMED | Billing | Billing Specialist | Corp | Y | 2026-08-14 06:03 | 2021-08-30 |
| LNC001 | 1793 | NAMED | Linen Control | Linen Control Clerk | P2 | Y | 2026-08-31 11:38 | 2022-10-10 |
| PRD002 | 2911 | NAMED | Production | Shift Supervisor | P1 | Y | 2026-08-23 05:43 | 2013-03-05 |
| CSR004 | 2127 | NAMED | Customer Service | CS Rep | P2 | Y | 2026-09-07 06:00 | 2025-10-12 |
| PRD003 | 2630 | NAMED | Production | Shift Supervisor | P2 | Y | 2026-08-25 12:58 | 2019-08-05 |
| DST001 | 1724 | NAMED | Distribution | Route Supervisor | P2 | Y | 2026-08-21 15:46 | 2017-08-27 |
| CSR005 | 2219 | NAMED | Customer Service | CS Rep | P1 | Y | 2026-08-27 14:36 | 2020-09-10 |
| ACC001 | 2236 | NAMED | Accounting | AR Clerk | Corp | Y | 2026-08-15 09:12 | 2017-12-06 |
| ACC002 | 2063 | NAMED | Accounting | Staff Accountant | Corp | Y | 2026-09-05 08:13 | 2022-10-27 |
| LNC002 | 2325 | NAMED | Linen Control | Linen Control Clerk | P2 | Y | 2026-08-30 17:59 | 2020-01-10 |
| DST002 | 1485 | NAMED | Distribution | Route Supervisor | P1 | Y | 2026-09-01 18:13 | 2012-10-01 |
| ACC003 | 1228 | NAMED | Accounting | Staff Accountant | Corp | Y | 2024-11-30 08:15 | 2015-05-27 |
| PRD004 | 2873 | NAMED | Production | Line Lead | P1 | Y | 2023-11-17 12:10 | 2021-09-20 |
| PRD005 | 2934 | NAMED | Production | Wash Floor Lead | P1 | Y | 2024-01-12 13:37 | 2014-01-18 |
| SLS001 | 2659 | NAMED | Sales | Account Executive | Corp | Y | 2026-08-30 13:28 | 2025-09-29 |
| MNT001 | 1482 | NAMED | Maintenance | Maintenance Lead | P1 | Y | 2026-08-19 09:43 | 2020-02-11 |
| LNC003 | 1169 | NAMED | Linen Control | Linen Control Clerk | P2 | Y | 2026-08-24 18:10 | 2022-03-28 |
| DST003 | 2747 | NAMED | Distribution | Dock Lead | P1 | Y | 2024-03-17 15:08 | 2021-06-24 |
| CSR006 | 1453 | NAMED | Customer Service | Account Coordinator | P1 | Y | 2026-08-14 14:58 | 2018-06-22 |
| MNT002 | 1427 | NAMED | Maintenance | Maintenance Lead | P2 | Y | 2026-08-27 12:08 | 2024-11-16 |
| PRD006 | 1041 | NAMED | Production | Shift Supervisor | P1 | Y | 2026-08-23 16:53 | 2014-03-07 |
| CSR007 | 2545 | NAMED | Customer Service | CS Rep | P1 | Y | 2026-08-26 07:16 | 2018-10-22 |
| PRD007 | 2221 | NAMED | Production | Line Lead | P2 | Y | 2026-08-22 16:54 | 2024-11-17 |
| DST004 | 1744 | NAMED | Distribution | Route Supervisor | P2 | Y | 2026-08-20 14:30 | 2023-03-02 |
| PRD008 | 2368 | NAMED | Production | Shift Supervisor | P2 | Y | 2026-08-28 06:17 | 2019-01-14 |
| CSR008 | 2169 | NAMED | Customer Service | CS Rep | P2 | N | 2023-11-18 11:33 | 2021-07-15 |
| SLS002 | 2609 | NAMED | Sales | Account Executive | Corp | Y | 2026-08-31 17:23 | 2025-07-08 |
| MNT003 | 1914 | NAMED | Maintenance | Maintenance Lead | P1 | Y | 2026-08-13 12:12 | 2022-08-03 |
| PRD009 | 1644 | NAMED | Production | Line Lead | P2 | N | 2023-08-07 07:25 | 2023-06-01 |
| PRD010 | 2231 | NAMED | Production | Plant Scheduler | P1 | Y | 2026-09-06 17:47 | 2017-09-20 |
| DST005 | 1243 | NAMED | Distribution | Route Supervisor | P2 | Y | 2026-09-01 17:33 | 2015-05-27 |
| BIL002 | 2640 | NAMED | Billing | Billing Specialist | Corp | N | 2024-02-25 06:18 | 2017-08-22 |
| PRD011 | 2174 | NAMED | Production | Plant Scheduler | P1 | Y | 2023-10-01 17:33 | 2013-11-26 |
| PRD012 | 2556 | NAMED | Production | Wash Floor Lead | P2 | Y | 2026-08-16 12:48 | 2024-11-08 |
| EXE001 | 1978 | NAMED | Executive | Executive | Corp | Y | 2026-08-13 09:23 | 2023-04-19 |
| ACC004 | 2423 | NAMED | Accounting | Staff Accountant | Corp | Y | 2026-08-31 12:04 | 2018-11-16 |
| PRD013 | 1066 | NAMED | Production | Plant Scheduler | P2 | Y | 2026-08-20 09:20 | 2022-09-16 |
| BIL003 | 1173 | NAMED | Billing | Billing Specialist | Corp | Y | 2026-08-16 09:26 | 2018-06-16 |
| PRD014 | 2237 | NAMED | Production | Shift Supervisor | P1 | Y | 2026-08-17 07:39 | 2020-04-19 |
| PRD015 | 2929 | NAMED | Production | Shift Supervisor | P1 | N | 2022-02-19 07:06 | 2013-05-13 |
| PRD016 | 2216 | NAMED | Production | Shift Supervisor | P2 | Y | 2026-08-29 15:59 | 2022-05-21 |
| DST006 | 2643 | NAMED | Distribution | Dock Lead | P1 | Y | 2026-08-29 11:28 | 2012-10-25 |
| CSR009 | 1282 | NAMED | Customer Service | CS Rep | P1 | Y | 2024-02-23 11:14 | 2016-06-01 |
| HRP001 | 1471 | NAMED | HR | Payroll Specialist | Corp | Y | 2026-09-03 08:07 | 2024-09-21 |
| SLS003 | 2232 | NAMED | Sales | Account Executive | Corp | Y | 2026-09-07 16:09 | 2012-06-07 |
| PRD017 | 2504 | NAMED | Production | Shift Supervisor | P1 | N | 2022-06-30 18:09 | 2019-10-16 |
| DST007 | 1321 | NAMED | Distribution | Route Supervisor | P1 | N | 2020-12-03 17:14 | 2015-02-04 |
| HRP002 | 2541 | NAMED | HR | Payroll Specialist | Corp | Y | 2026-08-27 06:41 | 2022-12-18 |
| PRD018 | 2332 | NAMED | Production | Shift Supervisor | P1 | N | 2022-12-10 12:35 | 2020-08-15 |
| DST008 | 2514 | NAMED | Distribution | Route Supervisor | P1 | Y | 2026-09-07 14:15 | 2013-05-31 |
| PRD019 | 1284 | NAMED | Production | Line Lead | P1 | Y | 2026-08-21 15:46 | 2015-04-05 |
| MNT004 | 2841 | NAMED | Maintenance | Maintenance Lead | P2 | Y | 2026-08-15 09:41 | 2021-02-23 |
| DST009 | 2320 | NAMED | Distribution | Route Supervisor | P1 | Y | 2026-08-24 13:38 | 2021-12-19 |
| DST010 | 2985 | NAMED | Distribution | Dispatcher | P1 | Y | 2026-08-19 14:05 | 2015-07-23 |

… (143 more rows in the original file)

## LaundryTrak\_environment.xlsx

[Open the file](inputs/LaundryTrak_environment.xlsx) · Excel workbook, 12 KB

**Sheet: Interfaces**

| LaundryTrak 7 interfaces (last reviewed 3/12/2025) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ID | Interface | From | To | Method | Frequency | Business owner | Status | Notes |
| IF-01 | Soil and clean scales, Plant 1 | 4 floor scales | LT7 | Serial over TCP | Real time | Production | Active | Indicators replaced 2022 |
| IF-02 | Soil and clean scales, Plant 2 | 2 floor scales | LT7 | Serial over TCP | Real time | Production | Active |   |
| IF-03 | Invoice batch | LT7 | Sage 100 | Flat file | Nightly | Accounting | Active | AR summary by invoice, GL by property class |
| IF-04 | Payments and credit hold | Sage 100 | LT7 | Flat file | Nightly | Accounting | Active | Hold flag stops pack-out |
| IF-05 | EDI 810 invoices | LT7 | 4 resort groups via VAN | X12 810 | Nightly | Billing | Active | Marisol, Corvane, Lucent Bay, Alderley |
| IF-06 | Delivery summary email | LT7 | 23 properties | Email, PDF + CSV | Daily 6 AM | Customer Service | Active | Address list kept in props.txt on LT01 |
| IF-07 | Route handhelds | LT7 | Zebra handhelds | Cradle sync | Start and end of shift | Distribution | Active | See Handhelds tab |
| IF-08 | RFID tunnel readers | TagServer (Plant 1) | LT7 RFID Pool | SQL insert | Every 5 min | Linen Control | Active | TagServer keeps 30 days of raw reads only; pool balances live in LT7 |
| IF-09 | Next-day stops | LT7 | FleetRoute (telematics) | SFTP, CSV | Nightly | Distribution | Active |   |
| IF-10 | Data warehouse copy | LT7 | RMLDW on RML-SQL02 | SSIS | Nightly | Executive | Active | Feeds Power BI operations dashboard |
| IF-11 | Bank lockbox | Bank | LT7 | Flat file | Daily | Accounting | Check | Bank changed in 2023, confirm if still needed |
| IF-12 | Cart label printing | LT7 | 11 Zebra label printers | Direct IP print | Real time | Production | Active | 7 at Plant 1, 4 at Plant 2 |
| IF-13 | Sign-on | Active Directory | LT7 | LDAP | At logon | IT | Active | Named users only. Stations and handhelds use LT7 local accounts |

**Sheet: Modules**

| LaundryTrak 7.2 modules installed |   |   |   |   |
|---|---|---|---|---|
| Module | Licensed | In use | Main users | Notes |
| Customer &amp; Contract | Y | Y | Customer Service, Sales |   |
| Soil &amp; Clean Weigh | Y | Y | Production |   |
| Pack-Out &amp; Cart | Y | Y | Production, Distribution |   |
| Routes &amp; Handheld | Y | Y | Distribution |   |
| Billing &amp; Credits | Y | Y | Billing, Accounting |   |
| RFID Pool | Y | Y | Linen Control | Customer-owned goods for 3 resort accounts, plus house pool |
| Mending | Y | N |   | Sewing room stopped using it in 2022 |
| Stockroom | Y | N |   | Never rolled out |
| Crystal report writer | Y | Y | All |   |

**Sheet: Servers**

| Servers and databases behind LaundryTrak |   |   |   |   |   |
|---|---|---|---|---|---|
| Server | Role | OS / SQL | Hosts | In service | Notes |
| RML-LT01 | LT7 application and job server | Windows Server 2012 R2 | LT7 app service, scheduled jobs, Crystal runtime | 2015 | Nothing else runs here |
| RML-SQL02 | Database server | Windows Server 2012 R2 / SQL Server 2014 | LT7PROD (212 GB, data from 2011) | 2015 | LT7 live database |
| RML-SQL02 | Database server | same | RMLDW (64 GB) | 2015 | Power BI source |
| RML-SQL02 | Database server | same | FIXLOG (9 GB) | 2015 | Maintenance work order system, both plants |
| RML-TAG1 | TagServer | Windows 10 IoT | RFID tunnel reader middleware | 2021 | Plant 1 only |
| RML-FS01 | File server | Windows Server 2022 | Department shares | 2023 |   |

**Sheet: Handhelds**

| Route handhelds, counted 9/2/2026. TC51 tops out at Android 8.1. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tag | Model | Android | Site | Status | Purchased | Notes |
| HH-001 | Zebra TC52 | 10 | P1 | In service | 2020-05-25 | OS update pending |
| HH-002 | Zebra TC52 | 13 | P1 | In service | 2022-02-17 |   |
| HH-003 | Zebra TC52 | 13 | P1 | In service | 2022-10-28 |   |
| HH-004 | Zebra TC51 | 8.1 | P1 | In service | 2017-12-12 |   |
| HH-005 | Zebra TC52 | 13 | P1 | In service | 2020-09-17 |   |
| HH-006 | Zebra TC52 | 13 | P1 | In service | 2021-04-16 |   |
| HH-007 | Zebra TC52 | 13 | P1 | In service | 2022-05-04 |   |
| HH-008 | Zebra TC52 | 13 | P2 | In service | 2020-12-12 |   |
| HH-009 | Zebra TC52 | 10 | P1 | In service | 2021-01-03 | OS update pending |
| HH-010 | Zebra TC51 | 8.1 | P1 | In service | 2017-11-24 |   |
| HH-011 | Zebra TC52 | 13 | P2 | In service | 2020-10-30 |   |
| HH-012 | Zebra TC51 | 8.1 | P2 | In service | 2017-12-03 |   |
| HH-013 | Zebra TC51 | 8.1 | P1 | In service | 2018-09-02 |   |
| HH-014 | Zebra TC51 | 8.1 | P1 | In service | 2018-01-25 |   |
| HH-015 | Zebra TC52 | 13 | P2 | In service | 2023-05-01 |   |
| HH-016 | Zebra TC52 | 13 | P1 | In service | 2022-01-18 |   |
| HH-017 | Zebra TC52 | 13 | P1 | In service | 2022-08-28 |   |
| HH-018 | Zebra TC51 | 8.1 | P1 | In service | 2018-03-05 |   |
| HH-019 | Zebra TC51 | 8.1 | P1 | In service | 2018-09-21 |   |
| HH-020 | Zebra TC52 | 13 | P2 | In service | 2020-03-22 |   |
| HH-021 | Zebra TC51 | 8.1 | P1 | In service | 2017-09-04 |   |
| HH-022 | Zebra TC51 | 8.1 | P1 | Spare | 2018-08-04 |   |
| HH-023 | Zebra TC52 | 13 | P1 | In service | 2022-07-07 |   |
| HH-024 | Zebra TC52 | 13 | P1 | In service | 2022-06-01 |   |
| HH-025 | Zebra TC52 | 13 | P1 | In service | 2022-06-17 |   |
| HH-026 | Zebra TC51 | 8.1 | P1 | In service | 2018-11-15 |   |
| HH-027 | Zebra TC51 | 8.1 | P1 | In service | 2018-08-03 |   |
| HH-028 | Zebra TC52 | 10 | P2 | In service | 2022-02-04 | OS update pending |
| HH-029 | Zebra TC52 | 13 | P2 | In service | 2022-11-08 |   |
| HH-030 | Zebra TC52 | 10 | P1 | In service | 2021-12-06 | OS update pending |
| HH-031 | Zebra TC51 | 8.1 | P1 | In service | 2018-07-27 |   |
| HH-032 | Zebra TC51 | 8.1 | P2 | In service | 2017-10-18 |   |
| HH-033 | Zebra TC52 | 13 | P1 | In service | 2022-11-24 |   |
| HH-034 | Zebra TC52 | 13 | P1 | In service | 2022-03-28 |   |
| HH-035 | Zebra TC51 | 8.1 | P1 | In service | 2017-09-11 |   |
| HH-036 | Zebra TC52 | 13 | P1 | In service | 2021-04-22 |   |
| HH-037 | Zebra TC52 | 13 | P2 | Spare | 2020-05-29 |   |
| HH-038 | Zebra TC51 | 8.1 | P1 | In service | 2018-04-12 |   |
| HH-039 | Zebra TC51 | 8.1 | P1 | Spare | 2017-12-13 |   |
| HH-040 | Zebra TC52 | 13 | P1 | In service | 2021-08-01 |   |
| HH-041 | Zebra TC51 | 8.1 | P2 | Spare | 2018-07-04 |   |
| HH-042 | Zebra TC51 | 8.1 | P2 | In service | 2018-09-25 |   |
| HH-043 | Zebra TC52 | 13 | P2 | In service | 2020-06-05 |   |
| HH-044 | Zebra TC51 | 8.1 | P2 | Dead | 2018-11-06 | Screen |
| HH-045 | Zebra TC52 | 13 | P1 | In service | 2020-12-29 |   |
| HH-046 | Zebra TC51 | 8.1 | P1 | Dead | 2018-08-25 | Screen |
| HH-047 | Zebra TC51 | 8.1 | P1 | In service | 2018-03-12 |   |
| HH-048 | Zebra TC52 | 13 | P1 | In service | 2021-01-25 |   |
| HH-049 | Zebra TC51 | 8.1 | P2 | In service | 2018-11-11 |   |
| HH-050 | Zebra TC51 | 8.1 | P1 | In service | 2018-05-17 |   |
| HH-051 | Zebra TC52 | 10 | P1 | In service | 2021-05-23 | OS update pending |
| HH-052 | Zebra TC52 | 13 | P1 | In service | 2021-03-28 |   |

**Sheet: Sites**

| Plants and circuits |   |   |   |   |
|---|---|---|---|---|
| Site | Location | Primary internet | Backup internet | Notes |
| P1 | Plant 1 and offices, North Las Vegas | 500 Mb fiber | LTE failover | Failover tested 7/22/2026 |
| P2 | Plant 2, west side near Arville | 200 Mb cable | None | LT7 reached over VPN to Plant 1. Circuit down 5 hours on 6/11/2026 |

## RML-LT01\_scheduled\_tasks.csv

[Open the file](inputs/RML-LT01_scheduled_tasks.csv) · CSV table, 4 KB

| HostName | TaskName | Next Run Time | Status | Last Run Time | Last Result | Task To Run | Comment | Scheduled Task State | Run As User | Schedule Type | Start Time | Days |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RML-LT01 | \\LT7\\LT7\_BillingRoll | 9/8/2026 11:30:00 PM | Ready | 9/7/2026 11:30:00 PM | 0 | C:\\LT7\\jobs\\billroll.exe | LT7 nightly billing roll | Enabled | RMLINEN\\jobrunner | Daily | 11:30:00 PM | Every 1 day(s) |
| RML-LT01 | \\LT7\\LT7\_Reindex | 9/13/2026 1:00:00 AM | Ready | 9/6/2026 1:00:00 AM | 0 | C:\\LT7\\jobs\\reindex.cmd | Database reindex | Enabled | RMLINEN\\jobrunner | Weekly | 1:00:00 AM | SUN |
| RML-LT01 | \\LT7\\LT7\_ReportSched | 9/8/2026 4:00:00 AM | Ready | 9/8/2026 4:00:00 AM | 0 | C:\\LT7\\jobs\\rptsched.exe | Runs scheduled Crystal reports | Enabled | RMLINEN\\jobrunner | Daily | 4:00:00 AM | Every 1 day(s) |
| RML-LT01 | \\LT7\\LT7\_SageInv\_Out | 9/9/2026 12:15:00 AM | Ready | 9/8/2026 12:15:00 AM | 0 | C:\\LT7\\jobs\\sage\_ar\_out.exe /batch /path \\\\RML-SAGE\\import\\AR | Invoice batch to Sage 100 | Enabled | RMLINEN\\jobrunner | Daily | 12:15:00 AM | Every 1 day(s) |
| RML-LT01 | \\LT7\\LT7\_SagePay\_In | 9/9/2026 5:00:00 AM | Ready | 9/8/2026 5:00:00 AM | 0 | C:\\LT7\\jobs\\sage\_pay\_in.exe /path \\\\RML-SAGE\\export\\CASH | Payments and credit hold from Sage 100 | Enabled | RMLINEN\\jobrunner | Daily | 5:00:00 AM | Every 1 day(s) |
| RML-LT01 | \\LT7\\LT7\_EDI810 | 9/9/2026 1:00:00 AM | Ready | 9/8/2026 1:00:00 AM | 0 | C:\\LT7\\jobs\\edi810.exe /van /profile RML4 | 810 invoices to VAN | Enabled | RMLINEN\\jobrunner | Daily | 1:00:00 AM | Every 1 day(s) |
| RML-LT01 | \\LT7\\LT7\_DelivSummary\_Email | 9/9/2026 6:00:00 AM | Ready | 9/8/2026 6:00:00 AM | 0 | C:\\LT7\\jobs\\dlvmail.exe /list props.txt | Delivery summary email to properties | Enabled | RMLINEN\\jobrunner | Daily | 6:00:00 AM | Every 1 day(s) |
| RML-LT01 | \\LT7\\LT7\_FleetRoute\_Out | 9/9/2026 2:30:00 AM | Ready | 9/8/2026 2:30:00 AM | 0 | C:\\LT7\\jobs\\stops\_out.cmd | Next-day stops to FleetRoute (SFTP) | Enabled | RMLINEN\\jobrunner | Daily | 2:30:00 AM | Every 1 day(s) |
| RML-LT01 | \\LT7\\LT7\_DW\_Copy | 9/9/2026 3:00:00 AM | Ready | 9/8/2026 3:00:00 AM | 0 | dtexec.exe /F C:\\LT7\\ssis\\dwcopy.dtsx | LT7PROD to RMLDW | Enabled | RMLINEN\\jobrunner | Daily | 3:00:00 AM | Every 1 day(s) |
| RML-LT01 | \\LT7\\LT7\_LbsShift\_PR | 9/14/2026 3:30:00 AM | Ready | 9/7/2026 3:30:00 AM | 0 | C:\\LT7\\jobs\\lbs\_shift\_export.exe /out \\\\RML-FS01\\Payroll\\Incentive\\lbs\_shift.csv | Pounds by operator and shift, prior week | Enabled | RMLINEN\\jobrunner | Weekly | 3:30:00 AM | MON |
| RML-LT01 | \\LT7\\LT7\_H2O\_per\_lb | 10/1/2026 5:00:00 AM | Ready | 9/1/2026 5:00:00 AM | 0 | C:\\LT7\\jobs\\h2olb.cmd /sftp | Monthly pounds and gallons file, Marisol and Lucent Bay | Enabled | RMLINEN\\jobrunner | Monthly | 5:00:00 AM | 1 |
| RML-LT01 | \\LT7\\LT7\_Lockbox\_In | N/A | Disabled | 6/30/2023 7:00:00 AM | 0 | C:\\LT7\\jobs\\lockbox.exe /in \\\\RML-FS01\\Bank\\LBX | Lockbox file from bank | Disabled | RMLINEN\\jobrunner | Daily | 7:00:00 AM | Every 1 day(s) |
| RML-LT01 | \\LT7\\LT7\_PurgeTemp | 9/12/2026 10:00:00 PM | Ready | 9/5/2026 10:00:00 PM | 0 | C:\\LT7\\jobs\\purge.cmd | Clear temp and spool | Enabled | RMLINEN\\jobrunner | Weekly | 10:00:00 PM | SAT |
| RML-LT01 | \\Backup\\Nightly\_Full\_LT01 | 9/8/2026 10:00:00 PM | Ready | 9/7/2026 10:00:00 PM | 0 | C:\\Backup\\agent.exe /job LT01 | Server backup | Enabled | SYSTEM | Daily | 10:00:00 PM | Every 1 day(s) |
| RML-LT01 | \\Microsoft\\Windows\\Defrag\\ScheduledDefrag | N/A | Ready | 9/2/2026 1:14:08 AM | 0 | %windir%\\system32\\defrag.exe -c -h -k -g -\$ |   | Enabled | SYSTEM | On demand only | N/A | N/A |
| RML-LT01 | \\Microsoft\\Windows\\Time Synchronization\\SynchronizeTime | 9/13/2026 1:00:00 AM | Ready | 9/6/2026 1:00:00 AM | 0 | %windir%\\system32\\sc.exe start w32time task\_started |   | Enabled | SYSTEM | Weekly | 1:00:00 AM | SUN |
