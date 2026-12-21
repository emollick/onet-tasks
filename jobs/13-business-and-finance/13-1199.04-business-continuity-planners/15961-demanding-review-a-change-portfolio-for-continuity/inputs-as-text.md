# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CM-07\_Continuity\_and\_Change\_Standard\_v3.2.docx

[Open the file](inputs/CM-07_Continuity_and_Change_Standard_v3.2.docx) · Word document, 39 KB

#### CM-07 Continuity and Change Standard

| **Version**    | 3.2                                                     |
|----------------|---------------------------------------------------------|
| **Approved**   | Board of Directors, 18 November 2025                    |
| **Owner**      | Vice President, Operations                              |
| **Applies to** | All business, technology, premises and supplier changes |

##### 1. Purpose

This standard sets the conditions a change must meet before it is allowed to touch a process that clients' employees rely on to be paid, or that clients rely on to have taxes deposited and filed.

##### 2. Terms

Tier 1 process: a process marked Tier 1 in the recovery register in section 5.

Tier 1 change: a change to the bank, system, server location or network on which a Tier 1 process runs.

Cutover date: the first day on which the process runs, or is being moved to run, in its new form for all clients. A pilot is not a cutover.

Stabilization period: 30 calendar days, the first of which is the cutover date.

Banking day: a day on which the Federal Reserve Banks are open for ACH settlement.

##### 3. Conditions for a Tier 1 change

3.1 Year-end freeze. No Tier 1 change has a cutover date from 10 December to 5 February, both inclusive.

3.2 One at a time. A Tier 1 change does not cut over until the stabilization period of the one before it has ended.

3.3 Tested recovery. The recovery arrangement for each Tier 1 process affected has been tested with success in the 12 months before the cutover date, and stands ready, not carrying production, while the change is made.

3.4 Fallback. The old service can be used again, in full, at any time in the stabilization period. It stays supported by its supplier and open to us for that period.

3.5 Recovery resources. A site, server, line or person named in the recovery register is not given up until a replacement has been tested, or until the process it protects no longer needs it and the stabilization period of the change that removed the need has ended.

3.6 Payment days. Work that stops file release or returns handling is done between 18:00 on one banking day and 06:00 on the next.

3.7 Premises. Servers that run a Tier 1 process are housed only where standby generation has been accepted under load and two separate data paths are working.

3.8 People. Every control in a Tier 1 process that needs two people has at least two people, besides the maker, trained and entitled. No Tier 1 task depends on one person.

3.9 Year-to-date and quarterly figures. A change of payroll system has a balancing plan for Forms 941, 940 and W-2 for every quarter and year it touches.

##### 4. Exceptions

4.1 Only the Management Committee may grant an exception. It is recorded in writing with the reason, the extra controls, and an end date.

4.2 An exception to 3.4 or 3.6 also needs the President's signature.

4.3 Cost alone is not a reason.

##### 5. Recovery register (updated 6 February 2026)

RTO is the recovery time objective. MTPD is the maximum tolerable period of disruption.

| **Process**                             | **Tier** | **RTO** | **MTPD**              | **Runs on**                                     | **Recovery arrangement**                                                          | **Last successful test**          |
|-----------------------------------------|----------|---------|-----------------------|-------------------------------------------------|-----------------------------------------------------------------------------------|-----------------------------------|
| Payroll calculation and bank file build | 1        | 8 h     | 24 h                  | LedgerLine Payroll 7, Enid equipment room       | Replica server and 8 desks, Woodward branch                                       | 14 Mar 2025, 6 h 25 min           |
| Bank file release and returns           | 1        | 4 h     | 12 h                  | SFTP over Enid fiber, maker and approver tokens | \(a\) Dial-up modem on 580-555-0171 to Sooner Plains; (b) tokens used at Woodward | \(a\) 9 Oct 2025; (b) 14 Mar 2025 |
| Tax deposits                            | 1        | 24 h    | Next deposit due time | EFTPS batch provider, state portals             | Any internet connection, enrolled user                                            | Not tested                        |
| Quarterly and annual returns            | 2        | 3 days  | 10 days               | LedgerLine Payroll 7                            | As payroll calculation                                                            | Not tested                        |
| Client telephone service                | 2        | 4 h     | 2 days                | PRI, Enid                                       | Carrier call forward to Woodward and mobiles                                      | 22 Aug 2025                       |
| Client portal                           | 2        | 24 h    | 3 days                | Hosted by supplier                              | Supplier's second site                                                            | Supplier report, Nov 2025         |
| Printed checks                          | 3        | 2 days  | 5 days                | Enid mail room                                  | Print bureau, Ponca City                                                          | 11 Jun 2024                       |
| Accounting, HR, general office          | 3        | 5 days  | 15 days               | Hosted                                          | Supplier                                                                          | Not tested                        |

## Change\_Portfolio\_H2-2026.xlsx

[Open the file](inputs/Change_Portfolio_H2-2026.xlsx) · Excel workbook, 12 KB

**Sheet: Register**

| Change portfolio, second half 2026: register as submitted 29 May 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Ref | Initiative | Type | Owner | Driver | Submitted cutover / effective | Approved budget (\$) | Status | Owner's continuity rating | Owner's continuity comment |
| CI-26-01 | Change of originating bank: Sooner Plains Bank &amp; Trust to Prairie Meridian Bank, N.A. | Business | Donald Tran | Sooner Plains is leaving third-party sender business | 2026-09-30 | 18500 | Green | Medium | Same files, different bank. Cut over at the end of the notice period so we pay only one bank. |
| CI-26-02 | Payroll platform: LedgerLine Payroll 7 (server, Enid) to LedgerLine Cloud | Business | Eric Wilson | Vendor end of support 31 Dec 2026 | 2026-10-01 | 142000 | Green | Medium | Start of quarter. v7 kept on the server to 31 December in case. |
| CI-26-03 | Enid office and server room move: Grainmen's Exchange to Chestnut Commons | Business | Robert Fox | Lease expires 31 Aug 2026 | 2026-07-03 | 61400 | Amber | Low | Done over the holiday weekend, 3 to 5 July. |
| CI-26-04 | Close Woodward branch | Business | Keoni Dixon | Cost reduction, \$29,820 a year occupancy | 2026-07-31 | 4200 | Green | None | Clients are served by phone and portal already. |
| CI-26-05 | Carrier retirement of copper lines, Grainmen's Exchange | Industry | Eric Wilson | Northwest Plains Telephone notice NC-26-118 | 2026-09-30 | 0 | Closed | None | We will have left the building. |
| CI-26-06 | Nacha fraud-monitoring rule | Regulatory | Donald Tran | Nacha risk management rule changes, 2026 | 2026-10-01 | 0 | Green | Low | Delivered by the anomaly module in LedgerLine Cloud. |
| CI-26-07 | Tax manager succession | Business | Opal Duncan | Retirement | 2026-10-30 | 9000 | Green | Low | Successor starts January, after year-end planning. |

**Sheet: Milestones**

