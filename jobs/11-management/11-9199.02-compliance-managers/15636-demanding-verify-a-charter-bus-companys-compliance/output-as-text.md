# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Federal\_Safety\_Monitoring\_Check\_2026-07-14.xlsx

[Open the file](output/Federal_Safety_Monitoring_Check_2026-07-14.xlsx) · Excel workbook, 147 KB

**Sheet: 1 Coverage**

| Federal safety monitoring: what covers what, what was tested, what was found |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Position on July 14, 2026. Hours of service tested June 8 to July 12, 2026. "Line" is the Schedule C line. "Tab" is where the detail sits in this workbook. |   |   |   |   |   |   |   |   |   |   |   |
| Result: COVERED = system fits the rule and no gap found. PARTLY = right rule, named people, vehicles or dates missed. GAP = no system, wrong limit, or nobody reads it. State PUC and ADA items are excluded (with counsel). |   |   |   |   |   |   |   |   |   |   |   |
| Line | Area | Federal rule | Who or what it applies to | System | What the rule requires | What the system does now | What was tested | What was found | Result | Records | Tab |
| 1 | Hours of service: daily and weekly limits | 49 CFR 395.5(a), (b) | Coach operators D-101 to D-122 (22) | RouteLedger | 10 h driving and 15 h on duty after 8 h off; 70 h on duty in 8 days; no restart for passenger carriers | Rule set is US\_PROPERTY\_70\_8: 11 h driving, 14 h elapsed, 10 h off, 34 h restart. Correct day start (midnight) and 70/8 cycle, wrong limits | Recalculated every duty period June 8 to July 12 from the log export, paper logs and dispatch runs, looking back to June 1. Re-ran the property rules and matched all 43 alerts to the minute | 12 violations by 12 drivers. RouteLedger alerted on none of the limits exceeded | GAP | account\_settings.json "hours\_ruleset"; duty\_status.csv; alert\_log.csv | 3 to 6 |
| 1 | Hours of service: daily and weekly limits | 49 CFR 395.5, 395.1(e)(1) | Minibus operators V-201 to V-204 (4), units M-1 to M-4 | None. PunchPoint records hours but checks no limit | Same limits. Minibuses carry 9 or more people with the driver, for direct payment, and weigh 14,500 lb, so the operators are covered | Records clock-in and clock-out only. Driving time is not recorded | All 78 punches against 15 h and 70 h in 8 days. Driving time tested from CoachBoard planned hours, the only source | No limit exceeded on these records. Longest day 14:41 (V-201, June 29). Highest 8-day total 56:04 (V-202, July 1). Highest planned driving 7.3 h. No one monitors this | GAP | minibus\_timeclock.csv; CoachBoard Runs | 4, 8 |
| 1 | Hours of service: daily and weekly limits | 49 CFR 395.5, 395.8(a) | Office and shop staff who drive: S-001, S-031 | None. No RouteLedger login | Same limits. All other paid work counts toward the 15 h and 70 h | Nothing is recorded as driver hours | Vehicle data for the July 4 run and four road tests | S-001 drove 2:34 on July 4 (unit 1103). Full duty hours unknown, so the limits cannot be tested. S-031 drove 2:04 in four road tests (WO-7741, 7744, 7747, 7750); shop hours were not supplied | GAP | unidentified\_driving.csv UD-2282, 2287, 2289, 2291 to 2295; Manual s.3, s.8 | 4, 7 |
| 1 | Hours alerts reach a responsible person | Schedule C line 1 | All logged drivers | RouteLedger alerts by e-mail | A responsible person is alerted | Sole recipient is safetydesk@, which has no members and was closed April 3, 2026. Tablet pop-up, escalation and weekly digest are off | Alert log against the mailbox list | 40 alerts June 8 to July 12 (12 driving, 28 window). 0 acknowledged | GAP | account\_settings.json "alerts"; Mailboxes row 5; alert\_log.csv | 6 |
| 2 | Electronic logging device fitted | 49 CFR 395.8(a)(1), 395.22 | Coaches 1101 to 1115 (15) | RouteLedger RL-200 | A registered, working device for each driver who must keep logs | 15 devices installed | Device list, last contact, state | 14 of 15 OK and in contact on July 14 | PARTLY | account\_settings.json "devices" | 9 |
| 2 | Electronic logging device malfunction | 49 CFR 395.34(d) | Unit 1107 | RouteLedger ticket RT-66120 | Repair or replace within 8 days of discovery | Power malfunction reported June 19, 7:21 PM by D-114. Limit was June 27. No extension request in the records | Device record, dispatch runs, shop binder | Still open on July 14. Replacement delivered June 24, waiting for administrator approval (S-002). 9 runs since June 19, 5 of them after June 27 | GAP | account\_settings.json; vendor letter s.1; Paper\_logs pp. 1 to 8; CoachBoard Runs | 7, 9 |
| 2 | Electronic logging device needed on minibuses | 49 CFR 395.8(a)(1)(iii), 395.1(e)(1) | Minibus operators (4) | None | A driver who needs logs on more than 8 days in any 30 must use a device. A log is needed on any day that ends away from the yard or runs past 14 h | No device on M-1 to M-4 | Each punch day against the short-haul conditions | V-201 needed logs on 10 days, June 11 to July 3. The 9th day, June 29, is over the limit. V-202: 5 days. V-203 and V-204: none | GAP | minibus\_timeclock.csv; Units tab | 8 |
| 2 | Electronic logging: office and shop staff | 49 CFR 395.8(a)(1)(iii) | S-001, S-031 | None | No device needed at 8 log days or fewer in 30, but a time record or paper log is | No login, no time record for S-001 | Vehicle data | One driving day (S-001) and four (S-031). No device needed. S-001 has no record of duty for July 4 | PARTLY | UD-2291 to 2294; Manual s.3 | 7 |
| 3 | Unidentified driving reviewed | 49 CFR 395.32(c) | Coaches 1101 to 1115 | RouteLedger | Review each event; assign it to the driver or explain it | Closes every event after 72 h as "Yard move". Next-driver prompt is off | All 15 events matched to dispatch runs, work orders and the next driver's odometer | 10 of 15 were not yard moves (218 miles). Vendor letter shows "15 closed, 0 open" | GAP | unidentified\_driving.csv; account\_settings.json "unidentified\_driving" | 7 |
| 4 | Logs kept 6 months, with back-up copy | 49 CFR 395.8(k)(1), 395.22(i) | Coach operators | RouteLedger | 6 months, plus a copy on a separate device | 90 days, purged nightly at 2:00 AM. No second copy, no scheduled export | Oldest log held and storage settings | Oldest log is April 15, 2026. January 14 to April 14, 2026 is gone and cannot be recovered. One more day is lost each night | GAP | account\_settings.json "storage"; vendor letter s.3; Manual s.3 | 13 |
| 4 | Paper logs on file | 49 CFR 395.8, 395.34(a) | Unit 1107 drivers D-103, D-105, D-116 | Shop binder | A log for every day; 6 months | One paper binder, scanned when the office asks | 8 binder pages against 9 runs after June 19. Each page re-added: all total 24 h | No log for D-116 on July 2, run 42122 to Princeton | GAP | Paper\_logs pp. 1 to 8; CoachBoard run 42122 | 7 |
| 4 | Duty records for minibus operators | 49 CFR 395.1(e)(1), 395.8 | V-201 to V-204 | PunchPoint | Short-haul days: start, end and total hours, kept 6 months. Other days: a full log | Keeps punches 3 years | 78 punches; totals re-added, no errors | Short-haul days are recorded. 15 days that needed a full log have none (V-201 ten, V-202 five). S-010 edited 4 punches, 3 of them in the period, with no reason shown | PARTLY | minibus\_timeclock.csv; Systems row 6 | 8 |
| 5 | Daily vehicle inspection reports: coaches | 49 CFR 396.11(a) | Coaches 1101 to 1115 | RouteLedger eDVIR | A report for every passenger vehicle every day it is driven, defect or not | Sends a report only when a defect is found. No-defect reports are skipped | Reports received against coach-days driven | 13 received for 436 coach-days. 423 missing | GAP | FleetTend DVIR tab; account\_settings.json "edvir"; CoachBoard Runs | 9, 10 |
| 5 | Daily vehicle inspection reports: minibuses | 49 CFR 396.11(a) | M-1 to M-4 | None. Word of mouth or text | Same | No report exists | Minibus-days driven | 0 received for 66 minibus-days | GAP | Manual s.6; CoachBoard Runs | 9 |
| 5 | Safety defects repaired before next use | 49 CFR 396.11(a)(3), 396.13 | All vehicles | FleetTend work orders, phone call to dispatch | Certify the repair before the vehicle is driven again | Dispatch block on open defects is off | 13 reports traced to work order, closing date and next run | Unit 1101 ran June 23, 24, 25 and 26 with a service brake air leak open (DV-9050, WO-7717), and again on June 27, the closing date. 11 others closed before the next run. Unit 1103 cup holder is open, not a safety item | GAP | DVIR and Work orders tabs; duty\_status.csv unit 1101 | 10 |
| 6 | Annual inspection | 49 CFR 396.17 | All 19 vehicles | FleetTend PM-C | Every 12 months | 365 days | Last completed date, all 19 | All current. Next due: unit 1101, September 12, 2026 | COVERED | FleetTend PM schedule and history | 9 |
| 6 | Emergency exits: push-out windows, emergency doors, door marker lamps | 49 CFR 396.3(a)(2) | Coaches 1101 to 1115 | FleetTend PM-D | At least every 90 days | Set to 180 days. FleetTend prints "overdue items: 0" | Last PM-D against 90 days | 11 coaches past 90 days. 1103, 1108, 1111 and 1113 are within it; 1113 is due July 27 | GAP | FleetTend PM schedule and history, PM-D | 9 |
| 6 | Emergency exits | 49 CFR 396.3(a)(2) | M-1 to M-4 | None | At least every 90 days | No PM-D line on any minibus | PM schedule | Not scheduled, no record. The files do not list which exits each minibus has | GAP | FleetTend PM schedule rows 93 to 108 | 9 |
| 7 | Driver file, license, medical certificate, record review | 49 CFR 391.25, 391.45, 391.51 | Coach operators (22) | DriverVault | Track all three dates | Status follows license expiry only | Each of 66 dates against July 14 | D-119 medical certificate expired June 30. File shows "Complete". D-119 drove July 4, 5, 6, 7, 8 and 10. The other 65 dates are current | GAP | DriverVault files tab row 21; CoachBoard Runs | 11 |
| 7 | Driver file | 49 CFR 391.51 | V-201 to V-204, S-001, S-031 (6) | None. License copies of V operators in a cabinet | Same | 22 seats, all coach operators | Roster against DriverVault | No file, medical certificate or record review for any of the six | GAP | Roster; DriverVault; Manual s.9 | 11 |
| 7 | Commercial license for the vehicle driven | 49 CFR 383.23, 383.37, 383.91 | Unit M-4 (15 seats plus driver = 16) | None. CoachBoard does not check licenses | Commercial license with passenger endorsement for 16 or more people with the driver | Any minibus operator may be put on any M unit | Seats and drivers for all minibus runs | V-204 (Class C, no endorsement) drove M-4 on June 14, 19, 27 and July 4. M-1 to M-3 seat 15 with the driver and do not need one. All 22 coach operators, S-001 and S-031 hold Class A or B with P | GAP | Units tab; Roster; CoachBoard Runs; Manual s.2 | 8, 11 |
| 8 | Random testing pool | 49 CFR 382.305 | Coach operators (22) | Keystone consortium | Every commercial-license driver in the pool | Office sends names of new coach operators | Roster against Q3 pool list | 21 of 22. D-122 (hired May 28, driving since June 4) is missing | PARTLY | Testing pool Q3; Roster | 11 |
| 8 | Random testing pool | 49 CFR 382.305 | S-001, S-031, V-204 | None | Same, for anyone who drives a coach or M-4 | Only coach operators are sent | Same | None of the three is in the pool | GAP | Testing pool Q3; Manual s.9 | 11 |
| 8 | Random testing rates | 49 CFR 382.305(b) | Consortium pool | Keystone consortium | 50% drug and 10% alcohol in the year | Quarterly, combined pool | 331 drug and 69 alcohol tests on 1,184 average drivers to June 30 | 28.0% and 5.8% at mid-year. On pace for both rates | COVERED | Testing pool Q3 row 2 | 11 |
| 9 | Clearinghouse annual query | 49 CFR 382.701(b) | Coach operators on staff more than a year (20) | Keystone consortium | At least once a year | Batch once a year. Next batch booked September 1, 2026 | Last query date against July 14 | D-107 overdue since May 28, 2026. The other 19 are current on July 14 but run out on July 21, before the signing date | PARTLY | Clearinghouse queries tab | 11 |
| 9 | Clearinghouse pre-employment query | 49 CFR 382.701(a) | New hires D-121, D-122; also S-001, S-031, V-204 | Keystone consortium | Full query before first commercial-vehicle driving | Run on request | Query type against hire date | D-121 full query, correct. D-122 got a limited query (May 26), not a full one. None for S-001, S-031, V-204 | PARTLY | Clearinghouse queries tab | 11 |
| 10 | Accident register | 49 CFR 390.5, 390.15(b) | All vehicles | FleetTend incident file | Every accident with a death, an injury treated away from the scene, or a vehicle towed for disabling damage | Office decides each case | 4 incidents in the last 12 months against the definition | IN-25-04 is the only recordable accident and is on the register. The other three are correctly off it. Older years were not in the export | COVERED | FleetTend Incidents tab | 10 |

