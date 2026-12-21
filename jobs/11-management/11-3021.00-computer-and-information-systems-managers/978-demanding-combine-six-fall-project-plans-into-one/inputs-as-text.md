# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Change\_windows\_and\_freeze.docx

[Open the file](inputs/Change_windows_and_freeze.docx) · Word document, 37 KB

#### Change windows and winter freeze, 2026-27

Alder Fork Mountain Company, Information Technology. Standard ITS-07, revised Aug 28, 2026.

##### 1. Change tiers

| Tier | What it covers                                                                                                                                                                                                       | When it can be done                                      |
|------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| 1    | Any change that could take down a system used by all staff, by guests, or at more than one resort. Includes sign-on, HQ network core, ticketing, registers, payroll, and production database or application servers. | Weekend window only                                      |
| 2    | A change that touches one resort or one back-office system, or only file, print and test servers.                                                                                                                    | Weeknights 21:00 to 05:00, or daytime at a closed resort |
| 3    | Test systems, systems not yet in use, and removing equipment or lines nobody is using any more.                                                                                                                      | Any time                                                 |

##### 2. Weekend window

Saturday 18:00 to Monday 05:00, local time. One Tier 1 change per weekend, so that if something breaks we know what broke it. Service must be back by the time the window closes.

There are no Tier 1 changes during a commercial blackout shown on the resort operations calendar.

##### 3. Requests

Tier 1 requests are due to the change board 10 calendar days before the Saturday. Tier 2 requests are due 5 calendar days before. The board meets every Wednesday at 14:00.

##### 4. Winter freeze

No Tier 1 or Tier 2 changes from 00:01 Friday, November 13, 2026 to 05:00 Monday, January 4, 2027. Repairs to something broken need the CIO's approval. Tier 3 work can continue.

##### 5. Weekend bookings as of Sept 11

| Weekend of | Change                          | Status      |
|------------|---------------------------------|-------------|
| Sept 26    | HQ core and firewall (CHG-2291) | Approved    |
| Oct 3      |                                 |             |
| Oct 10     |                                 |             |
| Oct 17     |                                 |             |
| Oct 24     | Ticketing, Liftline 7           | Penciled in |
| Oct 24     | Directory and sign-on           | Penciled in |
| Oct 31     | Registers, TallyPoint           | Penciled in |
| Oct 31     | Payroll, Halcyon                | Penciled in |
| Nov 7      | Data center, wave 2             | Penciled in |

## Data\_Center\_Move\_plan.xlsx

[Open the file](inputs/Data_Center_Move_plan.xlsx) · Excel workbook, 11 KB

**Sheet: Plan**

| Data Center Move, Redwood Road to Traverse Point |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Owner: Gary Mejia    Status date: Sept 11, 2026    Predecessors are finish-to-start. \[n\] = days of work for that person over the task. |   |   |   |   |   |   |   |   |
| ID | Task | Duration (working days) | Start | Finish | Predecessors | Resources \[work days\] | % complete | Note |
| 1 | NEW SITE |   |   |   |   |   |   |   |
| 2 | Contract signed, Traverse Point Data Center | 1 | 2026-06-29 | 2026-06-29 |   | Gary Mejia | 1 |   |
| 3 | Order carrier circuits | 1 | 2026-07-20 | 2026-07-20 | 2 | Gary Mejia | 1 | Order 7730-118. Carrier committed date Oct 6. |
| 4 | Server inventory and dependency map | 10 | 2026-08-10 | 2026-08-21 | 2 | Gary Mejia\[3\]; Paul Mendoza\[1\] | 1 | See Servers tab. Built against the go-live dates in the other plans as of Aug 21. |
| 5 | Cabinets and power ready | 5 | 2026-09-14 | 2026-09-18 | 2 | Traverse Point | 0.6 |   |
| 6 | Backup and restore check, all databases | 6 | 2026-10-12 | 2026-10-19 | 4 | Paul Mendoza\[1.5\] | 0 |   |
| 7 | NETWORK |   |   |   |   |   |   |   |
| 8 | Carrier hands over circuits | 1 | 2026-10-06 | 2026-10-06 | 3 | Carrier | 0 | Committed date, not yet confirmed by the local office |
| 9 | Circuit acceptance test | 2 | 2026-10-07 | 2026-10-08 | 8 | Gary Mejia\[1\] | 0 |   |
| 10 | New-site network and firewall build | 5 | 2026-10-12 | 2026-10-16 | 5 | Gary Mejia\[1.5\]; Minh Hudson\[0.25\] | 0 |   |
| 11 | WAVE 1: FILE, PRINT, TEST AND BUILD SERVERS |   |   |   |   |   |   |   |
| 12 | Wave 1 runbook | 3 | 2026-10-14 | 2026-10-16 | 4 | Gary Mejia\[0.5\] | 0 |   |
| 13 | Wave 1 move, two weeknights | 2 | 2026-10-21 | 2026-10-22 | 9, 10, 12 | Gary Mejia\[0.5\]; Paul Mendoza\[0.5\]; Field technicians\[2\] | 0 |   |
| 14 | Wave 1 checks | 1 | 2026-10-23 | 2026-10-23 | 13 | Gary Mejia | 0 |   |
| 15 | WAVE 2: DATABASE AND APPLICATION SERVERS |   |   |   |   |   |   |   |
| 16 | Wave 2 runbook and walk-through | 4 | 2026-10-26 | 2026-10-29 | 12 | Gary Mejia\[1\]; Paul Mendoza\[1\]; Matthew Stone\[0.5\] | 0 |   |
| 17 | Update interface connection points | 4 | 2026-11-02 | 2026-11-05 | 12 | Matthew Stone\[1\] | 0 |   |
| 18 | Go/no-go | 1 | 2026-11-06 | 2026-11-06 | 6, 14, 16, 17 | Gary Mejia | 0 |   |
| 19 | Wave 2 move | Sat-Sun | 2026-11-07 | 2026-11-08 | 18 | Gary Mejia; Paul Mendoza; Movers (weekend) | 0 | Hosts are physically moved; no new servers are being bought |
| 20 | Stabilize after wave 2 | 4 | 2026-11-09 | 2026-11-12 | 19 | Paul Mendoza\[1.5\]; Gary Mejia\[1\] | 0 |   |
| 21 | EXIT |   |   |   |   |   |   |   |
| 22 | Pull remaining servers, wipe disks | 4 | 2026-11-16 | 2026-11-19 | 20 | Field technicians\[4\] | 0 |   |
| 23 | Remove cabinets, hand back space | 3 | 2026-11-23 | 2026-11-25 | 22 | Field technicians\[2\]; Gary Mejia\[0.5\] | 0 |   |
| 24 | Redwood Road contract ends | Milestone | 2026-11-30 | 2026-11-30 | 23 |   | 0 |   |

**Sheet: Servers**

