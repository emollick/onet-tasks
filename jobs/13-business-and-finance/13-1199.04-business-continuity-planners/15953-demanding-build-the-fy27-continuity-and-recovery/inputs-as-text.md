# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## After\_Action\_Report\_2025-11-16.docx

[Open the file](inputs/After_Action_Report_2025-11-16.docx) · Word document, 38 KB

#### After-Action Report: Loss of Plant Exercise

Blackstone Healthcare Linen Cooperative, Inc.  
Exercise date: Sunday, November 16, 2025  
Report issued: December 8, 2025. Action status updated April 20, 2026  
Prepared by: Continuity Office with Thornbury Continuity Partners

##### 1. What was tested

The exercise assumed that the Worcester plant and its server room were lost without warning early on a Sunday. Three things were tested for real: the decision process, the Ridgeline recovery of the server room, and a count of the linen reserve. Moving linen to another laundry was walked through by telephone. No linen was moved.

Twenty production staff and four drivers took part, with the department heads. The plant was not in production.

##### 2. Timeline

Times are from the controller's log.

| **Day and time** | **Event**                                                                                                                                                          |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Sun 06:10        | Controller declares the plant and server room lost. Exercise clock starts.                                                                                         |
| Sun 06:24        | SwiftBell message sent. 81 percent of called staff reply within 30 minutes.                                                                                        |
| Sun 06:52        | IT on-call engineer reaches the plant and confirms that nothing can be restarted.                                                                                  |
| Sun 07:55        | Conference bridge open. T. Cunningham, L. Marquez, F. Martin and B. Mendoza on the line.                                                                           |
| Sun 08:40        | First call to Ridgeline. Caller is not on the authorized list. L. Marquez is asked to call in person.                                                              |
| Sun 09:18        | Ridgeline accepts the declaration and issues a number.                                                                                                             |
| Sun 10:05        | Reserve linen requested. Freight elevator to the mezzanine is without power under exercise rules. Controller allows the count to go ahead by stair on November 18. |
| Sun 10:30        | Management team begins to discuss sending work to another laundry. Nobody is sure who may commit the cost.                                                         |
| Sun 11:50        | T. Cunningham authorizes it. Mock activation call placed to the outside laundry.                                                                                   |
| Sun 15:20        | Tapes arrive in Nashua from Granite Vault.                                                                                                                         |
| Mon 10:48        | Ridgeline hands over running servers at the login prompt.                                                                                                          |
| Mon 11:35        | Directory service and remote access working. Handhelds still refused.                                                                                              |
| Mon 13:10        | Handhelds and route tablets re-registered.                                                                                                                         |
| Mon 14:13        | Order queue reconciled, portal checked, two test routes printed. TexTrack accepted as usable. Exercise ends.                                                       |

##### 3. Linen reserve

The stock record shows 22,000 clean pounds of Priority A reserve linen, held on the mezzanine above the finishing floor since 2020. The count on November 18 found 17,600 pounds fit for use. The other 4,400 pounds had mildew from the roof leak and was condemned. The good stock was rewrapped on 22 pallets of 800 pounds and left in place. The stock record has not yet been corrected.

##### 4. What went well

- Staff notification was fast and the contact list was accurate.

- Drivers found paper route sheets easy to use for a single day.

- The IT team followed the server rebuild order without outside help.

##### 5. Findings and actions

| **No.** | **Finding**                                                                                                                                                                                     | **Owner**     | **Due**  | **Status, April 2026**                         |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|----------|------------------------------------------------|
| 1       | Ridgeline missed its recovery time. Claim the service credit.                                                                                                                                   | L. Marquez    | Dec 2025 | Closed                                         |
| 2       | Authorized caller list at Ridgeline out of date.                                                                                                                                                | L. Marquez    | Dec 2025 | Closed                                         |
| 3       | No written agreement with any outside laundry, only the mutual aid letter from 2019.                                                                                                            | T. Cunningham | Jun 2026 | Open. Quotes in hand                           |
| 4       | Authority to send work out is not written down.                                                                                                                                                 | T. Cunningham | Mar 2026 | Open. Draft limits with R. Bailey              |
| 5       | Reserve stock record is wrong.                                                                                                                                                                  | F. Martin     | Jan 2026 | Open                                           |
| 6       | Post-recovery checks took longer than expected. Most of the time is device registration and order reconciliation, which depend on people and will take about as long whoever hosts the servers. | L. Marquez    | None     | Accepted                                       |
| 7       | Mezzanine roof drain.                                                                                                                                                                           | B. Mendoza    | Nov 2025 | Repaired Nov 12. Second leak reported in March |

##### 6. Next exercise

The next exercise should move real linen. Plan on 22 production staff for six hours and 4 drivers for eight hours, on a Sunday so that the plant can be stood down. Suggested window: late February or early March 2027. Department heads and other salaried staff attend as part of their normal duties. The Continuity Office can now write and run the exercise itself; the facilitator's templates belong to us.

## BIA\_Workbook\_2025\_rev2.xlsx

[Open the file](inputs/BIA_Workbook_2025_rev2.xlsx) · Excel workbook, 19 KB

**Sheet: Read me**

- Business Impact Analysis 2025, revision 2
- Blackstone Healthcare Linen Cooperative, Inc. \| Continuity Office \| September 12, 2025
- Scope: Worcester plant, dock, linen rooms and the Worcester server room.
- Interviews were held in June and July 2025 with the department heads. Volumes are the 13-week average to August 30, 2025, in clean pounds.
- Recovery times on the Processes tab were set by the department heads and accepted by the management team on September 12, 2025.
- The next full review is due in September 2027.
- Tabs: Processes, Customer volumes, Servers, Incident log, Unit cost.

**Sheet: Processes**

| Processes and recovery objectives |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| RTO = recovery time objective. RPO = recovery point objective. Hours. |   |   |   |   |   |   |   |
| ID | Process | Owner | RTO | RPO | Minimum level | Main dependency | Impact if missed |
| P01 | Wash, dry and finish, Priority A | Production, F. Martin | 72 |   | 50% of normal pounds | Steam, 480 V power, city water, compressed air | Hospitals run out of linen on day 3 to 4 |
| P02 | Wash, dry and finish, Priority B | Production, F. Martin | 168 |   | 25% | As P01 | Customer complaints |
| P03 | Soiled receipt and sort | Production, F. Martin | 72 |   | 50% | Dock, cart lifts | Infection-control concern if held |
| P04 | Pack-out and dock | Production, F. Martin | 48 |   | 50% | TexTrack, power | Late routes |
| P05 | Route delivery | Delivery, F. Martin | 24 |   | Acute routes only | Dispatch, trucks, TexTrack | Missed deliveries |
| P06 | Order entry and route planning (TexTrack) | IT, L. Marquez | 24 | 4 | Acute customers | TexTrack servers | Orders by phone and paper |
| P07 | Cart tracking and delivery records | IT, L. Marquez | 72 | 24 | None set | RFID readers, TexTrack | Billing disputes |
| P08 | Dispatch and vehicle telematics | Delivery, F. Martin | 24 | 24 | Acute routes | Dispatch server, mobile data | Routes run from printed sheets |
| P09 | Time and attendance | HR, J. Walker | 24 | 24 | All hourly staff | Time clock server | Grievances; payroll errors |
| P10 | Payroll | HR, J. Walker | 72 | 24 | Full | ERP | Late pay |
| P11 | Invoicing and receivables | Finance, R. Bailey | 120 | 24 | Full | ERP | Cash delay |
| P12 | Payables and purchasing | Finance, R. Bailey | 120 | 24 | Priority vendors | ERP | Supply holds |
| P13 | Emergency notification | HR, J. Walker | 1 | 24 | Full | SwiftBell (hosted) | Staff not reached |
| P14 | Customer service desk | Contracts, L. Hawkins | 8 |   | 2 seats | Phones (hosted) | Calls unanswered |
| P15 | Boiler and wash-floor controls | Facilities, B. Mendoza | 72 | 168 | One line | PLC; historian not needed to run | Loss of trend data only |
| P16 | Management reporting | Finance, R. Bailey | 240 | 24 | None | BI server | Inconvenience |

**Sheet: Customer volumes**