| Milestones as submitted |   |   |   |   |
|---|---|---|---|---|
| Ref | Milestone | Date | Owner | Note |
| CI-26-01 | Sign Prairie Meridian agreement | 2026-06-26 | D. Tran | Term sheet TS-2291 lapses 30 June |
| CI-26-01 | File certification starts | Next banking day after signature and complete document pack | E. Wilson | IT runs the test files |
| CI-26-01 | Pilot group on new bank | 10 banking days, straight after certification | D. Tran | Donald runs the pilot himself each day |
| CI-26-01 | All clients on new bank | 2026-09-30 | D. Tran |   |
| CI-26-02 | Conversion file spec signed off | 2026-07-17 | E. Wilson | Field map v1.4 |
| CI-26-02 | Parallel payrolls (2 cycles) | Four weeks to cutover | E. Wilson / O. Duncan |   |
| CI-26-02 | First live payroll on Cloud | 2026-10-01 | E. Wilson | Date given to clients at the April webinar |
| CI-26-03 | Movers confirmed | 2026-06-19 | R. Fox |   |
| CI-26-03 | Servers down, Enid | Thu 2 Jul 2026, 18:00 | R. Fox / E. Wilson | 74 hours from shutdown to verified |
| CI-26-03 | Open for business at Chestnut Commons | 2026-07-06 | R. Fox |   |
| CI-26-03 | Keys back to Grainmen's Exchange Properties | 2026-08-31 | R. Fox |   |
| CI-26-04 | Notice to Woodward landlord | 2026-06-30 | K. Dixon | Month to month, 30 days' notice |
| CI-26-04 | Raul Maldonado's last working day | 2026-07-24 | K. Dixon | Accrued leave to 31 July. He has accepted another job. |
| CI-26-04 | Branch closed, equipment cleared | 2026-07-31 | K. Dixon |   |
| CI-26-07 | Post successor vacancy | 2026-10-01 | O. Duncan | Salary in the 2026 budget from 1 October |
| CI-26-07 | Opal Duncan's last working day | 2026-10-30 | O. Duncan |   |
| CI-26-07 | Successor starts | 2027-01-04 | O. Duncan |   |

**Sheet: Effort by week**

| Project effort, hours per person per week, by week relative to cutover week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T0 is the Monday-to-Friday week that contains the cutover date. Hours move with the cutover date. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each owner supplied their own lines. Hours are on top of normal duties. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Person | T-12 | T-11 | T-10 | T-9 | T-8 | T-7 | T-6 | T-5 | T-4 | T-3 | T-2 | T-1 | T0 | T+1 |
| CI-26-01 | Donald Tran |   |   | 6 | 6 | 6 | 6 | 6 | 6 | 12 | 12 | 12 | 12 | 12 | 6 |
| CI-26-01 | Eric Wilson |   |   |   |   |   |   | 4 | 4 | 4 | 4 | 4 | 4 | 4 |   |
| CI-26-01 | Keoni Dixon |   |   |   |   | 6 | 6 | 6 | 6 | 6 | 6 | 6 |   |   |   |
| CI-26-02 | Donald Tran |   |   | 4 | 4 | 4 | 4 | 10 | 10 | 10 | 10 | 10 | 10 | 14 | 6 |
| CI-26-02 | Eric Wilson | 8 | 8 | 8 | 8 | 8 | 8 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 8 |
| CI-26-02 | Opal Duncan |   |   | 6 | 6 | 6 | 6 | 8 | 8 | 8 | 8 | 8 | 8 | 6 | 3 |
| CI-26-02 | Keoni Dixon |   |   |   |   | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 6 |
| CI-26-03 | Robert Fox |   |   |   |   | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 20 | 8 |
| CI-26-03 | Eric Wilson |   |   |   |   |   |   |   |   | 6 | 6 | 6 | 6 | 18 | 8 |
| CI-26-04 | Keoni Dixon |   |   |   |   |   |   |   |   | 5 | 5 | 5 | 5 | 5 |   |
| CI-26-04 | Eric Wilson |   |   |   |   |   |   |   |   |   |   |   | 4 | 4 |   |

… (more columns in the original file)

**Sheet: Capacity and leave**

| Hours a week each person can give to projects on top of normal duties |   |   |   |   |
|---|---|---|---|---|
| Person | Role | Project hours per week | Booked leave (project hours nil, not on site, no remote access) | Comment |
| Donald Tran | Treasury and ACH Operations Lead | 14 | Mon 27 Jul to Fri 7 Aug 2026 | Approved 3 February. Overseas. |
| Eric Wilson | IT Manager | 20 | Mon 23 to Fri 27 Nov 2026 |   |
| Opal Duncan | Tax Compliance Manager | 8 | None | Retires 30 October |
| Keoni Dixon | Client Services Manager | 14 | Mon 14 to Fri 18 Sep 2026 |   |
| Robert Fox | Office and Facilities Manager | 20 | Fri 17 Jul 2026 |   |
| Raul Maldonado | Woodward Branch Supervisor | 0 | Mon 27 to Fri 31 Jul 2026 | Leaving |

**Sheet: Pay calendar rules**

| How pay dates and files are set |   |
|---|---|
| Code | Meaning |
| W | Weekly, on the weekday shown |
| BW-A | Every second week on the weekday shown; the week of Mon 1 Jun 2026 is an A week |
| BW-B | Every second week on the weekday shown; the week of Mon 8 Jun 2026 is a B week |
| SM | Twice a month: the 15th and the last day |
| M (LBD) | Monthly, last banking day |
| Non-banking days | A pay date that falls on a non-banking day is paid on the banking day before it |
| Credit file | Net pay credits are released to the bank two banking days before the pay date and settle on the pay date |
| Funding debit | Clients on ACH debit are debited for net pay so that it settles one banking day before the pay date. Tax impounds go in a separate debit and are not tied to credits |
| Wire clients | Pay us by wire the day before we release. Their employees are still paid by ACH credit |
| first\_payroll / last\_payroll | In the client master: first or last pay date we run for a joining or leaving client. Blank means no change in the period |
| ach\_debit\_filter | Y where the client has told us its operating account at its own bank carries an ACH debit filter or block |
| avg\_net\_dd\_per\_payroll | Average net direct deposit per payroll, trailing 12 months |

## Client\_Payroll\_Master\_2026-05-29.csv

[Open the file](inputs/Client_Payroll_Master_2026-05-29.csv) · CSV table, 18 KB