**Sheet: 2 Schedule C answers**

| Schedule C lines 1 to 10: answer on July 14 and what could change by July 24 |   |   |   |   |
|---|---|---|---|---|
| The form says to answer as things stand on the date of signing. The July 14 answers must be retested on July 23. The last column is a forecast, not an answer, and holds only if the dated actions in tab 13 are finished and checked. |   |   |   |   |
| Judgment calls. Line 7: DriverVault holds all three dates, but its status reads only one, so it does not measure the full requirement. Line 2: the devices are the right system and 14 of 15 coaches have one working, so the gaps are listed as exceptions. |   |   |   |   |
| Line | Requirement | Answer July 14, 2026 | Main reason | Possible answer July 24 if actions are done |
| 1 | Hours of service | NOT IN PLACE | Wrong rule set (property). Nobody receives the alerts. 6 people who drive are outside it. | With exceptions |
| 2 | Electronic logging | IN PLACE WITH EXCEPTIONS | Unit 1107 since June 19; V-201 since June 29. | With exceptions (V-201 until August 11) |
| 3 | Unidentified driving | NOT IN PLACE | Events close themselves as "Yard move". Nobody reviews them. | With exceptions or in place, after one week of reviews |
| 4 | Hours records | NOT IN PLACE | 90 days held, 6 months required. No back-up copy. | With exceptions (January 14 to April 14 logs lost) |
| 5 | Driver vehicle inspection reports | NOT IN PLACE | Defect-only reports on coaches, none on minibuses. Unit 1101 ran with an open brake defect. | With exceptions or in place, after one week of matched reports |
| 6 | Vehicle inspections | NOT IN PLACE | Annual inspections are current. Emergency exits are set to 180 days, not 90, and minibuses are not scheduled. | In place, if all 16 exit inspections are done |
| 7 | Driver qualification | NOT IN PLACE | Status checks license expiry only, so D-119's expired medical certificate shows "Complete". 6 people have no file. | With exceptions (six files complete August 7) |
| 8 | Drug and alcohol testing | IN PLACE WITH EXCEPTIONS | Not in the pool: D-122, S-001, S-031, V-204. | In place only if every stood-down driver is cleared, otherwise with exceptions |
| 9 | Clearinghouse | IN PLACE WITH EXCEPTIONS | D-107 overdue; D-122 wrong query; S-001, S-031, V-204 none. 19 more run out July 21. | In place only if every query is back, otherwise with exceptions |
| 10 | Accident register | IN PLACE | One recordable accident in 12 months, and it is on the register. | In place |

**Sheet: 3 HOS violations**

| Hours-of-service violations, June 8 to July 12, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 violations by 12 drivers: 6 over 10 hours driving, 4 driving after 15 hours on duty, 2 driving after 70 hours in 8 days. Log sequence numbers point to the RouteLedger export. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Planning pattern: the six runs planned at 9.5 hours driving or more (41527, 41738, 41778, 41960, 42059, 42135) are the six 10-hour violations. The three New York charters parked in Lot K (41565, 41827, 42177), planned at 8.6 hours, are three of the four 15-hour violations. Every other run in the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Driver | Date | Unit | Run | Limit exceeded | Limit | Total worked against it | Total over limit | Driven past the limit | Limit reached at | Total on the log as filed | Visible on the log as filed? | Did RouteLedger alert on this limit? | Why | Driver confirmation still needed |
| 1 | D-104 | 2026-06-13 | 1103 | 41527 | 10 hours driving after 8 consecutive hours off, 49 CFR 395.5(a)(1) | 10:00:00 | 10:38:00 | 0:38:00 | 0:38:00 | 2026-06-13 19:44 | 10:38:00 | Yes | No. No alert of any kind. | Three-stop tour planned at 9.5 h. Log alone shows it. | None |
| 2 | D-102 | 2026-06-14 | 1101 | 41565 | Driving after 15 hours on duty, 49 CFR 395.5(a)(2) | 15:00:00 | 16:43:00 | 1:43:00 | 1:25:00 | 2026-06-14 22:30 | 11:13:00 | No | No. AL-58151 (9:30 PM) was a 14 h window alert, a limit that does not apply, sent to the closed mailbox. | Log shows Lot K layover off duty (5:30). Lot K is attended: the driver stays with the coach, so it is on duty (Manual s.4, code ATT). | D-102 to confirm staying with the coach |
| 3 | D-111 | 2026-06-20 | 1108 | 41738 | 10 hours driving after 8 consecutive hours off, 49 CFR 395.5(a)(1) | 10:00:00 | 10:52:00 | 0:52:00 | 0:52:00 | 2026-06-20 18:38 | 10:52:00 | Yes | No. No alert of any kind. | Boston then Burlington, planned at 9.8 h. Log alone shows it. | None |
| 4 | D-113 | 2026-06-21 | 1102 | 41778 | 10 hours driving after 8 consecutive hours off, 49 CFR 395.5(a)(1) | 10:00:00 | 10:45:00 | 0:45:00 | 0:45:00 | 2026-06-21 20:15 | 9:05:00 | No | No. No alert of any kind. | Group dropped in Atlantic City; driver logged the 1:40 return to the yard as personal conveyance (PC). Run sheet says the coach returns empty to the yard, so it is driving (Manual s.5). | None: coach and route are on the log |
| 5 | D-114 | 2026-06-21 | 1109 | 41770 | Driving after 70 hours on duty in 8 consecutive days, 49 CFR 395.5(b)(2) | 2 days, 22:00:00 | 3 days, 3:00:00 | 5:00:00 | 3:28:00 | 2026-06-21 14:15 | 3 days, 3:00:00 | Yes | No. No alert of any kind. | Penn Treaty tour week, June 15 to 21, with June 18 off. RouteLedger cleared the week with a 34 h restart that passenger carriers do not have. | None |
| 6 | D-120 | 2026-06-22 | 1106 | 41827 | Driving after 15 hours on duty, 49 CFR 395.5(a)(2) | 15:00:00 | 16:01:00 | 1:01:00 | 0:43:00 | 2026-06-23 00:30 | 10:35:00 | No | No. AL-58200 (11:30 PM) was a 14 h window alert, a limit that does not apply, sent to the closed mailbox. | Log shows Lot K layover off duty (5:26). On duty, as for D-102. | D-120 to confirm staying with the coach |
| 7 | D-105 | 2026-06-26 | 1111 | 41930 | Driving after 70 hours on duty in 8 consecutive days, 49 CFR 395.5(b)(2) | 2 days, 22:00:00 | 3 days, 5:45:00 | 7:45:00 | 4:57:00 | 2026-06-26 08:45 | 1 day, 6:30:00 | No | No. No alert of any kind. | Four long days on paper logs for unit 1107 (June 22 to 25, 47:15) never reached RouteLedger. | None |
| 8 | D-115 | 2026-06-27 | 1110 | 41960 | 10 hours driving after 8 consecutive hours off, 49 CFR 395.5(a)(1) | 10:00:00 | 10:47:00 | 0:47:00 | 0:47:00 | 2026-06-27 20:08 | 10:47:00 | Yes | No. No alert of any kind. | Log claims adverse driving conditions. The closure plan was issued June 22 and was in the planned time, so the exception does not apply (395.2, 395.1(b)(1)). | None |
| 9 | D-106 | 2026-06-30 | 1109 | 42059 | 10 hours driving after 8 consecutive hours off, 49 CFR 395.5(a)(1) | 10:00:00 | 10:28:00 | 0:28:00 | 0:28:00 | 2026-06-30 21:25 | 9:10:00 | No | No. No alert of any kind. | Driver logged out in Wilmington at 7:22 PM. Unit 1109 was driven 51 miles to the yard, 8:35 to 9:53 PM (UD-2288). Run sheet: coach back to yard tonight. | D-106 to confirm driving unit 1109 home |
| 10 | D-117 | 2026-07-03 | 1112 | 42135 | 10 hours driving after 8 consecutive hours off, 49 CFR 395.5(a)(1) | 10:00:00 | 10:24:00 | 0:24:00 | 0:24:00 | 2026-07-03 19:43 | 10:24:00 | Yes | No. No alert of any kind. | Gettysburg, Harrisburg, New York drop, planned at 9.8 h. Log alone shows it. | None |
| 11 | D-109 | 2026-07-04 | 1114 | 42177 | Driving after 15 hours on duty, 49 CFR 395.5(a)(2) | 15:00:00 | 16:37:00 | 1:37:00 | 1:19:00 | 2026-07-04 22:45 | 11:13:00 | No | No. AL-58319 (9:45 PM) was a 14 h window alert, a limit that does not apply, sent to the closed mailbox. | Log shows Lot K layover off duty (5:24). On duty, as for D-102. | D-109 to confirm staying with the coach |
| 12 | D-118 | 2026-07-05 | 1113 | 42200 | Driving after 15 hours on duty, 49 CFR 395.5(a)(2) | 15:00:00 | 15:40:00 | 0:40:00 | 0:40:00 | 2026-07-05 22:05 | 14:05:00 | No | No. No alert of any kind. | Driver logged the 1:35 return from Hershey as personal conveyance. Run sheet says the coach returns empty to the yard, so it is driving. Day was 14:05 on duty before it. | None: coach and route are on the log |
| Looked at and not counted as violations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | D-108 | June 25 | Unit 1105, run 41890. Drove 11:18 (on duty 12:50). The coach left Washington at 1:39 PM; the I-95 fire was reported at 3:05 PM. The adverse-driving exception allows 12 h driving and 17 h on duty, so this is not a violation. RouteLedger raised AL-58214 and AL-58221 that night. The log note says 49 … |   |   |   |   |   |   |   |   |   |   |   |   |
|   | D-110 | June 29 | Unit 1104, run 42029. Return from New Hope logged as personal conveyance; it is driving. Counted that way, D-110 drove 3:29 and was on duty 4:48, within every limit. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | D-116 | July 2 | Unit 1107, run 42122. No log exists. The 10 h and 15 h limits cannot be tested. The 70 h limit could not have been reached: even with 24 h added, the highest 8-day total stays below 70. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | S-001 | July 4 | Unit 1103, run 42185. No log exists. Vehicle data shows 2:34 driving. On-duty total unknown. |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 4 HOS by driver**

