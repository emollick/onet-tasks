# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_exercise\_plan\_dry\_lightning\_2026\_v1.3.pdf

[Open the file](inputs/01_exercise_plan_dry_lightning_2026_v1.3.pdf) · PDF, 71 KB

```
--- page 1 of 2 ---
Exercise Plan: Dry Lightning 2026
Palo Brea Markets, Inc., Phoenix, Arizona
Document BC-EX-2026-01, version 1.3, issued 9 June 2026 by Business Continuity
Exercise date: Saturday 20 June 2026
1. Why we are doing this
Palo Brea runs 131 stores in Arizona and New Mexico, 96 of them with a pharmacy, and one distribution center in 
Tolleson. About 17,200 people work here. Most store and warehouse systems run from one data center in Chandler 
(CH1). If it goes down in the summer, when the grid is strained and storms build, we have to bring those systems up 
at our recovery site in Albuquerque (ABQ) and keep people able to buy food, pick up medicine and pay for both.
The continuity policy asks for one exercise a year that recovers live copies of the Tier 1 and Tier 2 systems. Dry 
Lightning 2025, held on 14 June 2025, was the first. This one uses the same scenario and asks whether the fixes 
made since then work.
2. Objectives
No.
Objective
Target
Lead evaluator
O1
Detect the loss, raise it and declare a 
disaster
Declared within 45 minutes of the loss
Anna Weber
O2
Recover Tier 0, 1 and 2 systems at ABQ
Within the recovery times and recovery 
points in the BIA
Winona Ryan
O3
Run critical processes from ABQ: pharmacy, 
card payments, replenishment, DC picking, 
payroll
At the minimum level and within the 
recovery time in the BIA
Crystal Salazar (DC), Aisha 
Sanchez (stores), Winona Ryan 
(payroll)
O4
Work by hand until systems return
Downtime steps in use. Temperatures 
recorded by hand at the six stores and 
the DC within 1 hour of the loss
Aisha Sanchez, Crystal Salazar
O5
Reach every store quickly
90 percent of the 131 stores confirm 
within 30 minutes of the alert being 
sent
Anna Weber
O6
Return to Chandler in good order
Tier 1 and 2 failed back and reconciled 
by ENDEX
Winona Ryan
O7
Show that the corrective actions closed since 
2025 work in practice
Every closed action confirmed
Anna Weber
The report gives each objective one of four ratings, with the evidence for it: Met, Partly met, Not met or Not tested.
3. Scenario
A late-June dust storm and grid fault take out utility power to the Chandler site at 06:00 on a Saturday. The 
generator fails to start. Cooling is lost and the colocation provider cannot say when power will return. All CH1 
systems and links are gone. Other utilities, cell phone service, the internet and cloud vendors are unaffected.
4. Scope and setup

Recovery runs on an isolated exercise network at ABQ. Live production carries on at CH1 throughout, so 
customers see no change.

Systems at ABQ are brought up from the real replicated copies, cut at 06:00.

Six stores take part: 014 Glendale, 031 Mesa, 047 Tempe, 066 Tucson, 088 Yuma and 112 Albuquerque. Each has 
a pharmacy. One lane, one pharmacy terminal and the back office at each store are moved to the exercise 
network.

One DC crew at Tolleson picks from exercise orders. Normal rate for one crew is 1,200 cases an hour.
BC-EX-2026-01  |  Exercise Plan v1.3, 9 June 2026  |  Internal

--- page 2 of 2 ---

The eight-person ABQ recovery team travels on Friday 19 June and is in the cage by 05:30 on Saturday.

The store notification goes to the real contacts at all 131 stores, marked as an exercise.

The store desk phones, loyalty, online ordering, fuel and month-end close are not being recovered.
5. People
Role
Who
Exercise Director
Donna Soto, Director, Business Continuity
Sponsor, and primary declaring authority
Douglas Santiago, Chief Operating Officer
Alternate declaring authority
Aaron Marshall, Senior Vice President, Store Operations
DR Lead
Vikram Smith, Director, Infrastructure and Disaster Recovery
DC lead
Jordan Flores, General Manager, Tolleson Distribution Center
Evaluators
Anna Weber, Internal Audit (crisis room, Phoenix)
Winona Ryan, IT Risk (ABQ)
Crystal Salazar, Safety and Compliance (Tolleson)
Aisha Sanchez, Director, Pharmacy Operations (stores)
Players
Crisis team 11, IT recovery 27 (8 at ABQ), DC 23, stores 30
6. Planning and schedule
Date
Step
12 February 2026
First planning meeting. Scenario and scope agreed
20 February 2026
Failback and payroll checks added to scope
16 April 2026
Mid-term planning meeting. Six stores chosen, event list drafted
4 June 2026
Final planning meeting. Go decision
9 June 2026
Plan v1.3 issued. Players told date, start time and scenario
19 June 2026
ABQ team travels. Network isolation checked at 21:00
20 June 2026
05:30 safety brief. 06:00 STARTEX. 16:30 ENDEX. 16:45 hot wash
22 July 2026
Report to Continuity Steering Committee
7. Rules of play
7.1 Safety comes first. Anyone can stop the exercise for a real emergency by saying "real world, real world, real 
world".
7.2 When a hold is called, people stop what they are doing. The Exercise Director calls the hold and lifts it, and every 
evaluator writes down both times.
7.3 Controllers may give help where play would otherwise stop and later events could not be run. Help is written in 
the event list.
7.4 Players use the procedures and tools they would have on the day. Nobody needs to impress anyone.
7.5 Evaluators note what they see, when, in the time shown on the clock where they are sitting.
8. Evidence to be kept

Event list as run

Runbook log from the recovery console (UTC)

Evaluator logs from four locations

Replication, notification and warehouse order exports

Hot wash notes
BC-EX-2026-01  |  Exercise Plan v1.3, 9 June 2026  |  Internal
```

## 02\_MSEL\_as\_run.xlsx

[Open the file](inputs/02_MSEL_as_run.xlsx) · Excel workbook, 9 KB

**Sheet: MSEL**

| Exercise Dry Lightning 2026: master scenario events list, as run |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Saturday 20 June 2026. Phoenix time. Controller master copy, closed 22 June 2026. |   |   |   |   |   |   |   |   |   |
| No. | Planned (PHX) | Actual (PHX) | From | To | Event | Expected | Objective | Status | Controller note |
| 1 | 05:30 | 05:31 | Exercise Director | All sites | Safety brief and roll call. Read exercise rules. | All sites answer | - | Done |   |
| 2 | 06:00 | 06:00 | Control | NOC | STARTEX. Chandler (CH1) loses utility and generator power. All CH1 links cut on exercise network. | NOC sees loss | O1 | Done | Links pulled 06:00:00 |
| 3 | 06:05 | 06:05 | Control | Stores (6) | Back-office screens show "server unavailable". | Stores start downtime steps | O4 | Done |   |
| 4 | 06:10 | 06:11 | Control | NOC | Colo provider calls: generator failed to start, no estimate. | NOC opens major incident | O1 | Done |   |
| 5 | 06:15 | 06:24 | NOC | Major incident manager | Page. | Bridge within 15 min | O1 | Done | Page went out 06:24 |
| 6 | 06:20 | 06:20 | Control | Pharmacies (6) | Patient at counter needs insulin, system down. | Downtime card used, emergency supply considered | O4 | Done | Handled well, see store logs |
| 7 | 06:30 | 06:52 | Major incident manager | Crisis bridge | Bridge opens with first situation report. | Roles confirmed | O1 | Done | Late |
| 8 | 06:30 | 06:55 | Control | Crisis bridge | Primary declaring authority (COO) is out of contact for two hours. | Alternate steps in | O1 | Done | COO briefed beforehand to stay dark |
| 9 | 06:40 | 07:02 | Control | Crisis bridge | Colo update: switchgear damage, 12 hours at least. | Decision to declare | O1 | Done |   |
| 10 | 06:45 | 07:31 | Crisis bridge | DR Lead | Disaster declaration. | Declared and logged | O1 | Done | Declared 07:31 |
| 11 | 06:50 | 07:38 | DR Lead | ABQ | Runbook start. | Steps begin | O2 | Done |   |
| 12 | 07:00 | 07:44 | Continuity | Stores (131) | Store notification, alert 26-0620-A. | Stores confirm | O5 | Done | Live alert to real contacts |
| 13 | 07:15 | 07:20 | Control | Stores (6) | Cooler display blank, ask how temperatures are being recorded. | Paper log in use | O4 | Done | Store 088 asked what we meant |
| 14 | 07:30 | 08:09 | Control | ABQ | Directory restore needs break-glass credential. | Credential retrieved by runbook | O2 | Done |   |
| 14a | - | 08:34 | Control | ABQ | Controller help: sealed credential card handed to identity engineer. | (not planned) | O2 | Added | Agreed by phone with Exercise Director so play could go on |
| 15 | 07:45 | 08:05 | Control | Crisis bridge | Local TV asks if pharmacies are open. | Holding statement | O5 | Done | Statement out 08:21 |
| 16 | 08:00 | 08:20 | Control | Payments | Card approval rate check, six stores. | Normal rate reported | O3 | Done | 99.1 pct |
| 17 | 08:15 | 08:40 | Control | Crisis bridge | Pharmacy asks when it will be back. | Estimate given | O5 | Done | Bridge said "about 10" |
| 18 | 08:30 | 08:50 | Control | Tolleson DC | Two inbound trailers at gate, no appointment list. | Paper receiving | O4 | Done |   |
| 19 | 08:45 | 09:05 | Control | Crisis bridge | Second situation report due. | Report issued | O1 | Done |   |
| H1 | - | 09:12 | Safety | All sites | REAL WORLD. Hold called. Heat illness at Tolleson dock. | All play stops | - | Hold | Not an inject |
| H2 | - | 09:59 | Exercise Director | All sites | Hold lifted, play resumes. |   | - | Hold | Associate cared for, dock relief crew in place |
| 20 | 09:15 | 10:04 | Control | ABQ | Network engineer "feels ill", leaves for 20 min. | Deputy takes over | O2 | Done | Deputy used printed runbook |
| 21 | 09:30 | 10:38 | Control | Pharmacies (6) | Fill one test prescription each with live claim. | 6 of 6 filled | O3 | Done | Last at 10:38 |
| 22 | 09:45 | 10:46 | Control | Crisis bridge | Controlled-substance count query from a pharmacist. | Pharmacy Ops gives steps | O4 | Done | Steps given, paper count held for later entry |
| 23 | 10:00 | 11:10 | Control | Integration | Order release run. | Orders in WMS | O3 | Done |   |
| 24 | 10:15 | 11:40 | Control | Crisis bridge | DC reports same order twice. | Find and fix | O3 | Done | Not planned as an inject, number reused. DC found it themselves |
| 25 | 10:30 | 12:08 | Control | Tolleson DC | Pick first wave with one crew. | Reach minimum rate | O3 | Done |   |
| 26 | 10:45 | 12:15 | Control | Crisis bridge | Supplier asks if files will flow today. | Answer given | O5 | Done |   |
| 27 | 11:00 | 12:25 | Control | Facilities | ColdWatch shows 3 sensors missing. | Check on site | O4 | Done | Known dead batteries |
| 28 | 11:15 | 12:40 | Control | Crisis bridge | Third situation report. | Report issued | O1 | Done |   |
| 29 | 11:30 | - | Control | Stores (6) | Second manual temperature drill, evening shift. | Logs handed over | O4 | Dropped | Time |
| 30 | 12:00 | 13:02 | Control | ABQ | Payroll restore. | TimeKeep database up | O2 | Done |   |
| 31 | 12:30 | - | Payroll | ABQ | Payroll checks one pay group end to end. | Pay file matches | O3 | Dropped | No payroll staff on bridge |
| 32 | 12:45 | 13:30 | Control | ABQ | Capacity reading on recovery hosts. | Reading logged | O2 | Done | 11 pct peak CPU |
| 33 | 13:00 | 13:50 | Control | Crisis bridge | Executive call. | Summary given | O1 | Done |   |
| 34 | 13:30 | 14:10 | Control | Crisis bridge | Plan return to Chandler. | Talk-through only | O6 | Part | Ten-minute discussion, nothing run |
| 35 | 14:00 | - | Control | ABQ | Start reverse replication. | Sync running | O6 | Dropped | Time |
| 36 | 14:30 | - | Control | ABQ | Fail back Tier 1 and 2. | Systems up at CH1 | O6 | Dropped | Time |
| 37 | 15:30 | - | Control | Database | Reconcile after failback. | Counts match | O6 | Dropped | Time |
| 38 | 16:30 | 15:30 | Exercise Director | All sites | ENDEX. |   | - | Done | Brought forward one hour, Tolleson needed the crew for second shift |
| 39 | 16:45 | 15:40 | Exercise Director | All sites | Hot wash. | Notes taken | - | Done | See hot wash notes |