| client\_no | client\_name | segment | city | employees\_paid | pay\_frequency | payday | avg\_net\_dd\_per\_payroll | avg\_tax\_impound\_per\_payroll | funding\_method | ach\_debit\_filter | first\_payroll | last\_payroll | csr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1007 | North Canton Rd Child Care Center | Nonprofit | Pond Creek | 15 | M | LBD | 39902 | 11027 | ACH debit | N |   |   | KD |
| 1011 | Scissortail Farmers Cooperative | Ag | Hennessey | 44 | SM | 15/L | 71841 | 22607 | ACH debit | N |   |   | LS |
| 1018 | Homestead Inn &amp; Suites | Lodging | Woodward | 12 | SM | 15/L | 11291 | 4013 | ACH debit | N |   |   | RM |
| 1028 | Turkey Creek Feed &amp; Seed | Ag | Enid | 19 | SM | 15/L | 30458 | 10430 | ACH debit | N |   |   | KD |
| 1035 | Pheasant Run Dental Group | Health | Garber | 9 | SM | 15/L | 13394 | 3900 | ACH debit | N |   | 2026-06-30 | RM |
| 1040 | Sand Plum Title &amp; Abstract | Prof | Enid | 8 | SM | 15/L | 15143 | 4285 | ACH debit | N |   |   | KD |
| 1049 | Land Run Oilfield Services LLC | Oilfield | Enid | 32 | W | Fri | 28111 | 8279 | ACH debit | N | 2026-07-01 |   | JM |
| 1053 | Boggy Creek Child Care Center | Nonprofit | Kingfisher | 25 | BW-A | Fri | 26570 | 8378 | ACH debit | N |   |   | KD |
| 1062 | Eagle Chief Feed &amp; Seed | Ag | Perry | 13 | SM | 15/L | 22459 | 6584 | ACH debit | N |   |   | RM |
| 1071 | Clay Flat Hardware | Retail | Watonga | 9 | W | Fri | 5209 | 1768 | ACH debit | N |   |   | KD |
| 1075 | Antelope Flat Feed &amp; Seed | Ag | Medford | 12 | SM | 15/L | 20715 | 6505 | ACH debit | N |   |   | KD |
| 1084 | Switchgrass Roustabout Co | Oilfield | Enid | 33 | BW-B | Fri | 64426 | 18373 | ACH debit | N |   |   | KD |
| 1090 | Section Line Trailer Mfg LLC | Mfg | Enid | 50 | W | Fri | 33946 | 10825 | ACH debit | N |   |   | JM |
| 1095 | Land Run Restaurant Group LLC | Food | Waukomis | 50 | BW-A | Fri | 43891 | 12746 | ACH debit | N |   |   | RM |
| 1106 | Wheatland Oilfield Services LLC | Oilfield | Alva | 53 | BW-A | Fri | 101816 | 28688 | ACH debit | N |   |   | KD |
| 1109 | Deer Creek Bend Transport LLC | Trans | Woodward | 23 | W | Fri | 15975 | 5699 | ACH debit | N |   | 2026-06-26 | KD |
| 1119 | Deer Creek Bend Trucking Inc | Trans | Kingfisher | 26 | BW-B | Fri | 40472 | 11980 | ACH debit | N |   |   | RM |
| 1126 | Section Line Hardware | Retail | Woodward | 12 | BW-B | Thu | 11833 | 3698 | ACH debit | N |   |   | KD |
| 1134 | City of Boggy Creek | Municipal | Blackwell | 118 | SM | 15/L | 203700 | 69213 | ACH debit | Y |   |   | JM |
| 1139 | Old Santa Fe Hardware | Retail | Kiowa KS | 6 | BW-A | Fri | 5980 | 1874 | ACH debit | N |   |   | KD |
| 1148 | Redbed Grocery Inc | Retail | Woodward | 30 | BW-B | Fri | 33284 | 10584 | ACH debit | N | 2026-07-10 |   | JM |
| 1155 | Clay Flat Grain Co | Ag | Medford | 23 | SM | 15/L | 40915 | 12279 | ACH debit | N |   |   | LS |
| 1160 | Cottonwood Draw Family Clinic PLLC | Health | Anthony KS | 22 | BW-A | Fri | 28272 | 8755 | ACH debit | N |   |   | KD |
| 1165 | Deer Creek Bend Feed &amp; Seed | Ag | Enid | 15 | BW-A | Thu | 21802 | 7419 | ACH debit | N |   |   | RM |
| 1172 | Old Santa Fe Cafe LLC | Food | Enid | 19 | W | Fri | 8259 | 2967 | ACH debit | N |   |   | LS |
| 1183 | Sunset Mesa Community Action Inc | Nonprofit | Anthony KS | 32 | SM | 15/L | 39108 | 13881 | ACH debit | N |   | 2026-07-31 | JM |
| 1186 | Quail Hollow Tire &amp; Supply | Retail | Kingfisher | 16 | W | Fri | 9532 | 2651 | ACH debit | N |   |   | RM |
| 1194 | Sand Plum Nursing &amp; Rehab | Health | Ponca City | 91 | SM | 15/L | 130955 | 46815 | ACH debit | N |   |   | JM |
| 1201 | Bluestem Ridge Trucking Inc | Trans | Garber | 39 | BW-A | Fri | 51140 | 14761 | ACH debit | N |   |   | KD |
| 1210 | Black Bear Trucking Inc | Trans | Pond Creek | 38 | W | Fri | 27853 | 8958 | ACH debit | N |   |   | KD |
| 1216 | Deer Creek Bend Family Clinic PLLC | Health | Waukomis | 29 | BW-B | Fri | 40640 | 12902 | ACH debit | N |   |   | KD |
| 1223 | Persimmon Creek CPAs PLLC | Prof | Woodward | 5 | SM | 15/L | 9410 | 3242 | ACH debit | N |   |   | JM |
| 1231 | Switchgrass Child Care Center | Nonprofit | Okeene | 15 | M | LBD | 38613 | 11211 | ACH debit | Y |   |   | LS |
| 1236 | Antelope Flat Roustabout Co (dba Plains Mercantile) | Oilfield | Enid | 20 | W | Thu | 17208 | 6085 | ACH debit | N |   |   | JM |
| 1243 | Homestead Farmers Cooperative | Ag | Alva | 79 | BW-B | Thu | 117809 | 37502 | ACH debit | N |   |   | RM |
| 1253 | Sand Plum Home Health Inc | Health | Enid | 33 | BW-B | Thu | 46135 | 16541 | Wire | N |   |   | RM |
| 1259 | Skeleton Creek Family Clinic PLLC | Health | Ponca City | 18 | SM | 15/L | 25572 | 8653 | ACH debit | N |   |   | KD |
| 1264 | Clay Flat Fabrication Inc | Mfg | Pond Creek | 40 | BW-B | Fri | 57300 | 16143 | ACH debit | N |   |   | RM |
| 1272 | Elm Grove Fabrication Inc | Mfg | Garber | 36 | W | Fri | 25353 | 6906 | ACH debit | Y |   |   | RM |
| 1278 | Meadowlark Dental Group | Health | Waukomis | 14 | BW-A | Fri | 21097 | 5980 | ACH debit | N |   |   | RM |
| 1287 | Quail Hollow Dental Group | Health | Enid | 18 | SM | 15/L | 30193 | 10612 | ACH debit | N |   |   | KD |
| 1294 | Red Bluff Inn &amp; Suites | Lodging | Watonga | 18 | BW-B | Fri | 13797 | 3895 | ACH debit | N |   |   | KD |
| 1298 | Stateline Grain Co | Ag | Enid | 51 | BW-A | Thu | 81461 | 23257 | ACH debit | Y |   |   | LS |
| 1308 | Bluestem Ridge Inn &amp; Suites | Lodging | Woodward | 15 | BW-B | Fri | 12691 | 3717 | ACH debit | N |   |   | RM |
| 1313 | Cottonwood Draw Electric Inc | Constr | Woodward | 17 | W | Fri | 10961 | 3668 | ACH debit | N |   |   | KD |
| 1320 | Rock Crossing Well Servicing Inc | Oilfield | Ponca City | 48 | W | Tue | 48911 | 17561 | ACH debit | N |   |   | KD |
| 1329 | Section Line Family Clinic PLLC | Health | Cherokee | 26 | BW-B | Fri | 34155 | 9450 | ACH debit | N |   |   | LS |
| 1333 | Antelope Flat Grain Co | Ag | Garber | 26 | SM | 15/L | 43019 | 11722 | ACH debit | Y |   |   | KD |
| 1342 | Deer Creek Bend Child Care Center | Nonprofit | Watonga | 27 | BW-A | Fri | 31914 | 10389 | ACH debit | N |   |   | RM |
| 1348 | Meadowlark Child Care Center | Nonprofit | Alva | 19 | M | LBD | 48554 | 13890 | ACH debit | N |   |   | KD |
| 1355 | Turkey Creek Grain Co | Ag | Ponca City | 43 | SM | 15/L | 63778 | 19956 | ACH debit | N |   |   | JM |
| 1364 | North Canton Rd Tire &amp; Supply | Retail | Fairview | 18 | W | Fri | 9837 | 3005 | ACH debit | N |   |   | RM |
| 1368 | Nine Mile Grain Co | Ag | Blackwell | 41 | BW-B | Fri | 60137 | 17232 | ACH debit | N |   |   | JM |
| 1378 | Wheatland Hardware | Retail | Fairview | 16 | W | Fri | 9185 | 2932 | ACH debit | N |   |   | LS |
| 1382 | Skeleton Creek Oilfield Services LLC | Oilfield | Waukomis | 29 | W | Fri | 28069 | 8048 | ACH debit | Y |   |   | RM |
| 1392 | Hackberry Family Clinic PLLC | Health | Enid | 34 | BW-A | Fri | 43959 | 14277 | ACH debit | N |   |   | KD |
| 1399 | Cedar Break Family Clinic PLLC | Health | Enid | 39 | BW-B | Fri | 48468 | 15370 | ACH debit | N |   |   | KD |
| 1407 | Persimmon Creek Oilfield Services LLC | Oilfield | Kingfisher | 36 | BW-B | Fri | 69110 | 20766 | ACH debit | Y |   |   | JM |
| 1410 | Nine Mile Restaurant Group LLC | Food | Fairview | 46 | BW-A | Fri | 38866 | 11150 | ACH debit | N |   |   | LS |