| Hours of service by driver, June 8 to July 12, 2026 (28 people) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Limits: 10:00 driving, 15:00 on duty, 70:00 in 8 days. Coach figures are after the corrections listed. 8-day totals use calendar days from midnight and look back to June 1. |   |   |   |   |   |   |   |   |   |
| Formulas read tab 5 (coach operators) and tab 8 (minibus operators). |   |   |   |   |   |   |   |   |   |
| Driver | Job | Hours record | Duty periods tested | Most driving | Most on duty | Highest 8-day total | Violations | Result | Corrections and records |
| D-101 | Coach operator | RouteLedger | 20 | 7:41:00 | 10:20:00 | 1 day, 22:18:00 | 0 | No violation | Lot K layover June 22 counted on duty |
| D-102 | Coach operator | RouteLedger | 18 | 9:07:00 | 16:43:00 | 1 day, 18:02:00 | 1 | Drove after 15 h on duty, June 14 | Lot K layover June 14 counted on duty |
| D-103 | Coach operator | RouteLedger and paper | 18 | 8:24:00 | 10:14:00 | 1 day, 22:04:00 | 0 | No violation | Paper log 6/28 (binder p. 1) added; Paper log 7/5 (binder p. 2) added |
| D-104 | Coach operator | RouteLedger | 20 | 10:38:00 | 12:13:00 | 2 days, 1:29:00 | 1 | Over 10 h driving, June 13 | Lot K layover June 27 counted on duty |
| D-105 | Coach operator | RouteLedger and paper | 18 | 7:45:00 | 12:00:00 | 3 days, 5:45:00 | 1 | Drove after 70 h in 8 days, June 26 | Paper log 6/22 (binder p. 3) added; Paper log 6/23 (binder p. 4) added; Paper log 6/24 (binder p. 5) added; Paper log 6/25 (binder p. 6) added; Paper log 7/9 (binder p. 7) added |
| D-106 | Coach operator | RouteLedger | 21 | 10:28:00 | 11:50:00 | 1 day, 17:17:00 | 1 | Over 10 h driving, June 30 | UD-2288 June 30 added |
| D-107 | Coach operator | RouteLedger | 19 | 6:40:00 | 10:19:00 | 1 day, 19:02:00 | 0 | No violation | Lot K layover July 4 counted on duty |
| D-108 | Coach operator | RouteLedger | 20 | 11:18:00 | 12:50:00 | 1 day, 16:59:00 | 0 | No violation (adverse conditions, June 25) | None needed |
| D-109 | Coach operator | RouteLedger | 21 | 9:07:00 | 16:37:00 | 1 day, 22:03:00 | 1 | Drove after 15 h on duty, July 4 | Lot K layover July 4 counted on duty |
| D-110 | Coach operator | RouteLedger | 21 | 6:38:00 | 10:01:00 | 1 day, 22:27:00 | 0 | No violation | PC June 29 counted as driving |
| D-111 | Coach operator | RouteLedger | 19 | 10:52:00 | 12:39:00 | 1 day, 18:22:00 | 1 | Over 10 h driving, June 20 | None needed |
| D-112 | Coach operator | RouteLedger | 21 | 6:50:00 | 9:32:00 | 1 day, 18:33:00 | 0 | No violation | Lot K layover June 14 counted on duty |
| D-113 | Coach operator | RouteLedger | 18 | 10:45:00 | 12:10:00 | 1 day, 19:57:00 | 1 | Over 10 h driving, June 21 | PC June 21 counted as driving |
| D-114 | Coach operator | RouteLedger | 21 | 8:20:00 | 13:00:00 | 3 days, 3:00:00 | 1 | Drove after 70 h in 8 days, June 21 | None needed |
| D-115 | Coach operator | RouteLedger | 21 | 10:47:00 | 12:32:00 | 1 day, 19:17:00 | 1 | Over 10 h driving, June 27 | None needed |
| D-116 | Coach operator | RouteLedger and paper | 20 | 7:52:00 | 9:29:00 | 1 day, 22:08:00 | 0 | No violation on records held; July 2 not testable | Paper log 6/30 (binder p. 8) added; July 2: no log, run 42122 |
| D-117 | Coach operator | RouteLedger | 21 | 10:24:00 | 11:51:00 | 1 day, 21:43:00 | 1 | Over 10 h driving, July 3 | None needed |
| D-118 | Coach operator | RouteLedger | 17 | 8:05:00 | 15:40:00 | 1 day, 20:17:00 | 1 | Drove after 15 h on duty, July 5 | Lot K layover June 25 counted on duty; PC July 5 counted as driving |
| D-119 | Coach operator | RouteLedger | 21 | 7:50:00 | 10:09:00 | 1 day, 19:19:00 | 0 | No violation | UD-2284 June 23 added |
| D-120 | Coach operator | RouteLedger | 19 | 8:29:00 | 16:01:00 | 1 day, 21:56:00 | 1 | Drove after 15 h on duty, June 22 | Lot K layover June 22 counted on duty |
| D-121 | Coach operator | RouteLedger | 20 | 8:02:00 | 10:39:00 | 1 day, 22:27:00 | 0 | No violation | Lot K layover June 19 counted on duty |
| D-122 | Coach operator | RouteLedger | 20 | 7:43:00 | 10:15:00 | 1 day, 21:09:00 | 0 | No violation | None needed |
| V-201 | Minibus operator | PunchPoint | 19 | 6:12:00 | 14:41:00 | 2 days, 7:19:00 | 0 | No violation on records held | Driving is the CoachBoard plan, not a record. 10 days needed a log and have none |
| V-202 | Minibus operator | PunchPoint | 18 | 7:18:00 | 14:22:00 | 2 days, 8:04:00 | 0 | No violation on records held | Driving is the CoachBoard plan, not a record. 5 days needed a log and have none |
| V-203 | Minibus operator | PunchPoint | 17 | 7:18:00 | 13:31:00 | 2 days, 2:27:00 | 0 | No violation on records held | Driving is the CoachBoard plan, not a record |
| V-204 | Minibus operator | PunchPoint | 12 | 3:24:00 | 11:24:00 | 1 day, 17:41:00 | 0 | No violation on records held | Driving is the CoachBoard plan, not a record |
| S-001 | President, covers runs | None | 1 | 2:34:00 |   |   |   | Not testable | July 4, unit 1103, run 42185. Driving from UD-2291 to 2294. No record of hours on duty |
| S-031 | Mechanic, road tests | None | 4 | 0:36:00 |   |   |   | Not testable | June 19, June 25, July 3, July 10. Longest single road test shown. Shop hours not supplied |
| Total |   |   | 505 |   |   |   | 12 |   |   |

**Sheet: 5 Duty periods**

| Every coach duty period that started June 8 to July 12, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A duty period runs until 8 consecutive hours off duty. "As filed" is the RouteLedger log untouched. "Corrected" adds paper logs, unlogged driving and misused codes, as named in the Source column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns J, L and N are formulas. Columns K and M come from a minute-by-minute run through the log: driving done after the limit was reached. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Driver | On duty | Released | Unit | Driving as filed | On duty as filed | Driving corrected | On duty corrected | Driving limit | Over driving limit | Driving after 15 h on duty | 8-day total | Driving after 70 h | Result | Source and corrections | Log sequence |
| D-101 | 2026-06-08 07:53 | 2026-06-08 19:10 | 1101 | 5:41:00 | 9:29:00 | 5:41:00 | 9:29:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 6:35:00 | 0:00:00 | OK | RouteLedger log | 300501 to 300564 |
| D-101 | 2026-06-10 05:53 | 2026-06-10 15:10 | 1112 | 4:43:00 | 7:37:00 | 4:43:00 | 7:37:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 6:14:00 | 0:00:00 | OK | RouteLedger log | 300570 to 300621 |
| D-101 | 2026-06-11 08:27 | 2026-06-11 20:19 | 1109 | 4:47:00 | 6:25:00 | 4:47:00 | 6:25:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 5:02:00 | 0:00:00 | OK | RouteLedger log | 300627 to 300654 |
| D-101 | 2026-06-12 10:20 | 2026-06-12 21:47 | 1113 | 4:51:00 | 6:29:00 | 4:51:00 | 6:29:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 11:31:00 | 0:00:00 | OK | RouteLedger log | 300660 to 300687 |
| D-101 | 2026-06-15 09:47 | 2026-06-15 17:54 | 1103 | 2:40:00 | 4:28:00 | 2:40:00 | 4:28:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 10:28:00 | 0:00:00 | OK | RouteLedger log | 300693 to 300720 |
| D-101 | 2026-06-16 06:29 | 2026-06-16 17:48 | 1109 | 6:04:00 | 9:18:00 | 6:04:00 | 9:18:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 10:17:00 | 0:00:00 | OK | RouteLedger log | 300726 to 300789 |
| D-101 | 2026-06-18 07:38 | 2026-06-18 20:16 | 1114 | 5:31:00 | 7:11:00 | 5:31:00 | 7:11:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 9:51:00 | 0:00:00 | OK | RouteLedger log | 300795 to 300822 |
| D-101 | 2026-06-21 07:04 | 2026-06-21 18:14 | 1111 | 5:41:00 | 9:14:00 | 5:41:00 | 9:14:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 6:11:00 | 0:00:00 | OK | RouteLedger log | 300828 to 300891 |
| D-101 | 2026-06-22 11:40 | 2026-06-22 21:55 | 1103 | 3:09:00 | 4:57:00 | 3:09:00 | 10:15:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 16:26:00 | 0:00:00 | OK | RouteLedger log; Lot K layover counted on duty | 300897 to 300924 |
| D-101 | 2026-06-23 07:25 | 2026-06-23 19:25 | 1104 | 6:27:00 | 10:20:00 | 6:27:00 | 10:20:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 22:18:00 | 0:00:00 | OK | RouteLedger log | 300930 to 300993 |
| D-101 | 2026-06-24 08:58 | 2026-06-24 19:01 | 1102 | 5:02:00 | 6:43:00 | 5:02:00 | 6:43:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 19:43:00 | 0:00:00 | OK | RouteLedger log | 300999 to 301026 |
| D-101 | 2026-06-28 08:28 | 2026-06-28 20:46 | 1103 | 6:42:00 | 8:33:00 | 6:42:00 | 8:33:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 21:05:00 | 0:00:00 | OK | RouteLedger log | 301032 to 301059 |
| D-101 | 2026-06-29 08:48 | 2026-06-29 17:20 | 1108 | 3:16:00 | 5:12:00 | 3:16:00 | 5:12:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 17:03:00 | 0:00:00 | OK | RouteLedger log | 301065 to 301092 |
| D-101 | 2026-07-01 09:35 | 2026-07-01 19:22 | 1111 | 3:23:00 | 5:07:00 | 3:23:00 | 5:07:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 1:35:00 | 0:00:00 | OK | RouteLedger log | 301098 to 301125 |
| D-101 | 2026-07-02 07:29 | 2026-07-02 16:22 | 1103 | 3:25:00 | 5:01:00 | 3:25:00 | 5:01:00 | 10:00:00 | 0:00:00 | 0:00:00 | 23:53:00 | 0:00:00 | OK | RouteLedger log | 301131 to 301158 |
| D-101 | 2026-07-03 07:06 | 2026-07-03 18:03 | 1114 | 5:50:00 | 9:22:00 | 5:50:00 | 9:22:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 9:15:00 | 0:00:00 | OK | RouteLedger log | 301164 to 301227 |
| D-101 | 2026-07-05 05:54 | 2026-07-05 17:17 | 1108 | 5:19:00 | 8:32:00 | 5:19:00 | 8:32:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 17:47:00 | 0:00:00 | OK | RouteLedger log | 301233 to 301296 |
| D-101 | 2026-07-07 07:54 | 2026-07-07 18:31 | 1102 | 5:17:00 | 8:36:00 | 5:17:00 | 8:36:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 12:38:00 | 0:00:00 | OK | RouteLedger log | 301302 to 301365 |
| D-101 | 2026-07-09 08:31 | 2026-07-09 18:25 | 1113 | 7:41:00 | 9:06:00 | 7:41:00 | 9:06:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 16:37:00 | 0:00:00 | OK | RouteLedger log | 301371 to 301389 |
| D-101 | 2026-07-10 08:48 | 2026-07-10 18:28 | 1113 | 7:41:00 | 8:41:00 | 7:41:00 | 8:41:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 20:17:00 | 0:00:00 | OK | RouteLedger log | 301395 to 301413 |
| D-102 | 2026-06-08 06:49 | 2026-06-08 15:23 | 1102 | 3:55:00 | 5:34:00 | 3:55:00 | 5:34:00 | 10:00:00 | 0:00:00 | 0:00:00 | 23:38:00 | 0:00:00 | OK | RouteLedger log | 301521 to 301548 |
| D-102 | 2026-06-11 10:00 | 2026-06-11 22:48 | 1106 | 6:28:00 | 7:57:00 | 6:28:00 | 7:57:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 1:22:00 | 0:00:00 | OK | RouteLedger log | 301554 to 301581 |
| D-102 | 2026-06-14 07:30 | 2026-06-15 00:13 | 1101 | 9:07:00 | 11:13:00 | 9:07:00 | 16:43:00 | 10:00:00 | 0:00:00 | 1:25:00 | 1 day, 11:12:00 | 0:00:00 | Drove after 15 h on duty | RouteLedger log; Lot K layover counted on duty | 301587 to 301614 |
| D-102 | 2026-06-16 07:26 | 2026-06-16 16:50 | 1114 | 4:11:00 | 5:45:00 | 4:11:00 | 5:45:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 6:25:00 | 0:00:00 | OK | RouteLedger log | 301620 to 301647 |
| D-102 | 2026-06-17 06:32 | 2026-06-17 18:20 | 1104 | 6:33:00 | 10:00:00 | 6:33:00 | 10:00:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 16:25:00 | 0:00:00 | OK | RouteLedger log | 301653 to 301716 |
| D-102 | 2026-06-20 06:41 | 2026-06-20 16:25 | 1101 | 4:16:00 | 7:21:00 | 4:16:00 | 7:21:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 15:49:00 | 0:00:00 | OK | RouteLedger log | 301722 to 301773 |
| D-102 | 2026-06-22 07:10 | 2026-06-22 17:32 | 1101 | 4:34:00 | 6:10:00 | 4:34:00 | 6:10:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 5:29:00 | 0:00:00 | OK | RouteLedger log | 301779 to 301806 |
| D-102 | 2026-06-23 06:32 | 2026-06-23 18:06 | 1102 | 6:06:00 | 10:07:00 | 6:06:00 | 10:07:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 15:23:00 | 0:00:00 | OK | RouteLedger log | 301812 to 301875 |
| D-102 | 2026-06-25 09:26 | 2026-06-25 22:20 | 1111 | 7:23:00 | 8:56:00 | 7:23:00 | 8:56:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 8:34:00 | 0:00:00 | OK | RouteLedger log | 301881 to 301908 |
| D-102 | 2026-06-27 07:08 | 2026-06-27 18:17 | 1111 | 5:39:00 | 9:28:00 | 5:39:00 | 9:28:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 18:02:00 | 0:00:00 | OK | RouteLedger log | 301914 to 301977 |
| D-102 | 2026-06-30 09:40 | 2026-06-30 19:59 | 1110 | 5:20:00 | 6:59:00 | 5:20:00 | 6:59:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 11:30:00 | 0:00:00 | OK | RouteLedger log | 301983 to 302010 |
| D-102 | 2026-07-01 08:59 | 2026-07-01 17:11 | 1113 | 6:02:00 | 7:29:00 | 6:02:00 | 7:29:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 8:52:00 | 0:00:00 | OK | RouteLedger log | 302016 to 302034 |
| D-102 | 2026-07-02 09:03 | 2026-07-02 16:59 | 1113 | 6:04:00 | 7:09:00 | 6:04:00 | 7:09:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 16:01:00 | 0:00:00 | OK | RouteLedger log | 302040 to 302058 |
| D-102 | 2026-07-03 06:32 | 2026-07-03 16:25 | 1106 | 4:39:00 | 7:30:00 | 4:39:00 | 7:30:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 14:35:00 | 0:00:00 | OK | RouteLedger log | 302064 to 302115 |
| D-102 | 2026-07-05 07:34 | 2026-07-05 18:35 | 1103 | 6:02:00 | 9:41:00 | 6:02:00 | 9:41:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 14:48:00 | 0:00:00 | OK | RouteLedger log | 302121 to 302184 |
| D-102 | 2026-07-09 06:20 | 2026-07-09 17:50 | 1114 | 5:59:00 | 9:18:00 | 5:59:00 | 9:18:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 9:38:00 | 0:00:00 | OK | RouteLedger log | 302190 to 302253 |
| D-102 | 2026-07-10 07:51 | 2026-07-10 16:13 | 1110 | 3:55:00 | 5:32:00 | 3:55:00 | 5:32:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 8:01:00 | 0:00:00 | OK | RouteLedger log | 302259 to 302286 |
| D-102 | 2026-07-11 06:53 | 2026-07-11 18:08 | 1103 | 4:05:00 | 5:48:00 | 4:05:00 | 5:48:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 6:19:00 | 0:00:00 | OK | RouteLedger log | 302292 to 302319 |
| D-103 | 2026-06-10 09:28 | 2026-06-10 20:42 | 1101 | 5:18:00 | 6:56:00 | 5:18:00 | 6:56:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 7:31:00 | 0:00:00 | OK | RouteLedger log | 302496 to 302523 |
| D-103 | 2026-06-14 07:40 | 2026-06-14 23:29 | 1109 | 8:24:00 | 10:14:00 | 8:24:00 | 10:14:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 2:34:00 | 0:00:00 | OK | RouteLedger log | 302529 to 302556 |
| D-103 | 2026-06-15 09:10 | 2026-06-15 18:47 | 1109 | 4:21:00 | 6:09:00 | 4:21:00 | 6:09:00 | 10:00:00 | 0:00:00 | 0:00:00 | 23:19:00 | 0:00:00 | OK | RouteLedger log | 302562 to 302589 |
| D-103 | 2026-06-16 06:35 | 2026-06-16 16:39 | 1106 | 4:52:00 | 6:38:00 | 4:52:00 | 6:38:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 5:57:00 | 0:00:00 | OK | RouteLedger log | 302595 to 302622 |
| D-103 | 2026-06-18 06:23 | 2026-06-18 15:53 | 1112 | 4:55:00 | 7:40:00 | 4:55:00 | 7:40:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 6:41:00 | 0:00:00 | OK | RouteLedger log | 302628 to 302679 |
| D-103 | 2026-06-19 08:10 | 2026-06-19 17:04 | 1104 | 6:35:00 | 8:03:00 | 6:35:00 | 8:03:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 14:44:00 | 0:00:00 | OK | RouteLedger log | 302685 to 302703 |
| D-103 | 2026-06-20 09:08 | 2026-06-20 17:26 | 1104 | 6:14:00 | 7:20:00 | 6:14:00 | 7:20:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 22:04:00 | 0:00:00 | OK | RouteLedger log | 302709 to 302727 |
| D-103 | 2026-06-23 08:51 | 2026-06-23 17:23 | 1103 | 6:05:00 | 7:40:00 | 6:05:00 | 7:40:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 13:21:00 | 0:00:00 | OK | RouteLedger log | 302733 to 302751 |
| D-103 | 2026-06-24 09:29 | 2026-06-24 17:18 | 1103 | 5:57:00 | 6:53:00 | 5:57:00 | 6:53:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 13:36:00 | 0:00:00 | OK | RouteLedger log | 302757 to 302775 |
| D-103 | 2026-06-26 10:08 | 2026-06-26 20:16 | 1102 | 4:34:00 | 6:09:00 | 4:34:00 | 6:09:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 12:05:00 | 0:00:00 | OK | RouteLedger log | 302781 to 302808 |
| D-103 | 2026-06-27 07:02 | 2026-06-27 19:06 | 1103 | 6:47:00 | 8:20:00 | 6:47:00 | 8:20:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 12:22:00 | 0:00:00 | OK | RouteLedger log | 302814 to 302841 |
| D-103 | 2026-06-28 08:00 | 2026-06-28 18:45 | 1107 | 0:00:00 | 0:00:00 | 5:15:00 | 7:45:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 12:47:00 | 0:00:00 | OK | Paper p.1 | Binder only |
| D-103 | 2026-07-01 05:54 | 2026-07-01 18:50 | 1112 | 6:18:00 | 10:07:00 | 6:18:00 | 10:07:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 15:14:00 | 0:00:00 | OK | RouteLedger log | 302847 to 302910 |
| D-103 | 2026-07-05 09:00 | 2026-07-05 19:45 | 1107 | 0:00:00 | 0:00:00 | 4:45:00 | 7:15:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 1:07:00 | 0:00:00 | OK | Paper p.2 | Binder only |
| D-103 | 2026-07-06 07:30 | 2026-07-06 19:52 | 1103 | 7:19:00 | 9:05:00 | 7:19:00 | 9:05:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 2:27:00 | 0:00:00 | OK | RouteLedger log | 302916 to 302943 |
| D-103 | 2026-07-08 07:22 | 2026-07-08 17:09 | 1106 | 4:44:00 | 7:35:00 | 4:44:00 | 7:35:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 10:02:00 | 0:00:00 | OK | RouteLedger log | 302949 to 303000 |
| D-103 | 2026-07-10 08:38 | 2026-07-10 16:24 | 1114 | 5:44:00 | 7:04:00 | 5:44:00 | 7:04:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 6:59:00 | 0:00:00 | OK | RouteLedger log | 303006 to 303024 |
| D-103 | 2026-07-11 10:05 | 2026-07-11 18:01 | 1114 | 6:05:00 | 6:58:00 | 6:05:00 | 6:58:00 | 10:00:00 | 0:00:00 | 0:00:00 | 1 day, 13:57:00 | 0:00:00 | OK | RouteLedger log | 303030 to 303048 |