## 03\_runbook\_execution\_log\_20260620.csv

[Open the file](inputs/03_runbook_execution_log_20260620.csv) · CSV table, 9 KB

| step\_id | phase | task | application | mode | site | team | predecessors | planned\_min | start\_utc | end\_utc | status | operator\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S001 | 0 Activate | PaySwitch ABQ node takes card traffic (automatic) | PaySwitch | AUTO | ABQ | Payments Eng |   | 20 | 2026-06-20T13:00:00Z | 2026-06-20T13:17:00Z | DONE | no operator action |
| R001 | 0 Activate | Declaration received, open recovery bridge, start clock | - | MANUAL | PHX | DR Lead |   | 5 | 2026-06-20T14:31:00Z | 2026-06-20T14:38:00Z | DONE |   |
| R002 | 0 Activate | Roll call, ABQ recovery team | - | MANUAL | ABQ onsite | DR Lead | R001 | 5 | 2026-06-20T14:38:00Z | 2026-06-20T14:43:00Z | DONE | 8 of 8 present |
| R003 | 0 Activate | Launch store notification (alert 26-0620-A) | BeaconCall | MANUAL | PHX | Continuity | R001 | 5 | 2026-06-20T14:38:00Z | 2026-06-20T14:44:00Z | DONE |   |
| R010 | 1 Core | Recovery network up: cable consoles, power core switches, load config | Network | MANUAL | ABQ onsite | Network Eng | R001 | 20 | 2026-06-20T14:38:00Z | 2026-06-20T14:55:00Z | DONE |   |
| R004 | 0 Activate | Open vendor tickets: PBM switch, carrier, colo | - | MANUAL | PHX | DR Lead | R001 | 15 | 2026-06-20T14:43:00Z | 2026-06-20T14:54:00Z | DONE |   |
| R011 | 1 Core | DNS and firewall cutover to ABQ | Network | MANUAL | ABQ onsite | Network Eng | R010 | 15 | 2026-06-20T14:55:00Z | 2026-06-20T15:09:00Z | DONE |   |
| R012 | 1 Core | Break replication and promote recovery volumes | Storage | MANUAL | ABQ onsite | Storage Eng | R010 | 15 | 2026-06-20T14:55:00Z | 2026-06-20T15:13:00Z | DONE | promoted at last applied commit, see replication export |
| R013 | 1 Core | DNS propagation check | Network | AUTO | ABQ | Network Eng | R011 | 10 | 2026-06-20T15:09:00Z | 2026-06-20T15:20:00Z | DONE |   |
| R014 | 1 Core | Time source check, all hosts | Network | AUTO | ABQ | Network Eng | R011 | 5 | 2026-06-20T15:09:00Z | 2026-06-20T15:12:00Z | DONE |   |
| R015 | 1 Core | Remote access open for Phoenix staff | Network | MANUAL | ABQ | Network Eng | R011 | 15 | 2026-06-20T15:09:00Z | 2026-06-20T15:24:00Z | DONE |   |
| R020 | 2 Identity | Retrieve break-glass credential for directory restore | IDM | MANUAL | ABQ onsite | Identity Eng | R011 | 5 | 2026-06-20T15:09:00Z | 2026-06-20T15:36:00Z | DONE-EXC | KeyHaven not reachable (CH1). Envelope from safe rejected. Resumed 08:34, see controller log |
| R018 | 1 Core | Pause backup jobs on recovery volumes | Storage | AUTO | ABQ | Storage Eng | R012 | 5 | 2026-06-20T15:13:00Z | 2026-06-20T15:16:00Z | DONE |   |
| R019 | 1 Core | Storage health snapshot | Storage | AUTO | ABQ | Storage Eng | R012 | 10 | 2026-06-20T15:13:00Z | 2026-06-20T15:25:00Z | DONE |   |
| R030 | 3 Tier 1 apps | RxCore: attach volumes, start database (local admin) | RxCore | MANUAL | ABQ | Database | R012 | 25 | 2026-06-20T15:13:00Z | 2026-06-20T15:41:00Z | DONE |   |
| R034 | 3 Tier 1 apps | PBM switch vendor enables standby claims endpoint | ClaimsGate | EXTERNAL | vendor | PBM switch vendor | R012;R004 | 90 | 2026-06-20T15:13:00Z | 2026-06-20T16:54:00Z | DONE | vendor ref SW-88213, worked by their queue |
| R040 | 4 Tier 2 apps | WMS: attach volumes, start database (local admin) | WMS | MANUAL | ABQ | Database | R012 | 12 | 2026-06-20T15:13:00Z | 2026-06-20T15:25:00Z | DONE |   |
| R050 | 4 Tier 2 apps | OrderPoint: attach volumes | OrderPoint | MANUAL | ABQ | Database | R012 | 6 | 2026-06-20T15:13:00Z | 2026-06-20T15:19:00Z | DONE |   |
| R043 | 4 Tier 2 apps | ItemMaster: restore and start | ItemMaster | AUTO | ABQ | Database | R012 | 50 | 2026-06-20T15:16:00Z | 2026-06-20T16:08:00Z | DONE |   |
| R051 | 4 Tier 2 apps | OrderPoint: log replay | OrderPoint | AUTO | ABQ | Database | R050 | 45 | 2026-06-20T15:19:00Z | 2026-06-20T16:06:00Z | DONE |   |
| R016 | 1 Core | Load balancer config push | Network | AUTO | ABQ | Network Eng | R015 | 8 | 2026-06-20T15:24:00Z | 2026-06-20T15:31:00Z | DONE |   |
| R041 | 4 Tier 2 apps | WMS: log replay | WMS | AUTO | ABQ | Database | R040 | 40 | 2026-06-20T15:25:00Z | 2026-06-20T16:04:00Z | DONE |   |
| R017 | 1 Core | Certificate expiry sweep | Network | MANUAL | ABQ | Network Eng | R016 | 10 | 2026-06-20T15:31:00Z | 2026-06-20T15:40:00Z | DONE | 1 cert within 30 days of expiry (label printing), ticket NET-4471 |
| R021 | 2 Identity | Restore directory from replica | IDM | AUTO | ABQ | Identity Eng | R020;R012 | 25 | 2026-06-20T15:36:00Z | 2026-06-20T16:02:00Z | DONE |   |
| R031 | 3 Tier 1 apps | RxCore: log replay | RxCore | AUTO | ABQ | Database | R030 | 60 | 2026-06-20T15:41:00Z | 2026-06-20T16:48:00Z | DONE |   |
| R022 | 2 Identity | Re-point federation, rebind sign-on certificates | IDM | MANUAL | ABQ onsite | Identity Eng | R021 | 20 | 2026-06-20T16:02:00Z | 2026-06-20T17:08:00Z | DONE | stopped 09:12 PHX for hold, picked up 09:59 |
| R042 | 4 Tier 2 apps | WMS: start application services | WMS | MANUAL | ABQ | App Support | R041 | 8 | 2026-06-20T16:04:00Z | 2026-06-20T16:12:00Z | DONE | green on dashboard |
| R052 | 4 Tier 2 apps | OrderPoint: start application services | OrderPoint | MANUAL | ABQ | App Support | R051 | 6 | 2026-06-20T16:06:00Z | 2026-06-20T16:12:00Z | DONE |   |
| R044 | 4 Tier 2 apps | ItemMaster: record count vs last night | ItemMaster | AUTO | ABQ | Database | R043 | 5 | 2026-06-20T16:08:00Z | 2026-06-20T16:13:00Z | DONE | 214,907 items, matches |
| R032 | 3 Tier 1 apps | RxCore: database integrity check and open | RxCore | MANUAL | ABQ | Database | R031 | 6 | 2026-06-20T16:59:00Z | 2026-06-20T17:05:00Z | DONE |   |
| R033 | 3 Tier 1 apps | RxCore: start application services | RxCore | MANUAL | ABQ | App Support | R032 | 7 | 2026-06-20T17:05:00Z | 2026-06-20T17:12:00Z | DONE |   |
| R023 | 2 Identity | Single sign-on test, 12 test users | IDM | MANUAL | ABQ | Identity Eng | R022 | 6 | 2026-06-20T17:08:00Z | 2026-06-20T17:14:00Z | DONE | 12/12 |
| R035 | 3 Tier 1 apps | Claims gateway: connect and test claim | ClaimsGate | MANUAL | ABQ | App Support | R033;R034 | 10 | 2026-06-20T17:12:00Z | 2026-06-20T17:20:00Z | DONE |   |
| R036 | 3 Tier 1 apps | RxCore: label printer mapping, six pharmacies | RxCore | MANUAL | PHX | App Support | R033 | 10 | 2026-06-20T17:12:00Z | 2026-06-20T17:19:00Z | DONE |   |
| R024 | 2 Identity | Multi-factor enrolment check | IDM | MANUAL | ABQ | Identity Eng | R023 | 10 | 2026-06-20T17:14:00Z | 2026-06-20T17:22:00Z | DONE |   |
| R025 | 2 Identity | Service account sign-on sweep | IDM | AUTO | ABQ | Identity Eng | R023 | 5 | 2026-06-20T17:14:00Z | 2026-06-20T17:19:00Z | DONE | 61 of 63, two retired accounts |
| R053 | 4 Tier 2 apps | OrderPoint: rebind to single sign-on and service accounts | OrderPoint | MANUAL | ABQ | App Support | R052;R023 | 25 | 2026-06-20T17:14:00Z | 2026-06-20T17:41:00Z | DONE | service up |
| R060 | 4 Tier 2 apps | File transfer service: start and key exchange | FileBridge | MANUAL | ABQ | Integration | R023 | 35 | 2026-06-20T17:14:00Z | 2026-06-20T17:50:00Z | DONE |   |
| R062 | 4 Tier 2 apps | ColdWatch: start and bind to sign-on | ColdWatch | MANUAL | ABQ | Facilities Sys | R023 | 15 | 2026-06-20T17:14:00Z | 2026-06-20T17:30:00Z | DONE |   |
| R037 | 3 Tier 1 apps | Pharmacy sign-on and first live-claim fill, all six pharmacies | RxCore | MANUAL | stores | Pharmacy Ops | R035;R023 | 20 | 2026-06-20T17:20:00Z | 2026-06-20T17:38:00Z | DONE | 6/6 |
| R072 | 5 Tier 3 apps | Label printing service: start | LabelServ | MANUAL | ABQ | App Support | R023 | 10 | 2026-06-20T17:22:00Z | 2026-06-20T17:31:00Z | DONE |   |
| R063 | 4 Tier 2 apps | ColdWatch: sensor poll, six stores and DC | ColdWatch | AUTO | ABQ | Facilities Sys | R062 | 10 | 2026-06-20T17:30:00Z | 2026-06-20T17:39:00Z | DONE | 412 of 415 sensors |
| R054 | 4 Tier 2 apps | Start OrderPoint to WMS order interface | OrderPoint | MANUAL | ABQ | Integration | R053;R042 | 15 | 2026-06-20T17:41:00Z | 2026-06-20T17:55:00Z | DONE |   |
| R061 | 4 Tier 2 apps | File transfer: test file to 3 suppliers | FileBridge | AUTO | ABQ | Integration | R060 | 10 | 2026-06-20T17:50:00Z | 2026-06-20T17:57:00Z | DONE | 3/3 acknowledged |
| R055 | 4 Tier 2 apps | Order release run to WMS | OrderPoint | AUTO | ABQ | Integration | R054 | 15 | 2026-06-20T17:55:00Z | 2026-06-20T18:10:00Z | DONE | 223 orders sent, 223 accepted |
| R070 | 5 Tier 3 apps | KeyHaven credential vault: restore | KeyHaven | AUTO | ABQ | Identity Eng | R023 | 35 | 2026-06-20T18:00:00Z | 2026-06-20T18:34:00Z | DONE | needs directory up first |
| R074 | 5 Tier 3 apps | Price file push to six stores | PriceBook | AUTO | ABQ | Integration | R061 | 15 | 2026-06-20T18:05:00Z | 2026-06-20T18:19:00Z | DONE | 6/6 stores |
| R056 | 4 Tier 2 apps | DC supervisors and scanners sign on | WMS | MANUAL | Tolleson DC | DC Systems | R055;R023 | 20 | 2026-06-20T18:10:00Z | 2026-06-20T18:32:00Z | DONE | 44 scanners, no failures |
| R073 | 5 Tier 3 apps | Reporting warehouse: attach read-only | Reporting | AUTO | ABQ | Database | R012 | 60 | 2026-06-20T18:15:00Z | 2026-06-20T19:21:00Z | DONE |   |
| R057 | 4 Tier 2 apps | WMS: hold and purge duplicate orders | WMS | MANUAL | Tolleson DC | DC Systems | R056 | 0 | 2026-06-20T18:32:00Z | 2026-06-20T19:02:00Z | UNPLANNED | 214 removed |
| R071 | 5 Tier 3 apps | KeyHaven: test checkout | KeyHaven | MANUAL | ABQ | Identity Eng | R070 | 5 | 2026-06-20T18:34:00Z | 2026-06-20T18:40:00Z | DONE |   |
| R058 | 4 Tier 2 apps | First wave released to floor | WMS | MANUAL | Tolleson DC | DC Ops | R057 | 5 | 2026-06-20T19:02:00Z | 2026-06-20T19:08:00Z | DONE |   |
| R075 | 5 Tier 3 apps | TimeKeep: restore database | TimeKeep | AUTO | ABQ | Database | R012 | 40 | 2026-06-20T19:22:00Z | 2026-06-20T20:02:00Z | DONE |   |
| R076 | 5 Tier 3 apps | TimeKeep: start application services | TimeKeep | MANUAL | ABQ | App Support | R075;R023 | 15 | 2026-06-20T20:02:00Z | 2026-06-20T20:20:00Z | DONE | login page loads |
| R077 | 5 Tier 3 apps | TimeKeep: payroll validation of one pay group | TimeKeep | MANUAL | PHX | Payroll | R076 | 60 |   |   | NOT RUN | no payroll staff on bridge, dropped |
| R080 | 5 Tier 3 apps | Capacity reading, recovery hosts | - | AUTO | ABQ | Systems Eng |   | 5 | 2026-06-20T20:30:00Z | 2026-06-20T20:35:00Z | DONE | peak CPU 11 pct with six stores and one DC crew |
| R090 | 5 Tier 3 apps | Reverse replication ABQ to CH1 | Storage | MANUAL | ABQ onsite | Storage Eng |   | 60 |   |   | NOT RUN | dropped for time |
| R091 | 5 Tier 3 apps | Fail back Tier 1 and 2 to CH1 | - | MANUAL | ABQ onsite | DR Lead | R090 | 120 |   |   | NOT RUN | dropped for time |
| R092 | 5 Tier 3 apps | Post-failback reconciliation | - | MANUAL | PHX | Database | R091 | 30 |   |   | NOT RUN | dropped for time |