… (154 more rows in the original file)

## Initiative\_Charters\_H2-2026.docx

[Open the file](inputs/Initiative_Charters_H2-2026.docx) · Word document, 41 KB

#### Initiative charters, second half 2026

Seven charters, as written by their owners for the Management Committee. Dates are those submitted on 29 May 2026.

#### CI-26-01 Change of originating bank

| **Owner**      | Donald Tran, Treasury and ACH Operations Lead                |
|----------------|--------------------------------------------------------------|
| **Cutover**    | Wednesday 30 September 2026                                  |
| **Budget**     | \$18,500 (legal review, reserve top-up cost, client notices) |
| **Depends on** | None                                                         |

##### Why

Sooner Plains Bank & Trust gave notice on 1 April that it is leaving third-party sender business. Every net pay credit and every client funding debit we originate goes through Sooner Plains, so we need a new originating bank. Two banks were approached. Prairie Meridian Bank in Wichita offered terms. The second declined.

##### Scope

Sign Prairie Meridian's agreement, certify our file, run a pilot group, then move all clients in one step. Both Sooner Plains and Prairie Meridian can take files during the pilot. We will move everyone at the end of the notice period, 30 September, which avoids paying two banks for longer than we must.

##### Work plan

The bank needs a document pack before it will start certification. After certification there is a ten-day pilot. Eric Wilson's team runs the certification test files, so they do not need me. I will run the pilot.

##### Client effect

None. The company name on the client's bank statement stays the same, the dates and amounts do not change, and the client's authorization is with us and not with the bank. We will mention the new bank in the September newsletter.

##### Limits

The offer has an exposure limit of \$9.25 million for the first 90 days. Our largest pay date in the last twelve months was a little over \$9.1 million, so we fit.

##### Continuity rating

Medium. A late file is a missed payday. The main control is that the files themselves do not change.

#### CI-26-02 Payroll platform migration

| **Owner**      | Eric Wilson, IT Manager                                               |
|----------------|-----------------------------------------------------------------------|
| **Cutover**    | Thursday 1 October 2026                                               |
| **Budget**     | \$142,000 (conversion services, training, first-quarter subscription) |
| **Depends on** | None. Uses servers until retired                                      |

##### Why

LedgerLine ends support for Payroll 7 on 31 December. LedgerLine Cloud removes our servers, our tape rotation and the replica at Woodward. Staff can work from anywhere with a browser.

##### Scope

Convert 208 or so active clients and about 9,000 employees. Year-to-date balances are loaded using LedgerLine's standard field map v1.4. Payroll 7 stays on the server, read-only, until 31 December.

##### Why 1 October

It is the first day of a quarter and leaves a full quarter to settle before year end. The date was given to clients at the April webinar. Missing it would be noticed.

##### Work plan

Specification sign-off 17 July. Data extracts August. Two parallel cycles in September. Go-live 1 October. In the first live week we will send the new file layout to our bank for acceptance, which has always been a formality.

##### Fallback

If the first live payrolls fail, we go back to Payroll 7. It will still be on the server and still supported to the end of the year.

##### What was looked at and set aside

1 January 2027. Attractive because balances start at zero, but it lands on the year-end peak. 1 April 2027 was not costed because it is after Payroll 7's support ends.

##### Continuity rating

Medium, falling to Low after the first month. LedgerLine Cloud runs from two data centers, which is better than we have now.

#### CI-26-03 Enid office and server room move

| **Owner**      | Robert Fox, Office and Facilities Manager                         |
|----------------|-------------------------------------------------------------------|
| **Move**       | Thursday 2 July, 18:00, to Sunday 5 July 2026                     |
| **Budget**     | \$61,400 (fit-out, movers, cabling, signage, new generator share) |
| **Depends on** | Generator and fiber at Chestnut Commons                           |

##### Why

The lease at Grainmen's Exchange ends on 31 August and was not renewed. Chestnut Commons, Building C, is single-story, newer and \$1,150 a month cheaper. Rent there started in the approved budget on 1 July.

##### Scope

Twenty-seven staff, furniture, the phone system, and two server racks from the basement equipment room. The racks stay in use at Chestnut Commons until LedgerLine Cloud takes over.

##### The window

Racks must be shut down, moved, re-cabled, powered and checked. Cimarron Valley Movers and IT put this at 74 hours from shutdown to verified. A normal weekend is too short.

Independence Day falls on a Saturday this year and is observed on Friday 3 July. The office is closed and the banks are shut on the Friday, so nothing is due in or out. We can shut down at 18:00 on Thursday 2 July and be verified by 20:00 on Sunday 5 July.

##### New building

Chestnut Commons has a storm-rated interior room, a shared natural gas standby generator with automatic transfer switch, and fiber from a different carrier route. Grainmen's Exchange has a 2009 diesel generator, inspected each April, and basement flooding in 2019.

##### After the move

Return keys to the old landlord by 31 August. July and August are spare time to clear out the old suite.

##### Continuity rating

Low. The move is over a holiday when no one is working.

#### CI-26-04 Close Woodward branch

| **Owner**      | Keoni Dixon, Client Services Manager              |
|----------------|---------------------------------------------------|
| **Effective**  | Friday 31 July 2026                               |
| **Budget**     | \$4,200 (clearance, sign removal, client letters) |
| **Depends on** | None                                              |

##### Why

Few clients now come to the Woodward counter. Phone and portal handle more than 95% of contacts.

##### Saving

| **Item**               | **Monthly** |
|------------------------|-------------|
| Rent (month to month)  | \$1,375     |
| Internet circuit       | \$590       |
| Electricity and gas    | \$335       |
| Cleaning and insurance | \$185       |
| Occupancy total        | \$2,485     |

Payroll savings are separate and are shown in the staffing plan.

##### People

Four staff. Three have agreed to work from home as payroll processors for Enid. Raul Maldonado, the branch supervisor, has accepted a job with another employer. His last day at work is Friday 24 July, and he is on accrued leave until 31 July.

##### Work plan

Notice to the landlord on 30 June. Client letters on 6 July. Furniture and equipment cleared in the last week of July. Computer equipment at the branch goes to the recycler with the desks.

##### Continuity rating

None. No client process is run only from Woodward.

#### CI-26-05 Carrier retirement of copper lines

| **Owner**      | Eric Wilson, IT Manager     |
|----------------|-----------------------------|
| **Effective**  | Wednesday 30 September 2026 |
| **Budget**     | None                        |
| **Depends on** | CI-26-03                    |

##### Why

Northwest Plains Telephone is retiring the copper cable to Grainmen's Exchange. Its notice is NC-26-118.