… (378 more rows in the original file)

**Sheet: 6 RouteLedger alerts**

| Every alert RouteLedger raised, June 1 to July 12, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 43 alerts, 40 of them June 8 to July 12 (12 driving, 28 window, matching the vendor letter). 35 of the 40 point to no violation, 2 to D-108's allowed day, and 3 to nights when a 15-hour violation did happen, but for the wrong limit. 9 of the 12 violations drew no alert at all. |   |   |   |   |   |   |   |   |   |
| The 97.8% score in the vendor letter comes from these property-carrier rules. It does not measure our compliance. |   |   |   |   |   |   |   |   |   |
| Alert | Raised | Driver | Unit | Limit measured | Sent to | Acknowledged? | Actual driving in the period | Actual on duty in the period | Reading under the passenger rules |
| AL-58102 | 2026-06-03 07:29 | D-113 | 1113 | 14 h window | safetydesk@ (closed April 3, 2026) | No |   |   | Before the test period |
| AL-58109 | 2026-06-07 06:37 | D-103 | 1105 | 14 h window | safetydesk@ (closed April 3, 2026) | No |   |   | Before the test period |
| AL-58116 | 2026-06-07 14:40 | D-103 | 1105 | 11 h driving | safetydesk@ (closed April 3, 2026) | No |   |   | Before the test period |
| AL-58123 | 2026-06-09 08:19 | D-116 | 1115 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 3:06:00 | 4:49:00 | No violation: property-carrier limit only |
| AL-58130 | 2026-06-10 05:50 | D-119 | 1113 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 4:29:00 | 6:15:00 | No violation: property-carrier limit only |
| AL-58137 | 2026-06-13 08:28 | D-115 | 1113 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 2:57:00 | 4:52:00 | No violation: property-carrier limit only |
| AL-58144 | 2026-06-14 06:30 | D-109 | 1112 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 4:34:00 | 7:35:00 | No violation: property-carrier limit only |
| AL-58151 | 2026-06-14 21:30 | D-102 | 1101 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 9:07:00 | 16:43:00 | Right night, wrong limit: 14 h elapsed, not 15 h on duty |
| AL-58158 | 2026-06-14 21:40 | D-103 | 1109 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 8:24:00 | 10:14:00 | No violation: property-carrier limit only |
| AL-58165 | 2026-06-15 16:25 | D-103 | 1109 | 11 h driving | safetydesk@ (closed April 3, 2026) | No | 4:21:00 | 6:09:00 | No violation: property-carrier limit only |
| AL-58172 | 2026-06-18 08:29 | D-110 | 1115 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 6:30:00 | 8:13:00 | No violation: property-carrier limit only |
| AL-58179 | 2026-06-18 16:36 | D-110 | 1115 | 11 h driving | safetydesk@ (closed April 3, 2026) | No | 6:30:00 | 8:13:00 | No violation: property-carrier limit only |
| AL-58186 | 2026-06-20 10:49 | D-116 | 1113 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 3:56:00 | 5:31:00 | No violation: property-carrier limit only |
| AL-58193 | 2026-06-22 23:25 | D-108 | 1115 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 8:35:00 | 10:25:00 | No violation: property-carrier limit only |
| AL-58200 | 2026-06-22 23:30 | D-120 | 1106 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 8:29:00 | 16:01:00 | Right night, wrong limit: 14 h elapsed, not 15 h on duty |
| AL-58207 | 2026-06-23 08:05 | D-101 | 1104 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 6:27:00 | 10:20:00 | No violation: property-carrier limit only |
| AL-58214 | 2026-06-25 20:30 | D-108 | 1105 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 11:18:00 | 12:50:00 | No violation: adverse conditions |
| AL-58221 | 2026-06-25 21:53 | D-108 | 1105 | 11 h driving | safetydesk@ (closed April 3, 2026) | No | 11:18:00 | 12:50:00 | No violation: adverse conditions |
| AL-58228 | 2026-06-26 08:49 | D-118 | 1114 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 5:19:00 | 8:18:00 | No violation: property-carrier limit only |
| AL-58235 | 2026-06-28 06:36 | D-109 | 1108 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 3:05:00 | 4:33:00 | No violation: property-carrier limit only |
| AL-58242 | 2026-06-28 08:39 | D-104 | 1110 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 3:25:00 | 5:03:00 | No violation: property-carrier limit only |
| AL-58249 | 2026-06-28 09:03 | D-112 | 1102 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 6:49:00 | 8:27:00 | No violation: property-carrier limit only |
| AL-58256 | 2026-06-29 05:50 | D-111 | 1103 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 4:52:00 | 7:25:00 | No violation: property-carrier limit only |
| AL-58263 | 2026-06-29 07:06 | D-122 | 1112 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 3:20:00 | 5:06:00 | No violation: property-carrier limit only |
| AL-58270 | 2026-06-29 08:07 | D-112 | 1106 | 11 h driving | safetydesk@ (closed April 3, 2026) | No | 5:55:00 | 9:25:00 | No violation: property-carrier limit only |
| AL-58277 | 2026-06-29 13:14 | D-111 | 1103 | 11 h driving | safetydesk@ (closed April 3, 2026) | No | 4:52:00 | 7:25:00 | No violation: property-carrier limit only |
| AL-58284 | 2026-06-30 07:54 | D-109 | 1104 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 6:00:00 | 9:40:00 | No violation: property-carrier limit only |
| AL-58291 | 2026-06-30 17:11 | D-109 | 1104 | 11 h driving | safetydesk@ (closed April 3, 2026) | No | 6:00:00 | 9:40:00 | No violation: property-carrier limit only |
| AL-58298 | 2026-07-04 06:26 | D-120 | 1115 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 6:36:00 | 8:06:00 | No violation: property-carrier limit only |
| AL-58305 | 2026-07-04 07:00 | D-110 | 1111 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 6:28:00 | 8:12:00 | No violation: property-carrier limit only |
| AL-58312 | 2026-07-04 15:37 | D-110 | 1111 | 11 h driving | safetydesk@ (closed April 3, 2026) | No | 6:28:00 | 8:12:00 | No violation: property-carrier limit only |
| AL-58319 | 2026-07-04 21:45 | D-109 | 1114 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 9:07:00 | 16:37:00 | Right night, wrong limit: 14 h elapsed, not 15 h on duty |
| AL-58326 | 2026-07-04 21:50 | D-121 | 1108 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 8:02:00 | 9:52:00 | No violation: property-carrier limit only |
| AL-58333 | 2026-07-05 07:43 | D-119 | 1106 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 7:50:00 | 9:15:00 | No violation: property-carrier limit only |
| AL-58340 | 2026-07-05 08:54 | D-113 | 1109 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 6:04:00 | 9:51:00 | No violation: property-carrier limit only |
| AL-58347 | 2026-07-05 12:49 | D-121 | 1101 | 11 h driving | safetydesk@ (closed April 3, 2026) | No | 5:39:00 | 6:58:00 | No violation: property-carrier limit only |
| AL-58354 | 2026-07-05 14:35 | D-119 | 1106 | 11 h driving | safetydesk@ (closed April 3, 2026) | No | 7:50:00 | 9:15:00 | No violation: property-carrier limit only |
| AL-58361 | 2026-07-08 08:07 | D-115 | 1111 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 4:40:00 | 7:21:00 | No violation: property-carrier limit only |
| AL-58368 | 2026-07-08 16:02 | D-115 | 1111 | 11 h driving | safetydesk@ (closed April 3, 2026) | No | 4:40:00 | 7:21:00 | No violation: property-carrier limit only |
| AL-58375 | 2026-07-10 07:25 | D-106 | 1112 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 5:41:00 | 9:13:00 | No violation: property-carrier limit only |
| AL-58382 | 2026-07-10 16:46 | D-106 | 1112 | 11 h driving | safetydesk@ (closed April 3, 2026) | No | 5:41:00 | 9:13:00 | No violation: property-carrier limit only |
| AL-58389 | 2026-07-11 06:40 | D-114 | 1106 | 14 h window | safetydesk@ (closed April 3, 2026) | No | 4:21:00 | 7:29:00 | No violation: property-carrier limit only |
| AL-58396 | 2026-07-11 14:15 | D-114 | 1106 | 11 h driving | safetydesk@ (closed April 3, 2026) | No | 4:21:00 | 7:29:00 | No violation: property-carrier limit only |