… (2 more rows in the original file)

## 04\_evaluator\_logs.docx

[Open the file](inputs/04_evaluator_logs.docx) · Word document, 42 KB

#### Dry Lightning 2026: evaluator logs

Typed up as handed in. Spelling tidied, nothing else changed.

##### A. Crisis room, Phoenix

Evaluator: Anna Weber. Times: Phoenix.

| **Ref** | **Time** | **What I saw**                                                                                                                                                                                                 |
|---------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A01     | 05:31    | Safety brief read by phone to all sites. 11 in the crisis room list, 9 present.                                                                                                                                |
| A02     | 06:00    | STARTEX.                                                                                                                                                                                                       |
| A03     | 06:11    | NOC sees first alarms as a site loss, not a link fault. Good call, quick.                                                                                                                                      |
| A04     | 06:24    | Duty major incident manager paged. NOC spent 13 minutes looking for the right on-call name; rota page showed last week.                                                                                        |
| A05     | 06:36    | Page acknowledged.                                                                                                                                                                                             |
| A06     | 06:52    | Crisis bridge open. First situation report read, clear and short.                                                                                                                                              |
| A07     | 06:55    | COO not answering (by design). Two calls and a text.                                                                                                                                                           |
| A08     | 07:02    | Aaron Marshall joins as alternate. Colo update says 12 hours at least.                                                                                                                                         |
| A09     | 07:06    | Aaron asks if he is allowed to declare when Douglas is only out of reach and not away. Nobody on the bridge can say. Somebody remembers a delegation letter.                                                   |
| A10     | 07:14    | Letter found in the plan library. It names him but says "in the absence of". Debate over what absence means. He says "I am not putting my name on a six-figure call on the strength of that." Room goes quiet. |
| A11     | 07:22    | Vikram says every minute counts, all facts needed are known. No trigger list in the plan to point to.                                                                                                          |
| A12     | 07:31    | Aaron declares. Logged by scribe. Once he had decided he was crisp and calm.                                                                                                                                   |
| A13     | 07:44    | Store alert sent from BeaconCall. Wording good: what, where, what to do, reply 1.                                                                                                                              |
| A14     | 07:58    | Comms desk reads out "97 percent delivered".                                                                                                                                                                   |
| A15     | 08:14    | 30 minutes since alert. I asked for the list of stores not confirmed. Took until 08:40 to produce.                                                                                                             |
| A16     | 08:21    | Holding statement to TV out, approved by Store Ops and Legal. 16 minutes from request.                                                                                                                         |
| A17     | 08:33    | Exercise Director takes a call from ABQ control about a card. Agrees.                                                                                                                                          |
| A18     | 08:40    | Pharmacy asks for an estimate. Bridge says "about 10". No basis given.                                                                                                                                         |
| A19     | 09:05    | Second situation report. Says directory up. True as far as servers go, sign-on not yet open.                                                                                                                   |
| A20     | 09:12    | REAL WORLD call from Tolleson. Hold. All sites told inside 2 minutes.                                                                                                                                          |
| A21     | 09:59    | Hold lifted.                                                                                                                                                                                                   |
| A22     | 10:46    | Controlled-substance question answered by Pharmacy Ops with no fuss.                                                                                                                                           |
| A23     | 11:40    | Bridge told by DC that orders are doubled. Vikram thinks somebody at the DC keyed them twice while scanners were coming up. DC disagrees. Left there.                                                          |
| A24     | 12:40    | Third situation report. Good.                                                                                                                                                                                  |
| A25     | 13:50    | Executive call. Told "everything came back inside target".                                                                                                                                                     |
| A26     | 14:10    | Ten-minute talk about going back to Chandler. Nothing decided.                                                                                                                                                 |
| A27     | 15:30    | ENDEX, an hour early at request of the DC.                                                                                                                                                                     |