| Server | Role | System | Type | Wave | Plan | Note |
|---|---|---|---|---|---|---|
| HQFS01 | File shares, HQ | Windows 2019 | Virtual | 1 | Move |   |
| HQFS02 | File shares, marketing media | Windows 2019 | Virtual | 1 | Move | 14 TB |
| PRN01 | Print server | Windows 2019 | Virtual | 1 | Move |   |
| TST01 | Test host, Finance | Windows 2022 | Virtual | 1 | Move |   |
| TST02 | Test host, Liftline 7 and TallyPoint | Windows 2022 | Virtual | 1 | Move | Vendors connect by VPN |
| BLD01 | Build and deployment server | Ubuntu 22.04 | Virtual | 1 | Move |   |
| MON01 | Monitoring | Ubuntu 22.04 | Virtual | 1 | Move | Move last in wave |
| WSUS01 | Patch server | Windows 2019 | Virtual | 1 | Move |   |
| HOSTA | Virtual host | VMware | Physical | 1 | Move | Carries wave 1 guests |
| HOSTB | Virtual host | VMware | Physical | 2 | Move |   |
| HOSTC | Virtual host | VMware | Physical | 2 | Move |   |
| SQLPRD01 | Finance and reporting databases | Windows 2022 / SQL 2022 | Physical | 2 | Move |   |
| SQLPRD02 | Production database server: Liftline 7, TallyPoint, web store | Windows 2022 / SQL 2022 | Physical | 2 | Move | New production databases for Liftline 7 and TallyPoint are built here |
| SAN01 | Storage array | Vendor OS | Physical | 2 | Move | Shock sensors required |
| LL7APP01 | Liftline 7 application | Windows 2022 | Virtual | 2 | Move |   |
| LL7APP02 | Liftline 7 gate controller service | Windows 2022 | Virtual | 2 | Move |   |
| TPAPP01 | TallyPoint application | Windows 2022 | Virtual | 2 | Move |   |
| FINAPP01 | Finance application | Windows 2019 | Virtual | 2 | Move | Month-end close first 4 working days |
| WEB01 | Web store | Ubuntu 22.04 | Virtual | 2 | Move |   |
| WEB02 | Web store | Ubuntu 22.04 | Virtual | 2 | Move |   |
| INT01 | Interface engine | Windows 2022 | Virtual | 2 | Move | All IF- jobs run here |
| SFTP01 | File exchange with banks and partners | Ubuntu 22.04 | Virtual | 2 | Move | Partners allow our address by name and number |
| BKP01 | Backup server | Windows 2019 | Physical | 2 | Move | Needs to be up at Redwood until wave 2 is signed off |
| DISP01 | Ski patrol dispatch log | Windows 2019 | Virtual | 2 | Move |   |
| SNOW01 | Snowmaking telemetry | Windows 2019 | Virtual | 2 | Move | In use from about Nov 1 |
| GIS01 | Trail map and GIS | Windows 2019 | Virtual | 2 | Move |   |
| LL5APP01 | Liftline 5 application | Windows 2012 R2 | Physical |   | Retire in place | Liftline 7 live Oct 24, so already off when we move |
| LL5DB01 | Liftline 5 database | Windows 2012 R2 | Physical |   | Retire in place | As above |
| RPRO01 | RestPro registers | Windows 2012 R2 | Physical |   | Retire in place | TallyPoint live Oct 31 |
| RPRO02 | RestPro reporting | Windows 2012 R2 | Physical |   | Retire in place | As above |
| PAYTRAK01 | PayTrak payroll and HR | Windows 2012 R2 | Physical |   | Retire in place | Halcyon live Nov 2. License key tied to this machine and its address. |
| CLOCK01 | Time clock collector | Windows 2012 R2 | Physical |   | Retire in place | Halcyon live Nov 2 |
| DC01 | HQ directory | Windows 2016 | Virtual |   | Retire in place | New directory is hosted |
| DC02 | HQ directory | Windows 2016 | Virtual |   | Retire in place | As above |
| TRDC01 | Tanner Ridge directory | Windows 2012 R2 | Physical |   | Retire in place | As above |

**Sheet: Notes**

- We leave Redwood Road Colocation when the contract ends Nov 30 and move to Traverse Point in Bluffdale.
- Wave 1 can go on two weeknights. Wave 2 takes a full weekend with the movers.
- Everything in wave 2 changes address. Names stay the same.
- Left wave 2 as late as I could so it does not get in the way of the project teams.
- Retire-in-place servers are simply switched off and scrapped at the end. They can run at Redwood Road, over the old circuit, until then.

## Gates\_and\_Ticketing\_plan\_v3.xlsx

[Open the file](inputs/Gates_and_Ticketing_plan_v3.xlsx) · Excel workbook, 10 KB

**Sheet: Plan**

| Access Gates and Ticketing (Liftline 7) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Owner: Keoni Hart    Status date: Sept 11, 2026    Predecessors are finish-to-start. \[n\] = days of work for that person over the task. |   |   |   |   |   |   |   |   |
| ID | Task | Duration (working days) | Start | Finish | Predecessors | Resources \[work days\] | % complete | Note |
| 1 | INITIATION AND PROCUREMENT |   |   |   |   |   |   |   |
| 2 | Statement of work signed with Liftline | 1 | 2026-06-08 | 2026-06-08 |   | Keoni Hart | 1 |   |
| 3 | Order 62 gates, controllers and antennas | 5 | 2026-06-09 | 2026-06-15 | 2 | Keoni Hart | 1 | PO 44817 |
| 4 | Lift-line site survey, all three resorts | 8 | 2026-06-22 | 2026-07-01 | 2 | Keoni Hart; Liftline | 1 |   |
| 5 | Functional design and product mapping | 15 | 2026-07-06 | 2026-07-27 | 4 | Liftline; Keoni Hart | 1 |   |
| 6 | Gates received at 5600 West warehouse | 1 | 2026-09-10 | 2026-09-10 | 3 | Keoni Hart | 1 | 62 of 62 counted in. 2 damaged lids, replacements shipped. |
| 7 | PLATFORM |   |   |   |   |   |   |   |
| 8 | Install Liftline 7 test environment | 5 | 2026-07-28 | 2026-08-03 | 5 | Liftline; Paul Mendoza\[1\] | 1 |   |
| 9 | Configure passes, products and blackout dates | 37 | 2026-08-04 | 2026-09-24 | 8 | Liftline; Keoni Hart | 0.75 |   |
| 10 | Trial conversion 1, guest profiles | 2 | 2026-08-12 | 2026-08-13 | 8 | Paul Mendoza\[1\]; Liftline | 1 |   |
| 11 | Trial conversion 2, guest profiles | 2 | 2026-09-09 | 2026-09-10 | 10 | Paul Mendoza\[1\]; Liftline | 1 | Ran clean. Run time used for the cutover runbook. |
| 12 | Correct conversion defects from trial 2 | 5 | 2026-09-21 | 2026-09-25 | 11 | Paul Mendoza\[2\] | 0 | 14 defects open, none severe |
| 13 | Build Liftline 7 production database on SQLPRD02 | 5 | 2026-09-28 | 2026-10-02 | 12 | Paul Mendoza\[2.5\] | 0 |   |
| 14 | Load production configuration | 3 | 2026-10-05 | 2026-10-07 | 9, 13 | Liftline | 0 |   |
| 15 | Web store interface to Liftline 7 (IF-011) | 8 | 2026-09-21 | 2026-09-30 | 8 | Matthew Stone\[3.5\] | 0 |   |
| 16 | Nightly revenue posting to Finance (IF-012) | 5 | 2026-10-01 | 2026-10-07 | 15 | Matthew Stone\[1.5\] | 0 |   |
| 17 | Staff pass load (IF-023) | 2 | 2026-10-08 | 2026-10-09 | 16 | Matthew Stone\[1\] | 0 | Uses the worker file from the new HR system |
| 18 | FIELD INSTALL |   |   |   |   |   |   |   |
| 19 | Alder Basin: pull old gates, set and program 26 gates | 5 | 2026-10-05 | 2026-10-09 | 6 | Field technicians\[10\]; Lift crew | 0 | Opens first and has the most gates, so do it first. Controllers are programmed with their network address at the gate; changing one later means opening the housing, about 45 minutes each. |
| 20 | Packsaddle: pull old gates, set and program 22 gates | 5 | 2026-10-12 | 2026-10-16 | 19 | Field technicians\[10\]; Lift crew | 0 | After the bike park closes |
| 21 | Tanner Ridge: pull old gates, set and program 14 gates | 5 | 2026-10-19 | 2026-10-23 | 20 | Field technicians\[10\]; Lift crew | 0 |   |
| 22 | TEST AND TRAIN |   |   |   |   |   |   |   |
| 23 | System test | 5 | 2026-09-28 | 2026-10-02 | 8 | Liftline; Keoni Hart | 0 |   |
| 24 | User acceptance test | 10 | 2026-10-05 | 2026-10-16 | 13, 15, 23 | Ticketing leads; Paul Mendoza\[1.5\]; Matthew Stone\[1.5\] | 0 | Testers sign in with their own accounts |
| 25 | Fix and retest | 3 | 2026-10-19 | 2026-10-21 | 24 | Liftline; Matthew Stone\[1\] | 0 |   |
| 26 | Cutover rehearsal on the production servers | 2 | 2026-10-20 | 2026-10-21 | 14, 24 | Liftline; Paul Mendoza\[2\]; Matthew Stone\[0.5\] | 0 |   |
| 27 | Go/no-go | 1 | 2026-10-22 | 2026-10-22 | 25, 26 | Keoni Hart | 0 |   |
| 28 | Train lift supervisors | 3 | 2026-11-02 | 2026-11-04 | 24 | Keoni Hart | 0 |   |
| 29 | Train lift attendants | 8 | 2026-11-09 | 2026-11-18 | 28 | Keoni Hart | 0 | Seasonal crew, as they arrive |
| 30 | CUTOVER AND OPENING |   |   |   |   |   |   |   |
| 31 | Production cutover | Sat-Sun | 2026-10-24 | 2026-10-25 | 27 | Liftline; Paul Mendoza; Matthew Stone (weekend) | 0 | See Cutover runbook tab |
| 32 | Early-life support | 10 | 2026-10-26 | 2026-11-06 | 31 | Liftline; Paul Mendoza\[1.5\]; Matthew Stone\[1.5\] | 0 |   |
| 33 | Lane test with live passes, all installed gates | 5 | 2026-11-02 | 2026-11-06 | 21, 31 | Keoni Hart; Lift crew | 0 |   |
| 34 | Retire Liftline 5 servers | 2 | 2026-11-09 | 2026-11-10 | 32 | Keoni Hart | 0 | LL5APP01, LL5DB01 |
| 35 | Opening day, Alder Basin and Packsaddle | Milestone | 2026-11-20 | 2026-11-20 | 33, 29 |   | 0 |   |
| 36 | Opening day, Tanner Ridge | Milestone | 2026-12-04 | 2026-12-04 | 33 |   | 0 |   |
| 37 | Close project | 3 | 2026-12-07 | 2026-12-09 | 36 | Keoni Hart | 0 |   |

