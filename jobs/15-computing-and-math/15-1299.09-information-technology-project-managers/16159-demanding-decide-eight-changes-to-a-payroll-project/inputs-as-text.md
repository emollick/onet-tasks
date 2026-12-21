# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_Project\_Plan\_v2.1.docx

[Open the file](inputs/01_Project_Plan_v2.1.docx) · Word document, 41 KB

**CarePay Replacement Project**

Project plan, version 2.1. Issued December 5, 2025 by Jesse Bailey, IT Project Manager. Approved by Christine Vargas, Executive Director.

#### 1. Why we are doing this

Kaw Bend is the financial management services provider for about 940 people in Kansas who direct their own in-home care under Medicaid waiver programs. We pay their workers, about 1,140 people each pay period, withhold and deposit the taxes, and bill the programs for the visits. We have 31 staff. Three of them run payroll.

CareTime 6, our payroll system since 2011, is at the end of its life. Dunmore Data Services will sell fixes for it but no new releases. CarePay 8, from Osage Ridge Software of Lawrence (ORS), replaces it.

#### 2. Scope

##### In scope

- Worker, participant and program records, with balances, moved from CareTime 6 to CarePay.

- Import of electronic visit verification (EVV) visits from the state aggregator, Plains Visit Exchange (PVX).

- Pay rules and rates for three waiver programs, including overtime and shared workers.

- Federal and Kansas tax withholding and deposits, garnishments and child support, year-end forms.

- ACH origination file to Shunga Valley Bank.

- GL export to accounting. It replaces the payroll journal that Finance keys from the payroll register after each check date, about 40 lines.

##### Out of scope

- Any worker or participant self-service portal.

- Program billing. Claims continue from the billing system, which takes paid visits from the payroll register in either system.

- Changes to the chart of accounts (CR-003, declined).

#### 3. How the work is organized

Work runs in five stages: plan, core setup, build and convert, test and parallel, cut over and close. Stages 1 and 2 are finished. Mock conversion 1 finished on January 7. The task-level schedule is in the schedule workbook, and that workbook governs if a date here differs from it.

| **Milestone**                            | **Baseline date**            | **Accepted by**           |
|------------------------------------------|------------------------------|---------------------------|
| Build and conversion complete, UAT entry | Fri 2/13/2026 (start of day) | Jesse Bailey              |
| UAT sign-off                             | Fri 2/27/2026                | Kayla Hill                |
| Parallel 1 run starts                    | Mon 3/9/2026                 | Kayla Hill                |
| Parallel 2 reconciled                    | Wed 4/1/2026                 | Kayla Hill, Earl Reynolds |
| Go/no-go                                 | Thu 4/2/2026                 | Christine Vargas          |
| First live check date (pay period 8)     | Fri 4/10/2026                | Board                     |
| CareTime 6 shut down                     | Thu 4/30/2026                | Christine Vargas          |

#### 4. People

| **Who**                                                  | **Part in the project**                                                                                                     | **Limits**                                                     |
|----------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|
| Christine Vargas, Executive Director                     | Sponsor. Decides changes up to the limits in section 10.                                                                    |                                                                |
| Jesse Bailey, IT Project Manager                         | Runs the project.                                                                                                           |                                                                |
| Miguel Patterson, Systems Analyst                        | All Kaw Bend-side interfaces, conversion and technical setup. He is the only person here who knows the CareTime 6 database. | Works one task at a time. Task durations are his working days. |
| Kayla Hill, Payroll Manager, and two payroll specialists | Pay rules review, UAT, parallels, live runs.                                                                                | Not available until W-2s are out. Planned from Tue 2/3/2026.   |
| Earl Reynolds, Finance Director                          | Bank file, GL, budget.                                                                                                      | Part time                                                      |
| Alexander Martin, Compliance and Privacy Officer         | Access roles, privacy, security review.                                                                                     | Part time                                                      |
| Minh Watkins, Participant Services Manager               | Staff and worker communication, training.                                                                                   | Half time                                                      |
| Stephen Morales, ORS Implementation Manager              | Vendor lead. ORS does configuration and the CarePay side of loads.                                                          | Per agreement                                                  |

During UAT, both parallels, cutover and hypercare Miguel works full time on defects and reconciliation and cannot take build tasks. Between those blocks he is free.

#### 5. Conversion

Worker balances move in three loads. Mock conversion 1 used masked data and tested the mapping. Mock conversion 2 loads the full production extract, unmasked, into the test tenant, because pay rules and tax results cannot be checked on masked records. UAT uses that load. The final load, on April 2 and 3, carries worker, participant, program, garnishment, bank and balance records as of the last CareTime 6 payroll.

Ten balances are converted for each worker: four quarter-to-date (gross, federal taxable, Social Security wages, state taxable), five year-to-date (gross, federal taxable, Social Security wages, federal unemployment wages, state unemployment wages) and PTO hours.

Mock conversion 2 passes when no more than 2.0% of the balances checked are in exception, and when no year-to-date exception is left without a corrected reload.

#### 6. Testing

##### User acceptance testing

Two rounds of five working days. Round 1 works through all scripts. Round 2 retests every fix and reruns the scripts that touch it. Both rounds are run by the payroll team. UAT is signed off by Kayla Hill when no severity 1 or 2 defect is open.

##### Parallel payrolls

Two consecutive live pay periods are run in CarePay in the same days they are run in CareTime 6, from the same visit file, and compared worker by worker. Historical periods do not count, because the point is to prove the team can do the run in the three days it has. A parallel passes when net pay agrees to within \$1.00 for 99.5% of workers and every remaining difference is explained. Parallel 2 follows the fixes from Parallel 1. The board made two passed parallels a condition of approval, and they are the acceptance test in the services agreement.

#### 7. Cutover and fallback

Go/no-go is at 8:30 a.m. on April 2. If the answer is go, the final load runs on April 2 and 3 and pay period 8 is run in CarePay on April 6 to 8.

If the answer is no-go, or the load fails, pay period 8 is run from CareTime 6 in the usual way. The PVX visit file loads to CareTime 6 exactly as it does today, so no separate preparation is planned. The same fallback applies if the live run fails before ACH release at noon on April 8.

CareTime 6 stays licensed until the second live check date has been paid from CarePay. Its current term covers that on the baseline dates.

#### 8. Schedule rules

- Durations are working days. Office closures are in the Calendar sheet of the schedule workbook.

- A parallel or live run can only start on the Monday after its pay period closes.

- UAT starts when every build task and the UAT scripts are finished. It is not started in pieces, because Miguel cannot build and fix at the same time.

- No weekend build work. We tried it in November and paid for it in rework.

#### 9. Budget

The board approved \$263,000 on August 27, 2025: \$235,000 for planned lines and \$28,000 contingency. Current figures are in the budget workbook. Staff time is not charged to the project.

#### 10. Changing this plan

Anyone can raise a change request. The project manager reviews it against scope, schedule, cost and risk and recommends approve, approve with changes, defer or decline.

| **Who decides**    | **What**                                                                                                                                                          |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Project Manager    | No cost and no effect on any milestone.                                                                                                                           |
| Executive Director | Anything payable from the contingency balance that keeps the first live check date and both parallels.                                                            |
| Board of Directors | Anything that moves the first live check date, removes a parallel, or costs more than the contingency balance. Next regular meeting: Wednesday, January 28, 2026. |