| Average clean pounds per week by customer |   |   |   |   |   |
|---|---|---|---|---|---|
| 13 weeks to August 30, 2025 |   |   |   |   |   |
| Customer | Location | Type | Priority A | Priority B | Total |
| St. Brendan's Medical Center | Worcester | Acute care | 61400 | 13900 | 75300 |
| Wachusett Regional Hospital | Leominster | Acute care | 44800 | 9700 | 54500 |
| Blackstone Memorial Hospital | Milford | Acute care | 29600 | 6100 | 35700 |
| Mill River Hospital | Framingham | Acute care | 28700 | 6800 | 35500 |
| Assabet General Hospital | Marlborough | Acute care | 27300 | 5200 | 32500 |
| Lincoln Square Children's Hospital | Worcester | Acute care | 19700 | 3900 | 23600 |
| Quaboag Valley Hospital | Ware | Acute care | 17900 | 3300 | 21200 |
| Nipmuc Community Hospital | Southbridge | Acute care | 16200 | 2900 | 19100 |
| Merriam Rehabilitation Hospital | Shrewsbury | Acute care | 14100 | 2600 | 16700 |
| Tatnuck Orthopedic Hospital | Worcester | Acute care | 12500 | 2400 | 14900 |
| North Quabbin Hospital | Athol | Acute care | 9800 | 1700 | 11500 |
| Auburn Surgery Center |   | Clinic or long-term care | 0 | 6090 | 6090 |
| Canal District Dialysis |   | Clinic or long-term care | 0 | 3480 | 3480 |
| Central Mass Eye Associates |   | Clinic or long-term care | 0 | 1740 | 1740 |
| Fitchburg Infusion Center |   | Clinic or long-term care | 0 | 2610 | 2610 |
| Grafton Hill Family Health |   | Clinic or long-term care | 0 | 1740 | 1740 |
| Greendale Skilled Nursing |   | Clinic or long-term care | 0 | 7820 | 7820 |
| Hopedale Manor |   | Clinic or long-term care | 0 | 6090 | 6090 |
| Indian Lake Assisted Living |   | Clinic or long-term care | 0 | 5220 | 5220 |
| Ludlow Surgery Center |   | Clinic or long-term care | 0 | 4350 | 4350 |
| Millbury Skilled Nursing |   | Clinic or long-term care | 0 | 6960 | 6960 |
| Oxford Dialysis |   | Clinic or long-term care | 0 | 2610 | 2610 |
| Shrewsbury Women's Health |   | Clinic or long-term care | 0 | 1740 | 1740 |
| Spencer Family Practice |   | Clinic or long-term care | 0 | 870 | 870 |
| Sterling Skilled Nursing |   | Clinic or long-term care | 0 | 6090 | 6090 |
| Westborough Imaging |   | Clinic or long-term care | 0 | 870 | 870 |
| Whitinsville Manor |   | Clinic or long-term care | 0 | 5220 | 5220 |
| Total |   |   | 282000 | 122000 | 404000 |

**Sheet: Servers**

| Virtual servers, Worcester server room |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: IT inventory, August 2025 |   |   |   |   |   |   |
| Server | Role | Listed owner | Process served | Recovery priority | Disk used, GB | Notes |
| WOR-BI01 | Management reporting | Finance | P16 | 4 | 410 |   |
| WOR-CAM01 | Security camera storage index | Facilities | None | None set | 480 | Footage itself is on the recorder |
| WOR-DC01 | Directory, DNS, DHCP | IT | Infrastructure | Not assessed | 90 | Holds all FSMO roles |
| WOR-DC02 | Directory and DNS, second copy | IT | Infrastructure | Not assessed | 85 | Same rack as DC01 |
| WOR-DEV01 | Test copy of TexTrack | IT | None | None set | 390 | Rebuilt from production on request |
| WOR-DISP01 | Dispatch and telematics | Delivery | P08 | 2 | 210 | Own local database |
| WOR-EDI01 | Interface engine | IT | Not assessed | Not assessed | 120 | Receives electronic orders from 9 of 11 acute hospitals and passes them to TexTrack |
| WOR-ERP01 | ERP application | Finance | P10, P11, P12 | 3 | 260 |   |
| WOR-ERP02 | ERP reports and print queue | Finance | P11, P12 | 3 | 180 |   |
| WOR-FILE01 | Shared files | IT | General | 3 | 3400 |   |
| WOR-HIST01 | Boiler and washer data historian | Facilities | P15 | 4 | 440 |   |
| WOR-HR01 | HR records | HR | P10 | 3 | 230 |   |
| WOR-OLDERP | Former ERP, read only | Finance | None | None set | 1250 | To be retired August 2026. Records already exported to FILE01 |
| WOR-PRINT01 | Label and report printing | IT | General | 3 | 75 |   |
| WOR-RFID01 | Cart reader middleware | IT | P07 | 3 | 310 | Writes the electronic delivery record when a cart leaves the dock or reaches a customer |
| WOR-SQL01 | ERP database | Finance | P10, P11, P12 | 3 | 2600 |   |
| WOR-SQL02 | Shared database | Finance | P09, P06 | 3 | 1840 | Two instances: time clock, TexTrack |
| WOR-TIME01 | Time clock application | HR | P09 | 2 | 140 |   |
| WOR-TXT01 | TexTrack application | IT | P06 | 1 | 360 |   |
| WOR-TXT02 | TexTrack customer order portal | IT | P06 | 1 | 190 |   |
| WOR-VPN01 | Remote access gateway | IT | Infrastructure | Not assessed | 40 | Handhelds and route tablets connect through it |
| WOR-WSUS01 | Patch distribution | IT | None | 4 | 470 |   |

**Sheet: Incident log**

| Incidents that stopped or slowed the plant or its systems |   |   |   |   |
|---|---|---|---|---|
| January 2018 to April 2026. Hours = time until production or the system was usable again |   |   |   |   |
| Date | Cause | Type | Hours | What happened |
| 2018-03-08 | Nor'easter | Power | 19 | Overhead feeder down. Full plant. |
| 2018-09-21 | Tunnel Washer 2 press failure | Equipment | 15 | One line down. Line 1 ran long. |
| 2019-07-30 | Utility equipment fault | Power | 6 | Full plant. |
| 2019-11-12 | Lint fire, Dryer 6 | Fire | 27 | Sprinkler discharge. Full plant closed by fire department, then cleaned. |
| 2020-10-07 | Windstorm | Power | 4 | Full plant. |
| 2021-02-09 | Boiler 1 tube failure | Steam | 61 | Boiler 2 was open for inspection. No steam. Insurance claim filed. |
| 2021-10-27 | Nor'easter | Power | 31 | Overhead feeder down. Full plant. Two hospitals bought disposables. |
| 2022-01-29 | Blizzard | Access | 11 | Plant ran. Routes held. |
| 2022-08-17 | Water main break, street | Water | 38 | No city water. Full plant. |
| 2022-12-23 | Windstorm | Power | 9 | Full plant. |
| 2023-07-16 | Roof drain failure in heavy rain | Water damage | 29 | Water through the mezzanine to the finishing floor and Panel DP-1. Full plant. |
| 2023-12-18 | Windstorm | Power | 14 | Full plant. |
| 2024-05-06 | Faulty vendor update | Data | 20 | TexTrack order table damaged in both current and recent records. Found 51 hours after the update was applied. Restored from the Granite tape of May 3. |
| 2024-08-02 | Utility equipment fault | Power | 3 | Full plant. |
| 2025-06-24 | Heat, feeder overload | Power | 5 | Full plant. |
| 2026-02-23 | Primary internet circuit cut | Network | 4 | Portal and handhelds offline. Orders by phone. |

**Sheet: Unit cost**

| Cost per clean pound, plant average |   |   |
|---|---|---|
| Finance standard cost, FY26 |   |   |
| Element | \$ per clean pound | Notes |
| Production wages and fringe | 0.274 | Hourly production, dock and linen room |
| Steam, gas, electricity, water and sewer | 0.082 |   |
| Wash chemicals | 0.038 |   |
| Linen replacement | 0.118 | Wear and loss. Same wherever the linen is washed |
| Driver wages and fringe | 0.061 |   |
| Truck fuel | 0.014 |   |
| Truck leases | 0.016 |   |
| Plant and office overhead | 0.093 | Rent, supervision, administration |
| Total | 0.696 |   |

## CBA\_Local\_1188\_Excerpts.pdf

[Open the file](inputs/CBA_Local_1188_Excerpts.pdf) · PDF, 4 KB

