# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GSS\_BIA\_2026\_approved.xlsx

[Open the file](inputs/GSS_BIA_2026_approved.xlsx) · Excel workbook, 12 KB

**Sheet: Processes**

| Business Impact Analysis: processes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Gas Scheduling &amp; Settlements   \|   BIA cycle 2026, approved by S. Lynch (VP Commercial) March 17, 2026   \|   BD = business day, WD = working day of the month |   |   |   |   |   |   |   |
| ID | Process | Recovery time objective | Maximum tolerable outage | Calendar window | RTO inside window | Depends on | Impact if not done |
| SCH-01 | Receive shipper and producer nominations; submit nominations to the four downstream pipelines | 2 hours | 4 hours | - | - | FlowBook; pipeline EBBs; email; phones | Missed cycle: gas shut in or flowing unscheduled. Overrun penalties up to \$25/MMBtu when a pipeline has an OFO in effect. Two customers serve homes and hospitals. |
| SCH-02 | Confirm scheduled quantities; issue cuts; give confirmed schedule to Gas Control | 2 hours | 4 hours | - | - | FlowBook; pipeline EBBs; phones | Gas Control runs to the wrong numbers. Cuts must reach Gas Control within 15 minutes. |
| SCH-03 | Watch pipeline critical notices and OFOs; pass to Gas Control and customers | 1 hour | 2 hours | - | - | Pipeline EBBs; email; phones | Penalties and possible curtailment if an OFO is missed. |
| SCH-04 | Daily balancing: compare scheduled to actual, buy or sell gas to stay in tolerance | 24 hours | 48 hours | - | - | FlowBook; SCADA daily volume export | Imbalance builds roughly 1-3% of daily volume per day. Cash-out at penalty index past 5% for the month. |
| SCH-05 | Set up new contracts and amendments | 10 BD | 20 BD | - | - | FlowBook; shared drive | Low. Deals due to flow sooner go on the interim deal form. |
| SET-01 | Validate and allocate daily measured volumes | 3 BD | 5 BD | WD1 to WD6 | 1 BD | MeasureNet; SCADA daily volume export | Holds up month-end close and every settlement after it. |
| SET-02 | Producer settlement statements and payments (38 producers, about \$6.2 million a month) | 5 BD | 10 BD | WD15 to pay date | 1 BD | SettlePro; ERP; bank file | Late payment interest and loss of producer confidence. Pay date is the last working day of the month. |
| SET-03 | Gathering and transportation invoices | 5 BD | 10 BD | WD7 to WD9 | 1 BD | SettlePro; ERP | About \$2.9 million a month in receivables. Invoices are due out by WD9. |
| SET-04 | Imbalance statements and cash-out invoices | 10 BD | 20 BD | - | - | FlowBook; SettlePro | Low in the short term. |
| SET-05 | Prior-period adjustments | 20 BD | 40 BD | - | - | MeasureNet; SettlePro | Low. Usually 10-15 open at any time. |
| SET-06 | Monthly volume and margin report | 15 BD | 30 BD | - | - | FlowBook; SettlePro | Low. Goes to Commercial management only. |
| SET-07 | Contract file scanning project | 60 BD | None set | - | - | Shared drive | None. |

**Sheet: Systems**

| Systems and IT recovery commitments |   |   |   |   |   |
|---|---|---|---|---|---|
| IT recovery times confirmed by IT Infrastructure, February 2026. RPO = most data that could be lost. |   |   |   |   |   |
| System | Used for | Where it runs | IT recovery time | RPO | Processes |
| FlowBook | Nominations, scheduling, contracts, customer portal | Hosted by Corridor Systems; web sign-in, no VPN | 24 hours | 1 hour | SCH-01, 02, 04, 05; SET-04, 06 |
| MeasureNet | Meter data, validation, allocation | On-site server, Boulder office; VPN needed | 48 hours | 24 hours | SET-01, 05 |
| SettlePro | Plant and producer settlement, invoices | On-site server, Boulder office; VPN needed | 72 hours | 24 hours | SET-02, 03, 04, 05, 06 |
| ERP | Payables, receivables, general ledger | Cloud | 24 hours | 4 hours | SET-02, 03 |
| Microsoft 365 | Email, Teams, shared drive (SharePoint) | Cloud | 4 hours | 1 hour | All |
| Phones | Softphone on laptop and mobile app; scheduling line 918-555-0150 is recorded | Cloud | 4 hours | n/a | All |
| VPN | Remote access to on-site servers | Boulder office with failover at Sand Springs | 4 hours | n/a | SET-01, 02, 03, 05 |
| SCADA daily volume export | CSV of daily metered volumes, sent by Gas Control on request | Gas Control (covered by the Gas Control plan) | 4 hours | 15 minutes | SCH-04, SET-01 |
| Pipeline EBBs (4) | Downstream pipeline nomination websites | Run by each pipeline; public internet, own user ID per person | Not ours | n/a | SCH-01, 02, 03 |
| RedAlert | Company mass-notification tool: text, voice, email | Cloud, independent of Microsoft 365 | 1 hour | n/a | Staff notification |

**Sheet: Minimum staff**

