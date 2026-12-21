# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BIA\_2026\_approved.xlsx

[Open the file](inputs/BIA_2026_approved.xlsx) · Excel workbook, 10 KB

**Sheet: Business systems**

| Business impact analysis 2026 - approved objectives |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BIA-2026 final. Approved by the Executive Risk Committee, 18 June 2026. Objectives are not open for change before June 2027. |   |   |   |   |   |   |   |   |   |   |   |
| ID | System | Business owner | Tier | Rank in tier | RTO | RPO | Peak periods | Effect of loss | Manual workaround | Workaround good for (hours) | Owner's first check on release |
| INT-01 | Integration broker | Director, Enterprise Applications | 1 | 1 | 4 h | 15 min | Constant | Nothing moves between point of sale, warehouse and ERP | None | 0 | Test message passes POS to WMS and is acknowledged |
| PAY-01 | Payment gateway and token vault | VP Treasury | 1 | 2 | 4 h | 15 min | Lunch 11:00-14:00, dinner 17:00-20:30 | Restaurants cannot authorize cards | Terminals store and forward, card present only, up to \$75 a ticket | 4 | One live authorization and void from restaurant 014, then settlement queue count |
| POS-01 | Point of sale enterprise (menu, price, sales polling) | SVP Restaurant Operations | 1 | 3 | 4 h | 15 min | Nightly polling 00:30-03:30 | No menu or price changes; sales not collected | Restaurant registers run on their own; sales kept in store 7 days | 12 | Poll restaurants 014, 088 and 152; totals agree with register Z reports |
| WMS-01 | Warehouse management, Selma DC | VP Supply Chain | 1 | 4 | 4 h | 15 min | Picking 18:00-02:00, receiving Sunday 20:00-24:00 | Selma DC cannot pick; 187 restaurants on 3 deliveries a week | Pick from last printed wave only | 5 | Release one wave and print labels on dock 6 |
| ORD-01 | Online and drive-thru order hub | VP Digital | 1 | 5 | 4 h | 15 min | Dinner 17:00-20:30 | App, web and kiosk orders stop; about 22% of sales | Turn off app ordering, show message | 4 | Place and cancel one app order at restaurant 014 |
| SUP-01 | Restaurant ordering and replenishment | VP Supply Chain | 2 | 1 | 8 h | 1 h | Order cut-off 15:00 daily | Restaurants cannot place tomorrow's orders | Repeat last like-day order | 24 | Open order count by delivery route matches 15:00 cut-off report |
| MES-01 | Commissary production and batch records | Plant Manager, Schertz Commissary | 2 | 2 | 8 h | 1 h | Batching 03:00-15:00 | Batch instructions and lot records unavailable | Printed batch sheets, lot numbers by hand | 12 | Open batches and last lot number agree with floor sheets |
| ERP-01 | ERP finance and purchasing | VP Controller | 2 | 3 | 8 h | 1 h | Days 1-4 of month | No purchasing, receiving to ledger or payables | Emergency purchase order book | 24 | Trial balance total agrees with last nightly report |
| TMS-01 | Delivery routing | Director, Transportation | 2 | 4 | 8 h | 1 h | Route build 16:00-18:00 | Routes not built | Standing routes by day of week | 24 | Build route 12 and print manifest |
| FSM-01 | Food safety and cold-chain monitoring | Director, Food Safety | 2 | 5 | 8 h | 1 h | Constant | Cooler and truck temperatures not recorded centrally | Paper temperature log every 2 hours | 24 | Live readings from Selma freezer 2 and 5 restaurants |
| TLA-01 | Time, attendance and crew scheduling | VP Human Resources | 2 | 6 | 8 h | 1 h | Shift changes; payroll cut Monday 12:00 | Clocks hold punches; managers cannot edit schedules | Clocks hold 72 hours of punches | 48 | Punches collected from 3 restaurants and Selma DC |
| GFT-01 | Gift card and loyalty | VP Marketing | 2 | 7 | 8 h | 1 h | Dinner; December | Gift cards and points not redeemable | Managers may honor cards up to \$25, recorded on log | 12 | Balance inquiry and \$1 redeem and reverse on test card |
| EDI-01 | Supplier EDI gateway | VP Supply Chain | 2 | 8 | 8 h | 1 h | 05:00-09:00 | Supplier orders and invoices stop | Email or telephone top 20 suppliers | 24 | Acknowledgment received from one supplier |
| PYR-01 | Payroll | VP Human Resources | 3 | 1 | 48 h | 36 h | Alternate Tuesdays 10:00-16:00 | 9,600 employees not paid on time | Bank re-runs previous net pay file | 72 | Employee count and year-to-date gross agree with last register |
| FIL-01 | File services (department and home shares) | Director, IT Infrastructure | 3 | 2 | 48 h | 36 h | Business hours | Departments without shared files | None of substance | 0 | Open 1 file in each of Finance, Legal and HR shares |
| DOC-01 | Intranet and document management | VP General Counsel | 3 | 3 | 48 h | 36 h | Business hours | Policies, leases and contracts unavailable | Lease binder in Legal | 72 | Search and open one lease and one policy |
| RPT-01 | Financial consolidation and reporting | VP Controller | 3 | 4 | 48 h | 36 h | Days 3-6 of month | Consolidation and covenant reports late | Spreadsheet consolidation | 96 | Prior month consolidated revenue agrees with issued statements |
| QAS-01 | Supplier quality and guest complaints | Director, Food Safety | 3 | 5 | 48 h | 36 h | Business hours | Complaint and supplier hold tracking stops | Shared mailbox and log | 72 | Open holds list agrees with last daily email |
| FMW-01 | Facilities maintenance work orders | Director, Facilities | 3 | 6 | 48 h | 36 h | Summer, HVAC calls | Repair calls not dispatched | Telephone vendor direct | 72 | Create and close one work order |
| BIW-01 | Data warehouse and sales reporting | VP Finance Planning | 3 | 7 | 48 h | 36 h | Monday 06:00-10:00 | No sales dashboards | Use POS enterprise reports | 120 | Prior day sales by region agree with POS enterprise |
| LRN-01 | Crew training (learning management) | VP Human Resources | 4 | 1 | 10 business days | 14 days | New-hire classes | Training records not updated | Paper sign-off | 336 | - |
| DEV-01 | Development and test | Director, Enterprise Applications | 4 | 2 | 10 business days | 14 days | Business hours | Project work stops | None needed | 336 | - |
| CAM-01 | Restaurant camera archive | Director, Loss Prevention | 4 | 3 | 10 business days | 14 days | None | Archive search unavailable; store recorders keep 30 days | Store recorders | 720 | - |
| CRA-01 | Guest line call recording archive | Director, Guest Relations | 4 | 4 | 10 business days | 14 days | None | Old call recordings unavailable | None needed | 720 | - |
| Rank in tier is the order the business wants within a tier where system dependencies leave a choice. |   |   |   |   |   |   |   |   |   |   |   |
| Foundation services (network, storage, identity, virtual platform, security, databases) have no objective of their own. They come up in time for the systems that need them. |   |   |   |   |   |   |   |   |   |   |   |
| Email, HR core and collaboration are vendor-hosted and are not recovered by IT. Sign-in to them needs IDN-02. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Business calendar**