```
CBA excerpts | HR
Page 1
COLLECTIVE BARGAINING AGREEMENT (EXCERPTS)
Blackstone Healthcare Linen Cooperative, Inc. and United Laundry and Textile Workers, Local 1188
Term: October 1, 2024 through September 30, 2028
ARTICLE 8. HOURS
8.1 The regular workweek for full-time employees is forty (40) hours, in five shifts, Monday through Saturday.
8.2 The Employer guarantees each full-time employee forty (40) hours' pay at the straight-time rate in any
workweek in which the employee is available for work, unless the employee has been laid off under Article 17.
ARTICLE 9. OVERTIME AND PREMIUM PAY
9.1 Hours over eight in a day or forty in a week are paid at one and one-half times the straight-time rate.
9.2 All hours worked on a Sunday are paid at two times the straight-time rate, whether or not the employee has
worked forty hours that week.
9.3 An employee called in on a day off is paid for no fewer than four (4) hours.
9.4 Premium rates are not added together. Pension contributions under Article 21 are made on straight-time hours
only.
9.5 Drills, exercises and training required by the Employer are hours worked.
ARTICLE 17. LAYOFF AND RECALL
17.1 The Employer will give the Union and the affected employees at least twenty-one (21) calendar days' written
notice of any layoff, whatever the reason for it, or pay in place of notice.
17.2 During a temporary closing of the plant the Employer may assign employees to any work they are qualified to
do, at any location within thirty miles, at their regular rate.
APPENDIX A. AVERAGE STRAIGHT-TIME HOURLY RATES
Classification
Employees
Oct 1, 2025
Oct 1, 2026
Oct 1, 2027
Production, all grades
146
$21.85
$22.50
$23.20
Route drivers
24
$27.40
$28.20
$29.05
Maintenance mechanics
11
$33.10
$34.10
$35.10
Dock and linen room
19
$21.10
$21.75
$22.40
Excerpted by Human Resources, J. Walker, for budget use.
```

## FW\_FY27\_continuity\_requests.eml

[Open the file](inputs/FW_FY27_continuity_requests.eml) · email, 5 KB

```
From: Terrence Cunningham <tcunningham@blackstonelinencoop.com>
To: Glenda Maldonado <gmaldonado@blackstonelinencoop.com>
Date: Mon, 11 May 2026 07:52:00 -0400
Subject: FW: FY27 continuity requests from the departments

Glenda,

Everything the department heads have sent in for FY27 is below, newest first. I have not answered any of them. You will.

TC

---------- Forwarded message ----------
From: Timothy Cox
Sent: Friday, May 8, 2026 4:47 PM
To: Terrence Cunningham
Subject: Planning software

Terrence,

I sat through a demonstration of PlanKeeper on Thursday. The director dashboard is very good and two of our member hospitals use it. Quote is in the packet. I'd like to see it in the FY27 budget unless there is a good reason it shouldn't be.

Tim

---------- Forwarded message ----------
From: Laura Hawkins
Sent: Friday, May 8, 2026 11:20 AM
To: Terrence Cunningham
Cc: Floyd Martin
Subject: Schedule D and the new account

Terrence,

Two things.

Nashaway Valley Hospital in Clinton signed on April 28. First pickup is Monday, January 4, 2027. Enrollment form says 14,000 clean pounds a week of Priority A and 2,600 of Priority B. They took the standard agreement with the new Schedule D, so the same promises apply to them from their first day. We have not lost or resized any other acute account since last summer's volume study.

Second, I have had four calls from hospital supply chain directors asking how we will meet the new schedule in October. They all know about 2021. Three of them told me they would exercise the termination right if it came to that. I have told them they will hear from us by December 1 as the schedule says. If there is something we will not have ready on October 1, I would much rather call them about it in August than have them read it in December.

Laura

---------- Forwarded message ----------
From: Bradley Mendoza
Sent: Thursday, May 7, 2026 7:12 AM
To: Terrence Cunningham
Subject: GENERATOR

T,

Same ask as the last three years. Half the incidents in the log are power. One generator and that list gets cut in half. Wachusett's price is $612,000 for the 750 kW and it carries the whole plant.

I know what Rebecca's number is. Wachusett only needs 25 percent down, $153,000, and the rest falls in FY28. That fits inside her $165,000 and gets us in the queue. Lead times are only getting longer.

The Tri-Parish docking station is the poor man's version. It runs one line off a rental. If that is all you will give me, the price leaves out things I know we will pay, because we paid them on the panel job in February: electrical permit $640, utility disconnect and reconnect $2,350, stamped drawings $3,800. The docking station is no use without the Bay State reservation. Last October every rental set in the county was gone by noon.

The server room UPS agreement with Sentry goes to $870 a quarter from October, same months as now. It is in my 510 draft at $3,480. We need it whatever happens with the servers.

Brad

---------- Forwarded message ----------
From: Lars Marquez
Sent: Wednesday, May 6, 2026 2:33 PM
To: Terrence Cunningham
Subject: RE: FY27 recovery hosting

Terrence,

I want to go to Northlight and put all 22 servers on Hot. I don't want to spend the summer arguing with people about whose server matters. Hot is the best protection they sell, and once replication is running we can stop paying Granite to drive tapes around.

If that is too much money, Ridgeline came back yesterday with an offer that gets us to 12 hours for $5,950 a month, less than we pay now. It needs a signature by June 30. The 12 hours is what Schedule D asks for, so either one works for me.

My 320 draft for FY27 already has Ridgeline in it at $85,899 (three months at the current fee, nine at the renewal fee) and Granite at $2,544, so you are covered if nothing gets decided. Granite is month to month at $212. They charge $385 to destroy the tapes and close the account, billed the month after we stop.

I would also like the Corridor failover router. We lost the portal for four hours in February when the line was cut. TexTrack needs it if the plant is up and the circuit is down.

Lars

---------- Forwarded message ----------
From: Floyd Martin
Sent: Tuesday, May 5, 2026 5:58 AM
To: Terrence Cunningham
Subject: reserve linen

Terrence

We have 22,000 lbs in reserve now. I'd like 50 more pallets, that's 40,000 lbs, so we have two days of hospital work put by. No need to pay anyone for storage, the mezzanine has room for 80 pallets and my people can get at it in ten minutes. I'm not keen on sending our work to somebody else's plant. Merrimack is the only one I'd consider, they're close and the price is right.

Crew for the next exercise is fine as the report has it.

Floyd

---------- Forwarded message ----------
From: Jacqueline Walker
Sent: Monday, May 4, 2026 3:05 PM
To: Terrence Cunningham
Subject: HR items for continuity

Terrence,

SwiftBell is in my 210 draft at the full 2027 invoice, $8,253. They also offer a mobile app with a check-in map for $2,400 a year, which would be nice to have.

I would like Thornbury back to run the 2027 exercise ($11,800) and to give the leadership team a cyber tabletop ($6,500). Staff felt the November exercise was well run.

I have put the wage table and the contract articles people usually ask about in the shared folder. If you budget any Sunday work, please read Article 9 first.

Jackie
```

## FY27\_Budget\_Instructions\_CC460.pdf