**Sheet: 7 Log corrections**

| Unlogged driving and corrections to the logs, June 8 to July 12, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 15 unidentified events: 5 yard moves (1.4 mi), 10 that were not (218 mi). 9 Lot K layovers and 3 returns to the yard carry the wrong status. 8 paper logs sit outside RouteLedger. 2 runs have no log. |   |   |   |   |   |   |   |   |
| Drivers must make or approve changes to their own logs. Get each one confirmed in writing by July 17. |   |   |   |   |   |   |   |   |
| Type | Reference | Start | Unit | Driver | Time | Miles | How it was recorded | Evidence |
| Unlogged driving | UD-2281 | 2026-06-10 17:02 | 1106 | Yard move, driver not identified | 0:02:00 | 0.2 | Closed as "Yard move", not reviewed | 0.2 mi at the yard, D-117 released 3:05 PM |
| Unlogged driving | UD-2282 | 2026-06-19 10:14 | 1112 | S-031 road test | 0:36:00 | 14 | Closed as "Yard move", not reviewed | WO-7741 brake reline: road tested, 14 mi |
| Unlogged driving | UD-2283 | 2026-06-22 18:07 | 1102 | Yard move, driver not identified | 0:03:00 | 0.4 | Closed as "Yard move", not reviewed | 0.4 mi at the yard |
| Unlogged driving | UD-2284 | 2026-06-23 17:01 | 1115 | D-119 driving | 0:27:00 | 13 | Closed as "Yard move", not reviewed | D-119 logged out at Media at 4:44 PM; 13 mi to the yard. No limit exceeded once added |
| Unlogged driving | UD-2285 | 2026-06-24 18:33 | 1101 | Yard move, driver not identified | 0:05:00 | 0.2 | Closed as "Yard move", not reviewed | 0.2 mi at the yard |
| Unlogged driving | UD-2286 | 2026-06-24 19:33 | 1108 | Yard move, driver not identified | 0:02:00 | 0.3 | Closed as "Yard move", not reviewed | 0.3 mi at the yard |
| Unlogged driving | UD-2287 | 2026-06-25 13:29 | 1104 | S-031 road test | 0:30:00 | 16 | Closed as "Yard move", not reviewed | WO-7744 steering gear: road tested, 16 mi |
| Unlogged driving | UD-2288 | 2026-06-30 20:35 | 1109 | D-106 driving | 1:18:00 | 51 | Closed as "Yard move", not reviewed | D-106 logged out at Wilmington at 7:22 PM; 51 mi to the yard, where D-111 took the coach July 1. Brings D-106 to 10:28 driving |
| Unlogged driving | UD-2289 | 2026-07-03 12:01 | 1105 | S-031 road test | 0:26:00 | 16 | Closed as "Yard move", not reviewed | WO-7747 air disc caliper: road tested, 16 mi |
| Unlogged driving | UD-2290 | 2026-07-03 18:23 | 1106 | Yard move, driver not identified | 0:02:00 | 0.3 | Closed as "Yard move", not reviewed | 0.3 mi at the yard |
| Unlogged driving | UD-2291 | 2026-07-04 10:30 | 1103 | S-001 driving, with the run on the sheet | 0:25:00 | 9 | Closed as "Yard move", not reviewed | Run 42185, Cheltenham to Independence Mall, 32 passengers booked. Run sheet: "PW took it". 95 mi in four events = 77 live + 18 deadhead |
| Unlogged driving | UD-2292 | 2026-07-04 11:13 | 1103 | S-001 driving, with the run on the sheet | 0:48:00 | 36 | Closed as "Yard move", not reviewed | Run 42185, Cheltenham to Independence Mall, 32 passengers booked. Run sheet: "PW took it". 95 mi in four events = 77 live + 18 deadhead |
| Unlogged driving | UD-2293 | 2026-07-04 14:16 | 1103 | S-001 driving, with the run on the sheet | 0:55:00 | 41 | Closed as "Yard move", not reviewed | Run 42185, Cheltenham to Independence Mall, 32 passengers booked. Run sheet: "PW took it". 95 mi in four events = 77 live + 18 deadhead |
| Unlogged driving | UD-2294 | 2026-07-04 15:31 | 1103 | S-001 driving, with the run on the sheet | 0:26:00 | 9 | Closed as "Yard move", not reviewed | Run 42185, Cheltenham to Independence Mall, 32 passengers booked. Run sheet: "PW took it". 95 mi in four events = 77 live + 18 deadhead |
| Unlogged driving | UD-2295 | 2026-07-10 12:01 | 1103 | S-031 road test | 0:32:00 | 13 | Closed as "Yard move", not reviewed | WO-7750 air bag: road tested, 13 mi |
| Lot K layover logged off duty | Run 41565 | 2026-06-14 13:20 | 1101 | D-102 | 5:30:00 |   | Logged OFF, should be on duty | Layover code ATT: the driver is not released (Manual s.4) |
| Lot K layover logged off duty | Run 41582 | 2026-06-14 15:44 | 1102 | D-112 | 4:31:00 |   | Logged OFF, should be on duty | Layover code ATT: the driver is not released (Manual s.4) |
| Lot K layover logged off duty | Run 41734 | 2026-06-19 17:24 | 1110 | D-121 | 5:07:00 |   | Logged OFF, should be on duty | Layover code ATT: the driver is not released (Manual s.4) |
| Lot K layover logged off duty | Run 41827 | 2026-06-22 14:58 | 1106 | D-120 | 5:26:00 |   | Logged OFF, should be on duty | Layover code ATT: the driver is not released (Manual s.4) |
| Lot K layover logged off duty | Run 41829 | 2026-06-22 14:21 | 1103 | D-101 | 5:18:00 |   | Logged OFF, should be on duty | Layover code ATT: the driver is not released (Manual s.4) |
| Lot K layover logged off duty | Run 41919 | 2026-06-25 14:10 | 1112 | D-118 | 5:15:00 |   | Logged OFF, should be on duty | Layover code ATT: the driver is not released (Manual s.4) |
| Lot K layover logged off duty | Run 41981 | 2026-06-27 14:31 | 1113 | D-104 | 5:22:00 |   | Logged OFF, should be on duty | Layover code ATT: the driver is not released (Manual s.4) |
| Lot K layover logged off duty | Run 42177 | 2026-07-04 13:37 | 1114 | D-109 | 5:24:00 |   | Logged OFF, should be on duty | Layover code ATT: the driver is not released (Manual s.4) |
| Lot K layover logged off duty | Run 42192 | 2026-07-04 14:44 | 1102 | D-107 | 5:20:00 |   | Logged OFF, should be on duty | Layover code ATT: the driver is not released (Manual s.4) |
| Return to yard logged as personal conveyance | Run 41778 | 2026-06-21 19:20 | 1102 | D-113 | 1:40:00 |   | Logged PC, should be driving | Run sheet: coach returns empty to the yard. The other 34 PC entries in the period are meal and hotel trips of 2 to 4 miles |
| Return to yard logged as personal conveyance | Run 42029 | 2026-06-29 15:31 | 1104 | D-110 | 0:52:00 |   | Logged PC, should be driving | Run sheet: coach returns empty to the yard. The other 34 PC entries in the period are meal and hotel trips of 2 to 4 miles |
| Return to yard logged as personal conveyance | Run 42200 | 2026-07-05 21:10 | 1113 | D-118 | 1:35:00 |   | Logged PC, should be driving | Run sheet: coach returns empty to the yard. The other 34 PC entries in the period are meal and hotel trips of 2 to 4 miles |
| Paper log, unit 1107 | Binder p. 1, run 42000 | 2026-06-28 08:00 | 1107 | D-103 | 7:45:00 | 201 | Not in RouteLedger | On-duty total 7.75 h, 5.25 driving. Miles agree with CoachBoard |
| Paper log, unit 1107 | Binder p. 2, run 42221 | 2026-07-05 09:00 | 1107 | D-103 | 7:15:00 | 179 | Not in RouteLedger | On-duty total 7.25 h, 4.75 driving. Miles agree with CoachBoard |
| Paper log, unit 1107 | Binder p. 3, run 41803 | 2026-06-22 06:30 | 1107 | D-105 | 11:45:00 | 276 | Not in RouteLedger | On-duty total 11.75 h, 7.5 driving. Miles agree with CoachBoard |
| Paper log, unit 1107 | Binder p. 4, run 41831 | 2026-06-23 06:30 | 1107 | D-105 | 12:00:00 | 288 | Not in RouteLedger | On-duty total 12.0 h, 7.75 driving. Miles agree with CoachBoard |
| Paper log, unit 1107 | Binder p. 5, run 41867 | 2026-06-24 06:45 | 1107 | D-105 | 11:30:00 | 259 | Not in RouteLedger | On-duty total 11.5 h, 7.25 driving. Miles agree with CoachBoard |
| Paper log, unit 1107 | Binder p. 6, run 41892 | 2026-06-25 06:30 | 1107 | D-105 | 12:00:00 | 282 | Not in RouteLedger | On-duty total 12.0 h, 7.75 driving. Miles agree with CoachBoard |
| Paper log, unit 1107 | Binder p. 7, run 42329 | 2026-07-09 07:30 | 1107 | D-105 | 9:00:00 | 228 | Not in RouteLedger | On-duty total 9 h, 6 driving. Miles agree with CoachBoard |
| Paper log, unit 1107 | Binder p. 8, run 42061 | 2026-06-30 08:15 | 1107 | D-116 | 6:45:00 | 156 | Not in RouteLedger | On-duty total 6.75 h, 4.25 driving. Miles agree with CoachBoard |
| No log at all | Run 42122 | 2026-07-02 08:30 | 1107 | D-116 |   | 136 | Missing | Bustleton to Princeton. Not in the binder or RouteLedger. Planned 3.6 h driving, 136 miles |
| No log at all | Run 42185 | 2026-07-04 10:00 | 1103 | S-001 |   | 95 | Missing | Independence Mall run. No login, no paper log |

**Sheet: 8 Minibus hours**