**Sheet: Cutover runbook**

| Production cutover runbook, Liftline 5 to Liftline 7 |   |   |   |
|---|---|---|---|
| Starts Sat 18:00. Steps run one after another. |   |   |   |
| Step | Action | Who | Hours |
| 1 | Stop ticket and pass sales, take final extract from Liftline 5 | Liftline | 1.5 |
| 2 | Full backup of Liftline 5 and Liftline 7 | Paul Mendoza | 2.5 |
| 3 | Convert guest profiles and passes | Paul Mendoza, Liftline | 9.5 |
| 4 | Reconcile counts and balances | Paul Mendoza, ticketing leads | 4 |
| 5 | Switch web store and other interfaces | Matthew Stone | 3.5 |
| 6 | Smoke test: sell, print, scan, refund | Ticketing leads | 3 |
| 7 | Business sign-off and open sales | Keoni Hart | 1 |
|   | Total |   | 25 |
|   | If we have to go back |   |   |
| R1 | Restore Liftline 5 from backup, switch interfaces back, retest sales | Paul Mendoza, Matthew Stone | 7 |

**Sheet: Notes**

- Scope: replace hands-in-pocket gates and the ticketing platform at all three resorts before opening. 62 gates: Alder Basin 26, Packsaddle 22, Tanner Ridge 14.
- Six of the Alder gates are at Cirque and Ridge lifts, which load from the upper mountain road. Housings are 190 lb and go up by truck.
- The guest file has 431,000 profiles. 96,000 hold a 2026-27 pass or an unused ticket product. The other 335,000 are lapsed guests kept for marketing and win-back offers.
- Liftline 5 went out of vendor support on Aug 31. Liftline will still answer the phone through opening, best effort.
- Once old gates come off a lift they go to the recycler. The new gates only talk to Liftline 7. Handheld scanners can cover a lift for a day or two, not a holiday weekend.
- Paul and Matthew have both said the hours shown for them look right.
- Cutover booked for Oct 24 so that there are four weeks to settle before opening.

## Interface\_register.xlsx

[Open the file](inputs/Interface_register.xlsx) · Excel workbook, 8 KB

**Sheet: Register**

| No. | What it carries | From | To | How | Status | Key field | Days to build or re-point (Matthew) | Note |
|---|---|---|---|---|---|---|---|---|
| IF-001 | Nightly sales summary | Liftline 5 | Finance | Nightly file | Live | Date, site | 1 | Ends with Liftline 5 |
| IF-002 | Web orders | Web store | Liftline 5 | Service call | Live | Guest profile ID | 2 | Ends with Liftline 5 |
| IF-003 | New hires, changes and leavers | PayTrak | HQ and Tanner Ridge directories | Nightly file 01:30 | Live | PayTrak no. (5) | 2.5 | Creates and disables accounts. Writes straight into the two old directories. |
| IF-004 | Staff pass list | PayTrak | Liftline 5 | Nightly file | Live | PayTrak no. (5) | 1 | Ends with Liftline 5 |
| IF-005 | Cashier list | PayTrak | RestPro | Nightly file | Live | PayTrak no. (5) | 1 | Ends with RestPro |
| IF-006 | Daily sales | RestPro | Finance | Nightly file | Live | Date, outlet | 1 | Ends with RestPro |
| IF-007 | Pass lookup at registers | RestPro | Liftline 5 | Service call | Live | Guest profile ID | 1.5 | Ends with RestPro |
| IF-008 | Labor posting | PayTrak | Finance | Per pay run | Live | Cost center | 1.5 | Ends with PayTrak |
| IF-009 | Direct deposit | PayTrak | Bank, via SFTP01 | Per pay run | Live | Pay run | 1 | Bank allows our sending address |
| IF-010 | Benefits files (4 carriers) | PayTrak | Carriers, via SFTP01 | Per pay run | Live | PayTrak no. (5) | 2 | Ends with PayTrak |
| IF-011 | Web orders | Web store | Liftline 7 | Service call | In build | Guest profile ID | 3.5 |   |
| IF-012 | Nightly revenue posting | Liftline 7 | Finance | Nightly file | In build | Date, site | 1.5 |   |
| IF-013 | Pass photos | Liftline 7 | Photo store HQFS02 | File copy | In build | Guest profile ID | 0.5 | Built by Liftline |
| IF-014 | Marketing segments | Liftline 7 | Email platform | Nightly file | In build | Guest profile ID | 0.5 | Built by Liftline. Not needed for opening |
| IF-015 | Rental reservations | Web store | Rental desk system | Service call | Live | Order no. | 1 |   |
| IF-016 | Lesson bookings | Web store | Ski school scheduler | Service call | Live | Order no. | 1 |   |
| IF-017 | Pass lookup and charge-to-pass | TallyPoint | Liftline 7 | Service call | In build | Guest profile ID | 2 | Needs Liftline 7 in production |
| IF-018 | Daily sales posting | TallyPoint | Finance | Nightly file | In build | Date, outlet | 1 |   |
| IF-019 | Card settlement | TallyPoint | Card processor | Direct | In build | Merchant no. | 0 | Built by Canyon Rim |
| IF-020 | Inventory receipts | Purchasing | TallyPoint | Nightly file | In build | Item no. | 0.5 | Built by Canyon Rim |
| IF-021 | New hires, changes and leavers | Halcyon | New directory | Nightly file | Planned | Halcyon ID (8) | 1.5 | Replaces IF-003 |
| IF-022 | Cashier number and sign-on | Halcyon | TallyPoint | Nightly file | Planned | Halcyon ID (8) | 1 | Cashier number prints on every receipt and drives tip reports |
| IF-023 | Staff pass list | Halcyon | Liftline 7 | Nightly file | Planned | Halcyon ID (8) | 1 | Pass is tied to the worker number |
| IF-024 | Direct deposit | Halcyon | Bank | Per pay run | Planned | Pay run | 2 |   |
| IF-025 | Labor posting | Halcyon | Finance | Per pay run | Planned | Cost center | 2 |   |
| IF-026 | Benefits files (4 carriers) | Halcyon | Carriers | Per pay run | Planned | Halcyon ID (8) | 1.5 |   |
| IF-027 | Punches | Time clocks | CLOCK01, then PayTrak | Every 15 min | Live | PayTrak no. (5) | 1 |   |
| IF-028 | Punches | New clocks | Halcyon | Direct | Planned | Halcyon ID (8) | 0 | Built by Halcyon |
| IF-029 | Snow report | SNOW01 | Web store, app | Hourly | Live | Station | 0.5 |   |
| IF-030 | Lift status | Gate controllers | Web store, app | Every minute | Live | Lift no. | 0.5 | Liftline 7 sends the same format |
| IF-031 | Patrol incident counts | DISP01 | Reporting | Nightly | Live | Incident no. | 0.5 |   |
| IF-032 | GL to reporting | Finance | Reporting | Nightly | Live | Account | 0.5 |   |
| IF-033 | Vendor payments | Finance | Bank, via SFTP01 | Daily | Live | Payment no. | 0.5 | Bank allows our sending address |
| IF-034 | App sign-in | Staff app | Directory | Service call | Live | User name | 0.5 | One of the 11 applications in the sign-on plan |
| IF-035 | Season rental fittings | Rental desk system | Liftline 5 | Nightly file | Live | Guest profile ID | 0.5 | Moves to Liftline 7 in spring 2027, hand-keyed this season |