| Minimum staff by time since the disruption |   |   |   |   |
|---|---|---|---|---|
| People needed on a weekday, not FTE. Use one of the two settlements rows, depending on the date. Department headcount is 6. |   |   |   |   |
| Group | 0-4 hours | 4-24 hours | Days 2-5 | Week 2 on |
| Lead (manager or acting manager) | 1 | 1 | 1 | 1 |
| Scheduling: SCH-01, 02, 03, with SCH-04 from 24 hours | 2 | 2 | 2 | 3 |
| Settlements and measurement, outside a calendar window | 0 | 0 | 1 | 2 |
| Settlements and measurement, inside a calendar window | 0 | 1 | 2 | 2 |

**Sheet: Workplace**

| Workplace and equipment set aside for the department |   |
|---|---|
| From the 2026 workplace allocation, Facilities and Risk &amp; Compliance. |   |
| Item | Detail |
| Continuity seats | Seats 1-4 of 10 at Sand Springs field office, 1200 block of Morrow Road, about 9 miles west of the Boulder office. Accounting has seats 5-8; Crisis Management Team has 9-10. |
| Seat 1 and 2 | Two monitors each, docking station |
| Seat 3 | One monitor, docking station |
| Seat 4 | Desktop PC with MeasureNet client, two monitors |
| Power and network | Generator with 48 hours of fuel. Company fiber, with cellular failover. |
| Getting in | Field office staffed 6:00 am to 6:00 pm weekdays. After hours, Gas Control unlocks the door remotely: 918-555-0110. |
| Available | Within 1 hour of a call to the Field Office Coordinator, 918-555-0164 |
| Continuity kit | Grey case in the Sand Springs supply room. 2 mobile hotspots, 1 spare laptop, 2 phone chargers, encrypted USB drive, printed contact list, 20 blank manual nomination sheets, 10 interim deal forms. |
| Work from home | Approved for all staff who have a laptop. Home internet details are in the roster. |

**Sheet: 2026 calendar**

| Settlements calendar, June to December 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Company holidays in this period: Jun 19, Jul 3, Sep 7, Nov 26, Nov 27, Dec 25. |   |   |   |   |   |   |
| Month | WD1 | WD6 | WD7 | WD9 (invoices out) | WD15 | Pay date (last WD) |
| June 2026 | 2026-06-01 | 2026-06-08 | 2026-06-09 | 2026-06-11 | 2026-06-22 | 2026-06-30 |
| July 2026 | 2026-07-01 | 2026-07-09 | 2026-07-10 | 2026-07-14 | 2026-07-22 | 2026-07-31 |
| August 2026 | 2026-08-03 | 2026-08-10 | 2026-08-11 | 2026-08-13 | 2026-08-21 | 2026-08-31 |
| September 2026 | 2026-09-01 | 2026-09-09 | 2026-09-10 | 2026-09-14 | 2026-09-22 | 2026-09-30 |
| October 2026 | 2026-10-01 | 2026-10-08 | 2026-10-09 | 2026-10-13 | 2026-10-21 | 2026-10-30 |
| November 2026 | 2026-11-02 | 2026-11-09 | 2026-11-10 | 2026-11-12 | 2026-11-20 | 2026-11-30 |
| December 2026 | 2026-12-01 | 2026-12-08 | 2026-12-09 | 2026-12-11 | 2026-12-21 | 2026-12-31 |

## GSS\_Contacts\_May2026.xlsx

[Open the file](inputs/GSS_Contacts_May2026.xlsx) · Excel workbook, 11 KB

**Sheet: Pipelines**

| Downstream pipelines: scheduling desks |   |   |   |   |
|---|---|---|---|---|
| All four desks are staffed 24 hours. "If EBB is not available" is what each pipeline will accept from us. |   |   |   |   |
| Pipeline | Our account | Scheduling desk | Email | If EBB is not available |
| Prairie Junction Pipeline | PJ-40417 | 620-555-0118 | gasscheduling@prairiejunctionpl.com | Emailed nomination sheet, then a call to confirm receipt |
| Mid-Basin Interstate Gas | MBG-2286-T | 405-555-0136 | noms@midbasingas.com | Emailed nomination sheet, then a call to confirm receipt |
| Southern Flint Pipeline | SF 7731 | 316-555-0142 | scheduling@southernflint.com | By phone on a recorded line, with an email to follow |
| Arkoma Header System | AHS-0093 | 918-555-0187 | controlroom@arkomaheader.com | By phone, only when their own EBB is down |

**Sheet: Shippers and producers**

