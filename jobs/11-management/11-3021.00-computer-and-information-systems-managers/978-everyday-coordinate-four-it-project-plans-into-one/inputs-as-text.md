# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EDI\_Migration\_Plan\_2026-11-13.csv

[Open the file](inputs/EDI_Migration_Plan_2026-11-13.csv) · CSV table, 2 KB

| Project | Task ID | Phase | Task | Type | Duration Days | Start | Finish | Depends On | Assigned | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| IS-2703 EDI Migration to LinkHarbor | EDI-01 | Prepare | Confirm trading partners and map inventory | Task | 4 | 01/04/2027 | 01/07/2027 |   | Tuan Shaw 16h; Alejandra Vargas 8h | 22 partners, 61 maps |
| IS-2703 EDI Migration to LinkHarbor | EDI-02 | Prepare | Set up AS2 certificates, mailboxes and firewall rules | Task | 5 | 01/08/2027 | 01/14/2027 | EDI-01 | Malia Fuller 6h; Tuan Shaw 8h |   |
| IS-2703 EDI Migration to LinkHarbor | EDI-03 | Wave 1 | Rebuild wave 1 maps (940, 945) | Task | 7 | 01/08/2027 | 01/18/2027 | EDI-01 | Tuan Shaw 32h | 6 customers |
| IS-2703 EDI Migration to LinkHarbor | EDI-04 | Wave 1 | Partner test, wave 1 | Task | 5 | 01/19/2027 | 01/25/2027 | EDI-02 EDI-03 | Tuan Shaw 8h; Alejandra Vargas 14h |   |
| IS-2703 EDI Migration to LinkHarbor | EDI-05 | Wave 1 | Go-live, EDI wave 1 | Go-live | 1 | 01/26/2027 | 01/26/2027 | EDI-04 | Tuan Shaw 5h; Alejandra Vargas 3h |   |
| IS-2703 EDI Migration to LinkHarbor | EDI-06 | Wave 2 | Rebuild wave 2 maps (943, 944, 947) | Task | 8 | 01/19/2027 | 01/28/2027 | EDI-03 | Tuan Shaw 30h | 9 customers |
| IS-2703 EDI Migration to LinkHarbor | EDI-07 | Wave 2 | Partner test, wave 2 | Task | 5 | 01/29/2027 | 02/04/2027 | EDI-05 EDI-06 | Tuan Shaw 8h; Alejandra Vargas 14h |   |
| IS-2703 EDI Migration to LinkHarbor | EDI-08 | Wave 2 | Go-live, EDI wave 2 | Go-live | 1 | 02/05/2027 | 02/05/2027 | EDI-07 | Tuan Shaw 5h; Alejandra Vargas 3h |   |
| IS-2703 EDI Migration to LinkHarbor | EDI-09 | Wave 3 | Rebuild wave 3 maps (204, 990, 214, 210) | Task | 8 | 01/29/2027 | 02/09/2027 | EDI-06 | Tuan Shaw 28h | 7 carriers |
| IS-2703 EDI Migration to LinkHarbor | EDI-10 | Wave 3 | Carrier test, wave 3 | Task | 4 | 02/10/2027 | 02/15/2027 | EDI-08 EDI-09 | Tuan Shaw 8h; Alejandra Vargas 10h |   |
| IS-2703 EDI Migration to LinkHarbor | EDI-11 | Wave 3 | Go-live, EDI wave 3 | Go-live | 1 | 02/16/2027 | 02/16/2027 | EDI-10 | Tuan Shaw 5h; Alejandra Vargas 3h | Norvex contract ends 31 Mar 2027 |
| IS-2703 EDI Migration to LinkHarbor | EDI-12 | Close | Monitor all partners on the new service | Task | 5 | 02/17/2027 | 02/23/2027 | EDI-11 | Tuan Shaw 8h | Norvex stays available as a fallback only until its contract ends |
| IS-2703 EDI Migration to LinkHarbor | EDI-13 | Close | Retest all maps against WMS release 2026.1 in test | Task | 4 | 02/24/2027 | 03/01/2027 | EDI-12 | Tuan Shaw 14h; Alejandra Vargas 8h | Needs the reworked WMS interfaces (WMS-06). Must finish before WMS user acceptance test (WMS-10) |
| IS-2703 EDI Migration to LinkHarbor | EDI-14 | Close | Archive Norvex data and close project | Task | 2 | 03/02/2027 | 03/03/2027 | EDI-13 | Tuan Shaw 5h |   |