## Network\_refresh\_plan\_Sept11.xlsx

[Open the file](inputs/Network_refresh_plan_Sept11.xlsx) · Excel workbook, 8 KB

**Sheet: Plan**

| Network Refresh, HQ and Resorts |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Owner: Gary Mejia    Status date: Sept 11, 2026    Predecessors are finish-to-start. \[n\] = days of work for that person over the task. |   |   |   |   |   |   |   |   |
| ID | Task | Duration (working days) | Start | Finish | Predecessors | Resources \[work days\] | % complete | Note |
| 1 | DESIGN AND PROCURE |   |   |   |   |   |   |   |
| 2 | Address plan and segment design | 10 | 2026-07-06 | 2026-07-17 |   | Gary Mejia\[5\]; Minh Hudson\[1\] | 1 | Every device at all three resorts gets a new address. Separate segments for gates, card readers, staff and guest wireless. |
| 3 | Order switches, radios and firewalls | 3 | 2026-07-20 | 2026-07-22 | 2 | Gary Mejia | 1 | PO 44902 |
| 4 | Equipment received | 1 | 2026-09-04 | 2026-09-04 | 3 | Gary Mejia | 1 | All on site at 5600 West |
| 5 | Fiber splice repair, Alder mid-station | 5 | 2026-08-24 | 2026-08-28 |   | Contractor | 1 |   |
| 6 | Stage and configure HQ core and firewall pair | 5 | 2026-09-14 | 2026-09-18 | 4 | Gary Mejia\[3\] | 0.4 |   |
| 7 | HQ failover test and install prep | 4 | 2026-09-21 | 2026-09-24 | 6 | Gary Mejia\[2.5\] | 0 |   |
| 8 | HQ core and firewall cutover | Sat-Sun | 2026-09-26 | 2026-09-27 | 7 | Gary Mejia (weekend) | 0 | CHG-2291, approved Sep 10 |
| 9 | RESORT SITES |   |   |   |   |   |   |   |
| 10 | Pre-configure resort switch kits | 5 | 2026-09-21 | 2026-09-25 | 4 | Field technicians\[5\]; Gary Mejia\[0.5\] | 0 |   |
| 11 | Tanner Ridge: replace switches, change addresses | 4 | 2026-09-28 | 2026-10-01 | 8, 10 | Field technicians\[8\]; Gary Mejia\[2\] | 0 | Midweek nights and days, resort closed |
| 12 | Packsaddle: replace switches, change addresses | 4 | 2026-10-05 | 2026-10-08 | 8, 10 | Field technicians\[8\]; Gary Mejia\[2.5\] | 0 | Mon to Thu, clear of bike park |
| 13 | Alder Basin: replace switches, change addresses | 4 | 2026-10-19 | 2026-10-22 | 8, 10 | Field technicians\[8\]; Gary Mejia\[3\] | 0 | Largest site, 26 lift-line drops, two of them at top terminals. Left to last so the crew has two smaller ones behind it. |
| 14 | Firewall rules for gates and card readers | 3 | 2026-10-12 | 2026-10-14 | 8 | Gary Mejia\[1\]; Minh Hudson\[0.25\] | 0 |   |
| 15 | Publish final address list | 1 | 2026-10-23 | 2026-10-23 | 11, 12, 13 | Gary Mejia | 0 | Site lists can go out as each resort finishes |
| 16 | Wireless survey and tuning, base lodges | 5 | 2026-10-26 | 2026-10-30 | 13 | Gary Mejia\[1\] | 0 |   |
| 17 | CLOSE OUT |   |   |   |   |   |   |   |
| 18 | Remove old switch gear | 5 | 2026-11-02 | 2026-11-06 | 13 | Field technicians\[4\] | 0 |   |
| 19 | Disconnect old circuit to Redwood Road | 1 | 2026-11-12 | 2026-11-12 |   | Gary Mejia\[0.5\] | 0 | Carrier needs 10 business days notice. Timed for the week after the data center move. |
| 20 | As-built drawings and handover | 5 | 2026-11-16 | 2026-11-20 | 15 | Gary Mejia\[1\] | 0 |   |

**Sheet: Notes**

- Replaces every switch and radio at HQ and the resorts. New address plan throughout. Nothing keeps its old address.
- HQ core is approved for Sept 26. I do not want to move that one.
- At each resort I need two field technicians for the four days.
- The old circuit to Redwood Road stays up until I cancel it. Same carrier as the new one.
- Card reader segment is new. Debra has an outside assessor testing it.

## Payroll\_HR\_plan\_v5.xlsx

[Open the file](inputs/Payroll_HR_plan_v5.xlsx) · Excel workbook, 10 KB

**Sheet: Plan**

| Payroll, HR and Time (Halcyon) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Owner: Shirley Salazar    Status date: Sept 14, 2026    Predecessors are finish-to-start. \[n\] = days of work for that person over the task. |   |   |   |   |   |   |   |   |
| ID | Task | Duration (working days) | Start | Finish | Predecessors | Resources \[work days\] | % complete | Note |
| 1 | SET UP |   |   |   |   |   |   |   |
| 2 | Kickoff with Halcyon | 1 | 2026-05-11 | 2026-05-11 |   | Shirley Salazar; Halcyon | 1 |   |
| 3 | Requirements | 20 | 2026-05-18 | 2026-06-12 | 2 | Shirley Salazar; Halcyon | 1 |   |
| 4 | Configure core HR and benefits | 28 | 2026-06-29 | 2026-08-07 | 3 | Halcyon | 1 |   |
| 5 | Configure pay codes and base pay rules | 25 | 2026-08-10 | 2026-09-14 | 4 | Halcyon; Shirley Salazar | 0.9 |   |
| 6 | Configure seasonal pay rules | 10 | 2026-09-21 | 2026-10-02 | 5 | Halcyon; Shirley Salazar | 0 | Lesson pay, tune shop piece rate, split shifts, minors, tip credit for F&amp;B |
| 7 | CONVERSION AND INTERFACES |   |   |   |   |   |   |   |
| 8 | Map and extract employee data from PayTrak | 5 | 2026-09-21 | 2026-09-25 | 4 | Paul Mendoza\[2\] | 0 |   |
| 9 | First full conversion | 4 | 2026-09-28 | 2026-10-01 | 8 | Paul Mendoza\[2\]; Halcyon | 0 | Assigns the new 8-digit worker ID |
| 10 | Bank direct deposit file (IF-024) | 5 | 2026-09-21 | 2026-09-25 | 4 | Matthew Stone\[2\] | 0 |   |
| 11 | Labor posting to Finance (IF-025) | 5 | 2026-09-28 | 2026-10-02 | 10 | Matthew Stone\[2\] | 0 |   |
| 12 | Worker files to directory, registers and gates (IF-021, 022, 023) | 5 | 2026-10-05 | 2026-10-09 | 9 | Matthew Stone\[3.5\] | 0 |   |
| 13 | Benefits carrier files (IF-026) | 3 | 2026-10-12 | 2026-10-14 | 11 | Matthew Stone\[1.5\] | 0 |   |
| 14 | Sign-on setup and role security | 5 | 2026-10-12 | 2026-10-16 | 4 | Minh Hudson\[2\] | 0 |   |
| 15 | TIME CLOCKS |   |   |   |   |   |   |   |
| 16 | Install 48 time clocks at resorts and HQ | 5 | 2026-10-12 | 2026-10-16 | 4 | Halcyon | 0 |   |
| 17 | Clock rules and test punches | 4 | 2026-10-19 | 2026-10-22 | 16 | Halcyon; Shirley Salazar | 0 |   |
| 18 | PARALLEL PAYROLLS |   |   |   |   |   |   |   |
| 19 | Parallel 1, pay period Oct 5 to 18 | 3 | 2026-10-19 | 2026-10-21 | 9, 10, 11 | Shirley Salazar; Paul Mendoza\[0.5\]; Matthew Stone\[0.5\] | 0 |   |
| 20 | Resolve parallel 1 differences | 4 | 2026-10-22 | 2026-10-27 | 19 | Halcyon; Paul Mendoza\[1\]; Matthew Stone\[1\] | 0 |   |
| 21 | Parallel 2, pay period Oct 19 to Nov 1 | 3 | 2026-11-02 | 2026-11-04 | 20 | Shirley Salazar; Paul Mendoza\[0.5\] | 0 |   |
| 22 | Sign off parallel results | 1 | 2026-11-05 | 2026-11-05 | 21 | Shirley Salazar | 0 |   |
| 23 | GO LIVE |   |   |   |   |   |   |   |
| 24 | Train managers on time approval | 8 | 2026-10-23 | 2026-11-03 | 17 | Shirley Salazar | 0 |   |
| 25 | Go/no-go | 1 | 2026-10-30 | 2026-10-30 | 20 | Shirley Salazar | 0 |   |
| 26 | Final conversion with year-to-date balances | Sat-Sun | 2026-10-31 | 2026-11-01 | 25 | Halcyon; Paul Mendoza; Matthew Stone (weekend) | 0 |   |
| 27 | Halcyon live: time clocks and pay period starting Nov 2 | Milestone | 2026-11-02 | 2026-11-02 | 26 |   | 0 | Before the seasonal crew is on payroll |
| 28 | First live payroll, paid Nov 20 | 3 | 2026-11-16 | 2026-11-18 | 27 | Shirley Salazar; Paul Mendoza\[1\]; Matthew Stone\[1\] | 0 |   |
| 29 | Copy PayTrak history to reporting database | 8 | 2026-11-09 | 2026-11-18 | 27 | Paul Mendoza\[2\] | 0 |   |
| 30 | Retire PayTrak and old clock collector | 1 | 2026-11-30 | 2026-11-30 | 28, 29 | Shirley Salazar | 0 | PAYTRAK01, CLOCK01 |
| 31 | Year-end forms and W-2 setup | 10 | 2026-12-07 | 2026-12-18 | 28 | Halcyon; Shirley Salazar | 0 |   |