An approved change updates the schedule, the budget and the change log together. The earlier baseline dates stay visible beside the new ones. The plan is then reissued under the next version number.

#### 11. Version history

| **Version** | **Date**  | **Change**                                                        |
|-------------|-----------|-------------------------------------------------------------------|
| 1.0         | 8/20/2025 | Draft for board                                                   |
| 2.0         | 10/3/2025 | Baseline after agreement signed                                   |
| 2.1         | 12/5/2025 | CR-002, CR-004, CR-006, CR-008, CR-009 included. No date changes. |

## 02\_Schedule\_v2.1\_2026-01-09.xlsx

[Open the file](inputs/02_Schedule_v2.1_2026-01-09.xlsx) · Excel workbook, 10 KB

**Sheet: Schedule**

| CarePay Replacement Project: baseline schedule v2.1 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Status date Fri 1/9/2026. Durations in working days. "(MP)" after a predecessor means the link exists because Miguel does both tasks, not because one needs the other. |   |   |   |   |   |   |   |   |
| ID | Task | Duration | Predecessors | Resource | Start | Finish | % done | Notes |
| 1 | Initiate and plan | 45 |   |   | 2025-08-04 | 2025-10-03 | 100 |   |
| 1.1 | Charter approved by board | 0 |   | CV | 2025-08-27 | 2025-08-27 | 100 | Board minutes 8/27/25 |
| 1.2 | Services agreement signed with ORS | 0 | 1.1 | CV | 2025-09-19 | 2025-09-19 | 100 |   |
| 1.3 | Project plan v2.0 baselined | 0 | 1.2 | JB | 2025-10-03 | 2025-10-03 | 100 | v2.1 issued 12/5/25 after CR-009 |
| 2 | Core setup | 53 |   |   | 2025-10-06 | 2025-12-19 | 100 |   |
| 2.1 | CarePay tenant build | 10 | 1.3 | ORS | 2025-10-06 | 2025-10-17 | 100 | Production and test tenants |
| 2.2 | Program, participant and worker record layouts | 15 | 2.1 | ORS, MP | 2025-10-20 | 2025-11-07 | 100 |   |
| 2.3 | Role and permission design | 10 | 2.1 | AM, JB | 2025-10-20 | 2025-10-31 | 100 |   |
| 2.4 | Field mapping CareTime 6 to CarePay | 18 | 2.2 | MP | 2025-11-10 | 2025-12-05 | 100 | 212 fields. CR-004 added PTO accruals |
| 2.5 | Extract scripts and masking routine | 10 | 2.4 | MP | 2025-12-08 | 2025-12-19 | 100 |   |
| 3 | Build and convert | 36 |   |   | 2025-12-22 | 2026-02-12 | 0 |   |
| 3.1 | Mock conversion 1 (masked data) | 11 | 2.5 | MP, ORS | 2025-12-22 | 2026-01-07 | 100 | Results issued 1/8/26 |
| 3.2 | Pay rules and program rates configuration | 15 | 2.2 | ORS | 2026-01-12 | 2026-02-02 | 0 |   |
| 3.3 | EVV visit import, layout v2.3 | 5 | 3.1 | MP | 2026-01-12 | 2026-01-16 | 0 |   |
| 3.4 | GL export to accounting | 3 | 3.3 (MP) | MP | 2026-01-20 | 2026-01-22 | 0 |   |
| 3.5 | Tax withholding and deposit setup | 3 | 3.4 (MP) | MP | 2026-01-23 | 2026-01-27 | 0 | Federal and Kansas. Tax codes must exist before balances load |
| 3.6 | Mock conversion 2 (full extract, unmasked) | 5 | 3.5 | MP, ORS | 2026-01-28 | 2026-02-03 | 0 | Live names, SSNs, program IDs. Loaded data is used for UAT |
| 3.7 | Year-end forms setup (W-2/W-3) and history load | 4 | 3.6 | MP | 2026-02-04 | 2026-02-09 | 0 |   |
| 3.8 | Garnishment and child support remittance | 3 | 3.6; 3.7 (MP) | MP | 2026-02-10 | 2026-02-12 | 0 | 43 workers under orders. Orders attach to converted worker records |
| 3.9 | ACH origination file, Shunga Valley Bank | 4 | 3.2 | ER, ORS | 2026-02-03 | 2026-02-06 | 0 | Bank test file returned 12/17/25, no errors; final settings only |
| 3.10 | Pay rules review | 3 | 3.2 | KH team | 2026-02-03 | 2026-02-05 | 0 | Payroll team not available before Tue 2/3 |
| 3.11 | UAT scripts | 5 | 3.10 | KH team | 2026-02-06 | 2026-02-12 | 0 |   |
| 3.12 | Training guides | 10 | 3.2 | MW | 2026-02-03 | 2026-02-17 | 0 |   |
| 4 | Test and parallel | 33 |   |   | 2026-02-13 | 2026-04-01 | 0 |   |
| 4.1 | UAT round 1 | 5 | 3.3-3.9; 3.11 | KH team, MP | 2026-02-13 | 2026-02-20 | 0 | MP full time on defects |
| 4.2 | UAT round 2 | 5 | 4.1 | KH team, MP | 2026-02-23 | 2026-02-27 | 0 | MP full time on defects |
| 4.3 | UAT sign-off | 0 | 4.2 | KH | 2026-02-27 | 2026-02-27 | 0 | Milestone |
| 4.4 | Staff training | 4 | 4.3; 3.12 | MW | 2026-03-02 | 2026-03-05 | 0 | Participant Services and front desk |
| 4.5 | Parallel 1: run pay period 6 | 3 | 4.3 | KH team, MP, ORS | 2026-03-09 | 2026-03-11 | 0 | Start no earlier than Mon 3/9 (period closes Sat 3/7) |
| 4.6 | Parallel 1: reconcile and fix | 5 | 4.5 | KH team, MP | 2026-03-12 | 2026-03-18 | 0 |   |
| 4.7 | Parallel 2: run pay period 7 | 3 | 4.6 | KH team, MP, ORS | 2026-03-23 | 2026-03-25 | 0 | Start no earlier than Mon 3/23 (period closes Sat 3/21) |
| 4.8 | Parallel 2: reconcile and fix | 5 | 4.7 | KH team, MP | 2026-03-26 | 2026-04-01 | 0 |   |
| 5 | Cut over and close | 27 |   |   | 2026-04-02 | 2026-05-08 | 0 |   |
| 5.1 | Go/no-go | 0 | 4.8 | CV, KH, ER | 2026-04-02 | 2026-04-02 | 0 | Milestone, 8:30 a.m. |
| 5.2 | Final conversion load | 2 | 5.1 | MP, ORS | 2026-04-02 | 2026-04-03 | 0 |   |
| 5.3 | First live payroll run, pay period 8 | 3 | 5.2 | KH team, MP, ORS | 2026-04-06 | 2026-04-08 | 0 | ACH released Wed 4/8 |
| 5.4 | First live check date | 0 | 5.3 |   | 2026-04-10 | 2026-04-10 | 0 | Milestone |
| 5.5 | Hypercare, pay periods 8 and 9 | 12 | 5.3 | MP, KH team, ORS | 2026-04-09 | 2026-04-24 | 0 | MP full time |
| 5.6 | CareTime 6 archive extract and shutdown | 4 | 5.5 | KH, ER | 2026-04-27 | 2026-04-30 | 0 | CareTime 6 term ends 4/30/26 |
| 5.7 | Lessons learned and close-out report | 5 | 5.6 | JB | 2026-05-04 | 2026-05-08 | 0 |   |