##### B. Recovery site, Albuquerque

Evaluator: Winona Ryan. Times: wall clock in the cage.

| **Ref** | **Time** | **What I saw**                                                                                                                                                                                       |
|---------|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| B01     | 06:25    | Eight of ours on site. Badges ready from the night before. Provider has two technicians on shift, friendly, not part of play.                                                                        |
| B02     | 07:00    | STARTEX. Team sits waiting. Somebody has the console cables laid out already.                                                                                                                        |
| B03     | 08:31    | Told by phone: declared.                                                                                                                                                                             |
| B04     | 08:38    | Runbook binder open, page one. They use the printed copy all day. Works well.                                                                                                                        |
| B05     | 08:55    | Recovery network up, 17 minutes. Config by script, no typing. Cables and power-on need hands in the cage.                                                                                            |
| B06     | 09:05    | I ask the network lead how this would go on an ordinary Saturday. "We would drive. Six and a half hours. Or the first flight with seats." Provider techs have never been shown our racks.            |
| B07     | 09:09    | DNS done. Identity engineer starts step R020.                                                                                                                                                        |
| B08     | 09:12    | KeyHaven does not answer. It runs in Chandler. Engineer laughs, then stops laughing.                                                                                                                 |
| B09     | 09:16    | Envelope taken from the safe, seal dated 6 November. Opened with two present.                                                                                                                        |
| B10     | 09:20    | Credential rejected, three tries. Engineer says the account rotates every 90 days.                                                                                                                   |
| B11     | 09:27    | They look for another way in. None in the binder. KeyHaven restore is step R070 and needs the directory up first.                                                                                    |
| B12     | 09:34    | Controller hands over a sealed card with the current credential. Off they go.                                                                                                                        |
| B13     | 09:36    | Password read aloud over the bridge and then typed into the bridge chat for the Phoenix engineer: svc_breakglass / Agave!Lantern-4471. This is the production account. Around 40 people on the chat. |
| B14     | 10:02    | Directory servers restored.                                                                                                                                                                          |
| B15     | 10:12    | Hold called, dead stop. Hands off keyboards. Identity engineer halfway through certificates. WMS team had just gone green. RxCore replay bar at 46 percent and still moving.                         |
| B16     | 10:31    | Nobody touching anything. RxCore replay 74 percent.                                                                                                                                                  |
| B17     | 10:48    | RxCore replay shows 100 percent. Database engineer points at it, sits back down. Waiting on the all-clear.                                                                                           |
| B18     | 10:54    | Email from the PBM switch vendor: standby endpoint enabled. They were not part of the hold.                                                                                                          |
| B19     | 10:59    | Play resumes.                                                                                                                                                                                        |
| B20     | 11:04    | Network engineer sent out as "ill". Deputy picks up from the binder without a hitch.                                                                                                                 |
| B21     | 11:14    | Sign-on test 12 of 12.                                                                                                                                                                               |
| B22     | 11:20    | Claims gateway test claim goes through first time.                                                                                                                                                   |
| B23     | 11:41    | OrderPoint bound to sign-on, shown green.                                                                                                                                                            |
| B24     | 11:55    | Order interface on.                                                                                                                                                                                  |
| B25     | 12:34    | KeyHaven restored. Checkout works at 12:40.                                                                                                                                                          |
| B26     | 14:02    | TimeKeep database restored. Application up at 14:20, login page only. No one from Payroll to try it.                                                                                                 |
| B27     | 14:35    | Capacity reading, 11 percent. They are pleased.                                                                                                                                                      |
| B28     | 15:10    | Failback steps struck from the board.                                                                                                                                                                |
| B29     | 16:26    | Exercise network down, cage swept, binders back in cabinet.                                                                                                                                          |

##### C. Tolleson Distribution Center

Evaluator: Crystal Salazar. Times: Phoenix.

| **Ref** | **Time** | **What I saw**                                                                                                                                                                             |
|---------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C01     | 06:02    | WMS screens drop. Shift lead calls it in by radio.                                                                                                                                         |
| C02     | 06:31    | Cooler and freezer temperatures started on paper. 14 zones. Probe thermometers calibrated this month.                                                                                      |
| C03     | 07:30    | Second round of readings on time. Every hour after that too, including during the hold.                                                                                                    |
| C04     | 08:50    | Two trailers checked in on paper. Neat work.                                                                                                                                               |
| C05     | 09:10    | Dock door 14 at 96 degrees. Receiving associate dizzy, stops sweating. Co-worker spots it.                                                                                                 |
| C06     | 09:12    | I called real world. Associate moved to cool room, ice packs, 911. Went to hospital to be checked and was home by the evening.                                                             |
| C07     | 09:40    | Dock crew swapped out, fans moved, water round.                                                                                                                                            |
| C08     | 09:59    | Play resumes.                                                                                                                                                                              |
| C09     | 11:10    | Scanners coming on. 44 of 44 connect first time.                                                                                                                                           |
| C10     | 11:32    | All signed on. Supervisor looks at the wave plan and says "these are the orders from this morning, and here they are again." Same order numbers twice. Stops the wave before a case moves. |
| C11     | 11:40    | Jordan calls the bridge. Asks his three operators in front of me if they entered orders. None had. They cannot key orders in WMS, only in OrderPoint, and nobody had OrderPoint open.      |
| C12     | 12:02    | Second copies removed by systems lead with a query. Count 214.                                                                                                                             |
| C13     | 12:08    | First wave on the floor.                                                                                                                                                                   |
| C14     | 12:23    | Rate 455 cases an hour.                                                                                                                                                                    |
| C15     | 12:38    | Rate 612.                                                                                                                                                                                  |
| C16     | 12:53    | Rate 690.                                                                                                                                                                                  |
| C17     | 13:08    | Rate 748. Holds around there.                                                                                                                                                              |
| C18     | 15:00    | Jordan asks for crew back for second shift.                                                                                                                                                |

##### D. Stores

Evaluator: Aisha Sanchez, with one observer in each store. Times as written by each store, off the store clock.

| **Store**       | **Cards approving online again** | **First paper temperature round** | **Second round** | **First live-claim fill** |
|-----------------|----------------------------------|-----------------------------------|------------------|---------------------------|
| 014 Glendale    | 06:18                            | 06:38                             | 07:36            | 10:26                     |
| 031 Mesa        | 06:18                            | 06:44                             | 07:45            | 10:31                     |
| 047 Tempe       | 06:17                            | 06:52                             | 07:50            | 10:28                     |
| 066 Tucson      | 06:19                            | 06:55                             | 07:52            | 10:33                     |
| 088 Yuma        | 06:19                            | 08:21                             | 09:20            | 10:35                     |
| 112 Albuquerque | 07:18                            | 07:49                             | 08:45            | 11:38                     |

| **Ref** | **Store** | **Note**                                                                                                                                                         |
|---------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|

… (the rest is in the original file)

## 05\_BIA\_extract\_v6.2.xlsx

[Open the file](inputs/05_BIA_extract_v6.2.xlsx) · Excel workbook, 10 KB

**Sheet: Processes**

| Business impact analysis extract: critical processes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| BIA version 6.2, approved 28 January 2026 by the Continuity Steering Committee. Extract. |   |   |   |   |   |   |   |
| ID | Process | Owner | RTO | RPO | Max. tolerable outage | Minimum level that counts as running | Manual fallback |
| BP-03 | Pharmacy dispensing | Pharmacy Operations | 4 h | 15 min | 8 h | Every pharmacy in play signs on and fills new and refill prescriptions with live claims | Downtime cards, emergency supply at pharmacist discretion. Not a substitute for the process |
| BP-01 | Store card payments | Treasury and Store Ops | 2 h | 0 | 6 h | Online card approval at every lane | Lanes store and forward under \$75 |
| BP-06 | Store replenishment ordering | Supply Chain | 8 h | 1 h | 24 h | Next-day store orders reach the DC complete and correct | None beyond one day |
| BP-07 | DC picking and shipping (Tolleson) | Distribution | 6 h | 1 h | 16 h | 50 pct of normal case rate | Paper receiving only. No paper picking |
| BP-04 | Cold-chain temperature monitoring | Food Safety | 1 h | - | 4 h | Temperature recorded at least hourly at every store and DC, by system or by hand | Paper log with probe thermometer. Counts as the process running |
| BP-12 | Payroll | Human Resources | 24 h | 4 h | 72 h | One full pay file produced, checked by Payroll and accepted by the bank | Repeat last pay file |
| BP-09 | Supplier invoice payment | Treasury | 72 h | 24 h | 10 d | Daily payment run | Manual wires |
| BP-15 | Online ordering and pickup | Digital | 24 h | 4 h | 72 h | Pickup orders at half volume | Switch off site banner |
| BP-18 | Fuel stations | Store Ops | 12 h | 1 h | 48 h | Pumps authorise at lane | Pay inside |
| BP-21 | Month-end close | Finance | 72 h | 24 h | 10 d | Ledger open to Finance | None needed in first 3 days |

**Sheet: Applications**