| Customers who nominate on our system |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Lines = nomination lines on a normal Timely cycle. Average daily volume in MMBtu, first quarter 2026. Group = order for notices. |   |   |   |   |   |   |
| Customer | Type | Group | Lines | Avg daily volume | Nominations phone | Email |
| Osage Plains Municipal Gas Authority | End user, human needs | A | 6 | 21500 | 918-555-0121 | gasdesk@osageplainsgas.org |
| Green Country Hospital Energy Pool | End user, human needs | A | 3 | 4800 | 918-555-0122 | plantops@gchep.org |
| Blackjack Oak Operating | Producer | B | 9 | 48200 | 918-555-0123 | marketing@blackjackoak.com |
| Turkey Mountain Petroleum | Producer | B | 8 | 39600 | 918-555-0124 | gasmarketing@turkeymtnpet.com |
| Lost City Energy Partners | Producer | B | 7 | 36900 | 405-555-0125 | noms@lostcityenergy.com |
| Wildhorse Gas Marketing | Marketer | B | 8 | 33400 | 713-555-0126 | scheduling@wildhorsegas.com |
| Rogers Point Glass Works | End user, industrial | B | 3 | 12700 | 918-555-0127 | utilities@rogerspointglass.com |
| Deep Fork Resources | Producer | C | 5 | 18300 | 405-555-0128 | production@deepforkres.com |
| Candy Creek Production | Producer | C | 4 | 9100 | 918-555-0129 | office@candycreekprod.com |
| Salt Fork Gathering Partners | Producer | C | 4 | 8700 | 580-555-0130 | ops@saltforkgp.com |
| Chautauqua Hills Operating | Producer | C | 3 | 5200 | 620-555-0131 | gas@chautauquahills.com |
| Pecan Bottom Energy | Producer | C | 2 | 2900 | 918-555-0132 | bj.office@pecanbottom.com |
| Total |   |   | 62 | 241300 |   |   |
| Group A: call first. Group B: call next. Group C: email, and call back anyone who does not acknowledge. |   |   |   |   |   |   |
| The other 26 producers we pay do not nominate. They only need a notice if a payment or statement will be late. |   |   |   |   |   |   |

**Sheet: Internal and vendors**

| Internal contacts and vendors |   |   |   |
|---|---|---|---|
| COO, CEO and other Crisis Management Team members are reached through the duty officer. |   |   |   |
| Contact | Hours | Phone | Email |
| Crisis Management Team duty officer | 24 hours | 918-555-0140 | cmt@hominyridgemidstream.com |
| Gas Control (Boulder office, backup room at Sand Springs) | 24 hours | 918-555-0110 | gascontrol@hominyridgemidstream.com |
| IT Service Desk | 24 hours | 918-555-0120 | itservice@hominyridgemidstream.com |
| Stephen Lynch, VP Commercial | Mobile any time | 918-555-0180 | slynch@hominyridgemidstream.com |
| Nancy Santos, Director, Risk &amp; Compliance | Mobile any time | 918-555-0181 | nsantos@hominyridgemidstream.com |
| Keoni Guzman, Business Continuity Planner | Mobile any time | 918-555-0182 | kguzman@hominyridgemidstream.com |
| Controller's office | Weekdays 8-5; after hours through the CMT duty officer | 918-555-0160 | controller@hominyridgemidstream.com |
| Corporate Communications | Weekdays 8-5; after hours through the CMT duty officer | 918-555-0161 | communications@hominyridgemidstream.com |
| Regulatory Affairs | Weekdays 8-5; after hours through the CMT duty officer | 918-555-0162 | regulatory@hominyridgemidstream.com |
| Facilities, Boulder office | 24 hours | 918-555-0163 | facilities@hominyridgemidstream.com |
| Field Office Coordinator, Sand Springs | Weekdays 6-6; after hours through Gas Control | 918-555-0164 | sandsprings@hominyridgemidstream.com |
| Corridor Systems (FlowBook support), contract CS-11852 | 24 hours; ask for Severity 1 | 800-555-0147 | support@corridorsystems.com |

## GSS\_Roster\_Skills\_Access.xlsx

[Open the file](inputs/GSS_Roster_Skills_Access.xlsx) · Excel workbook, 9 KB

**Sheet: Roster**

| Gas Scheduling &amp; Settlements: staff roster |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Current at May 4, 2026. Maintained by D. Spencer. |   |   |   |   |   |   |   |   |
| Name | Title | Reports to | Home | Desk phone | Mobile | Computer | Home internet | Mobile hotspot |
| Dana Spencer | Manager, Gas Scheduling &amp; Settlements | Stephen Lynch, VP Commercial | Broken Arrow | 918-555-0151 | 918-555-0171 | Laptop | Cable | Yes |
| Charlotte Coleman | Lead Gas Scheduler | Dana Spencer | Tulsa (Brookside) | 918-555-0152 | 918-555-0172 | Laptop | Fiber | Yes |
| Reggie Ross | Gas Scheduler | Charlotte Coleman | Sapulpa | 918-555-0153 | 918-555-0173 | Laptop | Cable | Yes |
| Jessica Gonzalez | Gas Scheduler / Contract Administrator | Charlotte Coleman | Bixby | 918-555-0154 | 918-555-0174 | Laptop | Fiber | Yes |
| Shirley Dean | Settlements Supervisor | Dana Spencer | Claremore (rural) | 918-555-0155 | 918-555-0175 | Laptop | None usable; weak cell signal | No |
| Mason Estrada | Measurement &amp; Allocation Analyst | Shirley Dean | Sand Springs | 918-555-0156 | 918-555-0176 | Desktop at Boulder | Cable | No |

**Sheet: Skills**