**Sheet: Payroll calendar**

| Run | Period start | Period end | Processing starts | Processing ends | Regular payday (every other Friday) |
|---|---|---|---|---|---|
| 2026-20 | 2026-09-07 | 2026-09-20 | 2026-09-21 | 2026-09-23 | 2026-09-25 |
| 2026-21 | 2026-09-21 | 2026-10-04 | 2026-10-05 | 2026-10-07 | 2026-10-09 |
| 2026-22 | 2026-10-05 | 2026-10-18 | 2026-10-19 | 2026-10-21 | 2026-10-23 |
| 2026-23 | 2026-10-19 | 2026-11-01 | 2026-11-02 | 2026-11-04 | 2026-11-06 |
| 2026-24 | 2026-11-02 | 2026-11-15 | 2026-11-16 | 2026-11-18 | 2026-11-20 |
| 2026-25 | 2026-11-16 | 2026-11-29 | 2026-11-30 | 2026-12-02 | 2026-12-04 |
| 2026-26 | 2026-11-30 | 2026-12-13 | 2026-12-14 | 2026-12-16 | 2026-12-18 |
| 2027-01 | 2026-12-14 | 2026-12-27 | 2026-12-28 | 2026-12-30 | 2027-01-01 |
| 2027-02 | 2026-12-28 | 2027-01-10 | 2027-01-11 | 2027-01-13 | 2027-01-15 |
| 2027-03 | 2027-01-11 | 2027-01-24 | 2027-01-25 | 2027-01-27 | 2027-01-29 |

**Sheet: Hiring forecast**

| Week of | Seasonal starts | Seasonal on payroll | Total on payroll |   |
|---|---|---|---|---|
| 2026-10-19 | 160 | 160 | 800 | Year-round staff 640. Lift ops 820, ski school 710, F&amp;B 560, rental/retail/tune 390. |
| 2026-10-26 | 240 | 400 | 1040 |   |
| 2026-11-02 | 360 | 760 | 1400 |   |
| 2026-11-09 | 620 | 1380 | 2020 |   |
| 2026-11-16 | 540 | 1920 | 2560 |   |
| 2026-11-23 | 240 | 2160 | 2800 |   |
| 2026-11-30 | 180 | 2340 | 2980 |   |
| 2026-12-07 | 100 | 2440 | 3080 |   |
| 2026-12-14 | 40 | 2480 | 3120 |   |

**Sheet: Notes**

- Replaces PayTrak and the old time clock collector with Halcyon, hosted by the vendor.
- Go-live is the pay period that starts Monday Nov 2. The executive team has been told this date.
- We run two parallel payrolls. Parallel means we pay people from PayTrak as normal and run the same period through Halcyon to compare.
- Payroll is three people. From late October we are also onboarding the seasonal crew.
- Halcyon gives everyone a new 8-digit worker ID. PayTrak numbers are 5 digits. PayTrak numbers will be kept in Halcyon as a reference field.
- New clocks hold punches for 14 days if they lose connection. So do the old ones.
- No PayTrak costs budgeted after December.

## Registers\_POS\_plan.pdf