## IS\_Project\_Register\_2027\_H1.docx

[Open the file](inputs/IS_Project_Register_2027_H1.docx) · Word document, 37 KB

First half of 2027. Approved by the Executive Committee on 3 November 2026.

#### IS-2701 WMS upgrade

| **Item**                  | **Detail**                                                                                                                                                                                |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Lead                      | Soo-ah Estrada                                                                                                                                                                            |
| Sponsor                   | Janet Adams                                                                                                                                                                               |
| Scope                     | Move the warehouse management system at all three buildings from StowPoint 2019 to release 2026.1. Each building runs its own database and goes live separately: KK3, then DP2, then GB1. |
| Fixed dates               | The vendor ends support for the 2019 release on 30 June 2027. Green Bay must be live by then.                                                                                             |
| Needs from other projects | Test handhelds and live wireless at each building from IS-2702. EDI maps retested by IS-2703 before user acceptance.                                                                      |
| Size                      | 23 tasks, 694 staff hours                                                                                                                                                                 |
| Dates as submitted        | 4 January to 30 April 2027                                                                                                                                                                |

#### IS-2702 Freezer wireless and handhelds

| **Item**                  | **Detail**                                                                                                                                         |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| Lead                      | Aaron Day                                                                                                                                          |
| Sponsor                   | Janet Adams                                                                                                                                        |
| Scope                     | Replace access points in all freezer rooms and docks, and replace leased scanners with 148 purchased handhelds.                                    |
| Fixed dates               | Handheld delivery is confirmed for 1 February 2027. Scanner lease L-20931 ends on 28 May 2027 and all scanners must be wiped and returned by then. |
| Needs from other projects | None.                                                                                                                                              |
| Size                      | 18 tasks, 283 staff hours                                                                                                                          |
| Dates as submitted        | 4 January to 17 March 2027                                                                                                                         |

#### IS-2703 EDI migration

| **Item**                  | **Detail**                                                                                                                                                        |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Lead                      | Tuan Shaw                                                                                                                                                         |
| Sponsor                   | Adaeze Goldberg                                                                                                                                                   |
| Scope                     | Move 22 trading partners from the Norvex network to the LinkHarbor managed service, in three waves.                                                               |
| Fixed dates               | The Norvex contract ends on 31 March 2027 and will not be renewed. The week of monitoring after wave 3 (EDI-12) must be finished while Norvex is still available. |
| Needs from other projects | The new WMS interfaces from IS-2701 for the final retest.                                                                                                         |
| Size                      | 14 tasks, 249 staff hours                                                                                                                                         |
| Dates as submitted        | 4 January to 3 March 2027                                                                                                                                         |

#### IS-2704 Timekeeping replacement

| **Item**                  | **Detail**                                                                                                       |
|---------------------------|------------------------------------------------------------------------------------------------------------------|
| Lead                      | Abigail Luna                                                                                                     |
| Sponsor                   | Adaeze Goldberg                                                                                                  |
| Scope                     | Replace TimeKey with Shiftwell for time capture, approval and export to payroll.                                 |
| Fixed dates               | The TimeKey contract ends on 30 June 2027. Shiftwell must be live at the start of a pay period before that date. |
| Needs from other projects | Network switches installed by IS-2702 at each building before clocks go in.                                      |
| Size                      | 14 tasks, 255 staff hours                                                                                        |
| Dates as submitted        | 4 January to 31 March 2027                                                                                       |

## IS\_Staff\_Availability\_2027\_H1.xlsx

[Open the file](inputs/IS_Staff_Availability_2027_H1.xlsx) · Excel workbook, 9 KB

**Sheet: Project hours by week**