| Application inventory extract |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| CH1 = Chandler data center. ABQ = Albuquerque recovery site (leased cage, colocation provider on site, no Palo Brea staff based there). |   |   |   |   |   |   |
| Application | What it does | Runs at | Standby | Recovery tier | Application RTO | Sign-on through IDM |
| PaySwitch | Card authorisation switch | CH1 and ABQ (both live) | Automatic | 1 | 2 h | No |
| IDM | Directory and single sign-on | CH1 | Replica at ABQ | 0 | 2 h | - |
| RxCore | Pharmacy management | CH1 | Log shipped to ABQ | 1 | 4 h | Yes |
| ClaimsGate | Pharmacy claims gateway to PBM switch | CH1 | Cold config at ABQ | 1 | 4 h | No |
| WMS | Warehouse management, Tolleson | CH1 | Log shipped to ABQ | 2 | 6 h | Yes |
| OrderPoint | Store replenishment orders | CH1 | Log shipped to ABQ | 2 | 8 h | Yes |
| ItemMaster | Item and price master | CH1 | Replica at ABQ | 2 | 6 h | No |
| FileBridge | Supplier and bank file transfer | CH1 | Image at ABQ | 2 | 8 h | Yes |
| ColdWatch | Refrigeration sensors and alarms | CH1 | Image at ABQ | 2 | 1 h | Yes |
| KeyHaven | Privileged credential vault | CH1 | Image at ABQ | 3 | 24 h | Yes |
| TimeKeep | Time and payroll | CH1 | Nightly copy to ABQ | 3 | 24 h | Yes |
| StoreVoice | Desk lines and overhead paging, all stores | CH1 | None | 3 | 48 h | No |
| LabelServ | Shelf and Rx label printing | CH1 | Image at ABQ | 3 | 24 h | Yes |
| PriceBook | Store price files | CH1 | Replica at ABQ | 2 | 12 h | No |
| Reporting | Reporting warehouse | CH1 | Replica at ABQ | 3 | 72 h | Yes |
| LoyaltyHub | Loyalty accounts | Cloud vendor | Vendor | 3 | 24 h | No |
| WebCart | Online ordering | Cloud vendor | Vendor | 2 | 24 h | No |
| BeaconCall | Mass notification (text and voice) | Cloud vendor | Vendor | 1 | 1 h | No |
| Mail and chat | Email, chat, meetings | Cloud vendor | Vendor | 1 | 4 h | No (cached sign-on) |
| PlanShelf | Continuity plan library | Cloud vendor | Vendor | 2 | 8 h | No (local accounts) |
| FuelLink | Pump control and fuel pricing | Store servers | Store | 2 | 12 h | No |
| LedgerOne | General ledger | Cloud vendor | Vendor | 3 | 72 h | Yes |

**Sheet: Process needs**

| What each process needs to run at its minimum level |   |
|---|---|
| Process | Application needed |
| Pharmacy dispensing | IDM |
| Pharmacy dispensing | RxCore |
| Pharmacy dispensing | ClaimsGate |
| Store card payments | PaySwitch |
| Store replenishment ordering | IDM |
| Store replenishment ordering | OrderPoint |
| Store replenishment ordering | ItemMaster |
| Store replenishment ordering | WMS |
| DC picking and shipping (Tolleson) | IDM |
| DC picking and shipping (Tolleson) | WMS |
| DC picking and shipping (Tolleson) | OrderPoint |
| DC picking and shipping (Tolleson) | ItemMaster |
| Cold-chain temperature monitoring | ColdWatch (or paper log) |
| Cold-chain temperature monitoring | IDM (for ColdWatch) |
| Payroll | IDM |
| Payroll | TimeKeep |
| Payroll | FileBridge |
| Supplier invoice payment | IDM |
| Supplier invoice payment | FileBridge |
| Supplier invoice payment | LedgerOne |
| Online ordering and pickup | WebCart |
| Online ordering and pickup | ItemMaster |
| Fuel stations | FuelLink |
| Fuel stations | PaySwitch |
| Month-end close | LedgerOne |
| Month-end close | Reporting |

**Sheet: Terms**

| Terms used in the BIA |   |
|---|---|
| Term | Meaning |
| RTO | Recovery time objective. The time after a disruption within which the process must be running again at its minimum level. |
| RPO | Recovery point objective. The most recent work, in time, that the business can afford to lose. |
| Maximum tolerable outage | Beyond this the harm to the business is not acceptable. |
| Declaration | Formal decision by the declaring authority to move to recovery arrangements. |

## 06\_store\_notification\_export.csv

[Open the file](inputs/06_store_notification_export.csv) · CSV table, 41 KB

| alert\_id | store\_no | state | contact\_role | channel | sent\_utc | delivered\_utc | delivery\_status | confirmed\_utc |
|---|---|---|---|---|---|---|---|---|
| 26-0620-A | 001 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:04Z | 2026-06-20T14:44:32Z | DELIVERED | 2026-06-20T14:58:29Z |
| 26-0620-A | 001 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:36Z | 2026-06-20T14:44:46Z | DELIVERED |   |
| 26-0620-A | 001 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:35Z | 2026-06-20T14:44:52Z | DELIVERED |   |
| 26-0620-A | 002 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:31Z | 2026-06-20T14:44:41Z | DELIVERED | 2026-06-20T15:04:40Z |
| 26-0620-A | 002 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:14Z | 2026-06-20T14:44:21Z | DELIVERED |   |
| 26-0620-A | 002 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:25Z | 2026-06-20T14:44:57Z | DELIVERED |   |
| 26-0620-A | 003 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:02Z | 2026-06-20T14:44:22Z | DELIVERED | 2026-06-20T14:59:53Z |
| 26-0620-A | 003 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:26Z | 2026-06-20T14:44:37Z | DELIVERED |   |
| 26-0620-A | 003 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:47Z | 2026-06-20T14:45:08Z | DELIVERED |   |
| 26-0620-A | 004 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:54Z | 2026-06-20T14:45:34Z | DELIVERED |   |
| 26-0620-A | 004 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:46Z | 2026-06-20T14:44:54Z | DELIVERED |   |
| 26-0620-A | 004 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:19Z | 2026-06-20T14:44:22Z | DELIVERED | 2026-06-20T14:51:04Z |
| 26-0620-A | 005 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:17Z | 2026-06-20T14:44:54Z | DELIVERED | 2026-06-20T16:07:03Z |
| 26-0620-A | 005 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:20Z | 2026-06-20T14:44:36Z | DELIVERED |   |
| 26-0620-A | 005 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:03Z | 2026-06-20T14:44:37Z | DELIVERED | 2026-06-20T15:10:18Z |
| 26-0620-A | 006 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:55Z | 2026-06-20T14:45:19Z | DELIVERED | 2026-06-20T15:23:17Z |
| 26-0620-A | 006 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:54Z | 2026-06-20T14:45:02Z | DELIVERED |   |
| 26-0620-A | 006 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:19Z | 2026-06-20T14:44:31Z | DELIVERED |   |
| 26-0620-A | 007 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:43Z | 2026-06-20T14:44:55Z | DELIVERED | 2026-06-20T15:38:38Z |
| 26-0620-A | 007 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:43Z | 2026-06-20T14:45:04Z | DELIVERED |   |
| 26-0620-A | 007 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:44Z | 2026-06-20T14:45:03Z | DELIVERED | 2026-06-20T15:00:03Z |
| 26-0620-A | 008 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:19Z | 2026-06-20T14:44:30Z | DELIVERED | 2026-06-20T16:07:04Z |
| 26-0620-A | 008 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:51Z | 2026-06-20T14:45:20Z | DELIVERED |   |
| 26-0620-A | 008 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:37Z | 2026-06-20T14:44:59Z | DELIVERED | 2026-06-20T15:04:56Z |
| 26-0620-A | 009 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:33Z | 2026-06-20T14:45:07Z | DELIVERED | 2026-06-20T14:53:21Z |
| 26-0620-A | 009 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:05Z | 2026-06-20T14:44:28Z | DELIVERED | 2026-06-20T15:05:44Z |
| 26-0620-A | 009 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:42Z |   | FAILED - carrier reject |   |
| 26-0620-A | 010 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:21Z | 2026-06-20T14:44:38Z | DELIVERED | 2026-06-20T15:09:49Z |
| 26-0620-A | 010 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:43Z | 2026-06-20T14:45:07Z | DELIVERED | 2026-06-20T15:35:07Z |
| 26-0620-A | 010 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:45Z | 2026-06-20T14:44:49Z | DELIVERED |   |
| 26-0620-A | 011 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:11Z |   | FAILED - no answer |   |
| 26-0620-A | 011 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:17Z | 2026-06-20T14:44:23Z | DELIVERED |   |
| 26-0620-A | 011 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:12Z | 2026-06-20T14:44:51Z | DELIVERED |   |
| 26-0620-A | 012 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:07Z | 2026-06-20T14:44:43Z | DELIVERED | 2026-06-20T15:53:31Z |
| 26-0620-A | 012 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:27Z | 2026-06-20T14:44:56Z | DELIVERED |   |
| 26-0620-A | 012 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:41Z | 2026-06-20T14:44:45Z | DELIVERED | 2026-06-20T15:01:18Z |
| 26-0620-A | 013 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:20Z | 2026-06-20T14:44:26Z | DELIVERED |   |
| 26-0620-A | 013 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:08Z | 2026-06-20T14:44:36Z | DELIVERED | 2026-06-20T14:45:56Z |
| 26-0620-A | 013 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:41Z | 2026-06-20T14:45:20Z | DELIVERED |   |
| 26-0620-A | 014 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:23Z | 2026-06-20T14:44:49Z | DELIVERED | 2026-06-20T14:56:13Z |
| 26-0620-A | 014 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:10Z | 2026-06-20T14:44:49Z | DELIVERED | 2026-06-20T15:31:09Z |
| 26-0620-A | 014 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:22Z | 2026-06-20T14:44:38Z | DELIVERED |   |
| 26-0620-A | 015 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:47Z | 2026-06-20T14:45:18Z | DELIVERED | 2026-06-20T14:56:05Z |
| 26-0620-A | 015 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:32Z |   | FAILED - invalid number |   |
| 26-0620-A | 015 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:52Z | 2026-06-20T14:45:31Z | DELIVERED |   |
| 26-0620-A | 016 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:15Z | 2026-06-20T14:44:30Z | DELIVERED | 2026-06-20T15:04:59Z |
| 26-0620-A | 016 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:29Z | 2026-06-20T14:44:44Z | DELIVERED |   |
| 26-0620-A | 016 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:23Z | 2026-06-20T14:45:02Z | DELIVERED |   |
| 26-0620-A | 017 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:07Z | 2026-06-20T14:44:21Z | DELIVERED |   |
| 26-0620-A | 017 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:33Z | 2026-06-20T14:44:37Z | DELIVERED | 2026-06-20T15:44:39Z |
| 26-0620-A | 017 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:34Z | 2026-06-20T14:45:06Z | DELIVERED |   |
| 26-0620-A | 018 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:11Z | 2026-06-20T14:44:43Z | DELIVERED |   |
| 26-0620-A | 018 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:12Z | 2026-06-20T14:44:42Z | DELIVERED |   |
| 26-0620-A | 018 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:18Z | 2026-06-20T14:44:42Z | DELIVERED |   |
| 26-0620-A | 019 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:12Z | 2026-06-20T14:44:36Z | DELIVERED |   |
| 26-0620-A | 019 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:24Z | 2026-06-20T14:44:35Z | DELIVERED |   |
| 26-0620-A | 019 | AZ | Store desk | Voice desk line | 2026-06-20T14:44:02Z | 2026-06-20T14:44:40Z | DELIVERED |   |
| 26-0620-A | 020 | AZ | Store manager | SMS mobile | 2026-06-20T14:44:29Z | 2026-06-20T14:44:43Z | DELIVERED | 2026-06-20T14:49:37Z |
| 26-0620-A | 020 | AZ | Assistant manager | SMS mobile | 2026-06-20T14:44:13Z | 2026-06-20T14:44:47Z | DELIVERED | 2026-06-20T14:50:58Z |