[Open the file](inputs/Registers_POS_plan.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Alder Fork Mountain Company / Registers plan / rev 2
Page 1
Registers for Food, Retail and Rental (TallyPoint)
Owner: Debra Garcia. Status date: September 11, 2026. Prepared with Canyon Rim POS. All dates 2026. Predecessors are finish-to-start. [n] = days of work for that person over the task.
ID
Task
Days
Start
Finish
Pred.
Resources [work days]
Done
Note
1
PLAN AND PROCURE
2
Contract signed with Canyon Rim POS
1
Mon May 18
Mon May 18
Debra Garcia
100%
3
Order 212 registers and card readers
5
Mon Jun 15
Fri Jun 19
2
Debra Garcia
100%
PO 44760
4
Menu, item and price design
30
Mon Aug 3
Mon Sep 14
2
F&B and retail leads
90%
5
TallyPoint test environment
5
Mon Aug 17
Fri Aug 21
2
Canyon Rim
100%
6
Registers received, 212 of 212
1
Fri Sep 11
Fri Sep 11
3
Debra Garcia
100%
7
BUILD
8
Build TallyPoint production database on
SQLPRD02
3
Mon Oct 5
Wed Oct 7
5
Paul Mendoza[1]
0%
9
Load items, prices and opening stock
5
Thu Oct 8
Wed Oct 14
4, 8
Canyon Rim; Paul Mendoza[1]
0%
10
Pass lookup and charge-to-pass (IF-017)
8
Mon Sep 28
Wed Oct 7
5
Matthew Stone[2]
0%
Written to the Liftline 7 service; will not
talk to Liftline 5
11
Daily sales posting to Finance (IF-018)
5
Thu Oct 8
Wed Oct 14
10
Matthew Stone[1]
0%
12
Cashier number and sign-on load (IF-022)
3
Mon Oct 12
Wed Oct 14
10
Matthew Stone[1]
0%
Uses the worker file from the new HR
system
13
INSTALL
14
Card network segmentation test, outside
assessor
2
Wed Oct 14
Thu Oct 15
Assessor; Minh Hudson[1]
0%
One visit covers all three resorts.
Report due same week.
15
Install registers, Packsaddle (84)
3
Mon Oct 19
Wed Oct 21
6
Canyon Rim install crew
0%
16
Install registers, Alder Basin (76)
3
Thu Oct 22
Mon Oct 26
15
Canyon Rim install crew
0%
17
Install registers, Tanner Ridge (52)
2
Tue Oct 27
Wed Oct 28
16
Canyon Rim install crew
0%
18
TEST AND TRAIN
19
User acceptance test
8
Thu Oct 15
Mon Oct 26
9, 11,
12
F&B and retail leads; Paul
Mendoza[0.5]; Matthew Stone[1.5]
0%
In head office test kitchen, production
servers
20
Fix and retest
2
Tue Oct 27
Wed Oct 28
19
Canyon Rim
0%
21
Cutover rehearsal
1
Thu Oct 29
Thu Oct 29
20
Canyon Rim; Paul Mendoza[1];
Matthew Stone[0.5]
0%
22
Go/no-go
1
Fri Oct 30
Fri Oct 30
17, 21
Debra Garcia
0%
23
Train F&B and retail managers
4
Tue Oct 27
Fri Oct 30
19
Canyon Rim
0%
24
Train cashiers
9
Mon Nov 9
Thu Nov 19
23
Debra Garcia
0%
Seasonal staff, as they arrive
25
GO LIVE
26
Production cutover, all resorts
Sat-Sun
Sat Oct 31
Sun Nov 1
22
Canyon Rim; Paul Mendoza;
Matthew Stone (weekend)
0%
RestPro registers stay boxed on site
until January

--- page 2 of 2 ---
Alder Fork Mountain Company / Registers plan / rev 2
Page 2
ID
Task
Days
Start
Finish
Pred.
Resources [work days]
Done
Note
27
Early-life support
10
Mon Nov 2
Fri Nov 13
26
Canyon Rim; Paul Mendoza[1.5];
Matthew Stone[1.5]
0%
28
Retire RestPro servers
1
Mon Nov 16
Mon Nov 16
27
Debra Garcia
0%
RPRO01, RPRO02
29
Close project
3
Mon Dec 7
Wed Dec 9
28
Debra Garcia
0%
Notes
- 212 registers: Packsaddle 84, Alder Basin 76, Tanner Ridge 52. They need the new card reader segment at each resort to work.
- All three resorts change over on one weekend, because Finance wants one set of sales books from November.
- Charge-to-pass was about 22% of food sales last season. We do not want to open without it.
- The assessor tests that card readers cannot be reached from the staff, guest or gate networks. Our bank wants the report before the first live card sale.
- RestPro still works. It is slow and cannot take mobile wallets, but we could run it.
```

## Resort\_operations\_calendar.pdf

[Open the file](inputs/Resort_operations_calendar.pdf) · PDF, 4 KB

```
Alder Fork Mountain Company / Mountain Operations
Page 1
Resort operations calendar, fall and early winter 2026-27
Mountain Operations. Issued September 8, 2026.
When
Where
What
Through Sun Oct 11
Packsaddle
Bike park and scenic lift open Friday to Sunday. Last day Oct 11.
Fri Oct 9, 06:00 to Tue Oct 13, 05:00
All
COMMERCIAL BLACKOUT. Season pass price goes up at midnight
Monday Oct 12. Last year 31% of passes sold in these four days.
Sat Oct 17
Tanner Ridge
Volunteer trail day, base area only
Mon Oct 19
All
Seasonal onboarding opens at HQ and Packsaddle. Runs daily through
mid-November.
Sun Nov 1
All
Snowmaking starts, temperature permitting
Sun Nov 1, 02:00
All
Clocks go back one hour
Mon Nov 9 to Wed Nov 18
All
Lift, ski school, food and rental training on the mountain
Sat Nov 14
Alder Basin
Passholder preview evening, base lodge only, no lifts
Fri Nov 20
Alder Basin, Packsaddle
OPENING DAY
Thu Nov 26 to Sun Nov 29
Alder Basin, Packsaddle
Thanksgiving weekend
Fri Dec 4
Tanner Ridge
OPENING DAY
Sat Dec 19 to Sun Jan 3
All
Holiday peak. 34% of season revenue last year.
Sat Jan 16 to Mon Jan 18
All
Martin Luther King weekend
Upper mountain road, Alder Basin
The road serves the top terminals and the loading areas of Cirque and Ridge lifts. The gate at the 8,900 ft switchback is locked at the first lasting
snow and stays locked until May. After that the only way up is on foot or by snowcat, and the cats do not carry freight until there is a groomed base,
normally early December.
Year
Road locked for the season
2019
Oct 21
2020
Oct 24
2021
Oct 12
2022
Oct 22
2023
Oct 26
2024
Oct 17
2025
Oct 13
Packsaddle and Tanner Ridge lifts can all be reached by plowed road in any month.
```

## Sign-On\_plan\_Sept.xlsx

[Open the file](inputs/Sign-On_plan_Sept.xlsx) · Excel workbook, 8 KB

**Sheet: Plan**

| Single Sign-On and Directory |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Owner: Minh Hudson    Status date: Sept 11, 2026    Predecessors are finish-to-start. \[n\] = days of work for that person over the task. |   |   |   |   |   |   |   |   |
| ID | Task | Duration (working days) | Start | Finish | Predecessors | Resources \[work days\] | % complete | Note |
| 1 | DESIGN AND PILOT |   |   |   |   |   |   |   |
| 2 | Design new directory and sign-on rules | 15 | 2026-06-22 | 2026-07-13 |   | Minh Hudson\[8\] | 1 |   |
| 3 | Set up new tenant | 5 | 2026-07-20 | 2026-07-27 | 2 | Minh Hudson\[3\] | 1 |   |
| 4 | Copy HQ directory to new tenant | 5 | 2026-08-10 | 2026-08-14 | 3 | Minh Hudson\[2\] | 1 |   |
| 5 | Pilot 1, IT department | 10 | 2026-08-28 | 2026-09-11 | 4 | Minh Hudson\[2\] | 1 | No lockouts after day 2 |
| 6 | MIGRATION |   |   |   |   |   |   |   |
| 7 | Pilot 2, 60 users across all sites | 5 | 2026-09-28 | 2026-10-02 | 5 | Minh Hudson\[1.5\] | 0 |   |
| 8 | Fix pilot 2 findings | 3 | 2026-10-05 | 2026-10-07 | 7 | Minh Hudson\[1\] | 0 |   |
| 9 | Reconnect 11 applications to new sign-on | 8 | 2026-09-28 | 2026-10-07 | 5 | Matthew Stone\[1.5\]; Minh Hudson\[1\] | 0 |   |
| 10 | MFA enrollment, 640 year-round staff | 10 | 2026-10-05 | 2026-10-16 | 5 | Help desk; Minh Hudson\[1.5\] | 0 | Enrollment page has been up since Aug 31; people can enroll before their account moves |
| 11 | Tanner Ridge account clean-up | 5 | 2026-10-05 | 2026-10-09 | 5 | Minh Hudson\[1\] | 0 | 412 stale accounts from the 2024 acquisition |
| 12 | Connect new-hire feed from Halcyon (IF-021) | 4 | 2026-10-12 | 2026-10-15 |   | Minh Hudson\[1\] | 0 | Replaces IF-003 |
| 13 | Go/no-go | 1 | 2026-10-22 | 2026-10-22 | 8, 9, 10, 11 | Minh Hudson | 0 |   |
| 14 | Directory and sign-on cutover | Sat-Sun | 2026-10-24 | 2026-10-25 | 13 | Minh Hudson; Help desk (weekend) | 0 | Everyone gets a new user name and MFA from Monday |
| 15 | Stabilize | 5 | 2026-10-26 | 2026-10-30 | 14 | Minh Hudson\[1.5\]; Help desk | 0 |   |
| 16 | MFA evidence pack for insurer | 2 | 2026-10-29 | 2026-10-30 | 14 | Minh Hudson\[0.5\] | 0 | Policy renews Nov 1 |
| 17 | SEASONAL STAFF AND CLOSE OUT |   |   |   |   |   |   |   |
| 18 | Create seasonal accounts as people are hired | 23 | 2026-10-19 | 2026-11-18 |   | Help desk | 0 | About 2,480 accounts |
| 19 | Switch off old HQ and Tanner Ridge directories | 3 | 2026-11-09 | 2026-11-11 | 15 | Minh Hudson\[1\] | 0 | Anything still writing to them will fail from cutover; this is only the hardware |
| 20 | Close project | 3 | 2026-11-16 | 2026-11-18 | 19 | Minh Hudson\[0.5\] | 0 |   |

**Sheet: Notes**

- Moves HQ and Tanner Ridge (acquired 2024) into one directory with one user name and MFA for every account.
- User names change from first-initial-last to first.last. Old names stop working at cutover.
- Our cyber insurance renewal asks for MFA on every account.
- New-hire accounts are created from a nightly file. Today that is PayTrak, after cutover it is Halcyon.
- Seasonal staff get an account on their first day; registers, gates and the staff app all need it. A help desk reset takes about 12 minutes.
- I am at a conference Oct 20 to 22.

## Team\_availability\_Fall\_2026.xlsx

[Open the file](inputs/Team_availability_Fall_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Project days by week**

| Days available for project work, by week |   |   |   |   |   |
|---|---|---|---|---|---|
| Already net of support, on-call, meetings, holidays and booked time off. Checked with each person Sept 10. |   |   |   |   |   |
| Week of | Paul Mendoza | Matthew Stone | Gary Mejia | Minh Hudson | Field technicians (2) |
| 2026-09-21 | 3.5 | 4 | 4 | 3.5 | 10 |
| 2026-09-28 | 3.5 | 4 | 4 | 3.5 | 10 |
| 2026-10-05 | 2 | 4 | 4 | 3.5 | 10 |
| 2026-10-12 | 3.5 | 3.2 | 4 | 3.5 | 10 |
| 2026-10-19 | 3.5 | 4 | 4 | 2 | 10 |
| 2026-10-26 | 3.5 | 4 | 4 | 3.5 | 10 |
| 2026-11-02 | 3.5 | 4 | 4 | 3.5 | 10 |
| 2026-11-09 | 3.5 | 4 | 4 | 3.5 | 10 |
| 2026-11-16 | 3.5 | 4 | 4 | 3.5 | 10 |
| 2026-11-23 | 2.1 | 2.4 | 2.4 | 2.1 | 6 |
| 2026-11-30 | 3.5 | 4 | 4 | 3.5 | 10 |
| 2026-12-07 | 3.5 | 4 | 4 | 3.5 | 10 |
| 2026-12-14 | 3.5 | 4 | 4 | 3.5 | 10 |
| 2026-12-21 | 1.4 | 1.6 | 1.6 | 1.4 | 4 |
| 2026-12-28 | 1.4 | 1.6 | 1.6 | 1.4 | 4 |
| 2027-01-04 | 3.5 | 4 | 4 | 3.5 | 10 |
| 2027-01-11 | 3.5 | 4 | 4 | 3.5 | 10 |
| 2027-01-18 | 3.5 | 4 | 4 | 3.5 | 10 |

**Sheet: Roles and time off**

| Person | Role | Backup | Booked time off and notes |
|---|---|---|---|
| Paul Mendoza | Database administrator | None. Contract cover lapsed in June. | Off Oct 8 and 9 |
| Matthew Stone | Integration developer | None for the interface engine | Off Oct 16 |
| Gary Mejia | Network and infrastructure lead | Field technicians for hands-on work only | Also owns the network and data center plans |
| Minh Hudson | Security and identity lead | Help desk lead for resets only | Conference Oct 20 to 22 |
| Field technicians (2) | Cabling, hardware, installs |   | Both are needed for gate and switch work, as it is two-person lifting. Full time on projects through December. |

**Sheet: Ground rules**

- Weekend cutover work is on top of the weekday figures. Anyone who works a cutover weekend gets one day back the following week, so take one day off that week's figure.
- Nobody works more than two cutover weekends in a row. Agreed with HR after last fall.
- Work can be spread unevenly inside a task, but the total days do not shrink.
- Vendor people do not count here. They cannot stand in for our staff on production systems.

## Vendor\_terms\_summary.docx

[Open the file](inputs/Vendor_terms_summary.docx) · Word document, 37 KB

#### Vendor terms that affect dates

Pulled from the signed contracts for the six fall projects. Section numbers are from each contract.

##### Redwood Road Colocation (current data center)

- Monthly charge \$21,500. Term ends November 30, 2026 (s. 2.1).

- We may extend once, for 90 days, at 115% of the monthly charge. Written notice must reach them at least 60 days before the term ends. The 90 days are payable in full (s. 2.4).

- If equipment is still there after the term with no extension: 200% of the monthly charge for each month or part of a month. They may cut power on 10 days' written notice (s. 9.2).

##### Traverse Point Data Center (new)

- Monthly charge \$17,900 from October 1, 2026, whether or not we have moved in (s. 3).

##### Summit Rigging and Transport (data center movers)

- Booked for November 7 and 8. Fee \$28,600. Date can be changed without charge on 15 calendar days' notice before the new date, subject to the crew being free. As of September 8 they had every October weekend open except October 24.

- Shorter notice adds 50% of the fee.

##### PayTrak (current payroll)

- Support ends December 31, 2026. One extension is offered, January 1 to March 31, 2027, for \$41,000. It must be ordered by November 30. Nothing is offered after that.

- Tax tables and the year-end form release go only to customers on support. The 2026 year-end release ships in the second week of January.

- Moving PayTrak to a new location or address needs a new license key: \$1,800 and 10 business days' notice.

##### Halcyon (new payroll and HR)

- Subscription \$14,800 a month from November 1, 2026, live or not.

- Go-live can be moved once without charge if we tell them in writing at least 30 days before the planned date. Later than that the charge is \$22,500. The new date must be no later than March 31, 2027.

##### Canyon Rim POS (registers)

- Install crew dates can be changed on 10 business days' notice before the first booked day (October 19). Otherwise \$6,400.

- RestPro, the system being replaced, is on support until June 30, 2027.

##### Card network assessor

- Booked October 14 and 15. Can be rebooked without charge on 21 calendar days' notice. Otherwise \$2,500. Open dates given to Debra: October 28 and 29, November 4 and 5.

##### Cyber insurance

- Policy renews November 1, 2026. Cover for ransomware depends on MFA being on for every staff, administrator and remote access account on that date.

##### Carrier (circuits)

- Committed handover at Traverse Point is October 6. A missed date gives us a credit of one month's charge, \$1,150. No other remedy.

## guest\_conversion\_trial\_log.csv

[Open the file](inputs/guest_conversion_trial_log.csv) · CSV table, 6 KB

| trial | batch | source\_file | current\_pass\_rows | lapsed\_rows | total\_rows | start | end | rejects | status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1-001 | ll5\_guest\_0812\_s25.dat | 4971 | 0 | 4971 | 2026-08-12 08:02:11 | 2026-08-12 08:14:50 | 0 | OK |
| 1 | 1-002 | ll5\_guest\_0812\_s25.dat | 5160 | 0 | 5160 | 2026-08-12 08:14:50 | 2026-08-12 08:28:25 | 1 | OK |
| 1 | 1-003 | ll5\_guest\_0812\_s25.dat | 4648 | 0 | 4648 | 2026-08-12 08:28:25 | 2026-08-12 08:40:36 | 2 | OK |
| 1 | 1-004 | ll5\_guest\_0812\_s25.dat | 4911 | 0 | 4911 | 2026-08-12 08:40:36 | 2026-08-12 08:53:08 | 0 | OK |
| 1 | 1-005 | ll5\_guest\_0812\_s25.dat | 4310 | 488 | 4798 | 2026-08-12 08:53:08 | 2026-08-12 09:05:47 | 0 | OK |
| 1 | 1-006 | ll5\_guest\_0812\_s25.dat | 0 | 4844 | 4844 | 2026-08-12 09:05:47 | 2026-08-12 09:18:00 | 0 | OK |
| 1 | 1-007 | ll5\_guest\_0812\_s25.dat | 0 | 4909 | 4909 | 2026-08-12 09:18:00 | 2026-08-12 09:30:19 | 1 | OK |
| 1 | 1-008 | ll5\_guest\_0812\_s25.dat | 0 | 4728 | 4728 | 2026-08-12 09:30:19 | 2026-08-12 09:42:17 | 0 | OK |
| 1 | 1-009 | ll5\_guest\_0812\_s25.dat | 0 | 4844 | 4844 | 2026-08-12 09:42:17 | 2026-08-12 09:54:30 | 0 | OK |
| 1 | 1-010 | ll5\_guest\_0812\_s25.dat | 0 | 4696 | 4696 | 2026-08-12 09:54:30 | 2026-08-12 10:06:27 | 0 | OK |
| 1 | 1-011 | ll5\_guest\_0812\_s25.dat | 0 | 4838 | 4838 | 2026-08-12 10:06:27 | 2026-08-12 10:18:33 | 0 | OK |
| 1 | 1-012 | ll5\_guest\_0812\_s25.dat | 0 | 5156 | 5156 | 2026-08-12 10:18:33 | 2026-08-12 10:31:36 | 2 | OK |
| 1 | 1-013 | ll5\_guest\_0812\_s25.dat | 0 | 4664 | 4664 | 2026-08-12 10:31:36 | 2026-08-12 10:43:32 | 1 | OK |
| 1 | 1-014 | ll5\_guest\_0812\_s25.dat | 0 | 5014 | 5014 | 2026-08-12 10:43:32 | 2026-08-12 10:56:13 | 0 | OK |
| 1 | 1-015 | ll5\_guest\_0812\_s25.dat | 0 | 5108 | 5108 | 2026-08-12 10:56:13 | 2026-08-12 11:09:04 | 0 | OK |
| 1 | 1-016 | ll5\_guest\_0812\_s25.dat | 0 | 4773 | 4773 | 2026-08-12 11:09:04 | 2026-08-12 11:21:03 | 3 | OK |
| 1 | 1-017 | ll5\_guest\_0812\_s25.dat | 0 | 4997 | 4997 | 2026-08-12 11:21:03 | 2026-08-12 11:33:50 | 1 | OK |
| 1 | 1-018 | ll5\_guest\_0812\_s25.dat | 0 | 4810 | 4810 | 2026-08-12 11:33:50 | 2026-08-12 11:45:59 | 1 | OK |
| 1 | 1-019 | ll5\_guest\_0812\_s25.dat | 0 | 4677 | 4677 | 2026-08-12 11:45:59 | 2026-08-12 11:58:07 | 0 | OK |
| 1 | 1-020 | ll5\_guest\_0812\_s25.dat | 0 | 4996 | 4996 | 2026-08-12 11:58:07 | 2026-08-12 12:10:33 | 0 | OK |
| 1 | 1-021 | ll5\_guest\_0812\_s25.dat | 0 | 4671 | 4671 | 2026-08-12 12:10:33 | 2026-08-12 12:22:19 | 1 | OK |
| 1 | 1-022 | ll5\_guest\_0812\_s25.dat | 0 | 5537 | 5537 | 2026-08-12 12:22:19 | 2026-08-12 12:38:12 | 1 | OK |
| 2 | 2-001 | ll5\_guest\_0909\_s50.dat | 4889 | 0 | 4889 | 2026-09-09 07:31:40 | 2026-09-09 07:44:39 | 1 | OK |
| 2 | 2-002 | ll5\_guest\_0909\_s50.dat | 4916 | 0 | 4916 | 2026-09-09 07:44:39 | 2026-09-09 07:57:30 | 1 | OK |
| 2 | 2-003 | ll5\_guest\_0909\_s50.dat | 4785 | 0 | 4785 | 2026-09-09 07:57:30 | 2026-09-09 08:10:19 | 0 | OK |
| 2 | 2-004 | ll5\_guest\_0909\_s50.dat | 4694 | 0 | 4694 | 2026-09-09 08:10:19 | 2026-09-09 08:22:59 | 2 | OK |
| 2 | 2-005 | ll5\_guest\_0909\_s50.dat | 5151 | 0 | 5151 | 2026-09-09 08:22:59 | 2026-09-09 08:36:28 | 1 | OK |
| 2 | 2-006 | ll5\_guest\_0909\_s50.dat | 5118 | 0 | 5118 | 2026-09-09 08:36:28 | 2026-09-09 08:49:54 | 0 | OK |
| 2 | 2-007 | ll5\_guest\_0909\_s50.dat | 4884 | 0 | 4884 | 2026-09-09 08:49:54 | 2026-09-09 09:02:52 | 3 | OK |
| 2 | 2-008 | ll5\_guest\_0909\_s50.dat | 4771 | 0 | 4771 | 2026-09-09 09:02:52 | 2026-09-09 09:15:10 | 1 | OK |
| 2 | 2-009 | ll5\_guest\_0909\_s50.dat | 4733 | 0 | 4733 | 2026-09-09 09:15:10 | 2026-09-09 09:27:41 | 3 | OK |
| 2 | 2-010 | ll5\_guest\_0909\_s50.dat | 4059 | 797 | 4856 | 2026-09-09 09:27:41 | 2026-09-09 09:40:43 | 2 | OK |
| 2 | 2-011 | ll5\_guest\_0909\_s50.dat | 0 | 5091 | 5091 | 2026-09-09 09:40:43 | 2026-09-09 09:54:06 | 3 | OK |
| 2 | 2-012 | ll5\_guest\_0909\_s50.dat | 0 | 4925 | 4925 | 2026-09-09 09:54:06 | 2026-09-09 10:07:15 | 3 | OK |
| 2 | 2-013 | ll5\_guest\_0909\_s50.dat | 0 | 5118 | 5118 | 2026-09-09 10:07:15 | 2026-09-09 10:20:29 | 0 | OK |
| 2 | 2-014 | ll5\_guest\_0909\_s50.dat | 0 | 5075 | 5075 | 2026-09-09 10:20:29 | 2026-09-09 10:33:33 | 0 | OK |
| 2 | 2-015 | ll5\_guest\_0909\_s50.dat | 0 | 4904 | 4904 | 2026-09-09 10:33:33 | 2026-09-09 10:46:33 | 3 | OK |
| 2 | 2-016 | ll5\_guest\_0909\_s50.dat | 0 | 4959 | 4959 | 2026-09-09 10:46:33 | 2026-09-09 10:59:28 | 0 | OK |
| 2 | 2-017 | ll5\_guest\_0909\_s50.dat | 0 | 5024 | 5024 | 2026-09-09 10:59:28 | 2026-09-09 11:12:30 | 3 | OK |
| 2 | 2-018 | ll5\_guest\_0909\_s50.dat | 0 | 4966 | 4966 | 2026-09-09 11:12:30 | 2026-09-09 11:25:50 | 1 | OK |
| 2 | 2-019 | ll5\_guest\_0909\_s50.dat | 0 | 5137 | 5137 | 2026-09-09 11:25:50 | 2026-09-09 11:39:08 | 3 | OK |
| 2 | 2-020 | ll5\_guest\_0909\_s50.dat | 0 | 5144 | 5144 | 2026-09-09 11:39:08 | 2026-09-09 11:53:04 | 0 | OK |
| 2 | 2-021 | ll5\_guest\_0909\_s50.dat | 0 | 4646 | 4646 | 2026-09-09 11:53:04 | 2026-09-09 12:05:05 | 0 | OK |
| 2 | 2-022 | ll5\_guest\_0909\_s50.dat | 0 | 5057 | 5057 | 2026-09-09 12:05:05 | 2026-09-09 12:18:35 | 0 | OK |
| 2 | 2-023 | ll5\_guest\_0909\_s50.dat | 0 | 4861 | 4861 | 2026-09-09 12:18:35 | 2026-09-09 12:31:48 | 3 | OK |
| 2 | 2-024 | ll5\_guest\_0909\_s50.dat | 0 | 5104 | 5104 | 2026-09-09 12:31:48 | 2026-09-09 12:45:18 | 0 | OK |
| 2 | 2-025 | ll5\_guest\_0909\_s50.dat | 0 | 4950 | 4950 | 2026-09-09 12:45:18 | 2026-09-09 12:58:03 | 2 | OK |
| 2 | 2-026 | ll5\_guest\_0909\_s50.dat | 0 | 5153 | 5153 | 2026-09-09 12:58:03 | 2026-09-09 13:11:22 | 1 | OK |
| 2 | 2-027 | ll5\_guest\_0909\_s50.dat | 0 | 4937 | 4937 | 2026-09-09 13:11:22 | 2026-09-09 13:24:43 | 1 | OK |
| 2 | 2-028 | ll5\_guest\_0909\_s50.dat | 0 | 4653 | 4653 | 2026-09-09 13:24:43 | 2026-09-09 13:37:04 | 1 | OK |
| 2 | 2-029 | ll5\_guest\_0909\_s50.dat | 0 | 4691 | 4691 | 2026-09-09 13:37:04 | 2026-09-09 13:49:42 | 0 | OK |
| 2 | 2-030 | ll5\_guest\_0909\_s50.dat | 0 | 5072 | 5072 | 2026-09-09 13:49:42 | 2026-09-09 14:03:17 | 1 | OK |
| 2 | 2-031 | ll5\_guest\_0909\_s50.dat | 0 | 5075 | 5075 | 2026-09-09 14:03:17 | 2026-09-09 14:17:06 | 0 | OK |
| 2 | 2-032 | ll5\_guest\_0909\_s50.dat | 0 | 4705 | 4705 | 2026-09-09 14:17:06 | 2026-09-09 14:29:50 | 3 | OK |
| 2 | 2-033 | ll5\_guest\_0909\_s50.dat | 0 | 4970 | 4970 | 2026-09-09 14:29:50 | 2026-09-09 14:42:49 | 0 | OK |
| 2 | 2-034 | ll5\_guest\_0909\_s50.dat | 0 | 4894 | 4894 | 2026-09-09 14:42:49 | 2026-09-09 14:55:25 | 1 | OK |
| 2 | 2-035 | ll5\_guest\_0909\_s50.dat | 0 | 4989 | 4989 | 2026-09-09 14:55:25 | 2026-09-09 15:08:31 | 1 | OK |
| 2 | 2-036 | ll5\_guest\_0909\_s50.dat | 0 | 4795 | 4795 | 2026-09-09 15:08:31 | 2026-09-09 15:21:24 | 0 | OK |
| 2 | 2-037 | ll5\_guest\_0909\_s50.dat | 0 | 5097 | 5097 | 2026-09-09 15:21:24 | 2026-09-09 15:34:56 | 0 | OK |

… (7 more rows in the original file)