| Who can do what |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P = does it now   B = backup, can do it without help   T = in training, needs supervision   - = no |   |   |   |   |   |   |   |   |   |   |   |
| Name | SCH-01 | SCH-02 | SCH-03 | SCH-04 | SCH-05 | SET-01 | SET-02 | SET-03 | SET-04 | SET-05 | SET-06 |
| Dana Spencer | B | B | B | B | B | - | B | - | - | - | P |
| Charlotte Coleman | P | B | P | P | B | - | - | - | - | - | - |
| Reggie Ross | B | P | B | B | - | - | - | - | - | - | - |
| Jessica Gonzalez | B | B | B | - | P | T | - | B | B | - | - |
| Shirley Dean | - | - | - | - | - | B | P | P | P | B | B |
| Mason Estrada | - | - | - | T | - | P | T | B | B | P | - |

**Sheet: EBB access**

| Pipeline EBB user access |   |   |   |   |
|---|---|---|---|---|
| Submit = can enter nominations. Admin = can add, reset or remove our users on that pipeline. IDs are personal and are not shared. |   |   |   |   |
| Name | Prairie Junction Pipeline | Mid-Basin Interstate Gas | Southern Flint Pipeline | Arkoma Header System |
| Dana Spencer | Submit + Admin | Submit + Admin | Submit + Admin | Submit + Admin |
| Charlotte Coleman | Submit + Admin | Submit + Admin | Submit | Submit |
| Reggie Ross | Submit | Submit | Submit | Submit |
| Jessica Gonzalez | Submit | Submit | Submit | No ID |
| Shirley Dean | View only | View only | View only | View only |
| Mason Estrada | No ID | No ID | No ID | No ID |

**Sheet: On-call**

| On-call rotation, June to August 2026 |   |   |
|---|---|---|
| Runs Monday 7:00 am to the next Monday 7:00 am. Covers weekdays after 5:00 pm, weekends and holidays, working from home. |   |   |
| Week starting | On-call scheduler | Second call |
| 2026-06-01 | Charlotte Coleman | Reggie Ross |
| 2026-06-08 | Reggie Ross | Jessica Gonzalez |
| 2026-06-15 | Jessica Gonzalez | Charlotte Coleman |
| 2026-06-22 | Charlotte Coleman | Reggie Ross |
| 2026-06-29 | Reggie Ross | Jessica Gonzalez |
| 2026-07-06 | Jessica Gonzalez | Charlotte Coleman |
| 2026-07-13 | Charlotte Coleman | Reggie Ross |
| 2026-07-20 | Reggie Ross | Jessica Gonzalez |
| 2026-07-27 | Jessica Gonzalez | Charlotte Coleman |
| 2026-08-03 | Charlotte Coleman | Reggie Ross |
| 2026-08-10 | Reggie Ross | Jessica Gonzalez |
| 2026-08-17 | Jessica Gonzalez | Charlotte Coleman |
| 2026-08-24 | Charlotte Coleman | Reggie Ross |

## Manual\_Nomination\_Drill\_2025-10-14.xlsx

[Open the file](inputs/Manual_Nomination_Drill_2025-10-14.xlsx) · Excel workbook, 7 KB

**Sheet: Drill timings**

| Manual nomination drill: timings |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| October 14, 2025. FlowBook treated as down from 7:00 am. C. Coleman and R. Ross on the desk, D. Spencer timing. All times Central. |   |   |   |   |   |   |   |   |   |   |   |
| Minutes from start to last nomination accepted |   |   |   |   |   |   |   |   |   |   |   |
| Cycle | Nominations due | Gas flows | Build the sheet, two people | Build the sheet, one person | Prairie Junction (desk 1) | Arkoma Header (desk 1) | Mid-Basin (desk 2) | Southern Flint (desk 2) | Total, two people | Total, one person | Normal time in FlowBook |
| Timely | 13:00 | next gas day, 9:00 am | 12 | 20 | 52 | 26 | 40 | 32 | 90 | 170 | 35 |
| Evening | 18:00 | next gas day, 9:00 am | 5 | 10 | 18 | 7 | 14 | 11 | 30 | 60 | 15 |
| Intraday 1 | 10:00 | same day, 2:00 pm | 7 | 10 | 15 | 7 | 13 | 10 | 30 | 55 | 15 |
| Intraday 2 | 14:30 | same day, 6:00 pm | 5 | 10 | 14 | 6 | 11 | 9 | 25 | 50 | 15 |
| Intraday 3 | 19:00 | same day, 10:00 pm | 5 | 10 | 10 | 5 | 8 | 7 | 20 | 40 | 10 |
| Two people: the sheet is built together, then each person takes two pipelines at the same time. One person: everything in sequence. |   |   |   |   |   |   |   |   |   |   |   |
| Timely had 62 lines that day, a normal load. Intraday cycles had 9 to 20. |   |   |   |   |   |   |   |   |   |   |   |
| Times include checking entries against the sheet before submitting. They do not include any margin. |   |   |   |   |   |   |   |   |   |   |   |
| All five cycles were entered in the pipelines' test sites. No nominations were rejected. Two lines on Mid-Basin were keyed to the wrong meter and caught in the check. |   |   |   |   |   |   |   |   |   |   |   |
| Evening and Intraday 3 were worked from home by R. Ross and C. Coleman. |   |   |   |   |   |   |   |   |   |   |   |
| Pipeline confirmations come back 3.5 hours after the Timely deadline (4:30 pm) and 2.5 hours after the others. Scheduled quantities post 30 minutes after that. |   |   |   |   |   |   |   |   |   |   |   |

