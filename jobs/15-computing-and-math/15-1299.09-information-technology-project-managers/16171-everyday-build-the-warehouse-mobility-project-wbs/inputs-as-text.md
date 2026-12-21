# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PMO-S-04\_WBS\_Standard\_rev3.pdf

[Open the file](inputs/PMO-S-04_WBS_Standard_rev3.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
PMO-S-04 rev 3  |  Work Breakdown Structure Standard
Page 1
Collinwood Metals Supply Co. | IT Program Office
Work Breakdown Structure Standard
PMO-S-04, revision 3. Effective January 5, 2026. Owner: Doris Young.
1. Purpose
Every IT project over 400 internal hours has a WBS before kickoff. The schedule, the charge codes and the
monthly hours report are all built from it. The WBS covers all the work in the approved scope statement,
including project management, and nothing outside it.
2. Levels and numbering
•
Level 1 is the project (code 1). Level 2 is a major deliverable or group of deliverables (1.1, 1.2). Level 3
breaks that down (1.2.3). Level 4 is used where needed (1.2.3.1). Do not go below Level 4.
•
Project Management is always 1.1.
•
Name elements as things, not actions: "Interface specification", not "Write interface spec".
•
A parent with only one child is not a breakdown. Merge it or split it.
3. Work packages
•
A work package is the lowest element on any leg of the WBS. It can be at Level 3 or Level 4.
•
A work package holds 8 to 80 internal hours. Split anything larger. Fold anything smaller into a related
package.
•
Each work package has one named owner, who is a person and not a team. Others who put in hours are
listed as contributors.
•
Hours sit on work packages only. Parents add up from their children by formula.
•
Project management packages are level of effort and are exempt from the 80-hour limit.
4. Contracted work
•
Each priced line in a vendor's SOW is its own work package. It carries the contract value and no internal
hours.
•
Our own hours supporting a vendor go in a separate internal package beside it.
•
Equipment, licenses and subscriptions bought on requisition are not in the WBS.
5. Charge codes
Finance opens one charge code for each Level 3 element. The code is the project number followed by the
Level 2 and Level 3 numbers, two digits each. In project P25-019, element 1.4.2 is charged to P25-019-0402.
Level 4 packages use the code of their Level 3 parent.
6. WBS dictionary
Every work package has a dictionary entry. Summary elements do not need one. Use template PMO-T-07. The
fields are:
Field
What goes in it
WBS code, name
Same as on the WBS tab
Description of work
What is included, specific enough for the owner to start. Say what is left out where
someone could reasonably assume it is in.
Completion criteria
The output and how we know it is finished. A test someone can check, not "done".
Owner, contributors
Named people. For contracted work the owner is ours and the vendor is the contributor.

--- page 2 of 2 ---
PMO-S-04 rev 3  |  Work Breakdown Structure Standard
Page 2
Field
What goes in it
Internal hours, contract value
Match the WBS tab
Scope ref
The D-number in the scope statement. Use "PM" for project management packages.
Each D-number must appear at least once.
Estimate lines
The line numbers from the team estimates that make up the hours, or the SOW line for
contracted work
Assumptions and constraints
Anything that would change the estimate or the timing. Leave blank if none.
Where the same package repeats at several sites, the wording can be reused. Quantities, hours and site
conditions must be the site's own.
7. After approval
The approved WBS is version 1.0. Codes are never reused or renumbered after that, because time has been
charged to them. Dates and dependencies belong in the schedule, not the WBS.
Revision history
Rev
Date
Change
1
Mar 2021
First issue
2
Aug 2023
Dictionary made mandatory for all work packages
3
Jan 2026
Level 3 charge codes; estimate line field added
```

## PMO-T-07\_WBS\_Template.xlsx

[Open the file](inputs/PMO-T-07_WBS_Template.xlsx) · Excel workbook, 7 KB

**Sheet: WBS**

| Collinwood Metals Supply Co. \| IT Program Office |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Work Breakdown Structure |   |   |   |   |   |   |   |   |
| Project name: |   |   |   |   |   |   |   |   |
| Project number: |   |   |   |   |   |   |   |   |
| Project manager: |   |   |   |   |   |   |   |   |
| Version / date: |   |   |   |   |   |   |   |   |
| Level | WBS code | Element name | Type | Owner | Internal hours | Contract value (\$) | Scope ref | Charge code |

**Sheet: WBS Dictionary**

| Collinwood Metals Supply Co. \| IT Program Office |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| WBS Dictionary |   |   |   |   |   |   |   |   |   |   |
| Project name: |   |   |   |   |   |   |   |   |   |   |
| Project number: |   |   |   |   |   |   |   |   |   |   |
| Project manager: |   |   |   |   |   |   |   |   |   |   |
| Version / date: |   |   |   |   |   |   |   |   |   |   |
| WBS code | Name | Description of work | Completion criteria | Owner | Contributors | Internal hours | Contract value (\$) | Scope ref | Estimate lines | Assumptions and constraints |

## Tremont\_SOW\_TWC-2026-0387.pdf

[Open the file](inputs/Tremont_SOW_TWC-2026-0387.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
SOW TWC-2026-0387  |  Tremont Wireless & Cabling, LLC
Page 1
Tremont Wireless & Cabling, LLC
2290 Scranton Road, Cleveland, OH 44113
Statement of Work
SOW number
Client
Client project
Date
TWC-2026-0387
Collinwood Metals Supply Co.
820 East 152nd Street, Cleveland, OH
44110
Warehouse Mobility Refresh,
P26-041
June 30, 2026
1. Summary
Tremont will design, install and verify a warehouse wireless network at four Collinwood branches. The work is
fixed price. It is performed under Master Services Agreement MSA-2023-112.
2. Work included
RF survey and design. On-site walk of each branch, predictive model, heat maps, access point placement
drawings, cable schedule and bill of materials. One design package covers all four branches. Collinwood has
five business days to review each issue, and one round of revisions is included.
Installation. At each branch: Category 6A cabling from the nearest network closet, mounting of access points
and antennas, protective cages where a crane or forklift could hit them, labeling at both ends, cable test results,
and cleanup. Access points are supplied by Collinwood.
Branch
Access
points
Cable runs
Estimated days on
site
Site conditions
Erie
14
14
5
None
Youngstown
20
21
7
Bay 3 crane locked out for two days
Toledo
22
22
7
Weekdays only; client lift not available on
weekends
Cleveland
46
49
14
Three bays. Work over the saw line on
second shift only
Verification. Post-installation survey at each branch after the client's controller settings are in place. One
combined report with measured coverage, corrected drawings and an access point inventory by serial number.
The acceptance level is -67 dBm on 5 GHz in all marked areas. Tremont moves or adds access points at no
charge where its design misses that level.
3. Price and payment
Each line is invoiced when Collinwood signs its completion form.
Line
Deliverable
Price
1
RF survey and design package, four branches
$18,500
2
Installation, Erie
$21,700
3
Installation, Youngstown
$28,900
4
Installation, Toledo
$31,400
5
Installation, Cleveland
$61,200
6
Post-installation verification report and as-built drawings, four branches
$14,300
Total fixed price
$176,000

--- page 2 of 2 ---
SOW TWC-2026-0387  |  Tremont Wireless & Cabling, LLC
Page 2
4. Client responsibilities
•
Escort for survey and installation crews, and safety orientation at each branch.
•
Powered switch ports (PoE+) ready at each closet before installation starts.
•
Controller, network names and sign-on configuration.
•
Scissor lift at each branch, except where noted above.
5. Not included
•
Removal or disposal of existing access points.
•
Switches, electrical work, or cabling for printers and workstations.
•
Configuration or testing of handhelds.
6. Contacts and acceptance
Client technical contact: Homer Wang, Network Services. Client project manager: Luis Howell.
For Collinwood Metals Supply Co.
For Tremont Wireless & Cabling, LLC
/s/ Doris Young, Director, IT Program Office
June 30, 2026
/s/ Operations Manager
June 30, 2026
```

## WMR\_Breakdown\_Session\_Notes\_2026-07-10.docx

[Open the file](inputs/WMR_Breakdown_Session_Notes_2026-07-10.docx) · Word document, 38 KB

#### WMR breakdown session – Fri July 10, 2026, 1:00–3:15, Erie Room

There: Homer, Joe, Betty, Bonnie, Alice, Terry (first hour), Layla (dialed in), me. Luis out that day.  
Notes by Doris. We went through everyone's estimate tabs line by line. Nobody has gone back to fix their tab, so where these notes and a tab disagree, go with the notes.

##### How it should be laid out

- Terry wants to see each branch on its own, with everything it takes to get that branch live in one place. Layla needs the same thing because she opens charge codes at Level 3 and each branch has its own cost center. So: one branch rollout section at Level 2, and Erie, Youngstown, Toledo and Cleveland each a Level 3 under it.

- What sits under a branch: Tremont's install there, Homer's switch work and install support, Joe's staging and deployment for that branch's units, floor training, the cutover weekend and go-live support (Homer, Joe and Betty's hours, plus Bonnie's readiness check), and pulling out the old gear.

- What does NOT sit under a branch: the survey walks (those go with the wireless design), anything built once for everybody, and the RF server shutdown, which can't happen until after Cleveland.

- Everything else grouped by what we're delivering, not by whose team it is. I'm leaving the groupings to Luis.

##### Changes to the tabs

- N-03 (RF survey and heat maps): Tremont is doing this under the SOW. Homer put it in before the contract was signed. Take it out. He keeps N-01 and N-02.

- N-05 (certificate sign-on): Homer now says 40 hours, not 28. The certificate server has to be moved to a supported version first.

- E-11 (network drops for printers): already inside Homer's switch numbers in N-08. Take Joe's out.

- A-13 (voice picking): Betty would love to, but it's out of scope. Out. She's keeping her notes for phase 2.

- T-04 Columbus: phase 2. Out.

- Joe works in days. One day is 8 hours, no surprises there.

- P lines are my numbers for Luis's time. Nobody argued.

##### Who owns what, where it's shared

- Cutover weekends and go-live support: Joe owns. Homer, Betty and Bonnie contribute.

- Old gear removal at the branches: Joe owns, Homer's team takes down the access points.

- Tremont's work: Homer owns all of it. Luis does the contract paperwork.

- Defects: Betty owns the fixing. Bonnie's triage time goes in with it.

- Help desk articles, spares process and network runbook: one handover package, Joe owns it, Homer contributes.

- New label format is Betty's, printer setup is Joe's.

- Otherwise whoever estimated it owns it.

##### Odds and ends

- Branch order is Erie, Youngstown, Toledo, Cleveland. Terry asked twice that we list them that way.

- Joe: the Cleveland handhelds arrive in two shipments, the second one mid-November. Doesn't change his days.

- Homer: Toledo has no lift on site on weekends, so Tremont needs to work there on weekdays.

- Bonnie needs the crane bay at Cleveland for half a day for the roaming test. Terry said fine, not on a Monday.

- Alice: Cleveland third shift trains 11 p.m. to 1 a.m., which is why that number looks high.

- Old access points stay up two weeks after each cutover in case we have to go back. Same for the old handhelds.

- Layla needs codes ready before kickoff on the 23rd. People will start charging time that afternoon.

## WMR\_Scope\_Statement\_v1.0.docx

[Open the file](inputs/WMR_Scope_Statement_v1.0.docx) · Word document, 40 KB

**Collinwood Metals Supply Co.**

Project Scope Statement

| **Project**           | Warehouse Mobility Refresh (WMR)  |
|-----------------------|-----------------------------------|
| **Project no.**       | P26-041                           |
| **Version**           | 1.0, approved July 8, 2026        |
| **Sponsor**           | Terry Myers, VP Branch Operations |
| **Project manager**   | Luis Howell, IT Program Office    |
| **IT Program Office** | Doris Young, Director             |

#### 1. Background

The four northern branches receive, pick and ship metal using Windows CE handhelds bought in 2014 and 2015. The operating system no longer gets security updates, replacement batteries are refurbished, and the old wireless network drops out in the crane bays. Operators fall back to paper tickets, and heat numbers are keyed in afterward. In the twelve months to May 2026, 3.1% of shipped lines needed a heat number correction.

#### 2. Objective

Replace handhelds, scanning software and warehouse wireless at Cleveland, Toledo, Youngstown and Erie so that every inventory move is scanned at the point of work and posted to MetalTrack (our ERP) within one minute. All four branches live by January 10, 2027; project closed by February 26, 2027.

#### 3. Branches in scope

| **Branch**               | **Code** | **Users** | **New handhelds** | **Label printers** | **New access points** | **Old handhelds to retire** | **Old access points** | **Cutover weekend** |
|--------------------------|----------|-----------|-------------------|--------------------|-----------------------|-----------------------------|-----------------------|---------------------|
| Erie, PA                 | ERI      | 31        | 24                | 5                  | 14                    | 20                          | 9                     | Oct 24–25, 2026     |
| Youngstown, OH           | YNG      | 48        | 34                | 8                  | 20                    | 29                          | 13                    | Nov 7–8, 2026       |
| Toledo, OH               | TOL      | 54        | 38                | 8                  | 22                    | 33                          | 14                    | Nov 21–22, 2026     |
| Cleveland, OH (E. 152nd) | CLE      | 126       | 88                | 18                 | 46                    | 71                          | 31                    | Jan 9–10, 2027      |
| Total                    |          | 259       | 184               | 39                 | 102                   | 153                         | 67                    |                     |

#### 4. Project deliverables and acceptance

| **Ref** | **Deliverable**                             | **Accepted when**                                                                                                                                            |
|---------|---------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D-01    | Requirements and solution design            | Branch managers and the sponsor have signed the requirements and the functional design; IT has signed the interface specification.                           |
| D-02    | Warehouse wireless network at four branches | Post-installation survey shows -67 dBm or better in all marked warehouse and yard-door areas. Handhelds sign in by certificate, with no shared password.     |
| D-03    | 184 managed handhelds                       | Every unit is asset-tagged, enrolled in mobile device management (MDM) and locked to the approved apps. Spares pool in place.                                |
| D-04    | Label printing                              | 39 printers print the new heat/lot label, and it scans first time in 99 of 100 test reads.                                                                   |
| D-05    | StockLane scanning application              | Six workflows configured: receiving, putaway, picking, cycle count, processing (cut-to-length and saw) and shipping/load-out. Bin locations match the floor. |
| D-06    | MetalTrack interfaces                       | Three interfaces live: inventory transactions, order/pick release, and item and heat number master. Posting time one minute or less.                         |
| D-07    | Test results                                | Integration test and user acceptance test complete with no open severity 1 or 2 defects. UAT signed by Operations.                                           |
| D-08    | Training and job aids                       | At least 95% of users on each branch roster trained before that branch cuts over. Quick reference cards posted.                                              |
| D-09    | Four branch cutovers                        | Go/no-go checklist signed, branch scanning on StockLane at Monday opening, first-week floor support completed.                                               |
| D-10    | Legacy equipment retired                    | Old handhelds wiped and recycled with certificates, old access points removed, RF server and its interface jobs shut down.                                   |
| D-11    | Handover to support                         | Help desk articles and network runbook accepted by the support teams. Two weeks of post-go-live support completed after Cleveland.                           |

#### 5. Out of scope

- Columbus and Fort Wayne branches. Both are planned for a second phase in fiscal 2027.

- Voice picking and any wearable or ring scanners.

- Changes to MetalTrack beyond the three interfaces.

- Office wireless, and wireless in truck yards beyond the dock doors.

- Forklift-mounted terminals.

#### 6. Constraints and assumptions

- Internal labor for the project is approved up to 2,000 hours, project management included.

- Wireless design and installation is contracted to Tremont Wireless & Cabling, LLC for a fixed \$176,000 (SOW TWC-2026-0387).

- Handhelds, printers, access points and StockLane subscriptions are bought on separate capital and operating requisitions. They are not carried in the WBS. StockLane onboarding help is bundled with the subscription.

- No cutover during month-end close or the Cleveland physical inventory (December 28 – January 3).

- Cleveland runs three shifts. The other branches run two.

- Each branch frees up two super users for testing and go-live week. Branch operators' time is not charged to the project.

#### 7. Approval

| **Name**    | **Role**                    | **Signed**                 |
|-------------|-----------------------------|----------------------------|
| Terry Myers | Sponsor                     | /s/ T. Myers, July 8, 2026 |
| Doris Young | Director, IT Program Office | /s/ D. Young, July 8, 2026 |

## WMR\_Team\_Estimates\_2026-07-08.xlsx

[Open the file](inputs/WMR_Team_Estimates_2026-07-08.xlsx) · Excel workbook, 18 KB

**Sheet: Network**

| WMR estimate - Network Services |   |   |   |   |
|---|---|---|---|---|
| Homer Wang, 7/2/26. Hours. |   |   |   |   |
| Line | Task | Branch | Hours | Notes |
| N-01 | Review and approve wireless design | All | 12 | Two review rounds at most |
| N-02 | Walk the branches with the survey crew | All | 16 | 4 h per branch x 4 |
| N-03 | RF survey and heat maps | All | 40 | Ekahau kit, if we do it ourselves |
| N-04 | Wireless controller config: network names, VLANs, radio profiles | All | 36 | Pair of controllers at Cleveland data room, all branches hang off it |
| N-05 | Certificate sign-on (802.1X) for handhelds | All | 28 | Replaces the shared key. Server side only, Joe does the device end |
| N-06 | Firewall rules for StockLane cloud and MDM | All | 10 |   |
| N-07 | Wireless monitoring and alerts | All | 8 | Add to existing dashboard |
| N-08 | Switch upgrades and PoE ports, incl. drops for label printers | ERI | 12 |   |
| N-08 | Switch upgrades and PoE ports, incl. drops for label printers | YNG | 12 |   |
| N-08 | Switch upgrades and PoE ports, incl. drops for label printers | TOL | 12 |   |
| N-08 | Switch upgrades and PoE ports, incl. drops for label printers | CLE | 24 | Three closets |
| N-09 | Install support and punch list while Tremont is on site | ERI | 16 |   |
| N-09 | Install support and punch list while Tremont is on site | YNG | 16 | Bay 3 crane lockout, coordinate with branch mgr |
| N-09 | Install support and punch list while Tremont is on site | TOL | 16 | Weekdays only |
| N-09 | Install support and punch list while Tremont is on site | CLE | 32 | Some second shift |
| N-10 | Cutover weekend, network on call | ERI | 8 |   |
| N-10 | Cutover weekend, network on call | YNG | 8 |   |
| N-10 | Cutover weekend, network on call | TOL | 8 |   |
| N-10 | Cutover weekend, network on call | CLE | 16 | Two of us |
| N-11 | Take down old access points | ERI | 6 | 9 APs |
| N-11 | Take down old access points | YNG | 6 | 13 APs |
| N-11 | Take down old access points | TOL | 6 | 14 APs |
| N-11 | Take down old access points | CLE | 12 | 31 APs, need the lift |
| N-12 | Network runbook for the support desk | All | 6 | Mostly updating the old one |
|   | Total as submitted |   | 366 |   |

**Sheet: End User Computing**

| Joe W - handhelds / printers / MDM - WMR |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ALL FIGURES IN DAYS |   |   |   |   |   |   |   |   |
| Line | What | Once for everybody | ERI | YNG | TOL | CLE | Total days | Comment |
| E-01 | Order handhelds, cradles, spare batteries, printers. Track deliveries | 1 |   |   |   |   | 1 | Reqs are already written |
| E-02 | Base device build (locked home screen, scanner settings, StockLane app) | 3 |   |   |   |   | 3 |   |
| E-03 | MDM setup: groups by branch, policies, app push, remote wipe | 4 |   |   |   |   | 4 |   |
| E-04 | Certificates on devices through MDM | 1 |   |   |   |   | 1 | After Homer has the server side up |
| E-05 | Stage units: unbox, tag, enroll, charge, pack by branch |   | 1.5 | 2 | 2 | 5 | 10.5 | Bench at Cleveland. 24 / 34 / 38 / 88 units. 7 spares come out of these |
| E-06 | Deploy at branch: cradles, handhelds, printers placed and tested |   | 1.5 | 2 | 2.5 | 5 | 11 | 5 / 8 / 8 / 18 printers |
| E-07 | Printer setup: drivers, queues, default settings | 2 |   |   |   |   | 2 | Same config for all 39 |
| E-08 | Spares and repair/return process | 0.5 |   |   |   |   | 0.5 |   |
| E-09 | Help desk articles and handoff session | 1.5 |   |   |   |   | 1.5 | About 10 articles |
| E-10 | Go-live week floor support |   | 3 | 3 | 3 | 6 | 15 | CLE covers three shifts |
| E-11 | Network drops for printers | 2 |   |   |   |   | 2 | Homer? |
| E-12 | Collect, wipe and recycle old handhelds |   | 1 | 1 | 1 | 2 | 5 | 20 / 29 / 33 / 71 units. Recycler gives wipe certs |
|   | TOTAL |   |   |   |   |   | 56.5 |   |

**Sheet: Business Applications**

| Warehouse Mobility Refresh: application and MetalTrack interface estimate |   |   |   |   |
|---|---|---|---|---|
| Prepared by Betty Collins, July 6, 2026. All in hours. |   |   |   |   |
| Line | Activity | Detail | Hours | Basis / comment |
| A-01 | Requirements sessions with the branches | One session per branch, plus workflow mapping | 40 | Output is the signed requirements list |
| A-02 | Functional design | Screens, exceptions, offline behavior, for all six workflows | 36 |   |
| A-03 | Interface specification | Field mapping, error handling, retry rules for the three interfaces | 24 | IT sign-off |
| A-04 | StockLane configuration | a. Receiving | 20 | Mill cert and heat number capture |
|   |   | b. Putaway | 16 |   |
|   |   | c. Picking | 28 | Partial bundles, remnants |
|   |   | d. Cycle count | 16 |   |
|   |   | e. Processing (cut-to-length and saw) | 20 | New heat/lot tag for each cut piece |
|   |   | f. Shipping / load-out | 24 | Weight check against the bill of lading |
| A-05 | User roles and permissions | Operator, lead, branch manager | 6 |   |
| A-06 | MetalTrack interfaces | a. Inventory transactions | 60 | Two-way, highest volume |
|   |   | b. Order / pick release | 52 |   |
|   |   | c. Item and heat number master | 36 | Outbound from MetalTrack only |
| A-07 | Heat/lot label format | New barcode, customer variants | 20 | Needs sample labels from all 4 branches |
| A-08 | Bin location clean-up | Location master corrected against floor lists sent in by the branches | 32 | Branches do the walking. All desk work for us |
| A-09 | Defect fixing during test | Configuration and interface fixes | 48 | About 30 defects, going by the 2023 EDI project |
| A-10 | Go-live application support | ERI | 12 |   |
|   |   | YNG | 12 |   |
|   |   | TOL | 12 |   |
|   |   | CLE | 24 | Three shifts |
| A-11 | Support after Cleveland go-live | Two weeks, all branches | 40 | Jan 11–22 |
| A-12 | Shut down old RF server | Server, licenses, 9 nightly interface jobs | 14 | Only after the fallback period at Cleveland |
| A-13 | Voice picking trial | Headset trial on the picking workflow | 60 | Vendor offers a free 30-day trial |
|   | Total |   | 652 |   |

**Sheet: QA**

| QA estimate, WMR, B. Montgomery, 7/6 |   |   |   |
|---|---|---|---|
| Line | Task | Hours | Remarks |
| Q-01 | Test plan and test scripts | 40 | About 85 scripts across the six workflows and three interfaces |
| Q-02 | System integration test, two cycles | 56 | Test environment, 10 loaner handhelds |
| Q-03 | Roaming and load test | 16 | Crane bay at Cleveland. 40 devices at once |
| Q-04 | User acceptance test: run and document | 36 | Super users, two from each branch, at Cleveland |
| Q-05 | Defect triage | 12 | Short daily call during test |
| Q-06 | Branch readiness check and go/no-go checklist - ERI | 4 | Thursday before cutover |
| Q-06 | same - YNG | 4 |   |
| Q-06 | same - TOL | 4 |   |
| Q-06 | same - CLE | 4 |   |
|   |   | 176 | total |

**Sheet: Training &amp; Comms**

| Training and communications (Alice Hernandez, July 7) |   |   |   |   |
|---|---|---|---|---|
| Line | Item | Branch | Hours | Comment |
| T-01 | Training plan and rosters |   | 12 | 259 users, role by role |
| T-02 | Quick reference cards and short videos |   | 36 | 6 cards, 6 videos, one per workflow |
| T-03 | Train-the-trainer for super users |   | 16 | 8 super users, two days at Cleveland |
| T-04 | Floor training sessions | Erie | 14 | 31 users |
| T-04 | Floor training sessions | Youngstown | 16 | 48 users |
| T-04 | Floor training sessions | Toledo | 18 | 54 users |
| T-04 | Floor training sessions | Cleveland | 40 | 126 users, three shifts |
| T-04 | Floor training sessions | Columbus | 16 | if we end up doing them |
| T-05 | Super user selection with branch managers |   | 6 |   |
| T-06 | Project announcements, branch posters, newsletter items |   | 20 | One round before each cutover |
| T-07 | User survey after go-live |   | 8 | Two weeks after Cleveland |
|   | Total |   | 202 |   |

**Sheet: PMO**

| Project management (Doris, for Luis) |   |   |   |
|---|---|---|---|
| Line | Item | Hours | Comment |
| P-01 | Planning, WBS and schedule upkeep | 72 | Through Feb 26 |
| P-02 | Weekly status, steering meetings | 84 | Steering is monthly |
| P-03 | Risk, issue and change logs | 48 |   |
| P-04 | Contract administration | 36 | Tremont completion forms and invoices, StockLane |
| P-05 | Closeout: final acceptance, lessons learned, archive | 24 | February |
|   | Total | 264 |   |