**Sheet: Calendar**

| Date | Office closed |
|---|---|
| 2025-11-27 | Thanksgiving |
| 2025-11-28 | Day after Thanksgiving |
| 2025-12-25 | Christmas |
| 2026-01-01 | New Year's Day |
| 2026-01-19 | Martin Luther King Jr. Day |
| 2026-02-16 | Presidents' Day |
| 2026-05-25 | Memorial Day |
| 2026-06-19 | Juneteenth |
| 2026-07-03 | Independence Day (observed) |

**Sheet: Resources**

| Code | Who | Role on project | Availability |
|---|---|---|---|
| CV | Christine Vargas | Executive Director, sponsor | As needed |
| JB | Jesse Bailey | IT project manager | Full time |
| MP | Miguel Patterson | Systems analyst: interfaces, conversion, technical setup | Full time, one task at a time |
| KH team | Kayla Hill + 2 payroll specialists | Pay rules, UAT, parallels, live runs | From Tue 2/3/26 |
| ER | Earl Reynolds | Finance Director: bank, GL | Part time |
| AM | Alexander Martin | Compliance and Privacy Officer | Part time |
| MW | Minh Watkins | Participant Services Manager: training | Half time |
| ORS | Osage Ridge Software (S. Morales, lead) | Configuration, CarePay side of interfaces and loads | Per agreement |

## 03\_Budget\_and\_Change\_Log.xlsx

[Open the file](inputs/03_Budget_and_Change_Log.xlsx) · Excel workbook, 11 KB

**Sheet: Budget**

| CarePay Replacement Project: budget at 1/9/2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Line | Approved budget | Paid to 1/9/26 | Committed, not paid | Forecast at completion | Note |
| ORS fixed fee (services agreement) | 148000 | 66600 | 81400 | 148000 | M1 and M2 paid |
| CarePay subscription, year 1 | 38400 | 0 | 38400 | 38400 | Billing starts at first live check date |
| CareTime 6 overlap, Jan-Apr 2026 | 10400 | 10400 | 0 | 10400 | Dunmore invoice 25-1183, paid 12/12/25 |
| Payroll temp backfill | 22500 | 0 | 22500 | 22500 | Agency order covers Feb-Apr |
| Training and materials | 6200 | 850 | 5350 | 6200 |   |
| Workstations and scanners | 9500 | 9212 | 288 | 9500 |   |
| Subtotal | 235000 | 87062 | 147938 | 235000 |   |
| Contingency approved by board | 28000 |   |   |   | Board minutes 8/27/25 |
| Total project budget | 263000 |   |   |   |   |
| Contingency |   |   |   |   |   |
| Change | Date approved | Amount | Balance |   | Note |
| Opening | 2025-08-27 |   | 28000 |   |   |
| CR-002 | 2025-10-14 | 3900 | 24100 |   | Third program (Physical Disability) added to rates |
| CR-004 | 2025-11-11 | 2750 | 21350 |   | PTO accruals converted |
| CR-006 | 2025-11-20 | -1200 | 22550 |   | Credit: fax gateway removed |
| CR-008 | 2025-12-02 | 5200 | 17350 |   | Address and bank detail clean-up, temp labor |
| CR-009 | 2025-12-05 | 2550 | 14800 |   | Second test tenant |
| Available at 1/9/2026 |   |   | 14800 |   |   |

**Sheet: Change log**

| CR | Date raised | Raised by | Request | Cost asked | Days asked | Status | Decision date | Decided by | Outcome |
|---|---|---|---|---|---|---|---|---|---|
| CR-001 | 2025-10-07 | Kayla Hill | Move weekly project meeting to Thursdays | 0 | 0 | Approved | 2025-10-07 | J. Bailey |   |
| CR-002 | 2025-10-09 | Minh Watkins | Add Physical Disability program rates | 3900 | 0 | Approved | 2025-10-14 | C. Vargas | Contingency |
| CR-003 | 2025-10-21 | Earl Reynolds | Move GL to new chart of accounts at go-live | 0 | 6 | Declined | 2025-10-28 | C. Vargas | Revisit after FY26 audit |
| CR-004 | 2025-11-04 | Kayla Hill | Convert PTO accrual balances | 2750 | 0 | Approved | 2025-11-11 | C. Vargas | Contingency |
| CR-005 | 2025-11-06 | Minh Watkins | Text message reminders for late timesheets | 6100 | 5 | Withdrawn | 2025-11-18 |   | Withdrawn by requester |
| CR-006 | 2025-11-13 | Miguel Patterson | Remove fax gateway | -1200 | 0 | Approved | 2025-11-20 | C. Vargas | Credit to contingency |
| CR-007 | 2025-11-24 | Stephen Morales | Rename test tenant | 0 | 0 | Approved | 2025-11-24 | J. Bailey |   |
| CR-008 | 2025-11-25 | Kayla Hill | Clean up worker addresses and bank details before conversion | 5200 | 0 | Approved | 2025-12-02 | C. Vargas | Contingency |
| CR-009 | 2025-12-01 | Miguel Patterson | Second test tenant so UAT and parallels do not share | 2550 | 0 | Approved | 2025-12-05 | C. Vargas | Contingency. Plan reissued as v2.1 |
| CR-010 | 2025-12-11 | Alexander Martin | Privacy notice wording on login page | 0 | 0 | Approved | 2025-12-12 | J. Bailey |   |
| CR-011 | 2026-01-06 | Stephen Morales, ORS | EVV layout v3 and visit exception dashboard (ORS proposal CP-07) | 18900 | 8 | Open |   |   |   |
| CR-012 | 2026-01-06 | Kayla Hill | Replace Parallel 2 with two more days of UAT | 0 | -8 | Open |   |   |   |
| CR-013 | 2025-12-30 | Minh Watkins | Bilingual worker pay portal | 11800 | 4 | Open |   |   |   |
| CR-014 | 2026-01-05 | Alexander Martin | Multi-factor sign-in and access logging | 4200 | 3 | Open |   |   |   |
| CR-015 | 2026-01-08 | Miguel Patterson | Third mock conversion | 5180 | 5 | Open |   |   |   |
| CR-016 | 2026-01-07 | Earl Reynolds | Move payroll ACH to Auburn Road Bank from 4/1 | 0 | 0 | Open |   |   |   |
| CR-017 | 2026-01-08 | Stephen Morales, ORS | Second configuration consultant (ORS proposal CP-08) | 11840 | -6 | Open |   |   |   |
| CR-018 | 2026-01-09 | Harold Rice | Move first live check date from 4/10 to 4/24 | 0 | 10 | Open |   |   |   |

## 04\_Change\_Requests\_CR-011\_to\_CR-018.pdf

[Open the file](inputs/04_Change_Requests_CR-011_to_CR-018.pdf) · PDF, 16 KB