| Information Systems staff: hours available for project work, 4 January to 2 July 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Net of daily support, on-call weeks, approved time off and company holidays. Weeks begin on Monday. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Name | Role | Normal week | 2027-01-04 | 2027-01-11 | 2027-01-18 | 2027-01-25 | 2027-02-01 | 2027-02-08 | 2027-02-15 | 2027-02-22 | 2027-03-01 | 2027-03-08 | 2027-03-15 | 2027-03-22 | 2027-03-29 |
| Tuan Shaw | Integration Developer | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 24 | 30 |
| Malia Fuller | Network Engineer | 26 | 22 | 26 | 26 | 26 | 22 | 26 | 26 | 26 | 22 | 26 | 26 | 21 | 0 |
| Aaron Day | Systems Administrator | 24 | 24 | 20 | 19 | 24 | 24 | 20 | 24 | 24 | 24 | 20 | 24 | 19 | 20 |
| Soo-ah Estrada | WMS Applications Analyst | 28 | 28 | 28 | 24 | 28 | 28 | 28 | 22 | 24 | 28 | 28 | 24 | 22 | 28 |
| Alejandra Vargas | Business Analyst, testing and training | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 17 | 28 | 28 | 28 | 22 | 28 |
| Charles George | Database Administrator | 22 | 22 | 22 | 22 | 18 | 22 | 22 | 18 | 22 | 22 | 22 | 22 | 14 | 22 |
| Abigail Luna | HR and Payroll Systems Analyst | 14 | 14 | 14 | 14 | 8 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 11 | 14 |

… (more columns in the original file)

**Sheet: Time off and on call**

| Name | From | To | Reason | Effect on project hours |
|---|---|---|---|---|
| Malia Fuller | 2027-01-04 | 2027-01-10 | On call | 4 h less for the week |
| Aaron Day | 2027-01-11 | 2027-01-17 | On call | 4 h less for the week |
| Aaron Day | 2027-01-18 | 2027-01-18 | Vacation | 4.8 h less for each day off |
| Soo-ah Estrada | 2027-01-18 | 2027-01-24 | On call | 4 h less for the week |
| Abigail Luna | 2027-01-25 | 2027-01-26 | Vacation | 2.8 h less for each day off |
| Charles George | 2027-01-25 | 2027-01-31 | On call | 4 h less for the week |
| Malia Fuller | 2027-02-01 | 2027-02-07 | On call | 4 h less for the week |
| Aaron Day | 2027-02-08 | 2027-02-14 | On call | 4 h less for the week |
| Charles George | 2027-02-15 | 2027-02-21 | On call | 4 h less for the week |
| Soo-ah Estrada | 2027-02-15 | 2027-02-15 | Vacation | 5.6 h less for each day off |
| Soo-ah Estrada | 2027-02-22 | 2027-02-28 | On call | 4 h less for the week |
| Alejandra Vargas | 2027-02-25 | 2027-02-26 | Vacation | 5.6 h less for each day off |
| Malia Fuller | 2027-03-01 | 2027-03-07 | On call | 4 h less for the week |
| Aaron Day | 2027-03-08 | 2027-03-14 | On call | 4 h less for the week |
| Soo-ah Estrada | 2027-03-15 | 2027-03-21 | On call | 4 h less for the week |
| Charles George | 2027-03-22 | 2027-03-28 | On call | 4 h less for the week |
| Aaron Day | 2027-03-29 | 2027-04-04 | On call | 4 h less for the week |
| Malia Fuller | 2027-03-29 | 2027-04-02 | Vacation | 5.2 h less for each day off |
| Malia Fuller | 2027-04-05 | 2027-04-11 | On call | 4 h less for the week |
| Soo-ah Estrada | 2027-04-12 | 2027-04-18 | On call | 4 h less for the week |
| Tuan Shaw | 2027-04-12 | 2027-04-16 | Vacation | 6 h less for each day off |
| Charles George | 2027-04-19 | 2027-04-25 | On call | 4 h less for the week |
| Malia Fuller | 2027-04-26 | 2027-05-02 | On call | 4 h less for the week |
| Aaron Day | 2027-05-03 | 2027-05-09 | On call | 4 h less for the week |
| Charles George | 2027-05-03 | 2027-05-07 | Vacation | 4.4 h less for each day off |
| Soo-ah Estrada | 2027-05-10 | 2027-05-16 | On call | 4 h less for the week |
| Charles George | 2027-05-17 | 2027-05-23 | On call | 4 h less for the week |
| Malia Fuller | 2027-05-24 | 2027-05-30 | On call | 4 h less for the week |
| Aaron Day | 2027-05-31 | 2027-06-06 | On call | 4 h less for the week |
| Soo-ah Estrada | 2027-06-07 | 2027-06-13 | On call | 4 h less for the week |
| Aaron Day | 2027-06-14 | 2027-06-18 | Vacation | 4.8 h less for each day off |
| Charles George | 2027-06-14 | 2027-06-20 | On call | 4 h less for the week |
| Malia Fuller | 2027-06-21 | 2027-06-27 | On call | 4 h less for the week |
| Aaron Day | 2027-06-28 | 2027-07-04 | On call | 4 h less for the week |