##### Position

No action is needed. The office will have moved in July. The new building uses hosted voice over fiber, and our numbers will be ported as part of the move. The notice has been filed.

##### Continuity rating

None. Closed.

#### CI-26-06 Nacha fraud-monitoring rule

| **Owner**      | Donald Tran, Treasury and ACH Operations Lead                     |
|----------------|-------------------------------------------------------------------|
| **Effective**  | 1 October 2026, with CI-26-02                                     |
| **Budget**     | None. The module is included in the LedgerLine Cloud subscription |
| **Depends on** | CI-26-02                                                          |

##### Why

Nacha changed its risk management rules for 2026. Originators, third-party senders and others must have risk-based processes to identify entries suspected of being unauthorized or authorized under false pretenses.

##### Position

The rule took effect in March for originators and third-party senders with 6 million or more entries in 2023. We originated 412,000 entries that year and so were not covered in March. There is no pressing date for a company our size.

##### Scope

Turn on the anomaly detection module in LedgerLine Cloud when we go live. It flags changed bank details, unusual amounts and new payees. Write a procedure once we have seen how the module behaves. No interim process is planned.

##### Background

Three attempts at payroll diversion were reported to us in 2025, each by email that appeared to come from an employee. Two were stopped by the processor. One, for \$2,914, was paid and not recovered.

##### Continuity rating

Low.

#### CI-26-07 Tax manager succession

| **Owner**      | Opal Duncan, Tax Compliance Manager |
|----------------|-------------------------------------|
| **Effective**  | Last day Friday 30 October 2026     |
| **Budget**     | \$9,000 (recruitment)               |
| **Depends on** | None                                |

##### Why

I am retiring after 22 years. My last working day is 30 October, which lets me finish most of the third quarter.

##### Plan

Post the vacancy on 1 October, when the salary for it is in the budget. Interview in November. The successor starts on 4 January 2027. Emeka Huang will cover questions in the meantime using my written procedures, which I will finish in October.

##### Scope of the role

Federal and state deposits, quarterly and annual returns for all clients, tax set-up in the payroll system, agency notices, and balancing of year-to-date and quarterly figures for LedgerLine conversion checks.

##### Continuity rating

Low. The calendar is well known and the procedures will be written down.

## Lease\_Extract\_Grainmens\_Exchange\_Suite\_200.pdf

[Open the file](inputs/Lease_Extract_Grainmens_Exchange_Suite_200.pdf) · PDF, 4 KB

```
Grainmen's Exchange Building, Suite 200
Extract from Office Lease between Grainmen's Exchange Properties, LLC (Landlord) and Chisholm Ridge Payroll Services, Inc. (Tenant)
Lease extract, Suite 200   Exhibit file GEP-200-16
Page 1
Extract prepared for R. Fox, May 27, 2026. Articles not reproduced are marked.
Schedule of basic terms
Premises
Suite 200, second floor, approximately 8,140 rentable square feet, with exclusive use of
the basement equipment room
Commencement Date
September 1, 2016
Expiration Date
August 31, 2026
Base Rent, final lease year
$7,400 per month
Security deposit
$7,400
Use
General office and data processing
Article 3. Term and short extension
3.1 The Term begins on the Commencement Date and ends on the Expiration Date unless ended sooner under this
Lease.
3.2 Tenant may extend the Term once, for three (3) consecutive calendar months beginning on the day after the
Expiration Date, at a monthly rent equal to one hundred ten percent (110%) of Base Rent for the final lease year. To
do so Tenant must give written notice that Landlord receives not later than sixty (60) days before the Expiration
Date. Rent is due for the full three months whether or not Tenant remains in occupation. Time is of the essence of
this section.
3.3 [Renewal option. Expired November 30, 2025, not exercised.]
Article 9. Building systems
9.1 Landlord will maintain the fire alarm panel, the elevator and their telephone lines. Tenant is responsible for its
own voice and data lines.
9.2 Landlord does not warrant that any carrier will continue to serve the Building.
Article 17. Surrender
17.1 At the end of the Term Tenant will remove its equipment, cabling above the ceiling and signs, and leave the
Premises broom clean. Keys are to be returned by noon on the last day.
Article 22. Holding over
22.1 If Tenant stays in possession after the Term ends without Landlord's written consent, Tenant is a tenant at
sufferance. Rent is one hundred fifty percent (150%) of the Base Rent for the final lease year for each month or part
of a month.
22.2 Tenant will indemnify Landlord against all loss caused by the holding over, including claims by any succeeding
tenant and the loss of that tenancy. Nothing in this Article gives Tenant a right to remain.
Article 26. Notices
26.1 Notices must be in writing and delivered by hand or by a courier that records delivery to Landlord's office, first
floor of the Building. Email is not notice.
Articles 1, 2, 4 to 8, 10 to 16, 18 to 21, 23 to 25 and 27 to 31 and Exhibits A to D are not reproduced.
```

## LedgerLine\_Cloud\_Field\_Map\_v1.4.xlsx

[Open the file](inputs/LedgerLine_Cloud_Field_Map_v1.4.xlsx) · Excel workbook, 9 KB

**Sheet: Field map**

