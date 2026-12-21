# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Case\_NRS-26-03187.pdf

[Open the file](inputs/Case_NRS-26-03187.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Natoma Rental Systems, Inc. - Technical Support - Case NRS-26-03187
Page 1
Support Case NRS-26-03187
Field
Detail
Customer
Mokelumne Equipment Rental Co. (customer code MOKE), 4 branches: 01 Stockton, 02 Manteca, 03 Lodi, 04
Tracy
Contact
Beverly James, Controller
Product
Natoma Counter 8.4.0 (upgraded from 8.3.6 on Sunday 05/03/2026); Driver App 3.0.2
Subject
Invoice totals disputed since the 8.4 upgrade
Opened
06/08/2026 08:52 by phone, Tamika Collins, Technical Support
Priority
2 - High (billing)
Referred to
Quality Assurance, 06/12/2026. Assigned: Arjun Morales, QA Analyst. Approved: Yolanda Ortega, Support
Manager
Due to customer
Thursday 06/18/2026
Disputed invoices reported by the customer
Invoice
Branch
Account
Total billed
What the account told the branch
118668
Lodi
Woodbridge Cellars
Maintenance
1,138.30
Out Friday, back Saturday at about the same time.
Charged two days on both machines.
118675
Manteca
Manteca Unified Facilities
3,519.13
One backhoe for the job. The first broke down and was
swapped. Says he is being charged for two backhoes.
118698
Lodi
Port Stockton Marine Repair
2,098.25
Boom lift was swapped Monday morning. Boom charge
is twice what he was quoted for the job.
118729
Stockton
Brannan Slough Constructors
981.53
Rate on the mini excavator is higher than this account
has been paying.
118741
Tracy
Grant Line Masonry
1,273.16
Had the skid steer five days and was charged a full
week.
118750
Tracy
Lathrop Distribution Partners
1,533.87
Telehandler swapped on the second day. Total is more
than one week on the rate sheet.
118859
Lodi
City of Lodi Public Works
791.71
Back the next day within the hour. Charged two days.
Support notes
06/08/2026 09:20 - T. Collins
Call with Ms. James. Seven accounts have disputed invoices since the upgrade. She had no disputes of this kind in
March or April. Branches are still invoicing. She has asked them to hold credits until we explain the cause. She
confirmed that their printed rental terms give one hour of grace at every branch.
06/09/2026 11:30 - T. Collins
Remote session with Maria Brown (their systems administrator). Server, database and workstations are all on 8.4.0.
No errors in the application log. Nightly jobs are clean. All driver phones are on 3.0.2. Took last night's backup for a
test copy.
06/10/2026 10:55 - T. Collins
Re-rated the seven invoices in the copy (MOKE_COPY) with the rating trace on. Every one comes out to the same
total as the invoice they sent. Also re-rated 118715 and 118812, two contracts with an equipment exchange that
nobody has disputed. Trace file attached.
06/10/2026 14:10 - T. Collins
Tried to reproduce the exchange complaint. Keyed a new contract at the counter in the copy, exchanged the
machine on day 2 from the Exchange screen, closed on day 4. Charged as one rental. Could not get the double
charge.

--- page 2 of 2 ---
Natoma Rental Systems, Inc. - Technical Support - Case NRS-26-03187
Page 2
06/11/2026 15:35 - T. Collins
Not a workstation or installation problem as far as I can tell. Asked Ms. James for a release of their billing data so
QA can look at all invoices and not only the seven. She agreed.
06/12/2026 18:05 - T. Collins
Extracts taken at 18:00, after all branches closed. Invoices run from 04/01/2026 to 06/12/2026, 740 in all. Contract
lines cover those invoices plus every contract open at the time of the extract. Referred to QA.
Attachments
File
Content
invoices.csv
One row per posted invoice, 04/01/2026 to 06/12/2026
contract_lines.csv
One row per equipment line. INVOICE_NO is blank while the contract is open
setup_tables.xlsx
Branch, charge, rate book, account and price agreement setup as of
06/12/2026 18:00
setup_audit.csv
Setup changes logged 04/01/2026 to 06/12/2026
rate_trace_20260610.log
Rating trace from the test copy
Counter_8.4_Release_Notes.pdf
Release notes sent to customers
Counter_User_Guide_Ch7_Rental_Charges.pdf
User guide chapter on rental charges
Codes in contract_lines.csv
Column
Values
LINE_TYPE
RENT = on the contract when opened; ADD = equipment added later; EXCH = replacement for a
unit taken off
ENTRY_SRC
CTR = keyed at a counter workstation; DRV = recorded in the Driver App
ORIG_LINE
Line number of the unit that the replacement belongs to
OUT_DT / IN_DT
Time out and time in. IN_DT is blank while the unit is out
RATE_DAY / WEEK / 4WK
Rates on the line after any price agreement
BILLED_DAYS / LINE_RENTAL
As posted. Blank while the contract is open
OVR_REASON
Filled in when a counter user replaced the calculated line rental with an amount of their own
```

## Counter\_8.4\_Release\_Notes.pdf

[Open the file](inputs/Counter_8.4_Release_Notes.pdf) · PDF, 4 KB

```
Natoma Rental Systems, Inc., Sacramento, CA - Natoma Counter 8.4.0 Release Notes
Page 1
Natoma Counter 8.4.0 Release Notes
General release: April 20, 2026. Upgrades from 8.3.4 and later. Requires Driver App 3.0.
New and changed
No.
Area
Change
NC-5102
Driver App
Field Exchange. Drivers can now exchange a unit at the job site. The driver scans the unit coming off
and the unit going on. The first unit is closed at the time of the scan and the replacement is added to
the contract as a new line. Before 8.4, all exchanges were keyed at the counter.
NC-5110
Driver App
Field Add. Drivers can add equipment to an open contract at the job site.
NC-5087
Setup
Grace period is now set by branch. The company value is copied to each branch during the upgrade.
The field is on the Branch screen, below Saturday hours.
NC-5093
Setup
Saturday hours added to the Branch screen. Every branch is set to 07:00-12:00 during the upgrade.
Please check and correct them.
NC-5066
Setup
Driver App can be turned on one branch at a time.
NC-5121
Contracts
Exchange screen at the counter redesigned. The reason for the exchange is now required.
NC-5049
Contracts
F9 Estimate Charges can be used on any open contract.
NC-5133
Reports
Utilization report can be run by class or by asset.
NC-5140
Receivables
Statements can be e-mailed to more than one address per account.
Corrected
No.
Area
Correction
NC-4978
Contracts
Contract print no longer cuts off asset descriptions over 40 characters.
NC-5012
Receivables
Aging report now sorts by account name when that option is chosen.
NC-5031
Reservations
A reservation for a retired asset now gives a warning.
NC-5058
Setup
The setup audit file now records the user who reset a password.
NC-5077
Contracts
Asset lookup is faster at branches with more than 2,000 assets.
Known limitations
No.
Area
Limitation
NC-5150
Driver App
Photos over 8 MB are not uploaded. Retake the photo at a lower resolution.
NC-5154
Reports
The utilization report by asset does not print in landscape.
Not changed
Rate book, price agreement, damage waiver, environmental fee and tax calculations are the same as in 8.3.
Upgrade steps
1. Back up the database and close all workstations.
2. Run the server upgrade. Branch values are converted at the end of this step.
3. Upgrade the workstations.
4. Review the Branch screen for each branch.
5. Turn on Driver App at each branch when its drivers have version 3.0 or later.
Questions: Technical Support, weekdays 06:00 to 18:00 Pacific, support@natomarental.com
```

## Counter\_User\_Guide\_Ch7\_Rental\_Charges.pdf

[Open the file](inputs/Counter_User_Guide_Ch7_Rental_Charges.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Natoma Counter 8.4 User Guide - Chapter 7 - Prepared for Mokelumne Equipment Rental Co.
Page 1
Natoma Counter 8.4 User Guide
Chapter 7. Rental Charges
This chapter explains how Counter works out the charges on a contract when you close it. Rates, fees and tax rates
are your own settings. See Chapter 3 to change them.
7.1 Counting rental days
A rental day is 24 hours from the time out. Saturdays, Sundays and holidays count. Counter takes the time from out
to in, counts the full 24-hour days, and looks at the minutes left over. If the minutes left over are more than the
branch grace period, one more day is added. If they are equal to or less than the grace period, they are not
charged. Every rental is charged at least one day.
The grace period is set in minutes for each branch (Setup > Branch > GRACE_MIN). A change applies to contracts
closed after the change is saved. It does not affect invoices already posted.
7.2 Day, week and 4-week rates
Each equipment class has a day, a week (7 days) and a 4-week (28 days) rate. Counter charges full 4-week periods
first, then full weeks, then days, and never lets a shorter period cost more than the next longer one:
• the days left after full weeks are charged at the day rate, up to the week rate
• the weeks and days left after full 4-week periods are charged together, up to the 4-week rate
Class
Time out to time in
Days
Calculation
Line rental
SC019
3 days 0 h 45 min, grace 60
3
3 x 95.00 = 285.00, more than one week
245.00
EX035
10 days
10
1 week 1,065.00 + 3 days 885.00
1,950.00
EX035
26 days
26
3 weeks 3,195.00 + 5 days at the week rate 1,065.00 =
4,260.00, more than 4 weeks
2,590.00
EX035
32 days
32
4 weeks 2,590.00 + 4 days at the week rate 1,065.00
3,655.00
7.3 Price agreements
A price agreement takes a percentage off the rate book for one account. Each rate is reduced and rounded to the
cent. Counter uses the agreement in force on the date the contract is opened, for the whole contract. If no
agreement is in force on that date, rate book prices apply. An agreement ends at midnight on its end date. Counter
does not renew agreements.
7.4 Equipment exchanges
When a unit is replaced during a rental, the customer has one rental, not two. Days are counted from the time out of
the original unit to the time in of the last replacement, and the rates of the original unit's class apply even if the
replacement is of another class. The original line shows the full charge. Each replacement line shows 0 days and
0.00.
Example: a roller (RO033) goes out on Monday at 08:00 and is exchanged on Wednesday at 08:00. The
replacement comes back on the following Sunday at 08:00. This is one rental of 6 days, charged at the week rate,
815.00.
A line of type ADD is extra equipment. It is always a separate rental and starts at its own time out.
7.5 Linking a replacement to its original line
Counter uses the original line number (ORIG_LINE) to tie a replacement to the unit it replaced. You can enter or
correct it as long as the contract is open:

--- page 2 of 2 ---
Natoma Counter 8.4 User Guide - Chapter 7 - Prepared for Mokelumne Equipment Rental Co.
Page 2
1. Open the contract and choose Lines.
2. Select the replacement line and press F7, Link to Original.
3. Select the line of the first unit that was sent out and save.
4. Press F9, Estimate Charges, to see the result before you close.
If a unit has been exchanged more than once, link every replacement to the first unit.
7.6 Other charges and tax
Charge
How it is worked out
Damage waiver (DW)
Percentage of the total rental, on contracts marked DW = Y
Environmental fee (ENV)
Percentage of the total rental, up to a maximum per invoice
Delivery
Amount entered on the contract
Sales tax
Branch tax rate x (rental + environmental fee), for taxable accounts. In your setup damage waiver and
delivery are not taxed
Total
Rental + damage waiver + environmental fee + delivery + sales tax
Each charge is rounded to the cent, with half a cent rounded up. Percentages and the maximum are in Setup >
Charges.
7.7 Overriding a line
A user with override rights can replace the calculated rental on a line before closing. A reason is required. Counter
bills the amount entered and works out fees and tax from it.
7.8 Correcting a posted invoice
A posted invoice cannot be re-rated or reopened. If it was too high, issue a credit memo against it (Chapter 9,
Receivables). Credit memos can be applied to open invoices or refunded if the invoice has been paid.
```

## contract\_lines.csv

[Open the file](inputs/contract_lines.csv) · CSV table, 163 KB

| CONTRACT\_NO | LINE\_NO | BRANCH | ACCT\_NO | INVOICE\_NO | LINE\_TYPE | ENTRY\_SRC | ORIG\_LINE | CLASS | ASSET\_NO | DESCRIPTION | OUT\_DT | IN\_DT | RATE\_DAY | RATE\_WEEK | RATE\_4WK |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R040630 | 1 | 02 | 10618 | 118259 | RENT | CTR |   | TH080 | TH80-201 | Telehandler 8000 lb | 03/10/2026 07:01 | 03/11/2026 12:57 | 346.50 | 1111.50 | 2664.00 |
| R040630 | 2 | 02 | 10618 | 118259 | EXCH | CTR | 1 | TH080 | TH80-202 | Telehandler 8000 lb | 03/11/2026 12:57 | 04/07/2026 07:05 | 346.50 | 1111.50 | 2664.00 |
| R040630 | 3 | 02 | 10618 | 118259 | RENT | CTR |   | EX035 | EX35-201 | Mini excavator 3.5T | 03/10/2026 07:01 | 04/06/2026 07:38 | 265.50 | 958.50 | 2331.00 |
| R040648 | 1 | 04 | 10412 | 118339 | RENT | CTR |   | SC019 | SC19-402 | Scissor lift 19 ft electric | 03/11/2026 07:23 | 04/15/2026 13:19 | 95.00 | 245.00 | 525.00 |
| R040698 | 1 | 03 | 10838 | 118222 | RENT | CTR |   | SS175 | SS17-301 | Skid steer wheeled 1750 lb | 03/13/2026 09:55 | 04/02/2026 14:29 | 265.00 | 940.00 | 2290.00 |
| R040701 | 1 | 01 | 10325 | 118234 | RENT | CTR |   | EX050 | EX50-101 | Mini excavator 5T | 03/14/2026 08:13 | 04/04/2026 11:46 | 337.25 | 1225.50 | 2992.50 |
| R040707 | 1 | 02 | 10651 | 118231 | RENT | CTR |   | SC026 | SC26-201 | Scissor lift 26 ft electric | 03/14/2026 09:19 | 04/04/2026 08:13 | 135.00 | 345.00 | 745.00 |
| R040714 | 1 | 02 | 10582 | 118306 | RENT | CTR |   | GN070 | GN70-201 | Generator 70 kVA towable | 03/16/2026 09:45 | 04/13/2026 07:34 | 275.00 | 825.00 | 1980.00 |
| R040714 | 2 | 02 | 10582 | 118306 | ADD | CTR |   | CT210 | CT21-201 | Compact track loader 2100 lb | 03/17/2026 08:07 | 03/30/2026 09:09 | 345.00 | 1240.00 | 3060.00 |
| R040714 | 3 | 02 | 10582 | 118306 | EXCH | CTR | 2 | CT210 | CT21-202 | Compact track loader 2100 lb | 03/30/2026 09:09 | 04/13/2026 07:34 | 345.00 | 1240.00 | 3060.00 |
| R040727 | 1 | 01 | 10719 | 118320 | RENT | CTR |   | EX035 | EX35-101 | Mini excavator 3.5T | 03/17/2026 08:37 | 04/14/2026 09:52 | 295.00 | 1065.00 | 2590.00 |
| R040732 | 1 | 04 | 10992 | 118400 | RENT | CTR |   | BL045 | BL45-401 | Articulating boom 45 ft | 03/17/2026 10:54 | 03/28/2026 11:09 | 310.00 | 935.00 | 2240.00 |
| R040732 | 2 | 04 | 10992 | 118400 | EXCH | CTR | 1 | BL045 | BL45-402 | Articulating boom 45 ft | 03/28/2026 11:09 | 04/21/2026 16:51 | 310.00 | 935.00 | 2240.00 |
| R040733 | 1 | 02 | 10494 | 118228 | RENT | CTR |   | CT210 | CT21-203 | Compact track loader 2100 lb | 03/17/2026 12:46 | 04/03/2026 13:43 | 345.00 | 1240.00 | 3060.00 |
| R040733 | 2 | 02 | 10494 | 118228 | RENT | CTR |   | PC200 | PC20-203 | Plate compactor 200 lb | 03/17/2026 12:46 | 04/01/2026 12:23 | 85.00 | 290.00 | 710.00 |
| R040738 | 1 | 01 | 10928 | 118406 | RENT | CTR |   | SC019 | SC19-101 | Scissor lift 19 ft electric | 03/18/2026 07:49 | 04/22/2026 12:49 | 95.00 | 245.00 | 525.00 |
| R040738 | 2 | 01 | 10928 | 118406 | RENT | CTR |   | LT004 | LT04-101 | Light tower 4-head | 03/18/2026 07:49 | 04/22/2026 12:49 | 110.00 | 315.00 | 725.00 |
| R040738 | 3 | 01 | 10928 | 118406 | ADD | CTR |   | BH414 | BH14-101 | Backhoe loader 14 ft | 03/19/2026 07:40 | 04/22/2026 12:49 | 325.00 | 1180.00 | 2890.00 |
| R040739 | 1 | 02 | 10412 | 118206 | RENT | CTR |   | BL045 | BL45-201 | Articulating boom 45 ft | 03/18/2026 08:06 | 04/01/2026 07:14 | 310.00 | 935.00 | 2240.00 |
| R040741 | 1 | 04 | 10665 | 118217 | RENT | CTR |   | TH055 | TH55-403 | Telehandler 5500 lb | 03/18/2026 09:25 | 04/01/2026 15:11 | 310.00 | 995.00 | 2390.00 |
| R040741 | 2 | 04 | 10665 | 118217 | RENT | CTR |   | BL060 | BL60-401 | Telescopic boom 60 ft | 03/18/2026 09:25 | 04/01/2026 15:11 | 425.00 | 1290.00 | 3080.00 |
| R040743 | 1 | 03 | 10973 | 118330 | RENT | CTR |   | CS014 | CS14-301 | Cut-off saw 14 in | 03/18/2026 10:35 | 04/15/2026 08:21 | 70.00 | 240.00 | 590.00 |
| R040758 | 1 | 01 | 10452 | 118274 | RENT | CTR |   | TR012 | TW12-101 | Trencher walk-behind 12 in | 03/19/2026 10:07 | 04/09/2026 07:17 | 145.00 | 495.00 | 1240.00 |
| R040788 | 1 | 04 | 10380 | 118227 | RENT | CTR |   | EX080 | EX80-401 | Excavator 8T | 03/20/2026 14:16 | 04/03/2026 13:35 | 485.00 | 1795.00 | 4480.00 |
| R040791 | 1 | 02 | 10928 | 118359 | RENT | CTR |   | CT210 | CT21-204 | Compact track loader 2100 lb | 03/21/2026 08:24 | 04/18/2026 08:01 | 345.00 | 1240.00 | 3060.00 |
| R040796 | 1 | 01 | 10699 | 118305 | RENT | CTR |   | CT210 | CT21-103 | Compact track loader 2100 lb | 03/23/2026 08:21 | 04/13/2026 07:06 | 345.00 | 1240.00 | 3060.00 |
| R040798 | 1 | 03 | 10478 | 118248 | RENT | CTR |   | PC200 | PC20-301 | Plate compactor 200 lb | 03/23/2026 09:04 | 04/06/2026 12:12 | 85.00 | 290.00 | 710.00 |
| R040807 | 1 | 01 | 10906 | 118232 | RENT | CTR |   | TH055 | TH55-102 | Telehandler 5500 lb | 03/24/2026 07:14 | 04/01/2026 11:46 | 285.20 | 915.40 | 2198.80 |
| R040807 | 2 | 01 | 10906 | 118232 | EXCH | CTR | 1 | TH055 | TH55-101 | Telehandler 5500 lb | 04/01/2026 11:46 | 04/01/2026 14:51 | 285.20 | 915.40 | 2198.80 |
| R040807 | 3 | 01 | 10906 | 118232 | EXCH | CTR | 1 | TH055 | TH55-103 | Telehandler 5500 lb | 04/01/2026 14:51 | 04/04/2026 08:11 | 285.20 | 915.40 | 2198.80 |
| R040822 | 1 | 04 | 10868 | 118266 | RENT | CTR |   | GN025 | GN25-402 | Generator 25 kVA towable | 03/25/2026 09:36 | 04/08/2026 07:30 | 165.00 | 490.00 | 1190.00 |
| R040826 | 1 | 01 | 10452 | 118269 | RENT | CTR |   | GN025 | GN25-101 | Generator 25 kVA towable | 03/25/2026 12:14 | 04/08/2026 12:21 | 165.00 | 490.00 | 1190.00 |
| R040831 | 1 | 01 | 10554 | 118276 | RENT | CTR |   | PC200 | PC20-101 | Plate compactor 200 lb | 03/26/2026 09:14 | 04/09/2026 09:55 | 85.00 | 290.00 | 710.00 |
| R040833 | 1 | 01 | 11115 | 118567 | RENT | CTR |   | SC026 | SC26-101 | Scissor lift 26 ft electric | 03/26/2026 09:55 | 05/07/2026 07:14 | 135.00 | 345.00 | 745.00 |
| R040840 | 1 | 01 | 10973 | 118426 | RENT | CTR |   | AC185 | AC18-101 | Air compressor 185 cfm | 03/27/2026 07:14 | 04/20/2026 08:42 | 130.00 | 390.00 | 935.00 |
| R040840 | 2 | 01 | 10973 | 118426 | EXCH | CTR | 1 | AC185 | AC18-103 | Air compressor 185 cfm | 04/20/2026 08:42 | 04/22/2026 15:15 | 130.00 | 390.00 | 935.00 |
| R040840 | 3 | 01 | 10973 | 118426 | EXCH | CTR | 1 | AC185 | AC18-102 | Air compressor 185 cfm | 04/22/2026 15:15 | 04/24/2026 10:58 | 130.00 | 390.00 | 935.00 |
| R040841 | 1 | 02 | 10665 | 118290 | RENT | CTR |   | CT210 | CT21-207 | Compact track loader 2100 lb | 03/27/2026 07:44 | 04/10/2026 08:33 | 345.00 | 1240.00 | 3060.00 |
| R040842 | 1 | 01 | 10599 | 118498 | RENT | CTR |   | PC200 | PC20-103 | Plate compactor 200 lb | 03/27/2026 08:16 | 05/01/2026 08:50 | 85.00 | 290.00 | 710.00 |
| R040844 | 1 | 02 | 10395 | 118243 | RENT | CTR |   | CT210 | CT21-208 | Compact track loader 2100 lb | 03/27/2026 08:18 | 04/01/2026 14:19 | 345.00 | 1240.00 | 3060.00 |
| R040844 | 2 | 02 | 10395 | 118243 | EXCH | CTR | 1 | CT210 | CT21-205 | Compact track loader 2100 lb | 04/01/2026 14:19 | 04/04/2026 10:16 | 345.00 | 1240.00 | 3060.00 |
| R040844 | 3 | 02 | 10395 | 118243 | EXCH | CTR | 1 | CT210 | CT21-201 | Compact track loader 2100 lb | 04/04/2026 10:16 | 04/06/2026 09:12 | 345.00 | 1240.00 | 3060.00 |
| R040850 | 1 | 04 | 10618 | 118430 | RENT | CTR |   | PC200 | PC20-401 | Plate compactor 200 lb | 03/27/2026 09:00 | 04/24/2026 14:40 | 76.50 | 261.00 | 639.00 |
| R040852 | 1 | 01 | 11025 | 118221 | RENT | CTR |   | SC026 | SC26-103 | Scissor lift 26 ft electric | 03/27/2026 09:14 | 04/02/2026 10:01 | 135.00 | 345.00 | 745.00 |
| R040853 | 1 | 01 | 10741 | 118351 | RENT | CTR |   | AC185 | AC18-104 | Air compressor 185 cfm | 03/27/2026 10:11 | 04/17/2026 08:10 | 130.00 | 390.00 | 935.00 |
| R040856 | 1 | 04 | 10277 | 118271 | RENT | CTR |   | PC200 | PC20-402 | Plate compactor 200 lb | 03/27/2026 12:44 | 04/08/2026 13:24 | 85.00 | 290.00 | 710.00 |
| R040858 | 1 | 03 | 10928 | 118253 | RENT | CTR |   | CS014 | CS14-303 | Cut-off saw 14 in | 03/27/2026 15:08 | 04/06/2026 15:03 | 70.00 | 240.00 | 590.00 |
| R040858 | 2 | 03 | 10928 | 118253 | ADD | CTR |   | LT004 | LT04-302 | Light tower 4-head | 03/28/2026 08:55 | 04/06/2026 15:03 | 110.00 | 315.00 | 725.00 |
| R040863 | 1 | 02 | 10180 | 118361 | RENT | CTR |   | GN025 | GN25-202 | Generator 25 kVA towable | 03/28/2026 08:59 | 04/18/2026 08:03 | 165.00 | 490.00 | 1190.00 |
| R040867 | 1 | 01 | 10992 | 118245 | RENT | CTR |   | CT210 | CT21-101 | Compact track loader 2100 lb | 03/30/2026 07:15 | 04/06/2026 10:52 | 345.00 | 1240.00 | 3060.00 |
| R040869 | 1 | 02 | 11055 | 118239 | RENT | CTR |   | WP003 | WP03-202 | Trash pump 3 in | 03/30/2026 07:46 | 04/06/2026 07:29 | 75.00 | 255.00 | 620.00 |
| R040869 | 2 | 02 | 11055 | 118239 | RENT | CTR |   | BH414 | BH14-201 | Backhoe loader 14 ft | 03/30/2026 07:46 | 04/06/2026 07:29 | 325.00 | 1180.00 | 2890.00 |
| R040873 | 1 | 01 | 10973 | 118220 | RENT | CTR |   | RM150 | RM15-101 | Rammer 150 lb | 03/30/2026 10:18 | 04/02/2026 09:56 | 80.00 | 275.00 | 675.00 |
| R040874 | 1 | 04 | 10554 | 118210 | RENT | CTR |   | TH080 | TH80-401 | Telehandler 8000 lb | 03/30/2026 10:31 | 04/01/2026 10:53 | 385.00 | 1235.00 | 2960.00 |
| R040877 | 1 | 01 | 10265 | 118212 | RENT | CTR |   | PC200 | PC20-102 | Plate compactor 200 lb | 03/30/2026 11:57 | 04/01/2026 12:50 | 74.80 | 255.20 | 624.80 |
| R040879 | 1 | 01 | 10754 | 118316 | RENT | CTR |   | EX050 | EX50-102 | Mini excavator 5T | 03/30/2026 12:32 | 04/09/2026 10:03 | 355.00 | 1290.00 | 3150.00 |
| R040879 | 2 | 01 | 10754 | 118316 | EXCH | CTR | 1 | EX050 | EX50-101 | Mini excavator 5T | 04/09/2026 10:03 | 04/13/2026 12:29 | 355.00 | 1290.00 | 3150.00 |
| R040879 | 3 | 01 | 10754 | 118316 | RENT | CTR |   | AC185 | AC18-102 | Air compressor 185 cfm | 03/30/2026 12:32 | 04/13/2026 12:29 | 130.00 | 390.00 | 935.00 |
| R040879 | 4 | 01 | 10754 | 118316 | RENT | CTR |   | PC200 | PC20-104 | Plate compactor 200 lb | 03/30/2026 12:32 | 04/13/2026 12:29 | 85.00 | 290.00 | 710.00 |

… (1,123 more rows and more columns in the original file)

## invoices.csv

[Open the file](inputs/invoices.csv) · CSV table, 85 KB

| INVOICE\_NO | INVOICE\_DT | BRANCH | CONTRACT\_NO | ACCT\_NO | ACCT\_NAME | DW\_FLAG | RENTAL | DAMAGE\_WAIVER | ENV\_FEE | DELIVERY | SALES\_TAX | TOTAL | STATUS | CLOSED\_BY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 118205 | 04/01/2026 07:26 | 03 | R040888 | 10494 | Highway 12 Fence Co | Y | 145.00 | 17.40 | 2.54 | 0.00 | 12.17 | 177.11 | PAID | lod02 |
| 118206 | 04/01/2026 07:29 | 02 | R040739 | 10412 | River Islands Landscape | Y | 1870.00 | 224.40 | 32.73 | 125.00 | 156.98 | 2409.11 | PAID | mtc01 |
| 118207 | 04/01/2026 07:31 | 02 | R040890 | 10886 | Manteca Unified Facilities | Y | 355.00 | 42.60 | 6.21 | 125.00 | 29.80 | 558.61 | PAID | mtc01 |
| 118208 | 04/01/2026 07:51 | 01 | R040884 | 10265 | Altamont Site Work Inc | Y | 299.20 | 35.90 | 5.24 | 125.00 | 27.40 | 492.74 | PAID | stk04 |
| 118209 | 04/01/2026 10:14 | 01 | R040893 | 10754 | Grant Line Masonry | Y | 565.00 | 67.80 | 9.89 | 210.00 | 51.74 | 904.43 | OPEN | stk01 |
| 118210 | 04/01/2026 11:14 | 04 | R040874 | 10554 | March Lane Property Mgmt | Y | 695.00 | 83.40 | 12.16 | 210.00 | 58.34 | 1058.90 | PAID | trc01 |
| 118211 | 04/01/2026 11:15 | 01 | R040899 | 10618 | Mormon Slough Pipeline | Y | 76.50 | 9.18 | 1.34 | 0.00 | 7.01 | 94.03 | PAID | stk01 |
| 118212 | 04/01/2026 13:16 | 01 | R040877 | 10265 | Altamont Site Work Inc | Y | 149.60 | 17.95 | 2.62 | 0.00 | 13.70 | 183.87 | PAID | stk02 |
| 118213 | 04/01/2026 13:48 | 04 | R040881 | 10554 | March Lane Property Mgmt | Y | 530.00 | 63.60 | 9.28 | 160.00 | 44.49 | 807.37 | PAID | trc01 |
| 118214 | 04/01/2026 14:00 | 02 | R040900 | 10138 | Delta Crest Grading &amp; Paving | N | 415.00 | 0.00 | 7.26 | 95.00 | 34.84 | 552.10 | PAID | mtc02 |
| 118215 | 04/01/2026 14:16 | 04 | R040901 | 11128 | Cash account - walk-in | Y | 310.00 | 37.20 | 5.43 | 125.00 | 26.02 | 503.65 | PAID | trc01 |
| 118216 | 04/01/2026 15:13 | 03 | R040895 | 11073 | Interstate 5 Traffic Control | Y | 470.00 | 56.40 | 8.23 | 125.00 | 39.45 | 699.08 | PAID | lod01 |
| 118217 | 04/01/2026 15:48 | 04 | R040741 | 10665 | Union Island Farms | Y | 5305.00 | 636.60 | 35.00 | 125.00 | 440.55 | 6542.15 | PAID | trc03 |
| 118218 | 04/02/2026 07:40 | 02 | R040908 | 10412 | River Islands Landscape | Y | 185.00 | 22.20 | 3.24 | 0.00 | 15.53 | 225.97 | PAID | mtc01 |
| 118219 | 04/02/2026 09:46 | 02 | R040909 | 11128 | Cash account - walk-in | Y | 345.00 | 41.40 | 6.04 | 210.00 | 28.96 | 631.40 | PAID | mtc01 |
| 118220 | 04/02/2026 10:26 | 01 | R040873 | 10973 | Peltier Road Winery Svcs | N | 240.00 | 0.00 | 4.20 | 0.00 | 21.98 | 266.18 | PAID | stk01 |
| 118221 | 04/02/2026 10:28 | 01 | R040852 | 11025 | Cherokee Lane Body &amp; Frame | N | 345.00 | 0.00 | 6.04 | 0.00 | 31.59 | 382.63 | PAID | stk04 |
| 118222 | 04/02/2026 14:58 | 03 | R040698 | 10838 | Spreckels Park Logistics | N | 2290.00 | 0.00 | 35.00 | 125.00 | 191.81 | 2641.81 | PAID | lod02 |
| 118223 | 04/03/2026 07:08 | 01 | R040912 | 10554 | March Lane Property Mgmt | Y | 760.00 | 91.20 | 13.30 | 210.00 | 69.60 | 1144.10 | PAID | stk04 |
| 118224 | 04/03/2026 09:23 | 04 | R040920 | 11025 | Cherokee Lane Body &amp; Frame | N | 235.00 | 0.00 | 4.11 | 0.00 | 19.73 | 258.84 | PAID | trc01 |
| 118225 | 04/03/2026 10:44 | 02 | R040924 | 10193 | Port Stockton Marine Repair | N | 485.00 | 0.00 | 8.49 | 95.00 | 40.71 | 629.20 | PAID | mtc01 |
| 118226 | 04/03/2026 12:17 | 04 | R040923 | 11128 | Cash account - walk-in | Y | 260.00 | 31.20 | 4.55 | 0.00 | 21.83 | 317.58 | PAID | trc01 |
| 118227 | 04/03/2026 13:45 | 04 | R040788 | 10380 | Banta Road Excavation | Y | 3590.00 | 430.80 | 35.00 | 125.00 | 299.06 | 4479.86 | PAID | trc01 |
| 118228 | 04/03/2026 14:05 | 02 | R040733 | 10494 | Highway 12 Fence Co | Y | 3725.00 | 447.00 | 35.00 | 125.00 | 310.20 | 4642.20 | PAID | mtc01 |
| 118229 | 04/03/2026 14:36 | 03 | R040898 | 11025 | Cherokee Lane Body &amp; Frame | N | 1110.00 | 0.00 | 19.43 | 0.00 | 93.18 | 1222.61 | PAID | lod01 |
| 118230 | 04/04/2026 08:23 | 02 | R040919 | 10838 | Spreckels Park Logistics | N | 770.00 | 0.00 | 13.48 | 0.00 | 64.64 | 848.12 | PAID | mtc01 |
| 118231 | 04/04/2026 08:30 | 02 | R040707 | 10651 | Collegeville Asphalt | N | 745.00 | 0.00 | 13.04 | 210.00 | 62.54 | 1030.58 | PAID | mtc02 |
| 118232 | 04/04/2026 08:56 | 01 | R040807 | 10906 | City of Lodi Public Works | Y | 1830.80 | 219.70 | 32.04 | 0.00 | 167.66 | 2250.20 | PAID | stk04 |
| 118233 | 04/04/2026 11:54 | 04 | R040932 | 10719 | Tracy Triangle Solar | N | 430.00 | 0.00 | 7.53 | 160.00 | 36.10 | 633.63 | PAID | trc01 |
| 118234 | 04/04/2026 12:04 | 01 | R040701 | 10325 | Lathrop Distribution Partners | Y | 2992.50 | 359.10 | 35.00 | 125.00 | 272.48 | 3784.08 | PAID | stk02 |
| 118235 | 04/04/2026 12:25 | 01 | R040915 | 10120 | Brannan Slough Constructors | N | 293.25 | 0.00 | 5.13 | 95.00 | 26.85 | 420.23 | PAID | stk02 |
| 118236 | 04/04/2026 12:27 | 03 | R040916 | 11128 | Cash account - walk-in | Y | 490.00 | 58.80 | 8.58 | 0.00 | 41.13 | 598.51 | PAID | lod01 |
| 118237 | 04/04/2026 12:29 | 01 | R040892 | 10158 | San Joaquin Underground Inc | Y | 1161.00 | 139.32 | 20.32 | 0.00 | 106.32 | 1426.96 | PAID | stk01 |
| 118238 | 04/04/2026 12:31 | 01 | R040936 | 10754 | Grant Line Masonry | Y | 190.00 | 22.80 | 3.33 | 0.00 | 17.40 | 233.53 | PAID | stk04 |
| 118239 | 04/06/2026 07:43 | 02 | R040869 | 11055 | U.S. Government - Sharpe Depot Contracts | Y | 1435.00 | 172.20 | 25.11 | 125.00 | 0.00 | 1757.31 | PAID | mtc02 |
| 118240 | 04/06/2026 08:27 | 04 | R040905 | 10277 | Pacheco Pass Drilling | Y | 495.00 | 59.40 | 8.66 | 0.00 | 41.55 | 604.61 | PAID | trc03 |
| 118241 | 04/06/2026 08:40 | 04 | R040938 | 10325 | Lathrop Distribution Partners | Y | 1097.25 | 131.67 | 19.20 | 160.00 | 92.11 | 1500.23 | PAID | trc03 |
| 118242 | 04/06/2026 08:49 | 03 | R040929 | 10412 | River Islands Landscape | Y | 1530.00 | 183.60 | 26.78 | 160.00 | 128.43 | 2028.81 | PAID | lod02 |
| 118243 | 04/06/2026 09:58 | 02 | R040844 | 10395 | Mountain House Homes LP | Y | 2275.00 | 273.00 | 35.00 | 160.00 | 190.58 | 2933.58 | PAID | mtc01 |
| 118244 | 04/06/2026 10:34 | 02 | R040951 | 10532 | Hammer Lane Mechanical | N | 850.00 | 0.00 | 14.88 | 125.00 | 71.35 | 1061.23 | PAID | mtc01 |
| 118245 | 04/06/2026 11:14 | 01 | R040867 | 10992 | Turner Road Tree Service | Y | 1585.00 | 190.20 | 27.74 | 125.00 | 145.15 | 2073.09 | PAID | stk02 |
| 118246 | 04/06/2026 11:25 | 02 | R040897 | 10120 | Brannan Slough Constructors | N | 1079.50 | 0.00 | 18.89 | 0.00 | 90.62 | 1189.01 | PAID | mtc02 |
| 118247 | 04/06/2026 11:45 | 01 | R040950 | 10928 | Stockton Event Staging | Y | 255.00 | 30.60 | 4.46 | 0.00 | 23.35 | 313.41 | PAID | stk01 |
| 118248 | 04/06/2026 12:32 | 03 | R040798 | 10478 | Thornton Farm Services | N | 665.00 | 0.00 | 11.64 | 0.00 | 55.82 | 732.46 | PAID | lod01 |
| 118249 | 04/06/2026 12:56 | 04 | R040902 | 10158 | San Joaquin Underground Inc | Y | 2740.50 | 328.86 | 35.00 | 0.00 | 228.98 | 3333.34 | PAID | trc01 |
| 118250 | 04/06/2026 12:58 | 02 | R040941 | 10992 | Turner Road Tree Service | Y | 245.00 | 29.40 | 4.29 | 0.00 | 20.57 | 299.26 | PAID | mtc01 |
| 118251 | 04/06/2026 14:17 | 01 | R040940 | 10906 | City of Lodi Public Works | Y | 979.80 | 117.58 | 17.15 | 0.00 | 89.73 | 1204.26 | PAID | stk02 |
| 118252 | 04/06/2026 14:18 | 04 | R040948 | 10478 | Thornton Farm Services | N | 1065.00 | 0.00 | 18.64 | 0.00 | 89.40 | 1173.04 | PAID | trc03 |
| 118253 | 04/06/2026 15:22 | 03 | R040858 | 10928 | Stockton Event Staging | Y | 1080.00 | 129.60 | 18.90 | 0.00 | 90.66 | 1319.16 | OPEN | lod01 |
| 118254 | 04/06/2026 16:29 | 03 | R040944 | 11115 | Paradise Cut Levee Co | N | 495.00 | 0.00 | 8.66 | 0.00 | 41.55 | 545.21 | PAID | lod01 |
| 118255 | 04/06/2026 16:49 | 04 | R040930 | 10412 | River Islands Landscape | Y | 495.00 | 59.40 | 8.66 | 0.00 | 41.55 | 604.61 | PAID | trc01 |
| 118256 | 04/06/2026 17:04 | 01 | R040939 | 10431 | Linden Orchard Supply | N | 245.00 | 0.00 | 4.29 | 125.00 | 22.44 | 396.73 | PAID | stk01 |
| 118257 | 04/06/2026 17:23 | 03 | R040882 | 10277 | Pacheco Pass Drilling | Y | 1060.00 | 127.20 | 18.55 | 210.00 | 88.98 | 1504.73 | PAID | lod01 |
| 118258 | 04/06/2026 17:23 | 01 | R040956 | 10805 | Airport Way Auto Auction | Y | 510.00 | 61.20 | 8.93 | 0.00 | 46.70 | 626.83 | PAID | stk01 |
| 118259 | 04/07/2026 07:53 | 02 | R040630 | 10618 | Mormon Slough Pipeline | Y | 4995.00 | 599.40 | 35.00 | 210.00 | 414.98 | 6254.38 | PAID | mtc02 |
| 118260 | 04/07/2026 08:00 | 04 | R040918 | 10158 | San Joaquin Underground Inc | Y | 310.50 | 37.26 | 5.43 | 95.00 | 26.06 | 474.25 | OPEN | trc03 |
| 118261 | 04/07/2026 11:12 | 01 | R040961 | 10193 | Port Stockton Marine Repair | N | 310.00 | 0.00 | 5.43 | 160.00 | 28.39 | 503.82 | PAID | stk02 |
| 118262 | 04/07/2026 11:17 | 02 | R040925 | 11039 | Harney Lane Custom Homes | Y | 290.00 | 34.80 | 5.08 | 0.00 | 24.34 | 354.22 | PAID | mtc01 |
| 118263 | 04/08/2026 07:17 | 01 | R040958 | 10291 | Central Valley Tilt-Up | N | 237.60 | 0.00 | 4.16 | 0.00 | 21.76 | 263.52 | PAID | stk02 |

… (681 more rows in the original file)

## rate\_trace\_20260610.log

[Open the file](inputs/rate_trace_20260610.log) · log, 9 KB

```
2026-06-10 10:21:03.121 INFO  rate engine 8.4.0 build 2217 started db=MOKE_COPY trace=ON user=natoma-support
2026-06-10 10:21:03.133 INFO  loaded branches=4 classes=29 agreements=8 charges=6
2026-06-10 10:22:47.592 INFO  re-rate invoice=118668 contract=R041463 branch=03 acct=10244
2026-06-10 10:22:47.604 TRACE   setup  branch=03 grace_min=0 tax_rate=0.0825
2026-06-10 10:22:47.605 TRACE   price  contract_date=05/15/2026 agreement=none in force
2026-06-10 10:22:47.615 TRACE   line   1 type=RENT src=CTR class=PC200 asset=PC20-303 out=05/15/2026 10:56 in=05/16/2026 11:10 orig_line=null
2026-06-10 10:22:47.620 TRACE   period 1 opened by line 1
2026-06-10 10:22:47.631 TRACE   line   2 type=RENT src=CTR class=EX035 asset=EX35-301 out=05/15/2026 10:56 in=05/16/2026 11:10 orig_line=null
2026-06-10 10:22:47.639 TRACE   period 2 opened by line 2
2026-06-10 10:22:47.651 TRACE   charge period=1 elapsed=1d00h14m days=2 rates=85.00/290.00/710.00 rental=170.00
2026-06-10 10:22:47.657 TRACE   charge period=2 elapsed=1d00h14m days=2 rates=295.00/1065.00/2590.00 rental=590.00
2026-06-10 10:22:47.660 TRACE   fees   dw=91.20 env=13.30 delivery=210.00 tax=63.80
2026-06-10 10:22:47.689 INFO  re-rate done invoice=118668 total=1138.30 posted=1138.30 diff=0.00
2026-06-10 10:24:27.708 INFO  re-rate invoice=118675 contract=R041422 branch=02 acct=10886
2026-06-10 10:24:27.717 TRACE   setup  branch=02 grace_min=60 tax_rate=0.0825
2026-06-10 10:24:27.723 TRACE   price  contract_date=05/13/2026 agreement=none in force
2026-06-10 10:24:27.728 TRACE   line   1 type=RENT src=CTR class=BH414 asset=BH14-202 out=05/13/2026 07:34 in=05/14/2026 13:42 orig_line=null
2026-06-10 10:24:27.737 TRACE   period 1 opened by line 1
2026-06-10 10:24:27.738 TRACE   line   2 type=EXCH src=DRV class=BH414 asset=BH14-201 out=05/14/2026 13:42 in=05/18/2026 08:17 orig_line=null
2026-06-10 10:24:27.739 TRACE   period 2 opened by line 2
2026-06-10 10:24:27.741 TRACE   line   3 type=RENT src=CTR class=EX035 asset=EX35-201 out=05/13/2026 07:34 in=05/18/2026 08:17 orig_line=null
2026-06-10 10:24:27.753 TRACE   period 3 opened by line 3
2026-06-10 10:24:27.756 TRACE   charge period=1 elapsed=1d06h08m days=2 rates=325.00/1180.00/2890.00 rental=650.00
2026-06-10 10:24:27.759 TRACE   charge period=2 elapsed=3d18h35m days=4 rates=325.00/1180.00/2890.00 rental=1180.00
2026-06-10 10:24:27.761 TRACE   charge period=3 elapsed=5d00h43m days=5 rates=295.00/1065.00/2590.00 rental=1065.00
2026-06-10 10:24:27.765 TRACE   fees   dw=347.40 env=35.00 delivery=0.00 tax=241.73
2026-06-10 10:24:27.781 INFO  re-rate done invoice=118675 total=3519.13 posted=3519.13 diff=0.00
2026-06-10 10:25:37.690 INFO  re-rate invoice=118698 contract=R041461 branch=03 acct=10193
2026-06-10 10:25:37.699 TRACE   setup  branch=03 grace_min=0 tax_rate=0.0825
2026-06-10 10:25:37.709 TRACE   price  contract_date=05/15/2026 agreement=none in force
2026-06-10 10:25:37.718 TRACE   line   1 type=RENT src=CTR class=LT004 asset=LT04-301 out=05/15/2026 10:14 in=05/20/2026 08:58 orig_line=null
2026-06-10 10:25:37.729 TRACE   period 1 opened by line 1
2026-06-10 10:25:37.737 TRACE   line   2 type=RENT src=CTR class=BL034 asset=BL34-301 out=05/15/2026 10:14 in=05/18/2026 07:48 orig_line=null
2026-06-10 10:25:37.740 TRACE   period 2 opened by line 2
2026-06-10 10:25:37.746 TRACE   line   3 type=EXCH src=DRV class=BL034 asset=BL34-302 out=05/18/2026 07:48 in=05/20/2026 08:58 orig_line=null
2026-06-10 10:25:37.751 TRACE   period 3 opened by line 3
2026-06-10 10:25:37.762 TRACE   charge period=1 elapsed=4d22h44m days=5 rates=110.00/315.00/725.00 rental=315.00
2026-06-10 10:25:37.769 TRACE   charge period=2 elapsed=2d21h34m days=3 rates=265.00/795.00/1890.00 rental=795.00
2026-06-10 10:25:37.775 TRACE   charge period=3 elapsed=2d01h10m days=3 rates=265.00/795.00/1890.00 rental=795.00
2026-06-10 10:25:37.784 TRACE   fees   dw=0.00 env=33.34 delivery=0.00 tax=159.91
2026-06-10 10:25:37.814 INFO  re-rate done invoice=118698 total=2098.25 posted=2098.25 diff=0.00
2026-06-10 10:27:13.779 INFO  re-rate invoice=118729 contract=R041526 branch=01 acct=10120
2026-06-10 10:27:13.782 TRACE   setup  branch=01 grace_min=60 tax_rate=0.0900
2026-06-10 10:27:13.784 TRACE   price  contract_date=05/21/2026 agreement=none in force
2026-06-10 10:27:13.788 TRACE   line   1 type=RENT src=CTR class=EX035 asset=EX35-103 out=05/21/2026 08:23 in=05/23/2026 11:47 orig_line=null
2026-06-10 10:27:13.789 TRACE   period 1 opened by line 1
2026-06-10 10:27:13.799 TRACE   charge period=1 elapsed=2d03h24m days=3 rates=295.00/1065.00/2590.00 rental=885.00
2026-06-10 10:27:13.806 TRACE   fees   dw=0.00 env=15.49 delivery=0.00 tax=81.04
2026-06-10 10:27:13.833 INFO  re-rate done invoice=118729 total=981.53 posted=981.53 diff=0.00
2026-06-10 10:29:01.549 INFO  re-rate invoice=118741 contract=R041537 branch=04 acct=10754
2026-06-10 10:29:01.557 TRACE   setup  branch=04 grace_min=60 tax_rate=0.0825
2026-06-10 10:29:01.562 TRACE   price  contract_date=05/21/2026 agreement=none in force
2026-06-10 10:29:01.569 TRACE   line   1 type=RENT src=CTR class=SS175 asset=SS17-402 out=05/21/2026 11:04 in=05/26/2026 07:46 orig_line=null
2026-06-10 10:29:01.575 TRACE   period 1 opened by line 1
2026-06-10 10:29:01.584 TRACE   charge period=1 elapsed=4d20h42m days=5 rates=265.00/940.00/2290.00 rental=940.00
2026-06-10 10:29:01.593 TRACE   fees   dw=112.80 env=16.45 delivery=125.00 tax=78.91
2026-06-10 10:29:01.623 INFO  re-rate done invoice=118741 total=1273.16 posted=1273.16 diff=0.00
2026-06-10 10:30:06.307 INFO  re-rate invoice=118750 contract=R041551 branch=04 acct=10325
2026-06-10 10:30:06.315 TRACE   setup  branch=04 grace_min=60 tax_rate=0.0825
2026-06-10 10:30:06.322 TRACE   price  contract_date=05/22/2026 agreement=PA-0133 pct=5
2026-06-10 10:30:06.332 TRACE   line   1 type=RENT src=CTR class=TH055 asset=TH55-403 out=05/22/2026 11:26 in=05/23/2026 11:01 orig_line=null
2026-06-10 10:30:06.340 TRACE   period 1 opened by line 1
2026-06-10 10:30:06.348 TRACE   line   2 type=EXCH src=DRV class=TH055 asset=TH55-401 out=05/23/2026 11:01 in=05/26/2026 10:53 orig_line=null
2026-06-10 10:30:06.351 TRACE   period 2 opened by line 2
2026-06-10 10:30:06.359 TRACE   charge period=1 elapsed=0d23h35m days=1 rates=294.50/945.25/2270.50 rental=294.50
2026-06-10 10:30:06.366 TRACE   charge period=2 elapsed=2d23h52m days=3 rates=294.50/945.25/2270.50 rental=883.50
2026-06-10 10:30:06.369 TRACE   fees   dw=141.36 env=20.62 delivery=95.00 tax=98.89
2026-06-10 10:30:06.383 INFO  re-rate done invoice=118750 total=1533.87 posted=1533.87 diff=0.00
2026-06-10 10:31:28.550 INFO  re-rate invoice=118859 contract=R041678 branch=03 acct=10906
2026-06-10 10:31:28.556 TRACE   setup  branch=03 grace_min=0 tax_rate=0.0825
2026-06-10 10:31:28.560 TRACE   price  contract_date=06/03/2026 agreement=PA-0129 pct=8
2026-06-10 10:31:28.563 TRACE   line   1 type=RENT src=CTR class=TH055 asset=TH55-302 out=06/03/2026 12:53 in=06/04/2026 13:51 orig_line=null
2026-06-10 10:31:28.564 TRACE   period 1 opened by line 1
2026-06-10 10:31:28.570 TRACE   charge period=1 elapsed=1d00h58m days=2 rates=285.20/915.40/2198.80 rental=570.40
2026-06-10 10:31:28.581 TRACE   fees   dw=68.45 env=9.98 delivery=95.00 tax=47.88
2026-06-10 10:31:28.596 INFO  re-rate done invoice=118859 total=791.71 posted=791.71 diff=0.00
2026-06-10 10:32:43.546 INFO  re-rate invoice=118715 contract=R041456 branch=04 acct=10554
2026-06-10 10:32:43.547 TRACE   setup  branch=04 grace_min=60 tax_rate=0.0825
2026-06-10 10:32:43.551 TRACE   price  contract_date=05/15/2026 agreement=none in force
2026-06-10 10:32:43.556 TRACE   line   1 type=RENT src=CTR class=EX080 asset=EX80-401 out=05/15/2026 08:18 in=05/18/2026 13:16 orig_line=null
2026-06-10 10:32:43.568 TRACE   period 1 opened by line 1
2026-06-10 10:32:43.574 TRACE   line   2 type=EXCH src=CTR class=EX080 asset=EX80-402 out=05/18/2026 13:16 in=05/22/2026 08:43 orig_line=1
2026-06-10 10:32:43.584 TRACE   period 1 extended by line 2
2026-06-10 10:32:43.594 TRACE   charge period=1 elapsed=7d00h25m days=7 rates=485.00/1795.00/4480.00 rental=1795.00
2026-06-10 10:32:43.601 TRACE   fees   dw=215.40 env=31.41 delivery=125.00 tax=150.68
2026-06-10 10:32:43.604 INFO  re-rate done invoice=118715 total=2317.49 posted=2317.49 diff=0.00
2026-06-10 10:33:45.103 INFO  re-rate invoice=118812 contract=R041474 branch=04 acct=10651
2026-06-10 10:33:45.106 TRACE   setup  branch=04 grace_min=60 tax_rate=0.0825
2026-06-10 10:33:45.111 TRACE   price  contract_date=05/18/2026 agreement=none in force
2026-06-10 10:33:45.123 TRACE   line   1 type=RENT src=CTR class=EX035 asset=EX35-401 out=05/18/2026 07:15 in=05/19/2026 15:15 orig_line=null
2026-06-10 10:33:45.125 TRACE   period 1 opened by line 1
2026-06-10 10:33:45.133 TRACE   line   2 type=EXCH src=CTR class=EX035 asset=EX35-403 out=05/19/2026 15:15 in=06/01/2026 07:01 orig_line=1
2026-06-10 10:33:45.139 TRACE   period 1 extended by line 2
2026-06-10 10:33:45.140 TRACE   charge period=1 elapsed=13d23h46m days=14 rates=295.00/1065.00/2590.00 rental=2130.00
2026-06-10 10:33:45.141 TRACE   fees   dw=0.00 env=35.00 delivery=160.00 tax=178.61
2026-06-10 10:33:45.166 INFO  re-rate done invoice=118812 total=2503.61 posted=2503.61 diff=0.00
2026-06-10 10:34:26.176 INFO  trace=OFF user=natoma-support
```

## setup\_audit.csv

[Open the file](inputs/setup_audit.csv) · CSV table, 3 KB

| CHANGE\_DT | USER\_ID | TABLE | RECORD\_KEY | FIELD | OLD\_VALUE | NEW\_VALUE |
|---|---|---|---|---|---|---|
| 04/02/2026 09:14:08 | mbrown | USER | lod02 | STATUS | INACTIVE | ACTIVE |
| 04/06/2026 08:02:51 | bjames | ACCOUNT | 10367 | CREDIT\_LIMIT | 10000 | 15000 |
| 04/09/2026 16:40:12 | dkowalski | ASSET | SS17-101 | SHOP\_HOLD | N | Y |
| 04/13/2026 07:31:40 | dkowalski | ASSET | SS17-101 | SHOP\_HOLD | Y | N |
| 04/20/2026 10:22:05 | mbrown | USER | mtc02 | PASSWORD | (reset) | (reset) |
| 05/01/2026 00:05:00 | SYSTEM | AGREEMENT | PA-0118 | STATUS | ACTIVE | EXPIRED |
| 05/03/2026 10:18:20 | SYSTEM | COMPANY | MOKE | VERSION | 8.3.6 | 8.4.0 |
| 05/03/2026 10:19:01 | SYSTEM | BRANCH | 01 | GRACE\_MIN | (company 60) | 60 |
| 05/03/2026 10:19:02 | SYSTEM | BRANCH | 02 | GRACE\_MIN | (company 60) | 60 |
| 05/03/2026 10:19:03 | SYSTEM | BRANCH | 03 | GRACE\_MIN | (company 60) | 60 |
| 05/03/2026 10:19:04 | SYSTEM | BRANCH | 04 | GRACE\_MIN | (company 60) | 60 |
| 05/03/2026 10:19:12 | SYSTEM | BRANCH | 01 | HOURS\_SAT | (blank) | 07:00-12:00 |
| 05/03/2026 10:19:13 | SYSTEM | BRANCH | 02 | HOURS\_SAT | (blank) | 07:00-12:00 |
| 05/03/2026 10:19:14 | SYSTEM | BRANCH | 03 | HOURS\_SAT | (blank) | 07:00-12:00 |
| 05/03/2026 10:19:15 | SYSTEM | BRANCH | 04 | HOURS\_SAT | (blank) | 07:00-12:00 |
| 05/03/2026 10:19:20 | SYSTEM | BRANCH | 01 | DRIVER\_APP | (new field) | N |
| 05/03/2026 10:19:21 | SYSTEM | BRANCH | 02 | DRIVER\_APP | (new field) | N |
| 05/03/2026 10:19:22 | SYSTEM | BRANCH | 03 | DRIVER\_APP | (new field) | N |
| 05/03/2026 10:19:23 | SYSTEM | BRANCH | 04 | DRIVER\_APP | (new field) | N |
| 05/04/2026 06:32:10 | mbrown | BRANCH | 01 | DRIVER\_APP | N | Y |
| 05/04/2026 06:33:02 | mbrown | BRANCH | 04 | DRIVER\_APP | N | Y |
| 05/04/2026 06:35:17 | mbrown | USER | drv-stk1 | ROLE | (new) | DRIVER |
| 05/04/2026 06:36:22 | mbrown | USER | drv-stk2 | ROLE | (new) | DRIVER |
| 05/04/2026 06:37:27 | mbrown | USER | drv-stk3 | ROLE | (new) | DRIVER |
| 05/04/2026 06:38:32 | mbrown | USER | drv-trc1 | ROLE | (new) | DRIVER |
| 05/04/2026 06:39:37 | mbrown | USER | drv-trc2 | ROLE | (new) | DRIVER |
| 05/04/2026 08:47:30 | dkowalski | BRANCH | 01 | HOURS\_SAT | 07:00-12:00 | 08:00-12:00 |
| 05/05/2026 09:03:11 | hfontenot | BRANCH | 04 | HOURS\_SAT | 07:00-12:00 | 08:00-12:00 |
| 05/06/2026 11:20:44 | mbrown | BRANCH | 02 | HOURS\_SAT | 07:00-12:00 | 08:00-12:00 |
| 05/08/2026 15:02:09 | bjames | ACCOUNT | 11093 | CREDIT\_LIMIT | 5000 | 20000 |
| 05/11/2026 06:40:12 | mbrown | BRANCH | 02 | DRIVER\_APP | N | Y |
| 05/11/2026 06:42:08 | mbrown | USER | drv-mtc1 | ROLE | (new) | DRIVER |
| 05/11/2026 06:43:08 | mbrown | USER | drv-mtc2 | ROLE | (new) | DRIVER |
| 05/11/2026 14:22:00 | pmitchell | BRANCH | 03 | HOURS\_SAT | 07:00-12:00 | 08:00-12:00 |
| 05/11/2026 14:22:00 | pmitchell | BRANCH | 03 | GRACE\_MIN | 60 | 0 |
| 05/11/2026 14:22:00 | pmitchell | BRANCH | 03 | PHONE\_EXT | (blank) | 310 |
| 05/14/2026 09:12:50 | dkowalski | ASSET | EX50-103 | SHOP\_HOLD | N | Y |
| 05/18/2026 06:38:27 | mbrown | BRANCH | 03 | DRIVER\_APP | N | Y |
| 05/18/2026 06:40:33 | mbrown | USER | drv-lod1 | ROLE | (new) | DRIVER |
| 05/18/2026 06:41:33 | mbrown | USER | drv-lod2 | ROLE | (new) | DRIVER |
| 05/19/2026 10:01:19 | dkowalski | ASSET | EX50-103 | SHOP\_HOLD | Y | N |
| 05/27/2026 13:44:02 | bjames | ACCOUNT | 11039 | CREDIT\_HOLD | N | Y |
| 06/01/2026 08:15:36 | bjames | ACCOUNT | 11039 | CREDIT\_HOLD | Y | N |
| 06/03/2026 16:08:21 | mbrown | USER | trc03 | PASSWORD | (reset) | (reset) |
| 06/09/2026 11:30:05 | mbrown | USER | natoma-support | STATUS | INACTIVE | ACTIVE |

## setup\_tables.xlsx

[Open the file](inputs/setup_tables.xlsx) · Excel workbook, 12 KB

**Sheet: Branch**

| BRANCH | NAME | TAX\_RATE | GRACE\_MIN | HOURS\_WEEKDAY | HOURS\_SAT | DRIVER\_APP | DRIVER\_APP\_DATE |
|---|---|---|---|---|---|---|---|
| 01 | Stockton | 0.09 | 60 | 07:00-17:00 | 08:00-12:00 | Y | 2026-05-04 |
| 02 | Manteca | 0.0825 | 60 | 07:00-17:00 | 08:00-12:00 | Y | 2026-05-11 |
| 03 | Lodi | 0.0825 | 0 | 07:00-17:00 | 08:00-12:00 | Y | 2026-05-18 |
| 04 | Tracy | 0.0825 | 60 | 07:00-17:00 | 08:00-12:00 | Y | 2026-05-04 |

**Sheet: Charges**

| CODE | DESCRIPTION | VALUE | BASIS |
|---|---|---|---|
| DW | Damage waiver | 0.12 | x rental, contracts with DW\_FLAG = Y; not taxed |
| ENV | Environmental fee | 0.0175 | x rental, all contracts; taxed |
| ENVMAX | Environmental fee maximum | 35 | dollars per invoice |
| DEL | Delivery and pickup | as entered | dollars per contract; not taxed |
| CYCLE | Cycle billing | Off | contracts invoice once, on close |
| ROUND | Rounding | 0.01 | each charge, half up |

**Sheet: Rate\_Book**

| CLASS | DESCRIPTION | DAY | WEEK | 4\_WEEK | EFFECTIVE |
|---|---|---|---|---|---|
| EX035 | Mini excavator 3.5T | 295 | 1065 | 2590 | 2026-01-01 |
| EX050 | Mini excavator 5T | 355 | 1290 | 3150 | 2026-01-01 |
| EX080 | Excavator 8T | 485 | 1795 | 4480 | 2026-01-01 |
| SS175 | Skid steer wheeled 1750 lb | 265 | 940 | 2290 | 2026-01-01 |
| CT210 | Compact track loader 2100 lb | 345 | 1240 | 3060 | 2026-01-01 |
| BH414 | Backhoe loader 14 ft | 325 | 1180 | 2890 | 2026-01-01 |
| TR012 | Trencher walk-behind 12 in | 145 | 495 | 1240 | 2026-01-01 |
| TR048 | Trencher ride-on 48 in | 310 | 1120 | 2740 | 2026-01-01 |
| SC019 | Scissor lift 19 ft electric | 95 | 245 | 525 | 2026-01-01 |
| SC026 | Scissor lift 26 ft electric | 135 | 345 | 745 | 2026-01-01 |
| SC032 | Scissor lift 32 ft RT | 215 | 620 | 1480 | 2026-01-01 |
| BL034 | Articulating boom 34 ft | 265 | 795 | 1890 | 2026-01-01 |
| BL045 | Articulating boom 45 ft | 310 | 935 | 2240 | 2026-01-01 |
| BL060 | Telescopic boom 60 ft | 425 | 1290 | 3080 | 2026-01-01 |
| TH055 | Telehandler 5500 lb | 310 | 995 | 2390 | 2026-01-01 |
| TH080 | Telehandler 8000 lb | 385 | 1235 | 2960 | 2026-01-01 |
| FL050 | Forklift warehouse 5000 lb | 165 | 495 | 1180 | 2026-01-01 |
| RO033 | Roller double drum 33 in | 235 | 815 | 1980 | 2026-01-01 |
| RO047 | Roller double drum 47 in | 295 | 1040 | 2540 | 2026-01-01 |
| PC200 | Plate compactor 200 lb | 85 | 290 | 710 | 2026-01-01 |
| RM150 | Rammer 150 lb | 80 | 275 | 675 | 2026-01-01 |
| GN025 | Generator 25 kVA towable | 165 | 490 | 1190 | 2026-01-01 |
| GN070 | Generator 70 kVA towable | 275 | 825 | 1980 | 2026-01-01 |
| AC185 | Air compressor 185 cfm | 130 | 390 | 935 | 2026-01-01 |
| LT004 | Light tower 4-head | 110 | 315 | 725 | 2026-01-01 |
| WP003 | Trash pump 3 in | 75 | 255 | 620 | 2026-01-01 |
| WT500 | Water trailer 500 gal | 95 | 320 | 780 | 2026-01-01 |
| CS014 | Cut-off saw 14 in | 70 | 240 | 590 | 2026-01-01 |
| BR060 | Breaker 60 lb with hose | 60 | 205 | 495 | 2026-01-01 |

**Sheet: Accounts**

| ACCT\_NO | ACCT\_NAME | TERMS | TAXABLE |
|---|---|---|---|
| 10120 | Brannan Slough Constructors | Net 30 | Y |
| 10138 | Delta Crest Grading &amp; Paving | Net 30 | Y |
| 10158 | San Joaquin Underground Inc | Net 30 | Y |
| 10180 | Tri-Cities Framing Co | Net 30 | Y |
| 10193 | Port Stockton Marine Repair | Net 10 | Y |
| 10208 | Lodi Vineyard Services LLC | Net 30 | Y |
| 10225 | Clements Ridge Vineyards | Net 10 | Y |
| 10244 | Woodbridge Cellars Maintenance | Net 10 | Y |
| 10265 | Altamont Site Work Inc | Net 30 | Y |
| 10277 | Pacheco Pass Drilling | Net 10 | Y |
| 10291 | Central Valley Tilt-Up | Net 30 | Y |
| 10307 | French Camp Concrete | Net 30 | Y |
| 10325 | Lathrop Distribution Partners | Net 30 | Y |
| 10345 | Ripon Almond Hullers Co-op | Net 30 | Y |
| 10367 | Escalon Packing Co | Net 30 | Y |
| 10380 | Banta Road Excavation | Net 30 | Y |
| 10395 | Mountain House Homes LP | Net 30 | Y |
| 10412 | River Islands Landscape | Net 30 | Y |
| 10431 | Linden Orchard Supply | Net 30 | Y |
| 10452 | Lockeford Electric | Net 30 | Y |
| 10464 | Victor Cold Storage | Net 30 | Y |
| 10478 | Thornton Farm Services | Net 30 | Y |
| 10494 | Highway 12 Fence Co | Net 30 | Y |
| 10512 | Eight Mile Plumbing | Net 30 | Y |
| 10532 | Hammer Lane Mechanical | Net 10 | Y |
| 10554 | March Lane Property Mgmt | Net 30 | Y |
| 10567 | Weberstown Roofing | Net 10 | Y |
| 10582 | Calaveras Steel Erectors | Net 10 | Y |
| 10599 | Bear Creek Irrigation | Net 30 | Y |
| 10618 | Mormon Slough Pipeline | Net 30 | Y |
| 10639 | Farmington Dairy Builders | Net 30 | Y |
| 10651 | Collegeville Asphalt | Net 10 | Y |
| 10665 | Union Island Farms | Net 30 | Y |
| 10681 | Roberts Island Reclamation | Net 30 | Y |
| 10699 | Vernalis Aggregate | Net 10 | Y |
| 10719 | Tracy Triangle Solar | Net 10 | Y |
| 10741 | Corral Hollow Electric | Net 10 | Y |
| 10754 | Grant Line Masonry | Net 30 | Y |
| 10769 | Byron Highway Demolition | Net 10 | Y |
| 10786 | Schulte Road Storage | Net 10 | Y |
| 10805 | Airport Way Auto Auction | Net 10 | Y |
| 10826 | Yosemite Avenue Glass | Net 10 | Y |
| 10838 | Spreckels Park Logistics | Net 30 | Y |
| 10852 | Louise Avenue Painting | Net 30 | Y |
| 10868 | Airpark Hangar Services | Net 30 | Y |
| 10886 | Manteca Unified Facilities | Net 30 | Y |
| 10906 | City of Lodi Public Works | Net 30 | Y |
| 10928 | Stockton Event Staging | Net 30 | Y |
| 10941 | Delta Sign &amp; Awning | Net 30 | Y |
| 10956 | Acampo Nursery | Net 10 | Y |
| 10973 | Peltier Road Winery Svcs | Net 30 | Y |
| 10992 | Turner Road Tree Service | Net 30 | Y |
| 11013 | Kettleman Tenant Improvements | Net 30 | Y |
| 11025 | Cherokee Lane Body &amp; Frame | Net 10 | Y |
| 11039 | Harney Lane Custom Homes | Net 30 | Y |
| 11055 | U.S. Government - Sharpe Depot Contracts | Net 30 | N |
| 11073 | Interstate 5 Traffic Control | Net 30 | Y |
| 11093 | Old River Dredging | Net 30 | Y |
| 11115 | Paradise Cut Levee Co | Net 30 | Y |

… (1 more rows in the original file)

**Sheet: Agreements**

| AGREEMENT | ACCT\_NO | ACCT\_NAME | PCT\_OFF\_BOOK | START | END | STATUS |
|---|---|---|---|---|---|---|
| PA-0109 | 10138 | Delta Crest Grading &amp; Paving | 10 | 2024-10-01 | 2025-09-30 | EXPIRED |
| PA-0118 | 10120 | Brannan Slough Constructors | 15 | 2025-05-01 | 2026-04-30 | EXPIRED |
| PA-0121 | 10158 | San Joaquin Underground Inc | 10 | 2025-07-01 | 2026-06-30 | ACTIVE |
| PA-0126 | 10291 | Central Valley Tilt-Up | 12 | 2026-01-01 | 2026-12-31 | ACTIVE |
| PA-0127 | 10618 | Mormon Slough Pipeline | 10 | 2026-01-01 | 2026-12-31 | ACTIVE |
| PA-0129 | 10906 | City of Lodi Public Works | 8 | 2025-07-01 | 2027-06-30 | ACTIVE |
| PA-0131 | 10265 | Altamont Site Work Inc | 12 | 2026-02-01 | 2027-01-31 | ACTIVE |
| PA-0133 | 10325 | Lathrop Distribution Partners | 5 | 2026-03-01 | 2027-02-28 | ACTIVE |