**Sheet: Basis**

- Hours in the project plans are spread evenly over the working days of each task.
- Working days are Monday to Friday. Offices are closed on Friday 26 March (Good Friday) and Monday 31 May (Memorial Day). These are not working days.
- A person with no hours available in a week cannot be assigned to a task that has working days in that week.
- Figures are rounded to the nearest whole hour.
- Hours confirmed with each person on 13 November 2026.

## Operations\_Calendar\_2027\_H1.pdf

[Open the file](inputs/Operations_Calendar_2027_H1.pdf) · PDF, 35 KB

```
Bay Settlement Cold Storage, Inc.  Operations Calendar H1 2027
Page 1
Operations Calendar, First Half of 2027
Bay Settlement Cold Storage, Inc. Issued by Janet Adams, Vice President of Operations, 16 November 2026. Covers
Green Bay (GB1), De Pere (DP2) and Kaukauna (KK3). Dates are 2027 unless shown otherwise.
1. Restricted periods
Dates (inclusive)
Where
Event
Restriction
14 Dec 2026 to Fri 8 Jan
All buildings
Year-end freeze
No go-lives of any kind. Preparation and testing
may continue.
Tue 16 Feb to Thu 18 Feb
KK3
Annual physical count
No go-live or installation work at KK3.
Tue 2 Mar to Thu 4 Mar
DP2
Annual physical count
No go-live or installation work at DP2.
Mon 8 Mar to Fri 26 Mar
All buildings
Easter ham and cheese peak
No go-lives of any kind. Installation, testing and
training may continue.
Tue 20 Apr to Thu 22 Apr
GB1
Annual physical count
No go-live or installation work at GB1.
Mon 10 May to Fri 14 May
DP2
New customer moves in
No go-live or installation work at DP2.
Mon 7 Jun to Fri 11 Jun
GB1
SQF food safety audit
No go-live or installation work at GB1.
EDI and timekeeping go-lives are company-wide. The entries for a single building do not restrict them. They do
restrict time clock installation at that building.
2. Month-end billing close
No WMS or EDI go-live on the last working day of a month or on the first two working days of the next. Wireless and
timekeeping go-lives are not affected.
Month closing
Last working day
First working day
Second working day
January
Fri 29 Jan
Mon 1 Feb
Tue 2 Feb
February
Fri 26 Feb
Mon 1 Mar
Tue 2 Mar
March
Wed 31 Mar
Thu 1 Apr
Fri 2 Apr
April
Fri 30 Apr
Mon 3 May
Tue 4 May
May
Fri 28 May
Tue 1 Jun
Wed 2 Jun
June
Wed 30 Jun
Thu 1 Jul
Fri 2 Jul
3. Go-live rules
3.1 WMS, wireless and handheld, and EDI go-lives take place on a Tuesday, Wednesday or Thursday. Monday is the
heaviest receiving day, and Friday leaves no support over the weekend.
3.2 Timekeeping goes live on the Monday that begins a pay period.
3.3 There is no more than one go-live, of any project, in any calendar week (Monday to Sunday).
4. Buildings and site access
Building
Address
Employees
Freezer rooms
GB1
2140 Bay Settlement Road, Green Bay
118
4
DP2
875 Heritage Parkway, De Pere
79
3
KK3
3300 Commerce Crossing, Kaukauna
46
2
Site access for contractors is arranged through operations@baysettlementcold.com with five working days of notice.
```