## RM-210\_Crisis\_Management\_Policy\_rev5.pdf

[Open the file](inputs/RM-210_Crisis_Management_Policy_rev5.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Hominy Ridge Midstream, LLC   |   RM-210 rev 5   |   Internal
Page 1
Crisis Management and Continuity Policy
Policy RM-210, revision 5. Effective October 1, 2025. Owner: Director, Risk & Compliance. Approved by the
President and CEO.
1. Purpose and scope
This policy sets out who makes decisions during a disruption, how people are told, and how departments keep
essential work going. It applies to every department of Hominy Ridge Midstream, LLC. Life safety always
comes first. Building evacuation, shelter and medical response are covered by the Emergency Action Plan
(EHS-101), and pipeline emergencies by the Emergency Response Plan (OPS-300). Department continuity
plans start once people are safe.
2. Process tiers
Tiers follow the recovery time objective (RTO) in the approved business impact analysis.
Tier
RTO
What happens when the department plan is active
1
4 hours or less
Continues. Only the Crisis Management Team may suspend it.
2
More than 4 hours, up to 24 hours or 1
business day
Continues or is recovered within its RTO. The vice president may
suspend it.
3
More than 1 and up to 5 business days
May be suspended by the department manager. Must be
suspended when fewer than 60% of the department's positions are
available.
4
More than 5 business days
Suspended when the plan is activated. Staff move to Tier 1 and 2
work.
Where the business impact analysis gives a shorter RTO for a calendar window, the process takes the tier of
the shorter RTO while that window is open.
Suspended processes restart in tier order. Within a tier, the department plan sets the order. Tier 4 work restarts
only after the plan is stood down.
3. Incident levels
Level
Description
Declared by
Coordinated by
1
One department affected. The department can
manage it with its own plan and normal IT or
Facilities support.
Department manager or
acting manager
Department manager
2
Two or more departments affected, or a Tier 1
process is expected to pass its RTO with no working
fallback.
Crisis Management Team
(CMT) duty officer
Crisis Management
Team, chaired by the
Chief Operating Officer
3
Company-wide, or a threat to the company's ability to
operate or be governed.
President and CEO, or the
COO if the CEO cannot be
reached
Crisis Management Team
At Level 2 or 3 the department keeps running its own plan. Its manager reports to the CMT, which can change
priorities between departments.

--- page 2 of 3 ---
Hominy Ridge Midstream, LLC   |   RM-210 rev 5   |   Internal
Page 2
4. Activating a department plan
•
The department manager decides within 30 minutes of learning of the disruption.
•
If the manager does not answer within 15 minutes, the person who noticed the problem calls the next
person in the order of succession, and so on down the list.
•
The person who activates the plan tells the CMT duty officer (918-555-0140, 24 hours) within 15 minutes of
activating.
•
A shift lead may start a manual workaround before the plan is activated if waiting would miss a deadline.
The shift lead tells the manager or acting manager within 15 minutes of starting.
•
Every decision is written in the activation log with the time and the name of the person who made it.
5. Succession
Each department plan names at least two alternates for the manager, in order. The acting manager holds all of
the manager's authority in section 6 from the time they take over, for up to 72 hours. The vice president may
extend it in writing. The handover, in both directions, is recorded in the activation log. Where no alternate can
be reached, the vice president takes charge.
6. Authority: Commercial departments
Decision
Lead Scheduler
Manager or acting
manager
VP Commercial
Activate or stand down the department plan at
Level 1
No
Yes
Yes
Move department staff to home working or to
their assigned continuity seats
No
Yes
Yes
Balancing purchases or sales of gas, per day
Up to 2,500
MMBtu
Up to 10,000 MMBtu
Above 10,000 MMBtu
Emergency spending, per incident
None
Up to $5,000
Up to $50,000
Suspend Tier 3 work
No
Yes
Yes
Suspend Tier 2 work
No
No
Yes
Approve a producer settlement payment
No
Up to $500,000 per
producer
Above $500,000
Pay producers on an estimate
No
Recommends
Approves. The
Controller releases the
payment.
Nobody approves a payment they prepared. If the acting manager prepared a settlement run, approval goes to
the VP Commercial. This does not change during an incident. If the VP Commercial cannot be reached, the
CMT chair holds the VP's authority.

--- page 3 of 3 ---
Hominy Ridge Midstream, LLC   |   RM-210 rev 5   |   Internal
Page 3
7. Telling people
Who
By when
Sent by
Department staff
Within 30 minutes of activation. Anyone who has
not replied in 15 minutes gets a phone call.
Manager or acting manager,
using RedAlert
CMT duty officer
Within 15 minutes of activation
Person who activated the plan
Departments that depend on the
affected work
Within 30 minutes of activation
Manager or acting manager
Customers and suppliers affected
First notice within 1 hour of activation
Department, using wording in
its approved plan
Status updates go to the vice president and the CMT duty officer every 4 hours at Level 1 and every 2 hours at
Level 2 or 3. Each update covers what is down, what is working, what has been decided, what is needed, and
the time of the next update.
8. Who may speak for the company
•
Customers and suppliers: the department may send operational notices in the wording of its approved
plan without further clearance. Anything else needs the vice president's approval.
•
News media and social media: Corporate Communications only. Staff take a name and number and pass
it on.
•
Regulators: Regulatory Affairs only, including the Oklahoma Corporation Commission.
•
Claims, penalties and fault: nobody discusses these with a customer or supplier during an incident.
9. Standing down and follow-up
The plan is stood down by someone with authority to activate it, or by the CMT at Level 2 or 3. Before that,
systems must be checked by their users, manual work must be entered and reconciled, and staff must be told.
The department manager and Risk & Compliance hold a review within 10 business days. Plan changes from
the review are made within 30 days.
10. Keeping plans current
•
Plan review and reapproval: every 12 months, and within 30 days of a major change in systems, staff or
location.
•
Contact lists: checked every quarter.
•
Call-tree test: twice a year, one of them outside working hours.
•
Tabletop exercise: once a year. Departments with Tier 1 work also run a hands-on test of their main
workaround once a year.
•
Copies: the Risk & Compliance SharePoint library, the department's continuity kit (printed and on the
encrypted USB drive), and one printed copy at home for the manager and each alternate.
Plans contain personal phone numbers and are marked "Internal: restricted".
```

## RM-211\_Department\_Continuity\_Plan\_Template\_rev4.docx

[Open the file](inputs/RM-211_Department_Continuity_Plan_Template_rev4.docx) · Word document, 40 KB

\[Department name\]

*Blue italic text is guidance. Delete it when the section is written. Keep the headings and their order. Add rows and tables as you need them.*

| **Document control** |                                     |
|----------------------|-------------------------------------|
| Plan number          | DCP-\[department code\]             |
| Version and date     |                                     |
| Plan owner           |                                     |
| Prepared by          |                                     |
| Approved by          | \[Vice president\] Signature: Date: |
| Accepted by CMT      | Date:                               |
| Effective            |                                     |
| Next review due      |                                     |
| Copies held          |                                     |

#### 1. Purpose, scope and assumptions

*What this plan covers, what it leaves to other plans, and what it takes for granted. Half a page at most.*

#### 2. Team, succession and authority

##### 2.1 Team roles during an incident

| **Role** | **Person** | **Backup** | **What they do** |
|----------|------------|------------|------------------|
|          |            |            |                  |
|          |            |            |                  |
|          |            |            |                  |

##### 2.2 Order of succession

| **Order** | **Name and title** | **Mobile** | **Limits or conditions** |
|-----------|--------------------|------------|--------------------------|
|           |                    |            |                          |
|           |                    |            |                          |
|           |                    |            |                          |

##### 2.3 Authority during an incident

*Who can decide what, and up to what amount. Say what happens when the usual approver is missing.*

| **Decision** | **Who decides** | **If not reached** |
|--------------|-----------------|--------------------|
|              |                 |                    |
|              |                 |                    |
|              |                 |                    |

#### 3. Activation and decisions

##### 3.1 When to activate, and at what level

| **What has happened** | **Level** | **Who declares** | **First move** |
|-----------------------|-----------|------------------|----------------|
|                       |           |                  |                |
|                       |           |                  |                |
|                       |           |                  |                |

##### 3.2 The first two hours

*Numbered steps or a timeline. Each has a person and a time limit. Cover a working day, and nights or weekends if the department works then.*

##### 3.3 Fixed deadlines and latest decision times

*For work with a clock on it: the deadline, the time needed by hand, and the latest time to switch to the workaround. Show how the times were worked out.*

| **Deadline** | **Time** | **Time needed by hand** | **Margin** | **Switch no later than** |
|--------------|----------|-------------------------|------------|--------------------------|
|              |          |                         |            |                          |
|              |          |                         |            |                          |
|              |          |                         |            |                          |

#### 4. Communications

##### 4.1 Call tree

##### 4.2 Who tells whom

| **Audience** | **By when** | **Sent by** | **How** | **If that is down** |
|--------------|-------------|-------------|---------|---------------------|
|              |             |             |         |                     |
|              |             |             |         |                     |
|              |             |             |         |                     |

##### 4.3 Message wording

*Write the messages out in full, ready to send. Leave blanks only for facts of the day. At least: staff, customers or suppliers, all clear, and a late payment or service notice if the department makes payments.*

##### 4.4 Status updates

#### 5. Process priorities

*Every process in the BIA, in order of recovery. Show the tier under RM-210 and any calendar window.*

| **Priority** | **ID and process** | **Tier** | **RTO** | **Calendar window** | **Primary** | **Backup** |
|--------------|--------------------|----------|---------|---------------------|-------------|------------|
|              |                    |          |         |                     |             |            |
|              |                    |          |         |                     |             |            |
|              |                    |          |         |                     |             |            |

#### 6. Work to suspend, and order of restart

*What stops, when it stops, who says so, who is freed up and where they go, and what order work restarts in.*

| **Order** | **Process** | **Stops when** | **Decided by** | **Staff freed, and where they go** | **Restart** |
|-----------|-------------|----------------|----------------|------------------------------------|-------------|
|           |             |                |                |                                    |             |
|           |             |                |                |                                    |             |
|           |             |                |                |                                    |             |

#### 7. Continuity strategies

##### 7.1 Workplace not available

*Who works where, on day 1 and after.*

##### 7.2 Systems not available

*For each system: IT recovery time against the RTO of the work that uses it, and the workaround that covers any difference.*

##### 7.3 Staff not available

*What keeps running and what stops at each staffing level, down to one person.*

##### 7.4 Outside service not available

#### 8. Workaround procedures

*One procedure for each Tier 1, 2 and 3 process. Write them for a backup who has not done it lately: what starts it, what is needed, the steps, the check, the record to keep.*

#### 9. Resources

##### 9.1 People and seats over time

| **Need** | **0-4 hours** | **4-24 hours** | **Days 2-5** | **Week 2 on** |
|----------|---------------|----------------|--------------|---------------|
|          |               |                |              |               |
|          |               |                |              |               |
|          |               |                |              |               |

##### 9.2 Equipment and systems

##### 9.3 Records needed, and where copies are kept

| **Record** | **Where it normally is** | **Backup copy** | **Who keeps it current** |
|------------|--------------------------|-----------------|--------------------------|
|            |                          |                 |                          |
|            |                          |                 |                          |
|            |                          |                 |                          |

#### 10. Return to normal

*Checks before going back, how manual work is entered and reconciled, who signs off, and who stands the plan down.*

#### 11. Contacts

*Staff, internal, customers, suppliers. Put them in the order they would be called.*

#### 12. Known gaps and actions

*Places where the plan does not yet fully cover the need. Give each one an interim measure, a proposed owner and a proposed date.*

| **No.** | **Gap** | **What we do until it is fixed** | **Action** | **Owner** | **Date** |
|---------|---------|----------------------------------|------------|-----------|----------|
|         |         |                                  |            |           |          |
|         |         |                                  |            |           |          |
|         |         |                                  |            |           |          |

#### 13. Training, testing and upkeep

#### Appendix A. Desk card

*One printed page. What the person on shift needs in the first hour: who can decide, the latest switch times, the first steps, and the phone numbers.*

#### Appendix B. Activation log

| **Time** | **What happened or was decided** | **Decided by** | **Told to** | **Initials** |
|----------|----------------------------------|----------------|-------------|--------------|
|          |                                  |                |             |              |
|          |                                  |                |             |              |
|          |                                  |                |             |              |
|          |                                  |                |             |              |
|          |                                  |                |             |              |
|          |                                  |                |             |              |
|          |                                  |                |             |              |
|          |                                  |                |             |              |
|          |                                  |                |             |              |
|          |                                  |                |             |              |
|          |                                  |                |             |              |
|          |                                  |                |             |              |
|          |                                  |                |             |              |
|          |                                  |                |             |              |

## Working\_Session\_Notes\_2026-05-07.docx

[Open the file](inputs/Working_Session_Notes_2026-05-07.docx) · Word document, 40 KB

#### Working session: Gas Scheduling & Settlements continuity

Thursday, May 7, 2026, 1:30 to 3:45 pm, Boulder office, room 4B  
Present: Dana Spencer, Charlotte Coleman, Shirley Dean, Nancy Santos (notes)  
Checked by Dana and Shirley on May 11.

##### How the desk runs

- Desk is staffed 7:00 am to 5:00 pm weekdays. After that, weekends and holidays, one on-call scheduler works from home with a laptop. Evening and Intraday 3 are always worked by the on-call person. On weekends and holidays the on-call person works all five cycles.

- The gas day starts at 9:00 am Central. We work to the standard industry cycles: Timely 1:00 pm, Evening 6:00 pm, Intraday 1 at 10:00 am, Intraday 2 at 2:30 pm, Intraday 3 at 7:00 pm.

- Customers send nominations through the FlowBook portal by 11:00 am. Some email. If a customer sends nothing, yesterday's nomination rolls forward. Most lines do not change from one day to the next.

- Gas Control needs the confirmed schedule by 8:00 am every day for the gas day starting at 9:00. They need any cut within 15 minutes.

- Gas Control is on the third floor with its own plan and its own backup room at Sand Springs. Not part of this plan.

##### What has happened before

- January 24-26 ice storm. Nobody could get downtown for two days. Schedulers worked from home with no trouble. Mason could not, because his computer is a desktop at Boulder. Measured volumes were three days behind.

- March 10 FlowBook outage, 8:50 am to 2:10 pm. Corridor Systems kept saying "another 30 minutes". Charlotte went to manual at 12:10. She got three pipelines in by 1:00 but missed Timely on Arkoma Header and had to use Evening. Dana was on a flight and nobody was sure who could make the call.

- Dana: "I want a time on the wall. If it is not back by that time, we go manual, and nobody has to ask me."

##### Going manual

- Use the October drill times plus 30 minutes of margin for every cycle. Use the two-person times when two schedulers are on and the one-person times when one is.

- The senior scheduler on shift makes the call. On-call, that is the on-call scheduler.

- FlowBook counts as back only when a scheduler has signed in, opened today's nominations and checked the last update time. A vendor message does not count.

- Once a cycle is started by hand, finish it by hand, even if FlowBook comes back.

- On a weekend or after hours, the on-call scheduler calls out the second-call person as soon as they go manual.

##### Nominations and confirmations by hand (Charlotte)

- Start from the last confirmed schedule. FlowBook emails it as a PDF at 5:30 pm and 10:30 pm, and it saves to the shared drive. The on-call scheduler also saves both to their laptop.

- Build the manual nomination sheet: one row per line, with customer, contract, receipt meter, delivery meter, pipeline, volume. The blank is in the shared drive folder "Desk kit" and on the USB drive in the continuity kit.

- Change only the lines where a customer has sent something new. Ask customers to email the scheduling mailbox or call the desk line. Everything else rolls forward.

- Check total receipts equal total deliveries, after fuel, before keying anything.

- Sign in to each pipeline EBB with your own ID and enter the lines. With two people: one takes Prairie Junction and Arkoma Header, the other takes Mid-Basin and Southern Flint. Alone: go in order of size, Prairie Junction, Mid-Basin, Southern Flint, Arkoma Header.

- The second person, or you on a second pass, checks meter numbers and volumes against the sheet before submitting. Save the confirmation page as PDF.

- When scheduled quantities post, compare to the sheet. If a pipeline has cut us, share the cut across interruptible customers first, then firm customers pro rata. The human needs customers are firm and are cut last.

- Phone Gas Control with cuts, then email them the sheet. They read the totals back.

- Critical notices: FlowBook normally collects these. By hand, one person opens the notices page on all four EBBs every 30 minutes from 7:00 am to 10:00 pm and logs the time. Any OFO goes to Gas Control by phone at once, then to affected customers.

##### Balancing by hand (Reggie's note, read out by Charlotte)

- Ask Gas Control for the SCADA daily volume export. Compare to the manual sheet by pipeline. Keep a running total for the month. We act when a pipeline is off by more than 3% for the month.

- Buy or sell through the same counterparties by phone. Confirm by email with volume, price, pipeline and gas day. Dollar and volume limits are in RM-210.

##### Settlements and measurement by hand (Shirley)

- Measured volumes: use the SCADA export as estimated volume, mark it "E", and put it in the allocation spreadsheet. Replace it when MeasureNet is back. SCADA is usually within 1% of final.

- Invoices: if SettlePro is down, take scheduled volumes times contract rate in the invoice spreadsheet, mark the invoice "estimated", and true up next month. Contracts allow it. Dana signs off before it goes out. Accounting sends it from the ERP.

- Producer payments: if SettlePro will not be back in time, contracts allow us to pay an estimate equal to the producer's payment for the prior month, with a true-up the next month. Shirley prepares the list. Stephen approves and the Controller releases.

- The bank file has to be at the bank by 2:00 pm the working day before pay date. Shirley needs the decision to pay on estimate by noon two working days before pay date.

- New deals that flow within two days go on the one-page interim deal form. Dana signs it. Jessica enters it later.

- Prior-period adjustments, the volume and margin report, imbalance statements and the scanning project can all wait. The scanning is done by whoever is free.

##### Where people would go

- If Boulder is closed: Charlotte, Reggie and Jessica work from home. Mason and Shirley go to Sand Springs. Mason needs seat 4 for MeasureNet. Dana goes to Sand Springs if the incident will last past the first day, otherwise home.

- Dana wants one scheduler to be at Sand Springs from day 2, in case home internet fails across town. Reggie is closest.

- The desk line (918-555-0150) rings on everybody's laptop and mobile app, so it moves with them. If the phone system itself is down, use mobiles and give customers the numbers.

##### If people are out

- Charlotte acts for Dana first, Shirley second, then Stephen.

- Charlotte cannot run the desk and manage the incident for long. If she is acting manager, Reggie leads the desk.

- With three people we run the desk and nothing else. With two, it is nominations, confirmations and notices, and one of the two also acts as lead. With one, roll everything forward and only key changes and cuts.

- Two Gas Control operators sat in on the October drill. Gas Control has agreed they can do the 30-minute notice check if we are down to one person.

##### Who we tell

- Osage Plains and the hospital pool first, by phone, within 30 minutes of going manual or activating. They need to know whether their gas will still flow. Then the five in group B by phone, then group C by email, all inside the hour.

- All four pipeline desks when we go manual, so they expect late changes.

- Producers hate surprises about money. If payment will be on estimate, tell all 38 at least one working day before pay date.

- Customers do not need to hear the name of the vendor or a guess at when it will be back.

##### Coming back to normal

- After FlowBook returns: enter the current gas day first, then tomorrow, then past days in order. Allow about two hours of one person's time for each gas day run by hand.

- Reconcile each pipeline: FlowBook scheduled quantity must match the EBB exactly, zero difference, for each gas day. Charlotte signs. Then run one full Timely cycle in FlowBook with the manual sheet kept alongside.

- MeasureNet and SettlePro: replace the "E" volumes, rerun allocation, compare to what was invoiced or paid, and list the true-ups. Shirley signs.

##### Not fixed yet

- Jessica has no ID at Arkoma Header. When she is on call alone she has to phone Charlotte to enter those lines. The form takes the pipeline about two weeks.

- Dana is the only user administrator at Southern Flint and Arkoma Header.

- Mason has no laptop. IT has quoted \$1,850 and 10 business days.

- Shirley's home has no usable internet, so she cannot work from home.

- Pay-on-estimate has never been tried. Shirley would like a dry run before the fall.