```
--- page 1 of 8 ---
Kaw Bend Self-Direction Services, Inc.   Form PM-4, rev. 10/2025
Page 1
Kaw Bend Self-Direction Services, Inc.
Project change request
Number
CR-011
Project
CarePay Replacement
Date raised
January 6, 2026
Raised by
Stephen Morales, Osage Ridge Software
Title
EVV layout v3 and visit exception dashboard
Decision needed by
January 16, 2026
What is being asked for
Build the visit import for PVX layout v3, and add a dashboard showing late, unmatched and corrected visits by
participant. Details in ORS proposal CP-07.
Why
PVX is moving to layout v3 (Bulletin 2025-14). The agreement was priced on layout v2.3. Ms. Watkins has
asked for the dashboard.
Effect on the schedule, as the requester sees it
Eight working days for Miguel Patterson: five for layout and corrections, three for the dashboard. No effect on
go-live if Kaw Bend staff are available. Kaw Bend can recover five days by not finishing the v2.3 import.
Cost
$18,900.
Project manager review
Recommendation
 
Conditions or changes
 
 
 
Decision, name and date

--- page 2 of 8 ---
Kaw Bend Self-Direction Services, Inc.   Form PM-4, rev. 10/2025
Page 2
Kaw Bend Self-Direction Services, Inc.
Project change request
Number
CR-012
Project
CarePay Replacement
Date raised
January 6, 2026
Raised by
Kayla Hill, Payroll Manager
Title
Replace Parallel 2 with two more days of UAT
Decision needed by
January 30, 2026
What is being asked for
Run one parallel payroll, pay period 6. Use two extra days of UAT in place of the second one.
Why
The last week of March is the worst week of our spring. Three people will be running live payroll and the
parallel in the same three days, twice in a month. If Parallel 1 passes, the second one tells us what we already
know.
Effect on the schedule, as the requester sees it
Saves eight working days for my team and Miguel in March. Or make the one parallel pay period 7. Then UAT
could finish as late as March 20 and April 10 would still hold, which gives everyone room for the other requests.
Cost
None. Avoids about $1,476 of overtime.
Project manager review
Recommendation
 
Conditions or changes
 
 
 
Decision, name and date

--- page 3 of 8 ---
Kaw Bend Self-Direction Services, Inc.   Form PM-4, rev. 10/2025
Page 3
Kaw Bend Self-Direction Services, Inc.
Project change request
Number
CR-013
Project
CarePay Replacement
Date raised
December 30, 2025
Raised by
Minh Watkins, Participant Services Manager
Title
Bilingual worker pay portal
Decision needed by
At go-live
What is being asked for
Turn on the CarePay worker portal in English and Spanish so workers can see pay stubs, PTO and tax forms
on a phone.
Why
My staff took 412 calls in December asking for a pay stub or a PTO balance. About a third of our workers would
rather read Spanish. Turning it on with the new system means we only train people once.
Effect on the schedule, as the requester sees it
Four working days for Miguel (sign-in and document feed). ORS does the rest. I do not think it touches go-live.
Cost
$11,800: setup $7,400, first year $4,400.
Project manager review
Recommendation
 
Conditions or changes
 
 
 
Decision, name and date

--- page 4 of 8 ---
Kaw Bend Self-Direction Services, Inc.   Form PM-4, rev. 10/2025
Page 4
Kaw Bend Self-Direction Services, Inc.
Project change request
Number
CR-014
Project
CarePay Replacement
Date raised
January 5, 2026
Raised by
Alexander Martin, Compliance and Privacy Officer
Title
Multi-factor sign-in and access logging
Decision needed by
Before April 10, 2026
What is being asked for
Require a second factor for every CarePay sign-in, in the production and test tenants, and turn on logging of
who opened which record.
Why
Our December security risk analysis rated both as high. CarePay holds Social Security numbers, bank details
and Medicaid IDs, and staff can reach it from home.
Effect on the schedule, as the requester sees it
Three working days for Miguel. No schedule effect that I can see. It can be fitted in wherever it suits, as long as
it is done before go-live.
Cost
$4,200 for licenses.
Project manager review
Recommendation
 
Conditions or changes
 
 
 
Decision, name and date

--- page 5 of 8 ---
Kaw Bend Self-Direction Services, Inc.   Form PM-4, rev. 10/2025
Page 5
Kaw Bend Self-Direction Services, Inc.
Project change request
Number
CR-015
Project
CarePay Replacement
Date raised
January 8, 2026
Raised by
Miguel Patterson, Systems Analyst
Title
Third mock conversion
Decision needed by
Before Mock 2 starts
What is being asked for
Repair every cause found in Mock 1, then run one more full load and comparison before UAT.
Why
Mock 1 had 6.1% of balances in exception. The limit for Mock 2 is 2.0%. See my results report.
Effect on the schedule, as the requester sees it
Five working days for me. UAT would start five days later. I know that is not popular.
Cost
$5,180: 28 ORS hours at $185.
Project manager review
Recommendation
 
Conditions or changes
 
 
 
Decision, name and date

--- page 6 of 8 ---
Kaw Bend Self-Direction Services, Inc.   Form PM-4, rev. 10/2025
Page 6
Kaw Bend Self-Direction Services, Inc.
Project change request
Number
CR-016
Project
CarePay Replacement
Date raised
January 7, 2026
Raised by
Earl Reynolds, Finance Director
Title
Move payroll ACH to Auburn Road Bank
Decision needed by
April 1, 2026
What is being asked for
Send payroll direct deposits through Auburn Road Bank in place of Shunga Valley Bank from April 1, 2026, so
that CarePay starts out on the new bank.
Why
Auburn Road has offered lower origination fees. We save about $310 a month. It makes sense to change the
bank once, when we change the system.
Effect on the schedule, as the requester sees it
None. The bank does the setup.
Cost
None.
Project manager review
Recommendation
 
Conditions or changes
 
 
 
Decision, name and date

--- page 7 of 8 ---
Kaw Bend Self-Direction Services, Inc.   Form PM-4, rev. 10/2025
Page 7
Kaw Bend Self-Direction Services, Inc.
Project change request
Number
CR-017
Project
CarePay Replacement
Date raised
January 8, 2026
Raised by
Stephen Morales, Osage Ridge Software
Title
Second configuration consultant
Decision needed by
January 16, 2026
What is being asked for
Add a second ORS consultant to the pay rules and program rates configuration (task 3.2), January 20 to 30.
ORS proposal CP-08.
Why
Kaw Bend has several changes open and a fixed date. A second consultant shortens the longest task on the
plan.
Effect on the schedule, as the requester sees it
Task 3.2 goes from 15 working days to 9. Recovers six working days for the project.
Cost
$11,840: 64 hours at $185.
Project manager review
Recommendation
 
Conditions or changes
 
 
 
Decision, name and date

--- page 8 of 8 ---
Kaw Bend Self-Direction Services, Inc.   Form PM-4, rev. 10/2025
Page 8
Kaw Bend Self-Direction Services, Inc.
Project change request
Number
CR-018
Project
CarePay Replacement
Date raised
January 9, 2026
Raised by
Harold Rice, Board Treasurer
Title
Move the first live check date to April 24
Decision needed by
January 28 board meeting
What is being asked for
Pay the April 10 checks from CareTime and make April 24 the first check date from CarePay.
Why
I count seven requests on the table and one analyst. I would rather be two weeks late than wrong. Our workers
live check to check, and a bad first payroll would be in the newspaper. Nobody has told me what is special
about April 10.
Effect on the schedule, as the requester sees it
Two weeks later. Ten more working days for everything that has been asked for.
Cost
None that I know of. CareTime is paid for through April.
Project manager review
Recommendation
 
Conditions or changes
 
 
 
Decision, name and date
```

## 05\_ORS\_Change\_Proposal\_CP-07.pdf