| LedgerLine Cloud: standard conversion field map v1.4, Chisholm Ridge Payroll Services |   |   |   |   |   |
|---|---|---|---|---|---|
| Items outside standard scope can be added before specification sign-off at no charge. After sign-off, by change order. |   |   |   |   |   |
| Line | v7 field | Description | Cloud target | Converted (C) / Not converted (N) | Remarks |
| 1 | EMP\_NO | Employee number | EmployeeId | C |   |
| 2 | SSN | Social security number | TaxId | C |   |
| 3 | NAME\_L / NAME\_F | Legal name | LegalName | C |   |
| 4 | ADDR1-4 | Home address | HomeAddress | C |   |
| 5 | DOB | Date of birth | BirthDate | C |   |
| 6 | HIRE\_DT | Hire date | HireDate | C |   |
| 7 | TERM\_DT | Termination date | TermDate | C | Terminated before 1 Jan of the conversion year: not loaded |
| 8 | DEPT | Department | CostCenter | C |   |
| 9 | JOB | Job title | JobTitle | C |   |
| 10 | WC\_CODE | Workers' compensation class | WcClass | C |   |
| 11 | PAY\_TYPE | Hourly or salaried | PayBasis | C |   |
| 12 | RATE1-3 | Pay rates | PayRate\[1..3\] | C |   |
| 13 | FREQ | Pay frequency | PayGroup | C |   |
| 14 | FED\_W4\_\* | Form W-4 elections, 2020 and later | FedWithholding | C |   |
| 15 | FED\_W4\_OLD | Form W-4 elections, pre-2020 | FedWithholdingLegacy | C |   |
| 16 | ST\_OK\_\* | OK-W-4 elections | StateWithholding.OK | C |   |
| 17 | ST\_KS\_\* | K-4 elections | StateWithholding.KS | C |   |
| 18 | DD\_RTN1-4 | Direct deposit routing numbers | DepositAccounts.Routing | C |   |
| 19 | DD\_ACCT1-4 | Direct deposit account numbers | DepositAccounts.Account | C |   |
| 20 | DD\_AMT | Deposit split | DepositAccounts.Split | C |   |
| 21 | DED\_401K | 401(k) deferral | Deduction.401k | C |   |
| 22 | DED\_ROTH | Roth deferral | Deduction.Roth | C |   |
| 23 | DED\_HLTH | Section 125 health | Deduction.S125 | C |   |
| 24 | DED\_HSA | HSA | Deduction.HSA | C |   |
| 25 | GARN\_\* | Garnishments and child support, balances | Garnishment | C | Balances keyed by hand for more than two orders |
| 26 | PTO\_BAL | Paid leave balances | Accrual.Balance | C |   |
| 27 | YTD\_GROSS | Gross wages, year to date | Ytd.Gross | C |   |
| 28 | YTD\_FIT\_W | Federal taxable wages, year to date | Ytd.FedWages | C |   |
| 29 | YTD\_FIT | Federal income tax withheld, year to date | Ytd.FedTax | C |   |
| 30 | YTD\_SS\_W | Social security wages, year to date | Ytd.SsWages | C |   |
| 31 | YTD\_SS\_T | Social security tips, year to date | Ytd.SsTips | C |   |
| 32 | YTD\_SS | Social security tax, year to date | Ytd.SsTax | C |   |
| 33 | YTD\_MED\_W | Medicare wages, year to date | Ytd.MedWages | C |   |
| 34 | YTD\_MED | Medicare tax, year to date | Ytd.MedTax | C |   |
| 35 | YTD\_ADDMED | Additional Medicare Tax, year to date | Ytd.AddlMed | C |   |
| 36 | YTD\_FUTA\_W | FUTA wages, year to date | Ytd.FutaWages | C |   |
| 37 | YTD\_SUI\_W | State unemployment wages, year to date | Ytd.SuiWages | C |   |
| 38 | YTD\_OK\_W / T | Oklahoma wages and tax, year to date | Ytd.State.OK | C |   |
| 39 | YTD\_KS\_W / T | Kansas wages and tax, year to date | Ytd.State.KS | C |   |
| 40 | YTD\_REG | Regular earnings, year to date | Ytd.Earnings.REG | C |   |
| 41 | YTD\_OT | Overtime earnings, year to date | Ytd.Earnings.OT | C | Whole overtime earnings, base and premium together |
| 42 | YTD\_BON | Bonus, year to date | Ytd.Earnings.BON | C |   |
| 43 | YTD\_401K | 401(k), year to date | Ytd.Deduction.401k | C |   |
| 44 | YTD\_S125 | Section 125, year to date | Ytd.Deduction.S125 | C |   |
| 45 | YTD\_HSA\_ER | Employer HSA, year to date | Ytd.Employer.HSA | C |   |
| 46 | YTD\_ER\_HLTH | Cost of employer health coverage | Ytd.Employer.Health | C |   |
| 47 | QTD\_\* | All quarter-to-date balances | (none) | N | Quarter-to-date balances open at zero on the conversion date |
| 48 | CHK\_HIST | Payroll check history | (none) | N | PDF archive only |
| 49 | UDF\_01-12 | User-defined text fields 1 to 12 | (none) | N | User-defined: out of standard scope |
| 50 | UDF\_18 | User-defined: TTOC | (none) | N | User-defined: out of standard scope |
| 51 | UDF\_31 | User-defined accumulator: OT PREM YTD | (none) | N | User-defined: out of standard scope |
| 52 | UDF\_32 | User-defined accumulator: CASH TIPS QUAL YTD | (none) | N | User-defined: out of standard scope |
| 53 | UDF\_33 | User-defined accumulator: UNIFORM YTD | (none) | N | User-defined: out of standard scope |
| 54 | CL\_EIN | Client EIN | Company.Ein | C |   |
| 55 | CL\_DEPOSIT | Client deposit schedule (monthly or semiweekly) | Company.DepositSchedule | C |   |
| 56 | CL\_SUI\_RT | Client SUI rate | Company.SuiRate | C | Check each January |
| 57 | CL\_BANK | Client funding account | Company.FundingAccount | C |   |

… (1 more rows in the original file)

**Sheet: Checks**

| Conversion balancing checks run by LedgerLine |   |   |
|---|---|---|
| Check | Basis | Tolerance |
| Employee count | By client, active | 0 |
| YTD gross wages | By client | \$0.00 |
| YTD federal tax | By client | \$0.00 |
| YTD social security and Medicare | By client | \$0.05 per employee |
| YTD state wages and tax | By client, by state | \$0.00 |
| Direct deposit accounts | Count and hash total | 0 |
| Earnings codes | Total of all codes to YTD gross | \$0.00 |

## LedgerLine\_v7\_End\_of\_Support\_PB-26-04.pdf