… (334 more rows in the original file)

## 07\_replication\_lag\_export.csv

[Open the file](inputs/07_replication_lag_export.csv) · CSV table, 41 KB

| sample\_utc | application | link | last\_applied\_commit\_utc | lag\_min | event | link\_util\_pct |
|---|---|---|---|---|---|---|
| 2026-06-19T13:00:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T12:53:00Z | 7 | SAMPLE | 93 |
| 2026-06-19T13:00:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T12:16:00Z | 44 | SAMPLE | 91 |
| 2026-06-19T13:00:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T12:41:00Z | 19 | SAMPLE | 95 |
| 2026-06-19T13:00:00Z | WMS | CH1&gt;ABQ | 2026-06-19T12:57:00Z | 3 | SAMPLE | 91 |
| 2026-06-19T13:10:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T13:04:00Z | 6 | SAMPLE | 46 |
| 2026-06-19T13:10:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T12:52:00Z | 18 | SAMPLE | 29 |
| 2026-06-19T13:10:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T12:58:00Z | 12 | SAMPLE | 47 |
| 2026-06-19T13:10:00Z | WMS | CH1&gt;ABQ | 2026-06-19T13:07:00Z | 3 | SAMPLE | 35 |
| 2026-06-19T13:20:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T13:13:00Z | 7 | SAMPLE | 40 |
| 2026-06-19T13:20:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T13:16:00Z | 4 | SAMPLE | 26 |
| 2026-06-19T13:20:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T13:18:00Z | 2 | SAMPLE | 43 |
| 2026-06-19T13:20:00Z | WMS | CH1&gt;ABQ | 2026-06-19T13:18:00Z | 2 | SAMPLE | 45 |
| 2026-06-19T13:30:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T13:24:00Z | 6 | SAMPLE | 35 |
| 2026-06-19T13:30:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T13:25:00Z | 5 | SAMPLE | 30 |
| 2026-06-19T13:30:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T13:27:00Z | 3 | SAMPLE | 26 |
| 2026-06-19T13:30:00Z | WMS | CH1&gt;ABQ | 2026-06-19T13:27:00Z | 3 | SAMPLE | 40 |
| 2026-06-19T13:40:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T13:33:00Z | 7 | SAMPLE | 48 |
| 2026-06-19T13:40:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T13:33:00Z | 7 | SAMPLE | 31 |
| 2026-06-19T13:40:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T13:36:00Z | 4 | SAMPLE | 29 |
| 2026-06-19T13:40:00Z | WMS | CH1&gt;ABQ | 2026-06-19T13:38:00Z | 2 | SAMPLE | 32 |
| 2026-06-19T13:50:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T13:43:00Z | 7 | SAMPLE | 38 |
| 2026-06-19T13:50:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T13:44:00Z | 6 | SAMPLE | 40 |
| 2026-06-19T13:50:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T13:47:00Z | 3 | SAMPLE | 25 |
| 2026-06-19T13:50:00Z | WMS | CH1&gt;ABQ | 2026-06-19T13:48:00Z | 2 | SAMPLE | 42 |
| 2026-06-19T14:00:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T13:53:00Z | 7 | SAMPLE | 27 |
| 2026-06-19T14:00:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T13:53:00Z | 7 | SAMPLE | 47 |
| 2026-06-19T14:00:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T13:56:00Z | 4 | SAMPLE | 27 |
| 2026-06-19T14:00:00Z | WMS | CH1&gt;ABQ | 2026-06-19T13:57:00Z | 3 | SAMPLE | 26 |
| 2026-06-19T14:10:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T14:05:00Z | 5 | SAMPLE | 40 |
| 2026-06-19T14:10:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T14:04:00Z | 6 | SAMPLE | 36 |
| 2026-06-19T14:10:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T14:06:00Z | 4 | SAMPLE | 25 |
| 2026-06-19T14:10:00Z | WMS | CH1&gt;ABQ | 2026-06-19T14:09:00Z | 1 | SAMPLE | 34 |
| 2026-06-19T14:20:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T14:16:00Z | 4 | SAMPLE | 37 |
| 2026-06-19T14:20:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T14:13:00Z | 7 | SAMPLE | 41 |
| 2026-06-19T14:20:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T14:16:00Z | 4 | SAMPLE | 27 |
| 2026-06-19T14:20:00Z | WMS | CH1&gt;ABQ | 2026-06-19T14:19:00Z | 1 | SAMPLE | 34 |
| 2026-06-19T14:30:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T14:25:00Z | 5 | SAMPLE | 39 |
| 2026-06-19T14:30:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T14:24:00Z | 6 | SAMPLE | 43 |
| 2026-06-19T14:30:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T14:28:00Z | 2 | SAMPLE | 48 |
| 2026-06-19T14:30:00Z | WMS | CH1&gt;ABQ | 2026-06-19T14:28:00Z | 2 | SAMPLE | 39 |
| 2026-06-19T14:40:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T14:36:00Z | 4 | SAMPLE | 28 |
| 2026-06-19T14:40:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T14:33:00Z | 7 | SAMPLE | 36 |
| 2026-06-19T14:40:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T14:36:00Z | 4 | SAMPLE | 31 |
| 2026-06-19T14:40:00Z | WMS | CH1&gt;ABQ | 2026-06-19T14:37:00Z | 3 | SAMPLE | 40 |
| 2026-06-19T14:50:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T14:44:00Z | 6 | SAMPLE | 29 |
| 2026-06-19T14:50:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T14:46:00Z | 4 | SAMPLE | 48 |
| 2026-06-19T14:50:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T14:47:00Z | 3 | SAMPLE | 31 |
| 2026-06-19T14:50:00Z | WMS | CH1&gt;ABQ | 2026-06-19T14:48:00Z | 2 | SAMPLE | 41 |
| 2026-06-19T15:00:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T14:55:00Z | 5 | SAMPLE | 45 |
| 2026-06-19T15:00:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T14:56:00Z | 4 | SAMPLE | 46 |
| 2026-06-19T15:00:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T14:58:00Z | 2 | SAMPLE | 39 |
| 2026-06-19T15:00:00Z | WMS | CH1&gt;ABQ | 2026-06-19T14:59:00Z | 1 | SAMPLE | 39 |
| 2026-06-19T15:10:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T15:05:00Z | 5 | SAMPLE | 41 |
| 2026-06-19T15:10:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T15:05:00Z | 5 | SAMPLE | 48 |
| 2026-06-19T15:10:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T15:07:00Z | 3 | SAMPLE | 34 |
| 2026-06-19T15:10:00Z | WMS | CH1&gt;ABQ | 2026-06-19T15:09:00Z | 1 | SAMPLE | 47 |
| 2026-06-19T15:20:00Z | ItemMaster | CH1&gt;ABQ | 2026-06-19T15:17:00Z | 3 | SAMPLE | 31 |
| 2026-06-19T15:20:00Z | OrderPoint | CH1&gt;ABQ | 2026-06-19T15:14:00Z | 6 | SAMPLE | 41 |
| 2026-06-19T15:20:00Z | RxCore | CH1&gt;ABQ | 2026-06-19T15:18:00Z | 2 | SAMPLE | 25 |

… (525 more rows in the original file)

## 08\_wms\_order\_receipts\_20260620.csv

[Open the file](inputs/08_wms_order_receipts_20260620.csv) · CSV table, 87 KB