[Open the file](inputs/05_ORS_Change_Proposal_CP-07.pdf) · PDF, 4 KB

```
Osage Ridge Software, LLC   CP-07   SA-2025-061
Page 1
Osage Ridge Software, LLC, 1410 Vermont Suite 300, Lawrence, Kansas
Change proposal CP-07
Customer
Kaw Bend Self-Direction Services, Inc., Topeka
Agreement
SA-2025-061, September 19, 2025
Prepared by
Stephen Morales, Implementation Manager
Date
January 6, 2026
Subject
PVX visit layout v3 and visit exception dashboard
1. Background
Exhibit A of the agreement lists the EVV visit import as "PVX layout v2.3". On November 20, 2025 PVX published
Bulletin 2025-14, which introduces layout v3. ORS has built a v3 module for CarePay. Adapting it to Kaw Bend's
programs and worker types is additional work that was not known when the agreement was priced.
2. Work and price
Line
Work
ORS
hours
Rate
Amount
1
Layout v3: record mapping, program and service codes, tenant
setup
34
$225
$7,650
2
Layout v3: corrected and voided visits, as the new layout requires
14
$225
$3,150
3
Visit exception dashboard: late, unmatched and corrected visits
by participant
24
$225
$5,400
4
Project management and release coordination
12
$225
$2,700
Total
84
$18,900
3. Customer effort
Work
Days
Layout v3: CareTime and CarePay worker and participant keys, correction handling, loading test
files
5
Dashboard: data feed and access roles
3
4. Timing
The v3 module will be in both Kaw Bend test tenants on Friday, February 6, 2026. Customer work can begin Monday,
February 9. ORS will submit the certification file to PVX when customer work on the layout is finished.
The remaining v2.3 import work in the current plan is five working days. Because PVX is moving to v3 before go-live,
Kaw Bend may prefer not to finish it. ORS has no objection.
5. Acceptance of this proposal
ORS will schedule the work when this proposal is signed. If it is not signed by January 16, ORS cannot promise the
February 6 date.
For Kaw Bend
For Osage Ridge Software
Name and date
Stephen Morales
January 6, 2026
```

## 06\_ORS\_Services\_Agreement\_SA-2025-061.pdf

[Open the file](inputs/06_ORS_Services_Agreement_SA-2025-061.pdf) · PDF, 9 KB

```
--- page 1 of 4 ---
SA-2025-061   Kaw Bend Self-Direction Services, Inc. / Osage Ridge Software, LLC
Page 1
Implementation Services Agreement
Agreement SA-2025-061, dated September 19, 2025, between Osage Ridge Software, LLC, Lawrence, Kansas
("ORS") and Kaw Bend Self-Direction Services, Inc., Topeka, Kansas ("Customer").
1. Definitions
"CarePay" means the CarePay 8 hosted payroll service. "First Live Check Date" means the date of the first
checks or direct deposits that Customer issues to workers from CarePay. "Fixed Fee" means the amount in
Section 5.1. "Parallel" means a payroll for a pay period processed in CarePay during the same days that
Customer processes it in its existing system.
2. Term
2.1 This Agreement begins on September 19, 2025 and continues until the end of the Warranty Period, unless
ended earlier under Section 13. The CarePay subscription is under a separate order form with a term of 36
months from the First Live Check Date.
3. Services
3.1 Scope. ORS will configure CarePay and deliver the items listed in Exhibit A.
3.2 Configuration. ORS will configure pay rules, program rates and worker types from the written decisions
Customer provides. Customer will review the configuration within five working days of delivery.
3.3 Conversion. ORS will load the files Customer extracts. Two mock loads and one final load are included.
Further full loads are charged at the rates in Exhibit B.
3.4 Government file layouts. ORS will keep each interface listed in Exhibit A in conformity with the file
layout that the responsible federal or state agency, or its contractor, requires on the First Live Check Date. This
work is part of the Fixed Fee. It includes any record, correction or certification that the required layout calls for.
It does not include features that conformity does not require.
3.5 People. ORS will name an implementation manager and will not replace that person without notice. ORS
may use subcontractors only with Customer's written consent.
4. Customer responsibilities
4.1 Customer will provide extracts from its existing system, a project manager, a technical lead, and staff to test.
4.2 Customer is responsible for the content and accuracy of its source data.
4.3 Customer will run UAT and the Parallels and will report defects in the ORS ticket system by severity.
5. Fees
5.1 Fixed Fee. $148,000, payable on these milestones:
Milestone
Met when
Share
Amount
M1
Agreement signed
20%
$29,600
M2
Core setup complete
25%
$37,000
M3
UAT entry: all Exhibit A items ready to test
25%
$37,000
M4
First Live Check Date
20%
$29,600
M5
End of Warranty Period
10%
$14,800

--- page 2 of 4 ---
SA-2025-061   Kaw Bend Self-Direction Services, Inc. / Osage Ridge Software, LLC
Page 2
5.2 Invoices are due 30 days after receipt. Travel within 60 miles of Lawrence is included.
6. Changes
6.1 Either party may propose a change in writing. A change takes effect only when both parties sign it.
6.2 Work charged by the hour is charged at the rates in Exhibit B. Those rates are fixed for the term of this
Agreement.
6.3 ORS will continue work that is not affected by a proposal while the proposal is open.
6.4 Deferred items. At Customer's request the parties may sign a no-charge change that moves an Exhibit A
item to a date after the First Live Check Date. ORS will complete its part of the item at no charge if the item is
completed within the Warranty Period. Milestone M3 is then met without that item. An Exhibit A item that is
late without a signed change is not covered by this paragraph.
7. Acceptance
7.1 CarePay is accepted when two consecutive Parallels have passed. A Parallel passes when net pay agrees to
within $1.00 for 99.5% of workers and Customer has an explanation for every other difference.
7.2 Customer may not use CarePay to issue live pay before acceptance.
8. Delay and suspension
8.1 If Customer moves the First Live Check Date from April 10, 2026 to a later date, Customer will pay an
extension fee of $3,250 for each week or part of a week, to keep the ORS team in place.
8.2 If Customer gives written notice that it is suspending the project for more than 30 days, ORS will release its
team. In place of the fee in 8.1, Customer will pay a single remobilization fee of $9,500 when work resumes.
8.3 No fee is due under this Section to the extent that ORS caused the delay.
9. Warranty
9.1 For 90 days after the First Live Check Date (the "Warranty Period") ORS will correct, at no charge, any
Exhibit A item that does not work as described.
9.2 After the Warranty Period, support is provided under the subscription order form. Configuration work is
then charged at the rates in Exhibit B.
10. Data protection
10.1 The parties signed a Business Associate Agreement on September 19, 2025. It is part of this Agreement.
10.2 Customer controls which data it loads to a test tenant. Test tenants are hosted in the same data center as
production. Access controls in a test tenant are those Customer turns on.
11. Confidentiality
Each party will protect the other's confidential information with reasonable care and use it only for this
Agreement.
12. Order of precedence
If documents conflict, the Business Associate Agreement controls first, then any signed change, then Sections 1
to 14 of this Agreement, then the Exhibits.

--- page 3 of 4 ---
SA-2025-061   Kaw Bend Self-Direction Services, Inc. / Osage Ridge Software, LLC
Page 3
13. Ending the agreement
Either party may end this Agreement for a material breach that is not cured within 30 days of written notice.
Customer will pay for milestones met before the end date.
14. General
Kansas law governs this Agreement. Notices go to the addresses on the signature page. Neither party may
assign this Agreement without consent.
For Customer
For ORS
Christine Vargas, Executive Director
September 19, 2025
2230 SW Gage Center, Suite 4, Topeka, Kansas
Stephen Morales, Implementation Manager, by authority
September 19, 2025
1410 Vermont Suite 300, Lawrence, Kansas

--- page 4 of 4 ---
SA-2025-061   Kaw Bend Self-Direction Services, Inc. / Osage Ridge Software, LLC
Page 4
Exhibit A: items to be delivered
No.
Item
Notes
A1
Pay rules and program rates
Three programs, overtime, shared workers
A2
EVV visit import
PVX layout v2.3, two-week file
A3
GL export
Journal by program and account, for each check date
A4
Tax withholding and deposits
Federal and Kansas, deposit file with each payroll
A5
Quarterly return data file
Standard in CarePay, no setup
A6
Year-end forms
W-2 and W-3 templates, employer details, history load
A7
Garnishment and child support remittance
Calculation, limits and remittance file
A8
ACH origination file
One originating bank
A9
Conversion loads
Two mock loads and one final load
A10
Training for trainers
Two half days
Exhibit B: hourly rates
Role
Rate
Implementation consultant
$185
Integration developer
$185
Project management
$185
After-hours support, if requested
$260
```