[Open the file](inputs/LedgerLine_v7_End_of_Support_PB-26-04.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
LedgerLine Software
Customer Lifecycle Office
LedgerLine Software   PB-26-04   Customer copy
Page 1
Product bulletin PB-26-04, March 16, 2026
To: all LedgerLine Payroll 7 licensees. Customer copy: Chisholm Ridge Payroll Services, licence
LL7-00418
1. What is changing
Support for LedgerLine Payroll 7 (all 7.x releases) ends on December 31, 2026. The successor product is
LedgerLine Cloud, a hosted service.
The software will continue to run after that date. There will be no further security patches, tax table
updates or telephone support for customers without Extended Support.
2. Release calendar
Release
Contents
Planned date
Who receives it
7.9.2
Mid-year tax tables; garnishment fixes
June 30, 2026
All
7.9.3
Third-quarter forms; Windows Server patches
September 18, 2026
All
7.9.4
Security roll-up
November 20, 2026
All
7.9.5
Tax year 2026 year-end forms: W-2, W-3, 1099,
fourth-quarter 941, 940
January 8, 2027
Extended Support
only
7.9.6
2027 federal and state withholding tables, 2027
wage bases
December 28, 2026, for
pay dates from January 1,
2027
Extended Support
only
7.9.7
First-quarter 2027 forms
March 19, 2027
Extended Support
only
3. Extended Support
Extended Support runs from January 1 to June 30, 2027. It includes maintenance for the period, every
release in the table, and telephone support. It is sold once and is not renewable.
Order received
Price, licence LL7-00418
On or before July 31, 2026
$34,500
August 1 to October 31, 2026
$46,000
After October 31, 2026
Not available
4. Moving to LedgerLine Cloud
4.1 Standard conversions start on the first day of a calendar quarter. Your reserved date is October 1,
2026. Dates of January 1, April 1 and July 1, 2027 can be reserved at present. A reserved date can be
moved without charge on 60 days' notice.
4.2 A conversion on any other date is by quotation, from $14,000. Quarter-to-date balances are not
converted. The customer prepares adjustments for the part-quarter and for the Form 941 that spans two
systems.
4.3 The conversion follows the standard field map. Fields outside the map can be added before the
customer signs off the specification.
4.4 LedgerLine runs one parallel payroll for each pay frequency. Customers may run more.

--- page 2 of 2 ---
Product bulletin PB-26-04, LedgerLine Payroll 7 end of support
LedgerLine Software   PB-26-04   Customer copy
Page 2
4.5 The subscription fee starts with the first live payroll. The anomaly detection module is active from the
first live payroll and needs about six pay cycles of history before its alerts are reliable.
4.6 LedgerLine Cloud runs in two data centers in different states. Customer staff need only a browser, a
token and a reliable internet connection. Bank files are produced in a new layout, and each customer must
have the layout accepted by its own bank.
5. Contact
Write to your account manager, quoting your licence number.
```

## NWPT\_Copper\_Retirement\_NC-26-118.pdf

[Open the file](inputs/NWPT_Copper_Retirement_NC-26-118.pdf) · PDF, 3 KB

```
Northwest Plains Telephone Company
Business Services, Enid, Oklahoma
NC-26-118   Cable group 14
Page 1
March 24, 2026
Chisholm Ridge Payroll Services, Inc.
Attention: Eric Wilson
Grainmen's Exchange Building, Suite 200, Enid, Oklahoma
Network change notice NC-26-118: retirement of copper facilities, Enid central office, cable group 14
We are retiring the copper cable that serves your building. Service on the lines listed below will end at 12:01 a.m. on
September 30, 2026. The change affects everyone served by cable group 14, and the date cannot be moved for one
customer.
Your lines
Circuit or number
Type
Location
Description on our records
PRI 14/T1ZN/0093
Primary rate interface, 23
channels
Equipment room, basement
580-555-0118, main number
and 40 direct numbers
580-555-0171
Analog business line
Equipment room, basement
Modem
580-555-0172
Analog business line
Suite 200, copy room
Fax
580-555-0175
Analog business line
Equipment room, basement
Intruder alarm dialer
The building's fire alarm and elevator lines are billed to the landlord, who has been sent a separate notice.
What you need to do
Choose a replacement service from us or another provider. If you are moving your numbers to another provider, the
new provider must send us a complete port request at least 15 banking days before the retirement date. Numbers still
on the copper service on that date will be disconnected, and we cannot promise to recover them.
Alarm dialers, fax machines and modems do not always work over internet voice services. Test them, or ask the
equipment supplier for a cellular or network version.
Your fiber internet service at this address is on a different cable and is not affected.
Yours truly,
Network Planning, Business Services
```

## PMB\_ODFI\_Term\_Sheet\_TS-2291.pdf

[Open the file](inputs/PMB_ODFI_Term_Sheet_TS-2291.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Prairie Meridian Bank, N.A.
Payments Banking Group, Wichita, Kansas
Prairie Meridian Bank, N.A.   TS-2291 rev 2   Confidential
Page 1
Term sheet TS-2291, revision 2, May 12, 2026
Customer: Chisholm Ridge Payroll Services, Inc., Enid, Oklahoma (third-party sender)
Offer open for signature until 5:00 p.m. Central, June 30, 2026
1. Service
The Bank will act as originating depository financial institution for PPD credits (net pay), CCD debits (client
funding and tax impounds) and associated returns. The Company Identification for all batches will be
9210446105, assigned by the Bank. The Company Name field will remain CHISHOLM RIDGE PAY.
2. Files and transmission
Files are delivered by SFTP. The alternate is manual upload through the Bank's treasury portal with token
log-on. Dial-up transmission is not supported. The deadline for next-day and later entries is 7:00 p.m.
Central on banking days.
3. Exposure limits
3.1 Measure. Exposure on any banking day is the total of all credit Entries released to the Bank, by
whatever file, for which the related funding debit has not completed its return period. A funding debit
completes its return period at the opening of business on the second banking day after its settlement date.
Credits stay in Exposure through the close of the banking day before that.
3.2 Limits.
Period
Limit
Initial Period: the first 90 calendar days, beginning with the first full-production file
$9,250,000
Standard: after the Initial Period, if no uncured breach
$11,000,000
3.3 Excluded. Credits whose funding has been received by wire in the Customer's settlement account
before release are not counted in Exposure.
3.4 Over limit. A file that would take Exposure over the limit is suspended whole until Exposure falls or
cleared funds are deposited. The Bank does not release part of a file.
3.5 Changes. The limits above are the credit committee's present approval. A request for a different limit
before signature will be put to the committee, which meets each Wednesday. After signature, limits are
reviewed at the end of the Initial Period and then once a year.
4. Onboarding
4.1 Document pack. Before certification starts the Bank must hold: (1) signed agreement; (2) Nacha
third-party sender registration details; (3) latest annual ACH rules compliance audit; (4) ACH risk
assessment; (5) audited or reviewed financial statements; (6) the Customer's written procedures for fraud
monitoring of originated Entries, in force; (7) summary of the continuity plan; (8) client list with nested
third-party sender declaration.
4.2 Certification. Certification of an originating system takes 30 banking days, counted from the banking
day after the document pack is complete. It covers one originating system and file format. A different
originating system needs its own certification. Only one certification may be open at a time, and a second
may be opened only when the first system has run 20 banking days in full production.

--- page 2 of 2 ---
Term sheet TS-2291, ACH origination for third-party senders
Prairie Meridian Bank, N.A.   TS-2291 rev 2   Confidential
Page 2
4.3 Pilot. A pilot of 10 banking days follows, limited to 10% of Entries. The Customer's lead operator must
be present on each pilot day. Full production may start on the next banking day after a clean pilot.
4.4 Users. The Customer will nominate at least two makers and two approvers. No user may approve a
file that user uploaded. The entitlement administrator may hold neither right. Allow 10 banking days for
identity checks and tokens.
5. Fees
Item
Fee
Monthly maintenance
$450
Per Entry
$0.038
Per file
$6.00
Returned Entry
$2.75
Certification, first system
Waived
Certification, each later system
Waived if completed within 18 months
of signature
Incoming wire
$10.00
6. Reserve and reporting
A settlement reserve of $200,000 will be funded at signature. The Customer will report quarterly on returns
by type, and will tell the Bank within one banking day of any event that stops it from releasing files.
7. General
This term sheet summarizes the agreement to be signed and is confidential. The agreement incorporates
the Nacha Operating Rules.
For the Customer
For the Bank
Name and title:
Date:
T. Achterberg, Vice President, Payments Banking
Date:
```

## RE\_Change\_portfolio\_status\_and\_prices\_2026-06-05.eml

[Open the file](inputs/RE_Change_portfolio_status_and_prices_2026-06-05.eml) · email, 5 KB

```
From: Gerald Palmer <gpalmer@chisholmridgepay.com>
To: Emeka Huang <ehuang@chisholmridgepay.com>
Cc: Donald Tran <dtran@chisholmridgepay.com>, Eric Wilson <ewilson@chisholmridgepay.com>, Robert Fox <rfox@chisholmridgepay.com>, Opal Duncan <oduncan@chisholmridgepay.com>, Keoni Dixon <kdixon@chisholmridgepay.com>
Date: Fri, 05 Jun 2026 16:38:00 -0500
Subject: RE: Change portfolio: status and prices before 17 June

Emeka,

On the contingency fund, so that nobody has to ask twice:

- It is $95,000 and it is for costs that are not in an approved charter budget. There is no top-up this year.
- A commitment made now counts in full, even where the bill comes in 2027.
- If Woodward closes later than 31 July, its occupancy cost of $2,485 a month goes to the fund for each month after July. Woodward payroll does not.
- Any rent at Grainmen's Exchange after 31 August goes to the fund. Chestnut Commons rent is in the budget from 1 July whatever happens.
- Successor salary for Opal's job is budgeted from 1 October. If someone wants the person sooner, I can find September from vacancies.
- Cloud subscription is in the operating budget and starts when we go live.

I can take on another duty or two myself if it helps, as long as it is not system administration.

Gerald

Gerald Palmer, Chief Financial Officer
Chisholm Ridge Payroll Services, Inc.

-----Original Message-----
From: Donald Tran
Sent: Thursday, June 4, 2026 5:52 PM
To: Emeka Huang
Cc: management list
Subject: RE: Change portfolio: status and prices before 17 June

Emeka,

Prairie Meridian: ready to sign on 26 June. The document pack is done apart from item 6. I have told them that comes with CI-26-06 and they have not come back to me on it.

Sooner Plains would sell us 60 more days for $9,500. I have not asked for it.

If the committee thinks I am stretched, Plains ACH Consulting will send an AAP-accredited contractor at $125 an hour, 80 hours minimum. I do not think I need it.

I am away from 27 July to 7 August and will not have a connection. Opal knows the release screen.

Donald

-----Original Message-----
From: Keoni Dixon
Sent: Wednesday, June 3, 2026 4:15 PM
Subject: RE: Change portfolio: status and prices before 17 June

The Woodward notice letter is drafted and goes on 30 June.

On the 1 October date for Cloud: about 60 clients were on the webinar. Nothing in the client agreement ties us to a date. Two of the school districts asked whether it would change their September and October pay dates, and I said no.

We have good contacts for payroll at every client. For the larger ones we also have the treasurer or finance officer. A letter that needs something back from the client's own bank usually takes us four to five weeks to close out.

Keoni

-----Original Message-----
From: Opal Duncan
Sent: Wednesday, June 3, 2026 2:40 PM
Subject: RE: Change portfolio: status and prices before 17 June

My hours for the LedgerLine conversion are still 90, as in the effort sheet. If it helps I am willing to do some work after I retire, at $95 an hour, between 40 and 120 hours in all. I would want it signed by 16 October, before I go.

In January we set up three user fields in Payroll 7 for the new W-2: 18, 31 and 32. All clients have been accumulating since the first payroll of the year and I have spot-checked them.

Opal

-----Original Message-----
From: Eric Wilson
Sent: Wednesday, June 3, 2026 9:07 AM
Subject: RE: Change portfolio: status and prices before 17 June

Platform is on plan.

The Woodward replica is healthy and under five minutes behind Enid. The replication supplier charges $1,900 to stand by for a recovery test and wants two weeks' notice. We skipped the spring test because of the closure.

Hosted voice is bought with the new building. It will run over any internet connection. If we ever wanted it switched on before the move, the supplier's early activation charge is $1,850, all in, and that covers the number port and a cellular dialer for the intruder alarm.

Eric

-----Original Message-----
From: Robert Fox
Sent: Tuesday, June 2, 2026 11:26 AM
Subject: RE: Change portfolio: status and prices before 17 June

Chestnut Commons: the main fiber and the backup cable circuit were both lit on 27 May and tested clean.

The generator has slipped. The maker now ships on 10 September. The load test and acceptance are booked for Friday 25 September and the contractor has confirmed that in writing. I still want to go on the 3rd. The UPS gives us 25 minutes and the power has been good this spring. A trailer generator is $3,950 a month plus $1,400 delivery if anyone insists.

Cimarron Valley will change the move date at no charge if I tell them by 19 June. After that it is $1,200.

The old landlord says he has someone interested in our floor from the fall but nothing is signed.

Robert

-----Original Message-----
From: Emeka Huang
Sent: Monday, June 1, 2026 8:45 AM
To: management list
Subject: Change portfolio: status and prices before 17 June

All,

The charters are in. Before the committee meets on 17 June, please each send me a short status on your initiative, any date that has moved since 29 May, and a price for anything you have been quoted that is not in your budget.

Emeka
```

## SPBT\_Termination\_Notice\_2026-04-01.pdf

[Open the file](inputs/SPBT_Termination_Notice_2026-04-01.pdf) · PDF, 4 KB

```
Sooner Plains Bank & Trust
Treasury Services, Enid, Oklahoma  |  580-555-0140
Sooner Plains Bank & Trust. Member FDIC.   Ref TS/ACH/2026-0107
Page 1
April 1, 2026
By courier and email
Mr. Donald Tran, Treasury and ACH Operations Lead
Chisholm Ridge Payroll Services, Inc.
Enid, Oklahoma
Re: ACH Origination Agreement for Third-Party Senders dated March 9, 2017. Company Identification
1730448216. Notice of termination under section 14.2
Dear Mr. Tran:
Following the merger announced in January, the Bank has decided to withdraw from ACH origination for third-party
senders. This letter is the Bank's written notice of termination. We value the relationship and intend that the
wind-down be orderly. Your deposit, lending and wire services are not affected.
1. Termination date
The agreement ends 180 calendar days after the date of this letter. Files will be accepted until 6:00 p.m. Central on
that day. Files received later will be rejected whatever their effective entry date. Entries released on or before that
day will settle in the ordinary course.
2. Service during the wind-down
During the notice period your existing service continues at existing limits and prices, subject to the following.
Item
During the wind-down
File sources
Files are accepted only from the originating system now certified (LedgerLine Payroll 7). The
Bank will not certify a new system or format.
Users and entitlements
User, token and entitlement requests will be processed if received, complete, by June 30, 2026.
None will be accepted after that date. Deletions may be requested at any time.
Transmission
SFTP, with the dial-up modem service as alternate. Dial-up ends on the termination date.
Returns
Returned entries will be reported for 60 days after the termination date and charged to your
settlement account.
3. Extension
The Bank will consider one extension of 60 calendar days, on the same terms, for a fee of $9,500 payable in advance.
A request must be received by June 30, 2026. The Bank is not obliged to agree to a further extension.
4. Reserve
The settlement reserve of $150,000 will be released 75 days after the last file, less any unpaid returns.
Please direct operational questions to your treasury officer.
Yours sincerely,
L. Renfro
Senior Vice President, Treasury Services
```

## System\_Access\_Matrix\_2026-05.xlsx

[Open the file](inputs/System_Access_Matrix_2026-05.xlsx) · Excel workbook, 6 KB

**Sheet: Access matrix**

| System access matrix, May 2026 review (reviewed by E. Wilson, 14 May 2026) |   |   |   |   |
|---|---|---|---|---|
| System | Right | Holders | Count | Comment |
| Sooner Plains: ACH origination | Create / upload file (maker) | Donald Tran; Raul Maldonado | 2 |   |
| Sooner Plains: ACH origination | Approve and release file (approver) | Donald Tran; Opal Duncan; Raul Maldonado | 3 | Bank blocks a user from approving a file the same user uploaded |
| Sooner Plains: ACH origination | Entitlement administrator | Eric Wilson | 1 | Administrator cannot hold maker or approver rights |
| Sooner Plains: online banking | View balances and returns | Gerald Palmer; Donald Tran; Kathleen Hunter | 3 |   |
| Sooner Plains: wires | Initiate | Donald Tran | 1 |   |
| Sooner Plains: wires | Approve | Gerald Palmer; Kathleen Hunter | 2 |   |
| LedgerLine Payroll 7 | System administrator | Eric Wilson; J. Mabry (IT) | 2 |   |
| LedgerLine Payroll 7 | Payroll processor | 8 named users, Enid; 3 Woodward | 11 |   |
| LedgerLine Payroll 7 | Change employee bank details | 8 named users, Enid; 3 Woodward | 11 | Single-person entry, no second look |
| LedgerLine Payroll 7 | Tax configuration | Opal Duncan | 1 |   |
| Woodward replica server | Failover run book holder | Eric Wilson; Raul Maldonado | 2 | Raul is hands-on at site; Eric remote |
| EFTPS batch provider | Enrolled user, PIN holder | Opal Duncan | 1 |   |
| IRS e-Services (e-file) | Responsible official | Opal Duncan | 1 |   |
| OkTAP (Oklahoma Tax Commission) | Third-party filer logon | Opal Duncan; Raul Maldonado | 2 |   |
| Kansas Department of Revenue | Filer logon | Opal Duncan | 1 |   |
| SSA Business Services Online | W-2 submission | Opal Duncan | 1 |   |
| Grainmen's Exchange | Server room key | Eric Wilson; Robert Fox; J. Mabry | 3 |   |
| Fire and intruder alarm | Key-holder call list | Robert Fox; Eric Wilson | 2 |   |
| Client portal | Administrator | Keoni Dixon; J. Mabry | 2 |   |
| Emergency text service | Sender | Kathleen Hunter; Emeka Huang; Robert Fox | 3 |   |