| Minibus operators: each day worked, June 1 to July 12, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A time record is enough only if the operator starts and ends at the yard, is released within 14 hours and stays within 150 air miles. Richmond, Pittsburgh and Williamsburg are beyond that. Any other day needs a full log, and more than 8 log days in 30 needs an electronic device. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| M-4 seats 15 passengers plus the driver (16), so its driver needs a commercial license with passenger endorsement. V-204 does not have one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operator | Date | Clock in | Clock out | On duty | Unit | Destination | Planned driving (h) | Started and ended at yard? | Full log needed (1 = yes) | Log days in last 30 | 8-day total | Result | Commercial license needed? | Punch edited by |
| V-201 | 2026-06-01 | 07:01 | 15:48 | 8:47:00 | M-1 | Navy Yard, Phila PA (loop) | 3.1 | Yes | 0 | 0 | 8:47:00 | Time record is enough | No |   |
| V-203 | 2026-06-01 | 06:28 | 14:31 | 8:03:00 | M-3 | Wilmington DE | 2.4 | Yes | 0 | 0 | 8:03:00 | Time record is enough | No | S-010 |
| V-202 | 2026-06-02 | 06:37 | 16:50 | 10:13:00 | M-2 | Navy Yard, Phila PA (loop) | 3.1 | Yes | 0 | 0 | 10:13:00 | Time record is enough | No |   |
| V-203 | 2026-06-02 | 07:52 | 16:01 | 8:09:00 | M-3 | Princeton NJ | 2.9 | Yes | 0 | 0 | 16:12:00 | Time record is enough | No |   |
| V-201 | 2026-06-03 | 06:39 | 14:52 | 8:13:00 | M-1 | Navy Yard, Phila PA (loop) | 3.1 | Yes | 0 | 0 | 17:00:00 | Time record is enough | No |   |
| V-204 | 2026-06-03 | 06:10 | 16:10 | 10:00:00 | M-3 | Princeton NJ | 2.9 | Yes | 0 | 0 | 10:00:00 | Time record is enough | No |   |
| V-201 | 2026-06-04 | 06:42 | 16:58 | 10:16:00 | M-1 | King of Prussia PA | 2.3 | Yes | 0 | 0 | 1 day, 3:16:00 | Time record is enough | No |   |
| V-202 | 2026-06-04 | 07:26 | 15:21 | 7:55:00 | M-2 | Wilmington DE | 2.4 | Yes | 0 | 0 | 18:08:00 | Time record is enough | No |   |
| V-204 | 2026-06-04 | 07:58 | 15:57 | 7:59:00 | M-3 | Atlantic City NJ | 3.4 | Yes | 0 | 0 | 17:59:00 | Time record is enough | No |   |
| V-203 | 2026-06-05 | 06:33 | 16:36 | 10:03:00 | M-3 | PHL Airport, Terminal A | 2.4 | Yes | 0 | 0 | 1 day, 2:15:00 | Time record is enough | No |   |
| V-202 | 2026-06-06 | 06:14 | 13:52 | 7:38:00 | M-2 | PHL Airport, Terminal A | 2.4 | Yes | 0 | 0 | 1 day, 1:46:00 | Time record is enough | No |   |
| V-201 | 2026-06-08 | 06:21 | 16:10 | 9:49:00 | M-1 | King of Prussia PA | 2.3 | Yes | 0 | 0 | 1 day, 13:05:00 | Time record is enough | No |   |
| V-203 | 2026-06-08 | 06:11 | 15:50 | 9:39:00 | M-3 | PHL Airport, Terminal A | 2.4 | Yes | 0 | 0 | 1 day, 11:54:00 | Time record is enough | No |   |
| V-201 | 2026-06-09 | 07:42 | 17:28 | 9:46:00 | M-1 | Wilmington DE | 2.4 | Yes | 0 | 0 | 1 day, 14:04:00 | Time record is enough | No |   |
| V-203 | 2026-06-09 | 06:58 | 15:50 | 8:52:00 | M-3 | Princeton NJ | 2.9 | Yes | 0 | 0 | 1 day, 12:43:00 | Time record is enough | No |   |
| V-202 | 2026-06-10 | 06:31 | 19:12 | 12:41:00 | M-2 | State College PA | 7.3 | Yes | 0 | 0 | 1 day, 4:14:00 | Time record is enough | No |   |
| V-204 | 2026-06-10 | 07:51 | 17:44 | 9:53:00 | M-3 | Princeton NJ | 2.9 | Yes | 0 | 0 | 1 day, 3:52:00 | Time record is enough | No |   |
| V-201 | 2026-06-11 | 06:12 | 17:41 | 11:29:00 | M-1 | Richmond VA | 5.1 | No | 1 | 1 | 1 day, 17:20:00 | Full log needed, none kept | No |   |
| V-204 | 2026-06-11 | 07:45 | 18:07 | 10:22:00 | M-3 | Atlantic City NJ | 3.4 | Yes | 0 | 0 | 1 day, 4:14:00 | Time record is enough | No |   |
| V-201 | 2026-06-12 | 09:30 | 18:22 | 8:52:00 | M-1 | Richmond VA to Philadelphia | 5.1 | No | 1 | 2 | 1 day, 15:56:00 | Full log needed, none kept | No |   |
| V-202 | 2026-06-12 | 07:37 | 18:16 | 10:39:00 | M-2 | King of Prussia PA | 2.3 | Yes | 0 | 0 | 1 day, 6:58:00 | Time record is enough | No |   |
| V-203 | 2026-06-12 | 06:59 | 15:55 | 8:56:00 | M-3 | Princeton NJ | 2.9 | Yes | 0 | 0 | 1 day, 13:30:00 | Time record is enough | No |   |
| V-203 | 2026-06-13 | 06:33 | 13:52 | 7:19:00 | M-3 | Princeton NJ | 2.9 | Yes | 0 | 0 | 1 day, 10:46:00 | Time record is enough | No |   |
| V-204 | 2026-06-14 | 13:02 | 23:38 | 10:36:00 | M-4 | South Phila stadium complex, Lot R | 2.9 | Yes | 0 | 0 | 1 day, 6:51:00 | Time record is enough | Yes |   |
| V-201 | 2026-06-15 | 07:55 | 16:44 | 8:49:00 | M-1 | Atlantic City NJ | 3.4 | Yes | 0 | 2 | 2 days, 0:45:00 | Time record is enough | No |   |
| V-202 | 2026-06-15 | 06:25 | 16:50 | 10:25:00 | M-2 | Pittsburgh PA | 5.6 | No | 1 | 1 | 1 day, 9:45:00 | Full log needed, none kept | No |   |
| V-202 | 2026-06-16 | 11:00 | 19:31 | 8:31:00 | M-2 | Pittsburgh PA to Philadelphia | 5.6 | No | 1 | 2 | 1 day, 18:16:00 | Full log needed, none kept | No |   |
| V-203 | 2026-06-16 | 07:48 | 16:51 | 9:03:00 | M-3 | Navy Yard, Phila PA (loop) | 3.1 | Yes | 0 | 0 | 1 day, 10:10:00 | Time record is enough | No |   |
| V-201 | 2026-06-17 | 06:30 | 17:08 | 10:38:00 | M-1 | Pittsburgh PA | 5.6 | No | 1 | 3 | 1 day, 15:48:00 | Full log needed, none kept | No |   |
| V-204 | 2026-06-17 | 08:00 | 18:50 | 10:50:00 | M-3 | Princeton NJ | 2.9 | Yes | 0 | 0 | 1 day, 17:41:00 | Time record is enough | No |   |
| V-201 | 2026-06-18 | 10:04 | 18:55 | 8:51:00 | M-1 | Pittsburgh PA to Philadelphia | 5.6 | No | 1 | 4 | 2 days, 0:39:00 | Full log needed, none kept | No |   |
| V-202 | 2026-06-18 | 07:30 | 15:02 | 7:32:00 | M-2 | Navy Yard, Phila PA (loop) | 3.1 | Yes | 0 | 2 | 1 day, 13:07:00 | Time record is enough | No |   |
| V-203 | 2026-06-18 | 06:33 | 19:06 | 12:33:00 | M-3 | State College PA | 7.3 | Yes | 0 | 0 | 1 day, 13:51:00 | Time record is enough | No |   |
| V-202 | 2026-06-19 | 06:58 | 15:32 | 8:34:00 | M-2 | Navy Yard, Phila PA (loop) | 3.1 | Yes | 0 | 2 | 1 day, 21:41:00 | Time record is enough | No |   |
| V-204 | 2026-06-19 | 14:10 | 23:51 | 9:41:00 | M-4 | South Phila stadium complex, Lot R | 2.9 | Yes | 0 | 0 | 1 day, 7:07:00 | Time record is enough | Yes |   |
| V-201 | 2026-06-20 | 07:05 | 21:34 | 14:29:00 | M-1 | New York NY, Midtown | 5.4 | Yes | 1 | 5 | 1 day, 18:47:00 | Full log needed, none kept | No |   |
| V-203 | 2026-06-20 | 07:33 | 17:47 | 10:14:00 | M-3 | Princeton NJ | 2.9 | Yes | 0 | 0 | 1 day, 15:09:00 | Time record is enough | No |   |
| V-201 | 2026-06-22 | 07:09 | 17:08 | 9:59:00 | M-1 | Navy Yard, Phila PA (loop) | 3.1 | Yes | 0 | 5 | 2 days, 4:46:00 | Time record is enough | No |   |
| V-202 | 2026-06-22 | 06:28 | 18:57 | 12:29:00 | M-2 | State College PA | 7.3 | Yes | 0 | 2 | 1 day, 23:31:00 | Time record is enough | No |   |
| V-204 | 2026-06-22 | 06:10 | 13:48 | 7:38:00 | M-3 | Wilmington DE | 2.4 | Yes | 0 | 0 | 1 day, 4:09:00 | Time record is enough | No |   |
| V-203 | 2026-06-23 | 06:50 | 20:21 | 13:31:00 | M-3 | Washington DC, National Mall | 6.2 | Yes | 0 | 0 | 1 day, 21:21:00 | Time record is enough | No |   |
| V-201 | 2026-06-24 | 06:40 | 18:02 | 11:22:00 | M-1 | Williamsburg VA | 5.9 | No | 1 | 6 | 2 days, 7:19:00 | Full log needed, none kept | No | S-010 |
| V-202 | 2026-06-24 | 06:35 | 17:06 | 10:31:00 | M-2 | PHL Airport, Terminal A | 2.4 | Yes | 0 | 2 | 1 day, 15:06:00 | Time record is enough | No |   |
| V-204 | 2026-06-24 | 06:10 | 15:33 | 9:23:00 | M-3 | Princeton NJ | 2.9 | Yes | 0 | 0 | 1 day, 13:32:00 | Time record is enough | No |   |
| V-201 | 2026-06-25 | 08:00 | 17:26 | 9:26:00 | M-1 | Williamsburg VA (local moves) | 1.6 | No | 1 | 7 | 2 days, 6:07:00 | Full log needed, none kept | No |   |
| V-202 | 2026-06-25 | 07:06 | 15:21 | 8:15:00 | M-2 | Wilmington DE | 2.4 | Yes | 0 | 2 | 1 day, 23:21:00 | Time record is enough | No |   |
| V-203 | 2026-06-25 | 06:37 | 17:02 | 10:25:00 | M-3 | Atlantic City NJ | 3.4 | Yes | 0 | 0 | 1 day, 22:43:00 | Time record is enough | No |   |
| V-201 | 2026-06-26 | 09:15 | 18:49 | 9:34:00 | M-1 | Williamsburg VA to Philadelphia | 5.9 | No | 1 | 8 | 2 days, 6:50:00 | Full log needed, none kept | No |   |
| V-203 | 2026-06-26 | 06:59 | 15:24 | 8:25:00 | M-3 | King of Prussia PA | 2.3 | Yes | 0 | 0 | 1 day, 18:35:00 | Time record is enough | No |   |
| V-202 | 2026-06-27 | 07:40 | 22:02 | 14:22:00 | M-2 | New York NY, Midtown | 5.4 | Yes | 1 | 3 | 1 day, 21:37:00 | Full log needed, none kept | No |   |
| V-204 | 2026-06-27 | 12:20 | 22:47 | 10:27:00 | M-4 | South Phila stadium complex, Lot R | 2.9 | Yes | 0 | 0 | 1 day, 3:28:00 | Time record is enough | Yes |   |
| V-201 | 2026-06-29 | 06:02 | 20:43 | 14:41:00 | M-1 | Washington DC, National Mall | 6.2 | Yes | 1 | 9 | 2 days, 7:02:00 | Device needed | No |   |
| V-203 | 2026-06-29 | 07:06 | 16:03 | 8:57:00 | M-3 | Princeton NJ | 2.9 | Yes | 0 | 0 | 1 day, 17:18:00 | Time record is enough | No |   |
| V-202 | 2026-06-30 | 06:55 | 17:02 | 10:07:00 | M-2 | King of Prussia PA | 2.3 | Yes | 0 | 3 | 1 day, 19:15:00 | Time record is enough | No | S-010 |
| V-204 | 2026-06-30 | 07:15 | 17:45 | 10:30:00 | M-3 | King of Prussia PA | 2.3 | Yes | 0 | 0 | 1 day, 6:20:00 | Time record is enough | No | S-010 |
| V-201 | 2026-07-01 | 06:20 | 16:33 | 10:13:00 | M-1 | Wilmington DE | 2.4 | Yes | 0 | 9 | 2 days, 7:16:00 | Device needed | No |   |

… (21 more rows in the original file)

**Sheet: 9 Vehicles**