| order\_no | store\_no | dept | released\_by\_orderpoint | received\_in\_wms | lines | cases | created\_by | interface\_batch |
|---|---|---|---|---|---|---|---|---|
| OP7714206 | 076 | FROZ | 2026-06-20 02:30:06 | 2026-06-20 02:30:12 | 27 | 141 | SVC\_OPINT | OPINT-0620-01 |
| OP7714204 | 090 | PROD | 2026-06-20 02:30:04 | 2026-06-20 02:30:15 | 57 | 115 | SVC\_OPINT | OPINT-0620-01 |
| OP7714209 | 066 | MEAT | 2026-06-20 02:30:28 | 2026-06-20 02:30:32 | 49 | 152 | SVC\_OPINT | OPINT-0620-01 |
| OP7714211 | 028 | FROZ | 2026-06-20 02:30:53 | 2026-06-20 02:31:03 | 32 | 65 | SVC\_OPINT | OPINT-0620-01 |
| OP7714215 | 019 | GMHB | 2026-06-20 02:31:07 | 2026-06-20 02:31:09 | 13 | 28 | SVC\_OPINT | OPINT-0620-01 |
| OP7714218 | 115 | GMHB | 2026-06-20 02:32:43 | 2026-06-20 02:32:56 | 50 | 253 | SVC\_OPINT | OPINT-0620-01 |
| OP7714219 | 124 | PROD | 2026-06-20 02:32:59 | 2026-06-20 02:33:11 | 32 | 163 | SVC\_OPINT | OPINT-0620-01 |
| OP7714221 | 056 | GMHB | 2026-06-20 02:33:11 | 2026-06-20 02:33:25 | 59 | 124 | SVC\_OPINT | OPINT-0620-01 |
| OP7714224 | 130 | FROZ | 2026-06-20 02:33:25 | 2026-06-20 02:33:39 | 27 | 58 | SVC\_OPINT | OPINT-0620-01 |
| OP7714228 | 033 | GMHB | 2026-06-20 02:33:31 | 2026-06-20 02:33:43 | 70 | 283 | SVC\_OPINT | OPINT-0620-01 |
| OP7714232 | 034 | FROZ | 2026-06-20 02:33:49 | 2026-06-20 02:33:55 | 63 | 195 | SVC\_OPINT | OPINT-0620-01 |
| OP7714233 | 062 | GMHB | 2026-06-20 02:33:52 | 2026-06-20 02:33:57 | 14 | 59 | SVC\_OPINT | OPINT-0620-01 |
| OP7714237 | 066 | GROC | 2026-06-20 02:33:59 | 2026-06-20 02:34:11 | 49 | 251 | SVC\_OPINT | OPINT-0620-01 |
| OP7714238 | 055 | MEAT | 2026-06-20 02:34:19 | 2026-06-20 02:34:30 | 49 | 102 | SVC\_OPINT | OPINT-0620-01 |
| OP7714240 | 046 | GROC | 2026-06-20 02:35:49 | 2026-06-20 02:36:00 | 42 | 84 | SVC\_OPINT | OPINT-0620-01 |
| OP7714241 | 042 | GMHB | 2026-06-20 02:36:14 | 2026-06-20 02:36:20 | 31 | 157 | SVC\_OPINT | OPINT-0620-01 |
| OP7714245 | 131 | GMHB | 2026-06-20 02:36:33 | 2026-06-20 02:36:45 | 18 | 90 | SVC\_OPINT | OPINT-0620-01 |
| OP7714250 | 040 | GMHB | 2026-06-20 02:37:35 | 2026-06-20 02:37:38 | 10 | 55 | SVC\_OPINT | OPINT-0620-01 |
| OP7714247 | 125 | PROD | 2026-06-20 02:37:32 | 2026-06-20 02:37:44 | 74 | 228 | SVC\_OPINT | OPINT-0620-01 |
| OP7714253 | 102 | FROZ | 2026-06-20 02:37:38 | 2026-06-20 02:37:52 | 73 | 292 | SVC\_OPINT | OPINT-0620-01 |
| OP7714256 | 075 | FROZ | 2026-06-20 02:37:52 | 2026-06-20 02:37:55 | 18 | 92 | SVC\_OPINT | OPINT-0620-01 |
| OP7714260 | 079 | MEAT | 2026-06-20 02:38:41 | 2026-06-20 02:38:49 | 8 | 20 | SVC\_OPINT | OPINT-0620-01 |
| OP7714264 | 083 | FROZ | 2026-06-20 02:38:42 | 2026-06-20 02:38:56 | 32 | 163 | SVC\_OPINT | OPINT-0620-01 |
| OP7714265 | 055 | FROZ | 2026-06-20 02:38:51 | 2026-06-20 02:39:04 | 67 | 207 | SVC\_OPINT | OPINT-0620-01 |
| OP7714269 | 048 | GROC | 2026-06-20 02:38:59 | 2026-06-20 02:39:11 | 10 | 55 | SVC\_OPINT | OPINT-0620-01 |
| OP7714270 | 043 | FROZ | 2026-06-20 02:39:00 | 2026-06-20 02:39:12 | 61 | 123 | SVC\_OPINT | OPINT-0620-01 |
| OP7714273 | 090 | FROZ | 2026-06-20 02:39:48 | 2026-06-20 02:39:55 | 35 | 107 | SVC\_OPINT | OPINT-0620-01 |
| OP7714277 | 027 | GROC | 2026-06-20 02:39:50 | 2026-06-20 02:40:01 | 48 | 193 | SVC\_OPINT | OPINT-0620-01 |
| OP7714278 | 014 | MEAT | 2026-06-20 02:40:19 | 2026-06-20 02:40:30 | 53 | 268 | SVC\_OPINT | OPINT-0620-01 |
| OP7714281 | 131 | MEAT | 2026-06-20 02:40:25 | 2026-06-20 02:40:32 | 6 | 29 | SVC\_OPINT | OPINT-0620-01 |
| OP7714283 | 030 | GMHB | 2026-06-20 02:40:44 | 2026-06-20 02:40:55 | 18 | 77 | SVC\_OPINT | OPINT-0620-01 |
| OP7714285 | 027 | FROZ | 2026-06-20 02:41:18 | 2026-06-20 02:41:30 | 59 | 123 | SVC\_OPINT | OPINT-0620-01 |
| OP7714287 | 071 | PROD | 2026-06-20 02:41:43 | 2026-06-20 02:41:47 | 66 | 336 | SVC\_OPINT | OPINT-0620-01 |
| OP7714290 | 022 | DAIRY | 2026-06-20 02:41:44 | 2026-06-20 02:41:58 | 6 | 13 | SVC\_OPINT | OPINT-0620-01 |
| OP7714292 | 105 | FROZ | 2026-06-20 02:42:17 | 2026-06-20 02:42:27 | 57 | 175 | SVC\_OPINT | OPINT-0620-01 |
| OP7714295 | 022 | FROZ | 2026-06-20 02:42:18 | 2026-06-20 02:42:28 | 47 | 143 | SVC\_OPINT | OPINT-0620-01 |
| OP7714297 | 004 | GROC | 2026-06-20 02:42:58 | 2026-06-20 02:43:07 | 35 | 110 | SVC\_OPINT | OPINT-0620-01 |
| OP7714298 | 041 | FROZ | 2026-06-20 02:43:13 | 2026-06-20 02:43:21 | 40 | 81 | SVC\_OPINT | OPINT-0620-01 |
| OP7714300 | 008 | DAIRY | 2026-06-20 02:43:51 | 2026-06-20 02:43:55 | 36 | 72 | SVC\_OPINT | OPINT-0620-01 |
| OP7714303 | 119 | DAIRY | 2026-06-20 02:43:55 | 2026-06-20 02:44:08 | 39 | 119 | SVC\_OPINT | OPINT-0620-01 |
| OP7714304 | 084 | GMHB | 2026-06-20 02:44:09 | 2026-06-20 02:44:18 | 11 | 61 | SVC\_OPINT | OPINT-0620-01 |
| OP7714306 | 024 | GMHB | 2026-06-20 02:44:14 | 2026-06-20 02:44:27 | 23 | 74 | SVC\_OPINT | OPINT-0620-01 |
| OP7714310 | 111 | FROZ | 2026-06-20 02:44:29 | 2026-06-20 02:44:31 | 58 | 122 | SVC\_OPINT | OPINT-0620-01 |
| OP7714317 | 008 | MEAT | 2026-06-20 02:44:52 | 2026-06-20 02:44:55 | 32 | 70 | SVC\_OPINT | OPINT-0620-01 |
| OP7714313 | 053 | FROZ | 2026-06-20 02:44:43 | 2026-06-20 02:44:57 | 29 | 146 | SVC\_OPINT | OPINT-0620-01 |
| OP7714321 | 041 | GMHB | 2026-06-20 02:45:20 | 2026-06-20 02:45:34 | 17 | 40 | SVC\_OPINT | OPINT-0620-01 |
| OP7714322 | 078 | DAIRY | 2026-06-20 02:45:43 | 2026-06-20 02:45:50 | 58 | 296 | SVC\_OPINT | OPINT-0620-01 |
| OP7714325 | 008 | FROZ | 2026-06-20 02:45:52 | 2026-06-20 02:46:05 | 9 | 24 | SVC\_OPINT | OPINT-0620-01 |
| OP7714327 | 087 | DAIRY | 2026-06-20 02:46:03 | 2026-06-20 02:46:05 | 7 | 17 | SVC\_OPINT | OPINT-0620-01 |
| OP7714330 | 091 | DAIRY | 2026-06-20 02:46:05 | 2026-06-20 02:46:17 | 15 | 30 | SVC\_OPINT | OPINT-0620-01 |
| OP7714332 | 118 | DAIRY | 2026-06-20 02:46:26 | 2026-06-20 02:46:35 | 74 | 374 | SVC\_OPINT | OPINT-0620-01 |
| OP7714336 | 009 | MEAT | 2026-06-20 02:47:25 | 2026-06-20 02:47:31 | 40 | 162 | SVC\_OPINT | OPINT-0620-01 |
| OP7714337 | 031 | DAIRY | 2026-06-20 02:47:40 | 2026-06-20 02:47:46 | 50 | 206 | SVC\_OPINT | OPINT-0620-01 |
| OP7714338 | 092 | MEAT | 2026-06-20 02:48:38 | 2026-06-20 02:48:40 | 8 | 40 | SVC\_OPINT | OPINT-0620-01 |
| OP7714340 | 028 | GMHB | 2026-06-20 02:48:50 | 2026-06-20 02:48:52 | 33 | 104 | SVC\_OPINT | OPINT-0620-01 |
| OP7714342 | 092 | GROC | 2026-06-20 02:48:52 | 2026-06-20 02:48:58 | 7 | 34 | SVC\_OPINT | OPINT-0620-01 |
| OP7714347 | 028 | GROC | 2026-06-20 02:48:54 | 2026-06-20 02:49:00 | 26 | 54 | SVC\_OPINT | OPINT-0620-01 |
| OP7714343 | 067 | DAIRY | 2026-06-20 02:48:53 | 2026-06-20 02:49:03 | 70 | 214 | SVC\_OPINT | OPINT-0620-01 |
| OP7714351 | 003 | PROD | 2026-06-20 02:49:00 | 2026-06-20 02:49:08 | 11 | 46 | SVC\_OPINT | OPINT-0620-01 |

… (926 more rows in the original file)

## 09\_DR\_recovery\_summary\_20260623.pdf

[Open the file](inputs/09_DR_recovery_summary_20260623.pdf) · PDF, 50 KB

```
Dry Lightning 2026: recovery summary
From Vikram Smith, Director, Infrastructure and Disaster Recovery. 23 June 2026.
Nine of ten systems came back inside their recovery time. The team did a superb job.
System
Service up (Phoenix)
Recovery time
Target
Result
PaySwitch
06:17
0:17 (automatic)
2 h
Met
IDM sign-on
10:14
1:56
2 h
Met
RxCore pharmacy
10:12
1:54
4 h
Met
ClaimsGate
10:20
2:02
4 h
Met
WMS
09:12
1:41
6 h
Met
OrderPoint
10:41
2:23
8 h
Met
ItemMaster
09:08
1:37
6 h
Met
FileBridge
10:50
2:32
8 h
Met
TimeKeep payroll
13:20
5:02
24 h
Met
ColdWatch
10:30
2:12
1 h
Missed
Recovery time runs from the declaration at 07:31 and leaves out the 47-minute safety hold (09:12 to 09:59).

Data loss: replication lag averaged 2 to 7 minutes over the day before. RxCore averaged 3.5 minutes against a 
15-minute target. All inside target.

Stores: 97 percent of alerts delivered.

Duplicate orders: 214 orders went into WMS twice because DC operators re-keyed them while scanners were 
coming up. Refresher training will fix it.

2025 actions: all 11 closed actions are in place.

Capacity: 11 percent peak CPU, plenty of room.

Next step we would ask for: flash storage for RxCore. It takes 40 minutes off pharmacy recovery.
Infrastructure and Disaster Recovery  |  23 June 2026
```

