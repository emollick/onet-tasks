# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AFE-2026-041\_receiving\_system.pdf

[Open the file](inputs/AFE-2026-041_receiving_system.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
AFE-2026-041   Yellowstone Basin Sugar Cooperative
Page 1
Yellowstone Basin Sugar Cooperative
Finance Department, 2600 Minnesota Avenue, Billings, Montana
Authorization for Expenditure AFE-2026-041
Project
Grower Receiving System, all 18 receiving stations
Sponsor
Jorge Maldonado, Vice President, Agriculture
Responsible department
Application Development, Jeanette Knight, Director
Issued
Monday, May 18, 2026, by Sara Sanders, Chief Financial Officer
Status
Approved by the Board May 14, 2026. Funds are released by the Capital Review
Committee.
1. Amount
The Board authorizes up to $550,000. This is a ceiling for the whole project and not a target. Any amount
above it needs a new Board vote; the next Board meeting that can take one is September 24, 2026.
2. Contingency
Twelve percent of the ceiling is held by the Chief Financial Officer as contingency. It may not be
assigned to known work when the Committee releases funds, and it is released only against a written
account of an event that was not foreseen.
3. What is charged
Charge all project costs to the AFE: equipment, freight, contract labor, travel, and the hours our own
people work on the project. Own labor is charged at $86 an hour for hours actually worked, from
timesheets. Travel to stations is charged at 72.5 cents a mile for one vehicle per trip.
Yearly charges that go on after the project, such as hosting, data service and software licenses, are
operating expense. They are not charged to the AFE. The Agriculture operating budget has $60,000 not
yet committed for the year to August 31, 2026 and the same amount planned for the following year.
4. Period
The authorization is open until August 31, 2027. Amounts not spent by then lapse.
5. Release of funds
The Capital Review Committee meets Thursday, June 18, 2026 at 1:30 p.m. in the Beartooth Room.
Members are Sara Sanders (chair), Jorge Maldonado and Jeanette Knight. Work charged to the AFE may
begin Monday, June 22. The Committee may release the whole amount, release part of it against a stated
scope, or hold it.
6. Change freeze
No change may be made to receiving, tare lab or settlement systems from August 31 until the Vice
President, Agriculture declares the campaign closed, normally in the second week of November. The
freeze covers station computers and anything that prints a receiving ticket. Emergency repair of
something already in service is allowed.

--- page 2 of 2 ---
AFE-2026-041   Yellowstone Basin Sugar Cooperative
Page 2
7. Signing limits for operating commitments
Position
Limit for one commitment
Director
$25,000
Vice President, Chief Financial Officer
$100,000
President
$250,000
Sara Sanders
Chief Financial Officer
s.sanders@ybsugarcoop.com
```

## GRS\_design\_proposal\_v0.9.docx

[Open the file](inputs/GRS_design_proposal_v0.9.docx) · Word document, 143 KB

**Grower Receiving System: Design Proposal**

Version 0.9, May 29, 2026. Prepared by Carlos Yang, Application Development  
Answers GRS Requirements v1.3

#### 1. Summary

The design puts one ticket service and one database in the Billings data center. Stations run a browser. Everyone sees the same tickets, allotments and numbers at the same moment, which is what the present software cannot do. It meets all 46 requirements except R-21, plate photographs, which we propose to leave out. The plan has all 18 stations in service for September 8 at \$527,748 against an authorization of \$550,000.

#### 2. Structure

(picture)

Figure 1. Main parts and connections

- Station client. A web page on the station PC. A small device agent on the same PC passes readings from the indicator and RFID reader to the page, and sends print jobs and light changes back.

- Ticket API. Holds all rules: ticket states, numbers, allotment, holds, roles. The client decides nothing by itself, so a rule is changed in one place.

- Central database. The only lasting copy of a ticket. Backed up every 15 minutes and copied to the factory server room.

- Link loss. The browser keeps up to 25 tickets or 20 minutes of work, whichever comes first, and sends them when the link returns. Ticket numbers are given when they are sent. After the limit the station stops and calls the help desk.

#### 3. What happens at the scale

When the operator accepts the weight, the client makes the calls below. Each needs something from the one before it, so they run in order. The light turns green when the last one returns.

| **Step** | **Weigh-in**                       | **Weigh-out**                  |
|----------|------------------------------------|--------------------------------|
| 1        | GET session                        | GET session                    |
| 2        | GET station status                 | GET ticket by truck            |
| 3        | GET truck by tag                   | PUT tare weight                |
| 4        | GET contract                       | GET net and checks             |
| 5        | GET contract holds                 | POST allotment, confirm        |
| 6        | GET allotment, today, all stations | PUT ticket, close              |
| 7        | POST allotment reservation         | POST message to grower         |
| 8        | POST ticket, open                  | POST row for Grower Accounting |
| 9        | POST next ticket number            | GET print image                |
| 10       | PUT gross weight                   |                                |
| 11       | POST sample selection              |                                |
| 12       | GET print image                    |                                |

Timing. The calls were run 200 times against the test service from the Billings office. The network round trip was 20 ms and the service took 60 ms for each call. Twelve calls at weigh-in took 0.96 seconds and nine at weigh-out took 0.72 seconds, so the calls add 1.7 seconds to a load.

Fast weight capture. Today the operator waits about seven seconds at each weighing for the indicator to show a steady weight. The device agent will read the raw stream from the indicator instead and average the readings from the first second and a half after the truck stops, before the indicator reports a steady weight. That saves about 5.5 seconds a weighing, or 11 seconds a load, and meets R-11. Set against the 1.7 seconds for the calls, scale time falls by about 9 seconds a load and R-02 is met with room to spare.

#### 4. Other choices

- Ticket numbers (R-05) come from a single counter in the central database, so there are no gaps and no doubles.

- Allotment (R-14) is reserved at weigh-in and confirmed at weigh-out. The balance is always live across all stations.

- Grower Accounting (R-28, R-31) gets a new inbound interface with the ten-digit number. The nightly station files are retired.

- GrowerLink (R-22 to R-27) reads from the central database. My Loads goes live with the stations.

- RFID (R-19) goes on all 25 lanes. No saving in scale time is counted for it in section 3.

#### 5. Plan

| **Dates, 2026**    | **Work**                                   |
|--------------------|--------------------------------------------|
| June 22            | Start. Orders placed for all equipment     |
| June 22 to July 31 | Build. All modules at the same time        |
| August 3 to 21     | Test                                       |
| August 3 to 28     | Station installs, one crew, alongside test |
| August 24 to 28    | Operator training                          |
| September 8        | Opening, all 18 stations                   |

The task list adds up to 2,946 hours. The team of six and two contract developers have 3,000 hours between June 22 and August 28. Details are in GRS_estimate_and_plan_v0.9.xlsx.

#### 6. Cost

| **Item**                                 | **Cost**  |
|------------------------------------------|-----------|
| Internal labor, 2,278 h at \$86          | \$195,908 |
| Contract developers, 800 h at \$128      | \$102,400 |
| Ticket printers, 18                      | \$20,160  |
| Traffic lights and scoreboards, 25 lanes | \$56,500  |
| RFID readers, 25 lanes                   | \$136,250 |
| RFID tags, 1,450 trucks                  | \$16,530  |
| Total                                    | \$527,748 |

Hosting is about \$1,900 a month and is an operating cost.

#### Appendix A. Choices we looked at and set aside

Station host service. A small computer at each station would hold the ticket rules and a ticket store, talk to the devices, and send tickets to Billings in the background. Screens would run against that computer. Set aside because it adds equipment at 18 sites, because a station would not see what other stations had accepted until its tickets were exchanged, and because one design with everything in the center is simpler to maintain. Hours are on the second sheet of the plan workbook. It needs one edge computer and one UPS at each station.

Opening without RFID. Set aside because R-19 is marked M.

#### Appendix B. Present nightly station file, RECVDLY

StationTicket writes one fixed-width text file per station each night. Grower Accounting reads these files.

| **Field**      | **Type**     | **Notes**                       |
|----------------|--------------|---------------------------------|
| STN            | Numeric 2    | Station number                  |
| CROPYR         | Numeric 4    |                                 |
| TKTNO          | Numeric 7    | Must be unique within crop year |
| CONTR          | Numeric 4    | Contract                        |
| FIELD          | Character 6  |                                 |
| TRUCK          | Character 8  |                                 |
| INDATE, INTIME | Numeric 8, 6 | Weigh-in                        |
| OUTTIME        | Numeric 6    | Weigh-out                       |
| GROSS, TARE    | Numeric 6, 6 | Pounds                          |
| SAMPLE         | Character 1  | Y if a sample was pulled        |
| STATUS         | Character 1  | A active, V void                |

## GRS\_estimate\_and\_plan\_v0.9.xlsx

[Open the file](inputs/GRS_estimate_and_plan_v0.9.xlsx) · Excel workbook, 16 KB

**Sheet: Tasks**

| Grower Receiving System: task list and hours, base design v0.9 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Task | Module | Description | Assigned | Hours | Follows | Requirements |
| 1.1 | Central platform | Data model and central ticket database | Alejandra Bradley | 64 |   | R-01, R-40 |
| 1.2 | Central platform | Ticket API: weigh-in, weigh-out, void, reprint | Alejandra Bradley | 96 | 1.1 | R-01, R-06, R-10 |
| 1.3 | Central platform | Sign-on and station roles | Alejandra Bradley | 32 | 1.1 | R-39 |
| 1.4 | Central platform | Audit trail, correction workflow | Alejandra Bradley | 40 | 1.2 | R-06, R-40 |
| 1.5 | Central platform | Cloud environments, build pipeline, monitoring | Luis Carlson | 48 |   | R-46 |
| 1.6 | Central platform | Central ticket number service | Alejandra Bradley | 20 | 1.1 | R-05 |
| 1.7 | Central platform | Import 2025 tickets (parser for RECVDLY files plus load) | Alejandra Bradley | 36 | 1.1 | R-43 |
| 1.8 | Central platform | Contract, truck and hold data from Grower Accounting, hourly | Larry Ferguson | 40 | 1.1 | R-15 |
| 2.1 | Station client | Weigh-in screen | Carlos Yang | 56 | 1.2 | R-01, R-10 |
| 2.2 | Station client | Weigh-out screen | Carlos Yang | 40 | 2.1 | R-01, R-10 |
| 2.3 | Station client | Void, correct, reprint, manual weight entry | Carlos Yang | 32 | 2.2 | R-06, R-07, R-13 |
| 2.4 | Station client | Browser cache for link loss (20 minutes or 25 tickets) | Carlos Yang | 40 | 2.2 | R-09 |
| 2.5 | Station client | Spanish screens | Carlos Yang | 24 | 2.3 | R-42 |
| 3.1 | Scale and devices | Device agent on station PC (serial and USB to browser) | Sven Flores | 44 |   | R-08 |
| 3.2 | Scale and devices | Indicator driver, Tricor T-90 | Sven Flores | 32 | 3.1 | R-08 |
| 3.3 | Scale and devices | Indicator driver, Halvorsen 720 | Sven Flores | 48 | 3.1 | R-08 |
| 3.4 | Scale and devices | Indicator driver, Weighline 5 (no protocol document) | Sven Flores | 88 | 3.1 | R-08 |
| 3.5 | Scale and devices | Fast weight capture from raw stream | Sven Flores | 44 | 3.2, 3.3, 3.4 | R-11 |
| 3.6 | Scale and devices | Ticket printer and sample tag | Sven Flores | 12 | 3.1 | R-04, R-32 |
| 3.7 | Scale and devices | Traffic light and scoreboard control | Sven Flores | 30 | 3.1 | R-12 |
| 3.8 | Scale and devices | Tare lab instrument link | Sven Flores | 70 | 1.2 | R-23, R-33, R-34 |
| 4.1 | Truck identification | RFID reader integration | Sven Flores | 90 | 3.1 | R-19 |
| 4.2 | Truck identification | Tag enrolment screen | Carlos Yang | 36 | 4.1 | R-20 |
| 4.3 | Truck identification | Reader and antenna fitting, 25 lanes at 8 h | Luis Carlson | 200 | 4.1 | R-19 |
| 5.1 | Allotment | Allotment rules | Alejandra Bradley | 48 | 1.2 | R-14, R-18 |
| 5.2 | Allotment | Live balance across stations | Alejandra Bradley | 56 | 5.1 | R-14, R-17 |
| 5.3 | Allotment | Supervisor override and allotment upkeep screens | Carlos Yang | 24 | 5.1 | R-16, R-17 |
| 6.1 | Grower Accounting | New inbound ticket interface, IBM i | Larry Ferguson | 72 | 1.2 | R-28, R-30 |
| 6.2 | Grower Accounting | Widen ticket number to 10 digits through settlement programs | Larry Ferguson | 64 |   | R-31 |
| 6.3 | Grower Accounting | Daily reconciliation report by station | Larry Ferguson | 24 | 6.1 | R-29 |
| 7.1 | Growers | My Loads page in GrowerLink | Carlos Yang | 56 | 7.2 | R-22, R-23, R-27 |
| 7.2 | Growers | My Loads data service | Alejandra Bradley | 24 | 1.2 | R-22, R-23 |
| 7.3 | Growers | Text message per load | Contract developer 1 | 60 | 1.2 | R-24 |
| 7.4 | Growers | GrowerLink app, iPhone and Android | Contract developer 2 | 320 | 7.2 | R-25 |
| 7.5 | Growers | Hauler shared access | Contract developer 1 | 40 | 7.1 | R-26 |
| 8.1 | Operations | Live station dashboard | Contract developer 1 | 88 | 1.2 | R-35 |
| 8.2 | Operations | Daily receiving report and management reports | Contract developer 1 | 96 | 1.2 | R-36 |
| 8.3 | Operations | Piler downtime log, pile temperatures | Contract developer 1 | 64 | 8.1 | R-37, R-38 |
| 9.1 | Test | Test plan and scripts | Michelle Martinez | 40 |   | all |
| 9.2 | Test | Functional test, all modules | Michelle Martinez | 120 | 2.3, 5.3, 6.1, 7.1 | all |
| 9.3 | Test | Device bench test, three indicators at 16 h | Michelle Martinez | 48 | 3.2, 3.3, 3.4 | R-08 |
| 9.4 | Test | Load test, 18 stations | Michelle Martinez | 24 | 9.2 | R-02, R-46 |
| 10.1 | Rollout | Install and commission station, 18 at 16 h (two days on site, one crew) | Luis Carlson | 288 | 9.3 | R-44 |
| 10.2 | Rollout | Indicator connection and test weights on site, 18 at 4 h | Sven Flores | 72 | with 10.1 | R-03, R-44 |
| 10.3 | Rollout | Operator training, 6 sessions and handout | Michelle Martinez | 56 | 9.2 | R-41 |
|   |   | Total |   | 2946 |   |   |
| Hours are the assigned person's own estimate of working time, most likely case, taken on the department's usual sheet. Text message work covers messages for single loads only. |   |   |   |   |   |   |

**Sheet: Station service option**

| Station host service: hours if chosen in place of the matching base tasks |   |   |   |   |
|---|---|---|---|---|
| Task | Description | Assigned | Hours | Follows |
| B.1 | Station host service with local ticket store (replaces 3.1) | Sven Flores | 36 |   |
| B.2 | Ticket numbering at the station (replaces 1.6) | Alejandra Bradley | 12 | B.1 |
| B.3 | Background sync and central intake table (replaces 2.4; does not wait for 1.1) | Alejandra Bradley | 48 | B.1 |
| B.4 | Nightly file writer in the present RECVDLY layout, for use until 6.1 is live | Alejandra Bradley | 16 | B.1 |
| Station screens (2.1 to 2.3) can run against B.1 and do not then wait for 1.2. All other tasks are unchanged. |   |   |   |   |

**Sheet: Staffing**

| Staffing, 22 June to 28 August 2026 |   |   |   |   |
|---|---|---|---|---|
| Name | Role | Hours a week | Weeks | Hours available |
| Alejandra Bradley | Senior developer, services and database | 40 | 10 | 400 |
| Carlos Yang | Developer, web | 40 | 10 | 400 |
| Sven Flores | Developer, devices and integration | 40 | 10 | 400 |
| Larry Ferguson | Analyst, IBM i | 20 | 10 | 200 |
| Michelle Martinez | Test analyst | 40 | 10 | 400 |
| Luis Carlson | Field systems | 40 | 10 | 400 |
| Contract developer 1 | Web, from Rimrock Technical Staffing | 40 | 10 | 400 |
| Contract developer 2 | Mobile, from Rimrock Technical Staffing | 40 | 10 | 400 |
|   | Total |   |   | 3000 |
|   | Hours needed (Tasks) |   |   | 2946 |
|   | Margin |   |   | 54 |

**Sheet: Calendar 2026**

| Calendar, summer and fall 2026 |   |   |
|---|---|---|
| Dates | Who | What |
| Fri 3 Jul | All | Independence Day, observed |
| 29 Jun to 2 Jul | Larry Ferguson | Leave |
| 6 to 10 Jul | Carlos Yang | Leave |
| 13 to 17 Jul | Michelle Martinez | Leave |
| 20 to 24 Jul | Sven Flores | Leave |
| 27 to 31 Jul | Luis Carlson | Leave |
| 10 to 14 Aug | Sven Flores | Pre-season calibration at all stations with Treasure State Scale Service. Full week, dates set with the state inspectors. |
| Through 14 Aug | Larry Ferguson | IBM i operating system upgrade has first call on his time |
| 24 to 28 Aug | Alejandra Bradley | Leave |
| 31 Aug to close of campaign | All | Change freeze, receiving and settlement systems |
| Mon 7 Sep | All | Labor Day |
| Tue 8 Sep |   | Early dig opens: stations 01, 02, 06, 08, 13, 17 |
| Thu 1 Oct |   | Main harvest opens: all stations |

**Sheet: Cost**

| Project cost, base design v0.9 (US dollars) |   |   |   |
|---|---|---|---|
| Item | Quantity | Unit cost | Cost |
| Internal labor, hours in Tasks | 2278 | 86 | 195908 |
| Contract developers | 800 | 128 | 102400 |
| Ticket printer, one per station | 18 | 1120 | 20160 |
| Traffic light and scoreboard, one per lane | 25 | 2260 | 56500 |
| RFID reader and antenna set, one per lane | 25 | 5450 | 136250 |
| RFID truck tags | 1450 | 11.4 | 16530 |
| Total |   |   | 527748 |
| Authorized, AFE-2026-041 |   |   | 550000 |
| Remaining |   |   | 22252 |

## GRS\_requirements\_v1.3.docx

[Open the file](inputs/GRS_requirements_v1.3.docx) · Word document, 39 KB

**Grower Receiving System: Requirements**

Yellowstone Basin Sugar Cooperative, Agriculture Department  
Version 1.3, May 11, 2026. Sponsor: Jorge Maldonado, Vice President, Agriculture

#### 1. Why we are doing this

The cooperative takes in about 1.6 million tons of beets from some 630 contracts through 18 receiving stations. Every load is weighed in full, dumped at the piler, weighed again empty, and ticketed. The tickets decide what each grower is paid. The software at the scale houses, StationTicket, is at the end of its life. It has no new features coming and each station works on its own.

At the annual meeting in February the members asked for better service at the stations. The chief complaint heard from the floor was waiting time at the scale. The Board wants the new system in place for the 2026 harvest, which opens with early dig on September 8 at six stations and goes to all stations on October 1. Stations receive from 6 a.m. to 10 p.m. in main harvest and 7 a.m. to 7 p.m. in early dig.

#### 2. How to read the list

M means the system cannot open without it. S means it is wanted for opening and needs a good reason to leave out. C means nice to have. The letter was set by the person named as the source. "Scale time" is the time a truck is on the scale, for both weighings together.

##### 3. Weighing and tickets

| **No.** |     | **Requirement**                                                                                                                                   | **Source**  |
|---------|-----|---------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| R-01    | M   | Record gross, tare and net weight, contract, truck, field, station, date and time for every load.                                                 | Agriculture |
| R-02    | M   | Scale time per load at each station shall be no longer than it was in the 2025 harvest.                                                           | Agriculture |
| R-03    | M   | Weights on tickets are the basis of payment and shall be legal for trade in Montana and Wyoming.                                                  | Finance     |
| R-04    | M   | Hand the driver a printed ticket at weigh-in and a finished one with net weight at weigh-out, before the truck leaves the scale.                  | Agriculture |
| R-05    | M   | Ticket numbers run in one unbroken sequence for the whole company, in order of weigh-in. The number is printed on the ticket at weigh-in.         | Finance     |
| R-06    | M   | A ticket can be voided or corrected only with a reason and a supervisor's sign-off. The first version is kept.                                    | Finance     |
| R-07    | S   | An operator can reprint a ticket. The copy is marked as a copy.                                                                                   | Agriculture |
| R-08    | M   | Work with the scale indicators now installed. No indicators will be bought in 2026.                                                               | Finance     |
| R-09    | M   | When a station's data link is down, for however long, the station goes on receiving with no loss of function. No truck is delayed or turned away. | Agriculture |
| R-10    | M   | Work at stations with one scale and at stations with separate in and out scales.                                                                  | Agriculture |
| R-11    | M   | Take the weight within two seconds of the truck coming to rest.                                                                                   | Agriculture |
| R-12    | S   | Control the traffic light and scoreboard at each lane.                                                                                            | Agriculture |
| R-13    | S   | Allow a weight to be typed in, with a supervisor, if the indicator's connection fails.                                                            | Agriculture |

##### 4. Contracts and allotment

| **No.** |     | **Requirement**                                                                                                                                 | **Source**  |
|---------|-----|-------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| R-14    | M   | At weigh-in, refuse a load that would take the contract over its daily allotment. Count every load accepted at every station up to that moment. | Agriculture |
| R-15    | M   | Show the operator whether a contract is active or on hold.                                                                                      | Agriculture |
| R-16    | S   | A supervisor can let a load through over the allotment, with a reason.                                                                          | Agriculture |
| R-17    | S   | Field staff can change an allotment during the day. Stations see it within five minutes.                                                        | Agriculture |
| R-18    | C   | Set allotments by type of storage pile.                                                                                                         | Agriculture |

##### 5. Truck identification

| **No.** |     | **Requirement**                                              | **Source**  |
|---------|-----|--------------------------------------------------------------|-------------|
| R-19    | M   | Identify each truck by RFID tag, with the driver in the cab. | Agriculture |
| R-20    | S   | Enrol a new truck and tag in under two minutes.              | Agriculture |
| R-21    | C   | Photograph the license plate at weigh-in.                    | Agriculture |

##### 6. Growers

| **No.** |     | **Requirement**                                                                            | **Source**      |
|---------|-----|--------------------------------------------------------------------------------------------|-----------------|
| R-22    | M   | Each grower can see every load delivered on the grower's contracts by 7 a.m. the next day. | Grower Services |
| R-23    | M   | Tare and sugar results show with the load when the tare lab releases them.                 | Grower Services |
| R-24    | S   | Text message to the grower for each load, within five minutes.                             | Agriculture     |
| R-25    | S   | GrowerLink as an app for iPhone and Android.                                               | Agriculture     |
| R-26    | C   | A grower can give a hauler access to see the loads the hauler brought.                     | Grower Services |
| R-27    | S   | Growers can download their loads as a spreadsheet file.                                    | Grower Services |

##### 7. Grower Accounting

| **No.** |     | **Requirement**                                                                                  | **Source** |
|---------|-----|--------------------------------------------------------------------------------------------------|------------|
| R-28    | M   | All tickets reach Grower Accounting every day without being keyed again.                         | Finance    |
| R-29    | M   | Count and pounds by station are reconciled every day between the stations and Grower Accounting. | Finance    |
| R-30    | M   | The first settlement, October 23, 2026, is paid on time.                                         | Finance    |
| R-31    | S   | The ticket number carries the crop year and is ten digits in Grower Accounting.                  | Finance    |

##### 8. Tare lab

| **No.** |     | **Requirement**                                                    | **Source** |
|---------|-----|--------------------------------------------------------------------|------------|
| R-32    | M   | Print a sample tag at weigh-in that ties the sample to the ticket. | Tare Lab   |
| R-33    | S   | Take readings from the lab instruments without keying.             | Tare Lab   |
| R-34    | S   | The system picks which loads are sampled, at random.               | Tare Lab   |

##### 9. Operations

| **No.** |     | **Requirement**                                                           | **Source**  |
|---------|-----|---------------------------------------------------------------------------|-------------|
| R-35    | S   | Live screen of trucks and tons an hour by station, refreshed each minute. | Agriculture |
| R-36    | S   | Daily receiving report ready by 6 a.m.                                    | Agriculture |
| R-37    | C   | Log piler downtime with cause.                                            | Agriculture |
| R-38    | C   | Log pile temperatures.                                                    | Agriculture |

##### 10. General

| **No.** |     | **Requirement**                                                                        | **Source**  |
|---------|-----|----------------------------------------------------------------------------------------|-------------|
| R-39    | M   | Each user signs on with their own name. What they can do depends on their role.        | Finance     |
| R-40    | M   | Keep a record of every change for seven years.                                         | Finance     |
| R-41    | M   | A seasonal operator can run the scale house after no more than four hours of training. | Agriculture |
| R-42    | S   | Operator screens in English and Spanish.                                               | Agriculture |
| R-43    | M   | 2025 tickets can be looked up in the new system.                                       | Finance     |
| R-44    | M   | All 18 stations are in service on the new system for the opening on September 8, 2026. | Board       |
| R-45    | M   | No finished ticket is lost if a station computer fails.                                | Finance     |
| R-46    | S   | The system is up 99.9 percent of receiving hours.                                      | Finance     |

#### 11. Outside the project

Factory scales, rail, pulp sales, payroll of seasonal staff, and any change to the way growers are paid.

## StationTicket\_license\_TS-2019-0447.pdf

[Open the file](inputs/StationTicket_license_TS-2019-0447.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
TS-2019-0447
Page 1
Software License and Support Agreement
Agreement TS-2019-0447, Receiving software "StationTicket" release 6
This Agreement is made September 16, 2019 between Tallgrass Scale Software, Inc., Moorhead,
Minnesota ("Tallgrass") and Yellowstone Basin Sugar Cooperative, Billings, Montana ("Licensee").
1. License
1.1 Tallgrass licenses the Licensee to run StationTicket on station computers at the receiving stations
listed in Schedule A, eighteen in number.
1.2 Each station computer holds a dated key. The software issues tickets only while the key is valid.
Tallgrass supplies keys for the term paid for.
1.3 The Licensee may read, copy and use the files that StationTicket writes, including the nightly ticket
file, in any other system without further fee.
2. Term
2.1 The term is seven years, beginning September 16, 2019 and ending at midnight on September 15,
2026.
2.2 The Licensee may extend the term once, for twelve months, by written notice to Tallgrass. Notice
must be received not later than ninety (90) days before the term ends. The fee for the extension is $41,600
for all stations in Schedule A, payable within thirty days of the notice. The extension may not be taken
for part of Schedule A.
2.3 If notice is not received in time, Tallgrass has no duty to extend. It may offer an extension at rates
then current.
3. Support
3.1 Tallgrass answers support calls from 6 a.m. to 10 p.m. Mountain Time, September 1 to November 30,
and on business days otherwise.
3.2 Tallgrass corrects faults in release 6. It has given notice that no new features will be added to release
6.
4. Fees
4.1 License and support for the seven-year term: $34,200 a year, invoiced each September. All invoices
through September 2025 are paid.
5. Liability
5.1 Tallgrass is not liable for loss of crop, delay to trucks, or other indirect loss. Its total liability in any
year is limited to the fees paid for that year.
6. Notices
6.1 Notices are in writing, signed by an officer of the Licensee with authority to commit the fee, and are
sent by courier or by email to contracts@tallgrassscale.com. Email notice counts as received on the
business day it is sent if sent before 5 p.m. Central Time.

--- page 2 of 2 ---
TS-2019-0447
Page 2
7. Law
7.1 This Agreement is governed by the law of Minnesota.
Schedule A. Receiving stations
Huntley, Ballantine, Pompeys Pillar, Custer, Hysham, Forsyth West, Rosebud, Hardin, Lodge Grass, St.
Xavier, Edgar, Bighorn Flat, Bridger, Silesia, Park City, Frannie, Lovell, Byron Bench.
For Tallgrass Scale Software, Inc.
For Yellowstone Basin Sugar Cooperative
Signed, September 12, 2019
Vice President, Sales
Signed, September 16, 2019
Vice President, Agriculture
```

## appdev\_timesheets\_and\_history.xlsx

[Open the file](inputs/appdev_timesheets_and_history.xlsx) · Excel workbook, 14 KB

**Sheet: Timesheets 2026**

| Application Development timesheets, weeks ending 9 January to 29 May 2026 |   |   |   |
|---|---|---|---|
| Week ending | Name | Category | Hours |
| 2026-01-09 | Alejandra Bradley | Project | 26.5 |
| 2026-01-09 | Alejandra Bradley | Production support | 2.5 |
| 2026-01-09 | Alejandra Bradley | Meetings and administration | 11 |
| 2026-01-09 | Carlos Yang | Project | 27.5 |
| 2026-01-09 | Carlos Yang | Production support | 1 |
| 2026-01-09 | Carlos Yang | Meetings and administration | 11.5 |
| 2026-01-09 | Sven Flores | Project | 11.5 |
| 2026-01-09 | Sven Flores | Production support | 11 |
| 2026-01-09 | Sven Flores | Meetings and administration | 9.5 |
| 2026-01-09 | Sven Flores | Leave and holiday | 8 |
| 2026-01-09 | Larry Ferguson | Project | 10 |
| 2026-01-09 | Larry Ferguson | Production support | 25.5 |
| 2026-01-09 | Larry Ferguson | Meetings and administration | 4.5 |
| 2026-01-09 | Michelle Martinez | Project | 22 |
| 2026-01-09 | Michelle Martinez | Production support | 13 |
| 2026-01-09 | Michelle Martinez | Meetings and administration | 5 |
| 2026-01-09 | Luis Carlson | Project | 21 |
| 2026-01-09 | Luis Carlson | Production support | 17 |
| 2026-01-09 | Luis Carlson | Meetings and administration | 2 |
| 2026-01-16 | Alejandra Bradley | Project | 31.5 |
| 2026-01-16 | Alejandra Bradley | Production support | 5 |
| 2026-01-16 | Alejandra Bradley | Meetings and administration | 3.5 |
| 2026-01-16 | Carlos Yang | Project | 28.5 |
| 2026-01-16 | Carlos Yang | Production support | 4.5 |
| 2026-01-16 | Carlos Yang | Meetings and administration | 7 |
| 2026-01-16 | Sven Flores | Project | 23 |
| 2026-01-16 | Sven Flores | Production support | 12 |
| 2026-01-16 | Sven Flores | Meetings and administration | 5 |
| 2026-01-16 | Larry Ferguson | Project | 9.5 |
| 2026-01-16 | Larry Ferguson | Production support | 27.5 |
| 2026-01-16 | Larry Ferguson | Meetings and administration | 3 |
| 2026-01-16 | Michelle Martinez | Project | 23.5 |
| 2026-01-16 | Michelle Martinez | Production support | 8.5 |
| 2026-01-16 | Michelle Martinez | Meetings and administration | 8 |
| 2026-01-16 | Luis Carlson | Project | 14.5 |
| 2026-01-16 | Luis Carlson | Production support | 16 |
| 2026-01-16 | Luis Carlson | Meetings and administration | 9.5 |
| 2026-01-23 | Alejandra Bradley | Project | 31.5 |
| 2026-01-23 | Alejandra Bradley | Production support | 5.5 |
| 2026-01-23 | Alejandra Bradley | Meetings and administration | 3 |
| 2026-01-23 | Carlos Yang | Leave and holiday | 40 |
| 2026-01-23 | Sven Flores | Project | 25 |
| 2026-01-23 | Sven Flores | Production support | 10.5 |
| 2026-01-23 | Sven Flores | Meetings and administration | 4.5 |
| 2026-01-23 | Larry Ferguson | Project | 10 |
| 2026-01-23 | Larry Ferguson | Production support | 27 |
| 2026-01-23 | Larry Ferguson | Meetings and administration | 3 |
| 2026-01-23 | Michelle Martinez | Project | 16.5 |
| 2026-01-23 | Michelle Martinez | Production support | 11 |
| 2026-01-23 | Michelle Martinez | Meetings and administration | 4.5 |
| 2026-01-23 | Michelle Martinez | Leave and holiday | 8 |
| 2026-01-23 | Luis Carlson | Project | 14 |
| 2026-01-23 | Luis Carlson | Production support | 11.5 |
| 2026-01-23 | Luis Carlson | Meetings and administration | 6.5 |
| 2026-01-23 | Luis Carlson | Leave and holiday | 8 |
| 2026-01-30 | Alejandra Bradley | Project | 28.5 |
| 2026-01-30 | Alejandra Bradley | Production support | 4.5 |
| 2026-01-30 | Alejandra Bradley | Meetings and administration | 7 |

… (319 more rows in the original file)

**Sheet: Finished projects**

| Application Development, finished projects 2021 to 2025 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Project | Title | Kind of work | Year | Hours estimated at approval | Hours worked | Notes |
| AD-21-07 | GrowerLink portal, first release | Web pages and services | 2021 | 620 | 738 |   |
| AD-22-03 | Payroll time-clock interface, factory | Clock terminals, serial | 2022 | 340 | 537 | Vendor changed firmware once |
| AD-22-11 | Contract renewal forms | Web pages and services | 2022 | 410 | 484 |   |
| AD-23-02 | Tare lab balance and polarimeter capture | Lab instruments, serial | 2023 | 280 | 437 | Second instrument model had no document |
| AD-23-09 | Agronomy field map | Web pages and services | 2023 | 540 | 906 | Includes 260 h for the soil layer, added by approved change after the estimate |
| AD-24-04 | Rail pulp scale capture | Scale indicator, field install | 2024 | 460 | 722 | Three sites, two days each on site, one crew |
| AD-24-08 | Warehouse tote labels | Printers and scanners | 2024 | 300 | 459 | Outside developer joined in week 5; about three weeks before he worked unaided, Sven lost roughly a day a week to him |
| AD-25-05 | AP approval routing | Web pages and services | 2025 | 220 | 262 |   |

## grower\_services\_calls\_2025.csv

[Open the file](inputs/grower_services_calls_2025.csv) · CSV table, 38 KB

| call\_no | date | contract | how | taken\_by | minutes | note |
|---|---|---|---|---|---|---|
| 2201 | 2025-10-02 | 3953 | email | RM | 5 | Lost two tickets out of both tandems, wants the weights. Read back. |
| 2202 | 2025-10-02 | 2394 | email | KT | 10 | Needs net weights for Oct 1. Mailed printout. |
| 2203 | 2025-10-02 | 1623 | phone | DW | 8 | Load count again, Pompeys Pillar. |
| 2204 | 2025-10-02 | 3679 | phone | KT | 5 | Wants count of loads hauled Wednesday. Read them to him off the screen. |
| 2205 | 2025-10-02 | 3032 | phone | DW | 4 | Left message: how many loads in from 10/1. Called back with number. |
| 2206 | 2025-10-02 | 2292 | phone | DW | 10 | Hauler bills by the load and grower has no list. Faxed one. |
| 2207 | 2025-10-02 | 3104 | phone | KT | 8 | Are we done with his Edgar loads or is one missing. One was on the other contract, moved it. |
| 2208 | 2025-10-02 | 3543 | phone | DW | 2 | Wants count of loads hauled 10/1. Read them to him off the screen. |
| 2209 | 2025-10-02 | 2138 | phone | KT | 10 | Left message: how many loads in from Wednesday. Called back with number. |
| 2210 | 2025-10-02 | 3447 | phone | RM | 10 | Checking truck 14 loads got counted at Hardin. All there. |
| 2211 | 2025-10-02 | 3785 | phone | DW | 10 | Wants to know which contract the red Pete was weighed on at Custer. |
| 2212 | 2025-10-02 | 1605 | phone | KT | 3 | Load count again, Rosebud. Second call. |
| 2213 | 2025-10-02 | 1661 | phone | RM | 8 | Wants count of loads hauled Oct 1. Read them to him off the screen. |
| 2214 | 2025-10-02 | 2539 | phone | DW | 5 | How many loads are in so far at St. Xavier? Gave count through last night. |
| 2215 | 2025-10-02 | 2827 | phone | RM | 6 | Ticket from Oct 1 illegible, rained on. Read him the net. Second call. |
| 2216 | 2025-10-02 | 3201 | phone | DW | 4 | Lost two tickets out of truck 14, wants the weights. Read back. |
| 2217 | 2025-10-02 | 2275 | phone | DW | 5 | Wants to know which contract the red Pete was weighed on at Rosebud. |
| 2218 | 2025-10-02 | 3866 | phone | DW | 3 | Wife keeps the books, needs every ticket number for Oct 1. |
| 2219 | 2025-10-02 | 2683 | phone | RM | 5 | Driver threw tickets away for 10/1. Wants copies. |
| 2220 | 2025-10-02 | 1976 | phone | DW | 3 | Checking his son's truck loads got counted at Park City. All there. |
| 2221 | 2025-10-02 | 2402 | phone | DW | 6 | Are we done with his Huntley loads or is one missing. One was on the other contract, moved it. |
| 2222 | 2025-10-02 | 1893 | email | DW | 5 | Bank wants tons delivered. Emailed total. OK now. |
| 2223 | 2025-10-02 | 1430 | email | DW | 2 | Are we done with his Rosebud loads or is one missing. One was on the other contract, moved it. Called back 4 pm. |
| 2224 | 2025-10-02 | 1664 | phone | DW | 5 | Wife keeps the books, needs every ticket number for 10/1. |
| 2225 | 2025-10-02 | 1437 | phone | KT | 10 | Checking the neighbor's truck loads got counted at Park City. All there. Left voicemail. |
| 2226 | 2025-10-02 | 2861 | phone | KT | 8 | Complained about the wait at Rosebud on Oct 1. |
| 2227 | 2025-10-02 | 3265 | walk-in | DW | 12 | Piler down at Rosebud, trucks sat an hour. |
| 2228 | 2025-10-02 | 1699 | phone | KT | 3 | Forgot user name. Done. |
| 2229 | 2025-10-02 | 1829 | phone | KT | 3 | New phone, GrowerLink code goes to the old one. Fixed. Done. |
| 2230 | 2025-10-02 | 2592 | email | DW | 12 | Asks if Bighorn Flat is open Sunday. Yes. |
| 2231 | 2025-10-02 | 3680 | walk-in | DW | 4 | Closed for heat? Told him back on tomorrow 6 am. Will call again. |
| 2232 | 2025-10-03 | 1686 | phone | RM | 6 | Left message: how many loads in from Oct 2. Called back with number. |
| 2233 | 2025-10-03 | 1676 | phone | KT | 8 | Are we done with his Rosebud loads or is one missing. One was on the other contract, moved it. |
| 2234 | 2025-10-03 | 3060 | phone | DW | 8 | Ticket from 10/1 illegible, rained on. Read him the net. |
| 2235 | 2025-10-03 | 2582 | email | RM | 5 | Driver threw tickets away for Oct 2. Wants copies. |
| 2236 | 2025-10-03 | 1378 | phone | DW | 2 | Bank wants tons delivered. Emailed total. |
| 2237 | 2025-10-03 | 2530 | phone | RM | 2 | Needs net weights for Oct 2. Mailed printout. |
| 2238 | 2025-10-03 | 2339 | phone | RM | 12 | Tons to date again, calls every few days. |
| 2239 | 2025-10-03 | 2817 | phone | KT | 10 | Wife keeps the books, needs every ticket number for 10/2. |
| 2240 | 2025-10-03 | 2732 | walk-in | DW | 5 | Wife keeps the books, needs every ticket number for Wednesday. |
| 2241 | 2025-10-03 | 1439 | phone | RM | 6 | Asked if loads from Oct 1 were all put on the right contract. They were. |
| 2242 | 2025-10-03 | 1649 | phone | RM | 2 | Are we done with his Pompeys Pillar loads or is one missing. One was on the other contract, moved it. |
| 2243 | 2025-10-03 | 2763 | phone | KT | 2 | Wants running total so he knows when to stop digging. |
| 2244 | 2025-10-03 | 1591 | phone | DW | 5 | Wants to know which contract both tandems was weighed on at Rosebud. |
| 2245 | 2025-10-03 | 1217 | phone | DW | 8 | Checking the neighbor's truck loads got counted at Lovell. All there. |
| 2246 | 2025-10-03 | 2725 | phone | DW | 2 | Lost two tickets out of the red Pete, wants the weights. Read back. |
| 2247 | 2025-10-03 | 2538 | phone | KT | 2 | Are we done with his Custer loads or is one missing. One was on the other contract, moved it. |
| 2248 | 2025-10-03 | 2645 | phone | RM | 2 | How many loads are in so far at Lovell? Gave count through last night. Called back 4 pm. |
| 2249 | 2025-10-03 | 2720 | phone | DW | 3 | Asking for tons by truck, his son's truck. |
| 2250 | 2025-10-03 | 2274 | phone | KT | 3 | Wife keeps the books, needs every ticket number for Oct 2. |
| 2251 | 2025-10-03 | 3153 | walk-in | RM | 5 | Wants load list for Hysham to pay his truckers. |
| 2252 | 2025-10-03 | 2602 | phone | RM | 6 | Needs net weights for 10/1. Mailed printout. |
| 2253 | 2025-10-03 | 3721 | walk-in | KT | 6 | How many loads are in so far at Edgar? Gave count through last night. |
| 2254 | 2025-10-03 | 3829 | email | DW | 2 | Wants to know which contract truck 6 was weighed on at Bighorn Flat. |
| 2255 | 2025-10-03 | 1740 | phone | DW | 5 | Are we done with his Park City loads or is one missing. One was on the other contract, moved it. |
| 2256 | 2025-10-03 | 3131 | phone | KT | 3 | Wants load list for Rosebud to pay his truckers. |
| 2257 | 2025-10-03 | 1669 | phone | RM | 4 | Lost two tickets out of truck 6, wants the weights. Read back. Left voicemail. |
| 2258 | 2025-10-03 | 1657 | phone | KT | 10 | Lost two tickets out of his son's truck, wants the weights. Read back. |
| 2259 | 2025-10-03 | 1657 | phone | DW | 3 | Asked if loads from 10/1 were all put on the right contract. They were. |

… (358 more rows in the original file)

## interview\_notes\_may\_2026.docx

[Open the file](inputs/interview_notes_may_2026.docx) · Word document, 38 KB

**Receiving System: Interview Notes**

Interviews held May 5 to 19, 2026. Notes by Michelle Martinez. Kept close to what people said. Not edited by the speakers.

##### Scale-house lead, Rosebud station (May 5, at the station)

- Eleven harvests here. One scale, so every truck crosses it twice, and when it is busy I am alternating, one in, one out.

- On October 9 and 10 trucks were lined up past the county road. That is the custom haulers all coming after lunch. If a truck sits on the deck longer, the line grows, it is that simple.

- I do not look anything up. I key the contract and truck number and the screen answers at once. Then wait for the weight to hold still, six or seven seconds, print, go.

- Internet? It has never stopped us. I would not know if it was down. We only see it when the weather page does not load.

- I do not need a text message or a screen about other stations. I need the printer to not jam.

##### Scale-house lead, Huntley station (May 6)

- Two scales, two operators. Much easier than the one-scale places.

- New operators come the week before we open. Half of them are back from last year. I can teach StationTicket in a morning.

- We void five or six tickets a week. Wrong contract, mostly. I write the reason on the back.

##### Grower panel, three growers, Hardin, Bridger and Worden (May 12, Grange hall)

- First grower: I deliver 140 loads. I find out what you think I delivered when the settlement comes. If a load is on the wrong contract I find out three weeks later. Let me see last night's loads with my coffee and I would stop calling.

- Second grower: The wait is the wait. It is harvest. At Bridger it is the piler and not the scale.

- Third grower: I do not want my phone going off 30 times a day. My wife does the books at the kitchen table on the computer.

- Asked about an app. No one had asked for it. Second grower said the web page works on his phone already.

- All three use GrowerLink to look at contracts and settlements.

##### Grower Services supervisor (May 12)

- Four of us take the calls in October. Everything is in the call log, with a note each time. We have never sorted it.

- Out of 633 contracts about 590 have a GrowerLink sign-on.

- We look the loads up in the receiving files on the share the next morning and read them out.

##### Larry Ferguson, IBM i (May 13)

- Each station sends its RECVDLY file between ten and midnight and tries again until it gets through. All of them are on the receiving share by two in the morning. If a link was down the file comes late, but I have always had it by the next night.

- I load them for settlement every second Friday, after the tare lab has released. Nothing shows in GrowerLink until then, because GrowerLink reads the settlement tables.

- I am on the operating system upgrade until mid August. Then settlement testing. Changing the ticket number length touches 41 programs, so do not ask me for that in summer.

- The nightly file can come from anything that writes the same layout. The program does not care what made it.

##### Sven Flores, devices (May 14)

- The Tricor T-90 I know well. The Halvorsen 720 is fine, there are two firmware versions in the field. The Weighline 5 has a printer port, no document, and it sends a weight all the time with no mark to say when it is steady. That one is guesswork until I sit with it.

- The indicators do their own filtering and give a steady signal when the weight has settled. The T-90 and the 720 send a separate print string only then.

- I am the only one who has done serial work here. When a factory or rail scale goes down I go, whatever is on my list.

- A station takes two days. One to mount and wire, one to connect and run test weights with the calibration truck. I have to be there for part of the second day.

##### Luis Carlson, field systems (May 14)

- I have one van and one helper. The satellite sites drop when it rains. Cellular ones go when the tower does.

- The road sites want a full day of driving for two visits, so I stay over.

##### Tare lab supervisor (May 15)

- The tag that goes in the sample sack has to carry the ticket number. If a sample loses its ticket we throw it out and the grower gets the station average.

- We key the readings. It is two people and it works. I would like it automatic, but I would rather not change it in the middle of harvest.

##### Receiving supervisor, Agriculture (May 18)

- Allotment now is done on paper. Each station has a sheet. If somebody hauls to two stations in a day, the stations phone each other, or they do not. A few loads over does not hurt anybody. A grower who is 20 loads over in early dig does, because the factory can only slice so much.

- Most growers haul to one station.

##### Jorge Maldonado, sponsor (May 19)

- The Board wants to see something new this harvest. I promised the members better service.

- What I cannot have is a station that cannot take beets. If it freezes hard with trucks in the yard and we cannot weigh, we lose crop.

- I would listen to a smaller first step if somebody could show me what the growers get out of it.

## scale\_tickets\_2025.csv

[Open the file](inputs/scale_tickets_2025.csv) · CSV table, 3.7 MB

| ticket\_no | station | contract | date | in\_on\_scale | in\_sec | out\_on\_scale | out\_sec | gross\_lb | tare\_lb |
|---|---|---|---|---|---|---|---|---|---|
| 0800001 | 08 | 1551 | 2025-09-08 | 07:00:14 | 36 | 07:08:42 | 21 | 77080 | 27020 |
| 0600001 | 06 | 3086 | 2025-09-08 | 07:01:11 | 50 | 07:13:31 | 30 | 82140 | 27280 |
| 0800002 | 08 | 3051 | 2025-09-08 | 07:06:16 | 34 | 07:17:09 | 30 | 80640 | 25700 |
| 0200001 | 02 | 2322 | 2025-09-08 | 07:09:48 | 39 | 07:20:13 | 25 | 80020 | 28800 |
| 0200002 | 02 | 3669 | 2025-09-08 | 07:12:36 | 29 | 07:23:10 | 34 | 84180 | 30320 |
| 1700001 | 17 | 3852 | 2025-09-08 | 07:14:40 | 48 | 07:24:48 | 23 | 77500 | 26000 |
| 0800003 | 08 | 1536 | 2025-09-08 | 07:14:57 | 33 | 07:38:11 | 25 | 83660 | 29020 |
| 0800004 | 08 | 1509 | 2025-09-08 | 07:16:08 | 47 | 07:24:08 | 33 | 87700 | 28620 |
| 1700002 | 17 | 3852 | 2025-09-08 | 07:16:45 | 38 | 07:25:12 | 36 | 76760 | 26900 |
| 0100001 | 01 | 1535 | 2025-09-08 | 07:19:04 | 39 | 07:30:15 | 42 | 86880 | 28240 |
| 0200003 | 02 | 3669 | 2025-09-08 | 07:21:17 | 40 | 07:42:26 | 31 | 79080 | 28480 |
| 1700003 | 17 | 2818 | 2025-09-08 | 07:24:38 | 56 | 07:34:13 | 35 | 83420 | 27460 |
| 0800005 | 08 | 3413 | 2025-09-08 | 07:24:40 | 45 | 07:39:46 | 33 | 82740 | 29640 |
| 0200004 | 02 | 3620 | 2025-09-08 | 07:28:02 | 43 | 07:39:58 | 27 | 81340 | 28760 |
| 0100002 | 01 | 1535 | 2025-09-08 | 07:32:06 | 42 | 07:43:06 | 31 | 81780 | 26320 |
| 1300001 | 13 | 3739 | 2025-09-08 | 07:33:01 | 38 | 07:46:07 | 26 | 79740 | 25780 |
| 0200005 | 02 | 3864 | 2025-09-08 | 07:34:54 | 37 | 07:45:26 | 37 | 83800 | 29820 |
| 0100003 | 01 | 2706 | 2025-09-08 | 07:38:13 | 41 | 07:50:36 | 28 | 79060 | 26940 |
| 0600002 | 06 | 3940 | 2025-09-08 | 07:39:23 | 36 | 07:52:11 | 28 | 82680 | 26700 |
| 0100004 | 01 | 3752 | 2025-09-08 | 07:41:47 | 43 | 07:54:17 | 34 | 81160 | 27980 |
| 1300002 | 13 | 3745 | 2025-09-08 | 07:42:44 | 45 | 07:52:33 | 26 | 84140 | 26320 |
| 0200006 | 02 | 2471 | 2025-09-08 | 07:44:41 | 28 | 07:57:51 | 32 | 83920 | 29420 |
| 0800006 | 08 | 1509 | 2025-09-08 | 07:44:56 | 44 | 07:52:43 | 28 | 83420 | 27260 |
| 0100005 | 01 | 3747 | 2025-09-08 | 07:46:18 | 34 | 07:57:44 | 31 | 82440 | 27060 |
| 0800007 | 08 | 1551 | 2025-09-08 | 07:47:30 | 40 | 07:58:20 | 35 | 82520 | 26200 |
| 0800008 | 08 | 3051 | 2025-09-08 | 07:50:51 | 33 | 07:59:14 | 31 | 83440 | 27880 |
| 1700004 | 17 | 3903 | 2025-09-08 | 07:54:14 | 40 | 08:05:10 | 32 | 81960 | 27860 |
| 0200007 | 02 | 2078 | 2025-09-08 | 08:00:22 | 43 | 08:15:18 | 30 | 82820 | 27860 |
| 1700005 | 17 | 3274 | 2025-09-08 | 08:01:05 | 38 | 08:11:57 | 25 | 86260 | 27560 |
| 0200008 | 02 | 2322 | 2025-09-08 | 08:01:14 | 33 | 08:10:49 | 36 | 83760 | 29600 |
| 0100006 | 01 | 2815 | 2025-09-08 | 08:01:18 | 28 | 08:12:42 | 34 | 83660 | 29100 |
| 0800009 | 08 | 1551 | 2025-09-08 | 08:02:44 | 46 | 08:13:48 | 35 | 76940 | 26460 |
| 0100007 | 01 | 3832 | 2025-09-08 | 08:04:54 | 39 | 08:20:02 | 30 | 85280 | 30140 |
| 1700006 | 17 | 3903 | 2025-09-08 | 08:05:03 | 38 | 08:15:48 | 37 | 82420 | 28900 |
| 1700007 | 17 | 1217 | 2025-09-08 | 08:07:29 | 41 | 08:16:26 | 32 | 81760 | 29800 |
| 0800010 | 08 | 3413 | 2025-09-08 | 08:07:44 | 38 | 08:16:46 | 29 | 78400 | 27980 |
| 0600003 | 06 | 3940 | 2025-09-08 | 08:08:31 | 40 | 08:21:46 | 34 | 80280 | 26620 |
| 0800011 | 08 | 2352 | 2025-09-08 | 08:09:05 | 44 | 08:20:18 | 30 | 83800 | 26920 |
| 1700008 | 17 | 3274 | 2025-09-08 | 08:10:52 | 33 | 08:18:45 | 31 | 82440 | 28120 |
| 0200009 | 02 | 3669 | 2025-09-08 | 08:11:12 | 43 | 08:26:27 | 28 | 82700 | 29340 |
| 0100008 | 01 | 1535 | 2025-09-08 | 08:15:00 | 43 | 08:26:46 | 29 | 82320 | 27080 |
| 0800012 | 08 | 1551 | 2025-09-08 | 08:16:28 | 37 | 08:30:06 | 34 | 85260 | 27420 |
| 1300003 | 13 | 3745 | 2025-09-08 | 08:18:56 | 42 | 08:31:08 | 37 | 80340 | 26260 |
| 1300004 | 13 | 1429 | 2025-09-08 | 08:19:54 | 47 | 08:27:58 | 38 | 82560 | 29800 |
| 1300005 | 13 | 1514 | 2025-09-08 | 08:20:42 | 41 | 08:34:11 | 37 | 75720 | 25740 |
| 0100009 | 01 | 2706 | 2025-09-08 | 08:20:48 | 40 | 08:29:22 | 26 | 82100 | 30200 |
| 1300006 | 13 | 1429 | 2025-09-08 | 08:21:31 | 41 | 08:32:26 | 28 | 83920 | 27400 |
| 0100010 | 01 | 1378 | 2025-09-08 | 08:22:36 | 32 | 08:33:06 | 32 | 80460 | 28960 |
| 0100011 | 01 | 3747 | 2025-09-08 | 08:23:38 | 44 | 08:35:51 | 28 | 87340 | 29240 |
| 0100012 | 01 | 2456 | 2025-09-08 | 08:24:50 | 45 | 08:35:17 | 33 | 86380 | 30060 |
| 1700009 | 17 | 2238 | 2025-09-08 | 08:25:56 | 39 | 08:36:58 | 28 | 82580 | 28480 |
| 0200010 | 02 | 2322 | 2025-09-08 | 08:26:07 | 37 | 08:39:53 | 29 | 78420 | 28480 |
| 0100013 | 01 | 3832 | 2025-09-08 | 08:27:44 | 38 | 08:43:17 | 38 | 83540 | 27560 |
| 1700010 | 17 | 2881 | 2025-09-08 | 08:27:50 | 47 | 08:38:12 | 32 | 81040 | 27520 |
| 0800013 | 08 | 1551 | 2025-09-08 | 08:28:39 | 43 | 08:40:27 | 26 | 83980 | 28560 |
| 0200011 | 02 | 3814 | 2025-09-08 | 08:29:00 | 36 | 08:42:06 | 36 | 80440 | 28580 |
| 1700011 | 17 | 2238 | 2025-09-08 | 08:29:01 | 35 | 08:46:09 | 30 | 82140 | 29440 |
| 0100014 | 01 | 1153 | 2025-09-08 | 08:29:35 | 47 | 08:44:16 | 34 | 79420 | 27180 |
| 0200012 | 02 | 1483 | 2025-09-08 | 08:29:37 | 42 | 08:39:10 | 42 | 81980 | 29760 |

… (60,117 more rows in the original file)

## station\_link\_outages\_2025.csv

[Open the file](inputs/station_link_outages_2025.csv) · CSV table, 9 KB

| ref | station | link\_down | link\_restored | cause |
|---|---|---|---|---|
| NET25-0311 | 05 | 2025-09-08 01:34 | 2025-09-08 01:41 | Rain fade |
| NET25-0312 | 16 | 2025-09-08 05:53 | 2025-09-08 07:08 | Carrier fault |
| NET25-0313 | 13 | 2025-09-08 09:08 | 2025-09-08 09:22 | Carrier fault |
| NET25-0314 | 05 | 2025-09-08 13:35 | 2025-09-08 15:11 | Dish obstructed, dust |
| NET25-0315 | 16 | 2025-09-09 03:29 | 2025-09-09 03:58 | Tower power |
| NET25-0316 | 17 | 2025-09-09 04:51 | 2025-09-09 06:29 | Carrier maintenance |
| NET25-0317 | 09 | 2025-09-10 14:42 | 2025-09-10 15:03 | Carrier fault |
| NET25-0318 | 08 | 2025-09-10 22:17 | 2025-09-10 22:26 | Carrier maintenance |
| NET25-0319 | 12 | 2025-09-11 06:39 | 2025-09-11 06:44 | Rain fade |
| NET25-0320 | 11 | 2025-09-11 17:22 | 2025-09-11 17:34 | Tower congestion |
| NET25-0321 | 05 | 2025-09-11 18:58 | 2025-09-11 19:40 | Rain fade |
| NET25-0322 | 11 | 2025-09-11 23:27 | 2025-09-12 00:42 | Carrier fault |
| NET25-0323 | 05 | 2025-09-12 04:39 | 2025-09-12 05:37 | Carrier fault |
| NET25-0324 | 06 | 2025-09-12 18:45 | 2025-09-12 21:08 | Wind, radio alignment |
| NET25-0325 | 18 | 2025-09-13 00:30 | 2025-09-13 01:14 | Dish obstructed, dust |
| NET25-0326 | 10 | 2025-09-13 08:45 | 2025-09-13 09:20 | Carrier fault |
| NET25-0327 | 03 | 2025-09-13 23:20 | 2025-09-13 23:32 | Carrier fault |
| NET25-0328 | 03 | 2025-09-14 07:31 | 2025-09-14 08:14 | Tower congestion |
| NET25-0329 | 10 | 2025-09-14 23:06 | 2025-09-14 23:50 | Carrier fault |
| NET25-0330 | 11 | 2025-09-14 23:41 | 2025-09-15 00:24 | Tower congestion |
| NET25-0331 | 11 | 2025-09-15 05:17 | 2025-09-15 05:28 | Carrier fault |
| NET25-0332 | 12 | 2025-09-15 15:49 | 2025-09-15 15:55 | Rain fade |
| NET25-0333 | 16 | 2025-09-16 05:12 | 2025-09-16 06:30 | Tower congestion |
| NET25-0334 | 13 | 2025-09-16 07:11 | 2025-09-16 09:33 | Tower power |
| NET25-0335 | 10 | 2025-09-16 23:37 | 2025-09-17 01:57 | Carrier fault |
| NET25-0336 | 13 | 2025-09-17 10:16 | 2025-09-17 10:31 | Tower power |
| NET25-0337 | 09 | 2025-09-17 13:47 | 2025-09-17 14:16 | Carrier fault |
| NET25-0338 | 12 | 2025-09-18 08:10 | 2025-09-18 08:51 | Rain fade |
| NET25-0339 | 13 | 2025-09-18 09:02 | 2025-09-18 09:21 | Tower power |
| NET25-0340 | 04 | 2025-09-18 16:10 | 2025-09-18 16:54 | Tower congestion |
| NET25-0341 | 03 | 2025-09-18 16:15 | 2025-09-18 18:37 | Tower power |
| NET25-0342 | 10 | 2025-09-18 17:37 | 2025-09-18 17:55 | Tower congestion |
| NET25-0343 | 04 | 2025-09-19 02:55 | 2025-09-19 03:09 | Tower power |
| NET25-0344 | 10 | 2025-09-19 11:43 | 2025-09-19 13:01 | Carrier fault |
| NET25-0345 | 12 | 2025-09-19 21:38 | 2025-09-19 23:58 | Rain fade |
| NET25-0346 | 13 | 2025-09-20 11:10 | 2025-09-20 11:20 | Tower power |
| NET25-0347 | 04 | 2025-09-21 10:49 | 2025-09-21 11:24 | Carrier fault |
| NET25-0348 | 02 | 2025-09-22 01:26 | 2025-09-22 02:08 | Modem reset |
| NET25-0349 | 18 | 2025-09-22 02:44 | 2025-09-22 05:06 | Dish obstructed, dust |
| NET25-0350 | 12 | 2025-09-22 03:10 | 2025-09-22 03:17 | Rain fade |
| NET25-0351 | 07 | 2025-09-22 17:12 | 2025-09-22 17:49 | Rain fade |
| NET25-0352 | 09 | 2025-09-23 01:30 | 2025-09-23 01:50 | Dish obstructed, dust |
| NET25-0353 | 09 | 2025-09-23 10:01 | 2025-09-23 10:11 | Rain fade |
| NET25-0354 | 18 | 2025-09-23 11:05 | 2025-09-23 11:17 | Carrier fault |
| NET25-0355 | 18 | 2025-09-23 12:20 | 2025-09-23 12:29 | Rain fade |
| NET25-0356 | 05 | 2025-09-24 01:27 | 2025-09-24 01:31 | Rain fade |
| NET25-0357 | 16 | 2025-09-24 18:38 | 2025-09-24 18:47 | Tower power |
| NET25-0358 | 15 | 2025-09-24 18:52 | 2025-09-24 20:31 | Modem reset |
| NET25-0359 | 07 | 2025-09-24 19:41 | 2025-09-24 20:17 | Carrier fault |
| NET25-0360 | 12 | 2025-09-25 06:12 | 2025-09-25 06:30 | Rain fade |
| NET25-0361 | 12 | 2025-09-25 09:37 | 2025-09-25 10:21 | Dish obstructed, dust |
| NET25-0362 | 10 | 2025-09-25 19:54 | 2025-09-25 20:09 | Tower congestion |
| NET25-0363 | 12 | 2025-09-25 19:54 | 2025-09-25 20:09 | Dish obstructed, dust |
| NET25-0364 | 16 | 2025-09-26 07:03 | 2025-09-26 08:03 | Carrier fault |
| NET25-0365 | 07 | 2025-09-26 22:24 | 2025-09-26 22:53 | Rain fade |
| NET25-0366 | 09 | 2025-09-26 23:32 | 2025-09-27 01:54 | Rain fade |
| NET25-0367 | 03 | 2025-09-28 09:53 | 2025-09-28 11:31 | Tower power |
| NET25-0368 | 05 | 2025-09-28 16:06 | 2025-09-28 17:42 | Dish obstructed, dust |
| NET25-0369 | 15 | 2025-09-29 00:40 | 2025-09-29 00:55 | Modem reset |

… (81 more rows in the original file)

## station\_register.xlsx

[Open the file](inputs/station_register.xlsx) · Excel workbook, 7 KB

**Sheet: Stations**

| Receiving stations, register as of 15 May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Station | State | Miles from Billings | Scale layout | Lanes | Indicator | Indicator certificate of conformance | Last state inspection | Data link | Round trip to Billings data center, median ms | Round trip, 95th percentile ms | Opens for early dig | Remarks |
| 01 | Huntley | MT | 14 | Separate in and out scales | 2 | Tricor T-90 | CC 11-062 | 2025-08-11 | Fiber | 19 | 31 | Yes | Two lanes, 80 ft decks |
| 02 | Ballantine | MT | 24 | Separate in and out scales | 2 | Tricor T-90 | CC 11-062 | 2025-08-14 | Cable | 24 | 48 | Yes |   |
| 03 | Pompeys Pillar | MT | 30 | One scale, trucks weigh in and out on it | 1 | Tricor T-90 | CC 11-062 | 2025-08-19 | LTE cellular | 78 | 164 | No |   |
| 04 | Custer | MT | 55 | One scale, trucks weigh in and out on it | 1 | Halvorsen 720 | CC 07-118 | 2025-08-05 | LTE cellular | 84 | 190 | No | Scale pit floods in heavy rain |
| 05 | Hysham | MT | 75 | One scale, trucks weigh in and out on it | 1 | Halvorsen 720 | CC 07-118 | 2025-08-11 | Satellite | 642 | 811 | No |   |
| 06 | Forsyth West | MT | 98 | Separate in and out scales | 2 | Halvorsen 720 | CC 07-118 | 2025-08-15 | Fixed wireless | 41 | 97 | Yes | Out scale deck replaced 2023 |
| 07 | Rosebud | MT | 112 | One scale, trucks weigh in and out on it | 1 | Halvorsen 720 | CC 07-118 | 2025-08-20 | Satellite | 655 | 846 | No | Serves the Colstrip road haulers as well; heaviest one-scale site |
| 08 | Hardin | MT | 47 | Separate in and out scales | 2 | Tricor T-90 | CC 11-062 | 2025-08-06 | Fiber | 26 | 40 | Yes |   |
| 09 | Lodge Grass | MT | 78 | One scale, trucks weigh in and out on it | 1 | Weighline 5 | CC 96-034 | 2025-08-11 | Satellite | 648 | 829 | No | Indicator has printer port only |
| 10 | St. Xavier | MT | 68 | One scale, trucks weigh in and out on it | 1 | Weighline 5 | CC 96-034 | 2025-08-18 | LTE cellular | 96 | 231 | No | Indicator has printer port only |
| 11 | Edgar | MT | 38 | One scale, trucks weigh in and out on it | 1 | Tricor T-90 | CC 11-062 | 2025-08-21 | LTE cellular | 72 | 149 | No |   |
| 12 | Bighorn Flat | MT | 90 | One scale, trucks weigh in and out on it | 1 | Tricor T-90 | CC 11-062 | 2025-08-07 | Satellite | 661 | 868 | No | Dish on scale-house roof |
| 13 | Bridger | MT | 46 | One scale, trucks weigh in and out on it | 1 | Tricor T-90 | CC 11-062 | 2025-08-12 | LTE cellular | 81 | 177 | Yes |   |
| 14 | Silesia | MT | 26 | One scale, trucks weigh in and out on it | 1 | Halvorsen 720 | CC 07-118 | 2025-08-18 | Cable | 28 | 52 | No | No room for a second scale |
| 15 | Park City | MT | 23 | Separate in and out scales | 2 | Tricor T-90 | CC 11-062 | 2025-08-22 | Cable | 22 | 44 | No | Closest site to the factory |
| 16 | Frannie | WY | 76 | One scale, trucks weigh in and out on it | 1 | Weighline 5 | CC 96-034 | 2025-08-08 | LTE cellular | 93 | 214 | No | Indicator has printer port only |
| 17 | Lovell | WY | 95 | Separate in and out scales | 2 | Halvorsen 720 | CC 07-118 | 2025-08-13 | Fiber | 33 | 61 | Yes |   |
| 18 | Byron Bench | WY | 88 | Separate in and out scales | 2 | Halvorsen 720 | CC 07-118 | 2025-08-18 | Satellite | 638 | 802 | No | New in-scale 2021 |
| Round trips measured 4 to 8 May 2026 from the station PC, 500 pings per site. Station PCs are Windows 11 Pro, replaced in 2024. Link hardware is owned by the carriers; a satellite site cannot be changed to another service before 2027 under the present contracts. |   |   |   |   |   |   |   |   |   |   |   |   |   |

## vendor\_quotes\_may\_2026.pdf

[Open the file](inputs/vendor_quotes_may_2026.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Received by Application Development, May 2026
Page 1
Beartooth Industrial Supply
Moore Lane, Billings, Montana
Quotation Q-26-1183
To: Luis Carlson, Yellowstone Basin Sugar Cooperative
Date: May 22, 2026. Prices hold for 60 days. Freight to Billings included. Terms net 30.
Line
Item
Unit price
Lead time after order
1
Industrial edge computer, fanless, 4 isolated serial ports, 4
USB, -20 to 60 C, 512 GB drive
$1,985.00
3 weeks
2
UPS, 1,000 VA, line interactive
$340.00
From stock
3
Ticket printer, thermal, two-part, with cutter
$1,120.00
4 weeks
4
Traffic light with LED scoreboard, per lane, with mount
$2,260.00
6 weeks
5
RFID reader, two antennas, cable and pole kit, per lane
$5,450.00
14 weeks, factory
schedule
6
RFID truck tag, windshield, each (box of 50)
$11.40
6 weeks
Lead times run from receipt of a purchase order. The factory does not take expedite orders on line 5.
Installation is not included.

--- page 2 of 2 ---
Received by Application Development, May 2026
Page 2
Rimrock Technical Staffing
North Broadway, Billings, Montana
Rate confirmation 26-0512
To: Jeanette Knight, Yellowstone Basin Sugar Cooperative
Date: May 26, 2026
Person
Skills
Rate
First day available
Minimum
Web developer
C#, TypeScript, SQL. Six years.
$128 an hour
Three weeks after
signed order
8 weeks
Mobile developer
iPhone and Android. Five years.
$128 an hour
Three weeks after
signed order
8 weeks
Device integration
developer
Serial devices, C#, PLC work. Nine
years. No truck scale work.
$172 an hour
Monday, August 3,
2026
8 weeks
Hours are billed as worked, up to 40 a week. People work at your office or from home. Station visits are
billed for travel time.
```