[Open the file](inputs/FY27_Budget_Instructions_CC460.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Blackstone Healthcare Linen Cooperative, Inc. | Finance | FY27 instructions, CC 460
Page 1
Blackstone Healthcare Linen Cooperative, Inc.
FY27 Budget Instructions: Continuity Program (Cost Center
460)
From: Rebecca Bailey, Chief Financial Officer
To: Terrence Cunningham; Glenda Maldonado
cc: Timothy Cox, department heads
Issued: May 4, 2026
1. What is changing
FY27 runs October 1, 2026 through September 30, 2027. From October 1, every cost of business continuity and
disaster recovery is budgeted and charged to a new cost center, 460. Until now these costs have sat in
whichever department opened the purchase order, under whatever account was handy, and nobody has been
able to tell me what the program costs. FY26 cost therefore has to be rebuilt from ledger detail. The extract runs
October through April. Show me a full-year FY26 figure, split into what recurs and what was one-time, with the
cost center each item came from.
A cost that moves to 460 leaves its old department. List the moves so I can take the same dollars out of the
department drafts I already hold.
2. Ceilings
Ceiling for cost center 460, FY27
Amount
Operating expense, all-in (existing costs that move in, plus anything new)
$250,000
Capital
$165,000
The two are separate. Unused capital does not become operating money, and the reverse. I will not take a
higher number to the Committee. Anything that does not fit is listed as not funded, in order of priority, with what
we are exposed to because of it. Headroom, if any, is shown as headroom. Do not pad a line to use it up.
3. Calendar
Date
Step
Friday, May 29, 2026
Draft to T. Cunningham
Friday, July 10
Finance Committee packet closes
Tuesday, July 21
Finance Committee meets and makes its recommendation
Tuesday, August 18
Board of Directors adopts the FY27 budget
Wednesday, August 19
First day purchase orders may be issued against FY27 funds
Thursday, October 1
FY27 begins
No FY27 order goes out before August 19. An order placed between August 19 and September 30 may not
cause anything to be delivered, put into service or invoiced before October 1. There are no exceptions to either
rule, and the FY26 budget has no room to start early.
4. How to budget particular things
Capital. Equipment and installed improvements of $10,000 or more with a life over two years. Budget the full
installed cost: equipment, labor, tax, engineering, permits, utility charges and owner-furnished items. Add 10
percent contingency to the total of installed electrical or construction work. Add no contingency to anything else.
Useful life for electrical improvements is 15 years, straight line, starting the first full month in service.

--- page 2 of 3 ---
Blackstone Healthcare Linen Cooperative, Inc. | Finance | FY27 instructions, CC 460
Page 2
Reserve linen. New linen bought for reserve and never placed in circulation goes on the capital schedule at
cost. It is not depreciated; it is charged to textile expense if and when it is issued.
Hosted and subscription services. Operating expense, including set-up, configuration and training fees.
Expense one-time fees in the month the service starts.
Annual prepayments. Spread over the months covered, not booked in the month paid.
Depreciation. Charged to corporate cost center 990. It does not count against the 460 ceiling, but show it as a
memo line on the outlook.
Sales and use tax. We are a taxable corporation. Quotes generally leave tax out. For this budget:
Purchase
Massachusetts tax
Equipment and other tangible goods
6.25%
Linen bought for rental service
None (resale certificate on file)
Contract processing, storage, freight, professional and installation labor billed
separately
None
Disaster recovery hosting, monitoring and notification services in this packet
None; Finance has confirmed with our
tax adviser
Software licenses and hosted software applications
6.25%
People. Regular salaries and wages, and their fringe, stay in the position budget and are not to appear in 460.
Overtime and premium pay caused by the program are yours. For reference, the 38.2 percent composite fringe
rate in the position budget is built up as follows:
Component
Share of straight-time
wages
Basis on which we pay it
Social Security and Medicare (employer)
7.65%
All wages paid
Health and dental
19.40%
Flat monthly premium per enrolled
employee
Union pension and 401(k) base contribution
6.10%
Per straight-time hour; none on premium
hours
Unemployment and related state
assessments
1.75%
First $15,000 of each employee's
calendar-year wages
Workers' compensation and life
3.30%
Annual premium, fixed in advance for
FY27
Escalation. Use the rate in the contract or quote. Where there is none, use 3.0 percent a year for FY28 and
FY29.
Future commitments. Any FY27 decision that obliges us to spend in FY28 or later must be disclosed with the
amount.

--- page 3 of 3 ---
Blackstone Healthcare Linen Cooperative, Inc. | Finance | FY27 instructions, CC 460
Page 3
5. Accounts for cost center 460
Account
Use
6110 Overtime and premium pay
Exercise and event labor
6150 Payroll taxes
On 6110 only
6230 Contracted IT services
Recovery hosting, recovery contracts, media storage
6240 Software and subscriptions
Notification, planning tools, connectivity
6310 Contract processing
Standby retainers, set-up, test processing
6320 Freight
Linen transport
6350 Outside storage
Warehouse rent and handling
6420 Equipment maintenance and rental
Maintenance agreements, rental reservations
6510 Professional fees
Consultants, facilitators
6610 Training and travel
6. What I need back
The attached form (FY27_Program_Budget_Form.xlsx) completed, by account and by month, with capital,
outlook, FY26 base and the not-funded list. Whole dollars on the form; keep cents in your support. Finance loads
the operating tab straight into the ledger, so do not change its account rows or its month columns. You may add
tabs.
7. Signatures
Contracts, renewals and contract notices where the remaining commitment exceeds $50,000 are signed by the
CEO. Allow him five business days. Everything else in 460 may be signed by T. Cunningham.
R. Bailey
```

## FY27\_Program\_Budget\_Form.xlsx

[Open the file](inputs/FY27_Program_Budget_Form.xlsx) · Excel workbook, 15 KB

**Sheet: 1 Operating**

| FY27 operating budget by month, cost center 460 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Finance load tab. Do not change rows 5 to 14 or the month columns. Whole dollars. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Account | Name | Oct 2026 | Nov 2026 | Dec 2026 | Jan 2027 | Feb 2027 | Mar 2027 | Apr 2027 | May 2027 | Jun 2027 | Jul 2027 | Aug 2027 | Sep 2027 | FY27 total |
| 6110 | Overtime and premium pay |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 6150 | Payroll taxes |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 6230 | Contracted IT services |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 6240 | Software and subscriptions |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 6310 | Contract processing |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 6320 | Freight |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 6350 | Outside storage |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 6420 | Equipment maintenance and rental |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 6510 | Professional fees |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 6610 | Training and travel |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
|   | Total operating | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | Operating ceiling |   |   |   |   |   |   |   |   |   |   |   |   | 250000 |
|   | Headroom |   |   |   |   |   |   |   |   |   |   |   |   | 250000 |

**Sheet: 2 Capital**

| FY27 capital requests, cost center 460 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One line per cost element |   |   |   |   |   |   |   |
| Project | Cost element | Quote or source | Quantity | Unit cost | Amount | Month received | In service |
| Total capital |   |   |   |   | 0 |   |   |
| Capital ceiling |   |   |   |   | 165000 |   |   |
| Headroom |   |   |   |   | 165000 |   |   |

**Sheet: 3 Outlook**

| Three-year outlook, cost center 460 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Depreciation is a memo line (cost center 990) |   |   |   |   |   |   |
| Account | Name | FY27 | of which one-time | FY28 | FY29 | Basis for FY28 and FY29 |
| 6110 | Overtime and premium pay | 0 |   |   |   |   |
| 6150 | Payroll taxes | 0 |   |   |   |   |
| 6230 | Contracted IT services | 0 |   |   |   |   |
| 6240 | Software and subscriptions | 0 |   |   |   |   |
| 6310 | Contract processing | 0 |   |   |   |   |
| 6320 | Freight | 0 |   |   |   |   |
| 6350 | Outside storage | 0 |   |   |   |   |
| 6420 | Equipment maintenance and rental | 0 |   |   |   |   |
| 6510 | Professional fees | 0 |   |   |   |   |
| 6610 | Training and travel | 0 |   |   |   |   |
|   | Total operating | 0 | 0 | 0 | 0 |   |
|   | Capital | 0 |   |   |   |   |
|   | Memo: depreciation, cost center 990 |   |   |   |   |   |
|   | Commitments made in FY27 that bind later years |   |   |   |   |   |
|   | Contract | Through | FY28 | FY29 | After FY29 | Cost to exit |

**Sheet: 4 FY26 base**

| FY26 continuity cost rebuilt from the ledger |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| October 2025 to April 2026 actual, plus May to September 2026 expected |   |   |   |   |   |   |   |   |   |
| Item | Vendor | Cost center charged | Account charged | Actual Oct to Apr | Expected May to Sep | FY26 full year | Recurring or one-time | Treatment in FY27 | Amount to remove from that department's FY27 draft |
| Total |   |   |   | 0 | 0 | 0 |   |   | 0 |

**Sheet: 5 Not funded**

| Requested or considered, not funded in FY27 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| In order of priority |   |   |   |   |   |   |   |   |
| Rank | Item | Requested by | FY27 operating | FY27 capital | Cost in later years | What we remain exposed to | Why it ranks here | When to look again |

## GL\_Detail\_FY26\_Oct-Apr.xlsx

[Open the file](inputs/GL_Detail_FY26_Oct-Apr.xlsx) · Excel workbook, 45 KB

**Sheet: GL detail**

| General ledger detail, operating expense, FY26 October to April |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Cost centers 110, 210, 320, 430, 440, 450, 510. Excludes regular payroll, benefits, leases, depreciation, insurance and interest. Run May 4, 2026. April closed May 1; invoices received after that post to May. |   |   |   |   |   |   |   |   |   |   |
| Posted | Period | Cost center | Cost center name | Account | Account name | Source | Document | Vendor or payee | Description | Amount |
| 2025-10-01 | 26-01 | 430 | Production | 6440 | Wash chemicals | AP | CC50814 | Corvane Chemical | Alkali and detergent, bulk | 11715.7 |
| 2025-10-01 | 26-01 | 450 | Delivery | 6110 | Overtime and premium pay | PR | JE-2601-101 | Payroll journal | Overtime, drivers, pay period | 4414.78 |
| 2025-10-01 | 26-01 | 450 | Delivery | 6150 | Payroll taxes | PR | JE-2601-102 | Payroll journal | Employer payroll tax on overtime | 337.73 |
| 2025-10-01 | 26-01 | 510 | Facilities | 6410 | Repairs, parts and labor | AP | HC53358 | Holt Conveyor | Cart lift and conveyor parts | 2487.51 |
| 2025-10-01 | 26-01 | 510 | Facilities | 6410 | Repairs, parts and labor | AP | KLS17585 | Kellner Laundry Systems | Tunnel washer parts | 8464.78 |
| 2025-10-02 | 26-01 | 510 | Facilities | 6410 | Repairs, parts and labor | AP | EM54329 | Eastgate Mechanical | Steam trap and valve repair | 2713.29 |
| 2025-10-03 | 26-01 | 110 | Administration | 6820 | Employee events | AP | BSR69082 | Bay State Rental Power | Generator rental, employee picnic Sep 27 | 640 |
| 2025-10-03 | 26-01 | 320 | Information Technology | 6230 | Contracted IT services | AP | RRS251017 | Ridgeline Recovery Services | RRS-2023-0417 monthly subscription Oct 2025 | 6585 |
| 2025-10-03 | 26-01 | 510 | Facilities | 6420 | Equipment maintenance and rental | AP | KLS16201 | Kellner Laundry Systems | Maintenance agreement, Tunnel Washers 1 and 2 Oct 2025 | 6150 |
| 2025-10-06 | 26-01 | 210 | Human Resources | 6510 | Professional fees | AP | CMO88713 | Central Mass Occupational Health | Pre-employment exams | 1355.02 |
| 2025-10-06 | 26-01 | 430 | Production | 6440 | Wash chemicals | AP | PSS20656 | Pell Softener Supply | Water softener salt | 912.63 |
| 2025-10-06 | 26-01 | 430 | Production | 6720 | Uniforms and safety | AP | SU59237 | Safeguard Uniform | Gloves, gowns and safety shoes | 1893.99 |
| 2025-10-06 | 26-01 | 440 | Textile Services | 6710 | Textile replacement | AP | FRT61714 | Fall River Textile Supply | Sheets and pillowcases, replacement | 23810.8 |
| 2025-10-06 | 26-01 | 450 | Delivery | 6450 | Vehicle fuel | AP | CF46419 | Crompton Fuel | Diesel, weekly fill | 6153.33 |
| 2025-10-06 | 26-01 | 510 | Facilities | 6410 | Repairs, parts and labor | AP | RFP95241 | Ryerson Fire Protection | Sprinkler and alarm service | 1798.66 |
| 2025-10-06 | 26-01 | 510 | Facilities | 6700 | Supplies | PC | PC21711 | Purchasing card | Purchasing card, facilities | 499.31 |
| 2025-10-07 | 26-01 | 110 | Administration | 6700 | Supplies | AP | GOP81597 | Greer Office Products | Office supplies | 106.85 |
| 2025-10-07 | 26-01 | 210 | Human Resources | 6900 | Other expense | AP | JPS56733 | Job posting services | Recruiting advertisements | 531.59 |
| 2025-10-07 | 26-01 | 440 | Textile Services | 6710 | Textile replacement | AP | FRT20037 | Fall River Textile Supply | Gowns and scrub apparel, replacement | 25603.3 |
| 2025-10-08 | 26-01 | 110 | Administration | 6700 | Supplies | AP | GOP77495 | Greer Office Products | Office supplies | 441.63 |
| 2025-10-08 | 26-01 | 450 | Delivery | 6305 | Temporary labor | AP | MS56308 | Merit Staffing | Backup driver, week | 976.75 |
| 2025-10-08 | 26-01 | 510 | Facilities | 6410 | Repairs, parts and labor | AP | MJ59542 | Maple Janitorial | Cleaning, offices Oct 2025 | 2350 |
| 2025-10-09 | 26-01 | 320 | Information Technology | 6350 | Outside storage | AP | GV52282 | Granite Vault Media Storage | Tape pickup and vaulting Oct 2025 | 212 |
| 2025-10-09 | 26-01 | 320 | Information Technology | 6700 | Supplies | AP | FIS53104 | Fernwood IT Supply | Handheld batteries, cables, parts | 887.09 |
| 2025-10-09 | 26-01 | 450 | Delivery | 6110 | Overtime and premium pay | PR | JE-2601-124 | Payroll journal | Overtime, drivers, pay period | 2924.72 |
| 2025-10-09 | 26-01 | 450 | Delivery | 6150 | Payroll taxes | PR | JE-2601-125 | Payroll journal | Employer payroll tax on overtime | 223.74 |
| 2025-10-09 | 26-01 | 510 | Facilities | 6410 | Repairs, parts and labor | AP | KLS12205 | Kellner Laundry Systems | Tunnel washer parts | 2641.43 |
| 2025-10-09 | 26-01 | 510 | Facilities | 6430 | Utilities | AP | COW99365 | City of Worcester Water | Water and sewer Oct 2025 | 44305.2 |
| 2025-10-09 | 26-01 | 510 | Facilities | 6430 | Utilities | AP | CGS15522 | Commonwealth Gas Supply | Natural gas Oct 2025 | 71295.1 |
| 2025-10-10 | 26-01 | 320 | Information Technology | 6700 | Supplies | AP | FIS85652 | Fernwood IT Supply | Handheld batteries, cables, parts | 1794.76 |
| 2025-10-10 | 26-01 | 430 | Production | 6110 | Overtime and premium pay | PR | JE-2601-130 | Payroll journal | Overtime, production, pay period | 18883.1 |
| 2025-10-10 | 26-01 | 430 | Production | 6150 | Payroll taxes | PR | JE-2601-131 | Payroll journal | Employer payroll tax on overtime | 1444.56 |
| 2025-10-10 | 26-01 | 430 | Production | 6440 | Wash chemicals | AP | CC93460 | Corvane Chemical | Alkali and detergent, bulk | 11955 |
| 2025-10-10 | 26-01 | 510 | Facilities | 6410 | Repairs, parts and labor | AP | EM52543 | Eastgate Mechanical | Steam trap and valve repair | 1132.04 |
| 2025-10-13 | 26-01 | 110 | Administration | 6700 | Supplies | AP | GOP96606 | Greer Office Products | Office supplies | 340.95 |
| 2025-10-13 | 26-01 | 320 | Information Technology | 6700 | Supplies | PC | PC53496 | Purchasing card | Purchasing card, IT | 713.85 |
| 2025-10-13 | 26-01 | 430 | Production | 6720 | Uniforms and safety | AP | SU22939 | Safeguard Uniform | Gloves, gowns and safety shoes | 1012.94 |
| 2025-10-13 | 26-01 | 440 | Textile Services | 6320 | Freight | AP | KF79245 | Kiley Freight | Inbound textile freight | 692.3 |
| 2025-10-13 | 26-01 | 440 | Textile Services | 6710 | Textile replacement | AP | FRT19914 | Fall River Textile Supply | Gowns and scrub apparel, replacement | 11576.9 |
| 2025-10-13 | 26-01 | 450 | Delivery | 6305 | Temporary labor | AP | MS10356 | Merit Staffing | Backup driver, week | 1089.88 |
| 2025-10-13 | 26-01 | 450 | Delivery | 6460 | Vehicle repair | AP | R2T58342 | Route 20 Truck Service | Truck repair, unit 14 | 2119.54 |
| 2025-10-13 | 26-01 | 510 | Facilities | 6410 | Repairs, parts and labor | AP | HC53656 | Holt Conveyor | Cart lift and conveyor parts | 1447.85 |
| 2025-10-13 | 26-01 | 510 | Facilities | 6410 | Repairs, parts and labor | AP | HC26207 | Holt Conveyor | Cart lift and conveyor parts | 1023.98 |
| 2025-10-13 | 26-01 | 510 | Facilities | 6430 | Utilities | AP | BCE56324 | Bay Colony Electric | Electric service, meter 4471 Oct 2025 | 37772.6 |
| 2025-10-13 | 26-01 | 510 | Facilities | 6700 | Supplies | PC | PC85023 | Purchasing card | Purchasing card, facilities | 546.84 |
| 2025-10-14 | 26-01 | 110 | Administration | 6810 | Contributions | AP | ARC29836 | American Red Cross | Disaster relief contribution, matched employee gifts | 2500 |
| 2025-10-14 | 26-01 | 430 | Production | 6305 | Temporary labor | AP | MS61354 | Merit Staffing | Temporary labor, soil sort, week | 4243.98 |
| 2025-10-14 | 26-01 | 440 | Textile Services | 6710 | Textile replacement | AP | FRT51843 | Fall River Textile Supply | Sheets and pillowcases, replacement | 35306.3 |
| 2025-10-14 | 26-01 | 450 | Delivery | 6460 | Vehicle repair | AP | R2T82984 | Route 20 Truck Service | Truck repair, unit 14 | 1057.65 |
| 2025-10-14 | 26-01 | 510 | Facilities | 6420 | Equipment maintenance and rental | AP | SP56456 | Sentry Power Service | UPS maintenance, server room, quarterly | 845 |
| 2025-10-15 | 26-01 | 320 | Information Technology | 6240 | Software and subscriptions | AP | TS18431 | TexTrack Systems | TexTrack support and licenses Oct 2025 | 7420 |
| 2025-10-15 | 26-01 | 430 | Production | 6440 | Wash chemicals | AP | CC58112 | Corvane Chemical | Peracetic acid, totes | 4080.05 |
| 2025-10-16 | 26-01 | 320 | Information Technology | 6210 | Telephone and data | AP | CT95014 | Corridor Telecom | Primary internet circuit Oct 2025 | 1180 |
| 2025-10-16 | 26-01 | 430 | Production | 6700 | Supplies | PC | PC12876 | Purchasing card | Purchasing card, production | 578.03 |
| 2025-10-16 | 26-01 | 440 | Textile Services | 6320 | Freight | AP | KF21520 | Kiley Freight | Inbound textile freight | 1111.76 |
| 2025-10-16 | 26-01 | 450 | Delivery | 6450 | Vehicle fuel | AP | CF32316 | Crompton Fuel | Diesel, weekly fill | 5755.33 |
| 2025-10-17 | 26-01 | 430 | Production | 6700 | Supplies | PC | PC41149 | Purchasing card | Purchasing card, production | 563.83 |

… (563 more rows in the original file)

## Insurance\_Summary\_2026.pdf

[Open the file](inputs/Insurance_Summary_2026.pdf) · PDF, 4 KB

```
Harwell & Pratt | Summary only; policy governs
Page 1
Harwell & Pratt Insurance Brokers, Worcester
Property and Time Element Summary, 2026 Policy Year
Insured: Blackstone Healthcare Linen Cooperative, Inc.
Policy period: January 1, 2026 to January 1, 2027
Policy no. CP-7719084-26. Forms: ISO CP 00 10, CP 00 30, CP 10 30, with endorsements listed
Prepared February 3, 2026. This summary is for convenience. The policy governs.
Coverage
Limit
Deductible or waiting
period
Building and contents, Worcester plant
$31,500,000 blanket
$25,000 per occurrence
Linen in circulation and in reserve, all locations
$4,200,000
$25,000 per occurrence
Business income, including ordinary payroll (90
days)
$5,000,000
72 hours
Extra expense
$250,000 per occurrence, separate
from business income
$25,000 per occurrence
Utility services, direct damage and time element
(CP 15 45)
$100,000
72 hours. Overhead
transmission and
distribution lines excluded
Equipment breakdown, including boilers
$10,000,000; extra expense within it
$250,000
$25,000
Flood, including surface water and sewer
backup
$500,000 annual aggregate, direct
damage only
$50,000
Contamination, mold
$50,000
$25,000
Ordinance or law
$1,000,000
As building
Cyber policy, separate carrier
Coverage
Limit
Retention
Breach response and data restoration
$1,000,000
$25,000
Network business interruption
$500,000
12 hours
Notes for the file
The carrier's loss-control survey of October 2025 recorded roof drainage above the mezzanine and the age of
Boiler No. 1 as open recommendations. Neither affects coverage in force.
Renewal: the carrier has said it will "look favorably" on documented contingency arrangements at the January 1,
2027 renewal. No credit has been quoted.
Claims are paid on documented loss after adjustment. On the insured's 2021 claim the first advance arrived 74
days after the loss.
```

## Ridgeline\_Recovery\_Agreement\_RRS-2023-0417.pdf

[Open the file](inputs/Ridgeline_Recovery_Agreement_RRS-2023-0417.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
RRS-2023-0417 | Confidential
Page 1
RIDGELINE RECOVERY SERVICES, LLC
Recovery Services Agreement No. RRS-2023-0417
Customer: Blackstone Healthcare Linen Cooperative, Inc., Worcester, Massachusetts
Commencement Date: January 1, 2024
1. Services. Ridgeline will (a) reserve for Customer a shared equipment configuration at its recovery center in
Nashua, New Hampshire, described in Exhibit A; (b) on a valid Declaration, make that configuration available with
Customer's systems restored from the most recent media held by or delivered to Ridgeline; and (c) provide one
recovery test of up to sixteen hours in each calendar year.
2. Declaration. A Declaration is made by telephone to the Ridgeline operations desk by a person on Customer's
authorized list and is confirmed by Ridgeline with a declaration number.
3. Recovery time. Ridgeline will make the restored configuration available within twenty-four (24) hours after a
valid Declaration and receipt of media. Customer is responsible for application checks, user access and reconnection
of devices.
4. Shared resource. The configuration is subscribed by more than one customer. If declarations overlap, Ridgeline
will allocate equipment in the order in which declarations are received.
5. Fees. Monthly subscription fees, invoiced on the first of each month:
Period
Monthly fee
January 1 to December 31, 2024
$6,330
January 1 to December 31, 2025
$6,585
January 1 to December 31, 2026
$6,850
A Declaration fee of $6,500 and a daily use fee of $950 apply to each Declaration.
6. Service credits. If Ridgeline does not meet Section 3 in a test or a Declaration, Customer will receive a credit of
$500 on its next invoice. The credit is Customer's only remedy.
7. Customer responsibilities. Customer will keep its equipment list current, deliver backup media at its own cost,
and pay for changes to Exhibit A at then-current rates.
8. Confidentiality and data. Each party will protect the other's confidential information with reasonable care.
Ridgeline will hold Customer media in a locked room with access limited to its operations staff.
9. Term and renewal. (a) The initial term begins on the Commencement Date and ends December 31, 2026.
(b) At the end of the initial term, and of each renewal term, this Agreement renews for a further term of thirty-six
(36) months unless either party gives the other written notice that it does not wish to renew. To be effective, notice
must be received at least one hundred eighty (180) days before the last day of the term then running.
(c) The monthly fee for the whole of a renewal term is one hundred six percent (106%) of the fee in force in the last
month of the term before it.
(d) Customer may not terminate a renewal term for convenience. On early termination for any reason other than
Ridgeline's uncured material breach, the fees for the rest of the term are due at once.
10. Extension. If notice of non-renewal has been properly given, Customer may extend the Services month to month
for up to six (6) months after the last day of the term by written request received at least thirty (30) days before that
day. The fee for each month of extension is one hundred thirty percent (130%) of the fee in force on the last day of

--- page 2 of 2 ---
RRS-2023-0417 | Confidential
Page 2
the term.
11. End of services. On expiration Ridgeline will remove Customer's configuration, destroy or return media and
issue a certificate of destruction. The charge for this is $2,400, invoiced in the month after the last day of service.
12. Limitation of liability. Except for breach of Section 8, neither party's liability will exceed the fees paid in the
twelve months before the claim. Neither party is liable for lost profits or consequential damages.
13. Force majeure. Neither party is responsible for delay caused by events beyond its reasonable control, other than
an obligation to pay money.
14. Notices. Notices must be in writing, signed by an officer, and sent by certified mail or national overnight courier
to the address below. Electronic mail is not notice. Notice is given when received. Notice that arrives on a Saturday,
Sunday or federal holiday, or after 5:00 p.m., is received on the next business day.
Ridgeline Recovery Services, LLC, Attn: Contracts Administration, 40 Harrow Mill Road, Nashua, NH 03063
15. General. This Agreement is governed by the law of New Hampshire. It may be changed only in a writing signed
by both parties. Neither party may assign it without consent, except to a successor of its whole business.
Exhibit A: Recovery configuration
Item
Quantity
Virtual host, 2 x 16 core, 512 GB
3
Shared storage, usable
24 TB
Tape library, LTO-8
1
Firewall and VPN endpoint
1
Workstations, shared recovery suite
12 seats
Signed for Ridgeline: Contracts Administration, November 30, 2023. Signed for Customer: T. Cox, President and CEO, December 6,
2023.
```

## Schedule\_D\_Amendment\_2\_conformed.pdf

[Open the file](inputs/Schedule_D_Amendment_2_conformed.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Master Linen Service Agreement | Schedule D, Amendment No. 2
Page 1
MASTER LINEN SERVICE AGREEMENT
SCHEDULE D: CONTINUITY OF SERVICE
Amendment No. 2. Conformed copy, identical for all acute care Customers of Blackstone Healthcare Linen
Cooperative, Inc. ("Supplier"). Executed by the last of eleven Customers on March 27, 2026.
D-1. Effective date. This Schedule replaces the former Schedule D in full on October 1, 2026. Until then the
former Schedule D (reasonable efforts to resume service) continues to apply.
D-2. Definitions.
(a) "Priority A Linen" means bed linen, blankets, patient gowns, bath linen, underpads, scrub apparel and any
other item marked A on the Customer's item list. All other items are Priority B.
(b) "Average Daily Pounds" means the Customer's average weekly clean pounds of Priority A Linen divided by
seven. For a Customer whose service begins after the effective date, the figure in its enrollment form is used
from its first day of service.
(c) "Disruption" means any event, whatever its cause, that interrupts Supplier's ability to process or deliver
Priority A Linen at its Worcester plant. A Disruption starts when the interruption starts, whether or not Supplier
has then recognized it, declared it or given notice of it.
D-3. Restoration of supply. From the twenty-fourth hour after a Disruption starts, and on each day after that
until normal service resumes, Supplier shall deliver to its acute care Customers, taken together, not less than
seventy percent (70%) of their combined Average Daily Pounds, shared among them in proportion. Supplier
may meet this obligation from any combination of its own production, Contingency Processors and reserve
stock.
D-4. Orders and records. Within twelve (12) hours after a Disruption starts, Supplier shall restore electronic
order entry and electronic delivery records for all acute care Customers. No more than one (1) hour of order and
delivery data may be lost.
D-5. Contingency Processors. (a) Priority A Linen may be processed for Supplier only at a facility that holds,
when the linen is processed, either accreditation by the Healthcare Laundry Accreditation Council (HLAC) or
certification under the TRSA Hygienically Clean Healthcare program. (b) Supplier shall hold written agreements
under which each Contingency Processor counted toward D-3 commits the capacity claimed.
D-6. Exercise. Within six (6) months after the effective date, and once in each contract year after that, Supplier
shall conduct a live exercise in which at least 10,000 pounds of Priority A Linen are processed at and returned
from each Contingency Processor, and shall give Customers a written summary within thirty (30) days.
D-7. Liquidated damages. For each pound by which deliveries fall short of D-3 on any day, Supplier shall
credit the Customers one hundred fifty percent (150%) of the contract price per pound then in force. The parties
agree that the Customers' cost of emergency purchase is difficult to establish and that this amount is a reasonable
estimate of it. Amounts due under this section are not excused by force majeure except for the first twenty-four
hours.
D-8. Termination. If deliveries fall below the D-3 level for more than seventy-two (72) consecutive hours, any
affected Customer may terminate its Agreement on ten days' notice without penalty.
D-9. Annual statement. By December 1 of each year, beginning in 2026, an officer of Supplier shall state in
writing to each Customer whether Supplier holds the arrangements this Schedule requires, and shall describe any

--- page 2 of 2 ---
Master Linen Service Agreement | Schedule D, Amendment No. 2
Page 2
that are not in place and the date by which they will be. An accurate statement of a shortfall, with a date, is not
itself a default.
D-10. Insurance and cost. The cost of meeting this Schedule, including the cost of Contingency Processing
during a Disruption, is Supplier's. Customers continue to pay the contract price for linen delivered.
Contract price in force April 1, 2026: $0.74 per clean pound, Priority A, all acute care Customers. Filed by Customer Contracts, L.
Hawkins.
```

## Vendor\_Quotes\_FY27\_Packet.pdf

[Open the file](inputs/Vendor_Quotes_FY27_Packet.pdf) · PDF, 26 KB

```
--- page 1 of 15 ---
FY27 continuity quotes packet
Page 1
FY27 continuity quotes: packet index
Collected March to May 2026 by the Continuity Office. Quotes are in the order received and have not been
evaluated.
No.
Supplier
For
Dated
1
Narragansett Textile Care
Standby processing
Apr 14, 2026
2
Merrimack Commercial Laundry
Standby processing
Apr 16, 2026
3
Capital Region Healthcare Linen
Standby processing
Apr 21, 2026
4
Kennebec Healthcare Linen
Standby processing
Apr 23, 2026
5
Pioneer Valley Linen Service
Reciprocal aid
Apr 9, 2026
6
Fall River Textile Supply
Reserve linen
May 1, 2026
7
Auburn Pallet & Storage
Outside storage
Apr 28, 2026
8
Northlight Recovery Cloud
Hosted recovery
Apr 30, 2026
9
Ridgeline Recovery Services
Renewal offer
May 5, 2026
10
Wachusett Power Systems
Permanent generator
Mar 30, 2026
11
Tri-Parish Electric
Generator connection
Apr 24, 2026
12
Bay State Rental Power
Rental reservation
Apr 24, 2026
13
SwiftBell Notification
Renewal notice
Apr 1, 2026
14
Corridor Wireless
Backup connectivity
May 6, 2026
15
PlanKeeper Software
Planning software
May 7, 2026
16
Thornbury Continuity Partners
Exercise facilitation
Apr 17, 2026

--- page 2 of 15 ---
FY27 continuity quotes packet
Page 2
NARRAGANSETT TEXTILE CARE
Cranston, Rhode Island. HLAC accredited through November 2028.
April 14, 2026
Proposal 26-118: Standby processing for Blackstone Healthcare Linen Cooperative, Inc.
We offer reserved healthcare linen capacity on a second and third shift that we staff now and can fill with your
work on notice. The capacity is yours by contract. We will not sell it to anyone else during the term.
Reserved clean pounds per week
Retainer per month
80,000
$3,400
120,000
$4,800
160,000
$7,250
Start. First clean linen is back at your customers' docks within 42 hours of your activation notice. From then on
output is even across seven days.
If activated. Processing $0.96 per clean pound. Transport both ways $0.12 per clean pound. Activation fee $7,500
per event.
Set-up. $3,500 once, for wash formula trials, cart labels and tag reading.
Annual test. Up to 10,000 clean pounds a year processed at no charge. Transport is billed.
Term. One year from October 1, renewable. The level is fixed for each contract year. The retainer rises 3.0 percent
each October 1. Quote holds to September 15, 2026.

--- page 3 of 15 ---
FY27 continuity quotes packet
Page 3
Merrimack Commercial Laundry
Lawrence, Massachusetts. Hotels, restaurants, fitness, uniforms. TRSA Clean Green certified.
April 16, 2026
Quote Q-5521
Thanks for the visit. We have more open capacity than anyone else in eastern Massachusetts and we would
be glad to have you behind us. One plant, one phone call, one invoice.
Item
Price
Reserved capacity, 240,000 clean pounds per week
$4,900 per month
Processing if activated
$0.71 per clean pound
Transport both ways
$0.08 per clean pound
Activation fee
None
Set-up
$1,500 once
Annual test, 10,000 pounds
At the processing rate plus transport
First clean linen back within 30 hours of your call, then even daily output. We already run sheets and towels for
nineteen hotels, so bed and bath linen is everyday work for us. Our Clean Green certificate covers water,
energy and chemical use. One-year term from October 1, 3 percent annual increase. Quote holds to August
31, 2026.

--- page 4 of 15 ---
FY27 continuity quotes packet
Page 4
Capital Region Healthcare Linen
A member-owned hospital laundry, Albany, New York. HLAC accredited through June 2027; resurvey scheduled.
April 21, 2026
Letter quotation to the Continuity Office, Blackstone Healthcare Linen Cooperative, Inc.
We can hold capacity for you at any one of the following levels for a contract year. The commitment is firm at
all three.
Level
Clean pounds per week
Monthly retainer
I
60,000
$2,250
II
80,000
$2,950
III
100,000
$3,650
Other terms
First clean linen returned
Within 66 hours of activation notice, then evenly every day
Processing if activated
$1.02 per clean pound
Transport both ways
$0.17 per clean pound
Activation fee
$5,000 per event
Set-up
$2,900 once
Annual test
Processing and transport at the rates above
Term
One year from October 1. Level may be changed only at renewal. Retainer
rises 3.5 percent each October 1.
Quote holds to
September 30, 2026

--- page 5 of 15 ---
FY27 continuity quotes packet
Page 5
Kennebec Healthcare Linen
Waterville, Maine. TRSA Hygienically Clean Healthcare certified; HLAC accredited.
April 23, 2026
Standby capacity offer
We have the room and the certification. The distance is the drawback, and we have priced for it.
Committed clean pounds per week
Retainer per month
100,000
$2,600
120,000
$2,950
First clean linen back within 90 hours of activation notice, and evenly each day after that. Processing $0.93 per
clean pound. Transport both ways $0.26 per clean pound. Activation fee $5,000. Set-up $3,100 once. Annual test
at the rates above. One-year term from October 1, level fixed for the year, 3 percent increase each October 1. Offer
open to September 1, 2026.

--- page 6 of 15 ---
FY27 continuity quotes packet
Page 6
Pioneer Valley Linen Service
Holyoke, Massachusetts. HLAC accredited.
April 9, 2026
It was good to see your people at the regional meeting. We would be pleased to renew our mutual aid letter on
the same footing as before. If one of us is down, the other will help as far as it can. We can usually find room
for 50,000 to 60,000 pounds a week on weekends and nights, and in a quiet month more than that.
There is no retainer. We would charge $0.85 a pound plus your own trucking. Our own hospitals come first,
naturally, and if the same storm takes us both down we will be calling you. Neither of us would be bound to a
figure. We suggest a $250 annual share of the cost of a joint contact drill.
General Manager

--- page 7 of 15 ---
FY27 continuity quotes packet
Page 7
FALL RIVER TEXTILE SUPPLY
Quotation 44-20917, May 1, 2026
Reserve linen, new, pre-laundered, shrink-wrapped and palletized. Acute mix: flat and fitted sheets,
pillowcases, thermal blankets, gowns, bath towels, underpads.
Item
Unit
Price
Acute mix, 800 clean pounds per pallet, orders received by July 17, 2026
Pallet
$3,385
Acute mix, 800 clean pounds per pallet, orders received July 18 to December
31, 2026
Pallet
$3,520
Individual items outside the mix
Case
Price list
Full pallets only. Delivered to one address in Worcester County, freight included. Delivery ten weeks from
order. Invoice on delivery, net 30. Returns accepted on unopened pallets less 20 percent.

--- page 8 of 15 ---
FY27 continuity quotes packet
Page 8
Auburn Pallet & Storage
Southbridge Street, Auburn, Massachusetts
April 28, 2026
Storage quotation 2611
Dry, sprinklered, pest-controlled storage at 60 to 75 degrees, on rack, in a separate room from food and
chemicals. Dock open 24 hours with call-ahead. Building has its own standby power. Elevation is 94 feet
above the mapped flood zone. Eight miles from your plant.
Charge
Rate
Rack position, one pallet
$16.50 per month
Minimum
40 positions per month
Receiving and put-away
$11.00 per pallet, once
Release after hours
$185 per call
A pallet in place for any part of a month is charged for the month. Rates rise 4 percent each October 1, starting
in 2027.

--- page 9 of 15 ---
FY27 continuity quotes packet
Page 9
NORTHLIGHT RECOVERY CLOUD
Order form and service description. Proposal NRC-30881, April 30, 2026. Valid 120 days.
1. Protection levels
Each virtual server is assigned to one level. Servers in different levels may depend on each other. The customer
is responsible for choosing levels that work together.
Level
How it works
Recovery time
after declaration
Data loss
Copies kept
Per server
per month
Hot
Continuous replication to
running capacity
2 hours
Under 15
minutes
Rolling 24-hour journal
$365
Warm
Replication to reserved
capacity
8 hours
1 hour
Rolling 7-day journal
$185
Backup
Nightly backup, restored
on request
30 hours
24 hours
30 daily copies,
immutable, held under
separate credentials
$65
Recovery time runs from our acceptance of a declaration to hand-over of running servers at the login prompt.
Application checks and user connection follow hand-over and are done by the customer.
2. Monthly charges
Charge
Rate
Platform fee
$600 per month
Server protection
As above
Storage above 500 GB on any one server, any level
$0.10 per GB per month
Vault copy for a Hot or Warm server: 30 daily copies, immutable, separate credentials
$42 per server per month
3. One-time charges
Charge
Amount
Set-up, network design and initial copy, up to 25 servers
$9,800
Runbook development and staff training, two sessions
$3,400
4. Start and billing
Service starts fourteen weeks after order, on completion of a witnessed failover test. One-time charges are
invoiced at service start. Monthly charges begin on the first day of the month after service start.
5. Tests and declarations
Two failover tests a year are included. Further tests are $1,800 each. A declaration costs $4,500, plus $38 per
Hot or Warm server per day for running capacity.
6. Term
Thirty-six months from the first monthly charge. Rates are fixed for the term. Servers may be moved between
levels at any time. Total servers may be reduced by up to 20 percent without charge. If the customer ends the
service early, half of the remaining monthly charges are due.

--- page 10 of 15 ---
FY27 continuity quotes packet
Page 10
RIDGELINE RECOVERY SERVICES, LLC
May 5, 2026
To: Director of Information Technology, Blackstone Healthcare Linen Cooperative, Inc.
Re: RRS-2023-0417, early renewal offer
We value your business and would like to keep it. If you sign a renewal for thirty-six months by June 30, 2026, we
will set the monthly fee at $5,950 from January 1, 2027, flat for the term, in place of the increase in Section 9. We
will also upgrade you to our Priority tier, with a recovery commitment of twelve (12) hours from Declaration and
nightly electronic vaulting in place of tape.
The Priority tier meets the twelve-hour requirement that your IT staff mentioned to us. All other terms of the
Agreement stay the same. The offer lapses at the close of business on June 30.
Account Management

--- page 11 of 15 ---
FY27 continuity quotes packet
Page 11
WACHUSETT POWER SYSTEMS
Budget proposal WPS-26-0330, March 30, 2026. Valid 180 days.
Permanent standby generator, 750 kW / 938 kVA, 480Y/277 V, diesel, Tier 2, weather enclosure, 24-hour
base tank, 1,200 A service-rated automatic transfer switch. Carries the full plant.
Item
Amount
Generator set, enclosure and base tank
$338,000
Automatic transfer switch and distribution changes
$91,000
Foundation, crane, electrical and mechanical installation
$158,000
Start-up, commissioning and training
$25,000
Total
$612,000
Not included: sales tax, first fuel fill, permits and engine emissions certification, acoustic treatment beyond
the standard enclosure, utility company charges, engineering by others.
Payment: 25 percent ($153,000) with order, 50 percent on delivery to site, 25 percent on commissioning. The
deposit is not refundable after release to manufacture.
Schedule: delivery 58 weeks from order; commissioning about five weeks later.
Maintenance agreement: $7,900 per year, two visits and one load bank test.

--- page 12 of 15 ---
FY27 continuity quotes packet
Page 12
Tri-Parish Electric, Inc.
Worcester, Massachusetts. Master electricians.
April 24, 2026
Quotation 26-0742: portable generator connection
Furnish and install one 800 A, 480 V, three-phase generator docking station with cam-lock inlets on the north wall,
and one 800 A manual transfer switch feeding Distribution Panel DP-2. DP-2 serves Tunnel Washer 1, Dryers 1 to
4, Ironer 1, Boiler 2 and its feedwater pumps, air compressor, dock lighting and the server room. Your plant staff's
metered peak on DP-2 is 386 kW.
Item
Amount
Docking station and transfer switch
$24,600
Installation labor
$14,900
Total
$39,500
Excludes sales tax, electrical permit, utility disconnect and reconnect, and engineer's stamped drawings.
Equipment delivery is 22 weeks from order. We install over the first weekend after delivery. Invoice on
completion. Firm until October 15, 2026.

--- page 13 of 15 ---
FY27 continuity quotes packet
Page 13
BAY STATE RENTAL POWER
April 24, 2026. Reservation quote R-3307
Priority reservation of one 500 kW trailer-mounted diesel set with 50 feet of cam-lock cable, 480 V, held at our
Shrewsbury yard. Guaranteed on site within 12 hours of your call, any day. Requires a suitable docking station
at the plant; without one, hook-up is by your electrician and the time is not guaranteed.
Item
Rate
Reservation
$800 per month, 36 months fixed, may start any month
Use
$6,900 per week plus fuel at cost
Delivery, set and remove
$1,450 per event
The customer may end the reservation on 60 days' notice.

--- page 14 of 15 ---
FY27 continuity quotes packet
Page 14
SwiftBell Notification
Renewal notice, April 1, 2026. Account 70226
Your annual subscription covers 300 contacts by text, voice and email. It is billed each January 1 for the
calendar year.
Subscription year
Annual charge
January to December 2026 (paid)
$7,860
January to December 2027
$8,253
Subscriptions increase 5 percent each January. Optional mobile app with check-in map: $2,400 per year.
Corridor Wireless Business
May 6, 2026. Quote CW-11873
LTE/5G failover router for the Worcester plant, automatic switch-over when the primary circuit drops.
Equipment and installation $1,150 once. Service $285 per month, month to month. Available from October 1.

--- page 15 of 15 ---
FY27 continuity quotes packet
Page 15
PlanKeeper Software
May 7, 2026. Proposal for Blackstone Healthcare Linen Cooperative, Inc.
PlanKeeper keeps your impact analysis, plans, call lists and exercise records in one hosted application, with
dashboards for directors.
Item
Price
Annual subscription, up to 25 users
$18,600
Configuration and loading of existing plans
$6,000 once
Term
24 months, 4 percent increase in year
two
Prices exclude applicable tax.
Thornbury Continuity Partners
April 17, 2026
Design, facilitation and written report for one full-day live exercise in FY27, on the same basis as November 2025:
$11,800 including travel. Optional cyber tabletop for the leadership team: $6,500.
```