| Business calendar for planned cutovers |   |   |
|---|---|---|
| From the May 2026 owner interviews |   |   |
| Period | What is happening | Planned cutover allowed |
| Tuesday 00:30-04:30 | Restaurants closed, Selma DC and commissary idle, polling moved to 04:30 | Yes - standing window |
| Wednesday to Monday 00:30-04:30 | DC picking to 02:00, commissary batching from 03:00 | No |
| Sunday 20:00-24:00 | Heavy receiving at Selma DC | No |
| Days 1-4 of each month | Month-end close | No, including Tuesdays |
| Alternate Tuesdays from 10:00 | Payroll run | Overnight window may be used; systems must be back by 08:00 |

## DFW2\_site\_sheet.pdf

[Open the file](inputs/DFW2_site_sheet.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
DFW2 site sheet   |   Issue 2, 1 July 2026   |   Restricted
Page 1
DFW2 recovery site sheet
Hondo Creek Restaurants, Inc. Cage 14, Trinity Mills Colocation, 2210 Trinity Mills Road, Carrollton, TX. In service
since 13 April 2026. Keeper: Kai Garcia, Systems Lead.
Capacity
Item
Installed
Planning limit
Hosts
6 hosts, each 64 physical cores and 768 GB
memory
Plan on 5 hosts
Processor
384 physical cores
No more than 4 vCPU to a physical core
Memory
4,608 GB
Take 8% off for the hypervisor. No
overcommit
Primary array
120 TB usable
No more than 85% full. Figures in the
inventory count both replicated and
restored systems once
Backup
repository
420 TB usable, separate from the array
Holds the nightly and weekly copies; 61%
used
Power and
cooling
Two 208 V feeds, generator with 48 h fuel
Cage load at full recovery 71% of contract
Links and data movement
Item
Detail
SAT1-DFW2 link
10 Gbps. Sustained copy rate either way 6.0 Gbps, which is 2.7 TB
an hour
Restore from repository
One restore at a time, 1.5 TB an hour (May 2026)
Daily change, all systems brought up at
DFW2
2.1 TB a day
Return copy after a temporary outage
SAT1 array intact: changed data only
Return copy after loss of the SAT1 array
Everything brought up at DFW2 is copied back in full
Cutover back to SAT1
Systems down 3 h 10 min, measured 16 May 2026, end of exercise
Network segments
Segment
Range
Use
Management
10.64.4.0/24
Hosts, array, vault. Reached only through the vault
Identity and security
10.64.8.0/24
Domain controllers, sign-in, log collectors
Databases
10.64.12.0/23
SQL Server cluster, Oracle standby
Card data
10.64.20.0/25
Payment gateway only. Own firewall zone, no route from user
segments
Applications
10.64.24.0/21
All other business systems
Remote access
10.64.40.0/23
Staff and supplier sessions, multi-factor at all times

--- page 2 of 2 ---
DFW2 site sheet   |   Issue 2, 1 July 2026   |   Restricted
Page 2
Access and custody
• Nobody has to travel for the recovery itself. All tasks can be done remotely; Trinity Mills remote hands cover
anything physical.
• Cage access list: Brian Ivanova, Kai Garcia, Sven Foster, Frank Wong, Janet Howard. Photo ID and badge. Anyone
else is escorted and needs a call from a person on the list. Drive from San Antonio is about 4 h 30 min.
• Cage safe: break-glass envelope 2 of 2 (sealed, two people to open, opening recorded, credentials changed within
24 hours), ERP standby license key, recovery plan copy, backup encryption key card B.
• Backup encryption: key card A is held by Janet Howard, card B is in the cage safe. Either card opens the repository.
• When remote access is down, first contact is by the out-of-band console, reached over cellular from the Network
and Security duty laptop.
• Backups and replication at DFW2: once systems run there, nightly backups start on the first night to the DFW2
repository. There is no third copy until SAT1 or cloud object storage is added; the object storage account is open and
tested at 1.1 TB an hour.
Conditions for return to SAT1
Power, cooling and network stable for 72 hours; array healthy and copy from DFW2 complete and verified; backups
running at SAT1; Chief Information Security Officer satisfied with controls; a permitted window on the business
calendar. The Chief Information Officer approves the return.
```

## Exercise\_2026-1\_log.xlsx

[Open the file](inputs/Exercise_2026-1_log.xlsx) · Excel workbook, 11 KB

**Sheet: Task log**

| Recovery exercise 2026-1, SAT1 to DFW2 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Saturday 16 May 2026. Declared 06:00. Foundation, Tier 1 and Tier 2 exercised in full. Log kept by B. Ivanova. |   |   |   |   |   |   |   |   |
| No. | ID | Task | Team | Start | Finish | Hold (min) | Reason for hold | Remarks |
| 1 | CMD-00 | Mobilize teams, open bridge, confirm roll call | Recovery Manager | 2026-05-16 06:00 | 2026-05-16 06:27 | 0 |   |   |
| 2 | IDN-01 | Bring up and check: Active Directory, DNS and DHCP | Systems | 2026-05-16 06:27 | 2026-05-16 06:51 | 0 |   | DFW2 domain controllers already live, roles moved only |
| 3 | STO-01 | Promote replica volumes at DFW2 | Storage &amp; Backup | 2026-05-16 06:28 | 2026-05-16 07:01 | 0 |   | Remote; no hands needed at DFW2 |
| 4 | NET-01 | Cut over: WAN and SD-WAN hub, recovery site routing | Network &amp; Security | 2026-05-16 06:30 | 2026-05-16 07:08 | 0 |   |   |
| 5 | VMW-01 | Bring up and check: Virtual server platform | Systems | 2026-05-16 07:04 | 2026-05-16 07:42 | 0 |   |   |
| 6 | NET-02 | Cut over: Firewalls, internet edge and remote access | Network &amp; Security | 2026-05-16 07:10 | 2026-05-16 08:14 | 35 | Waiting for rule set approval; rules for DFW2 had not been pre-staged |   |
| 7 | DBA-02 | Activate standby: Oracle database (ERP) | Database | 2026-05-16 07:44 | 2026-05-16 08:37 | 0 |   | Run before DBA-01 by habit; nothing in Tier 1 uses Oracle |
| 8 | MES-01 | Restore from backup copy: Commissary production and batch records | Storage &amp; Backup | 2026-05-16 07:44 | 2026-05-16 14:12 | 0 |   | 9.0 TB at 1.5 TB an hour plus mount and checks |
| 9 | SEC-01 | Bring up and check: Privileged access vault | Network &amp; Security | 2026-05-16 08:15 | 2026-05-16 08:56 | 22 | Break-glass credentials were in the SAT1 safe only; fetched by road |   |
| 10 | IDN-02 | Bring up and check: Single sign-on and multi-factor | Systems | 2026-05-16 08:16 | 2026-05-16 08:44 | 0 |   |   |
| 11 | DBA-01 | Fail over: SQL Server cluster (shared) | Database | 2026-05-16 08:40 | 2026-05-16 09:17 | 0 |   |   |
| 12 | SEC-02 | Bring up and check: Security log collection | Network &amp; Security | 2026-05-16 08:56 | 2026-05-16 09:14 | 0 |   |   |
| 13 | PAY-01 | Bring up and check: Payment gateway and token vault | Restaurant Applications | 2026-05-16 09:17 | 2026-05-16 09:45 | 0 |   |   |
| 14 | INT-01 | Bring up and check: Integration broker | Corporate Applications | 2026-05-16 09:18 | 2026-05-16 09:35 | 0 |   |   |
| 15 | WMS-01 | Bring up and check: Warehouse management, Selma DC | Corporate Applications | 2026-05-16 09:36 | 2026-05-16 10:34 | 15 | Dock label printers pointed at SAT1 address |   |
| 16 | POS-01 | Bring up and check: Point of sale enterprise (menu, price, sales polling) | Restaurant Applications | 2026-05-16 09:48 | 2026-05-16 10:22 | 0 |   |   |
| 17 | ORD-01 | Bring up and check: Online and drive-thru order hub | Restaurant Applications | 2026-05-16 10:24 | 2026-05-16 10:42 | 0 |   | Released to users. Last Tier 1 system |
| 18 | ERP-01 | Bring up and check: ERP finance and purchasing | Corporate Applications | 2026-05-16 10:34 | 2026-05-16 12:43 | 12 | License key for standby host not on file |   |
| 19 | GFT-01 | Bring up and check: Gift card and loyalty | Restaurant Applications | 2026-05-16 10:43 | 2026-05-16 11:19 | 0 |   | Test card 4471 replaced |
| 20 | FSM-01 | Bring up and check: Food safety and cold-chain monitoring | Restaurant Applications | 2026-05-16 11:22 | 2026-05-16 11:54 | 0 |   |   |
| 21 | TLA-01 | Bring up and check: Time, attendance and crew scheduling | Restaurant Applications | 2026-05-16 11:56 | 2026-05-16 12:44 | 0 |   |   |
| 22 | EDI-01 | Bring up and check: Supplier EDI gateway | Corporate Applications | 2026-05-16 12:43 | 2026-05-16 13:09 | 0 |   |   |
| 23 | SUP-01 | Bring up and check: Restaurant ordering and replenishment | Corporate Applications | 2026-05-16 13:12 | 2026-05-16 13:59 | 0 |   |   |
| 24 | TMS-01 | Bring up and check: Delivery routing | Corporate Applications | 2026-05-16 13:59 | 2026-05-16 14:32 | 0 |   |   |
| 25 | MES-01 | Bring up and check: Commissary production and batch records | Corporate Applications | 2026-05-16 14:33 | 2026-05-16 15:30 | 0 |   |   |
| Hold is time inside the task spent waiting on something outside it. Working time = finish less start less hold. |   |   |   |   |   |   |   |   |
| Start and finish are central time, 16 May 2026. |   |   |   |   |   |   |   |   |

**Sheet: Not exercised**

| Planning times for systems not exercised in May |   |   |   |   |   |
|---|---|---|---|---|---|
| Agreed with team leads 28 May 2026 |   |   |   |   |   |
| ID | System | To restore (TB) | Restore by | Bring-up by | Bring-up and check (min) |
| PYR-01 | Payroll | 1.2 | Storage &amp; Backup | Corporate Applications | 60 |
| FIL-01 | File services (department and home shares) | 14 | Storage &amp; Backup | Systems | 45 |
| DOC-01 | Intranet and document management | 3.6 | Storage &amp; Backup | Systems | 45 |
| RPT-01 | Financial consolidation and reporting | 1.5 | Storage &amp; Backup | Corporate Applications | 60 |
| QAS-01 | Supplier quality and guest complaints | 0.6 | Storage &amp; Backup | Corporate Applications | 30 |
| FMW-01 | Facilities maintenance work orders | 0.9 | Storage &amp; Backup | Restaurant Applications | 30 |
| BIW-01 | Data warehouse and sales reporting | 22.5 | Storage &amp; Backup | Database | 90 |
| Restore: allow 1.5 TB an hour plus 30 minutes for mount and checks. This is the rate seen on MES-01 in May. |   |   |   |   |   |
| DFW2 runs one restore at a time. A restore needs VMW-01 up; it does not need the system's other dependencies. |   |   |   |   |   |
| Bring-up follows the restore. |   |   |   |   |   |

**Sheet: Actions**

| Actions from exercise 2026-1 |   |   |   |
|---|---|---|---|
| Status at 10 July 2026 |   |   |   |
| No. | Action | Owner | Status |
| 1 | Pre-stage the DFW2 firewall rule set and keep it in step with SAT1 changes | Sven Foster | Closed 12 Jun. Compared weekly |
| 2 | Second set of break-glass credentials in the DFW2 cage safe, sealed, checked monthly | Sven Foster | Closed 5 Jun. Envelope 2 of 2 |
| 3 | Print server alias for Selma dock printers so labels follow the failover | Anita Ross | Closed 19 Jun |
| 4 | ERP standby license key stored in the vault and in the DFW2 safe | Gloria Bishop | Closed 1 Jun |
| 5 | Database order for recovery to be settled in the new plan | Brian Ivanova | Open - with plan |
| 6 | Replication license for MES-01 volume group | Frank Wong | Open - budgeted Q4 2026 |
| 7 | Alert on failed or late copy jobs | Frank Wong | Open - due 31 Aug 2026 |
| 8 | Move the BIW-01 copy job clear of Sunday receiving | Frank Wong | Open - change CHG-26-1187, 26 Jul 2026 |

## IT-STD-07.4\_Recovery\_Plans.docx

[Open the file](inputs/IT-STD-07.4_Recovery_Plans.docx) · Word document, 40 KB

| **Document**   | **IT-STD-07.4, version 3.0**                          |
|----------------|-------------------------------------------------------|
| **Owner**      | Janet Howard, Chief Information Security Officer      |
| **Approved**   | Deborah Reid, Chief Information Officer, 22 June 2026 |
| **Applies to** | Every data center that runs a Tier 1 or Tier 2 system |

#### 1 Scope

1.1 A recovery plan covers the loss of a data center, or the loss of its use.

1.2 A security incident is run under the Incident Response Plan, IT-PLN-03. If a site is lost and compromise is suspected, no replica is promoted and no backup is restored until the Chief Information Security Officer has cleared the copy in writing.

1.3 Vendor-hosted services are outside the plan except for sign-in to them.

#### 2 Terms

| **Term**                    | **Meaning**                                                                                                |
|-----------------------------|------------------------------------------------------------------------------------------------------------|
| **RTO**                     | Time from declaration to release of the system to its users.                                               |
| **RPO**                     | Greatest age of data the business will accept on release.                                                  |
| **Recovery point achieved** | The worst age reported for the system over the latest full calendar month. Averages are not used.          |
| **Tiers 1 to 3**            | Recovered at the recovery site, to the objectives in the approved business impact analysis.                |
| **Tier 4**                  | Not brought up at the recovery site. Rebuilt at the home site, or on added capacity, from the weekly copy. |
| **Foundation**              | Shared services that business systems need. They have no objective of their own.                           |

#### 3 Declaration

3.1 The Chief Information Officer declares. In her absence the Chief Information Security Officer declares. Nobody else may.

3.2 The Recovery Manager gives an assessment and a recommendation within 45 minutes of the first alarm.

3.3 Declare when any one of these holds: power, cooling or network at the site will be out for more than 4 hours; the primary storage array is lost; the building is closed and no return is expected within 4 hours.

3.4 All recovery times run from the minute of declaration, which the Recovery Manager records.

#### 4 Planning the sequence

4.1 Use working times from the latest exercise, with holds taken out and each task rounded up to the next 5 minutes. Use agreed planning times, rounded the same way, for anything not exercised.

4.2 Nothing else starts until mobilization is complete.

4.3 A team is planned on one task at a time. Teams work in parallel with each other.

4.4 A task starts only when everything the system depends on is finished.

4.5 No business system is started at the recovery site until the privileged access vault and security log collection are both running there. Restores from backup may run before that.

4.6 Tiers are recovered in order. Where a team is waiting, it may start work for the next tier as long as no higher tier is delayed.

4.7 Nobody works more than 12 hours in a shift.

4.8 What is brought up must fit the recovery site with one host out of service, within the limits on the site sheet.

#### 5 Contents of a plan

A plan is written for the people who will use it on the night. It holds:

5.1 Control page: number, version, owner, approval, distribution and change record.

5.2 Scope and assumptions.

5.3 Declaration: who, on what grounds, and the first hour.

5.4 Recovery organization: roles, teams, alternates and contact details.

5.5 Systems covered, with tier, objectives, protection method and dependencies.

5.6 Recovery sequence with planned start and finish for every task, and the expected release time of each system against its RTO.

5.7 Recovery point achieved against RPO for each business system.

5.8 Exceptions: each objective the plan does not meet, the size of the shortfall, what the business does meanwhile, the remedy, its owner and date.

5.9 Recovery site capacity against demand.

5.10 Security and control during recovery, including access, card data, logging and custody of credentials.

5.11 Release of systems: business owner checks and acceptance.

5.12 Communications.

5.13 Return to the home site: conditions, steps and time needed for loss of the site and for a temporary outage.

5.14 Testing and maintenance of the plan.

System runbooks are cited by number and are not repeated in the plan.

#### 6 Testing and upkeep

6.1 Each plan is exercised twice a year, in May and in November. Every Tier 1 and Tier 2 system is exercised at least once a year and every Tier 3 system at least once in two years.

6.2 Contact details are checked each quarter. The plan is reviewed each July, and within 30 days of an exercise, an activation, or a change to a Tier 1 or Tier 2 system.

6.3 Plans are classed Restricted. Numbered copies are kept by the Chief Information Officer, the Chief Information Security Officer, the Recovery Manager, each team lead, at the command post and in the recovery site safe. Passwords and keys are never written in a plan.

## Recovery\_contacts.xlsx

[Open the file](inputs/Recovery_contacts.xlsx) · Excel workbook, 9 KB

**Sheet: Recovery teams**

| Recovery teams and alternates |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Checked by telephone 8 July 2026. On-call numbers are duty phones; whoever is on the rota answers. |   |   |   |   |   |   |
| Role or team | Lead | Title | Mobile | Email | Alternate | Alternate phone |
| Declaration authority | Deborah Reid | Chief Information Officer | 210-555-0101 | dreid@hondocreek-restaurants.com | Janet Howard | 210-555-0102 |
| Recovery Manager | Brian Ivanova | Manager, Infrastructure Operations | 210-555-0103 | bivanova@hondocreek-restaurants.com | Kai Garcia | 210-555-0104 |
| Security and compliance | Janet Howard | Chief Information Security Officer | 210-555-0102 | jhoward@hondocreek-restaurants.com | Sven Foster | 210-555-0105 |
| Network &amp; Security | Sven Foster | Network and Security Lead | 210-555-0105 | sfoster@hondocreek-restaurants.com | On-call network engineer | 210-555-0121 |
| Storage &amp; Backup | Frank Wong | Storage and Backup Lead | 210-555-0106 | fwong@hondocreek-restaurants.com | On-call storage engineer | 210-555-0122 |
| Systems | Kai Garcia | Systems Lead | 210-555-0104 | kgarcia@hondocreek-restaurants.com | On-call systems engineer | 210-555-0123 |
| Database | Gloria Bishop | Database Lead | 210-555-0107 | gbishop@hondocreek-restaurants.com | On-call database administrator | 210-555-0124 |
| Corporate Applications | Anita Ross | Corporate Applications Lead | 210-555-0108 | aross@hondocreek-restaurants.com | On-call corporate applications analyst | 210-555-0125 |
| Restaurant Applications | Oscar Mendez | Restaurant Applications Lead | 210-555-0109 | omendez@hondocreek-restaurants.com | On-call restaurant applications analyst | 210-555-0126 |
| Each team has enough people for two 12-hour shifts. The lead takes the first shift and the alternate the second. |   |   |   |   |   |   |
| If Kai Garcia is acting as Recovery Manager, the on-call systems engineer leads Systems. |   |   |   |   |   |   |
| Command post: Selma Distribution Center, Training Room B (generator backed). Bridge: 210-555-0140, code held by the Recovery Manager and on the wallet card. |   |   |   |   |   |   |

**Sheet: Suppliers**

| Supplier contacts for recovery |   |   |   |   |
|---|---|---|---|---|
| Supplier | Provides | Contract or account | 24-hour line | Response agreed |
| Trinity Mills Colocation | DFW2 cage, power, remote hands | TMC-40718 | 972-555-0150 | Remote hands 30 min |
| Lone Star Fiber Networks | SAT1-DFW2 10 Gbps link and restaurant WAN | LSF-2291-B | 800-555-0151 | 4 h |
| Corvane Storage | Arrays at both sites | CV-88-30412 | 800-555-0152 | Severity 1, 1 h |
| Brightwater Data Protection | Backup software | BDP-11873 | 800-555-0153 | Severity 1, 1 h |
| Meridian Merchant Services | Card processing | MID group 7702 | 800-555-0154 | Immediate |
| Hill Country Generator &amp; Power | SAT1 generator and UPS | HC-5560 | 210-555-0155 | 2 h on site |
| Sabal Mutual Insurance | Property and business interruption, policy SM-449021 | Claims desk | 800-555-0156 | Notify within 24 h |

**Sheet: Who to tell**

| Notices on declaration |   |   |   |   |
|---|---|---|---|---|
| Who | How | By (after declaration) | Sent by | What they need to know |
| Executive Risk Committee | Text group, then call | 30 min | Deborah Reid | Declared, expected order of recovery |
| Restaurant Support Desk, 187 restaurants | 210-555-0160, register message | 30 min | Oscar Mendez | Store and forward limits, app ordering off, expected times |
| Selma DC shift office | 210-555-0161 | 30 min | Anita Ross | Finish the printed wave, then hold |
| Schertz Commissary shift office | 210-555-0162 | 30 min | Anita Ross | Go to printed batch sheets and hand lot numbers |
| Business system owners | Email and text group | 60 min | Brian Ivanova | When they are needed to check and accept |
| Meridian Merchant Services | 800-555-0154 | 60 min | Janet Howard | Card traffic now from DFW2 addresses |
| Corporate Communications | 210-555-0163 | 60 min | Deborah Reid | Agreed holding statement; nobody else speaks to press |
| Sabal Mutual Insurance | 800-555-0156 | 24 h | Deborah Reid | Notice of loss |
| After the first notice, status goes to the same list every 2 hours until Tier 2 is released, then every 8 hours. |   |   |   |   |

## Replication\_and\_backup\_June2026.csv

[Open the file](inputs/Replication_and_backup_June2026.csv) · CSV table, 4 KB

| Replication and backup copy report, SAT1 to DFW2 | Period 2026-06-01 to 2026-06-30 | Prepared by Storage &amp; Backup, F. Wong, 2026-07-02 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Worst\_age = oldest usable copy at DFW2 at any moment in the period, hours:minutes |   |   |   |   |   |   |   |   |
| CI\_ID | Name | Method | Worst\_age | Failed\_jobs | Encrypted\_in\_transit | Encrypted\_at\_rest | Last\_test\_restore | Note |
| IDN-01 | Active Directory, DNS and DHCP | Live domain controllers at DFW2 | 0:02 | 0 | Y | Y | 2026-05-16 | Live replica |
| VMW-01 | Virtual server platform | Standby cluster at DFW2 | 0:10 | 0 | Y | Y | 2026-05-16 | Configuration export hourly, replicated |
| IDN-02 | Single sign-on and multi-factor | Array replication, 5 min | 0:06 | 0 | Y | Y | 2026-05-16 |   |
| SEC-01 | Privileged access vault | Array replication, 5 min | 0:05 | 0 | Y | Y | 2026-05-16 |   |
| SEC-02 | Security log collection | Array replication, 15 min | 0:17 | 0 | Y | Y | 2026-05-16 |   |
| DBA-01 | SQL Server cluster (shared) | Database replica, asynchronous | 0:06 | 0 | Y | Y | 2026-05-16 | Peak during nightly polling |
| DBA-02 | Oracle database (ERP) | Standby database, log shipping | 0:18 | 0 | Y | Y | 2026-05-16 |   |
| INT-01 | Integration broker | Array replication, 10 min | 0:11 | 0 | Y | Y | 2026-05-16 |   |
| PAY-01 | Payment gateway and token vault | Array replication, 5 min | 0:06 | 0 | Y | Y | 2026-05-16 |   |
| POS-01 | Point of sale enterprise (menu, price, sales polling) | Array replication, 10 min | 0:12 | 0 | Y | Y | 2026-05-16 |   |
| ORD-01 | Online and drive-thru order hub | Array replication, 10 min | 0:11 | 0 | Y | Y | 2026-05-16 |   |
| WMS-01 | Warehouse management, Selma DC | Array replication, 15 min | 0:22 | 0 | Y | Y | 2026-05-16 | Sunday receiving, 4 Sundays of 4. Link shared with BIW-01 copy job, starts 21:30. Other days 0:14 or better |
| ERP-01 | ERP finance and purchasing | Array replication, 15 min | 0:19 | 0 | Y | Y | 2026-05-16 |   |
| SUP-01 | Restaurant ordering and replenishment | Array replication, 15 min | 0:18 | 0 | Y | Y | 2026-05-16 |   |
| MES-01 | Commissary production and batch records | Nightly backup, copied to DFW2 | 27:40 | 0 | Y | Y | 2026-05-16 | Nightly. Array replication not licensed for this volume group until Q4 |
| TMS-01 | Delivery routing | Array replication, 15 min | 0:17 | 0 | Y | Y | 2026-05-16 |   |
| FSM-01 | Food safety and cold-chain monitoring | Array replication, 30 min | 0:34 | 0 | Y | Y | 2026-05-16 |   |
| TLA-01 | Time, attendance and crew scheduling | Array replication, 30 min | 0:37 | 1 | Y | Y | 2026-05-16 | Replica set re-seeded 9 Jun |
| GFT-01 | Gift card and loyalty | Array replication, 10 min | 0:12 | 0 | Y | Y | 2026-05-16 |   |
| EDI-01 | Supplier EDI gateway | Array replication, 15 min | 0:16 | 0 | Y | Y | 2026-05-16 |   |
| PYR-01 | Payroll | Nightly backup, copied to DFW2 | 26:10 | 0 | Y | Y | 2026-06-13 |   |
| FIL-01 | File services (department and home shares) | Nightly backup, copied to DFW2 | 50:35 | 1 | Y | Y | 2026-04-18 | Copy job timed out 12 Jun, no alert raised. Good copy 13 Jun. Next worst in month 28:20 |
| DOC-01 | Intranet and document management | Nightly backup, copied to DFW2 | 26:50 | 0 | Y | Y | 2026-05-23 |   |
| RPT-01 | Financial consolidation and reporting | Nightly backup, copied to DFW2 | 26:25 | 0 | Y | Y | 2026-06-02 |   |
| QAS-01 | Supplier quality and guest complaints | Nightly backup, copied to DFW2 | 25:55 | 0 | Y | Y | 2026-04-07 |   |
| FMW-01 | Facilities maintenance work orders | Nightly backup, copied to DFW2 | 26:05 | 0 | Y | Y | 2026-05-12 |   |
| BIW-01 | Data warehouse and sales reporting | Nightly backup, copied to DFW2 | 30:15 | 0 | Y | Y | 2026-06-17 | Longest copy job, 8 h 40 min |
| LRN-01 | Crew training (learning management) | Weekly backup, copied to DFW2 | 171:30 | 0 | Y | Y | 2026-04-22 | Weekly |
| DEV-01 | Development and test | Weekly backup, copied to DFW2 | 174:10 | 0 | Y | Y | 2026-05-27 | Weekly |
| CAM-01 | Restaurant camera archive | Weekly backup, copied to DFW2 | 181:45 | 0 | Y | Y | 2026-06-06 | Weekly |
| CRA-01 | Guest line call recording archive | Weekly backup, copied to DFW2 | 172:05 | 0 | Y | Y | 2026-04-11 | Weekly |

## SAT1\_system\_inventory.csv

[Open the file](inputs/SAT1_system_inventory.csv) · CSV table, 6 KB

| CI\_ID | Name | Class | Status | Support\_team | VMs | vCPU | Memory\_GB | Storage\_TB | Depends\_on | Protection | Runbook | Data\_class | Last\_verified |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NET-01 | WAN and SD-WAN hub, recovery site routing | Foundation | In service | Network &amp; Security | 0 | 0 | 0 | 0 |   | Standby appliances at DFW2 | RB-NET-01 r1 | Internal | 2026-06-03 |
| NET-02 | Firewalls, internet edge and remote access | Foundation | In service | Network &amp; Security | 0 | 0 | 0 | 0 | NET-01 | Standby appliances at DFW2 | RB-NET-02 r3 | Internal | 2026-06-08 |
| STO-01 | Primary storage array and replica volumes | Foundation | In service | Storage &amp; Backup | 0 | 0 | 0 | 0 |   | Array replication | RB-STO-01 r5 | Internal | 2026-06-13 |
| IDN-01 | Active Directory, DNS and DHCP | Foundation | In service | Systems | 4 | 16 | 64 | 0.2 |   | Live domain controllers at DFW2 | RB-IDN-01 r2 | Restricted (credentials) | 2026-06-18 |
| VMW-01 | Virtual server platform | Foundation | In service | Systems | 3 | 24 | 96 | 0.5 | STO-01; IDN-01 | Standby cluster at DFW2 | RB-VMW-01 r4 | Internal | 2026-06-23 |
| IDN-02 | Single sign-on and multi-factor | Foundation | In service | Systems | 4 | 16 | 64 | 0.3 | IDN-01; VMW-01; NET-02 | Array replication, 5 min | RB-IDN-02 r1 | Internal | 2026-06-28 |
| SEC-01 | Privileged access vault | Foundation | In service | Network &amp; Security | 2 | 8 | 32 | 0.1 | IDN-01; VMW-01 | Array replication, 5 min | RB-SEC-01 r3 | Restricted (credentials) | 2026-06-07 |
| SEC-02 | Security log collection | Foundation | In service | Network &amp; Security | 5 | 40 | 160 | 2.4 | VMW-01; NET-02 | Array replication, 15 min | RB-SEC-02 r5 | Internal | 2026-06-12 |
| DBA-01 | SQL Server cluster (shared) | Foundation | In service | Database | 6 | 96 | 576 | 6.0 | IDN-01; VMW-01 | Database replica, asynchronous | RB-DBA-01 r2 | Restricted (mixed) | 2026-06-17 |
| DBA-02 | Oracle database (ERP) | Foundation | In service | Database | 2 | 48 | 384 | 5.5 | VMW-01 | Standby database, log shipping | RB-DBA-02 r4 | Confidential | 2026-06-22 |
| INT-01 | Integration broker | Business | In service | Corporate Applications | 4 | 24 | 96 | 0.4 | DBA-01 | Array replication, 10 min | RB-INT-01 r1 | Internal | 2026-06-27 |
| PAY-01 | Payment gateway and token vault | Business | In service | Restaurant Applications | 6 | 32 | 96 | 0.6 | NET-02; DBA-01 | Array replication, 5 min | RB-PAY-01 r3 | Restricted (card data) | 2026-06-06 |
| POS-01 | Point of sale enterprise (menu, price, sales polling) | Business | In service | Restaurant Applications | 10 | 72 | 224 | 3.2 | DBA-01; INT-01; IDN-02 | Array replication, 10 min | RB-POS-01 r5 | Internal | 2026-06-11 |
| ORD-01 | Online and drive-thru order hub | Business | In service | Restaurant Applications | 8 | 48 | 128 | 1.1 | PAY-01; POS-01; INT-01 | Array replication, 10 min | RB-ORD-01 r2 | Internal | 2026-06-16 |
| WMS-01 | Warehouse management, Selma DC | Business | In service | Corporate Applications | 6 | 40 | 160 | 2.8 | DBA-01; INT-01; IDN-02 | Array replication, 15 min | RB-WMS-01 r4 | Internal | 2026-06-21 |
| ERP-01 | ERP finance and purchasing | Business | In service | Corporate Applications | 10 | 88 | 320 | 4.2 | DBA-02; INT-01; IDN-02 | Array replication, 15 min | RB-ERP-01 r1 | Internal | 2026-06-26 |
| SUP-01 | Restaurant ordering and replenishment | Business | In service | Corporate Applications | 5 | 32 | 112 | 1.5 | ERP-01; WMS-01; INT-01 | Array replication, 15 min | RB-SUP-01 r3 | Internal | 2026-06-05 |
| MES-01 | Commissary production and batch records | Business | In service | Corporate Applications | 6 | 40 | 128 | 9.0 | DBA-01; INT-01; IDN-02 | Nightly backup, copied to DFW2 | RB-MES-01 r5 | Internal | 2026-06-10 |
| TMS-01 | Delivery routing | Business | In service | Corporate Applications | 3 | 20 | 48 | 0.7 | WMS-01 | Array replication, 15 min | RB-TMS-01 r2 | Internal | 2026-06-15 |
| FSM-01 | Food safety and cold-chain monitoring | Business | In service | Restaurant Applications | 3 | 16 | 48 | 0.8 | DBA-01; INT-01 | Array replication, 30 min | RB-FSM-01 r4 | Internal | 2026-06-20 |
| TLA-01 | Time, attendance and crew scheduling | Business | In service | Restaurant Applications | 5 | 32 | 96 | 1.6 | DBA-01; IDN-02 | Array replication, 30 min | RB-TLA-01 r1 | Restricted (personal) | 2026-06-25 |
| GFT-01 | Gift card and loyalty | Business | In service | Restaurant Applications | 4 | 24 | 64 | 1.4 | PAY-01; DBA-01 | Array replication, 10 min | RB-GFT-01 r3 | Confidential | 2026-06-04 |
| EDI-01 | Supplier EDI gateway | Business | In service | Corporate Applications | 2 | 12 | 24 | 0.5 | ERP-01; INT-01 | Array replication, 15 min | RB-EDI-01 r5 | Internal | 2026-06-09 |
| PYR-01 | Payroll | Business | In service | Corporate Applications | 3 | 20 | 64 | 1.2 | ERP-01; TLA-01 | Nightly backup, copied to DFW2 | RB-PYR-01 r2 | Restricted (personal) | 2026-06-14 |
| FIL-01 | File services (department and home shares) | Business | In service | Systems | 4 | 24 | 64 | 14.0 | IDN-01 | Nightly backup, copied to DFW2 | RB-FIL-01 r4 | Restricted (mixed) | 2026-06-19 |
| DOC-01 | Intranet and document management | Business | In service | Systems | 4 | 28 | 80 | 3.6 | IDN-02; DBA-01 | Nightly backup, copied to DFW2 | RB-DOC-01 r1 | Internal | 2026-06-24 |
| RPT-01 | Financial consolidation and reporting | Business | In service | Corporate Applications | 3 | 20 | 64 | 1.5 | ERP-01 | Nightly backup, copied to DFW2 | RB-RPT-01 r3 | Internal | 2026-06-03 |
| QAS-01 | Supplier quality and guest complaints | Business | In service | Corporate Applications | 2 | 12 | 32 | 0.6 | DBA-01; IDN-02 | Nightly backup, copied to DFW2 | RB-QAS-01 r5 | Internal | 2026-06-08 |
| FMW-01 | Facilities maintenance work orders | Business | In service | Restaurant Applications | 2 | 12 | 32 | 0.9 | DBA-01; IDN-02 | Nightly backup, copied to DFW2 | RB-FMW-01 r2 | Internal | 2026-06-13 |
| BIW-01 | Data warehouse and sales reporting | Business | In service | Database | 6 | 80 | 160 | 22.5 | ERP-01; POS-01; DBA-01 | Nightly backup, copied to DFW2 | RB-BIW-01 r4 | Internal | 2026-06-18 |
| LRN-01 | Crew training (learning management) | Business | In service | Restaurant Applications | 3 | 20 | 48 | 1.8 | IDN-02; DBA-01 | Weekly backup, copied to DFW2 | none | Internal | 2026-06-23 |
| DEV-01 | Development and test | Business | In service | Systems | 38 | 212 | 848 | 18.0 | VMW-01 | Weekly backup, copied to DFW2 | none | Internal | 2026-06-28 |
| CAM-01 | Restaurant camera archive | Business | In service | Network &amp; Security | 4 | 32 | 64 | 61.0 | NET-01 | Weekly backup, copied to DFW2 | none | Internal | 2026-06-07 |
| CRA-01 | Guest line call recording archive | Business | In service | Restaurant Applications | 2 | 8 | 16 | 7.5 | IDN-01 | Weekly backup, copied to DFW2 | none | Internal | 2026-06-12 |
| SAA-01 | Email and collaboration | Business | Vendor hosted | Systems |   |   |   |   | IDN-02 | Vendor | none | Confidential | 2026-06-09 |
| SAA-02 | HR core and recruiting | Business | Vendor hosted | Corporate Applications |   |   |   |   | IDN-02 | Vendor | none | Restricted (personal) | 2026-06-09 |
| TAP-01 | Tape library and Austin vault rotation | Foundation | Retired 2026-04-30 | Storage &amp; Backup | 0 | 0 | 0 | 0 |   | None | withdrawn | Internal | 2026-05-04 |
| FAX-02 | Supplier fax server | Business | Retired 2025-11-14 | Corporate Applications | 0 | 0 | 0 | 0 |   | None | withdrawn | Internal | 2025-11-20 |