## 07\_PVX\_Bulletin\_2025-14.pdf

[Open the file](inputs/07_PVX_Bulletin_2025-14.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Plains Visit Exchange   Bulletin 2025-14   11/20/2025
Page 1
Plains Visit Exchange
Contracted EVV aggregator. Provider and vendor technical bulletins
Bulletin 2025-14: visit layout v3
Issued November 20, 2025. For financial management services providers, home care agencies and their software
vendors.
1. What is changing
Visit files move from layout v2.3 to layout v3. Layout v3 adds a service location code, a verification method code, a
reason code on every edited visit, and a separate record for a voided visit. The visit record grows from 31 fields to 44,
and the file header changes.
2. When
Date
Event
Mon 2/2/2026
Sandbox opens. Sample v3 files can be requested for any range of service dates.
Mon 2/9/2026
Certification opens.
Fri 3/20/2026
Last day to submit a certification file for a March 30 start.
Mon 3/30/2026
Layout v3 takes effect.
Tue 6/30/2026
Corrections in layout v2.3 end.
3. Which layout a visit comes in
The layout follows the date of service, not the date of the file. Visits with a date of service on or after March 30, 2026
are sent in layout v3 only. Visits with an earlier date of service are sent in layout v2.3, including corrections and late
entries, through June 30, 2026.
A file that covers service dates on both sides of March 30 is sent as one file with two header blocks, v2.3 first. PVX will
not convert visits from one layout to the other.
4. Certification
Each receiving system at each provider must be certified before PVX will release v3 visits to it. The vendor or provider
submits one processed sample file with at least 200 visits, 10 edited visits and 5 voided visits. Results are returned in
five business days. A failed file can be sent again. There is no fee.
A provider that uses more than one receiving system certifies each one.
5. If a system is not ready
PVX will hold v3 visits for a system that is not certified. A provider can view held visits in the PVX web portal and print
them by participant. There is no export from the portal for held visits. Providers stay responsible for paying workers on
time.
6. Common questions
Will v3 files be available before March 30 for real visits? No. Before March 30 only sandbox files use the new
layout.
Can a vendor certify once for all of its customers? No. Program and service codes differ by provider.
Does anything change in how workers check in and out? No. The phone app and the telephone line work as
before.
We file late visits. Which layout will they be in? The one that matches the date of service.

--- page 2 of 2 ---
Plains Visit Exchange   Bulletin 2025-14   11/20/2025
Page 2
7. Help
Vendor support desk: open a ticket in the PVX vendor portal, category "v3". Specification documents are in the portal
under Layouts.
```

## 08\_Mock1\_Results.docx

[Open the file](inputs/08_Mock1_Results.docx) · Word document, 38 KB

**Mock conversion 1: results**

Miguel Patterson, January 8, 2026. For the project file and in support of CR-015.

#### What was run

Mock 1 ran from December 22 to January 7. We loaded 1,148 worker records, masked, with balances as of the December 19, 2025 check date. All 1,148 loaded. We then compared the ten converted balances for each worker between CareTime 6 and CarePay, 11,480 balances in all.

#### Result

702 balances were in exception, 6.1% of those checked. The limit for Mock 2 is 2.0%. The full list is in the exceptions file (09_Mock1_Exceptions.csv). Record counts, names, addresses, bank details and program links had no exceptions after the December clean-up.

#### Causes found

| **Where**                | **Cause**                                                                                            | **Repair**                                                                                    | **Reload and recheck**                                                    | **ORS hours** |
|--------------------------|------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------|
| Quarter-to-date balances | CareTime 6 keeps these in monthly buckets. The extract picks up two of the three months.             | 3.0 days. The extract has to be rewritten and the monthly buckets rebuilt from check history. | 2.0 days. Needs a fresh full load.                                        | 22            |
| Year-to-date balances    | Workers linked to more than one participant. Only the first link is loaded, so the balance is short. | 0.5 day. One join in the extract.                                                             | 0.5 day. Can be reloaded for the affected workers only, in any full load. | 6             |
| PTO hours                | Rounding. CareTime 6 stores quarter hours, CarePay stores hundredths.                                | None. Accept, or correct by hand.                                                             | None                                                                      | 0             |

The repair times are separate and do not depend on each other. ORS hours are at the agreement rate.

#### My view

At 6.1% we are three times over the limit, and Mock 2 is the load UAT stands on. I would rather repair everything, load it as a third mock, and go to the final load with a clean result behind us. That is what CR-015 asks for: five more working days of my time and 28 ORS hours.

If we are only given time for part of this, please decide which part. I do not want to find out in April.

## 09\_Mock1\_Exceptions.csv

[Open the file](inputs/09_Mock1_Exceptions.csv) · CSV table, 37 KB

| exception\_no | worker\_id\_masked | participants\_linked | balance\_field | caretime\_value | carepay\_value | difference |
|---|---|---|---|---|---|---|
| M1-0001 | 23491 | 1 | PTO\_HOURS | 26.18 | 25.68 | -0.50 |
| M1-0002 | 23869 | 1 | QTD\_SS\_WAGES | 8768.53 | 5443.86 | -3324.67 |
| M1-0003 | 22224 | 2 | QTD\_GROSS | 3748.10 | 2225.35 | -1522.75 |
| M1-0004 | 23477 | 1 | QTD\_FED\_TXBL | 9510.51 | 6927.28 | -2583.23 |
| M1-0005 | 21682 | 1 | QTD\_STATE\_TXBL | 6135.82 | 3690.54 | -2445.28 |
| M1-0006 | 23011 | 1 | QTD\_STATE\_TXBL | 3688.02 | 2330.34 | -1357.68 |
| M1-0007 | 20966 | 1 | QTD\_STATE\_TXBL | 3382.55 | 1980.21 | -1402.34 |
| M1-0008 | 23911 | 1 | QTD\_GROSS | 9742.42 | 5767.78 | -3974.64 |
| M1-0009 | 22312 | 1 | QTD\_GROSS | 6708.95 | 4498.57 | -2210.38 |
| M1-0010 | 22662 | 1 | QTD\_GROSS | 8903.72 | 6478.23 | -2425.49 |
| M1-0011 | 22559 | 1 | QTD\_STATE\_TXBL | 3688.80 | 2677.43 | -1011.37 |
| M1-0012 | 22456 | 1 | QTD\_FED\_TXBL | 3899.16 | 2271.39 | -1627.77 |
| M1-0013 | 20565 | 1 | QTD\_GROSS | 4324.77 | 2945.21 | -1379.56 |
| M1-0014 | 20997 | 1 | QTD\_STATE\_TXBL | 8336.68 | 6019.96 | -2316.72 |
| M1-0015 | 22399 | 1 | QTD\_SS\_WAGES | 3933.18 | 2755.47 | -1177.71 |
| M1-0016 | 22676 | 1 | QTD\_SS\_WAGES | 3987.28 | 2881.56 | -1105.72 |
| M1-0017 | 21438 | 1 | QTD\_STATE\_TXBL | 4231.34 | 2633.45 | -1597.89 |
| M1-0018 | 22792 | 2 | YTD\_GROSS | 20431.62 | 11112.39 | -9319.23 |
| M1-0019 | 20770 | 1 | QTD\_FED\_TXBL | 5313.33 | 3573.10 | -1740.23 |
| M1-0020 | 21918 | 2 | YTD\_SS\_WAGES | 27206.58 | 16507.25 | -10699.33 |
| M1-0021 | 22728 | 1 | QTD\_GROSS | 8768.06 | 5492.33 | -3275.73 |
| M1-0022 | 20031 | 1 | PTO\_HOURS | 37.54 | 37.55 | 0.01 |
| M1-0023 | 20240 | 2 | YTD\_SS\_WAGES | 14631.14 | 9984.12 | -4647.02 |
| M1-0024 | 21545 | 3 | YTD\_FED\_TXBL | 14404.20 | 8518.90 | -5885.30 |
| M1-0025 | 20057 | 1 | QTD\_FED\_TXBL | 2869.98 | 1893.52 | -976.46 |
| M1-0026 | 20525 | 1 | QTD\_GROSS | 4080.81 | 2680.40 | -1400.41 |
| M1-0027 | 20770 | 1 | QTD\_STATE\_TXBL | 5534.72 | 3392.68 | -2142.04 |
| M1-0028 | 20788 | 1 | QTD\_STATE\_TXBL | 1979.16 | 1148.05 | -831.11 |
| M1-0029 | 21784 | 2 | QTD\_FED\_TXBL | 2553.91 | 1535.03 | -1018.88 |
| M1-0030 | 20735 | 3 | YTD\_SS\_WAGES | 10092.62 | 6757.73 | -3334.89 |
| M1-0031 | 23072 | 1 | QTD\_GROSS | 2441.24 | 1732.86 | -708.38 |
| M1-0032 | 20323 | 2 | YTD\_SS\_WAGES | 10985.30 | 6302.84 | -4682.46 |
| M1-0033 | 21649 | 1 | QTD\_SS\_WAGES | 8673.94 | 5873.47 | -2800.47 |
| M1-0034 | 22978 | 2 | QTD\_FED\_TXBL | 8030.57 | 5232.81 | -2797.76 |
| M1-0035 | 20889 | 1 | QTD\_GROSS | 6565.49 | 3843.63 | -2721.86 |
| M1-0036 | 23869 | 1 | QTD\_FED\_TXBL | 8417.79 | 5338.79 | -3079.00 |
| M1-0037 | 21642 | 1 | QTD\_SS\_WAGES | 2917.36 | 1808.95 | -1108.41 |
| M1-0038 | 22696 | 1 | QTD\_FED\_TXBL | 5503.45 | 3607.91 | -1895.54 |
| M1-0039 | 20361 | 1 | PTO\_HOURS | 27.92 | 27.42 | -0.50 |
| M1-0040 | 22692 | 1 | QTD\_GROSS | 3060.74 | 1867.43 | -1193.31 |
| M1-0041 | 23072 | 1 | QTD\_STATE\_TXBL | 2441.24 | 1535.40 | -905.84 |
| M1-0042 | 22246 | 1 | QTD\_GROSS | 2477.95 | 1633.86 | -844.09 |
| M1-0043 | 22696 | 1 | QTD\_GROSS | 5503.45 | 3815.44 | -1688.01 |
| M1-0044 | 23754 | 2 | QTD\_GROSS | 3997.28 | 2392.17 | -1605.11 |
| M1-0045 | 21470 | 1 | QTD\_FED\_TXBL | 3563.64 | 2212.90 | -1350.74 |
| M1-0046 | 20725 | 2 | QTD\_GROSS | 2288.81 | 1427.76 | -861.05 |
| M1-0047 | 22495 | 1 | QTD\_FED\_TXBL | 6013.85 | 3889.08 | -2124.77 |
| M1-0048 | 23907 | 2 | YTD\_FUTA\_WAGES | 7000.00 | 4273.45 | -2726.55 |
| M1-0049 | 21237 | 1 | QTD\_FED\_TXBL | 3958.75 | 2865.65 | -1093.10 |
| M1-0050 | 22717 | 1 | QTD\_FED\_TXBL | 9484.50 | 5810.16 | -3674.34 |
| M1-0051 | 22526 | 1 | QTD\_SS\_WAGES | 5001.53 | 3355.83 | -1645.70 |
| M1-0052 | 22205 | 1 | QTD\_GROSS | 6758.04 | 4619.33 | -2138.71 |
| M1-0053 | 20889 | 1 | QTD\_FED\_TXBL | 6565.49 | 4412.82 | -2152.67 |
| M1-0054 | 23874 | 1 | PTO\_HOURS | 53.77 | 53.78 | 0.01 |
| M1-0055 | 20966 | 1 | QTD\_SS\_WAGES | 3382.55 | 1967.50 | -1415.05 |
| M1-0056 | 23740 | 1 | QTD\_FED\_TXBL | 7255.15 | 4330.31 | -2924.84 |
| M1-0057 | 20166 | 1 | QTD\_FED\_TXBL | 2398.93 | 1541.33 | -857.60 |
| M1-0058 | 20515 | 1 | PTO\_HOURS | 25.06 | 24.81 | -0.25 |
| M1-0059 | 21572 | 1 | QTD\_FED\_TXBL | 3559.81 | 2371.98 | -1187.83 |

… (643 more rows in the original file)

## 10\_Pay\_Calendar\_2026.csv

[Open the file](inputs/10_Pay_Calendar_2026.csv) · CSV table, 1 KB

| pay\_period | begins\_sun | ends\_sat | payroll\_run\_starts | ach\_release | check\_date | workers\_paid\_est | visits\_est | note |
|---|---|---|---|---|---|---|---|---|
| 1 | 12/14/2025 | 12/27/2025 | 12/29/2025 | 12/31/2025 | 01/02/2026 | 1121 | 12610 |   |
| 2 | 12/28/2025 | 01/10/2026 | 01/12/2026 | 01/14/2026 | 01/16/2026 | 1119 | 12480 |   |
| 3 | 01/11/2026 | 01/24/2026 | 01/26/2026 | 01/28/2026 | 01/30/2026 | 1126 | 12950 |   |
| 4 | 01/25/2026 | 02/07/2026 | 02/09/2026 | 02/11/2026 | 02/13/2026 | 1131 | 13105 |   |
| 5 | 02/08/2026 | 02/21/2026 | 02/23/2026 | 02/25/2026 | 02/27/2026 | 1133 | 13060 |   |
| 6 | 02/22/2026 | 03/07/2026 | 03/09/2026 | 03/11/2026 | 03/13/2026 | 1136 | 13240 | Parallel 1 |
| 7 | 03/08/2026 | 03/21/2026 | 03/23/2026 | 03/25/2026 | 03/27/2026 | 1139 | 13310 | Parallel 2 |
| 8 | 03/22/2026 | 04/04/2026 | 04/06/2026 | 04/08/2026 | 04/10/2026 | 1142 | 13420 | First live run in CarePay (plan v2.1) |
| 9 | 04/05/2026 | 04/18/2026 | 04/20/2026 | 04/22/2026 | 04/24/2026 | 1144 | 13385 |   |
| 10 | 04/19/2026 | 05/02/2026 | 05/04/2026 | 05/06/2026 | 05/08/2026 | 1144 | 13450 |   |
| 11 | 05/03/2026 | 05/16/2026 | 05/18/2026 | 05/20/2026 | 05/22/2026 | 1147 | 13500 |   |
| 12 | 05/17/2026 | 05/30/2026 | 06/01/2026 | 06/03/2026 | 06/05/2026 | 1145 | 13290 |   |
| 13 | 05/31/2026 | 06/13/2026 | 06/15/2026 | 06/16/2026 | 06/18/2026 | 1148 | 13410 | Bank holiday 6/19 |
| 14 | 06/14/2026 | 06/27/2026 | 06/29/2026 | 06/30/2026 | 07/02/2026 | 1148 | 13365 | Office closed 7/3 |

## 11\_FW\_CareTime\_6\_renewal\_terms.eml

[Open the file](inputs/11_FW_CareTime_6_renewal_terms.eml) · email, 2 KB

```
From: Kayla Hill <khill@kawbendsds.org>
To: Jesse Bailey <jbailey@kawbendsds.org>
Date: Fri, 09 Jan 2026 15:42:10 -0600
Subject: FW: CareTime 6 renewal terms, account 0417

Jesse,

The renewal terms you wanted for the project folder are below. Nothing to do unless we are still on CareTime in May.

Kayla


-----Original Message-----
From: Dunmore Data Services, Customer Accounts <accounts@dunmoredata.com>
Sent: Friday, January 9, 2026 11:18 AM
To: Kayla Hill
Subject: RE: CareTime 6 renewal terms, account 0417

Kayla,

Thank you for getting in touch. Here is where your account stands.

Term. Your license and support are paid through April 30, 2026 (invoice 25-1183).

Renewal. CareTime 6 is renewed by the quarter. The next term is May 1 to July 31, 2026 at $7,800. We do not offer monthly terms and we cannot prorate. We need your order by April 15 so that the license key does not lapse.

Archive. A read-only copy of your database for records retention is included. Please do the archive extract before the term ends.

Version. You are on 6.9.2. That version reads PVX visit layout v2.3. It does not read layout v3, and the import rejects the whole file if it finds a v3 header. If you will run any payroll in CareTime with visits dated March 30 or later, you need patch 6.9.3. It costs $6,500 once and includes the PVX certification for your account. We build it to order, and delivery is seven weeks from the signed order. We only have one programmer left on CareTime, so please do not count on us being able to shorten that.

W-2 support. The help line is open until 8 p.m. through February 2.

Customer Accounts
Dunmore Data Services


-----Original Message-----
From: Kayla Hill
Sent: Thursday, January 8, 2026 1:27 PM
To: Dunmore Data Services, Customer Accounts
Subject: CareTime 6 renewal terms, account 0417

Hello,

We expect to be off CareTime by the end of April. Please send me the renewal terms in case we need a little longer, and tell me if there is anything else we should know about staying on it.

Thank you,
Kayla Hill
Payroll Manager
Kaw Bend Self-Direction Services, Inc.
```

## 12\_Project\_Meeting\_Notes\_2026-01-08.docx

[Open the file](inputs/12_Project_Meeting_Notes_2026-01-08.docx) · Word document, 38 KB

**CarePay project meeting: notes**

Thursday, January 8, 2026, 10:00 to 11:10, conference room and Teams. Notes by Jesse Bailey.

Present: Kayla Hill, Miguel Patterson, Earl Reynolds, Alexander Martin, Minh Watkins, Stephen Morales (ORS, by Teams), Jesse Bailey. Christine Vargas joined for the last ten minutes.

#### 1. Status

Stage 2 is closed. Mock 1 finished yesterday. Miguel starts the v2.3 visit import on Monday 1/12 as planned. Nothing is late. Minh asked whether the training room is booked for March 2 to 5. It is, and the week after is open too.

#### 2. Payroll team

Kayla: the team is on W-2s and corrections through Monday 2/2 and cannot look at anything for the project before Tuesday 2/3. If the v3 visit layout comes in, count on about two more working days of script writing on top of the five in the plan. She also said March is going to be hard. Both March payrolls have to be run twice. She put Parallel 2 at 36 hours of overtime across the three of them, about \$1,476 at their overtime rates.

Kayla reminded everyone of the PVX outage in November, when one person keyed visits into CareTime by hand. It was about 300 visits in a full day, and she had to fix some of them afterward.

#### 3. EVV layout v3

Stephen walked through proposal CP-07. The v3 module goes to our test tenants on Friday 2/6, so Miguel can start his side on Monday 2/9. Miguel agreed with the proposal's eight days for him: five for the layout and corrections, three for the exception dashboard. Stephen suggested dropping what is left of the v2.3 import and building v3 only. Miguel said he would want to think about it. Not decided.

Minh would like the dashboard because it would show late and unmatched visits without a spreadsheet. Today her team works the PVX exception report every Tuesday.

#### 4. Security

Alexander's risk analysis is done. Multi-factor sign-in and access logging are the two open items for CarePay. Miguel says three days. The licenses can be switched on the day they are ordered. Alexander is relaxed about timing as long as it is in before go-live.

#### 5. Bank

Earl has terms from Auburn Road Bank and would like payroll to move on April 1. Saves about \$310 a month. Shunga Valley has no end date on its agreement. Earl said the new bank does the setup. Miguel said key exchange, the new file header and a test file would be two days for him and that the current bank file is already tested.

#### 6. Miguel away

Miguel is out Thursday 2/5 and Friday 2/6 on approved family leave. The dates cannot move. It is not in the schedule yet.

#### 7. Extra help from ORS

Stephen offered a second consultant (CP-08). She sets up pay rules and would share that task with the consultant already on it. She does not do conversion or customer-side interfaces. Earl asked whether she could take anything off Miguel. Stephen said no.

#### 8. Go-live date

Kayla said Harold Rice had asked her whether the team was comfortable with April 10. He is sending a change request. Christine asked that all the open requests be decided together at the 1/15 meeting.

#### Actions

| **Action**                                         | **Who**          | **Due** |
|----------------------------------------------------|------------------|---------|
| Send Mock 1 exceptions list                        | Miguel Patterson | 1/9     |
| Get CareTime renewal terms into the project folder | Kayla Hill       | 1/9     |
| Forms for all open changes complete                | All requesters   | 1/9     |
| Review open changes together                       | Jesse Bailey     | 1/14    |
