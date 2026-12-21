# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## bank\_origination\_agreement\_schedules.pdf

[Open the file](inputs/bank_origination_agreement_schedules.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Agreement TM-20417, Schedules A to F, March 2, 2026
Page 1
Parleys Bank & Trust
ACH Origination Agreement: Schedules
Originator: Ninth South Payroll LLC (Third-Party Sender)
Agreement no. TM-20417, dated March 14, 2019
Schedules A to F as amended March 2, 2026
These schedules are part of the Agreement. If a schedule and the body of the Agreement differ, the schedule
applies. All times are Mountain Time.
Schedule A. Terms used
A.1 Banking Day. A day on which the Federal Reserve Banks are open for business. Saturdays and Sundays are
not Banking Days.
A.2 Settlement Date. The Banking Day on which an entry settles. For payroll credits this is the pay date.
A.3 Settlement Account. Originator's account ending 7719. Credits are charged to it and client debits are paid
into it.
A.4 Own Funds. Money in the Settlement Account that is the property of Originator and is not collected for a
client payroll. Originator keeps at least $75,000 of Own Funds in the Settlement Account at the opening of each
Banking Day.
Schedule B. Cutoffs and limits
Type of file
Received by
Limit on credits
Conditions
Standard File
4:00 pm, two Banking Days
before the Settlement Date
$4,000,000 for each
Settlement Date
Client debits in the same file
settle one Banking Day before
the credits
Late File
4:00 pm, one Banking Day
before the Settlement Date
$1,400,000 for each
Settlement Date, all Late Files
added together
Client debits settle the same day
as the credits. See B.2 and B.3
Same Day File
12:00 noon on the Settlement
Date
$150,000 for each Settlement
Date
Counts toward the Late File limit
B.1 A file received after its cutoff is treated as the next type down. The Bank does not extend cutoffs for one
Originator.
B.2 A file that would take the total over its limit is held whole. Originator may withdraw it and send smaller files.
B.3 Late File credits over the limit are released only against collected balances that Originator places on hold with
the Bank for that purpose before the cutoff.
B.4 Limits are set by the Bank's credit department. A request to change one takes about 45 days.
B.5 Limits apply to ACH credits. Checks drawn on Originator's payroll account ending 7727 are not counted.
Schedule C. Sending files
C.1 The Bank accepts files by SFTP only, signed with the key registered for Originator. Files cannot be uploaded
on the online banking page. That page is for approval, reports and returns.
C.2 The Bank accepts SFTP connections only from registered network addresses. Registered for Originator:
203.0.113.18. Up to three addresses may be registered. A change takes two Banking Days after the Bank receives
a request signed by an Approver.

--- page 2 of 2 ---
Agreement TM-20417, Schedules A to F, March 2, 2026
Page 2
C.3 Every file needs two people. The Initiator releases the batch totals and an Approver approves them with a
security token. One person cannot do both for the same file.
C.4 Users on file:
Name
Role
Token
Status on March 2, 2026
Winona Nelson
Initiator
PB-60418
Active
Ann Salazar
Approver
PB-60419
Active
Noah Black
Approver
PB-61977
Issued February 24, 2026. Not activated
C.5 A token is activated in person at a branch by the named user with photo identification. A new user takes up to
five Banking Days after the Bank receives the request.
Schedule D. Returned entries
D.1 A returned client debit is charged to the Settlement Account on the day the Bank receives it, whether or not
the credits it paid for have settled.
D.2 Returns are posted to online banking by 7:30 am each Banking Day.
D.3 If the Settlement Account is overdrawn because of returns and is still overdrawn at 10:00 am on the next
Banking Day, the Bank will suspend origination until the account is made good. Files received while suspended
are not processed and do not keep their place.
Schedule E. Checks
E.1 Originator uses Positive Pay on the account ending 7727. The issue file is due by 5:00 pm on the day the
checks are issued.
E.2 A check that is not on an issue file is returned unpaid unless an Approver tells the Bank to pay it by 11:00 am
on the Banking Day after it is presented.
Schedule F. Responsibility
F.1 The Bank sends a receipt by email for each file, showing the file number, entry count and total amount, to the
address Originator has registered (winona@ninthsouthpayroll.example).
F.2 Originator is responsible for every file the Bank receives from it with a valid signature and approval.
F.3 Originator will carry out an annual rules audit, keep a current risk assessment and business impact analysis,
and give copies to the Bank on request.
For Parleys Bank & Trust
For Ninth South Payroll LLC
Jessica Harrison, Treasury Management
March 2, 2026
Ann Salazar, Owner
March 2, 2026
```

## bank\_request\_2026-08-11.eml

[Open the file](inputs/bank_request_2026-08-11.eml) · email, 2 KB

```
From: Jessica Harrison <jharrison@parleysbank.example>
To: Ann Salazar <ann@ninthsouthpayroll.example>
Date: Tue, 11 Aug 2026 10:22:14 -0600
Subject: 2026 third-party sender review: business impact analysis

Ann,

Your annual review is due. The audit and the rules attestation came in last month, thank you. The open item is a business impact analysis. The one in your file is from 2021 and is a single page.

We need it by Tuesday, September 1. A spreadsheet is fine. For each function you perform, please give us:

- what happens to your clients, their employees and your company if it is down for 4 hours, 1 day, 2 days, 3 days, 1 week and 2 weeks
- maximum tolerable downtime: how long it can be stopped before the harm is more than the owner will accept. Count from the moment it stops.
- recovery time objective: when you need it working again. This has to be shorter than the maximum, and leave room for catching up.
- recovery point objective: how old the data can be when you get it back
- the time of the week, month or year you measured against
- the systems, people, equipment, records and outside parties it depends on

Please give the same three times for the systems, and tell us what you can actually do today.

The limits and cutoffs in Schedule B of the origination agreement stay as they are through the review. If you want to ask for a change, send it with the analysis and credit will look at it in the fourth quarter.

Jessica Harrison
Treasury Management
Parleys Bank & Trust
801-555-0142
```

## client\_list.xlsx

[Open the file](inputs/client_list.xlsx) · Excel workbook, 15 KB

**Sheet: Clients**

| Client list as of August 14, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Client ID | Client | Industry | Status | First payroll on or after | Pay frequency | Employees | How hours arrive | Paper checks | Federal deposit schedule | Annual fees (\$) |
| NS-1006 | Oquirrh View Brewing Co. | Restaurant | Active | 2021-07-01 | Biweekly A | 26 | Email | Yes | Semiweekly | 5950 |
| NS-1009 | Hatch &amp; Dunn Excavating Inc. | Construction | Active | 2015-06-01 | Weekly | 18 | Web portal | Yes | Semiweekly | 7660 |
| NS-1012 | Big Hollow Concrete Inc. | Construction | Active | 2015-03-01 | Weekly | 22 | Web portal | No | Semiweekly | 8630 |
| NS-1013 | Pioneer Fork Physical Therapy | Health | Active | 2017-11-01 | Biweekly B | 13 | Email | No | Semiweekly | 4090 |
| NS-1016 | Eastgate Machine Inc. | Manufacturing | Active | 2018-10-01 | Biweekly A | 7 | Email | No | Semiweekly | 3230 |
| NS-1019 | Emigration CPAs PC | Professional | Active | 2019-11-01 | Semi-monthly | 30 | Email | No | Semiweekly | 6070 |
| NS-1023 | Blue Heron Landscaping LLC | Services | Active | 2016-05-01 | Biweekly A | 35 | Time clock import | No | Semiweekly | 7230 |
| NS-1025 | East Bench Physical Therapy | Health | Active | 2016-11-01 | Biweekly B | 12 | Phone | No | Semiweekly | 3940 |
| NS-1030 | Bridger Family Practice | Health | Active | 2015-01-01 | Biweekly B | 20 | Web portal | No | Semiweekly | 5090 |
| NS-1031 | Marmalade Community Center | Nonprofit | Active | 2021-07-01 | Monthly | 9 | Time clock import | No | Semiweekly | 2010 |
| NS-1035 | Lambs Canyon Taqueria | Restaurant | Active | 2018-04-01 | Weekly | 18 | Email | Yes | Semiweekly | 7660 |
| NS-1037 | Barlow Bakery | Restaurant | Active | 2013-03-01 | Biweekly A | 22 | Web portal | No | Semiweekly | 5370 |
| NS-1042 | Ensign Veterinary Clinic | Health | Active | 2013-04-01 | Biweekly A | 21 | Time clock import | No | Semiweekly | 5230 |
| NS-1045 | Murray Station Electric LLC | Construction | Active | 2018-10-01 | Biweekly A | 28 | Time clock import | Yes | Semiweekly | 6230 |
| NS-1048 | Saltair Electric LLC | Construction | Active | 2022-01-01 | Biweekly A | 44 | Time clock import | Yes | Semiweekly | 8520 |
| NS-1050 | Kessler Kitchen LLC | Restaurant | Active | 2017-05-01 | Biweekly B | 35 | Email | Yes | Semiweekly | 7230 |
| NS-1053 | Petrakis Engineering PC | Professional | Active | 2020-05-01 | Semi-monthly | 9 | Email | No | Semiweekly | 3300 |
| NS-1055 | Copperfield Electric LLC | Construction | Active | 2014-04-01 | Weekly | 21 | Time clock import | No | Semiweekly | 8390 |
| NS-1060 | Kearns Yard Auto Repair | Services | Active | 2017-04-01 | Biweekly A | 16 | Web portal | No | Semiweekly | 4520 |
| NS-1062 | Ridgeline Anesthesia Associates PC | Health | Active | 2013-12-01 | Semi-monthly | 44 | Email | No | Semiweekly | 7920 |
| NS-1064 | Gilmer Bakery | Restaurant | Active | 2024-10-01 | Biweekly A | 16 | Email | Yes | Semiweekly | 4520 |
| NS-1069 | Porter Rock Tile &amp; Stone | Retail | Active | 2012-07-01 | Biweekly B | 33 | Time clock import | No | Semiweekly | 6950 |
| NS-1070 | Foothill Concrete Inc. | Construction | Active | 2014-06-01 | Weekly | 14 | Web portal | No | Semiweekly | 6690 |
| NS-1073 | East Bench Electric LLC | Construction | Active | 2024-09-01 | Weekly | 19 | Web portal | No | Semiweekly | 7900 |
| NS-1077 | Summit Yard Excavating Inc. | Construction | Active | 2020-05-01 | Weekly | 16 | Web portal | Yes | Semiweekly | 7170 |
| NS-1080 | Larkspur Family Practice | Health | Active | 2022-10-01 | Biweekly A | 24 | Time clock import | No | Semiweekly | 5660 |
| NS-1084 | Garfield Title Agency | Professional | Active | 2011-02-01 | Monthly | 8 | Time clock import | No | Monthly | 1940 |
| NS-1085 | Lindqvist Dental PC | Health | Active | 2019-12-01 | Semi-monthly | 12 | Email | No | Semiweekly | 3700 |
| NS-1088 | Petrakis Excavating Inc. | Construction | Active | 2020-01-01 | Biweekly A | 26 | Web portal | Yes | Semiweekly | 5950 |
| NS-1092 | Westpointe Veterinary Clinic | Health | Active | 2015-11-01 | Biweekly B | 16 | Time clock import | No | Semiweekly | 4520 |
| NS-1094 | Bridger Millwork Inc. | Manufacturing | Active | 2017-12-01 | Biweekly B | 22 | Web portal | No | Semiweekly | 5370 |
| NS-1097 | Kamas Electric LLC | Construction | Active | 2022-09-01 | Biweekly A | 10 | Email | Yes | Semiweekly | 3660 |
| NS-1100 | Quarry Bend CPAs PC | Professional | Active | 2024-02-01 | Monthly | 13 | Web portal | No | Semiweekly | 2270 |
| NS-1104 | Fireclay Law PLLC | Professional | Active | 2013-01-01 | Monthly | 9 | Email | No | Semiweekly | 2010 |
| NS-1107 | Millrace CPAs PC | Professional | Active | 2020-12-01 | Semi-monthly | 29 | Web portal | No | Semiweekly | 5940 |
| NS-1110 | Blue Heron Millwork Inc. | Manufacturing | Active | 2023-03-01 | Biweekly A | 31 | Web portal | No | Semiweekly | 6660 |
| NS-1112 | Murray Station Drywall LLC | Construction | Active | 2020-02-01 | Biweekly A | 14 | Web portal | No | Semiweekly | 4230 |
| NS-1117 | Bridger Taqueria | Restaurant | Active | 2024-02-01 | Biweekly A | 35 | Email | No | Semiweekly | 7230 |
| NS-1119 | Wolverine Row CPAs PC | Professional | Active | 2018-10-01 | Semi-monthly | 28 | Time clock import | No | Semiweekly | 5810 |
| NS-1123 | Heber Row Law PLLC | Professional | Active | 2022-07-01 | Semi-monthly | 31 | Web portal | No | Semiweekly | 6200 |
| NS-1126 | Olympus Cabinet Co. | Manufacturing | Active | 2024-07-01 | Biweekly A | 12 | Email | No | Semiweekly | 3940 |
| NS-1129 | Rosecrest Family Practice | Health | Active | 2012-12-01 | Biweekly A | 26 | Email | No | Semiweekly | 5950 |
| NS-1132 | Neffs Nursery | Retail | Active | 2015-02-01 | Biweekly B | 11 | Email | No | Semiweekly | 3800 |
| NS-1134 | Marmalade Food Pantry | Nonprofit | Active | 2014-11-01 | Monthly | 14 | Time clock import | No | Semiweekly | 2340 |
| NS-1136 | Nakamura Arts Council | Nonprofit | Active | 2025-03-01 | Monthly | 15 | Phone | No | Semiweekly | 2410 |
| NS-1140 | Neffs Brewing Co. | Restaurant | Active | 2013-01-01 | Biweekly A | 18 | Web portal | No | Semiweekly | 4800 |
| NS-1144 | Murray Station Furniture Inc. | Retail | Active | 2015-11-01 | Biweekly A | 16 | Time clock import | No | Semiweekly | 4520 |
| NS-1145 | Porter Rock Food Pantry | Nonprofit | Active | 2016-10-01 | Semi-monthly | 12 | Phone | No | Semiweekly | 3700 |
| NS-1148 | Tolman Pediatrics PC | Health | Active | 2018-02-01 | Semi-monthly | 30 | Time clock import | No | Semiweekly | 6070 |
| NS-1152 | Hatch &amp; Dunn Concrete Inc. | Construction | Active | 2012-06-01 | Semi-monthly | 19 | Web portal | Yes | Semiweekly | 4620 |
| NS-1154 | Bluffdale Architects | Professional | Active | 2022-10-01 | Semi-monthly | 12 | Time clock import | No | Semiweekly | 3700 |
| NS-1159 | Sego Plastics LLC | Manufacturing | Active | 2012-01-01 | Biweekly B | 29 | Time clock import | No | Semiweekly | 6380 |
| NS-1161 | Strawberry Preschool | Services | Active | 2020-12-01 | Biweekly A | 18 | Time clock import | No | Semiweekly | 4800 |
| NS-1165 | Petrakis Family Practice | Health | Active | 2011-08-01 | Semi-monthly | 7 | Time clock import | No | Monthly | 3040 |
| NS-1168 | Magna Salon | Services | Active | 2011-09-01 | Biweekly A | 35 | Email | No | Semiweekly | 7230 |
| NS-1169 | Cottonwood Row Cafe Group | Restaurant | Active | 2011-11-01 | Biweekly B | 11 | Email | Yes | Semiweekly | 3800 |
| NS-1173 | Draper Lane Engineering PC | Professional | Active | 2024-03-01 | Semi-monthly | 9 | Time clock import | No | Semiweekly | 3300 |
| NS-1175 | Lindqvist Property Mgmt | Services | Active | 2023-08-01 | Biweekly B | 15 | Time clock import | No | Semiweekly | 4370 |

… (80 more rows in the original file)

**Sheet: Pay calendars**

| Pay frequency | Pay date | Notes |
|---|---|---|
| Weekly | Every Friday |   |
| Biweekly A | Every second Friday. Last paid Friday, August 7, 2026 |   |
| Biweekly B | Every second Friday. Last paid Friday, August 14, 2026 |   |
| Semi-monthly | 15th and last day of the month |   |
| Monthly | Last day of the month |   |
| All | If the pay date is not a banking day, employees are paid the banking day before | Same rule for every client |
| All | Signed clients from the Hoyt &amp; Lund book (NS-1372 to NS-1391) start with their first pay date on or after October 1 | Agreement signed 07/22/2026 |

## client\_services\_agreement\_PSA-7.docx

[Open the file](inputs/client_services_agreement_PSA-7.docx) · Word document, 37 KB

#### Payroll Services Agreement

Form PSA-7, in use for all clients from January 1, 2025

This agreement is between Ninth South Payroll LLC, 244 West 900 South, Salt Lake City, Utah 84101 ("we") and the client named on the signature page ("you").

##### 1. What we do

We calculate your payroll from the hours and changes you give us, pay your employees by direct deposit or check, withhold and deposit payroll taxes, remit garnishments, and file payroll returns, in each case for the pay dates on your Schedule A.

##### 2. Your deadline

2.1 We must have your hours and changes by 11:00 am Mountain Time two banking days before the pay date.

2.2 You have 30 minutes to object to a preview. If we hear nothing we release the payroll.

2.3 If your hours are late we will try to keep the pay date, but we are not responsible if we cannot.

##### 3. Money

3.1 You authorize us to debit your account for net pay, taxes, garnishments and fees. The debit settles one banking day before the pay date.

3.2 We hold amounts collected for taxes in a separate account titled Ninth South Payroll LLC, Client Tax Trust, until they are paid to the taxing authority.

3.3 If your debit is returned you must replace the money by wire or cashier's check the same day. We may hold your next payroll until you do.

##### 4. Estimated payrolls

If we cannot process a payroll from current hours, we may, with your written consent for that pay date, pay your employees on the basis of your previous payroll and correct the difference in the next one.

##### 5. If we are at fault

5.1 If employees are paid after the pay date because of our error or a failure of our systems, we will waive our fee for that payroll and repay bank charges your employees can document, up to \$35 for each employee.

5.2 We will pay any penalty and interest charged by a taxing authority because we deposited or filed late, if you gave us the money and information on time.

5.3 We are not liable for lost profits. Our total liability in any twelve months is limited to the fees you paid us in that time, except for amounts under 5.2 and for money we hold for you.

##### 6. Ending the agreement

6.1 Either of us may end this agreement on 30 days' written notice.

6.2 You may end it at once, by email, if a pay date is missed through our fault.

##### 7. Records

We keep payroll records for at least four years. You should keep your own copy of the hours you send us.

##### Signatures

| For Ninth South Payroll LLC | For the client  |
|-----------------------------|-----------------|
| Name: Ann Salazar, Owner    | Name and title: |
| Date:                       | Date:           |

## function\_questionnaires\_July\_2026.docx

[Open the file](inputs/function_questionnaires_July_2026.docx) · Word document, 39 KB

#### Function questionnaires, July 2026

Ninth South Payroll LLC. Each form was filled in by the person named on it. Answers are typed up as given.

##### F01 Payroll processing

Filled in by Noah Black, July 22, 2026

| What it is                                             | We take in hours, calculate each payroll, send the client a preview and release it.                                               |
|--------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| Who does it                                            | Laura and Kayla process. I check previews and answer client questions.                                                            |
| How much of it                                         | 118 clients, about 2,480 employees. Somewhere between 24 and 84 payrolls on a file day.                                           |
| What it runs on                                        | PayLedger, the client portal, time clock feeds, email, phones.                                                                    |
| How long could it be down before we have real trouble? | Half a day, easy. A whole day if we worked late. We have had outages and people still got paid.                                   |
| Is any time worse than another?                        | Year end is busy. Some Wednesdays are longer than others.                                                                         |
| What would you do without the systems?                 | Re-run each client's last payroll and fix differences next time. The client agreement lets us do that if they say yes in writing. |
| What data could we stand to lose?                      | A day. Clients can send their hours again.                                                                                        |
| People needed to get by                                | Two. Laura and Kayla can carry it.                                                                                                |
| Anything else                                          | We take on the Hoyt & Lund clients in October. I do not expect to need anyone new for that.                                       |

##### F02 Bank files: collecting from clients and paying employees

Filled in by Winona Nelson, July 23, 2026

| What it is                                             | I build the file out of PayLedger after the last payroll is released. It pulls the money from clients and pays the employees. Ann approves it.                                               |
|--------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Who does it                                            | Me. Ann approves with her token.                                                                                                                                                             |
| How much of it                                         | 31 files from February through July. The ones I looked at ran from about \$740,000 to \$2.2 million in direct deposit.                                                                       |
| What it runs on                                        | PayLedger, bank online, my token.                                                                                                                                                            |
| How long could it be down before we have real trouble? | A day. If we miss 4:00 on Wednesday there is the late file on Thursday, and same-day ACH on Friday itself.                                                                                   |
| Is any time worse than another?                        | Not really. A file is a file.                                                                                                                                                                |
| What would you do without the systems?                 | Same as above. If the bank says the late file is too big, there is usually about half a million sitting in the client tax account and we could ask the bank to put a hold on that for a day. |
| What data could we stand to lose?                      | None of it is mine to lose. PayLedger shows which files have gone.                                                                                                                           |
| People needed to get by                                | Just me.                                                                                                                                                                                     |
| Anything else                                          | I take my days off around the file days.                                                                                                                                                     |

##### F03 Returned client debits and the settlement account

Filled in by Winona Nelson, July 23, 2026

| What it is                                             | Each morning I look at what came back from the bank, call the client and get the money another way. |
|--------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| Who does it                                            | Me.                                                                                                 |
| How much of it                                         | Thirteen since February. Most mornings there is nothing. Ten minutes.                               |
| What it runs on                                        | Bank online.                                                                                        |
| How long could it be down before we have real trouble? | A week. It is ten minutes of work.                                                                  |
| Is any time worse than another?                        | No.                                                                                                 |
| What would you do without the systems?                 | Call the bank and have them read it to me.                                                          |
| What data could we stand to lose?                      | Nothing. The bank has it.                                                                           |
| People needed to get by                                | One.                                                                                                |
| Anything else                                          |                                                                                                     |

##### F04 Payroll tax deposits

Filled in by Roger Valdez, July 24, 2026

| What it is                                             | Federal deposits through the EFTPS batch tool, and state withholding.                                                                                                                   |
|--------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Who does it                                            | Me. Nobody else has the PIN.                                                                                                                                                            |
| How much of it                                         | About 50 clients in an ordinary week, around 80 when the list is long. I do most of them in one batch the afternoon before they are due. Two go separately on the afternoon of pay day. |
| What it runs on                                        | PayLedger liability export, then TaxDesk.                                                                                                                                               |
| How long could it be down before we have real trouble? | A week. The penalty is only 2 percent.                                                                                                                                                  |
| Is any time worse than another?                        | January.                                                                                                                                                                                |
| What would you do without the systems?                 | I could key the big ones by hand on the EFTPS site if I had a printed liability report.                                                                                                 |
| What data could we stand to lose?                      | A day.                                                                                                                                                                                  |
| People needed to get by                                | One. The batch takes me two and a half hours, 1:00 to 3:30 usually.                                                                                                                     |
| Anything else                                          | The liability amounts are final as soon as the payroll is released. The money is collected from the client the day before pay day.                                                      |

##### F05 Paper checks

Filled in by Rachel Cunningham, July 27, 2026

| What it is                                             | We print checks for clients whose people do not all have direct deposit, then upload the list of checks to the bank.                               |
|--------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| Who does it                                            | Winona and me.                                                                                                                                     |
| How much of it                                         | 12 to 16 clients on a Friday pay date, 75 to 135 checks.                                                                                           |
| What it runs on                                        | PayLedger, the check template and the positive pay tool on the S: drive, the check printer.                                                        |
| How long could it be down before we have real trouble? | Two or three days. The client can always write a check.                                                                                            |
| Is any time worse than another?                        | Holidays, because of the courier.                                                                                                                  |
| What would you do without the systems?                 | Client writes the checks from the register and we fix it up afterward.                                                                             |
| What data could we stand to lose?                      | A day.                                                                                                                                             |
| People needed to get by                                | One, for about an hour and a half.                                                                                                                 |
| Anything else                                          | We print at 1:00 the banking day before pay day. Courier comes at 4:30. If a client is close by they sometimes pick up the next morning from 8:00. |

##### F06 Garnishments and child support payments

Filled in by Roger Valdez, July 24, 2026

| What it is                                             | We send what was held back from paychecks to the state child support office, courts and other agencies. |
|--------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| Who does it                                            | Me, with a separate small file that Winona uploads.                                                     |
| How much of it                                         | 20 to 35 clients on a Friday pay date, about \$6,000 to \$12,000 altogether.                            |
| What it runs on                                        | PayLedger report, bank file.                                                                            |
| How long could it be down before we have real trouble? | Not at all. Same day as pay day, no exceptions. These are court orders.                                 |
| Is any time worse than another?                        | No.                                                                                                     |
| What would you do without the systems?                 | Nothing, we would be stuck.                                                                             |
| What data could we stand to lose?                      | None.                                                                                                   |
| People needed to get by                                | One, an hour.                                                                                           |
| Anything else                                          |                                                                                                         |

##### F07 Client support

Filled in by Rachel Cunningham, July 27, 2026

| What it is                                             | Phone and email from clients and sometimes their employees.                       |
|--------------------------------------------------------|-----------------------------------------------------------------------------------|
| Who does it                                            | Me. Kayla picks up calls from clients who phone in their hours.                   |
| How much of it                                         | About 40 calls a day, 60 on file days. Nine clients give us their hours by phone. |
| What it runs on                                        | Phones, email, PayLedger to look things up.                                       |
| How long could it be down before we have real trouble? | Fifteen minutes. If the phone is dead they think we are out of business.          |
| Is any time worse than another?                        | File days.                                                                        |
| What would you do without the systems?                 | Cell phones. I know how to switch the routing.                                    |
| What data could we stand to lose?                      | Nothing much.                                                                     |
| People needed to get by                                | Two.                                                                              |
| Anything else                                          |                                                                                   |

##### F08 Quarterly and year-end returns

Filled in by Roger Valdez, July 24, 2026

| What it is                                             | Form 941, state quarterly returns, unemployment, and W-2s in January.                |
|--------------------------------------------------------|--------------------------------------------------------------------------------------|
| Who does it                                            | Me. Noah helps with W-2s.                                                            |
| How much of it                                         | Every client every quarter. About six working days for a quarter, longer in January. |
| What it runs on                                        | TaxDesk, with totals from PayLedger.                                                 |
| How long could it be down before we have real trouble? | A month.                                                                             |
| Is any time worse than another?                        | The month after the quarter ends, and January.                                       |
| What would you do without the systems?                 | Wait.                                                                                |
| What data could we stand to lose?                      | A day.                                                                               |
| People needed to get by                                | One.                                                                                 |
| Anything else                                          | I usually start around the 15th.                                                     |

##### F09 Setting up new clients

Filled in by Rachel Cunningham, July 27, 2026

| What it is                                             | Load the client, employees, rates, year-to-date figures, bank details, then a test payroll. |
|--------------------------------------------------------|---------------------------------------------------------------------------------------------|
| Who does it                                            | Me. Laura checks the test payroll.                                                          |
| How much of it                                         | One or two a month usually. Twenty from Hoyt & Lund for October, about three hours each.    |
| What it runs on                                        | PayLedger, email, client documents on the S: drive.                                         |
| How long could it be down before we have real trouble? | A couple of weeks.                                                                          |
| Is any time worse than another?                        | This September.                                                                             |
| What would you do without the systems?                 | Collect paperwork and wait.                                                                 |
| What data could we stand to lose?                      | A couple of days. I have the paperwork.                                                     |
| People needed to get by                                | One.                                                                                        |
| Anything else                                          | I plan to start loading Hoyt & Lund on September 8.                                         |

##### F10 Our own billing and books

Filled in by Ann Salazar, July 31, 2026

| What it is                                             | Client fees, our bills, our own payroll.                         |
|--------------------------------------------------------|------------------------------------------------------------------|
| Who does it                                            | Winona and me.                                                   |
| How much of it                                         | One billing run on the 5th of the month, a little over \$53,000. |
| What it runs on                                        | QuickBooks Online, plus a count of payrolls from PayLedger.      |

… (the rest is in the original file)

## incident\_log\_2023-2026.csv

[Open the file](inputs/incident_log_2023-2026.csv) · CSV table, 2 KB

| reference | date | function\_stopped | function\_restored | what\_failed | cause | pay\_date\_affected | clients\_affected | employees\_paid\_late | credits\_and\_penalties\_paid | clients\_who\_left\_within\_90\_days | annual\_fees\_lost | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NSP-23-02 | 2023-10-11 | 10:20 | 12:05 | PayLedger | Windows update restarted SQL01 during the day | 2023-10-13 | 0 | 0 | 0 | 0 | 0 | File sent 3:22 |
| NSP-24-01 | 2024-02-07 | 08:00 | 09:40 | Phones | Carrier outage |   | 0 | 0 | 0 | 0 | 0 | Calls went to cell phones after Rachel changed the routing |
| NSP-24-02 | 2024-05-07 | 13:00 | next day 10:30 | Federal tax deposits | Roger out sick; nobody else could release the batch | 2024-05-03 | 44 | 0 | 7016.0 | 0 | 0 | Deposits due 5/8 went in 5/9. IRS penalty notices came in August. We paid them |
| NSP-24-03 | 2024-07-18 | 13:10 | 17:40 | Check printer | Fuser failed | 2024-07-19 | 13 | 0 | 85.0 | 0 | 0 | Borrowed a printer from a client. Drove checks out Friday before 9 |
| NSP-24-04 | 2024-11-04 | 09:00 | 11/06 16:00 | Email | Mailbox locked after phishing |   | 0 | 0 | 0 | 0 | 0 | Payroll not affected; clients used portal and phone |
| NSP-25-01 | 2025-01-29 | 13:05 | 15:50 | Internet and firewall | Firewall died. Spare brought over from Christine's house | 2025-01-31 | 31 | 396 | 4180.0 | 5 | 27300.0 | Missed 4:00. Sent what the bank would take Thursday. Rest paid Monday 2/3 |
| NSP-25-02 | 2025-06-11 | 07:55 | 09:45 | PayLedger | Licence service on UTIL01 stopped; disk full. Nobody could open the program | 2025-06-13 | 0 | 0 | 0 | 0 | 0 | File sent 2:51 |
| NSP-25-03 | 2025-09-03 | 11:15 | 11:50 | Bank approval page | Bank maintenance ran over | 2025-09-05 | 0 | 0 | 0 | 0 | 0 |   |
| NSP-25-04 | 2025-10-22 | 08:20 | 14:45 | Office power | Transformer on 900 South | 2025-10-24 | 48 | 0 | 0 | 0 | 0 | Too late to finish the same day. Finished Thursday, late file sent 12:40, everyone paid Friday |
| NSP-26-01 | 2026-01-21 | 15:30 | 01/22 08:30 | PayLedger | SQL01 storage warning; shut down overnight to add space |   | 0 | 0 | 0 | 0 | 0 | File already sent |
| NSP-26-02 | 2026-04-09 | 13:40 | 14:25 | Check printer | Out of MICR toner | 2026-04-10 | 0 | 0 | 0 | 0 | 0 | Rachel drove to get toner |

## payroll\_run\_log\_Feb-Jul\_2026.xlsx

[Open the file](inputs/payroll_run_log_Feb-Jul_2026.xlsx) · Excel workbook, 197 KB

**Sheet: Payroll runs**

| Run | File no. | Client ID | Client | Pay frequency | Pay date | Processed on | Hours received | How received | Processed by | Start | Finish | Employees paid | Paper checks | Direct deposit net (\$) | Check net (\$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 41877 | 2611 | NS-1062 | Ridgeline Anesthesia Associates PC | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 08:50 | Email | L. Grant | 2026-02-11 08:00 | 2026-02-11 08:11 | 44 | 0 | 242941 | 0 |
| 41878 | 2611 | NS-1035 | Lambs Canyon Taqueria | Weekly | 2026-02-13 | 2026-02-11 | 2026-02-10 09:21 | Email | K. Rogers | 2026-02-11 08:02 | 2026-02-11 08:13 | 18 | 4 | 14883.4 | 4252.4 |
| 41879 | 2611 | NS-1201 | Sorensen Veterinary Clinic | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 09:26 | Web portal | L. Grant | 2026-02-11 08:11 | 2026-02-11 08:21 | 23 | 0 | 25779.6 | 0 |
| 41880 | 2611 | NS-1152 | Hatch &amp; Dunn Concrete Inc. | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 09:40 | Web portal | K. Rogers | 2026-02-11 08:13 | 2026-02-11 08:20 | 18 | 8 | 11119.2 | 8895.34 |
| 41881 | 2611 | NS-1289 | Overlook Dental PC | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 10:14 | Time clock import | K. Rogers | 2026-02-11 08:21 | 2026-02-11 08:28 | 11 | 0 | 11775.5 | 0 |
| 41882 | 2611 | NS-1356 | Mendoza Architects | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 10:15 | Email | L. Grant | 2026-02-11 08:21 | 2026-02-11 08:31 | 8 | 0 | 8460.55 | 0 |
| 41883 | 2611 | NS-1085 | Lindqvist Dental PC | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 10:28 | Email | K. Rogers | 2026-02-11 08:29 | 2026-02-11 08:37 | 11 | 0 | 12497.1 | 0 |
| 41884 | 2611 | NS-1012 | Big Hollow Concrete Inc. | Weekly | 2026-02-13 | 2026-02-11 | 2026-02-10 10:36 | Web portal | L. Grant | 2026-02-11 08:32 | 2026-02-11 08:40 | 22 | 0 | 26722.1 | 0 |
| 41885 | 2611 | NS-1173 | Draper Lane Engineering PC | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 10:48 | Time clock import | K. Rogers | 2026-02-11 08:38 | 2026-02-11 08:46 | 10 | 0 | 14942.6 | 0 |
| 41886 | 2611 | NS-1175 | Lindqvist Property Mgmt | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 10:51 | Time clock import | L. Grant | 2026-02-11 08:40 | 2026-02-11 08:48 | 15 | 0 | 13923.1 | 0 |
| 41887 | 2611 | NS-1209 | Porter Rock Framing Co. | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 11:03 | Time clock import | K. Rogers | 2026-02-11 08:46 | 2026-02-11 08:53 | 16 | 0 | 12589.2 | 0 |
| 41888 | 2611 | NS-1190 | Kearns Yard Landscaping LLC | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 11:07 | Web portal | L. Grant | 2026-02-11 08:48 | 2026-02-11 08:56 | 15 | 0 | 13440.4 | 0 |
| 41889 | 2611 | NS-1009 | Hatch &amp; Dunn Excavating Inc. | Weekly | 2026-02-13 | 2026-02-11 | 2026-02-10 11:17 | Web portal | K. Rogers | 2026-02-11 08:54 | 2026-02-11 09:02 | 18 | 9 | 8971.59 | 8971.59 |
| 41890 | 2611 | NS-1119 | Wolverine Row CPAs PC | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 11:18 | Time clock import | L. Grant | 2026-02-11 08:57 | 2026-02-11 09:05 | 27 | 0 | 41315.9 | 0 |
| 41891 | 2611 | NS-1132 | Neffs Nursery | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 11:31 | Email | K. Rogers | 2026-02-11 09:02 | 2026-02-11 09:12 | 11 | 0 | 10461.8 | 0 |
| 41892 | 2611 | NS-1154 | Bluffdale Architects | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 11:33 | Time clock import | L. Grant | 2026-02-11 09:05 | 2026-02-11 09:12 | 12 | 0 | 18604.5 | 0 |
| 41893 | 2611 | NS-1329 | Draper Lane Drywall LLC | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 11:34 | Email | L. Grant | 2026-02-11 09:12 | 2026-02-11 09:23 | 23 | 0 | 20553.4 | 0 |
| 41894 | 2611 | NS-1265 | Olympus Excavating Inc. | Weekly | 2026-02-13 | 2026-02-11 | 2026-02-10 11:34 | Web portal | K. Rogers | 2026-02-11 09:12 | 2026-02-11 09:19 | 15 | 0 | 14647.6 | 0 |
| 41895 | 2611 | NS-1306 | Glendale Roofing LLC | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 11:35 | Email | K. Rogers | 2026-02-11 09:20 | 2026-02-11 09:31 | 28 | 8 | 17111.1 | 6844.42 |
| 41896 | 2611 | NS-1205 | Ensign CPAs PC | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 11:40 | Web portal | L. Grant | 2026-02-11 09:24 | 2026-02-11 09:30 | 7 | 0 | 9952.52 | 0 |
| 41897 | 2611 | NS-1251 | Brickyard Physical Therapy | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 11:50 | Time clock import | L. Grant | 2026-02-11 09:31 | 2026-02-11 09:40 | 17 | 0 | 19224.6 | 0 |
| 41898 | 2611 | NS-1159 | Sego Plastics LLC | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 11:52 | Time clock import | K. Rogers | 2026-02-11 09:32 | 2026-02-11 09:41 | 29 | 0 | 30767 | 0 |
| 41899 | 2611 | NS-1148 | Tolman Pediatrics PC | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 11:57 | Time clock import | L. Grant | 2026-02-11 09:40 | 2026-02-11 09:49 | 29 | 0 | 32669.9 | 0 |
| 41900 | 2611 | NS-1050 | Kessler Kitchen LLC | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 12:03 | Email | K. Rogers | 2026-02-11 09:42 | 2026-02-11 09:55 | 34 | 8 | 24240.4 | 7458.6 |
| 41901 | 2611 | NS-1239 | Heber Row Title Agency | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 12:05 | Phone | L. Grant | 2026-02-11 09:50 | 2026-02-11 10:03 | 13 | 0 | 14570.3 | 0 |
| 41902 | 2611 | NS-1253 | East Bench Brewing Co. | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 12:06 | Time clock import | K. Rogers | 2026-02-11 09:56 | 2026-02-11 10:03 | 34 | 0 | 33391 | 0 |
| 41903 | 2611 | NS-1198 | Fenwick Dental PC | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 12:20 | Web portal | K. Rogers | 2026-02-11 10:04 | 2026-02-11 10:12 | 10 | 0 | 12391.4 | 0 |
| 41904 | 2611 | NS-1053 | Petrakis Engineering PC | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 12:24 | Email | L. Grant | 2026-02-11 10:04 | 2026-02-11 10:14 | 9 | 0 | 13602.1 | 0 |
| 41905 | 2611 | NS-1055 | Copperfield Electric LLC | Weekly | 2026-02-13 | 2026-02-11 | 2026-02-10 12:26 | Time clock import | K. Rogers | 2026-02-11 10:12 | 2026-02-11 10:19 | 21 | 0 | 21816.3 | 0 |
| 41906 | 2611 | NS-1107 | Millrace CPAs PC | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 12:31 | Web portal | L. Grant | 2026-02-11 10:14 | 2026-02-11 10:23 | 30 | 0 | 39842.9 | 0 |
| 41907 | 2611 | NS-1181 | Cobble Creek CPAs PC | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 12:33 | Email | K. Rogers | 2026-02-11 10:20 | 2026-02-11 10:29 | 9 | 0 | 13432.1 | 0 |
| 41908 | 2611 | NS-1025 | East Bench Physical Therapy | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 12:37 | Phone | L. Grant | 2026-02-11 10:23 | 2026-02-11 10:33 | 12 | 0 | 11775.2 | 0 |
| 41909 | 2611 | NS-1279 | Cobble Creek Family Practice | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 12:40 | Web portal | K. Rogers | 2026-02-11 10:29 | 2026-02-11 10:38 | 32 | 0 | 25815.4 | 0 |
| 41910 | 2611 | NS-1092 | Westpointe Veterinary Clinic | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 12:42 | Time clock import | L. Grant | 2026-02-11 10:33 | 2026-02-11 10:41 | 16 | 0 | 15589.6 | 0 |
| 41911 | 2611 | NS-1013 | Pioneer Fork Physical Therapy | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 12:46 | Email | K. Rogers | 2026-02-11 10:38 | 2026-02-11 10:49 | 13 | 0 | 13812.3 | 0 |
| 41912 | 2611 | NS-1319 | Nakamura Framing Co. | Weekly | 2026-02-13 | 2026-02-11 | 2026-02-10 12:54 | Email | L. Grant | 2026-02-11 10:41 | 2026-02-11 10:53 | 26 | 0 | 32121.3 | 0 |
| 41913 | 2611 | NS-1094 | Bridger Millwork Inc. | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 13:10 | Web portal | K. Rogers | 2026-02-11 10:49 | 2026-02-11 10:58 | 21 | 0 | 17593.3 | 0 |
| 41914 | 2611 | NS-1230 | Wolverine Row Grill LLC | Weekly | 2026-02-13 | 2026-02-11 | 2026-02-10 13:11 | Web portal | L. Grant | 2026-02-11 10:54 | 2026-02-11 11:03 | 17 | 6 | 12517.6 | 6827.81 |
| 41915 | 2611 | NS-1262 | Fenwick Hardware | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 13:14 | Web portal | K. Rogers | 2026-02-11 10:59 | 2026-02-11 11:06 | 14 | 0 | 14910.7 | 0 |
| 41916 | 2611 | NS-1123 | Heber Row Law PLLC | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 13:35 | Web portal | L. Grant | 2026-02-11 11:04 | 2026-02-11 11:13 | 32 | 0 | 52483.3 | 0 |
| 41917 | 2611 | NS-1307 | Ferron Family Practice | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 13:46 | Time clock import | K. Rogers | 2026-02-11 11:06 | 2026-02-11 11:14 | 6 | 0 | 8375.42 | 0 |
| 41918 | 2611 | NS-1314 | Neffs Drywall LLC | Weekly | 2026-02-13 | 2026-02-11 | 2026-02-10 14:03 | Web portal | L. Grant | 2026-02-11 11:13 | 2026-02-11 11:22 | 16 | 0 | 15224.2 | 0 |
| 41919 | 2611 | NS-1211 | Sego Pediatrics PC | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 14:12 | Web portal | K. Rogers | 2026-02-11 11:14 | 2026-02-11 11:22 | 29 | 0 | 24713.1 | 0 |
| 41920 | 2611 | NS-1145 | Porter Rock Food Pantry | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 14:22 | Phone | L. Grant | 2026-02-11 11:23 | 2026-02-11 11:34 | 12 | 0 | 17656 | 0 |
| 41921 | 2611 | NS-1324 | Stansbury Row Engineering PC | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 14:28 | Time clock import | K. Rogers | 2026-02-11 11:23 | 2026-02-11 11:31 | 35 | 0 | 41555.4 | 0 |
| 41922 | 2611 | NS-1332 | Tanner Hill Property Mgmt | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 15:32 | Time clock import | K. Rogers | 2026-02-11 11:31 | 2026-02-11 11:39 | 28 | 0 | 27215.5 | 0 |
| 41923 | 2611 | NS-1246 | Heber Row Auto Repair | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 15:32 | Web portal | L. Grant | 2026-02-11 11:34 | 2026-02-11 11:42 | 31 | 0 | 32494 | 0 |
| 41924 | 2611 | NS-1030 | Bridger Family Practice | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 15:41 | Web portal | K. Rogers | 2026-02-11 11:39 | 2026-02-11 11:48 | 20 | 0 | 15664.8 | 0 |
| 41925 | 2611 | NS-1169 | Cottonwood Row Cafe Group | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 16:03 | Email | L. Grant | 2026-02-11 11:42 | 2026-02-11 11:51 | 11 | 5 | 5229.28 | 4357.73 |
| 41926 | 2611 | NS-1070 | Foothill Concrete Inc. | Weekly | 2026-02-13 | 2026-02-11 | 2026-02-10 16:11 | Web portal | K. Rogers | 2026-02-11 11:48 | 2026-02-11 11:58 | 14 | 0 | 17339.7 | 0 |
| 41927 | 2611 | NS-1259 | Ensign Concrete Inc. | Weekly | 2026-02-13 | 2026-02-11 | 2026-02-10 16:19 | Phone | L. Grant | 2026-02-11 11:51 | 2026-02-11 12:04 | 21 | 0 | 25753.1 | 0 |
| 41928 | 2611 | NS-1165 | Petrakis Family Practice | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-10 16:21 | Time clock import | K. Rogers | 2026-02-11 11:59 | 2026-02-11 12:07 | 8 | 0 | 10200.1 | 0 |
| 41929 | 2611 | NS-1271 | Rosecrest Grill LLC | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-10 16:54 | Time clock import | L. Grant | 2026-02-11 12:04 | 2026-02-11 12:12 | 27 | 4 | 19238.5 | 3345.83 |
| 41930 | 2611 | NS-1336 | Sego Cabinet Co. | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-11 07:41 | Email | K. Rogers | 2026-02-11 12:07 | 2026-02-11 12:21 | 32 | 0 | 29091.9 | 0 |
| 41931 | 2611 | NS-1295 | Larkspur Physical Therapy | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-11 07:56 | Web portal | L. Grant | 2026-02-11 12:12 | 2026-02-11 12:22 | 24 | 0 | 36178 | 0 |
| 41932 | 2611 | NS-1258 | Cottonwood Row Property Mgmt | Semi-monthly | 2026-02-13 | 2026-02-11 | 2026-02-11 08:21 | Time clock import | K. Rogers | 2026-02-11 12:21 | 2026-02-11 12:28 | 8 | 0 | 8956.86 | 0 |
| 41933 | 2611 | NS-1275 | Corvid Analytics Inc. | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-11 08:23 | Time clock import | L. Grant | 2026-02-11 12:22 | 2026-02-11 12:33 | 62 | 0 | 246858 | 0 |
| 41934 | 2611 | NS-1282 | Big Hollow Grill LLC | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-11 08:28 | Web portal | K. Rogers | 2026-02-11 12:28 | 2026-02-11 12:38 | 41 | 0 | 45432.4 | 0 |
| 41935 | 2611 | NS-1343 | Vine Street Cabinet Co. | Biweekly B | 2026-02-13 | 2026-02-11 | 2026-02-11 08:29 | Email | L. Grant | 2026-02-11 12:34 | 2026-02-11 12:42 | 19 | 0 | 15049.5 | 0 |

… (1,525 more rows and more columns in the original file)

**Sheet: Bank files**

| File no. | Processed on | Pay date | Payrolls in file | Last payroll finished | File built | Approved | Sent to bank | Bank receipt email | Built by | Approved by | Direct deposit credits (\$) | Client debits (\$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2611 | 2026-02-11 | 2026-02-13 | 72 | 2026-02-11 13:50 | 2026-02-11 14:07 | 2026-02-11 14:18 | 2026-02-11 14:27 | 2026-02-11 14:34 | W. Nelson | A. Salazar | 1,924,700.90 | 2,817,043.80 |
| 2612 | 2026-02-18 | 2026-02-20 | 52 | 2026-02-18 12:24 | 2026-02-18 12:42 | 2026-02-18 12:57 | 2026-02-18 13:03 | 2026-02-18 13:06 | W. Nelson | A. Salazar | 1,243,033.40 | 1,909,221.90 |
| 2613 | 2026-02-25 | 2026-02-27 | 80 | 2026-02-25 14:16 | 2026-02-25 14:36 | 2026-02-25 14:49 | 2026-02-25 14:57 | 2026-02-25 15:05 | W. Nelson | A. Salazar | 2,103,865.76 | 3,053,934.99 |
| 2614 | 2026-03-04 | 2026-03-06 | 52 | 2026-03-04 12:29 | 2026-03-04 12:49 | 2026-03-04 13:01 | 2026-03-04 13:09 | 2026-03-04 13:12 | W. Nelson | A. Salazar | 1,253,149.87 | 1,918,740.71 |
| 2615 | 2026-03-11 | 2026-03-13 | 72 | 2026-03-11 13:45 | 2026-03-11 14:06 | 2026-03-11 14:17 | 2026-03-11 14:26 | 2026-03-11 14:32 | W. Nelson | A. Salazar | 1,906,873.50 | 2,786,737.01 |
| 2616 | 2026-03-18 | 2026-03-20 | 52 | 2026-03-18 12:46 | 2026-03-18 13:05 | 2026-03-18 13:21 | 2026-03-18 13:28 | 2026-03-18 13:31 | W. Nelson | A. Salazar | 1,244,283.65 | 1,905,147.27 |
| 2617 | 2026-03-25 | 2026-03-27 | 48 | 2026-03-25 12:04 | 2026-03-25 12:25 | 2026-03-25 12:39 | 2026-03-25 12:48 | 2026-03-25 12:56 | W. Nelson | A. Salazar | 1,171,904.69 | 1,740,670.96 |
| 2618 | 2026-03-27 | 2026-03-31 | 32 | 2026-03-27 10:27 | 2026-03-27 10:49 | 2026-03-27 11:00 | 2026-03-27 11:07 | 2026-03-27 11:15 | W. Nelson | A. Salazar | 938841 | 1,327,219.02 |
| 2619 | 2026-04-01 | 2026-04-03 | 52 | 2026-04-01 12:33 | 2026-04-01 12:54 | 2026-04-01 13:06 | 2026-04-01 13:15 | 2026-04-01 13:19 | W. Nelson | A. Salazar | 1,254,164.55 | 1,919,646.04 |
| 2620 | 2026-04-08 | 2026-04-10 | 48 | 2026-04-08 12:04 | 2026-04-08 12:21 | 2026-04-08 12:32 | 2026-04-08 12:40 | 2026-04-08 12:43 | W. Nelson | A. Salazar | 1,176,443.60 | 1,741,961.97 |
| 2621 | 2026-04-13 | 2026-04-15 | 24 | 2026-04-13 10:41 | 2026-04-13 11:01 | 2026-04-13 11:16 | 2026-04-13 11:25 | 2026-04-13 11:28 | W. Nelson | A. Salazar | 750177 | 1,076,043.86 |
| 2622 | 2026-04-15 | 2026-04-17 | 52 | 2026-04-15 12:48 | 2026-04-15 13:10 | 2026-04-15 13:25 | 2026-04-15 13:31 | 2026-04-15 13:36 | W. Nelson | A. Salazar | 1,259,766.41 | 1,931,502.38 |
| 2623 | 2026-04-22 | 2026-04-24 | 48 | 2026-04-22 12:01 | 2026-04-22 12:22 | 2026-04-22 12:35 | 2026-04-22 12:41 | 2026-04-22 12:48 | W. Nelson | A. Salazar | 1,176,012.39 | 1,746,541.87 |
| 2624 | 2026-04-28 | 2026-04-30 | 32 | 2026-04-28 10:34 | 2026-04-28 10:53 | 2026-04-28 11:04 | 2026-04-28 11:10 | 2026-04-28 11:14 | W. Nelson | A. Salazar | 947268 | 1,337,795.33 |
| 2625 | 2026-04-29 | 2026-05-01 | 52 | 2026-04-29 12:30 | 2026-04-29 12:47 | 2026-04-29 12:59 | 2026-04-29 13:09 | 2026-04-29 13:12 | W. Nelson | A. Salazar | 1,235,020.16 | 1,896,347.33 |
| 2626 | 2026-05-06 | 2026-05-08 | 48 | 2026-05-06 12:18 | 2026-05-06 12:40 | 2026-05-06 12:51 | 2026-05-06 12:57 | 2026-05-06 13:01 | W. Nelson | A. Salazar | 1,180,357.09 | 1,750,471.08 |
| 2627 | 2026-05-13 | 2026-05-15 | 76 | 2026-05-13 13:58 | 2026-05-13 14:15 | 2026-05-13 14:30 | 2026-05-13 14:39 | 2026-05-13 14:46 | W. Nelson | A. Salazar | 1,992,379.82 | 2,977,186.08 |
| 2628 | 2026-05-20 | 2026-05-22 | 48 | 2026-05-20 12:09 | 2026-05-20 12:27 | 2026-05-20 12:42 | 2026-05-20 12:52 | 2026-05-20 12:58 | W. Nelson | A. Salazar | 1,184,301.30 | 1,752,185.76 |
| 2629 | 2026-05-27 | 2026-05-29 | 84 | 2026-05-27 14:17 | 2026-05-27 14:35 | 2026-05-27 14:49 | 2026-05-27 14:57 | 2026-05-27 15:02 | W. Nelson | A. Salazar | 2,178,918.92 | 3,229,913.02 |
| 2630 | 2026-06-03 | 2026-06-05 | 48 | 2026-06-03 12:06 | 2026-06-03 12:28 | 2026-06-03 12:43 | 2026-06-03 12:50 | 2026-06-03 12:55 | W. Nelson | A. Salazar | 1,173,412.76 | 1,741,882.13 |
| 2631 | 2026-06-10 | 2026-06-12 | 52 | 2026-06-10 12:25 | 2026-06-10 12:42 | 2026-06-10 12:58 | 2026-06-10 13:06 | 2026-06-10 13:12 | W. Nelson | A. Salazar | 1,257,048.24 | 1,928,215.97 |
| 2632 | 2026-06-11 | 2026-06-15 | 24 | 2026-06-11 10:50 | 2026-06-11 11:12 | 2026-06-11 11:24 | 2026-06-11 11:30 | 2026-06-11 11:37 | W. Nelson | A. Salazar | 742689 | 1,064,638.69 |
| 2633 | 2026-06-16 | 2026-06-18 | 48 | 2026-06-16 12:04 | 2026-06-16 12:23 | 2026-06-16 12:36 | 2026-06-16 12:42 | 2026-06-16 12:45 | W. Nelson | A. Salazar | 1,186,343.63 | 1,760,077.69 |
| 2634 | 2026-06-24 | 2026-06-26 | 52 | 2026-06-24 12:39 | 2026-06-24 12:56 | 2026-06-24 13:08 | 2026-06-24 13:17 | 2026-06-24 13:24 | W. Nelson | A. Salazar | 1,247,301.63 | 1,907,981.23 |
| 2635 | 2026-06-26 | 2026-06-30 | 32 | 2026-06-26 10:32 | 2026-06-26 10:51 | 2026-06-26 11:06 | 2026-06-26 11:12 | 2026-06-26 11:15 | W. Nelson | A. Salazar | 944162 | 1,333,454.77 |
| 2636 | 2026-07-01 | 2026-07-03 | 48 | 2026-07-01 12:12 | 2026-07-01 12:32 | 2026-07-01 12:47 | 2026-07-01 12:54 | 2026-07-01 12:57 | W. Nelson | A. Salazar | 1,166,580.67 | 1,732,694.65 |
| 2637 | 2026-07-08 | 2026-07-10 | 52 | 2026-07-08 12:47 | 2026-07-08 13:06 | 2026-07-08 13:20 | 2026-07-08 13:30 | 2026-07-08 13:33 | W. Nelson | A. Salazar | 1,247,206.24 | 1,907,977.43 |
| 2638 | 2026-07-13 | 2026-07-15 | 24 | 2026-07-13 09:58 | 2026-07-13 10:20 | 2026-07-13 10:35 | 2026-07-13 10:43 | 2026-07-13 10:49 | W. Nelson | A. Salazar | 751272 | 1,079,134.04 |
| 2639 | 2026-07-15 | 2026-07-17 | 48 | 2026-07-15 12:09 | 2026-07-15 12:30 | 2026-07-15 12:44 | 2026-07-15 12:54 | 2026-07-15 12:59 | W. Nelson | A. Salazar | 1,179,927.18 | 1,752,464.14 |
| 2640 | 2026-07-22 | 2026-07-24 | 52 | 2026-07-22 12:38 | 2026-07-22 12:59 | 2026-07-22 13:10 | 2026-07-22 13:20 | 2026-07-22 13:26 | W. Nelson | A. Salazar | 1,243,521.55 | 1,907,530.32 |
| 2641 | 2026-07-29 | 2026-07-31 | 80 | 2026-07-29 14:29 | 2026-07-29 14:49 | 2026-07-29 15:00 | 2026-07-29 15:06 | 2026-07-29 15:09 | W. Nelson | A. Salazar | 2,114,926.39 | 3,067,696.91 |

## returned\_client\_debits\_2026.csv

[Open the file](inputs/returned_client_debits_2026.csv) · CSV table, 2 KB

| received\_date | received\_time | client\_id | client | original\_settlement\_date | amount | return\_code | reason | settlement\_acct\_own\_funds\_after | made\_good | how |
|---|---|---|---|---|---|---|---|---|---|---|
| 02/17/2026 | 07:44 | NS-1307 | Ferron Family Practice | 02/12/2026 | 11360.18 | R01 | Insufficient funds | 69732.76 | 02/17/2026 15:10 | Client wired |
| 02/20/2026 | 07:44 | NS-1016 | Eastgate Machine Inc. | 02/19/2026 | 11957.93 | R01 | Insufficient funds | 69979.95 | 02/23/2026 10:20 | Re-debited |
| 03/13/2026 | 07:44 | NS-1282 | Big Hollow Grill LLC | 03/12/2026 | 60823.74 | R01 | Insufficient funds | 22518.29 | 03/18/2026 11:00 | Client wired |
| 03/13/2026 | 07:52 | NS-1259 | Ensign Concrete Inc. | 03/12/2026 | 33773.77 | R09 | Uncollected funds | -11255.48 | 03/16/2026 09:35 | Account overdrawn overnight. Ann moved \$25,000 over from operating at 9:35. Client paid 3/18 |
| 04/03/2026 | 07:44 | NS-1016 | Eastgate Machine Inc. | 04/02/2026 | 12158.01 | R16 | Account frozen | 70656.98 | 04/06/2026 11:30 | Client wired from another bank |
| 04/20/2026 | 07:44 | NS-1285 | Ogilvie Nursery | 04/16/2026 | 19668.41 | R01 | Insufficient funds | 61372.42 | 04/21/2026 10:15 | Re-debited |
| 04/30/2026 | 07:44 | NS-1165 | Petrakis Family Practice | 04/29/2026 | 10603.91 | R02 | Account closed | 68820.29 | 05/01/2026 09:50 | New bank account set up, re-debited |
| 05/18/2026 | 07:44 | NS-1088 | Petrakis Excavating Inc. | 05/14/2026 | 42686.02 | R01 | Insufficient funds | 37241.45 | 05/19/2026 13:40 | Client brought cashiers check |
| 05/29/2026 | 07:44 | NS-1258 | Cottonwood Row Property Mgmt | 05/28/2026 | 12981.54 | R01 | Insufficient funds | 69860.77 | 06/01/2026 10:05 | Re-debited |
| 06/12/2026 | 07:44 | NS-1126 | Olympus Cabinet Co. | 06/11/2026 | 22376.43 | R29 | Corporate customer advises not authorized | 59743.26 | 06/15/2026 12:20 | Client fixed debit block with their bank, wired |
| 06/29/2026 | 07:44 | NS-1016 | Eastgate Machine Inc. | 06/25/2026 | 12028.23 | R01 | Insufficient funds | 67807.50 | 06/29/2026 16:00 | Client wired. Third one this year |
| 07/10/2026 | 07:44 | NS-1144 | Murray Station Furniture Inc. | 07/09/2026 | 29300.61 | R01 | Insufficient funds | 51741.40 | 07/13/2026 10:10 | Re-debited |
| 07/31/2026 | 07:44 | NS-1025 | East Bench Physical Therapy | 07/30/2026 | 15145.64 | R01 | Insufficient funds | 65629.88 | 07/31/2026 13:15 | Client wired |

## staff\_and\_leave.xlsx

[Open the file](inputs/staff_and_leave.xlsx) · Excel workbook, 7 KB

**Sheet: Staff**

| Staff and equipment, August 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Name | Job | Hours | Can process payroll | Can build bank files | Can release tax deposits | Equipment | Works from home? | Bank access | Notes |
| Ann Salazar | Owner | Mon-Fri | No | No | No | Laptop | Yes | Approver, token on key ring |   |
| Noah Black | Payroll manager | Mon-Fri 7:30-4:30 | Yes. Last live payroll November 2025 | No | No | Laptop | Yes | See bank schedule | Checks every preview on file days |
| Laura Grant | Senior payroll specialist | Mon-Fri 8:00-4:30 | Yes | No | No | Laptop | Yes | None |   |
| Kayla Rogers | Payroll specialist | Mon-Fri 8:00-4:30 | Yes | No | No | Desktop | No | None | Takes most of the phone-in clients |
| Winona Nelson | Funds and bank files | Mon-Fri 7:30-4:00 | No | Yes | No | Desktop | No | Initiator, token kept in desk drawer | Also does our books with Ann |
| Roger Valdez | Tax specialist | Mon-Fri 8:30-5:00 | No | No | Yes | Laptop | Yes | None | EFTPS batch PIN is his |
| Rachel Cunningham | Client support and setup | Mon-Fri 8:00-5:00 | Keys hours only | No | No | Laptop | Yes | None | Prints checks Thursdays with Winona |
| Christine Peterson | IT, part time | Mon, Wed, Thu 9:00-3:00 | No | No | No | Laptop | Yes | None | Can be called other days but has a second job |

**Sheet: Booked leave**

| Name | First day off | Last day off | Comment |
|---|---|---|---|
| Kayla Rogers | 2026-09-14 | 2026-09-15 |   |
| Roger Valdez | 2026-10-08 | 2026-10-09 |   |
| Ann Salazar | 2026-11-07 | 2026-11-15 | Kauai. No laptop, phone off most of it |
| Winona Nelson | 2026-11-27 | 2026-11-27 |   |
| Rachel Cunningham | 2026-12-21 | 2026-12-23 |   |
| Laura Grant | 2026-12-24 | 2027-01-03 | Family in Minnesota |

## systems\_list\_and\_backups.xlsx

[Open the file](inputs/systems_list_and_backups.xlsx) · Excel workbook, 10 KB

**Sheet: Systems**

| Systems list. C. Peterson, updated August 12, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| ID | Name | What it is | Where | Size / model | Used by | Needs | IT rating | Backup | Notes |
| S01 | SQL01 | PayLedger database | HV01, office | 380 GB | Payroll, bank files, tax, checks, support | DC01 | High | Nightly image 11:00 pm | PayLedger signs in with Windows accounts. No log backups |
| S02 | APP01 | PayLedger program server | HV01, office | 90 GB | Same as SQL01 | SQL01, DC01 | High | Nightly image 11:15 pm |   |
| S03 | UTIL01 | Utility box: licence service, scheduled jobs, SFTP key, scanner folder | HV01, office | 60 GB | IT | DC01 | Low | Weekly image, Sunday | From 2016. On the list to retire |
| S04 | DC01 | Windows sign-in and DNS | HV01, office | 45 GB | Everyone in the office | None | Medium | Nightly image 10:30 pm | Only domain controller |
| S05 | FS01 | File server: client documents, MICR check template, positive pay export tool | HV01, office | 1.1 TB | Everyone | DC01 | Medium | Nightly image 11:30 pm | Template and export tool together are about 40 MB |
| S06 | HV01 | The one physical server that runs S01 to S05 | Server closet | 2019 Dell | Everything above | Office power, 20 min UPS | High | None | Out of warranty since March 2024 |
| S07 | Internet and firewall | Fiber line, firewall, fixed address 203.0.113.18 | Server closet |   | Everyone | Office power | Medium | Config copy on Christine's laptop | Cold spare firewall in closet since February 2025 |
| S08 | Client portal | HourGlass web portal, vendor hosted | Vendor |   | Clients, payroll | Internet | Medium | Vendor | Submissions kept 90 days. Drops into PayLedger every 15 min |
| S09 | Time clock feeds | Four vendors, vendor hosted | Vendors |   | Payroll | Internet | Medium | Vendors | Can be pulled again for 60 days or more |
| S10 | Email and Teams | Microsoft 365 | Microsoft |   | Everyone | Internet | High | Microsoft retention |   |
| S11 | Phones | Hosted VoIP, 5 desk handsets and an app | Vendor |   | Everyone | Internet | High | n/a | Can be sent to cell phones from the admin page. Calls are not recorded |
| S12 | Bank online | Parleys Bank approval, reports and returns page | Bank |   | Winona, Ann | Internet, security token | High | n/a |   |
| S13 | TaxDesk | Return preparation and EFTPS batch tool | Vendor |   | Roger | PayLedger liability export, internet | Medium | Vendor |   |
| S14 | MICR check printer | HP with MICR toner | Print room |   | Checks | PayLedger, template on FS01 | Low | n/a | One printer. Plain check stock in the safe |
| S15 | QuickBooks Online | Our own books and billing | Intuit |   | Ann, Winona | Internet | Low | Intuit |   |

**Sheet: Backup jobs**

| Date | Server | Start | GB copied | Result | Comment |
|---|---|---|---|---|---|
| 2026-06-14 | UTIL01 | 21:00 | 60 | OK |   |
| 2026-06-21 | UTIL01 | 21:00 | 60 | OK | Last good image |
| 2026-06-28 | UTIL01 | 21:00 | 0 | Failed | Snapshot error 0x80042306 |
| 2026-07-05 | UTIL01 | 21:00 | 0 | Failed | Snapshot error 0x80042306 |
| 2026-07-12 | UTIL01 | 21:00 | 0 | Failed | Snapshot error 0x80042306 |
| 2026-07-19 | UTIL01 | 21:00 | 0 | Failed | Snapshot error 0x80042306 |
| 2026-07-26 | UTIL01 | 21:00 | 0 | Failed | Snapshot error 0x80042306 |
| 2026-08-02 | UTIL01 | 21:00 | 0 | Failed | Snapshot error 0x80042306 |
| 2026-08-07 | DC01 | 22:30 | 6 | OK |   |
| 2026-08-07 | SQL01 | 23:00 | 380 | OK |   |
| 2026-08-07 | APP01 | 23:15 | 18 | OK |   |
| 2026-08-07 | FS01 | 23:30 | 41 | OK |   |
| 2026-08-08 | DC01 | 22:30 | 6 | OK |   |
| 2026-08-08 | SQL01 | 23:00 | 380 | OK |   |
| 2026-08-08 | APP01 | 23:15 | 18 | OK |   |
| 2026-08-08 | FS01 | 23:30 | 41 | OK |   |
| 2026-08-09 | UTIL01 | 21:00 | 0 | Failed | Snapshot error 0x80042306 |
| 2026-08-09 | DC01 | 22:30 | 6 | OK |   |
| 2026-08-09 | SQL01 | 23:00 | 381 | OK |   |
| 2026-08-09 | APP01 | 23:15 | 18 | OK |   |
| 2026-08-09 | FS01 | 23:30 | 41 | OK | Finished 04:50, slow |
| 2026-08-10 | DC01 | 22:30 | 6 | OK |   |
| 2026-08-10 | SQL01 | 23:00 | 381 | OK |   |
| 2026-08-10 | APP01 | 23:15 | 18 | OK |   |
| 2026-08-10 | FS01 | 23:30 | 41 | OK |   |
| 2026-08-11 | DC01 | 22:30 | 6 | OK |   |
| 2026-08-11 | SQL01 | 23:00 | 382 | OK |   |
| 2026-08-11 | APP01 | 23:15 | 18 | OK |   |
| 2026-08-11 | FS01 | 23:30 | 41 | OK |   |

**Sheet: Restore test Mar 2026**

| Step | Start | End | Detail |
|---|---|---|---|
| 1 | 09:05 | 09:50 | DC01 restored from nightly image to HV01 |
| 2 | 09:55 | 15:10 | SQL01 restored, then database check. Only one restore runs at a time on HV01 |
| 3 | 15:15 | 16:30 | APP01 restored, pointed at restored SQL01 |
| 4 | 16:30 | 17:20 | Noah opened three clients and compared registers with the originals. Matched |
|   |   |   | UTIL01 not in scope. Test used the live one |
|   |   |   | FS01 not in scope |
|   |   |   | Test was Saturday, March 14, 2026. HV01 itself was healthy. Traverse Ridge had a technician on site from 9:00 |

**Sheet: Current IT support**

| Item | Terms today |
|---|---|
| Provider | Traverse Ridge IT, Lehi. Agreement TR-0419 |
| Hours | Monday to Friday, 7:00 am to 6:00 pm |
| Response | A technician starts work within 4 business hours of a ticket |
| Hardware | Replacement host is ordered when needed. 3 to 5 business days |
| Ends | September 30, 2026, month to month after that |

## traverse\_ridge\_recovery\_proposal.pdf

[Open the file](inputs/traverse_ridge_recovery_proposal.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
TR-Q2608, August 6, 2026
Page 1
Traverse Ridge IT
2975 West Executive Parkway, Lehi, Utah
Recovery service proposal
Proposal TR-Q2608, August 6, 2026
Prepared for Ann Salazar, Ninth South Payroll LLC
Good through September 4, 2026. Service would start October 1, 2026 for a 24-month term.
1. What you would be buying
Today your servers are copied every night, and if one fails we restore it on your own host in the order
we can get to it. If the host itself fails, we order another. This service adds copies of your servers at our
Lehi facility. You choose a level for each server.
Level
How it works
Recovery
time
Most data you
could lose
Monthly, each
server
Standard
Nightly image copied to Lehi. We
rebuild on a loan host
24 hours
24 hours
$85
Warm
Copy every hour to a powered-off
server on your replica host
4 hours
1 hour
$240
Hot
Continuous copy to a running server
on your replica host
1 hour
15 minutes
$410
2. How we count
2.1 Recovery time runs from the time we declare a recovery. We declare within 60 minutes of a ticket
from you, Monday to Friday, 7:00 am to 6:00 pm. At other times we declare by 8:00 am the next
business day.
2.2 Recovery time is for each server on its own. We bring servers back by level. We do not hold one
back for another or bring one forward.
2.3 A server counts as recovered when it starts and a technician can sign in to it. Checking your
programs and data is up to you.
3. Replica host
3.1 The price includes one replica host in Lehi. It can run four of your servers at a time. Hot and Warm
servers both count toward the four. A second replica host is not offered at this size of account.
3.2 Recovered servers reach the internet from 198.51.100.24. Your people connect to them by VPN
from any computer we have set up.
3.3 Nothing changes in the programs themselves. Licences, keys and scheduled jobs move with the
server they are on.

--- page 2 of 2 ---
TR-Q2608, August 6, 2026
Page 2
4. Proposed levels
We used the ratings in your systems list.
Server
Your rating
Proposed level
SQL01
High
Hot
APP01
High
Hot
DC01
Medium
Warm
FS01
Medium
Warm
UTIL01
Low
Standard
You can change any level before signing. After that, changes take effect at the start of the next month.
5. Not included
Office internet line and firewall, desktops and laptops, printers, the phone system, Microsoft 365, and
anything another vendor hosts for you. VPN set-up is included for up to eight computers you supply.
6. Testing
We run one failover test after set-up and one every six months, on a Saturday you pick.
Accepted for Ninth South Payroll LLC: ______________________________ Date: ______________
```

## walkthrough\_notes\_Jul\_29.txt

[Open the file](inputs/walkthrough_notes_Jul_29.txt) · text, 3 KB

```
WALKTHROUGH NOTES
Christine Peterson. Sat with everyone on Wednesday, July 29, and Thursday, July 30, 2026.
Typed up Friday so it is all in one place. Times are off the wall clock.

WEDNESDAY (file no. 2641, pay date Friday 7/31)

7:40   Winona checks the bank page for returned debits. None. Takes her five minutes.

8:00   Laura and Kayla start. 80 payrolls today. 59 of them already have their hours
       in from Tuesday or earlier. Nothing gets keyed before the file day. Laura says
       previews have always gone out the same day the file does.
       They work straight down the list in the order the hours came in.
       Rachel says 11:00 is the cutoff in the agreement. Last hours came in at 10:53.

       PayLedger asks for a licence when you open it and again every two hours.
       The licence service is on UTIL01.

8:40   Phone-in client. Kayla keys it straight into PayLedger while they talk. Nothing
       written down. I asked. She said "why would I write it twice."

9:30   Noah is checking previews as they come off. He told me he could not key and
       check at the same time, and he does not want anyone releasing their own work.

12:15  Nobody stops for lunch. Laura ate at her desk. On ordinary Wednesdays they
       take half an hour each.

14:29  Last payroll released.
14:49  Winona has the file built. She balances it to the register total first.
15:00  Ann approves with her token. She did it from the coffee shop. Approval can be
       done from anywhere. The file transfer cannot, the bank only takes it
       from our office address.
15:06  UTIL01 job picks up the file, signs it and sends it to the bank by SFTP.
       The job then writes "Sent" and the time on the file in PayLedger.
15:09  Receipt email from the bank to Winona, with file number, count and dollar total.

       Winona and Noah went home about 4:00. Laura and Kayla looked tired.

THURSDAY

7:35   Returned debits again. None.
9:00   Roger worked on quarterly returns all morning. Last of the June quarter goes
       out today.
13:00  Rachel and Winona print checks. 83 checks, 13 clients. The template is on S:
       and so is the little tool that makes the list for the bank.
       There is one MICR printer. It is as old as I am.
14:20  Check list uploaded to the bank.
16:30  Courier.

OTHER THINGS PEOPLE TOLD ME

- Roger releases the Friday pay date taxes the following Tuesday afternoon.
  He has the EFTPS batch PIN in his head.
- Winona's token was in her top drawer the whole time I was there.
- Portal and time clock submissions stay with those vendors. Emailed hours stay in
  the payroll mailbox.
- Noah did a live payroll last November when Kayla had the flu. Said it took
  him about as long as it takes her.
- I am here Monday, Wednesday and Thursday. If something breaks on another day they
  call Traverse Ridge, then me.
```