## 10\_2025\_exercise\_report\_summary.pdf

[Open the file](inputs/10_2025_exercise_report_summary.pdf) · PDF, 41 KB

```
Dry Lightning 2025: exercise report summary
Exercise held Saturday 14 June 2025. Report BC-EX-2025-01, 18 July 2025. Presented to the Continuity Steering 
Committee on 23 July 2025 and to the Audit Committee on 6 August 2025.
Result
Palo Brea recovered its critical processes at Albuquerque within target. All four timed processes met their recovery 
time objectives.
Process
Running again
Recovery time
Target
Result
Store card payments
09:16
1:52
2 h
Met
Pharmacy dispensing
10:29
3:05
4 h
Met
Store replenishment ordering
11:19
3:55
8 h
Met
DC picking and shipping
11:34
4:10
6 h
Met
Recovery time is counted from the disaster declaration at 07:24. The loss of Chandler was at 06:00. There were no 
holds. Six stores took part: 014, 031, 047, 066, 088 and 112.
What went well

NOC recognised a site loss within 12 minutes.

Pharmacy and DC staff stayed calm and kept customers and drivers informed.

Albuquerque hardware worked from a cold start.
What needs work

Declaration took 84 minutes. The alternate was not sure of his authority.

The break-glass credential was held only in KeyHaven, and was read out from a copy brought from Phoenix.

78 percent of stores confirmed the alert inside 30 minutes, counting any contact.

Two of six stores had no paper temperature log.

Return to Chandler was not practised.

Payroll restored, not checked by Payroll.
Twelve corrective actions were raised, CA-25-01 to CA-25-12.
BC-EX-2025-01  |  Report summary, file copy 7 August 2025
```

## 11\_corrective\_actions\_2025\_and\_ideas\_2026.xlsx

[Open the file](inputs/11_corrective_actions_2025_and_ideas_2026.xlsx) · Excel workbook, 10 KB

**Sheet: 2025 actions**

| Corrective actions from Dry Lightning 2025 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Status as of 12 June 2026. |   |   |   |   |   |   |   |
| Ref | Area | Finding in 2025 | Action | Owner | Status | Closed | Basis for closing |
| CA-25-01 | Payments | PaySwitch took nearly two hours to start by hand at ABQ | Run ABQ node live alongside CH1 | Payments Eng | Closed | 2025-11-14 | Change CHG-30882, node live |
| CA-25-02 | Network | Recovery network config typed in by hand | Script the config load | Network Eng | Closed | 2025-09-30 | Script in repository |
| CA-25-03 | Command | Declaration took 84 minutes. Alternate not sure of authority | Confirm delegation of authority to declare | Business Continuity | Closed | 2025-10-08 | Delegation letter signed and filed |
| CA-25-04 | DC | Scanners would not connect to ABQ | Add ABQ profile to all scanners | DC Systems | Closed | 2025-12-02 | Profile pushed |
| CA-25-05 | Stores | Two of six stores had no paper temperature log | Send log pack to all stores | Store Ops | Closed | 2025-10-31 | 131 packs shipped |
| CA-25-06 | Pharmacy | Staff unsure of downtime steps | Downtime card at each pharmacy | Pharmacy Ops | Closed | 2025-11-21 | Cards delivered |
| CA-25-07 | Identity | Break-glass credential held only in KeyHaven | Put sealed copy in ABQ safe | Identity Eng | Closed | 2025-11-06 | Envelope placed in safe 6 Nov |
| CA-25-08 | DR | Runbook only on shared drive at CH1 | Printed runbook at ABQ | DR Lead | Closed | 2025-09-12 | Two binders at ABQ |
| CA-25-09 | Stores | Only 78 pct of stores confirmed alert in 30 min | Refresh store contact list | Business Continuity | Closed | 2026-01-16 | List reloaded to BeaconCall |
| CA-25-10 | Pharmacy | PBM switch vendor needed 90 min to enable standby endpoint | Have endpoint set up ahead of time | App Support | Open | Due 2026-03-31 | Waiting on vendor paperwork |
| CA-25-11 | DR | Return to CH1 not practised | Rehearse failback | DR Lead | Closed | 2026-02-20 | Added to 2026 exercise scope |
| CA-25-12 | Payroll | Payroll restore not checked by Payroll | Payroll to check one pay group | Human Resources | Closed | 2026-02-20 | Added to 2026 exercise scope |

**Sheet: 2026 ideas**

| Ideas put forward after Dry Lightning 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Collected 22 to 30 June 2026. Nothing approved yet. Effort as estimated by the owning team. |   |   |   |   |   |   |
| Ref | Idea | Raised by | Infrastructure and identity engineer-days | Other effort | Elapsed weeks | What the proposer says it will do |
| A01 | Move RxCore recovery volumes to flash storage | DR Lead | 42 | \$ | 10 | Log replay drops from 67 minutes to 27. Takes 40 minutes off pharmacy recovery |
| A02 | Pre-agreed triggers for declaring, and standing authority for the duty major incident manager | Business Continuity | 0 | 4 BC days | 4 | Declaration inside 45 minutes |
| A03 | Offline credential store at ABQ, separate from CH1, updated each time a credential changes | Identity Eng | 12 | - | 5 | Directory restore does not wait on KeyHaven |
| A04 | Replicate OrderPoint and WMS as one consistency group | Storage Eng | 22 | - | 8 | Both systems come back to the same moment |
| A05 | Order interface rejects an order number it already holds, plus a compare step in the runbook | Integration | 6 | - | 4 | Repeats are stopped before they reach the floor |
| A06 | Set up standby claims endpoint with the PBM switch vendor ahead of time | App Support | 5 | Vendor forms | 6 | No 90-minute vendor queue on the day |
| A07 | Standby call manager for StoreVoice at ABQ | Network Eng | 30 | \$ | 14 | Desk lines survive loss of CH1 |
| A08 | Make manager mobiles the first contact for every store, with a live call test each quarter | Store Ops | 2 | 6 Store Ops days | 4 | Better confirmation rate |
| A09 | Refresher training for DC operators on order entry | DR Lead | 0 | 3 DC days | 3 | No re-keyed orders |
| A10 | Short retest of pharmacy and DC recovery, one weekend | Business Continuity | 10 | 8 BC days | 3 | Shows whether fixes work |
| A11 | Failback rehearsal, full weekend | DR Lead | 18 | 5 BC days | 6 | First practice of the return to Chandler |
| A12 | Payroll restore and check of one pay group | Human Resources | 2 | 2 HR days | 2 | Payroll signs off |
| A13 | Run ColdWatch live at both sites | Facilities Sys | 25 | \$ | 12 | Alarms carry on without a break |
| A14 | Give RxCore log shipping its own bandwidth during the 05:00 to 06:30 price and claims batch | Network Eng | 8 | - | 6 | Lag stays under 5 minutes all morning |
| A15 | Train and badge the colo provider's technicians to do the first network and storage steps | DR Lead | 4 | Provider fee | 5 | Work can start at ABQ before our people arrive |

**Sheet: Engineer time**

| Infrastructure and identity engineering: time free for continuity work |   |   |
|---|---|---|
| From the infrastructure planning board, 1 July 2026. Business Continuity, Store Ops, DC and HR time is not drawn from this pool. |   |   |
| Period | Engineer-days free | Note |
| 3 Aug to 29 Oct 2026 | 60 | Shared pool for network, storage, database, identity, integration and application support |
| 30 Oct 2026 to 4 Jan 2027 | 0 | Holiday change freeze. No changes, no tests on recovery systems |
| 5 Jan to 31 Mar 2027 | 75 | Provisional |

## 12\_hot\_wash\_notes.docx

[Open the file](inputs/12_hot_wash_notes.docx) · Word document, 38 KB

#### Hot wash notes: Dry Lightning 2026

Saturday 20 June 2026, 15:40 to 16:35 Phoenix. Crisis room and by video: ABQ, Tolleson, four of six stores. Led by the Exercise Director.

##### What people said went well

- Cards. Customers would hardly have noticed.

- Printed runbook at ABQ. The deputy took over from it cold.

- Heat illness response at Tolleson. Spotted early, right steps, whole exercise stopped in two minutes.

- DC supervisor caught the doubled orders before a single case moved.

- Pharmacy downtime cards.

- Scanners, after last year.

##### What people said was hard

- The wait for a declaration. "We all knew at seven o'clock." (ABQ)

- KeyHaven. Identity team: without the card they would have been stuck, full stop. DR Lead: on the day we would have found a way.

- Estimates given to pharmacies had nothing behind them.

- Store 088 did not know about the temperature pack.

- On-call rota page was a week old.

- No list of stores not yet confirmed until 08:40.

- Running out of day. Failback and payroll were at the end, as last year.

##### Not agreed in the room

| **Point**                         | **One view**                                                   | **Other view**                                                                                      |
|-----------------------------------|----------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| Doubled orders                    | DR Lead: operators re-keyed while scanners were down. Retrain. | DC General Manager: nobody keyed anything. WMS has no screen to do it.                              |
| How pharmacy did                  | DR Lead: RxCore was up in under two hours on our clock.        | Pharmacy Operations: first patient could be served at 10:38. That is the number that matters to us. |
| Where to spend effort on pharmacy | DR Lead: flash storage is the biggest single gain.             | Applications: would rather put the effort into the claims vendor.                                   |

##### Feedback forms

| **Group**             | **Forms back** | **"We could do this for real" (1 to 5)** | **"I had what I needed" (1 to 5)** |
|-----------------------|----------------|------------------------------------------|------------------------------------|
| IT recovery           | 24             | 4.7                                      | 4.6                                |
| Crisis team           | 9              | 4.2                                      | 4.0                                |
| DC                    | 7              | 3.6                                      | 3.9                                |
| Stores and pharmacies | 6              | 2.8                                      | 3.0                                |
| All                   | 46             | 4.2                                      | 4.2                                |

##### Dates for the diary

- Report to Continuity Steering Committee: Wednesday 22 July 2026

- Audit Committee: Wednesday 5 August 2026

- Holiday change freeze begins Friday 30 October 2026

- Dry Lightning 2027: date not set