## Timekeeping\_Replacement\_Plan.docx

[Open the file](inputs/Timekeeping_Replacement_Plan.docx) · Word document, 38 KB

Project IS-2704. Lead: Abigail Luna, HR and Payroll Systems Analyst. Vendor: Shiftwell. Plan dated 11 November 2026.

Shiftwell replaces TimeKey for all 243 employees at Green Bay (GB1), De Pere (DP2) and Kaukauna (KK3). Two full pay periods are run in parallel before go-live. Dates below are 2027.

#### Task list

| **Task** | **Description**                                               | **Days** | **Start**  | **Finish** | **After**                      | **Staff and hours**                      | **Notes**                                                                                                            |
|----------|---------------------------------------------------------------|----------|------------|------------|--------------------------------|------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| TKP-01   | Kickoff with Shiftwell                                        | 2        | Mon 4 Jan  | Tue 5 Jan  |                                | Abigail Luna 6                           |                                                                                                                      |
| TKP-02   | Document pay rules                                            | 8        | Wed 6 Jan  | Fri 15 Jan | TKP-01                         | Abigail Luna 20, Alejandra Vargas 10     | Shift differential, freezer premium, weekly overtime                                                                 |
| TKP-03   | Shiftwell configures pay rules                                | 10       | Mon 18 Jan | Fri 29 Jan | TKP-02                         | Abigail Luna 8                           | Vendor work                                                                                                          |
| TKP-04   | Clean and load employee data                                  | 5        | Mon 18 Jan | Fri 22 Jan | TKP-02                         | Abigail Luna 10, Charles George 10       | 243 employees                                                                                                        |
| TKP-05   | Set up single sign-on                                         | 3        | Wed 6 Jan  | Fri 8 Jan  | TKP-01                         | Aaron Day 10                             |                                                                                                                      |
| TKP-06   | Install 9 time clocks at KK3, DP2 and GB1 (site installation) | 6        | Wed 6 Jan  | Wed 13 Jan | TKP-01                         | Malia Fuller 22                          | Clocks plug into the new switches, which arrive with the wireless installation at each site (WLS-08, WLS-11, WLS-14) |
| TKP-07   | Build interface to payroll and general ledger                 | 10       | Mon 1 Feb  | Fri 12 Feb | TKP-03                         | Tuan Shaw 36                             |                                                                                                                      |
| TKP-08   | Test pay rules                                                | 5        | Mon 1 Feb  | Fri 5 Feb  | TKP-03, TKP-04                 | Abigail Luna 12, Alejandra Vargas 12     |                                                                                                                      |
| TKP-09   | First parallel pay period                                     | 9        | Mon 15 Feb | Thu 25 Feb | TKP-05, TKP-06, TKP-07, TKP-08 | Abigail Luna 14, Alejandra Vargas 6      | Must start on the first day of a pay period. Results compared on the second Thursday                                 |
| TKP-10   | Second parallel pay period                                    | 9        | Mon 1 Mar  | Thu 11 Mar | TKP-09                         | Abigail Luna 14, Alejandra Vargas 6      | Must start on the first day of a pay period. Results compared on the second Thursday                                 |
| TKP-11   | Train supervisors on time approval                            | 5        | Fri 26 Feb | Thu 4 Mar  | TKP-09                         | Alejandra Vargas 18, Abigail Luna 4      | 31 supervisors                                                                                                       |
| TKP-12   | Go-live, Shiftwell timekeeping (go-live)                      | 1        | Mon 15 Mar | Mon 15 Mar | TKP-10, TKP-11                 | Abigail Luna 6, Tuan Shaw 3, Aaron Day 3 | Must start on the first day of a pay period. TimeKey contract ends 30 Jun 2027                                       |
| TKP-13   | Support first live pay period                                 | 9        | Tue 16 Mar | Mon 29 Mar | TKP-12                         | Abigail Luna 18                          | Starts the working day after go-live                                                                                 |
| TKP-14   | Close project                                                 | 2        | Tue 30 Mar | Wed 31 Mar | TKP-13                         | Abigail Luna 4, Alejandra Vargas 3       |                                                                                                                      |

