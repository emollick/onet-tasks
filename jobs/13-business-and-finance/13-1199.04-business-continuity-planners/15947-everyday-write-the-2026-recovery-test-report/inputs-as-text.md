# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2025\_Recovery\_Test\_Report.pdf

[Open the file](inputs/2025_Recovery_Test_Report.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Fourth Street Cooperative Services, LLC   |   Mid-City Employees FCU 2025 Recovery Test Report   |   Confidential
Page 1
2025 Recovery Test Report
Mid-City Employees Federal Credit Union
Test date: Saturday, June 14, 2025
Report date: July 8, 2025
Prepared by Vincent Morris, Fourth Street Cooperative Services, LLC
1. Summary
Mid-City ran its annual recovery test on June 14, 2025. The scenario was an electrical fire that closed the Main Office.
The core system was recovered at the Sterling recovery site and staff worked from Brookland. The credit union
showed it can recover, but slower than its own targets: one objective was met, two were partially met and two were
not met. Five findings need action before the 2026 test.
Objective
Target
Result
Rating
1. Declare and notify
Declare in 60 min. Leads confirm
in 30 min. 90% of staff confirm in
60 min.
Declared in 52 min. 5 of 5 leads in 30
min. 19 of 25 staff (76%) in 60 min.
Partially met
2. Recover the core
system
RTO 4 h, RPO 4 h
Usable in 5 h 10 min. Data loss 3 h 05
min.
Partially met
3. Relocate to Brookland
6 workstations ready in 3 h
4 ready at 3 h, all 6 at 4 h 20 min
Not met
4. Process member
transactions
85% of 28 scripts pass
24 of 28 passed (85.7%)
Met
5. Redirect the main
number
2 h
2 h 50 min
Not met
2. Goals and scope
The test was designed to show whether the credit union can carry on teller, lending, ACH and wire work from
Brookland after losing the Main Office. Document imaging, online banking, cards and the general ledger were not
tested. The 2026 test should include imaging.
3. Planning and schedule
Planning began April 8, 2025. The plan was approved May 20 and team leads walked through it June 5. The test ran
from 08:00 to 15:40, forty minutes over schedule because of the late core recovery. Nineteen people took part,
counting Fourth Street staff and the observer.
4. What happened
Time
Event
08:00
Simulated fire. Main Office lost.
08:52
CEO declares a disaster
08:58
Staff notification sent
09:10
Core recovery starts. Transaction logs copied and applied by hand.
11:42
Main number redirected to Brookland. Vendor help desk needed, only one person had the login.
11:52
4 of 6 workstations ready
13:12
All 6 workstations ready
14:02
VP Operations signs off the core
14:05 to 15:30
Transaction scripts

--- page 2 of 2 ---
Fourth Street Cooperative Services, LLC   |   Mid-City Employees FCU 2025 Recovery Test Report   |   Confidential
Page 2
Time
Event
15:40
End of test
5. Analysis
Most of the lost time in core recovery was hand work: finding, copying and applying eleven log files in order. The
steps were right but depended on one engineer. Notification fell short because six phone numbers were wrong or old.
Relocation was slow because monitors, cables and docks were borrowed from desks around Brookland. Wire
processing stopped at the second approval because only the Payments Manager had a FedLine token with her.
The other three scripts that failed were a check hold release, a loan advance and a receipt reprint. All were setup
errors in the test environment and have been corrected.
6. Findings and recommendations
No.
Finding
Recommendation
Owner
Due
25-01
Main number took 2 h 50 min to
redirect
Give a second person the carrier login
and write down the steps
Contact Center
Supervisor
09/30/2025
25-02
Only 76% of staff confirmed in 60
minutes, contact details out of
date
Check the AlertRoster list against HR
every quarter
VP Operations
12/31/2025
25-03
Core took 5 h 10 min against a 4
h target
Move to continuous journal replication
and script the runbook
IT Manager,
Fourth Street
03/31/2026
25-04
Second wire approver had no
FedLine token at the alternate
site, so no wire could be
completed
Issue the Payments Specialist a token
and make sure it can be used from the
alternate site
Payments
Manager
10/31/2025
25-05
Workstations late, equipment not
on hand
Build six relocation kits with a checklist,
store them at Brookland, check quarterly
IT Manager
02/27/2026
7. Conclusion
The plan works on paper and people know their jobs. Speed is the problem. With the five actions above complete, the
credit union should be able to meet its recovery targets in 2026. This test supports the annual testing called for in the
NCUA guidelines at 12 CFR Part 749, Appendix B.
```

## 2026\_Recovery\_Test\_Plan\_v1.1.docx

[Open the file](inputs/2026_Recovery_Test_Plan_v1.1.docx) · Word document, 40 KB

Core recovery and branch relocation  
Mid-City Employees Federal Credit Union  
Prepared by Fourth Street Cooperative Services, LLC, Washington, DC  
Version 1.1, June 9, 2026

| **Version** | **Date**   | **Change**                                                                                                                                                        |
|-------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | 05/19/2026 | Issued for a Saturday, June 13 test                                                                                                                               |
| 1.1         | 06/09/2026 | Test moved to Saturday, July 18. The core vendor scheduled a release for June 12 to 14 and asked that no recovery work run that weekend. No change to objectives. |

Approved: Yasmin Pruitt, VP Operations (test sponsor), 06/09/2026

#### 1. Purpose

This is the credit union's annual recovery test. It is a functional test: staff do the actual recovery work, in an isolated environment, while production keeps running. It checks whether Mid-City can lose its Main Office, declare a disaster, bring its core system and document imaging back at the recovery site, and serve members from Brookland inside the recovery times the board approved in March. It also retests the five findings from June 2025.

#### 2. Scope

[TABLE]

#### 3. Objectives and success criteria

[TABLE]

#### 4. How results are measured

- Recovery time runs from the disaster declaration to the moment the business owner signs off that the system is usable. A server being up is not recovery.

- Data loss (RPO) runs back from the simulated disruption to the last transaction in the recovered data or, for systems restored from backup, to the time stamp of the restore point used.

- A workstation is ready when it is set up, on the branch network and signed on to the recovery domain.

- A script that fails and then passes on retest during the test counts as a pass, and the first failure is still written up. A script that is not run counts as not passed.

- Each objective is rated Met (all its criteria satisfied), Partially met (some satisfied) or Not met (none satisfied).

#### 5. Scenario

Early on a Saturday a water main breaks on 14th Street NW and floods the electrical vault at the Main Office. The building loses power and the server room goes down. The building engineer expects at least 72 hours before anyone can go back in. Nothing inside the Main Office can be used or retrieved. Brookland and the Sterling recovery site are unaffected.

| **Inject** | **Planned time** | **Content**                                             |
|------------|------------------|---------------------------------------------------------|
| 1          | 08:00            | Loss of Main Office (start of test, time of disruption) |
| 2          | 08:25            | Building engineer: 72 hours minimum                     |
| 3          | 10:45            | Reporter calls asking whether deposits are safe         |

#### 6. Participants

| **Role**                                         | **Who**                                                                                                          | **Where**                           |
|--------------------------------------------------|------------------------------------------------------------------------------------------------------------------|-------------------------------------|
| Exercise lead, Brookland recorder                | Vincent Morris, Fourth Street                                                                                    | Brookland                           |
| Recovery engineer, recovery site recorder        | Gabriel Bradley, Fourth Street                                                                                   | Sterling, VA                        |
| Test sponsor, business owner of core and imaging | Yasmin Pruitt, VP Operations                                                                                     | Home, then Brookland                |
| Declaring authority                              | David Ortega, CEO                                                                                                | Home, then Brookland                |
| IT recovery lead                                 | Olivia McDonald, IT Manager                                                                                      | Home, then Brookland                |
| Branch lead                                      | Andre Chapman, Branch Manager, Main Office                                                                       | Home, then Brookland                |
| Payments lead                                    | Alice Ramirez, Payments Manager                                                                                  | Home, then Brookland                |
| Phones lead                                      | Elijah Freeman, Contact Center Supervisor                                                                        | Home, then Brookland                |
| Essential staff (8)                              | Main Office head teller, two tellers, loan officer, loan processor, payments specialist, two contact center reps | Home until notified, then Brookland |
| Site host                                        | Head teller, Brookland                                                                                           | Brookland                           |
| Observer                                         | Supervisory Committee member                                                                                     | Brookland                           |
| All other staff                                  | Confirm the notification only                                                                                    | Home                                |

#### 7. Planning schedule

| **Date**   | **Milestone**                                                                                                                        |
|------------|--------------------------------------------------------------------------------------------------------------------------------------|
| 04/14/2026 | Kickoff with VP Operations and IT Manager. Reviewed 2025 findings and the new BIA.                                                   |
| 04/28/2026 | Objectives and success criteria agreed                                                                                               |
| 05/12/2026 | Scenario, injects and validation scripts drafted. Scripts increased from 28 in 2025 to 42, adding imaging, cards and general ledger. |
| 05/19/2026 | Plan v1.0 issued                                                                                                                     |
| 06/09/2026 | Plan v1.1 issued, new date                                                                                                           |
| 07/09/2026 | Walkthrough with team leads, 90 minutes, at Brookland                                                                                |
| 07/10/2026 | Staff told the date. Scenario and start time not shared outside the planning team.                                                   |
| 07/16/2026 | Go / no-go call: go                                                                                                                  |

#### 8. Planned schedule, July 18, 2026

| **Time (ET)**  | **Activity**                                                     |
|----------------|------------------------------------------------------------------|
| 07:30          | Control team in place at Brookland and Sterling                  |
| 08:00          | Start of test                                                    |
| By 08:45       | Declaration and staff notification                               |
| 09:00          | Recovery runbooks under way, essential staff moving to Brookland |
| 11:30          | Core ready for validation                                        |
| 12:00 to 14:30 | Validation scripts                                               |
| 14:30          | Imaging signed off                                               |
| 15:00          | End of test                                                      |
| 15:15          | Hot wash                                                         |
| By 17:30       | Recovery environment torn down, production check                 |

#### 9. Limits of this test

- Staff know the date, and team leads have walked through the plan. A real notification would catch some people away or asleep.

- Both offices are closed to members on Saturday, so Brookland carries no member traffic of its own.

- Production is not shut down. The loss is simulated by pausing replication to the recovery site.

- The recovery environment is under test load only.

- Wires stop at point of release.

#### 10. Report

Fourth Street will issue the test report within 30 days of the test. It covers goals, planning, scheduling, execution, results, analysis, conclusions and recommendations. Findings are numbered 26-01 onward and carry a priority:

| **Priority** | **Meaning**                                                                                  | **Fix within**              |
|--------------|----------------------------------------------------------------------------------------------|-----------------------------|
| High         | Could keep a function from being recovered within its RTO or RPO                             | 30 days of the report       |
| Medium       | Slows recovery or makes it depend on luck or one person, but the target can still be reached | 90 days of the report       |
| Low          | Housekeeping or improvement                                                                  | Before the next annual test |

## AlertRoster\_delivery\_report\_20260718.csv

[Open the file](inputs/AlertRoster_delivery_report_20260718.csv) · CSV table, 7 KB

| Alert ID | Contact ID | Position | Dept | Office | Team lead | Attempt | Channel | Sent (ET) | Status | Confirmed (ET) |
|---|---|---|---|---|---|---|---|---|---|---|
| AR-260718-01 | MC-1001 | Chief Executive Officer | Executive | Main | Y | 1 | SMS | 07/18/2026 08:46 | Confirmed | 07/18/2026 08:49 |
| AR-260718-01 | MC-1002 | VP Operations | Executive | Main | Y | 1 | SMS | 07/18/2026 08:46 | Confirmed | 07/18/2026 08:47 |
| AR-260718-01 | MC-1003 | IT Manager | IT | Main | Y | 1 | SMS | 07/18/2026 08:46 | Confirmed | 07/18/2026 08:48 |
| AR-260718-01 | MC-1004 | Branch Manager, Main Office | Branch | Main | Y | 1 | SMS | 07/18/2026 08:46 | Delivered |   |
| AR-260718-01 | MC-1004 | Branch Manager, Main Office | Branch | Main | Y | 2 | Voice - mobile | 07/18/2026 08:56 | Confirmed | 07/18/2026 08:58 |
| AR-260718-01 | MC-1005 | Payments Manager | Accounting | Main | Y | 1 | SMS | 07/18/2026 08:46 | Delivered |   |
| AR-260718-01 | MC-1005 | Payments Manager | Accounting | Main | Y | 2 | Voice - mobile | 07/18/2026 08:56 | Voicemail left |   |
| AR-260718-01 | MC-1005 | Payments Manager | Accounting | Main | Y | 3 | Email | 07/18/2026 09:06 | Confirmed | 07/18/2026 09:13 |
| AR-260718-01 | MC-1006 | Contact Center Supervisor | Contact Center | Main | Y | 1 | SMS | 07/18/2026 08:46 | Confirmed | 07/18/2026 08:51 |
| AR-260718-01 | MC-1007 | Head Teller | Branch | Main | N | 1 | SMS | 07/18/2026 08:46 | Confirmed | 07/18/2026 08:53 |
| AR-260718-01 | MC-1008 | Teller 1 | Branch | Main | N | 1 | SMS | 07/18/2026 08:46 | Confirmed | 07/18/2026 08:50 |
| AR-260718-01 | MC-1009 | Teller 2 | Branch | Main | N | 1 | SMS | 07/18/2026 08:46 | Delivered |   |
| AR-260718-01 | MC-1009 | Teller 2 | Branch | Main | N | 2 | Voice - mobile | 07/18/2026 08:56 | Confirmed | 07/18/2026 08:59 |
| AR-260718-01 | MC-1010 | Teller 3 (PT) | Branch | Main | N | 1 | SMS | 07/18/2026 08:46 | Delivered |   |
| AR-260718-01 | MC-1010 | Teller 3 (PT) | Branch | Main | N | 2 | Voice - mobile | 07/18/2026 08:56 | No answer |   |
| AR-260718-01 | MC-1010 | Teller 3 (PT) | Branch | Main | N | 3 | Email | 07/18/2026 09:06 | Delivered |   |
| AR-260718-01 | MC-1010 | Teller 3 (PT) | Branch | Main | N | 4 | Voice - home | 07/18/2026 09:16 | Skipped - no number on file |   |
| AR-260718-01 | MC-1010 | Teller 3 (PT) | Branch | Main | N | 5 | SMS | 07/18/2026 09:46 | Confirmed | 07/18/2026 10:00 |
| AR-260718-01 | MC-1011 | Loan Officer | Lending | Main | N | 1 | SMS | 07/18/2026 08:46 | Confirmed | 07/18/2026 08:52 |
| AR-260718-01 | MC-1012 | Loan Processor | Lending | Main | N | 1 | SMS | 07/18/2026 08:46 | Delivered |   |
| AR-260718-01 | MC-1012 | Loan Processor | Lending | Main | N | 2 | Voice - mobile | 07/18/2026 08:56 | Confirmed | 07/18/2026 09:05 |
| AR-260718-01 | MC-1013 | Collections Specialist | Lending | Main | N | 1 | SMS | 07/18/2026 08:46 | Delivered |   |
| AR-260718-01 | MC-1013 | Collections Specialist | Lending | Main | N | 2 | Voice - mobile | 07/18/2026 08:56 | Voicemail left |   |
| AR-260718-01 | MC-1013 | Collections Specialist | Lending | Main | N | 3 | Email | 07/18/2026 09:06 | Confirmed | 07/18/2026 09:08 |
| AR-260718-01 | MC-1014 | Payments Specialist | Accounting | Main | N | 1 | SMS | 07/18/2026 08:46 | Delivered |   |
| AR-260718-01 | MC-1014 | Payments Specialist | Accounting | Main | N | 2 | Voice - mobile | 07/18/2026 08:56 | Confirmed | 07/18/2026 08:58 |
| AR-260718-01 | MC-1015 | Staff Accountant | Accounting | Main | N | 1 | SMS | 07/18/2026 08:46 | Delivered |   |
| AR-260718-01 | MC-1015 | Staff Accountant | Accounting | Main | N | 2 | Voice - mobile | 07/18/2026 08:56 | Voicemail left |   |
| AR-260718-01 | MC-1015 | Staff Accountant | Accounting | Main | N | 3 | Email | 07/18/2026 09:06 | Delivered |   |
| AR-260718-01 | MC-1015 | Staff Accountant | Accounting | Main | N | 4 | Voice - home | 07/18/2026 09:16 | Confirmed | 07/18/2026 09:24 |
| AR-260718-01 | MC-1016 | Contact Center Rep 1 | Contact Center | Main | N | 1 | SMS | 07/18/2026 08:46 | Confirmed | 07/18/2026 08:49 |
| AR-260718-01 | MC-1017 | Contact Center Rep 2 | Contact Center | Main | N | 1 | SMS | 07/18/2026 08:46 | Confirmed | 07/18/2026 08:50 |
| AR-260718-01 | MC-1018 | Contact Center Rep 3 (PT) | Contact Center | Main | N | 1 | SMS | 07/18/2026 08:46 | Delivered |   |
| AR-260718-01 | MC-1018 | Contact Center Rep 3 (PT) | Contact Center | Main | N | 2 | Voice - mobile | 07/18/2026 08:56 | No answer |   |
| AR-260718-01 | MC-1018 | Contact Center Rep 3 (PT) | Contact Center | Main | N | 3 | Email | 07/18/2026 09:06 | Delivered |   |
| AR-260718-01 | MC-1018 | Contact Center Rep 3 (PT) | Contact Center | Main | N | 4 | Voice - home | 07/18/2026 09:16 | Confirmed | 07/18/2026 09:38 |
| AR-260718-01 | MC-1019 | Member Services Rep | Branch | Main | N | 1 | SMS | 07/18/2026 08:46 | Failed - number not in service |   |
| AR-260718-01 | MC-1019 | Member Services Rep | Branch | Main | N | 2 | Voice - mobile | 07/18/2026 08:56 | Failed - number not in service |   |
| AR-260718-01 | MC-1019 | Member Services Rep | Branch | Main | N | 3 | Email | 07/18/2026 09:06 | Delivered |   |
| AR-260718-01 | MC-1019 | Member Services Rep | Branch | Main | N | 4 | Voice - home | 07/18/2026 09:16 | Skipped - no number on file |   |
| AR-260718-01 | MC-1019 | Member Services Rep | Branch | Main | N | 5 | SMS | 07/18/2026 09:46 | Failed - number not in service |   |
| AR-260718-01 | MC-1019 | Member Services Rep | Branch | Main | N | 6 | Voice - mobile | 07/18/2026 10:16 | Failed - number not in service |   |
| AR-260718-01 | MC-1020 | HR and Office Coordinator | Executive | Main | N | 1 | SMS | 07/18/2026 08:46 | Delivered |   |
| AR-260718-01 | MC-1020 | HR and Office Coordinator | Executive | Main | N | 2 | Voice - mobile | 07/18/2026 08:56 | Voicemail left |   |
| AR-260718-01 | MC-1020 | HR and Office Coordinator | Executive | Main | N | 3 | Email | 07/18/2026 09:06 | Delivered |   |
| AR-260718-01 | MC-1020 | HR and Office Coordinator | Executive | Main | N | 4 | Voice - home | 07/18/2026 09:16 | No answer |   |
| AR-260718-01 | MC-1020 | HR and Office Coordinator | Executive | Main | N | 5 | SMS | 07/18/2026 09:46 | Delivered |   |
| AR-260718-01 | MC-1020 | HR and Office Coordinator | Executive | Main | N | 6 | Voice - mobile | 07/18/2026 10:16 | Voicemail left |   |
| AR-260718-01 | MC-1021 | Marketing Coordinator | Executive | Main | N | 1 | SMS | 07/18/2026 08:46 | Delivered |   |
| AR-260718-01 | MC-1021 | Marketing Coordinator | Executive | Main | N | 2 | Voice - mobile | 07/18/2026 08:56 | Confirmed | 07/18/2026 09:01 |
| AR-260718-01 | MC-1022 | Head Teller | Branch | Brookland | N | 1 | SMS | 07/18/2026 08:46 | Confirmed | 07/18/2026 08:47 |
| AR-260718-01 | MC-1023 | Teller 1 | Branch | Brookland | N | 1 | SMS | 07/18/2026 08:46 | Delivered |   |
| AR-260718-01 | MC-1023 | Teller 1 | Branch | Brookland | N | 2 | Voice - mobile | 07/18/2026 08:56 | Voicemail left |   |
| AR-260718-01 | MC-1023 | Teller 1 | Branch | Brookland | N | 3 | Email | 07/18/2026 09:06 | Confirmed | 07/18/2026 09:10 |
| AR-260718-01 | MC-1024 | Teller 2 (PT) | Branch | Brookland | N | 1 | SMS | 07/18/2026 08:46 | Delivered |   |
| AR-260718-01 | MC-1024 | Teller 2 (PT) | Branch | Brookland | N | 2 | Voice - mobile | 07/18/2026 08:56 | No answer |   |
| AR-260718-01 | MC-1024 | Teller 2 (PT) | Branch | Brookland | N | 3 | Email | 07/18/2026 09:06 | Delivered |   |
| AR-260718-01 | MC-1024 | Teller 2 (PT) | Branch | Brookland | N | 4 | Voice - home | 07/18/2026 09:16 | No answer |   |
| AR-260718-01 | MC-1024 | Teller 2 (PT) | Branch | Brookland | N | 5 | SMS | 07/18/2026 09:46 | Delivered |   |

… (7 more rows in the original file)

## BIA\_2026\_recovery\_objectives.pdf

[Open the file](inputs/BIA_2026_recovery_objectives.pdf) · PDF, 4 KB

```
Mid-City Employees FCU   |   BIA 2026, Section 4   |   Internal use
Page 1
Recovery objectives by business function
Extract from the 2026 Business Impact Analysis, Section 4. Mid-City Employees Federal Credit Union. Approved by the Board of Directors March 25, 2026.
RTO is the longest the function can be down, counted from the disaster declaration. RPO is the most data, measured in time, the credit union can afford to lose.
Tier 1 functions are recovered first.
Tier
Function
System
RTO
RPO
Business owner
Notes
1
Phones, main number and contact
center
Hosted phone service
2 h
n/a
Contact Center
Supervisor
Redirect to Brookland through carrier
portal
1
Share and loan accounting, teller
Core system
4 h
30 min
VP Operations
RPO cut from 4 h now that replication is
continuous
1
ATM and debit authorization
Card vendor (hosted)
4 h
n/a
Payments Manager
Vendor approves against stored
balances while core is down
1
ACH receipt, posting and returns
Core system, FedLine
6 h
30 min
Payments Manager
Depends on core. Return deadlines
drive the target.
1
Wires, outgoing and incoming
FedLine, core system
6 h
30 min
Payments Manager
Two people required for every outgoing
wire
2
Document imaging, file server
Imaging server
8 h
24 h
VP Operations
Nightly backup, 23:30. Full on Fridays.
2
Online and mobile banking
Digital banking vendor
(hosted)
8 h
1 h
IT Manager
Balances go stale while core is down
2
Email
Hosted
8 h
1 h
IT Manager
2
Loan origination
Hosted
24 h
4 h
VP Operations
2
General ledger, cash position, end of
day
Core system
24 h
30 min
Payments Manager
Cash position wanted same day
3
Payroll
Payroll service (hosted)
72 h
24 h
HR and Office
Coordinator
24 h in a pay week
3
Collections
Core system
72 h
24 h
VP Operations
3
Public website
Hosted
72 h
n/a
Marketing Coordinator
Banner message within 4 h
Profile at time of analysis: about 9,400 members, $118 million in assets, 26 staff, two offices (Main Office, 14th Street NW, and Brookland Branch, 12th Street
NE). Average weekday activity: 410 teller transactions, 5 outgoing wires, 640 ACH items, 45 documents scanned.
```

## Continuity\_action\_tracker.xlsx

[Open the file](inputs/Continuity_action_tracker.xlsx) · Excel workbook, 7 KB

**Sheet: Open and closed**

| Continuity action tracker |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Mid-City Employees FCU, Operations. Last updated 07/02/2026. |   |   |   |   |   |   |   |   |
| ID | Source | Finding | Action | Owner | Due | Status | Closed | Notes |
| 25-01 | 2025 recovery test | Main number took 2h 50m to redirect. One person had the carrier login. | Second carrier portal login, written steps at home | Contact Center Supervisor | 2025-09-30 | Closed | 2025-09-12 | Logins for Contact Center Supervisor and IT Manager |
| 25-02 | 2025 recovery test | 19 of 25 staff confirmed within 60 min. Phone numbers out of date. | Check AlertRoster against HR list every quarter | VP Operations | 2025-12-31 | Closed | 2026-01-09 | Quarterly check set up. Done 12/19 and 03/31. Next due 06/30. |
| 25-03 | 2025 recovery test | Core took 5h 10m against a 4h target. Log shipping and manual steps. | Move to continuous journal replication, script the runbook | IT Manager / Fourth Street | 2026-03-31 | Closed | 2026-03-17 | Replication live 03/09, DR-01 rewritten |
| 25-04 | 2025 recovery test | Second wire approver had no FedLine token at the alternate site. Wire not completed. | Get the Payments Specialist a token, usable from the alternate site | Payments Manager | 2025-10-31 | Closed | 2025-10-22 | Token issued 10/22 |
| 25-05 | 2025 recovery test | 4 of 6 relocation workstations ready inside 3h. Equipment had to be hunted down. | Build six kits with a checklist, keep at Brookland, check quarterly | IT Manager | 2026-02-27 | Closed | 2026-02-12 | Six kits built, checklist signed 02/12 |
| SC-25-02 | Supervisory Committee | BIA older than 24 months | Refresh BIA, take to board | VP Operations | 2026-03-31 | Closed | 2026-03-25 | Board approved 03/25 |
| SC-25-04 | Supervisory Committee | No current SOC report on file for card vendor | Request and review | Payments Manager | 2025-11-30 | Closed | 2025-12-04 |   |
| OPS-26-01 | Operations | Generator service contract at Main expires | Renew | VP Operations | 2026-09-30 | Open |   | Two quotes in |
| OPS-26-02 | Operations | Pandemic annex still lists old cleaning vendor | Update annex | VP Operations | 2026-10-30 | Open |   |   |

## Exercise\_log\_2026-07-18.xlsx

[Open the file](inputs/Exercise_log_2026-07-18.xlsx) · Excel workbook, 12 KB

**Sheet: Brookland**

| Exercise log: Brookland Branch |   |   |
|---|---|---|
| Mid-City Employees FCU, 2026 recovery test, Sat 07/18/2026. Kept by V. Morris. All times ET. |   |   |
| Time | From | What happened |
| 07:30 | Control | Control team in at Brookland (VM, Brookland head teller, Supervisory Committee observer). Training room + teller line open. Both offices closed to members Saturdays so we have the floor. |
| 07:45 | Control | Bridge line tested. Leads starting from home per plan, essential staff on standby at home. Clock check with GB in Sterling, same to the minute. |
| 08:00 | Inject 1 | STARTEX. Called VP Ops: water main break on 14th St, electrical vault flooded, Main Office dark, server room down. = time of disruption |
| 08:07 | VP Ops | VP Ops calls IT Mgr, then CEO. Has the plan binder at home. |
| 08:25 | Inject 2 | Building engineer says 72 hrs minimum before anyone gets back in. Nobody enters Main Office for rest of exercise. |
| 08:32 | CEO | CEO, VP Ops, IT Mgr on bridge. Walk through declaration checklist (plan tab 3). |
| 08:40 | CEO | CEO DECLARES. Recovery site activated, Brookland named as alternate location. Told GB right away. |
| 08:46 | VP Ops | AlertRoster message launched to all staff. Text: "Mid-City EFCU EMERGENCY EXERCISE. Main Office is closed. Reply 1 to confirm. Essential staff report now." |
| 08:50 | Contact Ctr | Contact Ctr Supervisor into carrier portal from home with own login (last year only one person had it). |
| 09:05 | Control | Relocation kits 1-6 out of the storage closet. Brookland head teller + VM unpacking. |
| 09:12 | Control | Kit 6: no power adapter, no network cable. Kits 1-5 complete. Checklist taped in the lid last signed 02/12. |
| 09:28 | Contact Ctr | Main number now landing at Brookland. Contact Ctr Supervisor called it twice from a cell to confirm. |
| 09:31 | Check-in | First essential staff in (contact ctr rep). See Sign-in tab for the rest. |
| 09:43 | IT | IT Mgr on site, starts on workstation setup. GB called re: imaging backup, she had not seen any failure alert. |
| 09:52 | Contact Ctr | Test calls started, 10 total, results in the validation workbook. |
| 10:06 | Contact Ctr | Test call 8 (Spanish option) went to a Main Office extension, rang out and dropped. |
| 10:17 | Check-in | Payments Specialist in. Drove to Main Office first, message did not say where to report. |
| 10:22 | Check-in | Loan Processor in, same story. That is all 8 essential staff. |
| 10:30 | Control | AlertRoster dashboard shows 24 of 26 confirmed. No more coming in. |
| 10:36 | IT | Core sign-on page will not load from any workstation here. Certificate error. Called GB. |
| 10:45 | Inject 3 | TV reporter calls: are members' deposits safe, when do you open? |
| 10:48 | IT | 4 of 6 relocation workstations ready (set up, on branch network, signed on to recovery domain). |
| 11:02 | CEO | CEO reads holding statement back to "reporter" from the plan template, changed two lines. Smooth. |
| 11:07 | Control | Pulled off the floor to approve GB's certificate request, I'm the only registered approver. Took a couple of minutes once I saw the email. VM |
| 11:14 | Contact Ctr | Spanish option re-pointed to Brookland queue, retest OK. |
| 11:22 | IT | 5th workstation ready. Bad wall jack, moved to the other drop. |
| 11:34 | IT | Core sign-on page loads at Brookland. |
| 11:41 | Validation | IT Mgr + Main Branch Mgr begin sign-off scripts (MA-01 to MA-03, TL-01). |
| 12:05 | VP Ops | VP OPS SIGNS OFF CORE. Teller line can work. |
| 12:10 | Control | Lunch in shifts. Rest of validation scripts start. |
| 12:30 | IT | 6th workstation ready. Power adapter borrowed off the training room laptop. |
| 12:34 | Validation | Receipts and official checks will not print from the relocation workstations, still mapped to Main Office printers. IT Mgr remapping by hand. |
| 13:05 | Payments | ACH file posted and balanced to settlement total. Payments Mgr signs off ACH. |
| 13:24 | Payments | Outgoing wire entered by Payments Mgr, OFAC check clear. Going to point of release only, nothing is sent. |
| 13:31 | Payments | Second approver (Payments Specialist) cannot sign on to FedLine. Her token is in the Main Office safe. |
| 13:47 | Payments | Tried again on the other PC in case. No token, no sign-on. Payments Mgr has the only token outside Main Office and cannot approve her own wire. |
| 13:54 | Payments | Fallback is phoning wires to the corporate credit union. Procedure is in the binder but nobody has the current callback PIN. Talked through it, did not test it. |
| 14:05 | Validation | Imaging opens at Brookland. Loan Officer pulling files. |
| 14:20 | VP Ops | VP OPS SIGNS OFF IMAGING, noting that Friday's scans are not in it. |
| 14:48 | Validation | LN-06 (loan doc package) not going to happen, forms printer still not mapped and we are out of time. |
| 15:10 | Control | ENDEX called. Plan said 15:00. |
| 15:20 | Control | Hot wash, training room. GB on the phone. |
| 16:05 | Control | Hot wash done. Thanked everyone, pizza money owed to Brookland head teller. |
| 17:10 | IT | IT Mgr checks production from home: no test items posted, replication current. Exercise closed. |

**Sheet: Recovery site**

| Exercise log: recovery suite, Sterling VA |   |
|---|---|
| Mid-City Employees FCU, 2026 recovery test, Sat 07/18/2026. Kept by G. Bradley. All times ET. |   |
| Time | What happened |
| 07:15 | On site, Sterling suite open. Power, cooling, circuits green. |
| 07:40 | Isolated test network up. Confirmed no route to production. Screenshot saved. |
| 08:00 | VM calls STARTEX. Replication from Main Office paused to simulate the loss. |
| 08:12 | Recovery hosts healthy. Standing by for declaration. |
| 08:40 | VM relays declaration. |
| 08:44 | Runbook DR-01 (core) started. |
| 08:52 | Core replica mounted, journal replay running. |
| 09:20 | Journal replay done. Last transaction in the recovered data = 07/18 07:46:22, an ATM withdrawal. |
| 09:24 | Runbook DR-02 (file/imaging) started alongside. Looking at backup catalog. |
| 09:33 | Newest good restore point is Thu 07/16 23:30. Fri 07/17 23:30 job = FAILED, repository volume full. Fri 07/10 failed the same way. Friday is the weekly full, needs a lot more room than the nightlies. |
| 09:38 | Core database consistency check started. |
| 09:41 | Called IT Mgr about the backup. Failure emails go to the old systems administrator's mailbox, he left in January. |
| 09:50 | Agreed with VM: go with Thursday's restore point, note it. |
| 09:55 | Imaging restore started, 1.4 TB. |
| 10:18 | Consistency check clean, core database online. Took 40 min, runbook says allow 15. |
| 10:31 | Core application services up. Sign-on page good from the local console. |
| 10:36 | Brookland gets a certificate error on the sign-on page. |
| 10:44 | Found it. Certificate on our recovery gateway expired 06/30/2026. Not in our monthly readiness check and not in DR-01. This one is ours, not the credit union's. |
| 10:52 | Renewal request in. Needs approval from the registered contact, which is only VM, and he is running the exercise. |
| 11:09 | Approved. |
| 11:27 | New certificate issued and installed on gateway. |
| 11:34 | Brookland confirms sign-on page loads. |
| 11:36 | Core handed to IT Mgr for validation. |
| 12:05 | VM relays core sign-off. |
| 12:51 | Return file path and end-of-day batch path in core both still point at the Main Office file share. Changed to recovery share. Not in DR-01. |
| 12:58 | Card vendor does not have our recovery site address on its allow list. Emailed their weekend desk. |
| 13:31 | Imaging restore complete. |
| 13:36 | Card vendor added the address. CD-02 can be rerun. |
| 13:40 | Imaging services started. |
| 13:52 | Index check clean. Newest document is Thu 07/16. Friday's batch report shows 61 documents scanned 07/17, none are here. |
| 14:20 | VM relays imaging sign-off. |
| 15:10 | ENDEX. |
| 16:45 | Recovery environment torn down, test data wiped. |
| 16:52 | Replication from Main Office resumed, caught up 16:58. |

**Sheet: Sign-in**

| Sign-in sheet, 07/18/2026 |   |   |   |
|---|---|---|---|
| Arrival at Brookland unless noted. Typed up from the paper sheet. |   |   |   |
| In | Name / position | Title / dept | Role in test |
| 07:30 | Vincent Morris | Fourth Street, exercise lead | Control |
| 07:30 | Head Teller, Brookland | Mid-City EFCU | Control / site host |
| 07:30 | Supervisory Committee member | Mid-City EFCU | Observer |
| 09:22 | Yasmin Pruitt | VP Operations | Team lead |
| 09:31 | Contact Center Rep 1 | Contact Center | Essential staff |
| 09:34 | Andre Chapman | Branch Manager, Main Office | Team lead |
| 09:35 | Contact Center Rep 2 | Contact Center | Essential staff |
| 09:36 | David Ortega | Chief Executive Officer | Team lead |
| 09:41 | Elijah Freeman | Contact Center Supervisor | Team lead |
| 09:42 | Teller 1, Main Office | Branch | Essential staff |
| 09:43 | Olivia McDonald | IT Manager | Team lead |
| 09:44 | Head Teller, Main Office | Branch | Essential staff |
| 09:47 | Alice Ramirez | Payments Manager | Team lead |
| 09:50 | Loan Officer, Main Office | Lending | Essential staff |
| 09:58 | Teller 2, Main Office | Branch | Essential staff |
| 10:17 | Payments Specialist | Accounting | Essential staff |
| 10:22 | Loan Processor | Lending | Essential staff |
| 07:15 | Gabriel Bradley | Fourth Street, infrastructure engineer | Sterling recovery suite |

## Hot\_wash\_notes\_2026-07-18.docx

[Open the file](inputs/Hot_wash_notes_2026-07-18.docx) · Word document, 38 KB

#### Hot wash notes, Mid-City EFCU recovery test

Sat 07/18/2026, 15:20 to 16:05, Brookland training room, GB on the phone from Sterling. Everyone on the sign-in sheet stayed. My typing, lightly cleaned up. VM

##### What went well

- CEO: declaration was easy, checklist told him exactly what to ask. Did not need the binder walkthrough twice like last year.

- Contact Ctr Supervisor: phones were painless with his own login. Night and day from 2025.

- IT Mgr: replication did what we paid for. GB agrees, data was there within minutes of starting.

- Main Branch Mgr: once the core was up, tellers just worked. Felt like a normal Monday.

- Observer: liked the holding statement. Asked who the backup spokesperson is. CEO says VP Ops, plan does not say so in writing.

##### Notification

- Payments Specialist and Loan Processor both drove to the Main Office. Message said report now, did not say where.

- VP Ops: the template in AlertRoster has no location line. Easy fix.

- Member Services Rep at Main never reached. Branch Mgr says she changed her cell in April.

- HR and Office Coordinator never reached. She has been on leave since mid-June and is still set as active.

- VP Ops: the June 30 roster check did not happen, HR Coordinator is the one who does it and she was out.

- Two part-timers were slow, both said they do not look at texts from numbers they do not know.

##### Core

- GB: lost about an hour to our expired gateway certificate. We own that. Wants it on the monthly readiness check and expiry dates in DR-01. Also wants a second person registered to approve, right now it is only VM.

- GB: consistency check took 40 minutes. Database has grown about 30% since the runbook number was set. Not a problem, just change the number.

- IT Mgr: if this had been a weekday morning we would have had a lobby full of people for that hour. Does the plan say what tellers do before the core is back? Branch Mgr: there is an offline teller procedure, nobody has practiced it since 2023.

##### Imaging

- IT Mgr did not know the Friday backups were failing. Alerts still go to the old sysadmin's mailbox. That mailbox is not forwarded.

- GB: repository is full because the Friday full backup outgrew it. Needs more space or shorter retention, and alerts to a live address, copy to us.

- Loan Officer: Friday is the busiest scan day. Some of the paper gets shredded the next week. 61 docs from this Friday would have to be rescanned, and the paper was in Main.

##### Payments

- Payments Mgr: ACH could not have gone better.

- Payments Specialist: has had her token since October but it lives in the Main Office safe because she was told not to take it home. Payments Mgr: that was about the audit rule on unattended tokens, nobody thought about this.

- Options raised: lockbox at Brookland, or a second token kept there.

- Nobody has the current callback PIN for phoning wires to the corporate. It was changed last fall. Payments Mgr can get it.

- CEO: so if this were real, no wires at all? Payments Mgr: not until somebody could get a second token, right.

##### Brookland setup

- Kit 6 was short an adapter and a cable. IT Mgr thinks they were borrowed for the new hire in the spring. Kits have not been checked since February.

- Printers, the ACH return path and the end-of-day batch path all still pointed at Main. GB fixed the paths, IT Mgr did the printers by hand. Should be in the runbook, or done by a script.

- Forms printer never did get mapped, so no loan package.

- One dead wall jack in the training room (the one by the window).

- Spanish menu option was missed when the redirect steps were written. Fixed on the spot, steps need updating.

##### Feedback cards

14 cards back (6 team leads, 8 essential staff). Average score, 1 = disagree, 5 = agree. The 2025 averages are from 11 cards.

| **Statement**                                           | **2026** | **2025** |
|---------------------------------------------------------|----------|----------|
| I knew what my role was                                 | 4.3      | 3.7      |
| The instructions I got when the test started were clear | 2.9      | 3.1      |
| The recovery procedures were easy to follow             | 3.6      | 2.8      |
| The test was a good use of my time                      | 4.1      | 4.0      |

## Validation\_results\_2026-07-18.xlsx

[Open the file](inputs/Validation_results_2026-07-18.xlsx) · Excel workbook, 10 KB

**Sheet: Scripts**

| Validation scripts and results |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 2026 recovery test, 07/18/2026. Run from Brookland against the recovery environment (test data, isolated from production). |   |   |   |   |   |   |   |   |   |
| Critical = must work for the credit union to open its doors or meet a settlement deadline. Times are when the script finished. |   |   |   |   |   |   |   |   |   |
| Script | Area | What was tested | Critical? | Run by | 1st run | Result | Retest | Retest result | Notes |
| TL-01 | Teller | Sign on as teller and open a drawer | Y | Main Office Branch Manager | 11:58 | Pass |   |   |   |
| TL-02 | Teller | Cash deposit | Y | Teller 1 (Main) | 12:12 | Pass |   |   |   |
| TL-03 | Teller | Cash withdrawal | Y | Teller 1 (Main) | 12:14 | Pass |   |   |   |
| TL-04 | Teller | Check deposit with hold | Y | Teller 2 (Main) | 12:15 | Pass |   |   |   |
| TL-05 | Teller | Transfer between shares | Y | Teller 2 (Main) | 12:18 | Pass |   |   |   |
| TL-06 | Teller | Loan payment at the window | Y | Teller 1 (Main) | 12:20 | Pass |   |   |   |
| TL-07 | Teller | Print a member receipt | N | Teller 1 (Main) | 12:34 | Fail | 13:12 | Pass | Workstations mapped to Main Office receipt printers. Remapped by hand. |
| TL-08 | Teller | Issue and print an official check | N | Head Teller (Main) | 12:36 | Fail | 13:18 | Pass | Same printer mapping problem |
| TL-09 | Teller | Transfer cash, drawer to vault | N | Head Teller (Main) | 12:52 | Pass |   |   |   |
| TL-10 | Teller | Reverse a same-day transaction | N | Teller 2 (Main) | 12:55 | Pass |   |   |   |
| TL-11 | Teller | Supervisor override on a hold | N | Main Office Branch Manager | 12:57 | Pass |   |   |   |
| TL-12 | Teller | Close and balance a drawer | Y | Teller 2 (Main) | 14:31 | Pass |   |   |   |
| MA-01 | Member accounts | Look up a member by account number, name and last four of SSN | Y | IT Manager | 11:41 | Pass |   |   |   |
| MA-02 | Member accounts | Compare 25 sample account balances to the 07:45 production balance report | Y | IT Manager | 11:49 | Pass |   |   | 25 of 25 agree |
| MA-03 | Member accounts | Display 90 days of history on five sample accounts | N | Main Office Branch Manager | 11:54 | Pass |   |   |   |
| MA-04 | Member accounts | Change a member address and phone number | N | Teller 1 (Main) | 12:22 | Pass |   |   |   |
| MA-05 | Member accounts | Open a new share account with a joint owner | N | Head Teller (Main) | 12:41 | Pass |   |   |   |
| MA-06 | Member accounts | Place and release a hold on an account | Y | Head Teller (Main) | 12:47 | Pass |   |   |   |
| LN-01 | Lending / imaging | Loan payoff quote | N | Loan Officer | 12:25 | Pass |   |   |   |
| LN-02 | Lending / imaging | Disburse an approved consumer loan to a share account | N | Loan Officer | 12:44 | Pass |   |   |   |
| LN-03 | Lending / imaging | Open a closed loan file in imaging | N | Loan Officer | 14:08 | Pass |   |   | File from June |
| LN-04 | Lending / imaging | Open a signature card in imaging | N | Loan Processor | 14:11 | Pass |   |   |   |
| LN-05 | Lending / imaging | Scan and index a new document | N | Loan Processor | 14:17 | Pass |   |   |   |
| LN-06 | Lending / imaging | Print a full loan document package on the forms printer | N | Loan Processor |   | Not run |   |   | Forms printer not mapped, out of time |
| LN-07 | Lending / imaging | Display collateral and insurance record on a vehicle loan | N | Loan Officer | 12:49 | Pass |   |   |   |
| AC-01 | ACH | Load the incoming ACH file (copy of 07/17 file) | Y | Payments Manager | 12:19 | Pass |   |   |   |
| AC-02 | ACH | Post the file and review the exception list | Y | Payments Manager | 12:31 | Pass |   |   | 14 exceptions, same as production on 07/17 |
| AC-03 | ACH | Build the ACH return file | N | Payments Specialist | 12:40 | Fail | 12:59 | Pass | Return file path pointed at Main Office file share |
| AC-04 | ACH | Build an ACH origination file (sponsor payroll) | Y | Payments Specialist | 12:46 | Pass |   |   |   |
| AC-05 | ACH | Balance posted items to the settlement total | Y | Payments Manager | 13:05 | Pass |   |   | Balanced to the penny |
| WR-01 | Wires | Enter an outgoing wire | Y | Payments Manager | 13:21 | Pass |   |   |   |
| WR-02 | Wires | OFAC check on the beneficiary | Y | Payments Manager | 13:24 | Pass |   |   |   |
| WR-03 | Wires | Second person signs on and approves, to point of release | Y | Payments Specialist | 13:31 | Fail | 13:47 | Fail | No FedLine token at Brookland, it is in the Main Office safe |
| WR-04 | Wires | Post an incoming wire credit to a member account | N | Payments Manager | 13:40 | Pass |   |   |   |
| CD-01 | Cards | Block a lost debit card | Y | Contact Center Rep 1 | 12:28 | Pass |   |   |   |
| CD-02 | Cards | Order a replacement debit card | N | Contact Center Rep 2 | 12:54 | Fail | 13:43 | Pass | Card vendor had to add recovery site address to its allow list |
| CD-03 | Cards | Post the ATM and debit settlement file | N | Payments Manager | 13:50 | Pass |   |   |   |
| GL-01 | General ledger | GL account inquiry | N | Payments Manager | 13:14 | Pass |   |   |   |
| GL-02 | General ledger | Post a manual journal entry | N | Payments Specialist | 13:16 | Pass |   |   |   |
| GL-03 | General ledger | Run the daily cash position report | Y | Payments Manager | 13:57 | Pass |   |   |   |
| GL-04 | General ledger | Run the end-of-day batch | Y | IT Manager | 12:43 | Fail | 14:36 | Pass | Batch path pointed at Main Office file share. Reran after the last drawer was balanced. |
| GL-05 | General ledger | Run the daily exception reports | N | IT Manager | 14:44 | Pass |   |   |   |

**Sheet: Phone test calls**

| Phone redirect test calls |   |   |   |   |   |
|---|---|---|---|---|---|
| Placed to the main number by V. Morris from a cell phone, 07/18/2026. First result recorded. |   |   |   |   |   |
| Call | Time | Menu choice | Answered by a person? | Seconds to answer | Notes |
| 1 | 09:52 | Option 1, accounts | Y | 14 |   |
| 2 | 09:54 | Option 1, accounts | Y | 11 |   |
| 3 | 09:55 | Option 3, loans | Y | 22 |   |
| 4 | 09:57 | Option 4, lost card | Y | 9 |   |
| 5 | 09:59 | No option pressed, waits for operator | Y | 41 |   |
| 6 | 10:01 | Option 1, two calls at once (A) | Y | 18 | same time as call 7 |
| 7 | 10:01 | Option 1, two calls at once (B) | Y | 37 | same time as call 6 |
| 8 | 10:06 | Option 2, Spanish | N |   | Went to Main Office extension, dropped. Re-pointed, retest 11:14 OK. |
| 9 | 10:08 | Option 3, loans | Y | 19 |   |
| 10 | 10:10 | Option 4, lost card | Y | 12 |   |