| Vehicles: devices, annual inspections, emergency exits and daily reports (July 14, 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Emergency exits must be inspected at least every 90 days (49 CFR 396.3(a)(2)). FleetTend is set to 180, so it shows nothing overdue. Daily reports counted June 8 to July 12; each vehicle had one driver per day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| To check, not a finding: FleetTend shows no odometer at each service. At June and July mileage, units 1103, 1104 and 1113 may be past both the 10,000-mile and 20,000-mile services. Bobby Harrison to confirm by July 17. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Make and model | Seats with driver | Weight rating (lb) | Logging device | Last annual inspection | Next annual due | Exit interval set (days) | Last exit inspection | Due at 90 days | Exit status | Days late | Days driven | Daily reports received | Reports missing |
| 1101 | Prevost H3-45 | 57 | 54000 | Working | 2025-09-12 | 2026-09-12 | 180 | 2026-02-03 | 2026-05-04 | Past 90 days | 71 | 33 | 1 | 32 |
| 1102 | MCI J4500 | 57 | 54500 | Working | 2025-10-10 | 2026-10-10 | 180 | 2026-01-28 | 2026-04-28 | Past 90 days | 77 | 32 | 1 | 31 |
| 1103 | Van Hool CX45 | 57 | 54500 | Working | 2026-02-09 | 2027-02-09 | 180 | 2026-05-06 | 2026-08-04 | Within 90 days | 0 | 28 | 1 | 27 |
| 1104 | Prevost H3-45 | 57 | 54000 | Working | 2026-04-10 | 2027-04-10 | 180 | 2026-02-19 | 2026-05-20 | Past 90 days | 55 | 29 | 1 | 28 |
| 1105 | MCI J4500 | 57 | 54500 | Working | 2026-03-25 | 2027-03-25 | 180 | 2026-03-11 | 2026-06-09 | Past 90 days | 35 | 24 | 1 | 23 |
| 1106 | Van Hool CX45 | 57 | 54500 | Working | 2026-04-16 | 2027-04-16 | 180 | 2026-01-22 | 2026-04-22 | Past 90 days | 83 | 31 | 1 | 30 |
| 1107 | Prevost H3-45 | 57 | 54000 | Malfunction since June 19; limit June 27 | 2025-10-28 | 2026-10-28 | 180 | 2026-03-24 | 2026-06-22 | Past 90 days | 22 | 20 | 0 | 20 |
| 1108 | MCI J4500 | 57 | 54500 | Working | 2025-09-22 | 2026-09-22 | 180 | 2026-05-20 | 2026-08-18 | Within 90 days | 0 | 33 | 1 | 32 |
| 1109 | Van Hool CX45 | 57 | 54500 | Working | 2026-01-26 | 2027-01-26 | 180 | 2026-02-26 | 2026-05-27 | Past 90 days | 48 | 32 | 1 | 31 |
| 1110 | Prevost H3-45 | 57 | 54000 | Working | 2026-04-27 | 2027-04-27 | 180 | 2026-03-04 | 2026-06-02 | Past 90 days | 42 | 30 | 1 | 29 |
| 1111 | MCI J4500 | 57 | 54500 | Working | 2025-09-23 | 2026-09-23 | 180 | 2026-06-10 | 2026-09-08 | Within 90 days | 0 | 27 | 1 | 26 |
| 1112 | Van Hool CX45 | 57 | 54500 | Working | 2025-12-06 | 2026-12-06 | 180 | 2026-02-11 | 2026-05-12 | Past 90 days | 63 | 29 | 1 | 28 |
| 1113 | Prevost H3-45 | 57 | 54000 | Working | 2026-03-24 | 2027-03-24 | 180 | 2026-04-28 | 2026-07-27 | Within 90 days | 0 | 33 | 0 | 33 |
| 1114 | MCI J4500 | 57 | 54500 | Working | 2026-02-26 | 2027-02-26 | 180 | 2026-03-18 | 2026-06-16 | Past 90 days | 28 | 25 | 1 | 24 |
| 1115 | Van Hool CX45 | 57 | 54500 | Working | 2025-10-23 | 2026-10-23 | 180 | 2026-02-05 | 2026-05-06 | Past 90 days | 69 | 30 | 1 | 29 |
| M-1 | Ford E-450 / Starcraft | 15 | 14500 | None fitted | 2025-10-06 | 2026-10-06 | Not scheduled |   |   | No record |   | 19 | 0 | 19 |
| M-2 | Ford E-450 / Starcraft | 15 | 14500 | None fitted | 2025-11-10 | 2026-11-10 | Not scheduled |   |   | No record |   | 18 | 0 | 18 |
| M-3 | Ford E-450 / Starcraft | 15 | 14500 | None fitted | 2025-12-14 | 2026-12-14 | Not scheduled |   |   | No record |   | 25 | 0 | 25 |
| M-4 | Ford E-450 / Starcraft | 16 | 14500 | None fitted | 2025-10-18 | 2026-10-18 | Not scheduled |   |   | No record |   | 4 | 0 | 4 |
| Total |   |   |   |   |   |   |   |   |   | 11 past 90 days |   | 502 | 13 | 489 |

**Sheet: 10 Defects and accidents**

| Defect reports traced to repair and next use, June 8 to July 12, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All 13 reports received, with the work order, the closing date and the next run in CoachBoard. |   |   |   |   |   |   |   |   |   |   |
| Report | Date | Unit | Driver | Defect | Work order | Opened | Closed | Next run | Runs up to closing date | Result |
| DV-9040 | 2026-06-09 | 1110 | D-113 | Reading lamps row 7 out | WO-7705 | 2026-06-09 | 2026-06-10 | 2026-06-11 | 0 | Repaired before next run |
| DV-9042 | 2026-06-10 | 1111 | D-120 | Windshield washer inop | WO-7706 | 2026-06-10 | 2026-06-11 | 2026-06-12 | 0 | Repaired before next run |
| DV-9044 | 2026-06-10 | 1115 | D-108 | Left mirror loose | WO-7707 | 2026-06-10 | 2026-06-11 | 2026-06-12 | 0 | Repaired before next run |
| DV-9046 | 2026-06-13 | 1103 | D-104 | Cup holder seat 9B broken | WO-7710 | 2026-06-14 |   | 2026-06-14 | 23 | Open, parts on order. Not a safety item |
| DV-9048 | 2026-06-21 | 1114 | D-116 | PA microphone dead | WO-7714 | 2026-06-21 | 2026-06-22 | 2026-06-24 | 0 | Repaired before next run |
| DV-9050 | 2026-06-22 | 1101 | D-102 | Service brake air leak, audible at right drive axle, builds slow | WO-7717 | 2026-06-23 | 2026-06-27 | 2026-06-23 | 5 | DRIVEN WITH DEFECT OPEN: June 23 (D-109, Pittsburgh), 24 (D-109), 25 (D-110, Boston), 26 (D-110). Also June 27 (D-109, Washington), the closing date. 1,274 miles June 23 to 26. The work order says "Held for parts" |
| DV-9052 | 2026-06-22 | 1109 | D-115 | Driver seat belt retractor slow | WO-7719 | 2026-06-22 | 2026-06-23 | 2026-06-24 | 0 | Repaired before next run |
| DV-9054 | 2026-06-23 | 1112 | D-104 | Horn intermittent | WO-7721 | 2026-06-23 | 2026-06-24 | 2026-06-25 | 0 | Repaired before next run |
| DV-9056 | 2026-06-25 | 1105 | D-108 | Curb side tag axle tire cut, cords not showing | WO-7725 | 2026-06-25 | 2026-06-26 | 2026-06-27 | 0 | Repaired before next run |
| DV-9058 | 2026-07-01 | 1106 | D-108 | Wiper blade torn | WO-7729 | 2026-07-01 | 2026-07-02 | 2026-07-03 | 0 | Repaired before next run |
| DV-9060 | 2026-07-02 | 1108 | D-110 | Restroom door latch broken | WO-7733 | 2026-07-02 | 2026-07-03 | 2026-07-04 | 0 | Repaired before next run |
| DV-9062 | 2026-07-04 | 1104 | D-116 | Right rear marker lamp out | WO-7736 | 2026-07-04 | 2026-07-05 | 2026-07-06 | 0 | Repaired before next run |
| DV-9064 | 2026-07-07 | 1102 | D-101 | Low beam left out | WO-7738 | 2026-07-07 | 2026-07-08 | 2026-07-09 | 0 | Repaired before next run |
| Incident file against the federal definition of an accident (49 CFR 390.5) |   |   |   |   |   |   |   |   |   |   |
| Incident | Date | Unit | Driver | What happened | Death | Injury treated away | Towed | On register | Recordable? | Reading |
| IN-25-03 | 2025-09-12 | 1106 | D-109 | Coach struck by car at light. Rear corner panel. Both drove away, no injury | N | N | N | N | No | No death, treated injury or tow. Correctly off. Repair cost is not a test |
| IN-25-04 | 2025-12-04 | 1112 | D-117 | Car sideswiped coach. Car towed, disabling damage. No injury. Other driver cited | N | N | Y | Y | Yes | Recordable: car towed. On the register. Our driver was not cited and no one was hurt, so no post-accident test was required |
| IN-26-01 | 2026-02-17 | 1103 | D-102 | Backed into fence, yard, not on a road. Coach drove away | N | N | N | N | No | In the yard, not on a public road; no injury or tow. Correctly off |
| IN-26-02 | 2026-05-08 | 1109 | D-112 | Passenger slipped on step, declined treatment, went home with group | N | N | N | N | No | Declined treatment; slipped on the step. Correctly off |

**Sheet: 11 Drivers**

| Everyone who drives: files, testing pool and Clearinghouse (28 people, July 14, 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 22 coach operators, 4 minibus operators, the president (S-001) and the mechanic who road-tests coaches (S-031). V-201 to V-203 drive only 15-person minibuses, so drug testing and Clearinghouse rules do not apply to them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No pre-employment drug test results were in the records supplied. Find the one for D-122 before D-122 drives again. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Driver | Job | Hired | License class | Endorse-ment | License expires | Medical certificate expires | Record review due | DriverVault status | In random pool? | Last query | Query type | Next query due | Query position | Finding |
| D-101 | Coach operator | 2022-08-26 | A | P | 2026-11-01 | 2026-09-06 | 2026-09-09 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Coming up: medical certificate expires September 6; Coming up: record review due September 9; query due July 21 |
| D-102 | Coach operator | 2011-02-06 | A | P | 2028-10-25 | 2026-09-03 | 2026-10-26 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Coming up: medical certificate expires September 3; query due July 21 |
| D-103 | Coach operator | 2017-03-15 | B | P | 2027-08-12 | 2026-10-16 | 2026-11-11 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Query due July 21 |
| D-104 | Coach operator | 2021-12-10 | B | P | 2027-12-11 | 2027-11-07 | 2027-01-17 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Query due July 21 |
| D-105 | Coach operator | 2012-10-15 | B | P | 2026-11-26 | 2027-07-24 | 2026-08-06 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Coming up: record review due August 6; query due July 21 |
| D-106 | Coach operator | 2013-03-07 | A | P | 2026-09-07 | 2027-02-19 | 2027-03-03 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Coming up: license expires September 7; query due July 21 |
| D-107 | Coach operator | 2025-06-02 | B | P | 2029-11-05 | 2027-10-09 | 2027-05-20 | Complete | Yes | 2025-05-28 | Full - pre-employment | 2026-05-28 | Overdue | Annual query overdue since May 28, 2026 |
| D-108 | Coach operator | 2023-09-12 | B | P | 2027-08-06 | 2027-09-20 | 2027-02-03 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Query due July 21 |
| D-109 | Coach operator | 2019-09-05 | B | P | 2028-09-22 | 2027-11-10 | 2027-03-13 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Query due July 21 |
| D-110 | Coach operator | 2012-10-02 | B | P | 2029-11-12 | 2026-11-12 | 2026-09-21 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Query due July 21 |
| D-111 | Coach operator | 2016-03-11 | B | P | 2029-08-24 | 2026-11-09 | 2026-12-19 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Query due July 21 |
| D-112 | Coach operator | 2013-12-19 | B | P | 2026-12-10 | 2026-11-15 | 2027-02-07 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Query due July 21 |
| D-113 | Coach operator | 2015-09-15 | A | P | 2026-12-09 | 2027-01-25 | 2027-02-20 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Query due July 21 |
| D-114 | Coach operator | 2023-03-13 | B | P | 2026-08-26 | 2027-10-06 | 2027-02-05 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Coming up: license expires August 26; query due July 21 |
| D-115 | Coach operator | 2020-08-04 | B | P | 2026-11-01 | 2026-12-25 | 2027-05-24 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Query due July 21 |
| D-116 | Coach operator | 2024-08-19 | B | P | 2027-08-26 | 2027-04-12 | 2026-08-21 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Coming up: record review due August 21; query due July 21 |
| D-117 | Coach operator | 2022-12-08 | B | P | 2027-08-10 | 2027-04-26 | 2026-11-26 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Query due July 21 |
| D-118 | Coach operator | 2021-07-27 | B | P | 2027-08-13 | 2027-12-02 | 2026-12-03 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Query due July 21 |
| D-119 | Coach operator | 2022-09-14 | B | P | 2029-10-26 | 2026-06-30 | 2027-01-03 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Medical certificate expired June 30; drove July 4, 5, 6, 7, 8, 10; file says "Complete"; query due July 21 |
| D-120 | Coach operator | 2024-03-08 | B | P | 2028-09-28 | 2027-02-13 | 2026-10-16 | Complete | Yes | 2025-07-21 | Limited - annual | 2026-07-21 | Runs out before signing | Query due July 21 |
| D-121 | Coach operator | 2026-03-16 | B | P | 2029-11-15 | 2026-10-15 | 2027-03-10 | Complete | Yes | 2026-03-12 | Full - pre-employment | 2027-03-12 | Current | None |
| D-122 | Coach operator | 2026-05-28 | B | P | 2029-08-15 | 2026-09-07 | 2027-05-22 | Complete | NO | 2026-05-26 | Limited - annual | 2027-05-26 | Current | Not in pool; limited query instead of full; 24 runs since June 4; medical certificate expires September 7 |
| V-201 | Minibus operator | 2022-04-07 | C |   | No file | No file | No file | No file | Not required | Not required |   |   |   | No driver file |
| V-202 | Minibus operator | 2023-09-18 | C |   | No file | No file | No file | No file | Not required | Not required |   |   |   | No driver file |
| V-203 | Minibus operator | 2024-08-05 | C |   | No file | No file | No file | No file | Not required | Not required |   |   |   | No driver file |
| V-204 | Minibus operator | 2025-03-03 | C |   | No file | No file | No file | No file | NO | None |   |   |   | No driver file; drove M-4 on June 14, 19, 27 and July 4 without a commercial license; not in pool; no query |
| S-001 | President | 2009-03-01 | B | P | No file | No file | No file | No file | NO | None |   |   |   | No driver file; not in pool; no query |
| S-031 | Mechanic | 2021-07-25 | B | P | No file | No file | No file | No file | NO | None |   |   |   | No driver file; not in pool; no query |

**Sheet: 12 Cost**

| New spending through December 31, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Cap is \$3,500, monthly charges included. Blue figures are inputs. Estimates are not quotes: the files give no price for exams or record checks. |   |   |   |   |   |
| Item | Quantity | Unit price | Months | Cost | Basis |
| Logging kit RL-200M for M-1 | 1 | 410 | 1 | 410 | Vendor letter RL-Q-11864, price holds to July 31 |
| On-site installation, M-1 | 1 | 165 | 1 | 165 | Same letter. 15 business days after a signed order |
| RouteLedger monthly charge, M-1 | 1 | 24 | 5 | 120 | August to December. Order July 21, installed by August 11 |
| DriverVault seats: V-201 to V-204, S-001, S-031 | 6 | 6 | 6 | 216 | July to December, Systems tab rate |
| Keystone enrollment: D-122, S-001, S-031 | 3 | 15 | 1 | 45 | Per driver per year. V-204 is not enrolled because V-204 comes off M-4 |
| DOT drug tests before driving: D-122, S-001, S-031 | 3 | 78 | 1 | 234 | Not needed for D-122 if the pre-employment result is found |
| Clearinghouse queries | 23 | 1.25 | 1 | 28.75 | 19 annual, D-107 annual, full queries for D-122, S-001, S-031 |
| Quoted or contract prices |   |   |   | 1218.75 |   |

… (the rest is in the original file)

## Memo\_to\_Pamela\_Wong\_Schedule\_C.docx

[Open the file](output/Memo_to_Pamela_Wong_Schedule_C.docx) · Word document, 39 KB

**MEMORANDUM**

**To:** Pamela Wong, President **From:** Yolanda Walsh, Compliance Manager **Copy:** Joseph Payne  
**Date:** July 14, 2026 **Subject:** Schedule C: what you can sign on July 24

##### Short answer

You can sign the attached Schedule C, because it states the gaps. You cannot sign one that says our monitoring is in place. **Line 10 is in place. Lines 2, 8 and 9 are in place with named exceptions. Lines 1, 3, 4, 5, 6 and 7 are not in place.** Line 11 lists 12 hours-of-service violations.

The answers are true today. The form must be true on the day you sign, so I will retest on July 23 and give you a final version. If the July dates below are met, lines 1 and 3 to 7 could improve, but I will change an answer only after testing it. Judy Whitfield says an exception with a date will not by itself hold up the renewal. The fixes cost about **\$2,389 of the \$3,500**. On the cameras, my answer is **no**.

##### Your July 4 run

You drove unit 1103 with 32 passengers booked. You hold the right license, but we have no log, driver file, medical certificate, random-pool enrollment or Clearinghouse query for you. RouteLedger closed your driving as yard moves. This is on lines 1, 3, 4, 7, 8 and 9, under S‑001. Please do not drive again until all of it is in place, and send me your hours for that day by July 17.

##### Off the road from today

Darnell Nelson takes these off the schedule today: **D‑119** (medical certificate expired June 30, drove 6 days since); **D‑122** (not in the testing pool, wrong Clearinghouse query); **S‑031** (road tests; not in the pool, no query); **V‑204 on minibus M‑4 only** (M‑4 holds 16 with the driver and requires a commercial license); and **unit 1107**, until its logging device is replaced. From July 15, no minibus operator drives without a medical certificate on file. We have none for the four of them, so coach operators may have to cover some minibus runs this week.

##### Line by line

| **Line**                | **Today**        | **Why**                                                                                                           | **Fix, owner and date**                                                                                                          |
|-------------------------|------------------|-------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| 1 Hours of service      | **Not in place** | RouteLedger uses truck limits. Alerts go to a mailbox closed April 3. Minibus and office drivers are not checked. | Passenger rule set and new alert recipients: Payne, July 14. Weekly check of all 28 drivers: Walsh, from July 20.                |
| 2 Logging devices       | With exceptions  | Unit 1107 down since June 19; the limit was June 27. V‑201 has needed a device since June 29.                     | Approve and fit the free 1107 replacement: Payne and Harrison, July 15. Device for M‑1: Payne orders July 21, working August 11. |
| 3 Unidentified driving  | **Not in place** | 15 events closed themselves as yard moves. 10 were not.                                                           | Stop auto-close: Payne, July 14. Assign all 15: Fisher, July 17.                                                                 |
| 4 Hours records         | **Not in place** | 90 days kept, 6 months required, no copy. January 14 to April 14 is lost. Another day goes each night.            | Download everything tonight: Payne, July 14. Then weekly: Walsh. Six full months held October 15.                                |
| 5 Daily vehicle reports | **Not in place** | 13 reports for 436 coach-days, none for minibuses. Unit 1101 ran June 23 to 26 with a brake air leak open.        | Daily reports on every vehicle, and a written hold for safety defects: Payne, Harrison and Nelson, July 15.                      |
| 6 Inspections           | **Not in place** | Emergency exits are due every 90 days; we set 180. 11 coaches are late, and minibuses are not scheduled.          | Reset and inspect 12 coaches and 4 minibuses: Harrison, July 22.                                                                 |
| 7 Driver files          | **Not in place** | The tracker reads license dates only. 6 of 28 drivers have no file.                                               | Reminders on all dates: Walsh, July 17. Six files complete: Walsh, August 7.                                                     |
| 8 Drug and alcohol      | With exceptions  | D‑122, S‑001, S‑031 and V‑204 are not in the pool.                                                                | Enroll and test the first three: Walsh, July 17. V‑204 comes off M‑4.                                                            |
| 9 Clearinghouse         | With exceptions  | D‑107 overdue since May 28. D‑122 had the wrong query. S‑001, S‑031 and V‑204 had none.                           | D‑107 and D‑122: Walsh, July 15. Move 19 annual queries from September 1 to July 20; **they run out July 21, before you sign**.  |
| 10 Accident register    | In place         | One recordable accident in 12 months, and it is listed.                                                           | Check the two earlier years: Walsh, July 22.                                                                                     |

##### The 12 violations

Six drivers drove more than 10 hours (D‑104, D‑106, D‑111, D‑113, D‑115, D‑117). Four drove after 15 hours on duty (D‑102, D‑109, D‑118, D‑120). Two drove after 70 hours in 8 days (D‑105, D‑114). RouteLedger alerted on none of these limits, so its 97.8% score does not help us. D‑102, D‑106, D‑109 and D‑120 still need to confirm what our records show; Robert Fisher will have that by July 17.

Nine of the 12 were built into the plan. All six 10-hour violations were on runs planned at 9.5 hours of driving or more. Three of the four 15-hour ones were New York charters parked in Lot K, where the driver must stay with the coach, so the wait counts as duty. From July 15 Darnell Nelson plans no single-driver run above 9 hours driving and puts a second driver on those charters.

##### Cameras: no

GuardView costs \$9,300 to install and \$480 a month. That is \$11,700 this year against \$3,500 available, and \$26,580 over the 36-month term. The 3% credit is \$5,592 a year, or \$16,776 over three years, so we would lose \$9,804. Cameras are not a condition of renewal and fix nothing on Schedule C. I would also decline the Plus plan (\$1,620): free weekly downloads do the same job for our records.

##### Cost through December 31, 2026

| **Item**                                                                                                  | **Cost**       |
|-----------------------------------------------------------------------------------------------------------|----------------|
| Logging device for minibus M‑1: \$410, installation \$165, five months at \$24                            | \$695.00       |
| DriverVault files for 6 more drivers, six months at \$6 each                                              | \$216.00       |
| Testing pool (\$45) and drug tests (\$234) for D‑122, S‑001 and S‑031; 23 Clearinghouse queries (\$28.75) | \$307.75       |
| 7 medical exams at \$150 and 6 driving-record checks at \$20. **My estimate; no quotes yet**              | \$1,170.00     |
| **Total. \$1,111.25 is left under the \$3,500 cap.** The other fixes need no new spending                 | **\$2,388.75** |

##### What I need from you by July 20

1\. Approve the \$2,388.75.

2\. Agree to stay off the road until you are cleared.

3\. Agree that counsel reads Schedule C before it goes out, because it discloses violations. Joseph Payne will arrange that for July 21.

The tests and records behind every line are in the workbook, Federal_Safety_Monitoring_Check_2026-07-14.xlsx.

## Schedule\_C\_completed\_2026-07-14.docx

[Open the file](output/Schedule_C_completed_2026-07-14.docx) · Word document, 40 KB

#### Schedule C: Fleet Safety Monitoring Systems

Independence Harbor Casualty, Passenger Transportation Unit  
Applicant: Tacony Creek Coach Lines, Inc., Philadelphia, PA Policy: IHC-PT-40931 Renewal date: August 1, 2026

This schedule covers federal motor carrier safety requirements. It forms part of the application. Answer as things stand on the date of signing. Work that is planned or ordered but not finished is not in place. A material misstatement may void coverage.

Use one of these answers for lines 1 to 10.

| **Answer**               | **Meaning**                                                                                                                                          |
|--------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| IN PLACE                 | A system covers every driver and vehicle the requirement applies to, measures against the correct requirement, and someone looks at what it reports. |
| IN PLACE WITH EXCEPTIONS | The system measures against the correct requirement and is looked at, but certain drivers, vehicles or dates fall outside it. List them.             |
| NOT IN PLACE             | There is no system, or it measures against the wrong requirement, or nobody looks at what it reports.                                                |

[TABLE]

Line 11. Hours-of-service violations from June 8 to July 12, 2026, whether or not the system reported them. Add rows as needed.

| **Driver** | **Date**                     | **Limit exceeded**                       | **By how much**                                                | **Did the system alert on this limit?**                                                                  |
|------------|------------------------------|------------------------------------------|----------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| D-104      | June 13, 2026                | 10 hours driving                         | 38 min (drove 10 h 38 min)                                     | No. RouteLedger is set to 11 h and raised no alert.                                                      |
| D-102      | June 14, 2026                | Driving after 15 hours on duty           | Drove 1 h 25 min after hour 15 (on duty 16 h 43 min in all)    | No. A 14 h window alert was raised at 9:30 PM. That limit does not apply to us, and no one received it.  |
| D-111      | June 20, 2026                | 10 hours driving                         | 52 min (drove 10 h 52 min)                                     | No. RouteLedger is set to 11 h and raised no alert.                                                      |
| D-113      | June 21, 2026                | 10 hours driving                         | 45 min (drove 10 h 45 min)                                     | No. RouteLedger is set to 11 h and raised no alert.                                                      |
| D-114      | June 21, 2026                | Driving after 70 hours on duty in 8 days | Drove 3 h 28 min after hour 70 (75 h 00 min on duty in 8 days) | No. RouteLedger restarted the count after 34 h off, which passenger carriers may not do.                 |
| D-120      | June 22, 2026 (into June 23) | Driving after 15 hours on duty           | Drove 43 min after hour 15 (on duty 16 h 01 min in all)        | No. A 14 h window alert was raised at 11:30 PM. That limit does not apply to us, and no one received it. |
| D-105      | June 26, 2026                | Driving after 70 hours on duty in 8 days | Drove 4 h 57 min after hour 70 (77 h 45 min on duty in 8 days) | No. Paper logs for June 22 to 25 (unit 1107) were not in RouteLedger.                                    |
| D-115      | June 27, 2026                | 10 hours driving                         | 47 min (drove 10 h 47 min)                                     | No. RouteLedger is set to 11 h and raised no alert.                                                      |
| D-106      | June 30, 2026                | 10 hours driving                         | 28 min (drove 10 h 28 min)                                     | No. RouteLedger is set to 11 h and raised no alert.                                                      |
| D-117      | July 3, 2026                 | 10 hours driving                         | 24 min (drove 10 h 24 min)                                     | No. RouteLedger is set to 11 h and raised no alert.                                                      |
| D-109      | July 4, 2026 (into July 5)   | Driving after 15 hours on duty           | Drove 1 h 19 min after hour 15 (on duty 16 h 37 min in all)    | No. A 14 h window alert was raised at 9:45 PM. That limit does not apply to us, and no one received it.  |
| D-118      | July 5, 2026                 | Driving after 15 hours on duty           | Drove 40 min after hour 15 (on duty 15 h 40 min in all)        | No. No alert was raised.                                                                                 |

Signed for the applicant by an officer: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Title: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_