#### Pay periods, first half of 2027

Pay periods run two weeks, Monday to the second Sunday. Parallel pay periods and the go-live must start on one of these Mondays:

4 January; 18 January; 1 February; 15 February; 1 March; 15 March; 29 March; 12 April; 26 April; 10 May; 24 May; 7 June; 21 June.

The two parallel pay periods need not be back to back.

## WMS\_Upgrade\_Plan\_v3.xlsx

[Open the file](inputs/WMS_Upgrade_Plan_v3.xlsx) · Excel workbook, 8 KB

**Sheet: Plan**

| WMS Upgrade to StowPoint 2026.1 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Project IS-2701   \|   Lead: Soo-ah Estrada   \|   Version 3, 12 November 2026   \|   Planned start 4 January 2027 |   |   |   |   |   |   |   |   |   |
| Task ID | Task name | Type | Duration (days) | Start | Finish | Predecessors | Work (h) | Resource names | Notes |
|   | 1  Initiate | Phase |   | 2027-01-04 | 2027-01-06 |   | 18 |   |   |
| WMS-01 | Project kickoff and scope confirmation | Task | 3 | 2027-01-04 | 2027-01-06 |   | 18 | Soo-ah Estrada \[12 h\]; Alejandra Vargas \[6 h\] |   |
|   | 2  Build | Phase |   | 2027-01-07 | 2027-02-17 |   | 216 |   |   |
| WMS-02 | Build test servers for release 2026.1 | Task | 5 | 2027-01-07 | 2027-01-13 | WMS-01 | 26 | Aaron Day \[18 h\]; Charles George \[8 h\] |   |
| WMS-03 | Copy production databases to test and run upgrade scripts | Task | 5 | 2027-01-14 | 2027-01-20 | WMS-02 | 20 | Charles George \[12 h\]; Soo-ah Estrada \[8 h\] | Three databases, one per site |
| WMS-04 | Configure slotting, lot control and catch-weight rules | Task | 15 | 2027-01-21 | 2027-02-10 | WMS-03 | 60 | Soo-ah Estrada \[60 h\] |   |
| WMS-05 | Rework pallet labels and custom reports | Task | 15 | 2027-01-21 | 2027-02-10 | WMS-03 | 36 | Charles George \[36 h\] | 41 reports, 9 label formats |
| WMS-06 | Rework billing and order interfaces for new release | Task | 15 | 2027-01-21 | 2027-02-10 | WMS-03 | 60 | Tuan Shaw \[60 h\] | Written against the new file layouts |
| WMS-07 | Set up handheld screens | Task | 5 | 2027-02-11 | 2027-02-17 | WMS-04 | 14 | Soo-ah Estrada \[14 h\] | Needs the 12 staged test units from the wireless project (WLS-07) |
|   | 3  Test | Phase |   | 2027-02-18 | 2027-03-17 |   | 130 |   |   |
| WMS-08 | System test | Task | 10 | 2027-02-18 | 2027-03-03 | WMS-05, WMS-06, WMS-07 | 60 | Alejandra Vargas \[36 h\]; Soo-ah Estrada \[24 h\] | 186 test scripts |
| WMS-09 | Correct defects and retest | Task | 5 | 2027-03-04 | 2027-03-10 | WMS-08 | 38 | Soo-ah Estrada \[16 h\]; Tuan Shaw \[12 h\]; Alejandra Vargas \[10 h\] |   |
| WMS-10 | User acceptance test with shift supervisors | Task | 5 | 2027-03-11 | 2027-03-17 | WMS-09 | 32 | Alejandra Vargas \[20 h\]; Soo-ah Estrada \[12 h\] | EDI maps must already be retested on the new release (EDI-13) |
|   | 4  Prepare deployment | Phase |   | 2027-03-04 | 2027-03-22 |   | 68 |   |   |
| WMS-11 | Build production servers | Task | 5 | 2027-03-04 | 2027-03-10 | WMS-08 | 24 | Aaron Day \[18 h\]; Charles George \[6 h\] |   |
| WMS-12 | Prepare training materials and quick-reference cards | Task | 5 | 2027-03-11 | 2027-03-17 | WMS-09 | 18 | Alejandra Vargas \[18 h\] | English and Spanish |
| WMS-13 | Mock cutover | Task | 3 | 2027-03-18 | 2027-03-22 | WMS-10, WMS-11 | 26 | Charles George \[10 h\]; Soo-ah Estrada \[10 h\]; Aaron Day \[6 h\] |   |
|   | 5  Kaukauna (KK3) | Phase |   | 2027-03-18 | 2027-04-01 |   | 70 |   |   |
| WMS-14 | Train Kaukauna staff (KK3) | Task | 4 | 2027-03-18 | 2027-03-23 | WMS-10, WMS-12 | 20 | Alejandra Vargas \[20 h\] | Start no more than ten working days before go-live |
| WMS-15 | Go-live, Kaukauna (KK3) | Go-live | 1 | 2027-03-24 | 2027-03-24 | WMS-13, WMS-14 | 18 | Soo-ah Estrada \[6 h\]; Tuan Shaw \[4 h\]; Charles George \[4 h\]; Aaron Day \[4 h\] | New release runs only on the new handhelds, so KK3 must be live on them first (WLS-10) |
| WMS-16 | Floor support, Kaukauna | Task | 5 | 2027-03-25 | 2027-04-01 | WMS-15 | 32 | Soo-ah Estrada \[22 h\]; Alejandra Vargas \[10 h\] | Starts the working day after go-live |
|   | 6  De Pere (DP2) | Phase |   | 2027-03-25 | 2027-04-09 |   | 74 |   |   |
| WMS-17 | Train De Pere staff (DP2) | Task | 5 | 2027-03-25 | 2027-04-01 | WMS-15 | 24 | Alejandra Vargas \[24 h\] | Start no more than ten working days before go-live |
| WMS-18 | Go-live, De Pere (DP2) | Go-live | 1 | 2027-04-02 | 2027-04-02 | WMS-16, WMS-17 | 18 | Soo-ah Estrada \[6 h\]; Tuan Shaw \[4 h\]; Charles George \[4 h\]; Aaron Day \[4 h\] | New release runs only on the new handhelds, so DP2 must be live on them first (WLS-13) |
| WMS-19 | Floor support, De Pere | Task | 5 | 2027-04-05 | 2027-04-09 | WMS-18 | 32 | Soo-ah Estrada \[22 h\]; Alejandra Vargas \[10 h\] | Starts the working day after go-live |
|   | 7  Green Bay (GB1) | Phase |   | 2027-04-05 | 2027-04-27 |   | 106 |   |   |
| WMS-20 | Train Green Bay staff (GB1) | Task | 6 | 2027-04-05 | 2027-04-12 | WMS-18 | 28 | Alejandra Vargas \[28 h\] | Start no more than ten working days before go-live. Three shifts |
| WMS-21 | Go-live, Green Bay (GB1) | Go-live | 1 | 2027-04-13 | 2027-04-13 | WMS-19, WMS-20 | 18 | Soo-ah Estrada \[6 h\]; Tuan Shaw \[4 h\]; Charles George \[4 h\]; Aaron Day \[4 h\] | New release runs only on the new handhelds, so GB1 must be live on them first (WLS-16) |
| WMS-22 | Floor support, Green Bay | Task | 10 | 2027-04-14 | 2027-04-27 | WMS-21 | 60 | Soo-ah Estrada \[44 h\]; Alejandra Vargas \[16 h\] | Starts the working day after go-live |
|   | 8  Close | Phase |   | 2027-04-28 | 2027-04-30 |   | 12 |   |   |
| WMS-23 | Retire old servers and close project | Task | 3 | 2027-04-28 | 2027-04-30 | WMS-22 | 12 | Aaron Day \[8 h\]; Soo-ah Estrada \[4 h\] |   |

## Wireless\_Handheld\_Plan\_v2.xlsx

[Open the file](inputs/Wireless_Handheld_Plan_v2.xlsx) · Excel workbook, 7 KB

**Sheet: Tasks**

| Freezer Wireless and Handheld Replacement (IS-2702) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Lead: Aaron Day.  Plan v2, 10 Nov 2026.  148 handhelds, 61 access points, three buildings. |   |   |   |   |   |   |   |   |   |   |
| ID | Stage | Task | Type | Days | Start | Finish | After | Malia Fuller (h) | Aaron Day (h) | Notes |
| WLS-01 | Design | Site surveys at KK3, DP2 and GB1 | Task | 5 | 2027-01-04 | 2027-01-08 |   | 18 |   |   |
| WLS-02 | Design | Final access point layout and heated enclosure count | Task | 3 | 2027-01-11 | 2027-01-13 | WLS-01 | 10 |   | Freezer rooms need heated enclosures |
| WLS-03 | Procure | Access points, switches and enclosures on order | Task | 15 | 2027-01-14 | 2027-02-03 | WLS-02 |   |   | Supplier lead time, no staff hours |
| WLS-04 | Build | Configure wireless controllers | Task | 5 | 2027-01-14 | 2027-01-20 | WLS-02 | 16 | 4 |   |
| WLS-05 | Build | Set up handheld device management | Task | 8 | 2027-01-04 | 2027-01-13 |   |   | 28 |   |
| WLS-06 | Procure | Receive 148 handhelds | Task | 1 | 2027-02-01 | 2027-02-01 |   |   | 3 | Supplier has confirmed delivery for 1 Feb 2027. Cannot start earlier |
| WLS-07 | Build | Stage 12 test units | Task | 2 | 2027-02-02 | 2027-02-03 | WLS-05, WLS-06 |   | 8 | Handed to the WMS team for screen setup |
| WLS-08 | Kaukauna | Install cabling and access points, Kaukauna (KK3) | Site installation | 5 | 2027-02-04 | 2027-02-10 | WLS-03, WLS-04 | 20 |   | Contractor: Fox Cities Structured Cabling |
| WLS-09 | Kaukauna | Stage Kaukauna handhelds (26) | Task | 3 | 2027-02-04 | 2027-02-08 | WLS-07 |   | 10 |   |
| WLS-10 | Kaukauna | Go-live, wireless and handhelds, Kaukauna (KK3) | Go-live | 1 | 2027-02-11 | 2027-02-11 | WLS-08, WLS-09 | 6 | 6 | Units run the current WMS release in terminal mode until the upgrade |
| WLS-11 | De Pere | Install cabling and access points, De Pere (DP2) | Site installation | 7 | 2027-02-12 | 2027-02-22 | WLS-10 | 28 |   | Contractor: Fox Cities Structured Cabling |
| WLS-12 | De Pere | Stage De Pere handhelds (44) | Task | 4 | 2027-02-09 | 2027-02-12 | WLS-09 |   | 14 |   |
| WLS-13 | De Pere | Go-live, wireless and handhelds, De Pere (DP2) | Go-live | 1 | 2027-02-23 | 2027-02-23 | WLS-11, WLS-12 | 6 | 6 |   |
| WLS-14 | Green Bay | Install cabling and access points, Green Bay (GB1) | Site installation | 10 | 2027-02-24 | 2027-03-09 | WLS-13 | 42 |   | Contractor: Fox Cities Structured Cabling. Freezers 1 to 4, then dock |
| WLS-15 | Green Bay | Stage Green Bay handhelds (66) | Task | 5 | 2027-02-15 | 2027-02-19 | WLS-12 |   | 20 |   |
| WLS-16 | Green Bay | Go-live, wireless and handhelds, Green Bay (GB1) | Go-live | 1 | 2027-03-10 | 2027-03-10 | WLS-14, WLS-15 | 6 | 6 |   |
| WLS-17 | Close | Signal check in all freezers and corrections | Task | 5 | 2027-03-11 | 2027-03-17 | WLS-16 | 18 |   |   |
| WLS-18 | Close | Wipe and return leased scanners | Task | 3 | 2027-03-11 | 2027-03-15 | WLS-16 |   | 8 | Lease L-20931 ends 28 May 2027 |
|   |   | Total hours |   |   |   |   |   | 170 | 113 |   |
